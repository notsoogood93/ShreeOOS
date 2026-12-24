"""Start an installed ShreeOOS backend for the Writer add-on.

The extension is deliberately thin: it does not bundle Python, ffmpeg,
faster-whisper, or model weights. This module only launches a backend that is
already installed on the same machine, and only on loopback.

Resolution order:

1. ``SHREEOOS_BACKEND_CMD`` in the environment (explicit override).
2. The ``backend_command`` setting in the Writer config.
3. Common install locations (Windows desktop/backend; macOS/Linux equivalents).

If nothing is found, the caller gets an actionable message instead of a process
error. No shell is used, so a command cannot inject extra shell syntax.
"""

from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

NO_BACKEND_MESSAGE = (
    "ShreeOOS backend is not installed or was not found. The Writer add-on does "
    "not include Python, ffmpeg, Whisper, or models. Install the backend once "
    "(README: First run / model setup), then press Refresh."
)


@dataclass(frozen=True)
class Candidate:
    command: tuple[str, ...]
    cwd: str | None
    label: str


@dataclass(frozen=True)
class BackendStatus:
    running: bool
    started: bool
    message: str
    command: tuple[str, ...] = ()


def _api_root(api_url: str) -> str:
    return (api_url or "http://127.0.0.1:8765").rstrip("/")


def _port(api_url: str) -> str:
    try:
        parsed = urlsplit(_api_root(api_url))
        if parsed.port:
            return str(parsed.port)
        return "443" if parsed.scheme == "https" else "8765"
    except ValueError:
        return "8765"


def is_healthy(api_url: str, timeout: float = 1.5) -> bool:
    """Return True only for a real HTTP 2xx/3xx health response on loopback."""
    url = _api_root(api_url) + "/health/"
    try:
        with urllib.request.urlopen(url, timeout=max(0.2, min(timeout, 5.0))) as resp:
            return 200 <= int(getattr(resp, "status", 0)) < 400
    except (urllib.error.URLError, OSError, ValueError):
        return False


def _split(command: str) -> tuple[str, ...]:
    raw = (command or "").strip()
    if not raw:
        return ()
    try:
        if os.name == "nt":
            # posix=True eats backslashes in unquoted Windows paths; keep them
            # and strip one pair of surrounding quotes ourselves.
            parts = shlex.split(raw, posix=False)
            parts = [part[1:-1] if len(part) >= 2 and part[0] == part[-1] == '"' else part for part in parts]
        else:
            parts = shlex.split(raw)
    except ValueError:
        return ()
    return tuple(p for p in parts if p)


def _existing(path: Path | str) -> bool:
    try:
        return Path(path).is_file()
    except OSError:
        return False


def _command_exists(command: tuple[str, ...]) -> bool:
    if not command:
        return False
    first = command[0]
    if _existing(first):
        return True
    return shutil.which(first) is not None


def _python_candidate(backend_dir: Path, api_url: str) -> Candidate | None:
    if not (backend_dir / "main.py").is_file():
        return None
    python = (
        backend_dir / ".venv" / "Scripts" / "python.exe"
        if os.name == "nt"
        else backend_dir / ".venv" / "bin" / "python"
    )
    if not python.is_file():
        return None
    command = (
        str(python),
        "-m",
        "uvicorn",
        "main:app",
        "--host",
        "127.0.0.1",
        "--port",
        _port(api_url),
    )
    return Candidate(command=command, cwd=str(backend_dir), label=str(backend_dir))


def _app_candidate(app: Path) -> Candidate | None:
    if not _existing(app):
        return None
    return Candidate(command=(str(app),), cwd=str(app.parent), label=str(app))


