"""Font discovery, per-user font installation, and script-aware defaults.

LibreOffice can only use fonts installed in the operating system; an extension
cannot inject a private font into the process reliably. ShreeOOS therefore
installs user-chosen TTF/OTF/TTC files into the *per-user* font directory and
refreshes the platform font cache. Document-level embedding is handled by
``document_ops.py`` through LibreOffice's document settings.
"""

from __future__ import annotations

import ctypes
import os
import shutil
import subprocess
import sys
from pathlib import Path

from .errors import FontError
from .formatting import choose_default_font, script_font_stack

FONT_EXTENSIONS = (".ttf", ".otf", ".ttc", ".otc")
_FONT_MAGIC = (b"\x00\x01\x00\x00", b"OTTO", b"ttcf", b"true", b"typ1")

CURATED_FONTS = (
    # Devanagari (Marathi/Sanskrit)
    "Noto Sans Devanagari",
    "Noto Serif Devanagari",
    "Nirmala UI",
    "Mangal",
    "Kohinoor Devanagari",
    "Lohit Devanagari",
    "Sahadeva",
    "Shobhika",
    "Sanskrit 2003",
    "Kokila",
    "Aparajita",
    "Utsaah",
    "Arial Unicode MS",
    # Latin / general
    "Liberation Serif",
    "Liberation Sans",
    "DejaVu Serif",
    "DejaVu Sans",
    "Times New Roman",
    "Arial",
    "Calibri",
    "Cambria",
    # Other scripts
    "Noto Naskh Arabic",
    "Noto Sans Arabic",
    "Amiri",
    "Noto Sans Hebrew",
    "Noto Sans CJK SC",
    "Microsoft YaHei",
    "FreeSerif",
)

EMBED_SETTING_NAMES = (
    "EmbedFonts",
    "EmbedOnlyUsedFonts",
    "EmbedLatinScriptFonts",
    "EmbedAsianScriptFonts",
    "EmbedComplexScriptFonts",
)


def user_font_dir() -> Path:
    override = os.environ.get("SHREEOOS_WRITER_FONT_DIR")
    if override:
        return Path(override)
    if sys.platform.startswith("win"):
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        return Path(base) / "Microsoft" / "Windows" / "Fonts"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Fonts"
    return Path.home() / ".local" / "share" / "fonts"


def font_choices(installed: list[str] | None = None) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for name in list(CURATED_FONTS) + list(installed or []):
        key = (name or "").strip().lower()
        if key and key not in seen:
            seen.add(key)
            result.append(name.strip())
    return sorted(result, key=lambda value: value.lower())


def font_for_script(script: str, installed: list[str] | None = None) -> str:
    return choose_default_font(script, installed)


def _validate_font_file(path: Path) -> None:
    if path.suffix.lower() not in FONT_EXTENSIONS:
        raise FontError(f"'{path.name}' is not a font file. Supported: {', '.join(FONT_EXTENSIONS)}.")
    try:
        with path.open("rb") as fh:
            magic = fh.read(4)
    except OSError as exc:
        raise FontError(f"Could not read font file: {path}") from exc
    if magic not in _FONT_MAGIC:
        raise FontError(f"'{path.name}' does not look like a valid TrueType/OpenType font.")


def _install_windows(path: Path, font_dir: Path) -> None:
    try:
        gdi32 = ctypes.windll.gdi32  # type: ignore[attr-defined]
        gdi32.AddFontResourceW(str(path))
        user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        # HWND_BROADCAST=0xFFFF, WM_FONTCHANGE=0x001D, SMTO_ABORTIFHUNG=0x0002
        user32.SendMessageTimeoutW(0xFFFF, 0x001D, 0, 0, 0x0002, 1000, None)
    except (AttributeError, OSError):
        pass
    try:
        import winreg

        key_path = r"Software\Microsoft\Windows NT\CurrentVersion\Fonts"
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            winreg.SetValueEx(key, path.name, 0, winreg.REG_SZ, str(path))
    except (ImportError, OSError):
        pass


def _refresh_font_cache() -> bool:
    if sys.platform.startswith("win") or sys.platform == "darwin":
        return True
    cache = shutil.which("fc-cache")
    if not cache:
        return False
    try:
        subprocess.run([cache, "-f"], capture_output=True, timeout=60, check=False)
        return True
    except (OSError, subprocess.SubprocessError):
        return False


