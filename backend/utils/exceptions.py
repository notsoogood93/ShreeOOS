"""Domain exceptions. Error messages must never leak stack traces or user content."""
from __future__ import annotations


class AudioEngineError(Exception):
    """Raised when audio inspection or decoding fails. Safe to show to users."""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class UnsupportedFormatError(AudioEngineError):
    pass


class AudioFileNotFoundError(AudioEngineError):
    pass
