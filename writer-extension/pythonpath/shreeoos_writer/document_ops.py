"""UNO document operations: insert, style, highlight, sync, convert.

This module is only imported inside LibreOffice. Keep every UNO call defensive:
an extension exception must never escape into the office shell.
"""

from __future__ import annotations

import json
import re
import time
import uuid
from dataclasses import dataclass
from pathlib import Path

import uno
from com.sun.star.awt.FontSlant import ITALIC
from com.sun.star.awt.FontWeight import BOLD
from com.sun.star.beans import PropertyValue
from com.sun.star.style.ParagraphAdjust import CENTER, LEFT, RIGHT
from com.sun.star.text import XTextRangeCompare
from com.sun.star.text.ControlCharacter import PARAGRAPH_BREAK
from com.sun.star.text.WritingMode2 import LR_TB, RL_TB

from .document_convert import (
    ensure_extension,
    filter_data_values,
    filter_name,
    normalize_format,
    transcript_bytes,
)
from .errors import ConversionError, ShreeOOSError
from .formatting import detect_script
from .layout import InsertOptions, Layout, Paragraph, Run, build_layout, build_metadata_paragraphs
from .legacy_fonts import detect_legacy_font, to_unicode
from .transcript import Segment, Transcript, Word, normalize_text

PROPERTY_KEY = "ShreeOOS.Transcripts"
PROPERTY_VERSION = 1
STYLE_BODY = "ShreeOOS Body"
STYLE_TITLE = "ShreeOOS Title"
STYLE_METADATA = "ShreeOOS Metadata"
STYLE_TIMESTAMP = "ShreeOOS Timestamp"
MAX_BLOCKS = 12


def _pv(name: str, value) -> PropertyValue:
    prop = PropertyValue()
    prop.Name = name
    prop.Value = value
    return prop


def _locale(language: str):
    struct = uno.createUnoStruct("com.sun.star.lang.Locale")
    lang = (language or "en").lower()
    struct.Language = (
        lang
        if lang
        in (
            "mr",
            "sa",
            "hi",
            "en",
            "gu",
            "bn",
            "ta",
            "te",
            "kn",
            "ml",
            "pa",
            "ur",
            "ne",
            "ar",
            "he",
            "fa",
        )
        else "en"
    )
    struct.Country = {
        "en": "US",
        "ar": "SA",
        "he": "IL",
        "fa": "IR",
    }.get(struct.Language, "IN")
    struct.Variant = ""
    return struct


def get_document(frame):
    if frame is None:
        raise ShreeOOSError("No Writer window is active.")
    controller = frame.getController()
    doc = controller.getModel() if controller is not None else None
    if doc is None or not doc.supportsService("com.sun.star.text.TextDocument"):
        raise ShreeOOSError("Open a Writer text document first.")
    return doc


def get_text(doc):
    return doc.getText()


def get_view_cursor(doc):
    controller = doc.getCurrentController()
    return controller.getViewCursor()


def _ensure_style(doc, family_name: str, style_name: str, service: str):
    families = doc.getStyleFamilies()
    family = families.getByName(family_name)
    if family.hasByName(style_name):
        return family.getByName(style_name)
    style = doc.createInstance(service)
    family.insertByName(style_name, style)
    return style


