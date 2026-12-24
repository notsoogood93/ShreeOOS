import pytest
from shreeoos_writer.document_convert import (
    ALL_FORMATS,
    EXPORT_FILTERS,
    TRANSCRIPT_FORMATS,
    default_filename,
    extension_for,
    filter_name,
    normalize_format,
    transcript_bytes,
)
from shreeoos_writer.errors import ConversionError
from shreeoos_writer.transcript import Segment, Transcript, Word


def _transcript():
    return Transcript(
        name="talk",
        duration=2.0,
        segments=[
            Segment(
                0,
                0.0,
                2.0,
                "मराठी भाषा",
                [Word(0, 0.0, 1.0, "मराठी", 0.9, 0, 0), Word(1, 1.0, 2.0, "भाषा", 0.9, 0, 1)],
            )
        ],
    )


def test_filter_metadata():
    assert extension_for("odt") == "odt"
    assert filter_name("odt") == "writer8"
    assert filter_name("docx") == "MS Word 2007 XML"
    assert extension_for("pdf") == "pdf"
    with pytest.raises(ConversionError):
        normalize_format("nope")
    assert "pdf" in EXPORT_FILTERS
    assert "srt" in ALL_FORMATS


def test_transcript_export_formats():
    assert "srt" in TRANSCRIPT_FORMATS
    assert transcript_bytes(_transcript(), "srt")[0].startswith(b"1\n")
    assert transcript_bytes(_transcript(), "vtt")[0].startswith(b"WEBVTT")
    assert b"schema" in transcript_bytes(_transcript(), "json")[0]
    assert "मराठी".encode() in transcript_bytes(_transcript(), "txt")[0]


def test_default_filename():
    assert default_filename(_transcript(), "odt") == "talk.odt"
    assert default_filename(_transcript(), "srt") == "talk.srt"
