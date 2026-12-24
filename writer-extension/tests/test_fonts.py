import struct
from pathlib import Path

import pytest
from shreeoos_writer.errors import FontError
from shreeoos_writer.fonts import (
    CURATED_FONTS,
    font_choices,
    font_family_name,
    install_font_file,
    preferred_font_for_text,
    user_font_dir,
)


def _name_table(family: str) -> bytes:
    encoded = family.encode("utf-16-be")
    header = struct.pack(">HHH", 0, 1, 18)
    record = struct.pack(">HHHHHH", 3, 1, 0x409, 1, len(encoded), 0)
    return header + record + encoded


def _minimal_ttf(family: str) -> bytes:
    table = _name_table(family)
    offset = 12 + 16
    header = struct.pack(">IHHHH", 0x00010000, 1, 16, 0, 0)
    record = b"name" + struct.pack(">III", 0, offset, len(table))
    return header + record + table


def test_read_family_name(tmp_path: Path):
    path = tmp_path / "family.ttf"
    path.write_bytes(_minimal_ttf("Test Devanagari"))
    assert font_family_name(path) == "Test Devanagari"


def test_read_family_name_bad_file(tmp_path: Path):
    path = tmp_path / "bad.ttf"
    path.write_bytes(b"not a font")
    assert font_family_name(path) == ""
    assert font_family_name(tmp_path / "missing.ttf") == ""


def test_install_font(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("SHREEOOS_WRITER_FONT_DIR", str(tmp_path / "fonts"))
    monkeypatch.setattr("shreeoos_writer.fonts._refresh_font_cache", lambda: True)
    src = tmp_path / "family.ttf"
    src.write_bytes(_minimal_ttf("Test Devanagari"))
    dest = install_font_file(src)
    assert dest.exists()
    assert dest.read_bytes() == src.read_bytes()
    assert user_font_dir() == tmp_path / "fonts"


def test_install_rejects_non_font(tmp_path: Path):
    src = tmp_path / "note.txt"
    src.write_text("hello")
    with pytest.raises(FontError):
        install_font_file(src, font_dir=tmp_path / "fonts")
    bad = tmp_path / "fake.ttf"
    bad.write_text("hello")
    with pytest.raises(FontError):
        install_font_file(bad, font_dir=tmp_path / "fonts")


def test_choices_and_script_default():
    choices = font_choices(["Custom", "noto sans devanagari"])
    assert choices == sorted(choices, key=str.lower)
    assert len(choices) == len(set(c.lower() for c in choices))
    assert "Noto Sans Devanagari" in choices
    assert "Noto Sans Devanagari" in CURATED_FONTS
    assert preferred_font_for_text("मराठी") in ("Noto Sans Devanagari", "Nirmala UI", "Mangal")