def ensure_styles(doc, font_family: str, font_size: float) -> None:
    body = _ensure_style(doc, "ParagraphStyles", STYLE_BODY, "com.sun.star.style.ParagraphStyle")
    body.setPropertyValue("CharFontName", font_family)
    body.setPropertyValue("CharFontNameAsian", font_family)
    body.setPropertyValue("CharFontNameComplex", font_family)
    body.setPropertyValue("CharHeight", float(font_size))
    body.setPropertyValue("CharHeightAsian", float(font_size))
    body.setPropertyValue("CharHeightComplex", float(font_size))
    spacing = uno.createUnoStruct("com.sun.star.style.LineSpacing")
    spacing.Mode = 0  # PROP
    spacing.Height = 115
    body.setPropertyValue("ParaLineSpacing", spacing)
    body.setPropertyValue("ParaBottomMargin", 180)

    title = _ensure_style(doc, "ParagraphStyles", STYLE_TITLE, "com.sun.star.style.ParagraphStyle")
    title.setPropertyValue("CharFontName", font_family)
    title.setPropertyValue("CharFontNameAsian", font_family)
    title.setPropertyValue("CharFontNameComplex", font_family)
    title.setPropertyValue("CharHeight", float(font_size) + 8.0)
    title.setPropertyValue("CharHeightAsian", float(font_size) + 8.0)
    title.setPropertyValue("CharHeightComplex", float(font_size) + 8.0)
    title.setPropertyValue("CharWeight", float(BOLD))
    title.setPropertyValue("ParaAdjust", CENTER)
    title.setPropertyValue("ParaBottomMargin", 240)

    meta = _ensure_style(doc, "ParagraphStyles", STYLE_METADATA, "com.sun.star.style.ParagraphStyle")
    meta.setPropertyValue("CharFontName", font_family)
    meta.setPropertyValue("CharFontNameAsian", font_family)
    meta.setPropertyValue("CharFontNameComplex", font_family)
    meta.setPropertyValue("CharHeight", max(6.0, float(font_size) - 1.0))
    meta.setPropertyValue("ParaBottomMargin", 0)

    stamp = _ensure_style(doc, "CharacterStyles", STYLE_TIMESTAMP, "com.sun.star.style.CharacterStyle")
    stamp.setPropertyValue("CharFontName", font_family)
    stamp.setPropertyValue("CharFontNameAsian", font_family)
    stamp.setPropertyValue("CharFontNameComplex", font_family)
    stamp.setPropertyValue("CharHeight", max(6.0, float(font_size) - 2.0))
    stamp.setPropertyValue("CharHeightAsian", max(6.0, float(font_size) - 2.0))
    stamp.setPropertyValue("CharHeightComplex", max(6.0, float(font_size) - 2.0))
    stamp.setPropertyValue("CharPosture", ITALIC)
    stamp.setPropertyValue("CharColor", 0x808080)


def _apply_run(cursor, run: Run, font_family: str, font_size: float, language: str) -> None:
    size = max(6.0, float(font_size) + run.size_delta)
    for prop in ("CharFontName", "CharFontNameAsian", "CharFontNameComplex"):
        cursor.setPropertyValue(prop, font_family)
    for prop in ("CharHeight", "CharHeightAsian", "CharHeightComplex"):
        cursor.setPropertyValue(prop, size)
    cursor.setPropertyValue("CharWeight", float(BOLD) if run.bold else 100.0)
    cursor.setPropertyValue("CharPosture", ITALIC if run.italic else 0)
    locale = _locale(language)
    for prop in ("CharLocale", "CharLocaleAsian", "CharLocaleComplex"):
        try:
            cursor.setPropertyValue(prop, locale)
        except Exception:
            pass
    if run.kind == "timestamp":
        try:
            cursor.setPropertyValue("CharStyleName", STYLE_TIMESTAMP)
        except Exception:
            pass
    if run.color is not None:
        cursor.setPropertyValue("CharColor", int(run.color))
    if run.low_confidence:
        cursor.setPropertyValue("CharBackColor", int(run.color or 0xFFFF00))


def _apply_paragraph(cursor, paragraph: Paragraph, options: InsertOptions) -> None:
    try:
        cursor.setPropertyValue("ParaStyleName", STYLE_BODY)
    except Exception:
        pass
    alignment = {"left": LEFT, "center": CENTER, "right": RIGHT}.get(paragraph.alignment, LEFT)
    try:
        cursor.setPropertyValue("ParaAdjust", alignment)
    except Exception:
        pass
    try:
        cursor.setPropertyValue("WritingMode", RL_TB if paragraph.rtl else LR_TB)
    except Exception:
        pass
    try:
        spacing = uno.createUnoStruct("com.sun.star.style.LineSpacing")
        spacing.Mode = 0
        spacing.Height = int(round(max(1.0, float(options.line_spacing)) * 100))
        cursor.setPropertyValue("ParaLineSpacing", spacing)
    except Exception:
        pass


def _insert_runs(text, cursor, runs, font_family, font_size, language) -> None:
    for run in runs:
        if not run.text:
            continue
        start = text.createTextCursorByRange(cursor.getStart())
        text.insertString(cursor, run.text, False)
        end = text.createTextCursorByRange(cursor.getStart())
        start.gotoRange(end, True)
        _apply_run(start, run, font_family, font_size, language)


