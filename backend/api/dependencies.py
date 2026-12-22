"""FastAPI dependency injection helpers (intentionally minimal for the walking skeleton)."""
from __future__ import annotations

from engines import audio_engine


def get_audio_engine():
    return audio_engine
