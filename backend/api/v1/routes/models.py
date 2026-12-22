"""Model status endpoint (first-run / offline policy)."""
from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter

from config import settings

router = APIRouter()

MODEL_SIZES = ["tiny", "tiny.en", "base", "base.en", "small", "medium", "large-v3"]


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
        sizes.append({
            "model": size,
            "installed": _dir_installed(d),
            "path": str(d) if d.exists() else None,
            "size_kb": _size_kb(d),
        })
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
            "Ready — transcription works fully offline." if installed else
            "Model not installed. Run `python backend/scripts/download_model.py` once on "
            "your machine with internet access, then transcribe offline."
        ),
    }
