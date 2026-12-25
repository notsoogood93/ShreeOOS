"""Playback ↔ transcript synchronisation (karaoke highlighting).

Pure logic: given a playback position, which word is *actively being
pronounced* right now? The semantics mirror YouTube-Shorts style captions:

* a word is highlighted only while ``start <= position < end`` — during a
  pause between sentences nothing is highlighted;
* a word is held across a *micro*-gap (<= 150 ms) before the next word so
  tightly-spaced speech does not flicker off between words;
* the next word is never highlighted early, and the previous word is not
  kept lit through a long silence;
* zero-duration words (Whisper sometimes emits ``end == start``) are given
  a small minimum duration so they can still be highlighted.

``PlaybackClock`` additionally protects the highlight from a media backend
whose reported position freezes (LibreOffice builds where the player
starts but ``getMediaTime()`` never advances): once the reported position
has not moved for a short grace period while playback is supposedly
running, the effective position is synthesised from a monotonic wall
clock anchored at the last trustworthy position. The highlight therefore
keeps moving in time with the audio even when the backend stalls.
"""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import replace

from .transcript import Transcript, Word

# Hold the previous word across gaps of at most this many seconds. Anything
# longer is a real pause and no word is highlighted (Shorts behaviour).
MICRO_GAP_HOLD = 0.15
MIN_WORD_DURATION = 0.08

# Backwards-compatible aliases (older code imported these names).
GAP_TOLERANCE = MICRO_GAP_HOLD
END_TOLERANCE = MICRO_GAP_HOLD


def _effective(word: Word) -> Word:
    """Return a copy whose interval is highlightable (end > start)."""
    if word.end > word.start:
        return word
    return replace(word, end=word.start + MIN_WORD_DURATION)


class WordIndex:
    def __init__(self, transcript: Transcript):
        self.transcript = transcript
        self.words: list[Word] = [
            _effective(w) for w in sorted(transcript.words, key=lambda w: (w.start, w.index))
        ]
        self.starts: list[float] = [w.start for w in self.words]
        self.segments = transcript.segments

    def __len__(self) -> int:
        return len(self.words)

    def _index_of(self, word: Word | None) -> int | None:
        if word is None:
            return None
        for i, candidate in enumerate(self.words):
            if candidate.index == word.index:
                return i
        return None

    def word_at(self, position: float) -> Word | None:
        """The word actively pronounced at ``position``, or ``None``.

        ``None`` means silence/a pause long enough that nothing should be
        highlighted.
        """
        if not self.words:
            return None
        try:
            position = float(position)
        except (TypeError, ValueError):
            return None
        if position < self.words[0].start:
            return None
        idx = bisect_right(self.starts, position) - 1
        if idx < 0:
            return None
        # Containing interval wins; check the latest-started word first so
        # overlapping Whisper timings resolve to the later word.
        for j in (idx, idx - 1):
            if 0 <= j < len(self.words):
                word = self.words[j]
                if word.start <= position < word.end:
                    return word
        candidate = self.words[idx]
        # Micro-gap hold: previous word stays lit only until the next word
        # starts, and only when that gap is tiny (same breath). A longer
        # pause clears the highlight entirely.
        if idx + 1 < len(self.words):
            nxt = self.words[idx + 1]
            gap = nxt.start - candidate.end
            if 0.0 <= gap <= MICRO_GAP_HOLD and position < nxt.start:
                return candidate
            return None
        # Last word: brief tail so its highlight does not blink off early.
        if position - candidate.end < MICRO_GAP_HOLD:
            return candidate
        return None

    def index_at(self, position: float) -> int | None:
        word = self.word_at(position)
        return None if word is None else word.index

    def caption_at(self, position: float, before: int = 4, after: int = 7) -> str:
        """Shorts-style one-line preview: ``… prev ▶active next …``.

        Used by the panel so the user sees the active word immediately on
        Play — even before the transcript has been inserted into the
        document. During a pause the upcoming words are shown after an
        ellipsis and no word is marked active.
        """
        if not self.words:
            return ""
        active = self.word_at(position)
        if active is not None:
            anchor = self._index_of(active)
        else:
            # Next unspoken word (or the last word once everything passed).
            try:
                pos_now = float(position)
            except (TypeError, ValueError):
                return ""
            anchor = bisect_right(self.starts, pos_now)
            if anchor >= len(self.words):
                anchor = len(self.words) - 1
        assert anchor is not None
        lo = max(0, anchor - before)
        hi = min(len(self.words), anchor + after + 1)
        parts: list[str] = []
        if lo > 0:
            parts.append("…")
        for i in range(lo, hi):
            text = self.words[i].text
            if active is not None and i == anchor:
                parts.append(f"▶ {text}")
            else:
                parts.append(text)
        if hi < len(self.words):
            parts.append("…")
        return " ".join(parts)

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


class PlaybackClock:
    """Effective playback position that survives a frozen media backend.

    Feed it the player's reported position plus a monotonic timestamp on
    every UI tick. While the reported position advances (or jumps, e.g. a
    seek) it is trusted verbatim. If it stops moving while playback is
    supposed to be running, positions are synthesised from the wall clock
    anchored at the last trustworthy sample — so highlighting keeps pace
    with the audio instead of freezing on the first word.
    """

    STALL_AFTER = 0.8  # seconds without movement before synthesising

    def __init__(self) -> None:
        self.reset()

    def reset(self, position: float = 0.0, now: float | None = None) -> None:
        self._anchor_pos = float(position or 0.0)
        self._anchor_now = now
        self._last_reported: float | None = None
        self._last_move_now: float | None = None
        self.stalled = False

    def seek(self, position: float, now: float | None = None) -> None:
        self.reset(position, now=now)
        self._last_reported = float(position or 0.0)

    def observe(self, reported: float, now: float, playing: bool = True) -> float:
        try:
            reported = float(reported)
        except (TypeError, ValueError):
            reported = self._anchor_pos
        if not playing or now is None:
            self.stalled = False
            self._anchor_pos = reported
            self._anchor_now = now
            self._last_reported = reported
            self._last_move_now = now
            return reported
        if self._last_reported is None or abs(reported - self._last_reported) > 1e-3:
            # Position moved (normal advance or a seek jump): re-anchor.
            self._anchor_pos = reported
            self._anchor_now = now
            self._last_move_now = now
            self._last_reported = reported
            self.stalled = False
            return reported
        # Reported position is frozen.
        if self._last_move_now is not None and now - self._last_move_now >= self.STALL_AFTER:
            self.stalled = True
            return self._anchor_pos + max(0.0, now - (self._anchor_now or now))
        return reported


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

    def caption_at(self, position: float) -> str:
        return self.index.caption_at(position)

    def seek_position(self, word_index: int) -> float:
        word = self.index.word_by_index(word_index)
        return 0.0 if word is None else max(0.0, word.start - 0.05)
