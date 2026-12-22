import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engines import audio_engine  # noqa: E402
from utils.exceptions import AudioEngineError, AudioFileNotFoundError, UnsupportedFormatError  # noqa: E402


def _write_wav(path: Path, duration: float = 1.0, sample_rate: int = 8000, channels: int = 1) -> Path:
    n_frames = int(duration * sample_rate)
    block_align = channels * 2
    data = b""
    for i in range(n_frames):
        value = int(16000 * (i % 100) / 100)  # ramping tone-ish
        for _ in range(channels):
            data += struct.pack("<h", value if value >= 0 else -value)
    byte_rate = sample_rate * block_align
    fmt = struct.pack("<HHIIHH", 1, channels, sample_rate, byte_rate, block_align, 16)
    header = (
        b"RIFF"
        + struct.pack("<I", 36 + len(data))
        + b"WAVEfmt "
        + struct.pack("<I", 16)
        + fmt
        + b"data"
        + struct.pack("<I", len(data))
    )
    path.write_bytes(header + data)
    return path


def test_metadata_waveform_round_trip(tmp_path):
    wav = _write_wav(tmp_path / "tone.wav", duration=2.0, sample_rate=8000, channels=1)
    meta = audio_engine.get_metadata(str(wav))
    assert meta["duration_seconds"] == pytest.approx(2.0, abs=0.05)
    assert meta["sample_rate"] == 8000
    assert meta["channels"] == 1

    wave = audio_engine.get_waveform(str(wav), width=100)
    assert wave["width"] == 100
    assert len(wave["peaks"]) == 100
    assert all(0.0 <= p <= 1.0 for p in wave["peaks"])
    assert any(p > 0.0 for p in wave["peaks"])  # not an empty/flat waveform


def test_missing_file_raises():
    with pytest.raises(AudioFileNotFoundError):
        audio_engine.get_metadata("/does/not/exist.wav")


def test_unsupported_extension_raises(tmp_path):
    bad = tmp_path / "file.txt"
    bad.write_text("not audio")
    with pytest.raises(UnsupportedFormatError):
        audio_engine.get_metadata(str(bad))


def test_rejects_non_wav_audio_without_ffmpeg(tmp_path, monkeypatch):
    # Simulate ffmpeg absence even if the machine HAS it, by pointing at a
    # nonexistent binary.
    import config
    monkeypatch.setattr(config.settings, "ffprobe_bin", "/nonexistent/ffprobe")
    monkeypatch.setattr(config.settings, "ffmpeg_bin", "/nonexistent/ffmpeg")
    mp3 = tmp_path / "fake.mp3"
    mp3.write_bytes(b"\xff\xfb" + b"\x00" * 100)
    with pytest.raises(AudioEngineError):
        audio_engine.get_metadata(str(mp3))