def _bookmark(doc, text, name: str, anchor) -> None:
    bookmarks = doc.getBookmarks()
    if bookmarks.hasByName(name):
        return
    bookmark = doc.createInstance("com.sun.star.text.Bookmark")
    bookmark.setName(name)
    text.insertTextContent(anchor, bookmark, False)


def _insert_metadata_table(doc, text, cursor, layout: Layout, font_family, font_size, language) -> bool:
    if not layout.metadata:
        return True
    try:
        table = doc.createInstance("com.sun.star.text.TextTable")
        table.initialize(len(layout.metadata), 2)
        text.insertTextContent(cursor, table, False)
        for row_idx, row in enumerate(layout.metadata, start=1):
            for col, value in (("A", row.label), ("B", row.value)):
                cell = table.getCellByName(f"{col}{row_idx}")
                cell.setString(value)
                cell_cursor = cell.createTextCursor()
                cell_cursor.gotoEnd(True)
                _apply_run(
                    cell_cursor,
                    Run(value, kind="metadata-label" if col == "A" else "metadata-value", bold=(col == "A")),
                    font_family,
                    max(6.0, font_size - 1.0),
                    language,
                )
                cell_cursor.setPropertyValue("ParaStyleName", STYLE_METADATA)
        # Move to the end of the table before adding the trailing paragraph;
        # otherwise the break can land inside the last cell.
        try:
            cursor.gotoRange(table.getAnchor().getEnd(), False)
        except Exception:
            cursor.gotoEnd(False)
        text.insertControlCharacter(cursor, PARAGRAPH_BREAK, False)
        return True
    except Exception:
        # Fallback: metadata as labelled paragraphs.
        try:
            for paragraph in build_metadata_paragraphs(layout):
                _insert_runs(text, cursor, paragraph.runs, font_family, font_size, language)
                text.insertControlCharacter(cursor, PARAGRAPH_BREAK, False)
            return True
        except Exception:
            return False


@dataclass
class InsertionResult:
    block_id: str
    transcript: Transcript
    layout: Layout
    segments: list[dict]


def _segment_text_from_words(seg) -> str:
    if seg.words:
        return " ".join(w.text for w in seg.words)
    return seg.text


