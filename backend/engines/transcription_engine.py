"""Transcription engines.

Two engines, selected by SHREEOOS_TRANSCRIPTION_ENGINE:
  - "whisper" (default): real faster-whisper engine. Requires the optional
    faster-whisper dependency and a model directory under settings.models_dir.
    Fails honestly — never fabricates a transcript.
  - "fake": deterministic, dependency-free engine for tests and dev. Produces
    a plausible-looking transcript from the audio path and duration. NEVER
    select it in production.

The engine is injected via get_engine() so the worker uses whichever the
current environment resolves to.
"""
from __future__ import annotations

import os
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from config import settings
from utils.exceptions import AudioEngineError


@dataclass
class Word:
    start: float
    end: float
    text: str
    confidence: float | None = None


@dataclass
class Segment:
    start: float
    end: float
    text: str


@dataclass
class TranscriptionResult:
    language: str
    segments: list[Segment] = field(default_factory=list)
    words: list[Word] = field(default_factory=list)
    duration_seconds: float = 0.0


class EngineUnavailableError(AudioEngineError):
    """Raised when the requested engine cannot run in this environment."""


class TranscriptionEngine:
    name = "abstract"

    def is_available(self) -> tuple[bool, str]:
        raise NotImplementedError

    def transcribe(
        self,
        audio_path: str,
        model_size: str = "tiny",
        language: str = "auto",
        on_progress: Callable[[float], None] | None = None,
    ) -> TranscriptionResult:
        raise NotImplementedError


def _fake_word_conf(i: int, j: int) -> float:
    # deterministic pseudo-random in [0.80, 0.99]
    return 0.80 + ((i * 31 + j * 11) % 17) / 100.0


def _fake_words_for(duration: float, language: str = "en") -> tuple[list[Segment], list[Word]]:
    segments: list[Segment] = []
    words: list[Word] = []
    if duration <= 0:
        return segments, words
    segment_len = 8.0
    n_segments = max(1, int(duration / segment_len) + 1)
    pools = {
        "mr": [
            "मराठी", "भाषा", "आहे", "आणि", "ती", "खूप", "सुंदर", "वाटते",
            "श्री", "गणेशाय", "नमः", "संस्कृतम्", "अमृतस्य", "पुत्राः", "आज", "उद्या",
        ],
        "sa": [
            "श्री", "गणेशाय", "नमः", "संस्कृतम्", "अमृतस्य", "पुत्राः", "विद्या", "ददाति",
            "सत्यम्", "एव", "जयते", "धर्म", "रक्षति", "रक्षितः", "ॐ", "नमः",
        ],
    }
    word_pool = pools.get(language, [
        "the", "quick", "brown", "fox", "jumps", "over", "the", "lazy",
        "dog", "in", "a", "quiet", "room", "today", "morning", "light",
    ])
    for i in range(n_segments):
        s_start = i * segment_len
        s_end = min(duration, s_start + segment_len)
        if s_end <= s_start:
            continue
        n_words = max(4, int((s_end - s_start) * 2.0))
        seg_words: list[Word] = []
        for j in range(n_words):
            w_start = s_start + (j / n_words) * (s_end - s_start)
            w_end = s_start + ((j + 1) / n_words) * (s_end - s_start)
            word = word_pool[(i * 7 + j) % len(word_pool)]
            conf = _fake_word_conf(i, j)
            seg_words.append(Word(start=w_start, end=w_end, text=word, confidence=conf))
        segments.append(Segment(start=s_start, end=s_end, text=" ".join(w.text for w in seg_words)))
        words.extend(seg_words)
    return segments, words


class FakeTranscriptionEngine(TranscriptionEngine):
    """Deterministic, offline, dependency-free engine for tests and dev."""

    name = "fake"

    def is_available(self) -> tuple[bool, str]:
        return True, "Fake engine ready"

    def transcribe(
        self,
        audio_path: str,
        model_size: str = "tiny",
        language: str = "auto",
        on_progress: Callable[[float], None] | None = None,
    ) -> TranscriptionResult:
        from engines.audio_engine import get_metadata

        meta = get_metadata(audio_path)
        duration = meta["duration_seconds"]
        lang = "en" if language == "auto" else language
        segments, words = _fake_words_for(duration, lang if lang in ("mr", "sa") else "en")
        if on_progress is not None:
            for w in words:
                on_progress(min(1.0, w.end / max(duration, 0.01)))
        return TranscriptionResult(
            language=lang,
            segments=segments,
            words=words,
            duration_seconds=duration,
        )


