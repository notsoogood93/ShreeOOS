import json
import zipfile
from pathlib import Path

import pytest
from shreeoos_writer.errors import TranscriptError
from shreeoos_writer.transcript import (
    from_api,
    from_docx,
    from_odt,
    from_srt,
    from_txt,
    from_vtt,
    interpolate_words,
    load_file,
    normalize_text,
    to_json,
    to_srt,
    to_vtt,
)


def _marathi_payload():
    return {
        "job_id": "job-1",
        "name": "marathi-interview.wav",
        "audio_path": "/tmp/marathi.wav",
        "language": "mr",
        "detected_language": "mr",
        "model_size": "small",
        "duration_seconds": 6.0,
        "segments": [
            {
                "index": 0,
                "start": 0.0,
                "end": 3.0,
                "text": "मराठी भाषा आहे.",
                "words": [
                    {"start": 0.0, "end": 0.8, "text": "मराठी", "confidence": 0.95},
                    {"start": 0.9, "end": 1.6, "text": "भाषा", "confidence": 0.55},
                    {"start": 1.7, "end": 2.6, "text": "आहे.", "confidence": 0.9},
                ],
            },
            {
                "index": 1,
                "start": 3.2,
                "end": 5.8,
                "text": "श्री गणेशाय नमः",
                "words": [
                    {"start": 3.2, "end": 4.0, "text": "श्री", "confidence": 0.8},
                    {"start": 4.1, "end": 5.0, "text": "गणेशाय", "confidence": 0.8},
                    {"start": 5.1, "end": 5.8, "text": "नमः", "confidence": 0.8},
                ],
            },
        ],
        "words": [
            {"start": 0.0, "end": 0.8, "text": "मराठी"},
            {"start": 0.9, "end": 1.6, "text": "भाषा"},
            {"start": 1.7, "end": 2.6, "text": "आहे."},
            {"start": 3.2, "end": 4.0, "text": "श्री"},
            {"start": 4.1, "end": 5.0, "text": "गणेशाय"},
            {"start": 5.1, "end": 5.8, "text": "नमः"},
        ],
    }


def test_from_api_nested_segments_and_word_indices():
    transcript = from_api(_marathi_payload())
    assert transcript.language == "mr"
    assert transcript.segment_count == 2
    assert transcript.word_count == 6
    assert [w.index for w in transcript.words] == list(range(6))
    assert transcript.segments[1].words[0].segment_index == 1
    assert transcript.segments[1].text == "श्री गणेशाय नमः"
    assert transcript.effective_duration() == 6.0


def test_from_api_flat_words_only_groups_segments():
    payload = {
        "job_id": "legacy",
        "duration_seconds": 4.0,
        "words": [
            {"start": 0.0, "end": 0.5, "text": "one"},
            {"start": 0.6, "end": 1.0, "text": "two"},
            {"start": 3.0, "end": 3.3, "text": "three"},
        ],
    }
    transcript = from_api(payload)
    assert transcript.segment_count >= 2
    assert transcript.word_count == 3


def test_normalize_preserves_zwj_zwnj_and_combining_marks():
    text = "क्‍ष"  # ka + virama + ZWJ + ssa
    result = normalize_text(text)
    assert "\u200d" in result
    assert "\u094d" in result
    assert result == text


def test_srt_vtt_roundtrip():
    srt = (
        "1\n00:00:00,000 --> 00:00:02,000\nमराठी भाषा\n\n2\n00:00:02,500 --> 00:00:05,000\nश्री गणेशाय नमः\n\n"
    )
    transcript = from_srt(srt)
    assert transcript.segment_count == 2
    assert transcript.segments[0].words[0].text == "मराठी"
    assert "मराठी भाषा" in to_srt(transcript)

    vtt = "WEBVTT\n\n00:00:00.000 --> 00:00:02.000\nमराठी भाषा\n\n00:00:02.500 --> 00:00:05.000\nसंस्कृतम्\n"
    vtt_transcript = from_vtt(vtt)
    assert vtt_transcript.segment_count == 2
    assert to_vtt(vtt_transcript).startswith("WEBVTT")


def test_txt_with_timestamps():
    transcript = from_txt("[00:00] मराठी भाषा\n[00:03] संस्कृतम्\n", duration=6.0)
    assert transcript.segment_count == 2
    assert transcript.segments[1].start == 3.0
    assert transcript.segments[0].words


def test_json_roundtrip():
    transcript = from_api(_marathi_payload())
    payload = json.loads(to_json(transcript))
    assert payload["schema"] == "shreeoos.transcript/1"
    assert payload["segments"][0]["words"][0]["text"] == "मराठी"
    again = from_api(payload)
    assert again.word_count == transcript.word_count


def test_interpolate_words():
    words = interpolate_words("one two three", 0.0, 3.0)
    assert len(words) == 3
    assert words[0].start == 0.0
    assert words[-1].end == 3.0
    assert all(w.end >= w.start for w in words)


def test_docx_extraction_skips_tables(tmp_path: Path):
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        "<w:body>"
        "<w:p><w:r><w:t>मराठी भाषा</w:t></w:r></w:p>"
        "<w:tbl><w:tr><w:tc><w:p><w:r><w:t>metadata table</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"
        "<w:p><w:r><w:t>संस्कृतम्</w:t></w:r></w:p>"
        "</w:body></w:document>"
    )
    path = tmp_path / "doc.docx"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", xml)
    transcript = from_docx(path)
    assert transcript.segment_count == 2
    assert "metadata table" not in transcript.segments[0].text


def test_odt_extraction_skips_tables(tmp_path: Path):
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        "<office:document-content "
        'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
        'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" '
        'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0">'
        "<office:body><office:text>"
        "<text:p>मराठी भाषा</text:p>"
        "<table:table><table:table-row><table:table-cell><text:p>skip me</text:p></table:table-cell></table:table-row></table:table>"
        "<text:p>संस्कृतम्</text:p>"
        "</office:text></office:body></office:document-content>"
    )
    path = tmp_path / "doc.odt"
    with zipfile.ZipFile(path, "w") as zip_file:
        zip_file.writestr("content.xml", xml)
    transcript = from_odt(path)
    assert transcript.segment_count == 2
    assert all("skip me" not in s.text for s in transcript.segments)


def test_load_file_errors(tmp_path: Path):
    with pytest.raises(TranscriptError):
        load_file(tmp_path / "missing.json")
    bad = tmp_path / "bad.json"
    bad.write_text("not json", encoding="utf-8")
    with pytest.raises(TranscriptError):
        load_file(bad)