def insert_transcript(
    doc,
    transcript: Transcript,
    options: InsertOptions | None = None,
    font_family: str | None = None,
    font_size: float | None = None,
    at_cursor: bool = False,
) -> InsertionResult:
    options = options or InsertOptions()
    font_family = font_family or options.font_family or "Noto Sans Devanagari"
    font_size = float(font_size or options.font_size or 12.0)
    layout = build_layout(transcript, options)
    ensure_styles(doc, font_family, font_size)
    if options.apply_page_margins:
        apply_page_margins(doc, options.page_margins)
    text = get_text(doc)
    if at_cursor:
        controller = doc.getCurrentController()
        cursor = controller.getViewCursor()
        if cursor.getText() is None:
            cursor = text.createTextCursor()
            cursor.gotoEnd(False)
    else:
        cursor = text.createTextCursor()
        cursor.gotoEnd(False)
        if text.getString().strip():
            text.insertControlCharacter(cursor, PARAGRAPH_BREAK, False)

    block_id = time.strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:6]
    segments_meta: list[dict] = []
    language = transcript.detected_language or transcript.language or "auto"

    # Title
    if options.include_title:
        title_para = layout.paragraphs[0]
        start = text.createTextCursorByRange(cursor.getStart())
        _insert_runs(text, cursor, title_para.runs, font_family, font_size, language)
        end = text.createTextCursorByRange(cursor.getStart())
        start.gotoRange(end, True)
        _apply_paragraph(start, title_para, options)
        try:
            start.setPropertyValue("ParaStyleName", STYLE_TITLE)
        except Exception:
            pass
        text.insertControlCharacter(cursor, PARAGRAPH_BREAK, False)

    # Metadata
    if options.include_metadata and layout.metadata:
        _insert_metadata_table(doc, text, cursor, layout, font_family, font_size, language)

    # Body
    body_paragraphs = [p for p in layout.paragraphs if p.style == "body"]
    global_words = 0
    for seg_index, paragraph in enumerate(body_paragraphs):
        start = text.createTextCursorByRange(cursor.getStart())
        bm_start = f"SHREEOOS_{block_id}_S{seg_index:04d}_A"
        bm_end = f"SHREEOOS_{block_id}_S{seg_index:04d}_B"
        _bookmark(doc, text, bm_start, start)
        _insert_runs(text, cursor, paragraph.runs, font_family, font_size, language)
        end = text.createTextCursorByRange(cursor.getStart())
        start.gotoRange(end, True)
        _apply_paragraph(start, paragraph, options)
        if paragraph.rtl:
            try:
                start.setPropertyValue("WritingMode", RL_TB)
            except Exception:
                pass
        _bookmark(doc, text, bm_end, text.createTextCursorByRange(end.getStart()))
        text.insertControlCharacter(cursor, PARAGRAPH_BREAK, False)
        segment = transcript.segments[seg_index] if seg_index < len(transcript.segments) else None
        word_count = len(segment.words) if segment else 0
        segments_meta.append(
            {
                "index": seg_index,
                "start": paragraph.start,
                "end": paragraph.end,
                "word_count": word_count,
                "global_word_start": global_words,
                "bookmark_start": bm_start,
                "bookmark_end": bm_end,
            }
        )
        global_words += word_count

    words_timing = [[w.start, w.end] for w in transcript.words]
    block = {
        "version": PROPERTY_VERSION,
        "block_id": block_id,
        "job_id": transcript.job_id,
        "name": transcript.name,
        "title": layout.title,
        "audio_path": transcript.audio_path,
        "language": language,
        "model_size": transcript.model_size,
        "duration": transcript.effective_duration(),
        "font_family": font_family,
        "font_size": font_size,
        "line_spacing": float(options.line_spacing),
        "page_margins": dict(options.page_margins),
        "apply_page_margins": bool(options.apply_page_margins),
        # Sync helpers must know whether a "[00:00]" run prefixes each
        # segment, otherwise that token shifts every word index by one and
        # the karaoke highlight lands on the previous word.
        "include_timestamps": bool(options.include_timestamps),
        "include_confidence": bool(options.include_confidence),
        "inserted_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "segments": segments_meta,
        "words": words_timing,
    }
    _store_block(doc, block)
    if options.embed_fonts:
        set_embed_fonts(doc, True)
    return InsertionResult(block_id=block_id, transcript=transcript, layout=layout, segments=segments_meta)


# --------------------------------------------------------------------------- #
# Persistence of sync metadata in the document
# --------------------------------------------------------------------------- #


def _user_props(doc):
    return doc.getDocumentProperties().getUserDefinedProperties()


def read_blocks(doc) -> list[dict]:
    try:
        props = _user_props(doc)
        if not props.getPropertySetInfo().hasPropertyByName(PROPERTY_KEY):
            return []
        raw = props.getPropertyValue(PROPERTY_KEY)
        data = json.loads(raw or "{}")
        blocks = data.get("blocks", data if isinstance(data, list) else [])
        return [b for b in blocks if isinstance(b, dict)]
    except Exception:
        return []


def _store_block(doc, block: dict) -> None:
    try:
        blocks = read_blocks(doc)
        blocks = [b for b in blocks if b.get("block_id") != block.get("block_id")]
        blocks.append(block)
        blocks = blocks[-MAX_BLOCKS:]
        payload = json.dumps({"version": PROPERTY_VERSION, "blocks": blocks}, ensure_ascii=False)
        props = _user_props(doc)
        info = props.getPropertySetInfo()
        if not info.hasPropertyByName(PROPERTY_KEY):
            props.addProperty(PROPERTY_KEY, 0, payload)
        else:
            props.setPropertyValue(PROPERTY_KEY, payload)
    except Exception:
        pass


def latest_block(doc) -> dict | None:
    blocks = read_blocks(doc)
    return blocks[-1] if blocks else None


# --------------------------------------------------------------------------- #
# Sync helpers
# --------------------------------------------------------------------------- #


