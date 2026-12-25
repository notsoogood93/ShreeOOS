"""Audio playback adapters.

Primary backend: LibreOffice's own ``com.sun.star.media`` player, which gives
us ``getMediaTime`` for accurate highlighting. If the platform build lacks a
media backend we fall back to ffplay/mpv/VLC, tracking position with a
monotonic clock. The fallback can seek and stop; pause is implemented as
stop+remember-position (external players do not expose a portable pause IPC).
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import uno

from .errors import PlaybackError

_MEDIA_MANAGER = "com.sun.star.media.Manager"


class Player:
    backend = "none"
    available = False

    def play(self, position: float | None = None) -> None:
        raise PlaybackError("No audio backend is available.")

    def pause(self) -> None:
        pass

    def stop(self) -> None:
        pass

    def seek(self, position: float) -> None:
        pass

    def position(self) -> float:
        return 0.0

    def duration(self) -> float:
        return 0.0

    def is_playing(self) -> bool:
        return False

    def close(self) -> None:
        self.stop()


class NullPlayer(Player):
    backend = "silent"
    available = False


class UnoMediaPlayer(Player):
    backend = "libreoffice-media"
    available = True

    def __init__(self, ctx, audio_path: str, duration: float = 0.0):
        self.ctx = ctx
        self.audio_path = str(audio_path)
        self._duration_hint = float(duration or 0.0)
        self._player = None
        self._playing = False
        self._position = 0.0
        try:
            manager = ctx.ServiceManager.createInstanceWithContext(_MEDIA_MANAGER, ctx)
            if not hasattr(manager, "createPlayer"):
                raise PlaybackError("LibreOffice media manager has no createPlayer().")
            url = uno.systemPathToFileUrl(str(Path(audio_path).expanduser().resolve()))
            self._player = manager.createPlayer(url)
            if self._player is None:
                raise PlaybackError("LibreOffice could not create a media player.")
        except PlaybackError:
            raise
        except Exception as exc:
            raise PlaybackError(f"LibreOffice media player is unavailable: {exc}") from exc

    def play(self, position: float | None = None) -> None:
        if self._player is None:
            raise PlaybackError("Media player is not initialised.")
        try:
            if position is not None:
                self.seek(position)
            self._player.start()
            self._playing = True
        except Exception as exc:
            raise PlaybackError(f"Could not start audio playback: {exc}") from exc

    def pause(self) -> None:
        if self._player is None:
            return
        try:
            self._position = self.position()
            self._player.pause()
        except Exception:
            pass
        self._playing = False

    def stop(self) -> None:
        if self._player is None:
            return
        try:
            self._player.stop()
            self._player.setMediaTime(0.0)
        except Exception:
            pass
        self._playing = False
        self._position = 0.0

    def seek(self, position: float) -> None:
        if self._player is None:
            return
        try:
            self._player.setMediaTime(max(0.0, float(position)))
            self._position = max(0.0, float(position))
        except Exception as exc:
            raise PlaybackError(f"Could not seek audio: {exc}") from exc

    def _raw_position(self) -> float:
        if self._player is not None:
            try:
                return max(0.0, float(self._player.getMediaTime()))
            except Exception:
                pass
        return self._position

    def position(self) -> float:
        value = self._raw_position()
        self._position = value
        # The XPlayer API has no "is playing" query and our flag stays set
        # after the media ends; report not-playing once the end is reached
        # so callers stop the highlight instead of leaving it frozen.
        dur = self.duration()
        if self._playing and dur > 0 and value >= dur:
            self._playing = False
        return value

    def duration(self) -> float:
        if self._player is not None:
            try:
                value = float(self._player.getDuration())
                if value > 0:
                    return value
            except Exception:
                pass
        return self._duration_hint

    def is_playing(self) -> bool:
        return self._playing

    def close(self) -> None:
        self.stop()
        self._player = None


class ExternalPlayer(Player):
    backend = "external"
    available = True

    def __init__(self, executable: str, audio_path: str, duration: float = 0.0):
        self.executable = executable
        self.audio_path = str(audio_path)
        self._duration_hint = float(duration or 0.0)
        self._proc: subprocess.Popen | None = None
        self._offset = 0.0
        self._started_at = 0.0
        self._playing = False
        self.backend = Path(executable).stem

    def _close_proc(self) -> None:
        if self._proc is not None:
            try:
                self._proc.terminate()
                self._proc.wait(timeout=1.0)
            except Exception:
                try:
                    self._proc.kill()
                except Exception:
                    pass
            self._proc = None

    def _command(self, position: float) -> list[str]:
        name = Path(self.executable).stem.lower()
        pos = f"{max(0.0, position):.3f}"
        if name.startswith("ffplay"):
            return [
                self.executable,
                "-nodisp",
                "-autoexit",
                "-loglevel",
                "quiet",
                "-ss",
                pos,
                "-i",
                self.audio_path,
            ]
        if name.startswith("mpv"):
            return [self.executable, "--no-video", "--really-quiet", f"--start={pos}", self.audio_path]
        if name.startswith("cvlc") or name.startswith("vlc"):
            return [self.executable, "--play-and-exit", "--quiet", f"--start-time={pos}", self.audio_path]
        if name.startswith("mplayer"):
            return [self.executable, "-really-quiet", "-ss", pos, self.audio_path]
        return [self.executable, self.audio_path]

    def play(self, position: float | None = None) -> None:
        self._close_proc()
        if position is not None:
            self._offset = max(0.0, float(position))
        kwargs = {}
        if sys.platform.startswith("win"):
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        try:
            self._proc = subprocess.Popen(
                self._command(self._offset),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                **kwargs,
            )
        except OSError as exc:
            raise PlaybackError(f"Could not launch {Path(self.executable).name}: {exc}") from exc
        self._started_at = time.monotonic()
        self._playing = True

    def pause(self) -> None:
        self._offset = self.position()
        self._close_proc()
        self._playing = False

    def stop(self) -> None:
        self._close_proc()
        self._offset = 0.0
        self._playing = False

    def seek(self, position: float) -> None:
        position = max(0.0, float(position))
        if self._playing:
            self._offset = position
            self.play(position)
        else:
            self._offset = position

    def position(self) -> float:
        if self._playing and self._proc is not None:
            if self._proc.poll() is not None:
                self._playing = False
                self._offset = self._duration_hint or self._offset
                return self._offset
            return self._offset + (time.monotonic() - self._started_at)
        return self._offset

    def duration(self) -> float:
        return self._duration_hint

    def is_playing(self) -> bool:
        if self._proc is not None and self._proc.poll() is not None:
            self._playing = False
        return self._playing

    def close(self) -> None:
        self.stop()


def find_external_player() -> str | None:
    override = os.environ.get("SHREEOOS_PLAYER")
    if override:
        found = shutil.which(override) or (override if Path(override).exists() else None)
        if found:
            return found
    for candidate in ("ffplay", "mpv", "cvlc", "vlc", "mplayer"):
        found = shutil.which(candidate)
        if found:
            return found
    return None


def create_external_player(audio_path: str, duration: float = 0.0) -> Player | None:
    """An ffplay/mpv/VLC-backed player, or ``None`` if none is installed.

    Used as a runtime fallback when LibreOffice's media player was created
    successfully but its reported position never advances (a common build
    failure): creation succeeds, playback is silent/frozen, and only the
    stalled position gives it away.
    """
    path = Path(str(audio_path or "")).expanduser()
    if not path.exists() or not path.is_file():
        return None
    external = find_external_player()
    if not external:
        return None
    return ExternalPlayer(external, str(path), duration)


def create_player(ctx, audio_path: str, duration: float = 0.0) -> Player:
    path = Path(str(audio_path or "")).expanduser()
    if not path.exists() or not path.is_file():
        raise PlaybackError(
            "Audio file is not available locally. Start ShreeOOS with access to the "
            "original audio file, or open a transcript that includes one."
        )
    try:
        return UnoMediaPlayer(ctx, str(path), duration)
    except PlaybackError:
        external = find_external_player()
        if external:
            return ExternalPlayer(external, str(path), duration)
        raise
