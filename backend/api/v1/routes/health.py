"""Health endpoint for the Tauri shell startup check."""
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def health() -> dict:
    return {"status": "ok", "service": "shreeoos-backend", "offline": True}