def _compare(text):
    """Return an XTextRangeCompare for ``text``.

    In Python-UNO the Text object exposes all of its interfaces directly, so a
    call to ``compareRegionStarts`` works without a queryInterface() dance. The
    explicit fallback keeps this working if a build returns a narrower proxy.
    """
    if hasattr(text, "compareRegionStarts"):
        return text
    try:
        return text.queryInterface(XTextRangeCompare)
    except Exception:
        return text


def _bookmark_anchor(doc, name: str):
    bookmarks = doc.getBookmarks()
    if not bookmarks.hasByName(name):
        return None
    return bookmarks.getByName(name).getAnchor()


TIMESTAMP_TOKEN_RE = re.compile(r"^\[\d{1,3}:\d{2}(?::\d{2})?\]$")


def _is_timestamp_token(token: str) -> bool:
    return bool(TIMESTAMP_TOKEN_RE.match(token or ""))


def word_token_matches(content: str, include_timestamps=None):
    """Regex matches of the spoken-word tokens in a segment's text.

    When timestamps were inserted each segment is prefixed with a
    ``[00:00]`` run. That token is *not* a spoken word, so it is skipped:
    previously it shifted every word index by one, which made live
    highlighting lag one word behind the audio (and drop the last word).
    Pass ``include_timestamps=False`` (block flag) to never skip; ``True``
    or ``None`` (legacy blocks) skips a leading timestamp-looking token.
    """
    matches = list(re.finditer(r"\S+", content or ""))
    if matches and include_timestamps is not False and _is_timestamp_token(matches[0].group(0)):
        matches = matches[1:]
    return matches


def _block_include_timestamps(block: dict | None):
    if not isinstance(block, dict):
        return None
    return block.get("include_timestamps")


def _segment_raw_text(doc, block: dict, seg_index: int) -> str:
    """Segment text exactly as stored (no NFC normalisation).

    Offsets computed from this string are fed straight to UNO ``goRight``,
    so they must count the characters the document actually holds.
    Normalising first can change the length of Devanagari combining
    sequences and drift the highlight onto neighbouring characters.
    """
    seg = block["segments"][seg_index]
    start = _bookmark_anchor(doc, seg["bookmark_start"])
    end = _bookmark_anchor(doc, seg["bookmark_end"])
    if start is None or end is None:
        return ""
    text = start.getText()
    cursor = text.createTextCursorByRange(start)
    cursor.gotoRange(end.getStart(), True)
    return cursor.getString() or ""


def segment_text(doc, block: dict, seg_index: int) -> str:
    try:
        return normalize_text(_segment_raw_text(doc, block, seg_index))
    except Exception:
        return ""


def word_range(doc, block: dict, seg_index: int, word_index: int):
    try:
        seg = block["segments"][seg_index]
        start = _bookmark_anchor(doc, seg["bookmark_start"])
        end = _bookmark_anchor(doc, seg["bookmark_end"])
        if start is None or end is None:
            return None
        text = start.getText()
        content = _segment_raw_text(doc, block, seg_index)
        matches = word_token_matches(content, _block_include_timestamps(block))
        if word_index < 0 or word_index >= len(matches):
            return None
        match = matches[word_index]
        word_cursor = text.createTextCursorByRange(start)
        if match.start():
            word_cursor.goRight(match.start(), False)
        word_cursor.goRight(len(match.group(0)), True)
        return word_cursor
    except Exception:
        return None


def _prop(cursor, name: str):
    try:
        return cursor.getPropertyValue(name)
    except Exception:
        return -1


def get_range_backgrounds(word_cursor) -> tuple[int, int]:
    """(CharBackColor, CharHighlight) currently applied to a range."""
    if word_cursor is None:
        return (-1, -1)
    return (_prop(word_cursor, "CharBackColor"), _prop(word_cursor, "CharHighlight"))


def set_range_background(word_cursor, color: int | None) -> int | None:
    """Highlight a range; returns the previous CharBackColor.

    Both ``CharBackColor`` and ``CharHighlight`` are set: LibreOffice
    builds differ in which property their renderer honours for character
    highlighting, and setting only one can leave the word visibly
    un-highlighted. Use :func:`restore_range_background` with
    :func:`get_range_backgrounds` to undo exactly.
    """
    if word_cursor is None:
        return None
    previous = _prop(word_cursor, "CharBackColor")
    value = int(color) if color is not None else -1
    for prop in ("CharBackColor", "CharHighlight"):
        try:
            word_cursor.setPropertyValue(prop, value)
        except Exception:
            pass
    return previous


