"""Model status endpoint (first-run / offline policy)."""

from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, HTTPException, Query

from config import settings
from services import model_download_service

router = APIRouter()

MODEL_SIZES = ["tiny", "tiny.en", "base", "base.en", "small", "medium", "large-v3", "large-v3-turbo"]


def _size_kb(d: Path) -> int:
    if not d.exists():
        return 0
    return sum(f.stat().st_size for f in d.rglob("*") if f.is_file()) // 1024


def _dir_installed(d: Path) -> bool:
    if not d.exists():
        return False
    return any(d.glob("*.bin")) or (d / "config.json").exists()


@router.get("/")
def list_models() -> dict:
    sizes = []
    for size in MODEL_SIZES:
        d = settings.models_dir / f"whisper-{size}"
        sizes.append(
            {
                "model": size,
                "installed": _dir_installed(d),
                "path": str(d) if d.exists() else None,
                "size_kb": _size_kb(d),
            }
        )
    return {
        "models_dir": str(settings.models_dir),
        "offline_by_default": True,
        "first_run_required": True,
        "models": sizes,
    }


@router.get("/status")
def model_status() -> dict:
    """Compact single-model status: whether the default (tiny) model is ready."""
    d = settings.models_dir / "whisper-tiny"
    installed = _dir_installed(d)
    return {
        "model": "tiny",
        "installed": installed,
        "path": str(d) if d.exists() else None,
        "message": (
            "Ready — transcription works fully offline."
            if installed
            else "Model not installed. Run `python backend/scripts/download_model.py` once on "
            "your machine with internet access, then transcribe offline."
        ),
    }


@router.post("/{model_size}/download", status_code=202)
def download_model(model_size: str, force: bool = Query(False)) -> dict:
    """Start a one-time model download in the local backend.

    The Writer extension calls this only after the user starts a job with a
    model that is not installed. Downloads are explicit: no background polling,
    no automatic downloads on startup.
    """
    try:
        return model_download_service.start(model_size, force=force)
    except model_download_service.ModelDownloadError as exc:
        raise HTTPException(
            status_code=400,
            detail={"error": str(exc), "code": "invalid_model"},
        ) from exc


@router.get("/{model_size}/download/{job_id}")
def download_status(model_size: str, job_id: str) -> dict:
    try:
        result = model_download_service.status(model_size, job_id)
    except model_download_service.ModelDownloadError as exc:
        raise HTTPException(
            status_code=400,
            detail={"error": str(exc), "code": "invalid_model"},
        ) from exc
    if result is None:
        raise HTTPException(
            status_code=404,
            detail={"error": "Download job not found", "code": "not_found"},
        )
    return result