def _roots() -> list[Path]:
    roots: list[Path] = []
    env_home = os.environ.get("SHREEOOS_HOME", "").strip()
    if env_home:
        roots.append(Path(env_home))
    if os.name == "nt":
        local = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        roaming = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        program_files = os.environ.get("PROGRAMFILES") or r"C:\Program Files"
        program_files_x86 = os.environ.get("PROGRAMFILES(X86)") or r"C:\Program Files (x86)"
        profile = os.environ.get("USERPROFILE") or str(Path.home())
        roots.extend(
            [
                Path(local) / "Programs" / "ShreeOOS",
                Path(local) / "ShreeOOS",
                Path(roaming) / "ShreeOOS",
                Path(program_files) / "ShreeOOS",
                Path(program_files_x86) / "ShreeOOS",
                Path(profile) / "ShreeOOS",
            ]
        )
    else:
        roots.extend(
            [
                Path.home() / ".shreeoos",
                Path.home() / "ShreeOOS",
                Path("/opt/shreeoos"),
                Path("/usr/local/share/shreeoos"),
            ]
        )
    # A backend checkout inside any root, plus the root itself.
    expanded: list[Path] = []
    for root in roots:
        expanded.append(root)
        expanded.append(root / "backend")
    return expanded


def find_candidates(api_url: str, explicit_command: str = "") -> list[Candidate]:
    """Return launch candidates in priority order, without duplicates."""
    result: list[Candidate] = []

    def add(candidate: Candidate | None) -> None:
        if candidate is None or not _command_exists(candidate.command):
            return
        if candidate.command in {c.command for c in result}:
            return
        result.append(candidate)

    for raw in (
        os.environ.get("SHREEOOS_BACKEND_CMD", ""),
        explicit_command,
    ):
        parts = _split(raw)
        if parts:
            add(
                Candidate(
                    command=parts,
                    cwd=os.environ.get("SHREEOOS_BACKEND_DIR") or None,
                    label=parts[0],
                )
            )

    for root in _roots():
        # A repo/venv install is the most reliable target; the desktop shell is
        # a fallback for users who installed it but not a separate backend.
        add(_python_candidate(root, api_url))
        add(_app_candidate(root / "ShreeOOS.exe"))

    return result


def _creation_flags() -> int:
    if os.name != "nt":
        return 0
    return (
        getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        | getattr(subprocess, "DETACHED_PROCESS", 0x00000008)
        | getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    )


def _spawn(candidate: Candidate, api_url: str) -> subprocess.Popen:
    env = os.environ.copy()
    env["SHREEOOS_HOST"] = "127.0.0.1"
    env["SHREEOOS_PORT"] = _port(api_url)
    env.setdefault("PYTHONUNBUFFERED", "1")
    cwd = candidate.cwd if candidate.cwd and Path(candidate.cwd).is_dir() else None
    return subprocess.Popen(
        list(candidate.command),
        cwd=cwd,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        close_fds=True,
        creationflags=_creation_flags(),
        start_new_session=os.name != "nt",
    )


def wait_until_healthy(api_url: str, timeout: float = 25.0, interval: float = 0.5) -> bool:
    deadline = time.monotonic() + max(1.0, timeout)
    while time.monotonic() < deadline:
        if is_healthy(api_url, timeout=min(1.5, interval + 0.5)):
            return True
        time.sleep(max(0.1, interval))
    return False


def ensure_backend(
    api_url: str,
    explicit_command: str = "",
    timeout: float = 25.0,
) -> BackendStatus:
    """Return a running backend, starting one candidate if needed.

    Never raises for a missing/unlaunchable backend: the UI needs a message it
    can display in the status bar, not an exception on a worker thread.
    """
    if is_healthy(api_url):
        return BackendStatus(True, False, "Backend is already running.")

    candidates = find_candidates(api_url, explicit_command)
    if not candidates:
        return BackendStatus(False, False, NO_BACKEND_MESSAGE)

    last_error = ""
    started_any = False
    for candidate in candidates:
        try:
            _spawn(candidate, api_url)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            last_error = str(exc)
            continue
        started_any = True
        if wait_until_healthy(api_url, timeout=timeout):
            return BackendStatus(
                True,
                True,
                f"Started backend: {candidate.label}",
                candidate.command,
            )
        last_error = f"Started {candidate.label}, but it did not become ready on {_api_root(api_url)}."

    if started_any:
        return BackendStatus(
            False,
            True,
            f"{last_error} Check the backend log, then press Refresh.",
        )
    detail = f" ({last_error})" if last_error else ""
    return BackendStatus(False, False, NO_BACKEND_MESSAGE + detail)