def restore_range_background(word_cursor, back_color, highlight_color) -> None:
    """Restore the exact (CharBackColor, CharHighlight) a range had before."""
    if word_cursor is None:
        return
    for prop, value in (("CharBackColor", back_color), ("CharHighlight", highlight_color)):
        try:
            word_cursor.setPropertyValue(prop, -1 if value is None else int(value))
        except Exception:
            pass


def scroll_range_into_view(doc, word_cursor) -> bool:
    """Scroll the view so ``word_cursor`` is visible (collapsed caret).

    Moving the text view cursor is the portable way to scroll a Writer
    document from UNO. Callers that also listen for selection changes must
    suppress their listener around this call, or the scroll itself would
    be mistaken for a click-to-seek.
    """
    if word_cursor is None:
        return False
    try:
        controller = doc.getCurrentController()
        view = controller.getViewCursor()
        view.gotoRange(word_cursor.getStart(), False)
        return True
    except Exception:
        return False


def cursor_word(doc, block: dict) -> tuple[int, int] | None:
    """Map the current view cursor to (segment index, word index)."""
    try:
        view = get_view_cursor(doc)
        point = view.getStart()
        text = view.getText()
        compare = _compare(text)
        for seg in block.get("segments", []):
            start = _bookmark_anchor(doc, seg["bookmark_start"])
            end = _bookmark_anchor(doc, seg["bookmark_end"])
            if start is None or end is None:
                continue
            if compare.compareRegionStarts(point, start.getStart()) < 0:
                continue
            if compare.compareRegionStarts(point, end.getStart()) > 0:
                continue
            cursor = text.createTextCursorByRange(start)
            cursor.gotoRange(point, True)
            # Raw (unnormalised) text on both sides so the offset counts
            # the same characters the regex walks over.
            offset = len(cursor.getString() or "")
            content = _segment_raw_text(doc, block, seg["index"])
            for i, match in enumerate(word_token_matches(content, _block_include_timestamps(block))):
                if match.start() <= offset <= match.end():
                    return seg["index"], i
    except Exception:
        return None
    return None


def block_transcript(doc, block: dict) -> Transcript | None:
    """Rebuild a transcript from the document (timings + current text)."""
    try:
        timings = block.get("words") or []
        segments: list[Segment] = []
        global_idx = 0
        for seg_meta in block.get("segments", []):
            content = segment_text(doc, block, seg_meta["index"])
            # Exclude a "[00:00]" prefix token: counting it as a word
            # shifted every rebuilt timing by one word.
            tokens = [m.group(0) for m in word_token_matches(content, _block_include_timestamps(block))]
            words: list[Word] = []
            if not tokens:
                continue
            seg_start = float(seg_meta.get("start", 0.0))
            seg_end = float(seg_meta.get("end", seg_start + 1.0))
            span = max(0.05, seg_end - seg_start)
            for i, token in enumerate(tokens):
                t0 = seg_start + span * (i / len(tokens))
                t1 = seg_start + span * ((i + 1) / len(tokens))
                if global_idx < len(timings):
                    t0, t1 = float(timings[global_idx][0]), float(timings[global_idx][1])
                words.append(
                    Word(
                        index=global_idx,
                        start=t0,
                        end=max(t0, t1),
                        text=token,
                        segment_index=seg_meta["index"],
                        word_index=i,
                    )
                )
                global_idx += 1
            segments.append(
                Segment(
                    index=seg_meta["index"],
                    start=float(seg_meta.get("start", 0.0)),
                    end=float(seg_meta.get("end", seg_start + span)),
                    text=content,
                    words=words,
                )
            )
        if not segments:
            return None
        return Transcript(
            job_id=str(block.get("job_id", "")),
            name=str(block.get("name", "Transcript")),
            audio_path=str(block.get("audio_path", "")),
            language=str(block.get("language", "auto")),
            detected_language=str(block.get("language", "")),
            model_size=str(block.get("model_size", "")),
            duration=float(block.get("duration", 0.0)),
            segments=segments,
            source="document",
        )
    except Exception:
        return None


# --------------------------------------------------------------------------- #
# Fonts / embedding / conversion
# --------------------------------------------------------------------------- #


