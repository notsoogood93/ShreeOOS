from shreeoos_writer.sync import PlaybackSync, WordIndex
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
    assert index.word_at(1.0).text == "one"
    assert index.word_at(1.05).text == "one"  # small gap -> previous word
    # The next word starts within GAP_TOLERANCE, so keep the previous word
    # highlighted instead of flickering off during a natural pause.
    assert index.word_at(2.5).text == "two"
    assert index.word_at(3.5).text == "three"
    assert index.word_at(4.3).text == "three"  # end tolerance
    assert index.word_at(5.0) is None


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
    assert seen == ["one", "three", "two"]


def test_empty_transcript():
    empty = Transcript()
    index = WordIndex(empty)
    assert index.word_at(1.0) is None
    assert index.segment_at(1.0) is None
