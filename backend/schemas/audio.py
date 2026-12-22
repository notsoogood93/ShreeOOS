"""Pydantic schemas for the audio API."""
from __future__ import annotations

from pydantic import BaseModel


class AudioMetadata(BaseModel):
    path: str
    duration_seconds: float
    sample_rate: int
    channels: int
    format_name: str


class WaveformResult(BaseModel):
    path: str
    width: int
    peaks: list[float]
    duration_seconds: float
    sample_rate: int


class ErrorBody(BaseModel):
    error: str
    code: str