def set_embed_fonts(doc, enabled: bool = True) -> list[str]:
    applied: list[str] = []
    try:
        settings = doc.getDocumentSettings()
    except Exception:
        try:
            settings = doc.createInstance("com.sun.star.document.Settings")
        except Exception:
            return applied
    for name in (
        "EmbedFonts",
        "EmbedOnlyUsedFonts",
        "EmbedLatinScriptFonts",
        "EmbedAsianScriptFonts",
        "EmbedComplexScriptFonts",
    ):
        try:
            settings.setPropertyValue(name, bool(enabled))
            applied.append(name)
        except Exception:
            pass
    return applied


def apply_page_margins(doc, margins: dict[str, float]) -> None:
    """Apply page margins (inches) to the current Writer page style.

    Writer stores margins in 1/100 mm. This changes the *page style*, so the
    caller must opt in; insertion only does so when the user enables it.
    """
    controller = doc.getCurrentController()
    page_name = ""
    try:
        page_name = controller.getCurrentPageStyle()
    except Exception:
        try:
            page_name = controller.getViewCursor().PageStyleName
        except Exception:
            page_name = ""
    if not page_name:
        return
    family = doc.getStyleFamilies().getByName("PageStyles")
    if not family.hasByName(page_name):
        return
    style = family.getByName(page_name)
    for side, prop in (
        ("top", "TopMargin"),
        ("bottom", "BottomMargin"),
        ("left", "LeftMargin"),
        ("right", "RightMargin"),
    ):
        try:
            inches = max(0.1, min(float(margins.get(side, 1.0) or 1.0), 3.0))
            style.setPropertyValue(prop, int(round(inches * 2540)))
        except Exception:
            pass


def apply_font(
    doc,
    font_family: str,
    font_size: float | None = None,
    line_spacing: float | None = None,
) -> None:
    controller = doc.getCurrentController()
    selection = controller.getSelection()
    if selection is None:
        return
    ranges = []
    try:
        if selection.supportsService("com.sun.star.text.TextRanges"):
            ranges = [selection.getByIndex(i) for i in range(selection.getCount())]
        else:
            ranges = [selection]
    except Exception:
        ranges = [selection]
    for item in ranges:
        try:
            cursor = item.getText().createTextCursorByRange(item)
            for prop in ("CharFontName", "CharFontNameAsian", "CharFontNameComplex"):
                cursor.setPropertyValue(prop, font_family)
            if font_size:
                for prop in ("CharHeight", "CharHeightAsian", "CharHeightComplex"):
                    cursor.setPropertyValue(prop, float(font_size))
            if line_spacing:
                spacing = uno.createUnoStruct("com.sun.star.style.LineSpacing")
                spacing.Mode = 0
                spacing.Height = int(round(max(0.8, min(float(line_spacing), 3.0)) * 100))
                cursor.setPropertyValue("ParaLineSpacing", spacing)
        except Exception:
            continue


def _iter_paragraphs(text):
    try:
        enum = text.createEnumeration()
        while enum.hasMoreElements():
            element = enum.nextElement()
            if element.supportsService("com.sun.star.text.Paragraph"):
                yield element
            elif element.supportsService("com.sun.star.text.TextTable"):
                try:
                    names = element.getCellNames()
                except Exception:
                    names = []
                for name in names:
                    try:
                        cell = element.getCellByName(name)
                        yield from _iter_paragraphs(cell.getText())
                    except Exception:
                        continue
    except Exception:
        return


def convert_legacy_document(
    doc, font_key: str = "krutidev010", unicode_font: str = "Noto Sans Devanagari"
) -> int:
    """Convert runs whose font is a known legacy font. Returns run count."""
    converted = 0
    for paragraph in _iter_paragraphs(get_text(doc)):
        try:
            enum = paragraph.createEnumeration()
        except Exception:
            continue
        while enum.hasMoreElements():
            portion = enum.nextElement()
            try:
                if not portion.supportsService("com.sun.star.text.TextPortion"):
                    continue
                portion_type = portion.getPropertyValue("TextPortionType")
                if portion_type != "Text":
                    continue
                font_name = ""
                for prop in ("CharFontName", "CharFontNameAsian", "CharFontNameComplex"):
                    try:
                        font_name = portion.getPropertyValue(prop) or font_name
                    except Exception:
                        pass
                if detect_legacy_font(font_name) != font_key:
                    continue
                original = portion.getString()
                converted_text = to_unicode(original, font_key)
                if converted_text == original:
                    continue
                portion.setString(converted_text)
                cursor = portion.getText().createTextCursorByRange(portion)
                for prop in ("CharFontName", "CharFontNameAsian", "CharFontNameComplex"):
                    cursor.setPropertyValue(prop, unicode_font)
                converted += 1
            except Exception:
                continue
    return converted


