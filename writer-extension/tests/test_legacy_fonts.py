import json
from pathlib import Path

import pytest
from shreeoos_writer.errors import ConversionError
from shreeoos_writer.legacy_fonts import (
    available_fonts,
    detect_legacy_font,
    from_unicode,
    load_custom_mapping,
    to_unicode,
)


@pytest.mark.parametrize(
    "legacy,unicode_text",
    [
        ("Hkkjr ,d fo'kky ns'k gSA", "भारत एक विशाल देश है।"),
        ("fgUnh", "हिन्दी"),
        ("esjk", "मेरा"),
        ("dk;Z", "कार्य"),
        ("Jh", "श्री"),
    ],
)
def test_known_kruti_dev_vectors(legacy, unicode_text):
    assert to_unicode(legacy) == unicode_text


def test_marathi_letters_and_digits():
    assert to_unicode("G") == "ळ"
    assert to_unicode("d", devanagari_digits=True) == "क"
    assert to_unicode("1", devanagari_digits=True) == "१"


def test_roundtrip_unicode_to_legacy():
    text = "भारत एक विशाल देश है।"
    assert to_unicode(from_unicode(text)) == text


def test_detect_and_unknown_font():
    assert detect_legacy_font("Kruti Dev 010") == "krutidev010"
    assert detect_legacy_font("Nirmala UI") is None
    assert "krutidev010" in available_fonts()
    with pytest.raises(ConversionError):
        to_unicode("abc", font="does-not-exist")


def test_custom_mapping(tmp_path: Path):
    mapping = {
        "name": "Test-Legacy",
        "i_matra": "i",
        "reph": "R",
        "halant": "~",
        "nukta": "+",
        "aa_bar": "a",
        "consonants": [["क", "k", "K"]],
        "forward": [["ka", "का"]],
        "reverse": [["का", "ka"]],
    }
    path = tmp_path / "mapping.json"
    path.write_text(json.dumps(mapping), encoding="utf-8")
    key = load_custom_mapping(path)
    assert key in available_fonts()
    assert to_unicode("ka", font=key) == "का"
