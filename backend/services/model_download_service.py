"""Background Whisper model downloads.

The Writer add-on runs on a machine that may never have downloaded a model.
Rather than making the user leave Writer and run a CLI script, the local backend
can download one on request. This module keeps that work off the request thread
and reports progress through a small status endpoint.

Policy: the extension never talks to Hugging Face itself. It asks the loopback
backend, which performs the one-time download. After that, transcription is
fully offline. Nothing is downloaded unless a local client explicitly asks.
"""

from __future__ import annotations

import shutil
import threading
import uuid
from datetime import UTC, datetime
from pathlib import Path

from config import settings
from utils.logger import get_logger

logger = get_logger(__name__)

# Sizes exposed by the extension. English-only variants remain available for
# compatibility with the desktop model list.
MODEL_SIZES = ("tiny", "tiny.en", "base", "base.en", "small", "medium", "large-v3", "large-v3-turbo")

_lock = threading.Lock()
_jobs: dict[str, dict] = {}


class ModelDownloadError(Exception):
    """A model download could not be started."""


def _now_iso() -> str:
    return datetime.now(UTC).isoformat()


def _normalise(model: str) -> str:
    name = (model or "").strip().lower()
    if name not in MODEL_SIZES:
        raise ModelDownloadError(f"Unsupported model '{model}'. Choose one of: {', '.join(MODEL_SIZES)}.")
    return name


def model_dir(model: str) -> Path:
    return settings.models_dir / f"whisper-{model}"


def is_installed(model: str) -> bool:
    d = model_dir(model)
    if not d.exists():
        return False
    return any(d.glob("*.bin")) or (d / "config.json").exists()


def _size_kb(d: Path) -> int:
    if not d.exists():
        return 0
    return sum(f.stat().st_size for f in d.rglob("*") if f.is_file()) // 1024


def _download_snapshot(model: str, target: Path) -> None:
    """Download one model snapshot. Kept separate so tests can replace it."""
    from faster_whisper.utils import download_model

    download_model(model, output_dir=str(target))


def _public(job: dict) -> dict:
    data = {
        "job_id": job["job_id"],
        "model": job["model"],
        "status": job["status"],
        "error": job["error"],
        "path": str(model_dir(job["model"])) if is_installed(job["model"]) else None,
        "size_kb": _size_kb(model_dir(job["model"])),
        "started_at": job["started_at"],
        "finished_at": job["finished_at"],
    }
    return data


def _run(job_id: str, model: str) -> None:
    target = model_dir(model)
    partial = target.with_name(f"{target.name}.partial-{job_id}")
    try:
        shutil.rmtree(partial, ignore_errors=True)
        partial.mkdir(parents=True, exist_ok=True)
        logger.info("Downloading Whisper model %s to %s", model, target)
        _download_snapshot(model, partial)
        if not (any(partial.glob("*.bin")) or (partial / "config.json").exists()):
            raise ModelDownloadError("The download finished but the expected model files are missing.")
        # Replace only after a complete snapshot exists. A failed/partial
        # download is never reported as installed.
        shutil.rmtree(target, ignore_errors=True)
        partial.replace(target)
    except ModuleNotFoundError:
        message = (
            "faster-whisper is not installed in the backend environment. "
            "Install the model dependencies (pip install -r requirements-model.txt)."
        )
        _finish(job_id, "failed", message)
        logger.warning("Model %s download failed: %s", model, message)
        shutil.rmtree(partial, ignore_errors=True)
        return
    except Exception as exc:  # noqa: BLE001 - surfaced to the caller
        message = f"Model download failed: {exc}"
        _finish(job_id, "failed", message)
        logger.warning("Model %s download failed: %s", model, exc)
        shutil.rmtree(partial, ignore_errors=True)
        return
    _finish(job_id, "complete", None)
    logger.info("Whisper model %s ready at %s", model, target)


def _finish(job_id: str, status: str, error: str | None) -> None:
    with _lock:
        job = _jobs.get(job_id)
        if job is None:
            return
        job["status"] = status
        job["error"] = error
        job["finished_at"] = _now_iso()


def start(model: str, force: bool = False) -> dict:
    """Start (or join) a model download. Returns a status dictionary."""
    name = _normalise(model)
    with _lock:
        if is_installed(name) and not force:
            job_id = uuid.uuid4().hex
            now = _now_iso()
            _jobs[job_id] = {
                "job_id": job_id,
                "model": name,
                "status": "complete",
                "error": None,
                "started_at": now,
                "finished_at": now,
            }
            return _public(_jobs[job_id])
        for job in _jobs.values():
            if job["model"] == name and job["status"] in ("queued", "running"):
                return _public(job)
        job_id = uuid.uuid4().hex
        job = {
            "job_id": job_id,
            "model": name,
            "status": "running",
            "error": None,
            "started_at": _now_iso(),
            "finished_at": None,
        }
        _jobs[job_id] = job
        thread = threading.Thread(
            target=_run,
            args=(job_id, name),
            name=f"model-download-{name}",
            daemon=True,
        )
        thread.start()
        return _public(job)


def status(model: str, job_id: str) -> dict | None:
    name = _normalise(model)
    with _lock:
        job = _jobs.get(job_id)
        if job is None or job["model"] != name:
            return None
        return _public(job)
