"""Formatting helpers: timestamps, durations, script detection, font stacks.

Pure functions only — no ``uno`` import — so they are fully unit-testable.
"""

from __future__ import annotations

import re

# Unicode blocks used for script/direction decisions.
DEVANAGARI = (0x0900, 0x097F)
DEVANAGARI_EXT = (0xA8E0, 0xA8FF)
ARABIC = (0x0600, 0x06FF)
ARABIC_SUPP = (0x0750, 0x077F)
HEBREW = (0x0590, 0x05FF)
CJK = ((0x4E00, 0x9FFF), (0x3400, 0x4DBF), (0x3040, 0x30FF), (0xAC00, 0xD7AF))

LOW_CONFIDENCE_COLOR = 0xFFFF00  # yellow, mirrors Document 11
TIMESTAMP_COLOR = 0x808080
TITLE_COLOR = 0x000000

SCRIPT_LABELS = {
    "devanagari": "Devanagari",
    "arabic": "Arabic",
    "hebrew": "Hebrew",
    "cjk": "CJK",
    "latin": "Latin",
    "mixed": "Mixed",
    "other": "Other",
}

# A conservative, cross-platform fallback order. The extension also lists the
# fonts actually installed in LibreOffice; this stack is only used to choose a
# sensible default when the user has not picked one.
SCRIPT_FONT_STACKS = {
    "devanagari": (
        "Noto Sans Devanagari",
        "Noto Serif Devanagari",
        "Nirmala UI",
        "Mangal",
        "Kohinoor Devanagari",
        "Lohit Devanagari",
        "Sahadeva",
        "Shobhika",
        "FreeSerif",
        "Arial Unicode MS",
    ),
    "arabic": (
        "Noto Naskh Arabic",
        "Noto Sans Arabic",
        "Segoe UI",
        "Traditional Arabic",
        "Amiri",
        "Scheherazade New",
        "FreeSerif",
        "Arial Unicode MS",
    ),
    "hebrew": (
        "Noto Sans Hebrew",
        "Noto Serif Hebrew",
        "David",
        "Narkisim",
        "Frank Ruehl",
        "FreeSerif",
        "Arial Unicode MS",
    ),
    "cjk": (
        "Noto Sans CJK SC",
        "Noto Sans CJK JP",
        "Source Han Sans",
        "Microsoft YaHei",
        "Yu Gothic",
        "Malgun Gothic",
        "SimSun",
        "Arial Unicode MS",
    ),
    "latin": ("Liberation Serif", "DejaVu Serif", "Times New Roman", "Arial"),
}

LANGUAGES = {
    "auto": "Auto-detect",
    "mr": "Marathi (मराठी)",
    "sa": "Sanskrit (संस्कृतम्)",
    "hi": "Hindi (हिन्दी)",
    "en": "English",
    "gu": "Gujarati (ગુજરાતી)",
    "bn": "Bengali (বাংলা)",
    "ta": "Tamil (தமிழ்)",
    "te": "Telugu (తెలుగు)",
    "kn": "Kannada (ಕನ್ನಡ)",
    "ml": "Malayalam (മലയാളം)",
    "pa": "Punjabi (ਪੰਜਾਬੀ)",
    "ur": "Urdu (اردو)",
    "ne": "Nepali (नेपाली)",
    "ar": "Arabic (العربية)",
    "zh": "Chinese (中文)",
    "ja": "Japanese (日本語)",
    "ko": "Korean (한국어)",
    "ru": "Russian (Русский)",
    "fr": "French (Français)",
    "de": "German (Deutsch)",
    "es": "Spanish (Español)",
}


def language_label(code: str | None) -> str:
    code = (code or "auto").lower()
    return LANGUAGES.get(code, code.upper() if code != "auto" else "Auto-detect")


def _codepoint(ch: str) -> int:
    return ord(ch) if ch else -1


def is_devanagari_char(ch: str) -> bool:
    cp = _codepoint(ch)
    return DEVANAGARI[0] <= cp <= DEVANAGARI[1] or DEVANAGARI_EXT[0] <= cp <= DEVANAGARI_EXT[1]


def is_arabic_char(ch: str) -> bool:
    cp = _codepoint(ch)
    return ARABIC[0] <= cp <= ARABIC[1] or ARABIC_SUPP[0] <= cp <= ARABIC_SUPP[1]


def is_hebrew_char(ch: str) -> bool:
    cp = _codepoint(ch)
    return HEBREW[0] <= cp <= HEBREW[1]


def is_cjk_char(ch: str) -> bool:
    cp = _codepoint(ch)
    return any(lo <= cp <= hi for lo, hi in CJK)


