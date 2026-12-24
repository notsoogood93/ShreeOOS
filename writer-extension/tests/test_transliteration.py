import pytest
from shreeoos_writer.errors import ConversionError
from shreeoos_writer.transliteration import (
    convert,
    devanagari_to_latin,
    latin_to_devanagari,
)

SAMPLES = [
    "श्री गणेशाय नमः",
    "मराठी भाषा",
    "संस्कृतम्",
    "कर्म",
    "क्षेत्र",
    "ज्ञान",
    "ॐ",
    "रामः",
    "हिन्दी",
    "ऋषि",
    "कृपा",
    "ळ",
    "ॲ",
]


@pytest.mark.parametrize("scheme", ["iast", "itrans", "hk"])
@pytest.mark.parametrize("text", SAMPLES)
def test_roundtrip(scheme, text):
    latin = devanagari_to_latin(text, scheme)
    assert latin
    assert latin_to_devanagari(latin, scheme) == text


def test_iast_expected_output():
    assert devanagari_to_latin("श्री गणेशाय नमः", "iast") == "śrī gaṇeśāya namaḥ"
    assert devanagari_to_latin("मराठी भाषा", "iast") == "marāṭhī bhāṣā"
    assert devanagari_to_latin("संस्कृतम्", "iast") == "saṃskṛtam"


def test_itrans_and_hk_expected_output():
    assert devanagari_to_latin("श्री गणेशाय नमः", "itrans") == "shrI gaNeshAya namaH"
    assert devanagari_to_latin("श्री गणेशाय नमः", "hk") == "zrI gaNezAya namaH"


def test_convert_between_schemes():
    assert convert("श्री", "devanagari", "iast") == "śrī"
    assert convert("śrī", "iast", "devanagari") == "श्री"
    assert convert("zrI", "hk", "iast") == "śrī"


def test_unknown_scheme():
    with pytest.raises(ConversionError):
        devanagari_to_latin("राम", "klingon")
