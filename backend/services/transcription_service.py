"""Transcription service: job lifecycle.

One job at a time (the worker processes a single-job queue). Jobs move
  queued -> processing -> complete | failed | cancelled

Storage:
  - transcription_jobs  (lifecycle state, progress, errors, model/language)
  - transcripts         (the completed output)
  - segments            (sentence/paragraph level timings)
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

# Multilingual Whisper sizes. English-only `.en` variants are deliberately
# absent: ShreeOOS is multilingual-first (Marathi/Sanskrit are first-class).
MODEL_SIZES = ("tiny", "base", "small", "medium", "large-v3", "large-v3-turbo")
DEFAULT_MODEL = "tiny"

# Language hints exposed to the desktop UI and the Writer extension.
LANGUAGES: tuple[dict, ...] = (
    {"code": "auto", "name": "Auto-detect", "native_name": "स्वयं ओळख"},
    {"code": "mr", "name": "Marathi", "native_name": "मराठी"},
    {"code": "sa", "name": "Sanskrit", "native_name": "संस्कृतम्"},
    {"code": "hi", "name": "Hindi", "native_name": "हिन्दी"},
    {"code": "en", "name": "English", "native_name": "English"},
)

_progress: dict[str, float] = {}
_queue: list[str] = []
_queue_lock = threading.Lock()
_cancelled: set[str] = set()
_cancel_lock = threading.Lock()
_worker_thread: threading.Thread | None = None
_worker_started = False


class JobCancelled(Exception):
    """Raised from the progress callback when a user cancels a running job."""


class JobNotFoundError(Exception):
    pass


class JobConflictError(Exception):
    pass


def _now_iso() -> str:
    return datetime.now(UTC).isoformat()


def _normalise_model(model_size: str | None) -> str:
    model = (model_size or DEFAULT_MODEL).strip().lower()
    aliases = {"large": "large-v3", "large-v2": "large-v3", "large-v1": "large-v3"}
    model = aliases.get(model, model)
    if model not in MODEL_SIZES:
        raise ValueError(
            f"Unsupported model '{model_size}'. Choose one of: {', '.join(MODEL_SIZES)}."
        )
    return model


def _normalise_language(language: str | None) -> str:
    lang = (language or "auto").strip().lower()
    if lang in ("", "none", "null"):
        return "auto"
    if lang == "auto":
        return "auto"
    # Whisper language codes are ISO-639-1 (2 letters), with a few 3-letter
    # codes in its tokenizer. Keep the validation deliberately simple and
    # reject anything that is not a plausible code.
    if not (2 <= len(lang) <= 3 and lang.isalpha()):
        raise ValueError(
            f"Invalid language code '{language}'. Use 'auto' or an ISO code "
            "such as 'mr' or 'sa'."
        )
    return lang


def _is_cancelled(job_id: str) -> bool:
    with _cancel_lock:
        return job_id in _cancelled


def _clear_cancelled(job_id: str) -> None:
    with _cancel_lock:
        _cancelled.discard(job_id)


def create_job(
    audio_path: str,
    name: str | None = None,
    model_size: str | None = None,
    language: str | None = None,
) -> str:
    path = validate_path(audio_path)
    model = _normalise_model(model_size)
    lang = _normalise_language(language)
    job_id = uuid.uuid4().hex
    now = _now_iso()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO transcription_jobs "
            "(id, audio_path, name, status, progress, model_size, language, created_at, updated_at) "
            "VALUES (?, ?, ?, 'queued', 0.0, ?, ?, ?, ?)",
            (job_id, str(path), name or Path(path).name, model, lang, now, now),
        )
    with _queue_lock:
        _queue.append(job_id)
    logger.info("Job %s queued for %s (%s, %s)", job_id, Path(path).name, model, lang)
    return job_id


def _row_to_job(row) -> dict:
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
        "model_size": row[12],
        "language": row[13],
    }


_JOB_COLUMNS = (
    "id, audio_path, name, status, progress, detected_language, duration_seconds, "
    "segments_count, words_count, error, created_at, updated_at, model_size, language"
)


def get_job(job_id: str) -> dict | None:
    with get_conn() as conn:
        row = conn.execute(
            f"SELECT {_JOB_COLUMNS} FROM transcription_jobs WHERE id = ?",
            (job_id,),
        ).fetchone()
    return None if row is None else _row_to_job(row)


def list_jobs(limit: int = 50, status: str | None = None) -> dict:
    limit = max(1, min(int(limit), 500))
    sql = f"SELECT {_JOB_COLUMNS} FROM transcription_jobs"
    params: list = []
    if status:
        sql += " WHERE status = ?"
        params.append(status)
    sql += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    with get_conn() as conn:
        rows = conn.execute(sql, tuple(params)).fetchall()
    return {"jobs": [_row_to_job(r) for r in rows], "count": len(rows), "limit": limit}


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
        _progress[job_id] = fields["progress"]


def _segment_for_word(word_start: float, segments) -> int:
    """Return the segment index containing a word, falling back to nearest."""
    if not segments:
        return 0
    for i, seg in enumerate(segments):
        if seg.start <= word_start <= seg.end:
            return i
    # Nearest by midpoint (deterministic).
    midpoints = [(abs((s.start + s.end) / 2.0 - word_start), i) for i, s in enumerate(segments)]
    return min(midpoints)[1]


def _records_for_result(result) -> tuple[list[dict], list[dict]]:
    """Build persisted segment/word rows, assigning every word to a segment."""
    segment_ids = [uuid.uuid4().hex for _ in result.segments]
    segment_rows: list[dict] = []
    word_rows: list[dict] = []
    per_segment_words: list[list] = [[] for _ in result.segments]

    for w in result.words:
        idx = _segment_for_word(w.start, result.segments)
        per_segment_words[idx].append(w)

    for i, seg in enumerate(result.segments):
        words = per_segment_words[i]
        confidences = [w.confidence for w in words if w.confidence is not None]
        avg_conf = sum(confidences) / len(confidences) if confidences else None
        segment_rows.append(
            {
                "id": segment_ids[i],
                "segment_index": i,
                "start_time": max(0.0, float(seg.start)),
                "end_time": max(float(seg.start), float(seg.end)),
                "text_content": seg.text,
                "avg_confidence": avg_conf,
                "word_count": len(words),
            }
        )
        for j, w in enumerate(words):
            word_rows.append(
                {
                    "segment_index": i,
                    "word_index": j,
                    "start": float(w.start),
                    "end": float(w.end),
                    "text": w.text,
                    "confidence": w.confidence,
                }
            )

    return segment_rows, word_rows


def _record_result(job_id: str, result) -> None:
    """Persist the completed transcript output (segments + words)."""
    now = _now_iso()
    segment_rows, word_rows = _records_for_result(result)
    with get_conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO transcripts "
            "(id, project_id, language, detected_language, status, created_at, updated_at) "
            "VALUES (?, NULL, ?, ?, 'complete', ?, ?)",
            (job_id, result.language, result.language, now, now),
        )
        conn.execute("DELETE FROM words WHERE transcript_id = ?", (job_id,))
        conn.execute("DELETE FROM segments WHERE transcript_id = ?", (job_id,))
        for seg in segment_rows:
            conn.execute(
                "INSERT INTO segments "
                "(id, transcript_id, segment_index, start_time, end_time, text_content, "
                "avg_confidence, word_count, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    seg["id"], job_id, seg["segment_index"], seg["start_time"], seg["end_time"],
                    seg["text_content"], seg["avg_confidence"], seg["word_count"], now, now,
                ),
            )
        for w in word_rows:
            conn.execute(
                "INSERT INTO words "
                "(id, transcript_id, start, end, text, confidence, segment_index, word_index) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    uuid.uuid4().hex, job_id, w["start"], w["end"], w["text"], w["confidence"],
                    w["segment_index"], w["word_index"],
                ),
            )
        conn.execute(
            "UPDATE transcription_jobs SET detected_language = ?, duration_seconds = ?, "
            "segments_count = ?, words_count = ?, progress = 1.0, status = 'complete', updated_at = ? "
            "WHERE id = ?",
            (
                result.language, result.duration_seconds, len(segment_rows), len(word_rows),
                now, job_id,
            ),
        )


def _process_job(job_id: str) -> None:
    """One-job-at-a-time worker body."""
    job = get_job(job_id)
    if job is None:
        logger.warning("Job %s not found; skipping", job_id)
        return
    if job["status"] == "cancelled" or _is_cancelled(job_id):
        logger.info("Job %s was cancelled before processing", job_id)
        return

    _set_job(job_id, status="processing", progress=0.0)
    logger.info("Job %s processing", job_id)

    def on_progress(p: float) -> None:
        if _is_cancelled(job_id):
            raise JobCancelled()
        _set_job(job_id, progress=max(0.0, min(1.0, p)))

    try:
        engine = get_engine()
        result = engine.transcribe(
            job["audio_path"],
            model_size=job["model_size"],
            language=job["language"],
            on_progress=on_progress,
        )
        if _is_cancelled(job_id):
            raise JobCancelled()
        _record_result(job_id, result)
        _clear_cancelled(job_id)
        logger.info("Job %s complete: %d words", job_id, len(result.words))
    except JobCancelled:
        _set_job(job_id, status="cancelled", error="Cancelled by user", progress=0.0)
        _clear_cancelled(job_id)
        logger.info("Job %s cancelled", job_id)
    except EngineUnavailableError as exc:
        _set_job(job_id, status="failed", error=exc.message, progress=0.0)
        logger.warning("Job %s failed: %s", job_id, exc.message)
    except AudioEngineError as exc:
        _set_job(job_id, status="failed", error=exc.message, progress=0.0)
        logger.warning("Job %s failed: %s", job_id, exc.message)
    except Exception as exc:  # defensive: never crash the worker
        logger.exception("Job %s crashed", job_id)
        _set_job(job_id, status="failed", error=f"Unexpected error: {type(exc).__name__}", progress=0.0)


def cancel_job(job_id: str) -> dict:
    """Cancel a queued or running job. Raises JobNotFound/JobConflict."""
    job = get_job(job_id)
    if job is None:
        raise JobNotFoundError("Job not found")
    if job["status"] in ("complete", "failed", "cancelled"):
        raise JobConflictError(f"Job is already {job['status']}.")
    with _cancel_lock:
        _cancelled.add(job_id)
    with _queue_lock:
        if job_id in _queue:
            _queue.remove(job_id)
    _set_job(job_id, status="cancelled", error="Cancelled by user", progress=0.0)
    logger.info("Cancel requested for job %s", job_id)
    return get_job(job_id) or job


def _synth_segments(words: list[dict]) -> list[dict]:
    """Fallback for transcripts recorded before schema v3."""
    if not words:
        return []
    segments: list[dict] = []
    current: list[dict] = []

    def flush() -> None:
        if not current:
            return
        segments.append(
            {
                "index": len(segments),
                "start": current[0]["start"],
                "end": current[-1]["end"],
                "text": " ".join(w["text"] for w in current),
                "avg_confidence": None,
                "word_count": len(current),
                "words": list(current),
            }
        )

    for w in words:
        if current and (w["start"] - current[-1]["end"] > 1.2 or len(current) >= 24):
            flush()
            current = []
        current.append(w)
    flush()
    return segments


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
        seg_rows = conn.execute(
            "SELECT segment_index, start_time, end_time, text_content, avg_confidence, word_count "
            "FROM segments WHERE transcript_id = ? ORDER BY segment_index ASC",
            (job_id,),
        ).fetchall()
        word_rows = conn.execute(
            "SELECT start, end, text, confidence, segment_index, word_index "
            "FROM words WHERE transcript_id = ? ORDER BY start ASC",
            (job_id,),
        ).fetchall()

    words = [
        {
            "index": i,
            "start": r[0],
            "end": r[1],
            "text": r[2],
            "confidence": r[3],
            "segment_index": r[4],
            "word_index": r[5],
        }
        for i, r in enumerate(word_rows)
    ]

    if seg_rows:
        segments = []
        by_segment: dict[int, list] = {}
        # Words recorded by schema v2 have no segment_index; assign by time.
        for w in words:
            idx = w["segment_index"]
            if idx is None:
                idx = 0
                for r in seg_rows:
                    if r[1] <= w["start"] <= r[2]:
                        idx = r[0]
                        break
            w["segment_index"] = idx
            by_segment.setdefault(idx, []).append(w)
        for r in seg_rows:
            idx = r[0]
            seg_words = by_segment.get(idx, [])
            for j, w in enumerate(seg_words):
                w["word_index"] = j
            segments.append(
                {
                    "index": idx,
                    "start": r[1],
                    "end": r[2],
                    "text": r[3],
                    "avg_confidence": r[4],
                    "word_count": r[5],
                    "words": seg_words,
                }
            )
    else:
        segments = _synth_segments(words)
        for seg in segments:
            for j, w in enumerate(seg["words"]):
                w["segment_index"] = seg["index"]
                w["word_index"] = j

    return {
        "job_id": job_id,
        "name": job["name"],
        "audio_path": job["audio_path"],
        "language": tr_row[1],
        "detected_language": tr_row[2],
        "status": tr_row[3],
        "model_size": job["model_size"],
        "requested_language": job["language"],
        "duration_seconds": job["duration_seconds"],
        "segments_count": len(segments),
        "words_count": len(words),
        "segments": segments,
        "words": words,
        "created_at": tr_row[4],
        "updated_at": tr_row[5],
    }


def resume_pending_jobs() -> int:
    """Re-queue jobs left queued/processing when the backend was last stopped.

    The in-memory ``_queue`` is lost on restart. Without this, a job created just
    before a shutdown stays "queued" forever even though the worker is running.
    """
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id FROM transcription_jobs "
            "WHERE status IN ('queued', 'processing') ORDER BY created_at ASC"
        ).fetchall()
        ids = [row[0] for row in rows]
        for job_id in ids:
            conn.execute(
                "UPDATE transcription_jobs SET status = 'queued', progress = 0.0, "
                "error = NULL, updated_at = ? WHERE id = ?",
                (_now_iso(), job_id),
            )
    with _queue_lock:
        for job_id in ids:
            if job_id not in _queue:
                _queue.append(job_id)
    if ids:
        logger.info("Resumed %d pending transcription job(s)", len(ids))
    return len(ids)


def start_worker() -> None:
    """Start the single-job background worker. Idempotent."""
    global _worker_thread, _worker_started
    if _worker_started:
        return
    if os.environ.get("SHREEOOS_DISABLE_WORKER", "").strip().lower() in ("1", "true", "yes"):
        logger.info("Background worker disabled (SHREEOOS_DISABLE_WORKER)")
        _worker_started = True
        return

    resume_pending_jobs()

    def loop() -> None:
        while True:
            with _queue_lock:
                take = _queue.pop(0) if _queue else None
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
