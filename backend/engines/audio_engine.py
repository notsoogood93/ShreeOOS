"""Audio inspection and waveform peak computation.

Strategy:
  - .wav files: parsed directly in pure Python (no ffmpeg required).
  - other formats: ffprobe / ffmpeg must be on PATH. A structured error is
    returned with a clear message when they are unavailable.

Nothing here reads the internet.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from config import settings
from utils.exceptions import (
    AudioEngineError,
    AudioFileNotFoundError,
    UnsupportedFormatError,
)

SUPPORTED = {".wav", ".mp3", ".flac", ".m4a", ".ogg", ".opus", ".aac", ".wma"}

# ---------------------------------------------------------------------------
# ffprobe path
# ---------------------------------------------------------------------------

def _ffprobe(path: Path) -> dict:
    if not shutil.which(settings.ffprobe_bin):
        raise AudioEngineError(
            "ffprobe is not available. The ffmpeg suite is not on PATH. "
            "Install ffmpeg, then retry (or use a .wav file, which works without it)."
        )
    proc = subprocess.run(
        [
            settings.ffprobe_bin,
            "-v", "error",
            "-print_format", "json",
            "-show_format",
            "-show_streams",
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        raise AudioEngineError("Could not read audio metadata. The file may be corrupt or unsupported.")
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise AudioEngineError("Audio metadata could not be parsed.") from None


def _ffprobe_metadata(path: Path) -> dict:
    info = _ffprobe(path)
    streams = info.get("streams") or []
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    if not audio_streams:
        raise AudioEngineError("No audio stream found in this file.")
    stream = audio_streams[0]
    fmt = info.get("format") or {}
    return {
        "duration_seconds": float(fmt.get("duration") or stream.get("duration") or 0.0),
        "sample_rate": int(stream.get("sample_rate") or 0),
        "channels": int(stream.get("channels") or 0),
        "format_name": str(fmt.get("format_name") or path.suffix.lstrip(".")),
    }


# ---------------------------------------------------------------------------
# Pure-Python WAV parser (no external dependencies)
# ---------------------------------------------------------------------------

def _read_wav_structure(path: Path) -> dict:
    """Parse a PCM .wav file and return metadata + samples."""
    data = Path(path).read_bytes()
    if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        raise UnsupportedFormatError("Not a RIFF/WAVE file.")

    pos = 12
    fmt = None
    audio_data = None
    while pos < len(data):
        if pos + 8 > len(data):
            break
        chunk_id = data[pos:pos + 4]
        chunk_size = int.from_bytes(data[pos + 4:pos + 8], "little")
        payload = data[pos + 8: pos + 8 + chunk_size]
        if chunk_id == b"fmt ":
            if chunk_size < 16:
                raise UnsupportedFormatError("Malformed WAV format chunk.")
            audio_format, channels, sample_rate, _byte_rate, _block_align, bits = (
                int.from_bytes(payload[0:2], "little"),
                int.from_bytes(payload[2:4], "little"),
                int.from_bytes(payload[4:8], "little"),
                int.from_bytes(payload[8:12], "little"),
                int.from_bytes(payload[12:14], "little"),
                int.from_bytes(payload[14:16], "little"),
            )
            if audio_format != 1:  # 1 == PCM
                raise UnsupportedFormatError(
                    f"WAV is not plain PCM (format tag {audio_format}). Convert it to PCM first."
                )
            fmt = {"channels": channels, "sample_rate": sample_rate, "bits": bits}
        elif chunk_id == b"data":
            audio_data = payload
        pos += 8 + chunk_size + (chunk_size % 2)  # chunks are padded to even

    if fmt is None or audio_data is None:
        raise UnsupportedFormatError("WAV is missing a format or data chunk.")

    return {"fmt": fmt, "audio_data": audio_data}


def _wav_peaks(path: Path, width: int) -> dict:
    parsed = _read_wav_structure(path)
    fmt = parsed["fmt"]
    channels = fmt["channels"]
    bits = fmt["bits"]
    sample_rate = fmt["sample_rate"]
    bytes_per_sample = bits // 8
    total_bytes = len(parsed["audio_data"])
    frame_bytes = bytes_per_sample * channels
    total_frames = total_bytes // frame_bytes if frame_bytes else 0
    if total_frames == 0:
        raise AudioEngineError("WAV has no audio frames.")

    # Downsample: divide frames into `width` buckets and take max abs value.
    buckets = width
    frames_per_bucket = max(1, total_frames // buckets)
    peaks: list[float] = []
    raw = parsed["audio_data"]

    for bucket in range(buckets):
        start = bucket * frames_per_bucket
        end = min(start + frames_per_bucket, total_frames)
        if start >= end:
            peaks.append(0.0)
            continue
        max_abs = 0.0
        # step through frames (simple, correct; files are usually small)
        for frame_idx in range(start, end):
            offset = frame_idx * frame_bytes
            for ch in range(channels):
                c_off = offset + ch * bytes_per_sample
                if c_off + bytes_per_sample > total_bytes:
                    continue
                if bits == 16:
                    value = int.from_bytes(raw[c_off:c_off + 2], "little", signed=True) / 32768.0
                elif bits == 32:
                    value = int.from_bytes(raw[c_off:c_off + 4], "little", signed=True) / 2147483648.0
                elif bits == 8:
                    value = (raw[c_off] - 128) / 128.0
                else:
                    value = 0.0
                    break
                if abs(value) > max_abs:
                    max_abs = abs(value)
        peaks.append(min(1.0, max_abs))

    duration = total_frames / sample_rate if sample_rate else 0.0
    return {
        "duration_seconds": duration,
        "sample_rate": sample_rate,
        "channels": channels,
        "format_name": "wav",
        "peaks": peaks,
    }


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def validate_path(path: str) -> Path:
    p = Path(path)
    if not p.exists():
        raise AudioFileNotFoundError("Audio file not found.")
    if not p.is_file():
        raise AudioEngineError("Path is not a file.")
    if p.suffix.lower() not in SUPPORTED:
        raise UnsupportedFormatError(
            f"Unsupported format '{p.suffix.lower() or '(none)'}'. Supported: {', '.join(sorted(SUPPORTED))}."
        )
    return p


def get_metadata(path: str) -> dict:
    p = validate_path(path)
    if p.suffix.lower() == ".wav":
        parsed = _read_wav_structure(p)
        fmt = parsed["fmt"]
        total_frames = (
            len(parsed["audio_data"]) // (fmt["channels"] * (fmt["bits"] // 8))
            if fmt["channels"] and fmt["bits"] else 0
        )
        duration = total_frames / fmt["sample_rate"] if fmt["sample_rate"] else 0.0
        return {
            "path": str(p),
            "duration_seconds": duration,
            "sample_rate": fmt["sample_rate"],
            "channels": fmt["channels"],
            "format_name": "wav",
        }
    info = _ffprobe_metadata(p)
    info["path"] = str(p)
    return info


def get_waveform(path: str, width: int = 800) -> dict:
    p = validate_path(path)
    width = max(1, min(width, settings.waveform_max_width))
    if p.suffix.lower() == ".wav":
        data = _wav_peaks(p, width)
        data["path"] = str(p)
        data["width"] = width
        return data
    # Non-WAV: decode to mono 16-bit PCM via ffmpeg and downsample.
    if not shutil.which(settings.ffmpeg_bin):
        raise AudioEngineError(
            "Waveform peaks for this format require ffmpeg. Install ffmpeg, then retry "
            "(or use a .wav file, which works without it)."
        )
    meta = _ffprobe_metadata(p)
    decoded = subprocess.run(
        [
            settings.ffmpeg_bin, "-v", "error",
            "-i", str(p),
            "-ac", "1",
            "-ar", "8000",
            "-f", "s16le",
            "-",
        ],
        capture_output=True,
        timeout=300,
    )
    if decoded.returncode != 0 or not decoded.stdout:
        raise AudioEngineError("Could not decode this audio file. It may be corrupt or unsupported.")
    raw = decoded.stdout
    frames = len(raw) // 2
    buckets = width
    frames_per_bucket = max(1, frames // buckets)
    peaks: list[float] = []
    for bucket in range(buckets):
        start = bucket * frames_per_bucket
        end = min(start + frames_per_bucket, frames)
        max_abs = 0.0
        chunk = raw[start * 2:end * 2]
        for i in range(0, len(chunk) - 1, 2):
            value = int.from_bytes(chunk[i:i + 2], "little", signed=True) / 32768.0
            if abs(value) > max_abs:
                max_abs = abs(value)
        peaks.append(min(1.0, max_abs))
    return {
        "path": str(p),
        "width": width,
        "peaks": peaks,
        "duration_seconds": meta["duration_seconds"],
        "sample_rate": meta["sample_rate"],
    }
