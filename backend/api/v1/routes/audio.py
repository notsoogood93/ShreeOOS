"""Audio endpoints: metadata, waveform, upload, and ranged streaming."""
from __future__ import annotations

import uuid
from pathlib import Path

from fastapi import APIRouter, HTTPException, Query, Request, UploadFile
from fastapi.responses import StreamingResponse

from config import settings
from engines import audio_engine
from utils.exceptions import AudioEngineError

router = APIRouter()

UPLOAD_DIR = settings.data_dir / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

_MIME = {
    ".wav": "audio/wav", ".mp3": "audio/mpeg", ".flac": "audio/flac",
    ".m4a": "audio/mp4", ".ogg": "audio/ogg", ".opus": "audio/opus",
    ".aac": "audio/aac", ".wma": "audio/x-ms-wma",
}


@router.get("/metadata")
def metadata(path: str = Query(..., description="Absolute path to an audio file")) -> dict:
    try:
        return audio_engine.get_metadata(path)
    except AudioEngineError as exc:
        raise HTTPException(status_code=400, detail={"error": exc.message, "code": "audio_error"}) from exc


@router.get("/waveform")
def waveform(
    path: str = Query(..., description="Absolute path to an audio file"),
    width: int = Query(800, ge=1, le=4000),
) -> dict:
    try:
        return audio_engine.get_waveform(path, width)
    except AudioEngineError as exc:
        raise HTTPException(status_code=400, detail={"error": exc.message, "code": "audio_error"}) from exc


@router.post("/upload")
async def upload(file: UploadFile) -> dict:
    """Browser-dev fallback: uploads a file via multipart, saves it under the
    data dir, and returns its path so the rest of the flow can proceed."""
    if not file.filename:
        raise HTTPException(status_code=400, detail={"error": "No file provided.", "code": "audio_error"})
    ext = Path(file.filename).suffix.lower()
    if ext not in audio_engine.SUPPORTED:
        raise HTTPException(
            status_code=400,
            detail={"error": f"Unsupported format '{ext}'.", "code": "audio_error"},
        )

    dest = UPLOAD_DIR / f"{uuid.uuid4().hex}{ext}"
    try:
        content = await file.read()
        dest.write_bytes(content)
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail={"error": f"Could not store upload: {exc}", "code": "audio_error"},
        ) from exc

    try:
        meta = audio_engine.get_metadata(str(dest))
    except AudioEngineError as exc:
        # The file was stored but cannot be inspected (e.g. ffmpeg missing).
        # Report the path honestly rather than crashing the upload.
        return {"path": str(dest), "name": file.filename, "inspect_error": exc.message}
    return {"path": str(dest), "name": file.filename, "metadata": meta}


@router.get("/stream")
def stream(path: str = Query(..., description="Absolute path to an audio file"), request: Request = ...):
    """Stream the audio file with HTTP Range support (required for <audio> seeking)."""
    try:
        p = audio_engine.validate_path(path)
    except AudioEngineError as exc:
        raise HTTPException(status_code=400, detail={"error": exc.message, "code": "audio_error"}) from exc

    size = p.stat().st_size
    media_type = _MIME.get(p.suffix.lower(), "application/octet-stream")

    range_header = request.headers.get("range")
    start, end = 0, size - 1
    if range_header:
        try:
            unit, rng = range_header.split("=", 1)
            assert unit.strip() == "bytes"
            first, _, last = rng.partition("-")
            start = int(first) if first else 0
            end = int(last) if last else size - 1
            start = max(0, start)
            end = min(end, size - 1)
            if start > end:
                raise ValueError("bad range")
        except (ValueError, IndexError):
            raise HTTPException(
                status_code=416,
                detail={"error": "Unsatisfiable Range", "code": "audio_error"},
            ) from None

    chunk_size = 64 * 1024

    def iter_chunks():
        with open(p, "rb") as fh:
            fh.seek(start)
            remaining = end - start + 1
            while remaining > 0:
                chunk = fh.read(min(chunk_size, remaining))
                if not chunk:
                    break
                yield chunk
                remaining -= len(chunk)

    content_range = f"bytes {start}-{end}/{size}" if range_header else None
    headers = {"Accept-Ranges": "bytes", "Cache-Control": "no-store"}
    if content_range:
        headers["Content-Range"] = content_range
    status = 206 if content_range else 200
    return StreamingResponse(
        iter_chunks(),
        media_type=media_type,
        status_code=status,
        headers={**headers, "Content-Length": str(end - start + 1)},
    )
