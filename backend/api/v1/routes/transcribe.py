"""Transcription job endpoints (Documents 5, 9, 11)."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from services import transcription_service
from utils.exceptions import AudioEngineError

router = APIRouter()


class CreateJobRequest(BaseModel):
    audio_path: str = Field(..., description="Absolute path to an audio file")
    name: str | None = Field(None, description="Optional display name")
    model_size: str = Field("tiny", description="Whisper model size (multilingual only)")
    language: str = Field("auto", description="ISO language code, or 'auto'")


def _error(status: int, message: str, code: str) -> HTTPException:
    return HTTPException(status_code=status, detail={"error": message, "code": code})


@router.post("/", status_code=201)
def create_job(req: CreateJobRequest) -> dict:
    try:
        job_id = transcription_service.create_job(
            req.audio_path,
            req.name,
            model_size=req.model_size,
            language=req.language,
        )
    except AudioEngineError as exc:
        raise _error(400, exc.message, "audio_error") from exc
    except ValueError as exc:
        raise _error(400, str(exc), "invalid_request") from exc
    return {"job_id": job_id, "status": "queued", "created_at": None}


@router.get("/")
def list_jobs(
    limit: int = Query(50, ge=1, le=500),
    status: str | None = Query(None, description="Filter by job status"),
) -> dict:
    return transcription_service.list_jobs(limit=limit, status=status)


@router.get("/languages")
def list_languages() -> dict:
    return {
        "languages": list(transcription_service.LANGUAGES),
        "models": list(transcription_service.MODEL_SIZES),
        "default_model": transcription_service.DEFAULT_MODEL,
    }


@router.get("/{job_id}")
def get_job(job_id: str) -> dict:
    job = transcription_service.get_job(job_id)
    if job is None:
        raise _error(404, "Job not found", "not_found")
    return job


@router.post("/{job_id}/cancel")
def cancel_job(job_id: str) -> dict:
    try:
        return transcription_service.cancel_job(job_id)
    except transcription_service.JobNotFoundError as exc:
        raise _error(404, str(exc), "not_found") from exc
    except transcription_service.JobConflictError as exc:
        raise _error(409, str(exc), "conflict") from exc


@router.get("/{job_id}/transcript")
def get_transcript(job_id: str) -> dict:
    transcript = transcription_service.get_transcript(job_id)
    if transcript is None:
        job = transcription_service.get_job(job_id)
        if job is None:
            raise _error(404, "Job not found", "not_found")
        raise _error(
            409,
            f"Transcription is not ready (status: {job['status']})",
            "not_ready",
        )
    return transcript
