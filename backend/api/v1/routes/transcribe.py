"""Transcription job endpoints."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from services import transcription_service
from utils.exceptions import AudioEngineError

router = APIRouter()


class CreateJobRequest(BaseModel):
    audio_path: str = Field(..., description="Absolute path to an audio file")
    name: str | None = Field(None, description="Optional display name")


@router.post("/", status_code=201)
def create_job(req: CreateJobRequest) -> dict:
    try:
        job_id = transcription_service.create_job(req.audio_path, req.name)
    except AudioEngineError as exc:
        raise HTTPException(
            status_code=400,
            detail={"error": exc.message, "code": "audio_error"},
        ) from exc
    return {"job_id": job_id, "status": "queued", "created_at": None}


@router.get("/{job_id}")
def get_job(job_id: str) -> dict:
    job = transcription_service.get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail={"error": "Job not found", "code": "not_found"})
    return job


@router.get("/{job_id}/transcript")
def get_transcript(job_id: str) -> dict:
    transcript = transcription_service.get_transcript(job_id)
    if transcript is None:
        job = transcription_service.get_job(job_id)
        if job is None:
            raise HTTPException(status_code=404, detail={"error": "Job not found", "code": "not_found"})
        raise HTTPException(
            status_code=409,
            detail={
                "error": f"Transcription is not ready (status: {job['status']})",
                "code": "not_ready",
            },
        )
    return transcript
