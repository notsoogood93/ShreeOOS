"""Transcription service: job lifecycle.

One job at a time (the worker processes a single-job queue). Jobs move
  queued -> processing -> complete | failed.

Storage:
  - transcription_jobs  (lifecycle state, progress, errors)
  - transcripts         (the completed output)
  - words               (word-level timestamps)

Also honors SHREEOOS_TRANSCRIPTION_ENGINE (fake|whisper) and
SHREEOOS_DISABLE_WORKER=1 (process inline instead of background).
"""
from __future__ import annotations

import os
import threading
import uuid
from datetime import UTC, datetime
from pathlib import Path

from database import get_conn
from engines.audio_engine import validate_path
from engines.transcription_engine import (
    EngineUnavailableError,
    get_engine,
)
from utils.exceptions import AudioEngineError
from utils.logger import get_logger

logger = get_logger(__name__)

_progress_lock = threading.Lock()
_progress: dict[str, float] = {}
_queue: list[str] = []
_queue_lock = threading.Lock()
_worker_thread: threading.Thread | None = None
_worker_started = False


def _now_iso() -> str:
    return datetime.now(UTC).isoformat()


def create_job(audio_path: str, name: str | None = None) -> str:
    path = validate_path(audio_path)
    job_id = uuid.uuid4().hex
    now = _now_iso()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO transcription_jobs (id, audio_path, name, status, progress, created_at, updated_at) "
            "VALUES (?, ?, ?, 'queued', 0.0, ?, ?)",
            (job_id, str(path), name or Path(path).name, now, now),
        )
    with _queue_lock:
        _queue.append(job_id)
    logger.info("Job %s queued for %s", job_id, Path(path).name)
    return job_id


def get_job(job_id: str) -> dict | None:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT id, audio_path, name, status, progress, detected_language, "
            "duration_seconds, segments_count, words_count, error, created_at, updated_at "
            "FROM transcription_jobs WHERE id = ?",
            (job_id,),
        ).fetchone()
    if row is None:
        return None
    return {
        "job_id": row[0],
        "audio_path": row[1],
        "name": row[2],
        "status": row[3],
        "progress": row[4],
        "detected_language": row[5],
        "duration_seconds": row[6],
        "segments_count": row[7],
        "words_count": row[8],
        "error": row[9],
        "created_at": row[10],
        "updated_at": row[11],
    }


def get_transcript(job_id: str) -> dict | None:
    job = get_job(job_id)
    if job is None:
        return None
    if job["status"] != "complete":
        return None
    with get_conn() as conn:
        tr_row = conn.execute(
            "SELECT id, language, detected_language, status, created_at, updated_at "
            "FROM transcripts WHERE id = ?",
            (job_id,),
        ).fetchone()
        if tr_row is None:
            return None
        word_rows = conn.execute(
            "SELECT start, end, text, confidence FROM words WHERE transcript_id = ? ORDER BY start ASC",
            (job_id,),
        ).fetchall()
    return {
        "job_id": job_id,
        "language": tr_row[1],
        "detected_language": tr_row[2],
        "status": tr_row[3],
        "words": [
            {"start": r[0], "end": r[1], "text": r[2], "confidence": r[3]} for r in word_rows
        ],
        "segments_count": job["segments_count"],
        "words_count": job["words_count"],
        "created_at": tr_row[4],
        "updated_at": tr_row[5],
    }


def _set_job(job_id: str, **fields) -> None:
    if not fields:
        return
    assignments = ", ".join(f"{k} = ?" for k in fields)
    with get_conn() as conn:
        conn.execute(
            f"UPDATE transcription_jobs SET {assignments}, updated_at = ? WHERE id = ?",
            (*list(fields.values()), _now_iso(), job_id),
        )
    if "progress" in fields:
        with _progress_lock:
            _progress[job_id] = fields["progress"]  # retained for future live-progress IPC


def _record_result(job_id: str, result) -> None:
    """Persist the completed transcript output."""
    now = _now_iso()
    with get_conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO transcripts "
            "(id, project_id, language, detected_language, status, created_at, updated_at) "
            "VALUES (?, NULL, ?, ?, 'complete', ?, ?)",
            (job_id, result.language, result.language, now, now),
        )
        conn.execute("DELETE FROM words WHERE transcript_id = ?", (job_id,))
        for w in result.words:
            conn.execute(
                "INSERT INTO words (id, transcript_id, start, end, text, confidence) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (uuid.uuid4().hex, job_id, w.start, w.end, w.text, w.confidence),
            )
        conn.execute(
            "UPDATE transcription_jobs SET detected_language = ?, duration_seconds = ?, "
            "segments_count = ?, words_count = ?, progress = 1.0, status = 'complete', updated_at = ? "
            "WHERE id = ?",
            (result.language, result.duration_seconds, len(result.segments), len(result.words), now, job_id),
        )


def _process_job(job_id: str) -> None:
    """One-job-at-a-time worker body."""
    job = get_job(job_id)
    if job is None:
        logger.warning("Job %s not found; skipping", job_id)
        return

    _set_job(job_id, status="processing", progress=0.0)
    logger.info("Job %s processing", job_id)

    try:
        engine = get_engine()
        result = engine.transcribe(
            job["audio_path"],
            model_size="tiny",
            language="auto",
            on_progress=lambda p: _set_job(job_id, progress=p),
        )
        _record_result(job_id, result)
        logger.info("Job %s complete: %d words", job_id, len(result.words))
    except EngineUnavailableError as exc:
        _set_job(job_id, status="failed", error=exc.message, progress=0.0)
        logger.warning("Job %s failed: %s", job_id, exc.message)
    except AudioEngineError as exc:
        _set_job(job_id, status="failed", error=exc.message, progress=0.0)
        logger.warning("Job %s failed: %s", job_id, exc.message)
    except Exception as exc:  # defensive: never crash the worker
        logger.exception("Job %s crashed", job_id)
        _set_job(job_id, status="failed", error=f"Unexpected error: {type(exc).__name__}", progress=0.0)


def start_worker() -> None:
    """Start the single-job background worker. Idempotent."""
    global _worker_thread, _worker_started
    if _worker_started:
        return
    if os.environ.get("SHREEOOS_DISABLE_WORKER", "").strip().lower() in ("1", "true", "yes"):
        logger.info("Background worker disabled (SHREEOOS_DISABLE_WORKER)")
        _worker_started = True
        return

    def loop() -> None:
        while True:
            with _queue_lock:
                if not _queue:
                    take = None
                else:
                    take = _queue.pop(0)
            if take is None:
                threading.Event().wait(0.25)
                continue
            _process_job(take)

    t = threading.Thread(target=loop, name="transcription-worker", daemon=True)
    t.start()
    _worker_thread = t
    _worker_started = True
    logger.info("Background transcription worker started")


def process_now(job_id: str) -> None:
    """Synchronous processing (tests / forced runs). Used by tests and CLI."""
    _process_job(job_id)
