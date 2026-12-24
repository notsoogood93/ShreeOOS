"""Turn a transcript into a Writer-ready paragraph/run plan.

This module is pure data: the UNO renderer walks the plan and applies
formatting. Keeping layout separate makes the tricky rules — timestamps,
confidence highlighting, RTL paragraphs, Marathi/Sanskrit fonts — testable
without LibreOffice.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .formatting import (
    LOW_CONFIDENCE_COLOR,
    TIMESTAMP_COLOR,
    detect_script,
    format_duration,
    format_timestamp,
    is_rtl_text,
    language_label,
)
from .transcript import Transcript

_TITLE_SIZE_DELTA = 8.0
_METADATA_SIZE_DELTA = -1.0
_TIMESTAMP_SIZE_DELTA = -2.0


@dataclass
class InsertOptions:
    include_title: bool = True
    include_metadata: bool = True
    include_timestamps: bool = False
    timestamp_format: str = "MM:SS"
    include_confidence: bool = False
    confidence_threshold: float = 0.7
    font_family: str = "Noto Sans Devanagari"
    font_size: float = 12.0
    line_spacing: float = 1.15
    page_margins: dict[str, float] = field(
        default_factory=lambda: {"top": 1.0, "bottom": 1.0, "left": 1.0, "right": 1.0}
    )
    apply_page_margins: bool = False
    title: str = ""
    rtl_mode: str = "auto"  # auto | ltr | rtl
    highlight_color: int = LOW_CONFIDENCE_COLOR
    embed_fonts: bool = True
    append_to_document: bool = True

    @classmethod
    def from_config(cls, cfg) -> InsertOptions:
        return cls(
            include_title=cfg.include_title,
            include_metadata=cfg.include_metadata,
            include_timestamps=cfg.include_timestamps,
            timestamp_format=cfg.timestamp_format,
            include_confidence=cfg.include_confidence,
            confidence_threshold=cfg.confidence_threshold,
            font_family=cfg.font_family,
            font_size=cfg.font_size,
            line_spacing=cfg.line_spacing,
            page_margins=dict(cfg.page_margins),
            apply_page_margins=cfg.apply_page_margins,
            rtl_mode=cfg.rtl_mode,
            highlight_color=cfg.highlight_color,
            embed_fonts=cfg.embed_fonts,
        )


@dataclass
class Run:
    text: str
    kind: str = "word"  # word | space | timestamp | title | metadata-label | metadata-value
    word_index: int | None = None
    segment_index: int | None = None
    confidence: float | None = None
    low_confidence: bool = False
    bold: bool = False
    italic: bool = False
    color: int | None = None
    size_delta: float = 0.0


@dataclass
class Paragraph:
    runs: list[Run] = field(default_factory=list)
    style: str = "body"  # title | metadata | body
    segment_index: int | None = None
    start: float = 0.0
    end: float = 0.0
    rtl: bool = False
    alignment: str = "left"  # left | center | right

    @property
    def text(self) -> str:
        return "".join(run.text for run in self.runs)


@dataclass
class MetadataRow:
    label: str
    value: str


@dataclass
class Layout:
    title: str
    metadata: list[MetadataRow]
    paragraphs: list[Paragraph]
    transcript: Transcript
    options: InsertOptions
    script: str = "latin"

    def word_runs(self) -> list[tuple[int, int, int]]:
        """(global word index, paragraph index, run index) for playback sync."""
        result: list[tuple[int, int, int]] = []
        for p_idx, para in enumerate(self.paragraphs):
            for r_idx, run in enumerate(para.runs):
                if run.word_index is not None and run.kind == "word":
                    result.append((run.word_index, p_idx, r_idx))
        return result

    @property
    def body_word_count(self) -> int:
        return sum(
            1
            for para in self.paragraphs
            if para.style == "body"
            for r in para.runs
            if r.word_index is not None
        )


def _metadata_rows(transcript: Transcript) -> list[MetadataRow]:
    duration = transcript.effective_duration()
    rows = [
        MetadataRow("Project", transcript.name or "Transcript"),
        MetadataRow("Duration", format_duration(duration)),
        MetadataRow(
            "Language",
            language_label(transcript.detected_language or transcript.language),
        ),
        MetadataRow("Model", transcript.model_size or "unknown"),
        MetadataRow("Transcribed", transcript.created_at or "unknown"),
        MetadataRow("Total words", str(transcript.word_count)),
        MetadataRow("Total segments", str(transcript.segment_count)),
    ]
    return rows


def _word_runs(
    segment_index: int,
    words,
    text: str,
    options: InsertOptions,
) -> list[Run]:
    runs: list[Run] = []
    if words:
        for i, word in enumerate(words):
            if i:
                runs.append(Run(" ", kind="space", segment_index=segment_index))
            color = None
            low = False
            if options.include_confidence and word.confidence is not None:
                low = word.confidence < options.confidence_threshold
                if low:
                    color = options.highlight_color or LOW_CONFIDENCE_COLOR
            runs.append(
                Run(
                    text=word.text,
                    kind="word",
                    word_index=word.index,
                    segment_index=segment_index,
                    confidence=word.confidence,
                    low_confidence=low,
                    color=color,
                )
            )
        return runs

    # No word-level timings: tokenise the segment text so playback can still
    # highlight by segment; word_index is intentionally None.
    tokens = re.findall(r"\S+", text)
    for i, token in enumerate(tokens):
        if i:
            runs.append(Run(" ", kind="space", segment_index=segment_index))
        runs.append(Run(token, kind="word", segment_index=segment_index))
    return runs


def build_layout(transcript: Transcript, options: InsertOptions | None = None) -> Layout:
    options = options or InsertOptions()
    title = (options.title or transcript.title or "Transcript").strip()
    metadata = _metadata_rows(transcript) if options.include_metadata else []
    paragraphs: list[Paragraph] = []

    if options.include_title:
        paragraphs.append(
            Paragraph(
                runs=[
                    Run(
                        title,
                        kind="title",
                        bold=True,
                        size_delta=_TITLE_SIZE_DELTA,
                    )
                ],
                style="title",
                alignment="center",
            )
        )

    for seg in transcript.segments:
        rtl = options.rtl_mode == "rtl" or (options.rtl_mode == "auto" and is_rtl_text(seg.text))
        runs: list[Run] = []
        if options.include_timestamps:
            runs.append(
                Run(
                    f"[{format_timestamp(seg.start, options.timestamp_format)}] ",
                    kind="timestamp",
                    segment_index=seg.index,
                    italic=True,
                    color=TIMESTAMP_COLOR,
                    size_delta=_TIMESTAMP_SIZE_DELTA,
                )
            )
        runs.extend(_word_runs(seg.index, seg.words, seg.text, options))
        paragraphs.append(
            Paragraph(
                runs=runs,
                style="body",
                segment_index=seg.index,
                start=seg.start,
                end=seg.end,
                rtl=rtl,
                alignment="right" if rtl else "left",
            )
        )

    script = detect_script(" ".join(seg.text for seg in transcript.segments))
    return Layout(
        title=title,
        metadata=metadata,
        paragraphs=paragraphs,
        transcript=transcript,
        options=options,
        script=script,
    )


def build_metadata_paragraphs(layout: Layout) -> list[Paragraph]:
    """Metadata is rendered as a table by default; this is the fallback."""
    paragraphs: list[Paragraph] = []
    for row in layout.metadata:
        paragraphs.append(
            Paragraph(
                runs=[
                    Run(row.label + ": ", kind="metadata-label", bold=True, size_delta=_METADATA_SIZE_DELTA),
                    Run(row.value, kind="metadata-value", size_delta=_METADATA_SIZE_DELTA),
                ],
                style="metadata",
            )
        )
    return paragraphs