class WhisperTranscriptionEngine(TranscriptionEngine):
    """Real faster-whisper engine. Honest about what it needs."""

    name = "whisper"

    def is_available(self) -> tuple[bool, str]:
        try:
            import faster_whisper  # noqa: F401
        except ImportError:
            return False, (
                "The optional faster-whisper dependency is not installed. "
                "Install it (pip install -r requirements-model.txt) to enable transcription."
            )
        try:
            import av

            major = int(str(av.__version__).split(".", 1)[0])
        except (ImportError, ValueError, AttributeError):
            major = 0
        if major >= 19:
            return False, (
                "PyAV 19 is incompatible with faster-whisper 1.2.1 (it removed "
                "av.open(metadata_errors=...)). Run: "
                ".venv\\Scripts\\pip install \"av<19\" and restart the backend."
            )
        return True, "faster-whisper importable"

    def _model_dir(self, model_size: str) -> Path:
        return settings.models_dir / f"whisper-{model_size}"

    def _model_present(self, model_size: str) -> bool:
        d = self._model_dir(model_size)
        if not d.exists():
            return False
        return any(d.glob("*.bin")) or (d / "config.json").exists()

    def transcribe(
        self,
        audio_path: str,
        model_size: str = "tiny",
        language: str = "auto",
        on_progress: Callable[[float], None] | None = None,
    ) -> TranscriptionResult:
        from faster_whisper import WhisperModel

        ok, reason = self.is_available()
        if not ok:
            raise EngineUnavailableError(reason)

        if not self._model_present(model_size):
            raise EngineUnavailableError(
                f"Whisper model '{model_size}' is not installed in {self._model_dir(model_size)}. "
                "Install it once from your machine with internet access, then transcribe offline."
            )
        if language not in ("auto", "en") and model_size.endswith(".en"):
            raise EngineUnavailableError(
                f"Model '{model_size}' is English-only. Choose a multilingual model "
                "(tiny, base, small, medium, large-v3, large-v3-turbo) for Marathi, "
                "Sanskrit, or other languages."
            )

        model = WhisperModel(str(self._model_dir(model_size)), device="cpu", compute_type="int8")
        segments_iter, info = model.transcribe(
            audio_path,
            language=None if language == "auto" else language,
            vad_filter=True,
            word_timestamps=True,
            beam_size=5,
        )
        # faster-whisper decodes through PyAV, so MP3/M4A do not need system
        # ffmpeg for transcription. Do not call the ffprobe-based metadata
        # helper here; it would reject valid files on machines without ffmpeg.
        duration = float(getattr(info, "duration", 0.0) or 0.0)

        segments: list[Segment] = []
        words: list[Word] = []
        for segment in segments_iter:
            text = (segment.text or "").strip()
            segments.append(Segment(start=segment.start, end=segment.end, text=text))
            for w in (segment.words or []):
                words.append(
                    Word(
                        start=w.start,
                        end=w.end,
                        text=(w.word or "").strip(),
                        confidence=None if w.probability is None else float(w.probability),
                    )
                )
            if on_progress is not None and duration > 0:
                on_progress(min(0.95, segment.end / duration))

        return TranscriptionResult(
            language=getattr(info, "language", "auto") or "auto",
            segments=segments,
            words=words,
            duration_seconds=segments[-1].end if segments else duration,
        )


def get_engine() -> TranscriptionEngine:
    choice = os.environ.get("SHREEOOS_TRANSCRIPTION_ENGINE", "whisper").strip().lower()
    if choice == "fake":
        return FakeTranscriptionEngine()
    return WhisperTranscriptionEngine()


ENGINE_ENV = "SHREEOOS_TRANSCRIPTION_ENGINE"
