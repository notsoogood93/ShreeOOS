from shreeoos_writer.sync import PlaybackClock, PlaybackSync, WordIndex
from shreeoos_writer.transcript import Segment, Transcript, Word


def _transcript():
    words = [
        Word(0, 0.0, 1.0, "one", 0.9, 0, 0),
        Word(1, 1.1, 2.0, "two", 0.9, 0, 1),
        Word(2, 3.0, 4.0, "three", 0.9, 1, 0),
    ]
    return Transcript(
        duration=4.0,
        segments=[
            Segment(0, 0.0, 2.0, "one two", words[:2]),
            Segment(1, 3.0, 4.0, "three", words[2:]),
        ],
    )


def test_word_at_boundaries_and_gaps():
    index = WordIndex(_transcript())
    assert index.word_at(-1.0) is None
    assert index.word_at(0.5).text == "one"
    assert index.word_at(1.0).text == "one"  # micro-gap (100 ms) -> hold previous
    assert index.word_at(1.05).text == "one"  # still inside the 100 ms gap
    # A 1 s pause between sentences: nothing is being pronounced, so no
    # word is highlighted (Shorts-style); the previous word must not
    # stay lit through the silence.
    assert index.word_at(2.5) is None
    assert index.word_at(2.95) is None  # next word is never pre-highlighted
    assert index.word_at(3.0).text == "three"
    assert index.word_at(3.5).text == "three"
    assert index.word_at(4.05).text == "three"  # brief tail hold
    assert index.word_at(5.0) is None


def test_word_at_before_first_word():
    words = [Word(0, 2.0, 3.0, "late", 0.9, 0, 0)]
    index = WordIndex(Transcript(duration=3.0, segments=[Segment(0, 2.0, 3.0, "late", words)]))
    assert index.word_at(1.9) is None
    assert index.word_at(2.0).text == "late"


def test_zero_duration_word_is_highlightable():
    words = [
        Word(0, 0.0, 0.0, "tick", 0.9, 0, 0),
        Word(1, 0.5, 1.0, "tock", 0.9, 0, 1),
    ]
    index = WordIndex(Transcript(duration=1.0, segments=[Segment(0, 0.0, 1.0, "tick tock", words)]))
    assert index.word_at(0.0).text == "tick"
    assert index.word_at(0.05).text == "tick"


def test_half_open_interval_no_double_highlight():
    index = WordIndex(_transcript())
    # At the exact boundary the next word owns the instant, not both.
    assert index.word_at(1.1).text == "two"


def test_segment_at_and_word_lookup():
    index = WordIndex(_transcript())
    assert index.segment_at(1.0).index == 0
    assert index.segment_at(3.5).index == 1
    assert index.word_by_index(2).text == "three"


def test_playback_sync_callback():
    seen = []
    sync = PlaybackSync(_transcript(), on_change=lambda w: seen.append(None if w is None else w.text))
    sync.tick(0.5)
    sync.tick(0.6)
    sync.tick(3.5)
    sync.tick(2.5)
    assert seen == ["one", "three", None]


def test_caption_marks_only_active_word():
    sync = PlaybackSync(_transcript())
    assert "▶ one" in sync.caption_at(0.5)
    assert "▶ two" in sync.caption_at(1.5)
    # During the pause no word is marked, but upcoming context is shown.
    caption = sync.caption_at(2.5)
    assert "▶" not in caption
    assert "three" in caption


def test_playback_clock_trusts_advancing_player():
    clock = PlaybackClock()
    assert clock.observe(0.0, now=100.0) == 0.0
    assert clock.observe(0.5, now=100.5) == 0.5
    assert not clock.stalled


def test_playback_clock_synthesises_when_position_freezes():
    clock = PlaybackClock()
    clock.observe(1.0, now=10.0)
    # Frozen report: inside the grace period it is still trusted...
    assert clock.observe(1.0, now=10.4) == 1.0
    assert not clock.stalled
    # ...then the wall clock takes over so highlighting keeps moving.
    assert clock.observe(1.0, now=11.0) == 2.0
    assert clock.stalled
    assert clock.observe(1.0, now=11.5) == 2.5


def test_playback_clock_resyncs_after_seek():
    clock = PlaybackClock()
    clock.observe(1.0, now=10.0)
    clock.observe(1.0, now=12.0)  # stalled/synthesised
    assert clock.stalled
    clock.seek(5.0, now=12.0)
    assert not clock.stalled
    assert clock.observe(5.0, now=12.2) == 5.0
    # Player starts advancing again at the new place.
    assert clock.observe(5.3, now=12.5) == 5.3
    assert not clock.stalled


def test_empty_transcript():
    empty = Transcript()
    index = WordIndex(empty)
    assert index.word_at(1.0) is None
    assert index.segment_at(1.0) is None
    assert index.caption_at(1.0) == ""
