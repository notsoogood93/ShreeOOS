"""ShreeOOS backend entry point.

Offline Multilingual Audio Transcription & Proofing Suite.
Fully offline: no network calls at startup or at runtime.
"""
from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.v1.routes import audio, health, models, transcribe
from config import settings
from database import init_db
from services import transcription_service
from utils.logger import get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    transcription_service.start_worker()
    logger.info("Backend starting up (offline mode, port %d)", settings.port)
    yield
    logger.info("Backend shutting down")


app = FastAPI(
    title="ShreeOOS Backend",
    description="Local-only backend for the Offline Transcription & Proofing Suite",
    version="0.1.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
    lifespan=lifespan,
)

# CORS: only allow the local frontend origin (Tauri dev server).
app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.allowed_origins),
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(audio.router, prefix="/api/v1/audio", tags=["audio"])
app.include_router(transcribe.router, prefix="/api/v1/transcribe", tags=["transcribe"])
app.include_router(models.router, prefix="/api/v1/models", tags=["models"])
