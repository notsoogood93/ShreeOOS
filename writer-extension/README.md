# ShreeOOS Writer (LibreOffice extension)

A LibreOffice Writer companion for the **ShreeOOS** offline transcription &
proofing suite. It brings transcription, Marathi/Sanskrit-aware proofing,
font-aware insertion, live word highlighting, transliteration, legacy-font
conversion, and export into Writer — with **no cloud and no telemetry**.

> **Status:** implementation complete against the pure-logic test harness. The
> `.oxt` can be built and installed here, but this sandbox has **no LibreOffice
> runtime**, so the in-Writer smoke test is a documented manual gate (see
> [Manual Writer acceptance test](#manual-writer-acceptance-test)). The UNO layer
> is intentionally defensive and falls back where a platform lacks a service.

## What it does

| Capability | Details |
|---|---|
| Transcribe audio | Choose a local WAV/MP3/FLAC/… file, model (`tiny`…`large-v3-turbo`), and language hint. Jobs run in the ShreeOOS backend; the panel polls progress and can cancel. |
| Import transcripts | Load ShreeOOS JSON, SRT, VTT, TXT/MD, DOCX, or ODT. DOCX/ODT text is extracted with the standard library (no `python-docx`). |
| Insert into Writer | Title, metadata table, optional `[MM:SS]` timestamps, optional low-confidence highlighting, paragraph styles, Unicode/RTL-aware fonts, bookmarks for sync. |
| Live highlighting | Shorts-style karaoke: **only the word actually being pronounced** is lit (sample-accurate word timings, 50 ms panel ticks while playing, nothing lit during pauses). It shows immediately in the panel caption — even before insertion — and in the document once inserted; the previous colour is exactly restored, the view follows across paragraphs (optional), and a frozen LibreOffice media position falls back to an external player or a wall-clock so the highlight never freezes. Segment bookmarks survive edits and reopen. |
| Click-to-seek | With “Click in a word to seek” enabled, placing the cursor in a word seeks playback. |
| Marathi & Sanskrit | Language hints `mr`/`sa`, Devanagari font stack, NFC normalization, ZWJ/ZWNJ preserved, Marathi letters (ळ, ऱ, ॲ, ऑ), Sanskrit marks (ं, ँ, ः, ॐ). |
| Fonts | Enumerate curated + installed fonts, install user TTF/OTF/TTC fonts, read family names from the `name` table, embed fonts in ODT/DOCX. |
| Legacy conversion | Kruti Dev 010 / DevLys 010 → Unicode, including short-i and reph reordering, nukta, conjuncts, digits, and Marathi ळ. Other fonts via a verified JSON mapping. |
| Transliteration | Devanagari ↔ IAST, ITRANS-style, Harvard-Kyoto. Round-trips Sanskrit and Marathi samples. |
| Export | ODT, DOCX, PDF, HTML, TXT via Writer; SRT, VTT, JSON, TXT from the loaded transcript. |
| Backend auto-start | On panel open/refresh, if `/health/` is down, launches an **installed** backend from a known location (or `SHREEOOS_BACKEND_CMD`), hidden on Windows, and waits for readiness. The `.oxt` cannot install Python/Whisper. |
| Model download | If the selected model is missing, asks the **local backend** to download it once, waits, then starts the job. The Writer process never contacts Hugging Face. |
| Offline/privacy | Only `127.0.0.1` / `localhost` / `::1` HTTP(S) URLs are accepted. Redirects to any other host are refused. No cookies, telemetry, or external calls. |

## Install

1. Build the package:
   ```bash
   python3 writer-extension/build.py
   # -> writer-extension/dist/shreeoos-writer.oxt
   ```
2. In LibreOffice: **Tools ▸ Extension Manager… ▸ Add…**, select the `.oxt`,
   accept, and restart Writer.
3. Install the ShreeOOS backend once — see [Backend requirements](#backend-requirements).
   The `.oxt` is a client only; it does **not** contain Python, ffmpeg, Whisper,
   or model weights. If the backend is installed, the panel starts it
   automatically. Alternatively, open a transcript file directly.
4. Open **ShreeOOS ▸ Open ShreeOOS Panel…** (or **Tools ▸ Add-Ons ▸ ShreeOOS
   Writer Panel…**).

Developer install without rebuilding the UI each time:

```bash
unopkg add -f writer-extension/dist/shreeoos-writer.oxt
# restart Writer after changing Python code (LibreOffice caches modules)
```

## Backend requirements

The extension uses the backend endpoints implemented in `backend/`:

- `GET  /health/`
- `GET  /api/v1/transcribe/` (list jobs)
- `POST /api/v1/transcribe/` with `model_size` and `language`
- `GET  /api/v1/transcribe/{id}` (progress/status)
- `POST /api/v1/transcribe/{id}/cancel`
- `GET  /api/v1/transcribe/{id}/transcript` (segments + words)
- `GET  /api/v1/models/`, `GET /api/v1/transcribe/languages`
- `POST /api/v1/models/{size}/download`, `GET /api/v1/models/{size}/download/{id}`
- `GET  /api/v1/audio/stream?path=…` (range-aware)

The backend must be installed separately. Standard detection paths include
`%LOCALAPPDATA%\Programs\ShreeOOS\backend`, `%LOCALAPPDATA%\ShreeOOS\backend`,
`%USERPROFILE%\ShreeOOS\backend`, and `SHREEOOS_HOME`. A venv backend is launched
with `python -m uvicorn main:app --host 127.0.0.1 --port 8765`. Set
`SHREEOOS_BACKEND_CMD` (or the `backend_command` setting) to an explicit command
if yours lives elsewhere. Commands are executed without a shell.

For Marathi/Sanskrit, use a multilingual model (the `tiny` model is fast but
weak on Devanagari; `small` or `medium` is a better default). The panel can ask
the backend to download it on first use, or you can run:

```bash
cd backend
python scripts/download_model.py --model small
```

`large-v3` is roughly 3 GB and `large-v3-turbo` roughly 1.6 GB; the panel warns in the status line and never
downloads on startup.

Set `SHREEOOS_API_URL` to override the backend URL (loopback only). Set
`SHREEOOS_PLAYER` to force an external player (`ffplay`, `mpv`, `vlc`,
`cplayer`, `mplayer`) if LibreOffice's media backend is unavailable.

## Manual Writer acceptance test

This must be run on a machine with LibreOffice 7.2+ and the ShreeOOS backend.
The sandbox cannot execute LibreOffice itself.

1. Install the `.oxt`; restart Writer; confirm **ShreeOOS** menu appears.
2. Start the backend with the fake engine for a deterministic smoke test:
   ```bash
   cd backend
   SHREEOOS_TRANSCRIPTION_ENGINE=fake uvicorn main:app --host 127.0.0.1 --port 8765
   ```
3. Open the panel, pick a WAV, choose **Marathi (मराठी)** and **small**, press
   **Start transcription**. Confirm progress → complete → transcript loaded
   (fake engine returns Devanagari words for `mr`).
4. Press **Insert transcript**. Confirm title, metadata table, Devanagari text,
   and a Marathi font. Confirm the document is still editable.
5. Press **Play**. Confirm only the word being pronounced highlights (in
   the panel caption immediately, and in the document), that it clears
   during pauses between sentences, and that it keeps moving even in fast
   speech; press **Stop**; confirm the original background colour is
   restored. Also try Play *before* inserting: the panel caption alone
   must still highlight live.
6. Put the cursor in a word (with “Click in a word to seek” on). Confirm audio
   seeks to that word.
7. Tools ▸ Load font file: install a Devanagari font; restart if needed; apply
   it to the selection; save as DOCX; reopen and confirm no tofu/reordering.
8. Tools ▸ Legacy: paste Kruti Dev text (`Hkkjr ,d fo'kky ns'k gSA`), set the
   run font to Kruti Dev 010, **Convert document**; expect
   `भारत एक विशाल देश है।`.
9. Tools ▸ Transliteration: select `श्री गणेशाय नमः`, convert to IAST; expect
   `śrī gaṇeśāya namaḥ`; convert back.
10. Tools ▸ Export: save ODT, DOCX, PDF, SRT, VTT, JSON; reopen and inspect.
11. Disconnect the network (or firewall-block all non-loopback traffic) and
    repeat steps 3–10. Nothing should fail.

## Architecture

```
Addons.xcu / ProtocolHandler.xcu
        │  org.shreeoos.writer:Panel
        ▼
dispatch.py (UNO ProtocolHandler)
        │
        ├── dialogs.py ── uno_ui.py (AWT dialogs, pickers, timer)
        │      ├── api_client.py  (loopback HTTP only)
        │      ├── transcript.py  (JSON/SRT/VTT/TXT/DOCX/ODT)
        │      ├── layout.py      (pure paragraph/run plan)
        │      ├── sync.py        (time → word index)
        │      ├── player.py      (media player + external fallback)
        │      ├── fonts.py       (install, family names, stacks)
        │      ├── legacy_fonts.py
        │      └── transliteration.py
        │
        └── document_ops.py (UNO: insert, styles, bookmarks, highlight,
                             font embedding, export, document metadata)
```

Pure modules have **no UNO import** and are covered by pytest. UNO modules are
imported only inside LibreOffice.

## Tests

```bash
python3 -m venv .venv
.venv/bin/pip install pytest
PYTHONPATH=writer-extension/pythonpath .venv/bin/python -m pytest writer-extension/tests -q
```

Tests cover: API client (including redirect refusal), transcript parsing
(JSON/SRT/VTT/TXT/DOCX/ODT), formatting, layout, sync, Kruti Dev conversion,
IAST/ITRANS/HK transliteration, font name parsing/install, document-format
maps, config, and `.oxt` packaging/manifest consistency.

## Known limits / honest notes

- **No LibreOffice in this sandbox.** The `.oxt` manifest, XML, Python compile,
  and pure logic are tested; the AWT dialog layout and media backend are manual.
- **Shivaji / DVB-TT** mappings are not guessed. A wrong mapping silently
  corrupts Marathi; load a verified JSON mapping via **Tools ▸ Load custom
  mapping…**.
- **ITRANS** support is “ITRANS-style” (common tokens, case-sensitive), not a
  claim of byte-for-byte compatibility with every ITRANS variant.
- **DOCX/ODT import** has no word timings; the extension interpolates timings
  across each paragraph so highlighting still works approximately. For exact
  sync, load the ShreeOOS JSON/SRT/VTT or the backend job.
- **External player fallback** can seek and stop; pause is stop+remember.
- **Font embedding** relies on LibreOffice's document settings and export
  filters. ODT is the most reliable; DOCX depends on the installed LO version.
- **Bookmark count**: one start/end bookmark per segment, not per word, so a
  long transcript stays responsive. If a user deletes a segment's bookmarks,
  that segment stops syncing.
- **Custom properties** (`ShreeOOS.Transcripts`) store timings/font metadata in
  the document. A format that drops user-defined properties loses sync after
  reopening; the transcript text remains.

## Privacy

- No analytics, telemetry, update checks, or cloud calls.
- The only network path is loopback HTTP to the local ShreeOOS backend.
- Redirects to non-loopback hosts are rejected in `api_client.py`.
- User audio paths and text stay local. Logs are not sent anywhere.
