"""Persistent, local-only settings for the Writer extension.

Nothing here reads the network. Settings live in the OS user-config directory
and are written atomically. Unknown/invalid values fall back to safe defaults.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path

from .errors import ValidationError

DEFAULT_API_URL = "http://127.0.0.1:8765"
LOCAL_HOSTS = ("127.0.0.1", "localhost", "::1")


def user_config_dir() -> Path:
    override = os.environ.get("SHREEOOS_WRITER_CONFIG_DIR")
    if override:
        return Path(override)
    if sys.platform.startswith("win"):
        base = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        return Path(base) / "ShreeOOS" / "Writer"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "ShreeOOS" / "Writer"
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(base) / "shreeoos-writer"


def validate_api_url(url: str) -> str:
    """Only loopback HTTP URLs are allowed (offline/privacy policy, Doc 15)."""
    from urllib.parse import urlsplit

    raw = (url or "").strip()
    if not raw:
        raise ValidationError("Backend URL is empty.")
    parsed = urlsplit(raw)
    if parsed.scheme not in ("http", "https"):
        raise ValidationError("Backend URL must start with http:// or https://.")
    if parsed.scheme == "https" and parsed.hostname not in LOCAL_HOSTS:
        raise ValidationError("HTTPS is only allowed for loopback addresses.")
    if parsed.hostname not in LOCAL_HOSTS:
        raise ValidationError(
            "ShreeOOS Writer only talks to the local ShreeOOS backend "
            "(127.0.0.1, localhost, or ::1). External URLs are blocked."
        )
    if parsed.username or parsed.password:
        raise ValidationError("Credentials are not allowed in the backend URL.")
    if parsed.query or parsed.fragment:
        raise ValidationError("Backend URL must not contain a query or fragment.")
    try:
        port = parsed.port
    except ValueError as exc:
        raise ValidationError("Backend URL has an invalid port.") from exc
    if port is not None and not (1 <= port <= 65535):
        raise ValidationError("Backend URL has an invalid port.")
    path = (parsed.path or "").rstrip("/")
    host = parsed.hostname or ""
    if ":" in host:  # IPv6 literal must be bracketed again
        host = f"[{host}]"
    return f"{parsed.scheme}://{host}{':' + str(port) if port else ''}{path}"


@dataclass
class Config:
    api_url: str = DEFAULT_API_URL
    model_size: str = "small"
    language: str = "auto"
    font_family: str = "Noto Sans Devanagari"
    font_size: float = 12.0
    line_spacing: float = 1.15
    page_margins: dict[str, float] = field(
        default_factory=lambda: {"top": 1.0, "bottom": 1.0, "left": 1.0, "right": 1.0}
    )
    apply_page_margins: bool = False
    include_title: bool = True
    include_metadata: bool = True
    include_timestamps: bool = False
    timestamp_format: str = "MM:SS"
    include_confidence: bool = False
    confidence_threshold: float = 0.7
    embed_fonts: bool = True
    follow_playback: bool = True
    # Scroll the document so the actively-highlighted word stays visible.
    follow_highlight_scroll: bool = True
    highlight_color: int = 0xFFFF00
    rtl_mode: str = "auto"
    last_audio_dir: str = ""
    last_import_dir: str = ""
    last_export_dir: str = ""
    last_font_dir: str = ""
    # Backend lifecycle. The extension can launch an installed backend; it
    # cannot install one (it ships no Python/Whisper runtime).
    auto_start_backend: bool = True
    backend_command: str = ""
    auto_download_models: bool = True

    def __post_init__(self) -> None:
        self.api_url = validate_api_url(self.api_url)
        self.model_size = (
            self.model_size
            if self.model_size in ("tiny", "base", "small", "medium", "large-v3", "large-v3-turbo")
            else "small"
        )
        self.language = (self.language or "auto").lower()
        self.font_size = max(6.0, min(float(self.font_size or 12.0), 72.0))
        self.line_spacing = max(0.8, min(float(self.line_spacing or 1.15), 3.0))
        margins = self.page_margins if isinstance(self.page_margins, dict) else {}
        self.page_margins = {
            side: max(0.1, min(float(margins.get(side, 1.0) or 1.0), 3.0))
            for side in ("top", "bottom", "left", "right")
        }
        self.apply_page_margins = bool(self.apply_page_margins)
        self.confidence_threshold = max(0.0, min(float(self.confidence_threshold or 0.7), 1.0))
        self.timestamp_format = (
            self.timestamp_format if self.timestamp_format in ("HH:MM:SS", "MM:SS", "seconds") else "MM:SS"
        )
        self.rtl_mode = self.rtl_mode if self.rtl_mode in ("auto", "ltr", "rtl") else "auto"
        self.follow_highlight_scroll = bool(self.follow_highlight_scroll)
        self.highlight_color = int(self.highlight_color) & 0xFFFFFF
        self.auto_start_backend = bool(self.auto_start_backend)
        self.auto_download_models = bool(self.auto_download_models)
        self.backend_command = str(self.backend_command or "").strip()


def _config_path() -> Path:
    return user_config_dir() / "settings.json"


def load_config(path: Path | None = None) -> Config:
    path = path or _config_path()
    data: dict = {}
    try:
        if path.exists():
            raw = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                data = raw
    except (OSError, ValueError, UnicodeDecodeError):
        data = {}
    allowed = {f.name for f in fields(Config)}
    data = {k: v for k, v in data.items() if k in allowed}
    if "api_url" in data:
        try:
            data["api_url"] = validate_api_url(str(data["api_url"]))
        except ValidationError:
            data.pop("api_url", None)
    try:
        return Config(**data)
    except (TypeError, ValueError):
        return Config()


def save_config(config: Config, path: Path | None = None) -> Path:
    path = path or _config_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(asdict(config), ensure_ascii=False, indent=2, sort_keys=True)
    fd, tmp = tempfile.mkstemp(prefix=".settings-", suffix=".json", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return path