def is_combining_mark(ch: str) -> bool:
    import unicodedata

    return bool(ch) and unicodedata.combining(ch) != 0


def detect_script(text: str) -> str:
    """Return the dominant script of *text* (counts letters, ignores marks)."""
    counts = {"devanagari": 0, "arabic": 0, "hebrew": 0, "cjk": 0, "latin": 0}
    for ch in text or "":
        if is_combining_mark(ch):
            continue
        if is_devanagari_char(ch):
            counts["devanagari"] += 1
        elif is_arabic_char(ch):
            counts["arabic"] += 1
        elif is_hebrew_char(ch):
            counts["hebrew"] += 1
        elif is_cjk_char(ch):
            counts["cjk"] += 1
        elif ch.isalpha():
            counts["latin"] += 1
    present = {k: v for k, v in counts.items() if v}
    if not present:
        return "other"
    if len(present) > 1:
        top = max(present.values())
        if sum(1 for v in present.values() if v == top) > 1:
            return "mixed"
    return max(present, key=present.get)


def is_rtl_text(text: str) -> bool:
    """True when the text's strong characters are predominantly RTL."""
    rtl = 0
    ltr = 0
    for ch in text or "":
        if is_arabic_char(ch) or is_hebrew_char(ch):
            rtl += 1
        elif ch.isalpha() and not is_devanagari_char(ch) and not is_cjk_char(ch):
            ltr += 1
    return rtl > ltr


def script_font_stack(script: str) -> tuple[str, ...]:
    return SCRIPT_FONT_STACKS.get(script, SCRIPT_FONT_STACKS["latin"])


def choose_default_font(script: str, installed: list[str] | None = None) -> str:
    stack = script_font_stack(script)
    if installed:
        lowered = {f.lower(): f for f in installed}
        for name in stack:
            if name.lower() in lowered:
                return lowered[name.lower()]
    return stack[0]


_FONT_SAFE = re.compile(r"[^A-Za-z0-9 ._-]+")


def safe_font_name(name: str) -> str:
    """Reject empty/absurd font names before handing them to UNO."""
    name = (name or "").strip()
    if not name or len(name) > 128 or "\n" in name or "\x00" in name:
        raise ValueError("Invalid font name.")
    return _FONT_SAFE.sub("", name).strip()


def format_timestamp(seconds: float, style: str = "MM:SS") -> str:
    """Format a timestamp exactly as Document 11 specifies.

    Supported styles: ``HH:MM:SS``, ``MM:SS``, ``seconds`` and
    ``HH:MM:SS.mmm`` (used for SRT/VTT).
    """
    try:
        seconds = max(0.0, float(seconds))
    except (TypeError, ValueError):
        seconds = 0.0
    total = int(seconds)
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    style = (style or "MM:SS").upper()
    if style in ("HH:MM:SS.MMM", "HH:MM:SS,MMM"):
        millis = int(round((seconds - total) * 1000))
        if millis >= 1000:
            millis = 999
        sep = "," if "," in style else "."
        return f"{hours:02d}:{minutes:02d}:{secs:02d}{sep}{millis:03d}"
    if style in ("HH:MM:SS", "H:MM:SS"):
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    if style in ("SECONDS", "S", "SS"):
        return f"{seconds:.1f}" if seconds % 1 else str(int(seconds))
    # MM:SS (minutes may exceed 59 for long files, which is intentional)
    return f"{hours * 60 + minutes:02d}:{secs:02d}"


def format_duration(seconds: float) -> str:
    try:
        seconds = max(0.0, float(seconds))
    except (TypeError, ValueError):
        seconds = 0.0
    total = int(round(seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours}h {minutes:02d}m {secs:02d}s"
    if minutes:
        return f"{minutes}m {secs:02d}s"
    return f"{secs}s"


def format_srt_timestamp(seconds: float) -> str:
    return format_timestamp(seconds, "HH:MM:SS,mmm")


def format_vtt_timestamp(seconds: float) -> str:
    return format_timestamp(seconds, "HH:MM:SS.mmm")


def confidence_color(confidence: float | None, threshold: float) -> int | None:
    """Yellow highlight for words below the confidence threshold (Doc 11)."""
    if confidence is None:
        return None
    try:
        return LOW_CONFIDENCE_COLOR if float(confidence) < float(threshold) else None
    except (TypeError, ValueError):
        return None


def clamp_color(value: int, default: int = 0xFFFF00) -> int:
    try:
        value = int(value)
    except (TypeError, ValueError):
        return default
    return value & 0xFFFFFF


def strip_extension(filename: str) -> str:
    name = (filename or "").replace("\\", "/").rsplit("/", 1)[-1]
    if "." in name:
        name = name.rsplit(".", 1)[0]
    return name or "Transcript"
