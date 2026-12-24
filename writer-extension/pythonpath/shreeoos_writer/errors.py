"""Typed errors shared by the extension's pure and UNO layers."""

from __future__ import annotations


class ShreeOOSError(Exception):
    """Base class for every user-facing extension error."""

    code = "error"

    def __init__(self, message: str, code: str | None = None):
        super().__init__(message)
        self.message = message
        if code:
            self.code = code


class ApiError(ShreeOOSError):
    code = "api_error"


class OfflineError(ApiError):
    code = "offline"


class NotFoundError(ApiError):
    code = "not_found"


class ConflictError(ApiError):
    code = "conflict"


class ValidationError(ShreeOOSError):
    code = "invalid_request"


class TranscriptError(ShreeOOSError):
    code = "transcript_error"


class ConversionError(ShreeOOSError):
    code = "conversion_error"


class FontError(ShreeOOSError):
    code = "font_error"


class PlaybackError(ShreeOOSError):
    code = "playback_error"
