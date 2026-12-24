from shreeoos_writer.layout import InsertOptions, build_layout
from shreeoos_writer.transcript import Segment, Transcript, Word


def _transcript(rtl=False):
    text = "مرحبا بالعالم" if rtl else "मराठी भाषा आहे"
    return Transcript(
        job_id="j1",
        name="talk.wav",
        audio_path="/tmp/talk.wav",
        language="mr",
        detected_language="mr",
        model_size="small",
        duration=3.0,
        segments=[
            Segment(
                index=0,
                start=0.0,
                end=3.0,
                text=text,
                words=[
                    Word(0, 0.0, 0.8, "مرحبا" if rtl else "मराठी", 0.95, 0, 0),
                    Word(1, 0.9, 1.6, "بالعالم" if rtl else "भाषा", 0.45, 0, 1),
                    Word(2, 1.7, 2.6, "आहे" if not rtl else "!", 0.9, 0, 2),
                ],
            )
        ],
    )


def test_layout_title_metadata_and_runs():
    layout = build_layout(
        _transcript(),
        InsertOptions(
            include_title=True,
            include_metadata=True,
            include_timestamps=True,
            include_confidence=True,
            confidence_threshold=0.7,
        ),
    )
    assert layout.title == "talk"
    assert layout.metadata
    assert layout.paragraphs[0].style == "title"
    body = [p for p in layout.paragraphs if p.style == "body"][0]
    assert body.text.startswith("[00:00] मराठी")
    assert body.rtl is False
    low = [r for r in body.runs if r.low_confidence]
    assert len(low) == 1
    assert low[0].text == "भाषा"
    assert low[0].color is not None
    assert len(layout.word_runs()) == 3


def test_layout_rtl_detection():
    layout = build_layout(_transcript(rtl=True), InsertOptions(include_title=False))
    body = [p for p in layout.paragraphs if p.style == "body"][0]
    assert body.rtl is True
    assert body.alignment == "right"


def test_layout_can_omit_title_and_metadata():
    layout = build_layout(
        _transcript(),
        InsertOptions(include_title=False, include_metadata=False, include_timestamps=False),
    )
    assert all(p.style == "body" for p in layout.paragraphs)
    assert not layout.metadata


def test_layout_accepts_large_fonts_and_confidence_off():
    layout = build_layout(
        _transcript(),
        InsertOptions(font_family="Noto Serif Devanagari", font_size=18, include_confidence=False),
    )
    assert layout.options.font_family == "Noto Serif Devanagari"
    assert layout.options.line_spacing == 1.15
    body = [p for p in layout.paragraphs if p.style == "body"][0]
    assert not any(r.low_confidence for r in body.runs)


def test_layout_page_margins_are_preserved():
    layout = build_layout(
        _transcript(),
        InsertOptions(
            line_spacing=1.5,
            page_margins={"top": 0.8, "bottom": 0.8, "left": 1.2, "right": 1.2},
            apply_page_margins=True,
        ),
    )
    assert layout.options.line_spacing == 1.5
    assert layout.options.page_margins["left"] == 1.2
    assert layout.options.apply_page_margins is True