def install_font_file(path: str | Path, font_dir: Path | None = None) -> Path:
    """Copy a font into the per-user font directory and refresh the cache.

    Returns the installed path. The caller should tell the user to restart
    LibreOffice if the font does not appear immediately: Writer enumerates
    fonts at startup on most platforms.
    """
    src = Path(path)
    if not src.exists() or not src.is_file():
        raise FontError(f"Font file not found: {src}")
    _validate_font_file(src)
    dest_dir = Path(font_dir) if font_dir else user_font_dir()
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise FontError(f"Could not create the user font directory: {dest_dir}") from exc
    dest = dest_dir / src.name
    if dest.exists() and dest.resolve() == src.resolve():
        return dest
    try:
        shutil.copy2(src, dest)
    except OSError as exc:
        raise FontError(f"Could not install font '{src.name}': {exc}") from exc
    if sys.platform.startswith("win"):
        _install_windows(dest, dest_dir)
    else:
        _refresh_font_cache()
    return dest


def install_fonts_from_dir(directory: str | Path) -> list[Path]:
    src = Path(directory)
    if not src.is_dir():
        raise FontError(f"Font directory not found: {src}")
    installed: list[Path] = []
    for path in sorted(src.iterdir()):
        if path.is_file() and path.suffix.lower() in FONT_EXTENSIONS:
            installed.append(install_font_file(path))
    return installed


def preferred_font_for_text(text: str, preferred: str = "", installed: list[str] | None = None) -> str:
    from .formatting import detect_script

    script = detect_script(text)
    if preferred and (not installed or preferred.lower() in {f.lower() for f in installed}):
        return preferred
    return font_for_script(script, installed)


def script_stack_label(script: str) -> str:
    return ", ".join(script_font_stack(script))


def font_family_name(path: str | Path) -> str:
    """Read the family name from a TTF/OTF/TTC ``name`` table.

    Pure stdlib, no fontTools. Returns an empty string if the table is absent or
    malformed; the UI then falls back to the file stem.
    """
    try:
        data = Path(path).read_bytes()
    except OSError:
        return ""
    try:
        base = 0
        if data[:4] == b"ttcf":
            if len(data) < 16:
                return ""
            count = int.from_bytes(data[8:12], "big")
            if count < 1:
                return ""
            base = int.from_bytes(data[12:16], "big")
        if len(data) < base + 12:
            return ""
        num_tables = int.from_bytes(data[base + 4 : base + 6], "big")
        name_offset = name_length = 0
        for i in range(num_tables):
            rec = base + 12 + i * 16
            if rec + 16 > len(data):
                break
            tag = data[rec : rec + 4]
            if tag == b"name":
                name_offset = int.from_bytes(data[rec + 8 : rec + 12], "big")
                name_length = int.from_bytes(data[rec + 12 : rec + 16], "big")
                break
        if not name_offset or name_offset + 6 > len(data):
            return ""
        table = data[name_offset : name_offset + name_length]
        count = int.from_bytes(table[2:4], "big")
        string_offset = int.from_bytes(table[4:6], "big")
        best = ""
        fallback = ""
        for i in range(count):
            rec = 6 + i * 12
            if rec + 12 > len(table):
                break
            platform = int.from_bytes(table[rec : rec + 2], "big")
            language = int.from_bytes(table[rec + 4 : rec + 6], "big")
            name_id = int.from_bytes(table[rec + 6 : rec + 8], "big")
            length = int.from_bytes(table[rec + 8 : rec + 10], "big")
            offset = int.from_bytes(table[rec + 10 : rec + 12], "big")
            if name_id not in (1, 16):
                continue
            raw = table[string_offset + offset : string_offset + offset + length]
            if not raw:
                continue
            try:
                if platform in (0, 3):
                    text = raw.decode("utf-16-be", errors="ignore")
                elif platform == 1:
                    text = raw.decode("mac_roman", errors="ignore")
                else:
                    text = raw.decode("latin-1", errors="ignore")
            except (LookupError, UnicodeDecodeError):
                continue
            text = text.strip("\x00 ").strip()
            if not text:
                continue
            if name_id == 16:
                if language in (0x409, 0):
                    return text
                best = best or text
            else:
                if language in (0x409, 0):
                    fallback = fallback or text
                fallback = fallback or text
        return best or fallback
    except (IndexError, ValueError):
        return ""
