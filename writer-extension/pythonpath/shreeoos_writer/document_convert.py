"""Document/format conversion maps (pure; no UNO import).

LibreOffice's own filters are used for Writer documents, so fidelity is at
least as good as File ▸ Save As. Transcript-only formats are generated here.
"""

from __future__ import annotations

import re

from .errors import ConversionError
from .transcript import Transcript, to_json, to_srt, to_txt, to_vtt

# format -> (LibreOffice filter name, extension, human label)
EXPORT_FILTERS: dict[str, tuple[str, str, str]] = {
    "odt": ("writer8", "odt", "OpenDocument Text (.odt)"),
    "docx": ("MS Word 2007 XML", "docx", "Microsoft Word 2007-365 (.docx)"),
    "pdf": ("writer_pdf_Export", "pdf", "PDF (.pdf)"),
    "txt": ("Text (encoded)", "txt", "Plain text, UTF-8 (.txt)"),
    "html": ("HTML (StarWriter)", "html", "HTML (.html)"),
}

TRANSCRIPT_FORMATS = {
    "json": ("json", "ShreeOOS transcript JSON (.json)"),
    "srt": ("srt", "SubRip subtitles (.srt)"),
    "vtt": ("vtt", "WebVTT subtitles (.vtt)"),
    "txt": ("txt", "Plain text, UTF-8 (.txt)"),
}

ALL_FORMATS = tuple(dict.fromkeys(list(EXPORT_FILTERS) + list(TRANSCRIPT_FORMATS)))

_INVALID_FILENAME = re.compile(r'[<>:"/\\|?*\x00-\x1f]+')


def normalize_format(fmt: str) -> str:
    key = (fmt or "").strip().lower().lstrip(".")
    aliases = {
        "word": "docx",
        "msword": "docx",
        "openxml": "docx",
        "opendocument": "odt",
        "writer": "odt",
        "text": "txt",
        "plain": "txt",
        "webvtt": "vtt",
        "subrip": "srt",
    }
    key = aliases.get(key, key)
    if key not in ALL_FORMATS:
        raise ConversionError(f"Unsupported output format '{fmt}'. Choose one of: {', '.join(ALL_FORMATS)}.")
    return key


def is_transcript_format(fmt: str) -> bool:
    return normalize_format(fmt) in TRANSCRIPT_FORMATS


def filter_name(fmt: str) -> str:
    key = normalize_format(fmt)
    if key not in EXPORT_FILTERS:
        raise ConversionError(f"'{fmt}' is a transcript format, not a Writer filter.")
    return EXPORT_FILTERS[key][0]


def extension_for(fmt: str) -> str:
    key = normalize_format(fmt)
    if key in EXPORT_FILTERS:
        return EXPORT_FILTERS[key][1]
    return TRANSCRIPT_FORMATS[key][0]


def format_label(fmt: str) -> str:
    key = normalize_format(fmt)
    if key in EXPORT_FILTERS:
        return EXPORT_FILTERS[key][2]
    return TRANSCRIPT_FORMATS[key][1]


def ensure_extension(path: str, fmt: str) -> str:
    ext = extension_for(fmt)
    path = (path or "").strip()
    if not path:
        raise ConversionError("Choose an output file.")
    if not path.lower().endswith("." + ext):
        path += "." + ext
    return path


def safe_filename(name: str, fallback: str = "transcript") -> str:
    name = _INVALID_FILENAME.sub("-", (name or "").strip()).strip(" .-")
    name = re.sub(r"\s+", " ", name)
    return (name or fallback)[:120]


def default_filename(transcript: Transcript, fmt: str) -> str:
    base = safe_filename(transcript.title, "transcript")
    return f"{base}.{extension_for(fmt)}"


def transcript_bytes(transcript: Transcript, fmt: str) -> tuple[bytes, str]:
    key = normalize_format(fmt)
    if key == "srt":
        return to_srt(transcript).encode("utf-8"), "srt"
    if key == "vtt":
        return to_vtt(transcript).encode("utf-8"), "vtt"
    if key == "json":
        return to_json(transcript).encode("utf-8"), "json"
    if key == "txt":
        return to_txt(transcript).encode("utf-8"), "txt"
    raise ConversionError(f"'{fmt}' must be saved by LibreOffice, not generated as text.")


def filter_data_values(fmt: str, embed_fonts: bool = True) -> dict:
    """Plain values the UNO layer converts to ``PropertyValue`` structs."""
    key = normalize_format(fmt)
    data: dict = {}
    if key == "txt":
        data.update({"Encoding": "UTF8", "FieldType": "Text", "LineEndFormat": "PARAGRAPH_BREAK"})
    if key in ("odt", "docx"):
        data["EmbedFonts"] = bool(embed_fonts)
    return data
