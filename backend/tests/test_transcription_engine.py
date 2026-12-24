"""Whisper engine must not depend on ffprobe for valid compressed audio."""
from __future__ import annotations

import sys
import types

from config import settings
from engines import transcription_engine


class _Word:
    start = 0.0
    end = 0.5
    word = " नमः"
    probability = 0.9


class _Segment:
    start = 0.0
    end = 0.5
    text = " नमः"
    words = [_Word()]


class _Info:
    language = "sa"
    duration = 0.5


class _Model:
    def __init__(self, *args, **kwargs):
        pass

    def transcribe(self, *args, **kwargs):
        return iter([_Segment()]), _Info()


def test_compressed_audio_does_not_call_ffprobe(tmp_path, monkeypatch):
    model_dir = tmp_path / "whisper-small"
    model_dir.mkdir()
    (model_dir / "config.json").write_text("{}", encoding="utf-8")
    monkeypatch.setattr(settings, "models_dir", tmp_path)
    monkeypatch.setitem(sys.modules, "faster_whisper", types.SimpleNamespace(WhisperModel=_Model))

    def no_ffprobe(*args, **kwargs):
        raise AssertionError("get_metadata/ffprobe must not be used for transcription")

    monkeypatch.setattr("engines.audio_engine.get_metadata", no_ffprobe)
    engine = transcription_engine.WhisperTranscriptionEngine()
    result = engine.transcribe("/tmp/anything.mp3", model_size="small", language="sa")
    assert result.language == "sa"
    assert result.duration_seconds == 0.5
    assert result.segments[0].text == "नमः"


def test_pyav_19_is_reported_as_incompatible(monkeypatch):
    monkeypatch.setitem(sys.modules, "faster_whisper", types.SimpleNamespace())
    monkeypatch.setitem(sys.modules, "av", types.SimpleNamespace(__version__="19.1.0"))
    ok, reason = transcription_engine.WhisperTranscriptionEngine().is_available()
    assert ok is False
    assert "PyAV 19" in reason
    assert "av<19" in reason


def test_pyav_18_is_accepted(monkeypatch):
    monkeypatch.setitem(sys.modules, "faster_whisper", types.SimpleNamespace())
    monkeypatch.setitem(sys.modules, "av", types.SimpleNamespace(__version__="18.1.1"))
    ok, _ = transcription_engine.WhisperTranscriptionEngine().is_available()
    assert ok is True
