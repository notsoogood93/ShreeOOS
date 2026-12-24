"""Playback ↔ transcript synchronisation.

Pure logic: given a playback position, which word is active? Tolerates small
gaps between words (Whisper often leaves 50–300 ms) and clamps at boundaries.
"""

from __future__ import annotations

from bisect import bisect_right

from .transcript import Transcript, Word

GAP_TOLERANCE = 0.75
END_TOLERANCE = 0.5


class WordIndex:
    def __init__(self, transcript: Transcript):
        self.transcript = transcript
        self.words: list[Word] = sorted(transcript.words, key=lambda w: (w.start, w.index))
        self.starts: list[float] = [w.start for w in self.words]
        self.segments = transcript.segments

    def __len__(self) -> int:
        return len(self.words)

    def word_at(self, position: float) -> Word | None:
        if not self.words:
            return None
        try:
            position = float(position)
        except (TypeError, ValueError):
            return None
        if position < self.words[0].start - GAP_TOLERANCE:
            return None
        idx = bisect_right(self.starts, position) - 1
        if idx < 0:
            idx = 0
        candidate = self.words[idx]
        if candidate.start <= position <= candidate.end:
            return candidate
        # In a gap: highlight the previous word only for a short gap.
        if position < candidate.start:
            prev = self.words[idx - 1] if idx > 0 else None
            if prev is not None and position - prev.end <= GAP_TOLERANCE:
                return prev
            return None
        # After this word's end: if it is the last word, allow a short tail.
        if idx == len(self.words) - 1 and position - candidate.end <= END_TOLERANCE:
            return candidate
        nxt = self.words[idx + 1] if idx + 1 < len(self.words) else None
        if nxt is not None and nxt.start - position <= GAP_TOLERANCE:
            return candidate
        return None

    def index_at(self, position: float) -> int | None:
        word = self.word_at(position)
        return None if word is None else word.index

    def segment_at(self, position: float):
        for seg in self.segments:
            if seg.start <= position <= seg.end:
                return seg
        # nearest segment
        if not self.segments:
            return None
        return min(self.segments, key=lambda s: abs(((s.start + s.end) / 2.0) - position))

    def next_start(self, index: int) -> float:
        for word in self.words:
            if word.index > index:
                return word.start
        return self.transcript.effective_duration()

    def previous_start(self, index: int) -> float:
        prev = None
        for word in self.words:
            if word.index >= index:
                break
            prev = word
        return prev.start if prev is not None else 0.0

    def word_by_index(self, index: int) -> Word | None:
        for word in self.words:
            if word.index == index:
                return word
        return None


class PlaybackSync:
    """Small state machine used by the dialog/timer."""

    def __init__(self, transcript: Transcript, on_change=None):
        self.index = WordIndex(transcript)
        self.on_change = on_change
        self.current: Word | None = None

    def reset(self) -> None:
        self.current = None

    def tick(self, position: float) -> Word | None:
        word = self.index.word_at(position)
        if (word is None and self.current is not None) or (
            word is not None and (self.current is None or word.index != self.current.index)
        ):
            self.current = word
            if self.on_change is not None:
                self.on_change(word)
        return word

    def seek_position(self, word_index: int) -> float:
        word = self.index.word_by_index(word_index)
        return 0.0 if word is None else max(0.0, word.start - 0.05)