def convert_selection_legacy(
    doc, font_key: str = "krutidev010", unicode_font: str = "Noto Sans Devanagari"
) -> int:
    controller = doc.getCurrentController()
    selection = controller.getSelection()
    if selection is None:
        return 0
    ranges = []
    try:
        if selection.supportsService("com.sun.star.text.TextRanges"):
            ranges = [selection.getByIndex(i) for i in range(selection.getCount())]
        else:
            ranges = [selection]
    except Exception:
        ranges = [selection]
    converted = 0
    for item in ranges:
        try:
            original = item.getString()
            converted_text = to_unicode(original, font_key)
            if converted_text != original:
                item.setString(converted_text)
                cursor = item.getText().createTextCursorByRange(item)
                for prop in ("CharFontName", "CharFontNameAsian", "CharFontNameComplex"):
                    cursor.setPropertyValue(prop, unicode_font)
                converted += 1
        except Exception:
            continue
    return converted


def transliterate_selection(doc, source: str, target: str) -> int:
    from .transliteration import convert

    controller = doc.getCurrentController()
    selection = controller.getSelection()
    if selection is None:
        return 0
    ranges = []
    try:
        if selection.supportsService("com.sun.star.text.TextRanges"):
            ranges = [selection.getByIndex(i) for i in range(selection.getCount())]
        else:
            ranges = [selection]
    except Exception:
        ranges = [selection]
    changed = 0
    for item in ranges:
        try:
            original = item.getString()
            converted = convert(original, source, target)
            if converted != original:
                item.setString(converted)
                changed += 1
        except Exception:
            continue
    return changed


transpose_selection = transliterate_selection


def export_document(doc, path: str, fmt: str, embed_fonts: bool = True, overwrite: bool = True) -> str:
    key = normalize_format(fmt)
    target = Path(ensure_extension(path, key))
    if target.exists() and not overwrite:
        raise ConversionError(f"File already exists: {target}")
    if key in ("odt", "docx") and embed_fonts:
        set_embed_fonts(doc, True)
    props = [
        _pv("FilterName", filter_name(key)),
        _pv("Overwrite", bool(overwrite)),
    ]
    data_values = filter_data_values(key, embed_fonts)
    if data_values:
        filter_data = tuple(_pv(k, v) for k, v in data_values.items())
        # UNO accepts a tuple of PropertyValue for a sequence; wrapping it in
        # uno.Any is unnecessary and was not portable across LO versions.
        props.append(_pv("FilterData", filter_data))
    try:
        doc.storeToURL(uno.systemPathToFileUrl(str(target)), tuple(props))
    except Exception as exc:
        raise ConversionError(f"Could not export to {target.name}: {exc}") from exc
    if not target.exists() or target.stat().st_size == 0:
        raise ConversionError(f"LibreOffice did not write {target.name}.")
    return str(target)


def save_transcript(transcript: Transcript, path: str, fmt: str) -> str:
    key = normalize_format(fmt)
    payload, ext = transcript_bytes(transcript, key)
    target = Path(ensure_extension(path, key))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
    except OSError as exc:
        raise ConversionError(f"Could not write {target}: {exc}") from exc
    return str(target)


# --------------------------------------------------------------------------- #
# Misc
# --------------------------------------------------------------------------- #


def insert_srt_vtt_export(doc, transcript: Transcript, path: str, fmt: str) -> str:
    return save_transcript(transcript, path, fmt)


def is_devanagari(text: str) -> bool:
    return detect_script(text) == "devanagari"


def describe_block(block: dict) -> str:
    name = block.get("name", "Transcript")
    count = len(block.get("segments", []))
    return f"{name} — {count} segment(s)"
