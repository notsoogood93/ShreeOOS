from shreeoos_writer.formatting import (
    choose_default_font,
    confidence_color,
    detect_script,
    format_duration,
    format_srt_timestamp,
    format_timestamp,
    format_vtt_timestamp,
    is_rtl_text,
    language_label,
    safe_font_name,
    strip_extension,
)


def test_timestamp_styles_from_document_11():
    assert format_timestamp(0, "MM:SS") == "00:00"
    assert format_timestamp(62.4, "MM:SS") == "01:02"
    assert format_timestamp(3723.4, "HH:MM:SS") == "01:02:03"
    assert format_timestamp(3723.4, "seconds") == "3723.4"
    assert format_srt_timestamp(1.234) == "00:00:01,234"
    assert format_vtt_timestamp(1.234) == "00:00:01.234"


def test_duration_format():
    assert format_duration(0) == "0s"
    assert format_duration(62) == "1m 02s"
    assert format_duration(3661) == "1h 01m 01s"


def test_script_detection_and_rtl():
    assert detect_script("मराठी भाषा आहे") == "devanagari"
    assert detect_script("संस्कृतम्") == "devanagari"
    assert detect_script("العربية") == "arabic"
    assert detect_script("עברית") == "hebrew"
    assert detect_script("hello") == "latin"
    assert is_rtl_text("مرحبا") is True
    assert is_rtl_text("नमस्ते") is False


def test_confidence_colour_threshold():
    assert confidence_color(0.4, 0.7) == 0xFFFF00
    assert confidence_color(0.9, 0.7) is None
    assert confidence_color(None, 0.7) is None


def test_font_and_language_helpers():
    assert "Noto Sans Devanagari" in choose_default_font("devanagari")
    assert choose_default_font("devanagari", ["Nirmala UI"]) == "Nirmala UI"
    assert language_label("mr").startswith("Marathi")
    assert strip_extension("C:/audio/my talk.wav") == "my talk"
    assert safe_font_name("Noto Sans Devanagari") == "Noto Sans Devanagari"
