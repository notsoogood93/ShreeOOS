"""Configuration for the ShreeOOS backend.

All values come from environment variables or sane local defaults.
No secrets. No network dependencies.
"""
from __future__ import annotations

import os
from pathlib import Path


# Local data directory. On Windows this resolves to %APPDATA%/ShreeOOS.
def _default_data_dir() -> Path:
    if os.name == "nt":
        appdata = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        return Path(appdata) / "ShreeOOS"
    return Path.home() / ".shreeoos"


class Settings:
    def __init__(self) -> None:
        self.host: str = os.environ.get("SHREEOOS_HOST", "127.0.0.1")
        self.port: int = int(os.environ.get("SHREEOOS_PORT", "8765"))
        self.data_dir: Path = Path(os.environ.get("SHREEOOS_DATA_DIR", str(_default_data_dir())))
        self.db_path: Path = self.data_dir / "shreeoos.db"
        self.models_dir: Path = self.data_dir / "models"
        self.ffmpeg_bin: str = os.environ.get("SHREEOOS_FFMPEG", "ffmpeg")
        self.ffprobe_bin: str = os.environ.get("SHREEOOS_FFPROBE", "ffprobe")
        self.allowed_origins: list[str] = [
            "http://localhost:1420",
            "http://127.0.0.1:1420",
            "http://tauri.localhost",
            "http://tauri.localhost:1420",
        ]
        self.waveform_default_width: int = 800
        self.waveform_max_width: int = 4000
        self.busy_timeout_ms: int = 5000
        self.ensure_dirs()

    def ensure_dirs(self) -> None:
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.models_dir.mkdir(parents=True, exist_ok=True)


settings = Settings()
