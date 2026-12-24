"""Transcript data model plus importers/exporters.

The model is deliberately dependency-free so the same code can run inside
LibreOffice, inside pytest, and in a future CLI. All text is normalised to NFC
and Devanagari combining marks / ZWJ / ZWNJ are preserved.
"""

from __future__ import annotations

import json
import re
import unicodedata
import zipfile
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

from .errors import TranscriptError
from .formatting import format_srt_timestamp, format_vtt_timestamp, strip_extension

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_T = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
_TABLE = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"


def normalize_text(text: str) -> str:
    """NFC-normalise and remove control characters, preserving layout."""
    text = unicodedata.normalize("NFC", text or "")
    text = text.replace("\ufeff", "")
    return "".join(ch for ch in text if ch in "\n\t" or ord(ch) >= 32)


def _as_float(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _as_confidence(value: Any) -> float | None:
    if value is None:
        return None
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    if value != value:  # NaN
        return None
    return max(0.0, min(1.0, value))


@dataclass(frozen=True)
class Word:
    index: int
    start: float
    end: float
    text: str
    confidence: float | None = None
    segment_index: int = 0
    word_index: int = 0


@dataclass
class Segment:
    index: int
    start: float
    end: float
    text: str
    words: list[Word] = field(default_factory=list)
    avg_confidence: float | None = None


@dataclass
class Transcript:
    job_id: str = ""
    name: str = "Transcript"
    audio_path: str = ""
    language: str = "auto"
    detected_language: str = ""
    model_size: str = ""
    duration: float = 0.0
    segments: list[Segment] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""
    source: str = ""

    @property
    def words(self) -> list[Word]:
        return [w for seg in self.segments for w in seg.words]

    @property
    def word_count(self) -> int:
        return sum(len(seg.words) for seg in self.segments)

    @property
    def segment_count(self) -> int:
        return len(self.segments)

    @property
    def title(self) -> str:
        return strip_extension(self.name)

    def effective_duration(self) -> float:
        if self.duration > 0:
            return self.duration
        if self.segments:
            return max(seg.end for seg in self.segments)
        return 0.0

    def to_dict(self) -> dict:
        return {
            "schema": "shreeoos.transcript/1",
            "job_id": self.job_id,
            "name": self.name,
            "audio_path": self.audio_path,
            "language": self.language,
            "detected_language": self.detected_language,
            "model_size": self.model_size,
            "duration_seconds": self.effective_duration(),
            "segments_count": self.segment_count,
            "words_count": self.word_count,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "segments": [
                {
                    "index": seg.index,
                    "start": seg.start,
                    "end": seg.end,
                    "text": seg.text,
                    "avg_confidence": seg.avg_confidence,
                    "words": [
                        {
                            "index": w.index,
                            "start": w.start,
                            "end": w.end,
                            "text": w.text,
                            "confidence": w.confidence,
                        }
                        for w in seg.words
                    ],
                }
                for seg in self.segments
            ],
        }


# --------------------------------------------------------------------------- #
# Construction / normalisation
# --------------------------------------------------------------------------- #


def _word_from_raw(raw: dict, index: int, segment_index: int = 0, word_index: int = 0) -> Word:
    text = normalize_text(str(raw.get("text", raw.get("word", raw.get("word_text", ""))))).strip()
    start = _as_float(raw.get("start", raw.get("start_time", 0.0)))
    end = _as_float(raw.get("end", raw.get("end_time", start)), start)
    if end < start:
        end = start
    return Word(
        index=index,
        start=max(0.0, start),
        end=max(0.0, end),
        text=text,
        confidence=_as_confidence(raw.get("confidence", raw.get("probability"))),
        segment_index=segment_index,
        word_index=word_index,
    )


def _renumber(segments: list[Segment]) -> list[Segment]:
    global_index = 0
    for s_idx, seg in enumerate(segments):
        seg.index = s_idx
        new_words = []
        for w_idx, word in enumerate(seg.words):
            new_words.append(
                Word(
                    index=global_index,
                    start=max(0.0, float(word.start)),
                    end=max(float(word.start), float(word.end)),
                    text=normalize_text(word.text).strip(),
                    confidence=word.confidence,
                    segment_index=s_idx,
                    word_index=w_idx,
                )
            )
            global_index += 1
        seg.words = new_words
    return segments


def interpolate_words(text: str, start: float, end: float) -> list[Word]:
    """Create evenly/proportionally timed word objects for untimed text."""
    tokens = re.findall(r"\S+", normalize_text(text))
    if not tokens:
        return []
    start = max(0.0, float(start))
    end = max(start, float(end))
    total_chars = sum(max(1, len(t)) for t in tokens)
    span = end - start
    words: list[Word] = []
    cursor = start
    for i, token in enumerate(tokens):
        weight = max(1, len(token)) / total_chars
        w_start = cursor
        w_end = end if i == len(tokens) - 1 else min(end, cursor + span * weight)
        words.append(
            Word(
                index=i,
                start=w_start,
                end=max(w_start, w_end),
                text=token,
                confidence=None,
                segment_index=0,
                word_index=i,
            )
        )
        cursor = w_end
    return words


def group_words_into_segments(words: Iterable[Word], gap: float = 1.2, max_words: int = 24) -> list[Segment]:
    segments: list[Segment] = []
    current: list[Word] = []

    def flush() -> None:
        if not current:
            return
        segments.append(
            Segment(
                index=len(segments),
                start=current[0].start,
                end=current[-1].end,
                text=" ".join(w.text for w in current),
                words=list(current),
                avg_confidence=(
                    sum(w.confidence for w in current if w.confidence is not None)
                    / max(1, sum(1 for w in current if w.confidence is not None))
                )
                if any(w.confidence is not None for w in current)
                else None,
            )
        )

    for word in words:
        if current and (
            word.start - current[-1].end > gap
            or len(current) >= max_words
            or word.start < current[-1].start  # out-of-order safety
        ):
            flush()
            current = []
        current.append(word)
    flush()
    return _renumber(segments)


def from_api(data: dict) -> Transcript:
    if not isinstance(data, dict):
        raise TranscriptError("Transcript payload must be a JSON object.")
    raw_segments = data.get("segments") or []
    flat_words = [
        _word_from_raw(raw, i) for i, raw in enumerate(data.get("words") or []) if isinstance(raw, dict)
    ]
    segments: list[Segment] = []
    if raw_segments:
        assigned: set[int] = set()
        for s_idx, rs in enumerate(raw_segments):
            if not isinstance(rs, dict):
                continue
            raw_words = [w for w in (rs.get("words") or []) if isinstance(w, dict)]
            seg_words = [_word_from_raw(w, 0, s_idx, j) for j, w in enumerate(raw_words)]
            if not seg_words:
                # Assign flat words that fall inside this segment's time window.
                start = _as_float(rs.get("start", rs.get("start_time", 0.0)))
                end = _as_float(rs.get("end", rs.get("end_time", start)), start)
                for i, w in enumerate(flat_words):
                    if i not in assigned and start <= w.start <= max(end, start):
                        seg_words.append(w)
                        assigned.add(i)
            text = normalize_text(
                str(rs.get("text", rs.get("text_content", ""))) or " ".join(w.text for w in seg_words)
            ).strip()
            if not seg_words and text:
                seg_words = interpolate_words(
                    text, _as_float(rs.get("start", 0)), _as_float(rs.get("end", 0))
                )
            start = _as_float(rs.get("start", rs.get("start_time", 0.0)))
            end = _as_float(rs.get("end", rs.get("end_time", start)), start)
            segments.append(
                Segment(
                    index=s_idx,
                    start=max(0.0, start),
                    end=max(start, end),
                    text=text,
                    words=seg_words,
                    avg_confidence=_as_confidence(rs.get("avg_confidence")),
                )
            )
    if not segments:
        if not flat_words:
            raise TranscriptError("Transcript contains no words or segments.")
        segments = group_words_into_segments(flat_words)
    segments = _renumber(segments)
    if not segments:
        raise TranscriptError("Transcript contains no usable segments.")
    duration = _as_float(data.get("duration_seconds", data.get("duration", data.get("total_duration", 0.0))))
    if duration <= 0:
        duration = max(seg.end for seg in segments)
    return Transcript(
        job_id=str(data.get("job_id", data.get("id", "")) or ""),
        name=str(data.get("name", data.get("title", "Transcript")) or "Transcript"),
        audio_path=str(data.get("audio_path", "") or ""),
        language=str(data.get("language", data.get("requested_language", "auto")) or "auto"),
        detected_language=str(data.get("detected_language", data.get("language", "")) or ""),
        model_size=str(data.get("model_size", data.get("model_used", "")) or ""),
        duration=duration,
        segments=segments,
        created_at=str(data.get("created_at", "") or ""),
        updated_at=str(data.get("updated_at", "") or ""),
        source="api" if data.get("job_id") else "json",
    )


# --------------------------------------------------------------------------- #
# Subtitle / text parsing
# --------------------------------------------------------------------------- #

_TIME_RE = re.compile(
    r"(?P<h>\d{1,3}):(?P<m>\d{2}):(?P<s>\d{2})[.,](?P<ms>\d{1,3})"
    r"|(?P<m2>\d{1,3}):(?P<s2>\d{2})[.,](?P<ms2>\d{1,3})"
)


def _parse_time(value: str) -> float:
    value = value.strip().replace(",", ".")
    match = _TIME_RE.search(value)
    if not match:
        return 0.0
    if match.group("h") is not None:
        return (
            int(match.group("h")) * 3600
            + int(match.group("m")) * 60
            + int(match.group("s"))
            + int((match.group("ms") or "0").ljust(3, "0")[:3]) / 1000.0
        )
    return (
        int(match.group("m2")) * 60
        + int(match.group("s2"))
        + int((match.group("ms2") or "0").ljust(3, "0")[:3]) / 1000.0
    )


def _segments_from_cues(cues: list[tuple[float, float, str]]) -> list[Segment]:
    segments: list[Segment] = []
    for _i, (start, end, text) in enumerate(cues):
        text = normalize_text(text).strip()
        if not text:
            continue
        segments.append(
            Segment(
                index=len(segments),
                start=max(0.0, start),
                end=max(start, end),
                text=text,
                words=interpolate_words(text, start, end),
            )
        )
    return _renumber(segments)


def from_srt(text: str) -> Transcript:
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    cues: list[tuple[float, float, str]] = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [line for line in block.split("\n") if line.strip()]
        if not lines:
            continue
        timing_idx = next((i for i, line in enumerate(lines) if "-->" in line), None)
        if timing_idx is None:
            continue
        left, _, right = lines[timing_idx].partition("-->")
        start = _parse_time(left)
        end = _parse_time(right.strip().split(" ")[0])
        body = "\n".join(lines[timing_idx + 1 :]).strip()
        if body:
            cues.append((start, end, body))
    if not cues:
        raise TranscriptError("No subtitle cues found in the SRT file.")
    return Transcript(
        name="Imported subtitles",
        language="auto",
        segments=_segments_from_cues(cues),
        duration=max(end for _, end, _ in cues),
        source="srt",
    )


def from_vtt(text: str) -> Transcript:
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    lines = text.split("\n")
    cues: list[tuple[float, float, str]] = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if "-->" not in line:
            i += 1
            continue
        left, _, right = line.partition("-->")
        start = _parse_time(left)
        end = _parse_time(right.strip().split(" ")[0])
        i += 1
        body: list[str] = []
        while i < len(lines) and lines[i].strip():
            body.append(lines[i].strip())
            i += 1
        if body:
            cues.append((start, end, "\n".join(body)))
    if not cues:
        raise TranscriptError("No subtitle cues found in the VTT file.")
    return Transcript(
        name="Imported subtitles",
        language="auto",
        segments=_segments_from_cues(cues),
        duration=max(end for _, end, _ in cues),
        source="vtt",
    )


_TS_LINE_RE = re.compile(r"^\[(?P<a>\d{1,3}):(?P<b>\d{2})(?::(?P<c>\d{2}))?\]\s*(?P<text>.*)$")


def from_txt(text: str, duration: float = 0.0) -> Transcript:
    text = normalize_text(text).replace("\r\n", "\n").replace("\r", "\n")
    if not text.strip():
        raise TranscriptError("Text file is empty.")
    lines = [line.strip() for line in text.split("\n")]
    timestamped: list[tuple[float, str]] = []
    for line in lines:
        match = _TS_LINE_RE.match(line)
        if match:
            a, b, c = int(match.group("a")), int(match.group("b")), match.group("c")
            start = a * 3600 + b * 60 + int(c) if c is not None else a * 60 + b
            timestamped.append((float(start), match.group("text").strip()))
    cues: list[tuple[float, float, str]] = []
    if timestamped:
        for i, (start, body) in enumerate(timestamped):
            end = (
                timestamped[i + 1][0]
                if i + 1 < len(timestamped)
                else (duration if duration > start else start + max(1.0, len(body.split()) * 0.4))
            )
            cues.append((start, end, body))
    else:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        if not paragraphs:
            paragraphs = [line for line in lines if line]
        span = duration if duration > 0 else max(1.0, sum(len(p.split()) for p in paragraphs) * 0.4)
        cursor = 0.0
        for _i, body in enumerate(paragraphs):
            weight = max(1, len(body.split()))
            end = cursor + span * (weight / max(1, sum(len(p.split()) for p in paragraphs)))
            cues.append((cursor, max(cursor, end), body))
            cursor = end
    return Transcript(
        name="Imported transcript",
        language="auto",
        segments=_segments_from_cues(cues),
        duration=max((end for _, end, _ in cues), default=0.0),
        source="txt",
    )


# --------------------------------------------------------------------------- #
# Office document import (DOCX/ODT text extraction, no third-party deps)
# --------------------------------------------------------------------------- #


def _docx_paragraph_text(paragraph: ET.Element) -> str:
    parts: list[str] = []
    for node in paragraph.iter():
        if node.tag == _W + "t" and node.text:
            parts.append(node.text)
        elif node.tag == _W + "tab":
            parts.append("\t")
        elif node.tag in (_W + "br", _W + "cr"):
            parts.append("\n")
        elif node.tag == _W + "noBreakHyphen":
            parts.append("-")
    return "".join(parts)


def from_docx(path: str | Path) -> Transcript:
    try:
        with zipfile.ZipFile(path) as archive:
            xml = archive.read("word/document.xml")
    except (OSError, KeyError, zipfile.BadZipFile) as exc:
        raise TranscriptError("This file is not a readable DOCX document.") from exc
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        raise TranscriptError("DOCX document XML is malformed.") from exc
    body = root.find(_W + "body")
    paragraphs: list[str] = []
    if body is not None:
        for child in body:
            if child.tag == _W + "p":
                text = _docx_paragraph_text(child).strip()
                if text:
                    paragraphs.append(text)
    if not paragraphs:
        raise TranscriptError("No text paragraphs found in the DOCX document.")
    return Transcript(
        name=Path(path).stem,
        language="auto",
        segments=_segments_from_cues([(i * 1.0, i * 1.0 + 0.9, p) for i, p in enumerate(paragraphs)]),
        duration=float(len(paragraphs)),
        source="docx",
    )


def _odt_paragraph_text(paragraph: ET.Element) -> str:
    parts: list[str] = []
    if paragraph.text:
        parts.append(paragraph.text)
    for node in paragraph:
        if node.tag == _T + "s":
            count = int(node.get(_T + "c", "1") or "1")
            parts.append(" " * max(1, count))
        elif node.tag == _T + "tab":
            parts.append("\t")
        elif node.tag == _T + "line-break":
            parts.append("\n")
        if node.text:
            parts.append(node.text)
        if node.tail:
            parts.append(node.tail)
    return "".join(parts)


def from_odt(path: str | Path) -> Transcript:
    try:
        with zipfile.ZipFile(path) as archive:
            xml = archive.read("content.xml")
    except (OSError, KeyError, zipfile.BadZipFile) as exc:
        raise TranscriptError("This file is not a readable ODT document.") from exc
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        raise TranscriptError("ODT content XML is malformed.") from exc
    table_ids = {id(node) for table in root.iter(_TABLE + "table") for node in table.iter()}
    paragraphs: list[str] = []
    body = root.find(".//" + _T + "text")
    scope = body if body is not None else root
    for node in scope.iter():
        if node.tag not in (_T + "p", _T + "h"):
            continue
        if id(node) in table_ids:
            continue
        value = _odt_paragraph_text(node).strip()
        if value:
            paragraphs.append(value)
    if not paragraphs:
        raise TranscriptError("No text paragraphs found in the ODT document.")
    return Transcript(
        name=Path(path).stem,
        language="auto",
        segments=_segments_from_cues([(i * 1.0, i * 1.0 + 0.9, p) for i, p in enumerate(paragraphs)]),
        duration=float(len(paragraphs)),
        source="odt",
    )


# --------------------------------------------------------------------------- #
# Public file loader / exporters
# --------------------------------------------------------------------------- #


def load_file(path: str | Path, duration: float = 0.0) -> Transcript:
    p = Path(path)
    if not p.exists():
        raise TranscriptError(f"File not found: {p}")
    suffix = p.suffix.lower()
    try:
        if suffix == ".json":
            data = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transcript" in data and isinstance(data["transcript"], dict):
                data = data["transcript"]
            transcript = from_api(data)
            transcript.source = "json"
        elif suffix == ".srt":
            transcript = from_srt(p.read_text(encoding="utf-8-sig"))
        elif suffix == ".vtt":
            transcript = from_vtt(p.read_text(encoding="utf-8-sig"))
        elif suffix in (".txt", ".md"):
            transcript = from_txt(p.read_text(encoding="utf-8-sig"), duration=duration)
        elif suffix == ".docx":
            transcript = from_docx(p)
        elif suffix == ".odt":
            transcript = from_odt(p)
        else:
            raise TranscriptError(
                f"Unsupported transcript file '{suffix or '(none)'}'. Use JSON, SRT, VTT, TXT, DOCX, or ODT."
            )
    except UnicodeDecodeError as exc:
        raise TranscriptError("Transcript file is not valid UTF-8.") from exc
    except ValueError as exc:
        raise TranscriptError(f"Transcript file is malformed: {p.name}") from exc
    if not transcript.name or transcript.name == "Transcript":
        transcript.name = p.stem
    return transcript


def to_srt(transcript: Transcript) -> str:
    lines: list[str] = []
    for i, seg in enumerate(transcript.segments):
        start = seg.start
        end = seg.end if seg.end > start else start + 0.5
        text = seg.text or " ".join(w.text for w in seg.words)
        lines.append(str(i + 1))
        lines.append(f"{format_srt_timestamp(start)} --> {format_srt_timestamp(end)}")
        lines.append(text.strip())
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def to_vtt(transcript: Transcript) -> str:
    lines = ["WEBVTT", ""]
    for seg in transcript.segments:
        start = seg.start
        end = seg.end if seg.end > start else start + 0.5
        text = seg.text or " ".join(w.text for w in seg.words)
        lines.append(f"{format_vtt_timestamp(start)} --> {format_vtt_timestamp(end)}")
        lines.append(text.strip())
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def to_txt(transcript: Transcript, include_timestamps: bool = False) -> str:
    from .formatting import format_timestamp

    lines: list[str] = []
    for seg in transcript.segments:
        text = (seg.text or " ".join(w.text for w in seg.words)).strip()
        if include_timestamps:
            lines.append(f"[{format_timestamp(seg.start, 'HH:MM:SS')}] {text}")
        else:
            lines.append(text)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def to_json(transcript: Transcript) -> str:
    return json.dumps(transcript.to_dict(), ensure_ascii=False, indent=2) + "\n"
