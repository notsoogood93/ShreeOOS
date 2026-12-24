# Document 21: LibreOffice Writer Extension (Addendum)

> **Status:** Binding addendum to Documents 01–20. The twenty core documents are
> unchanged in scope; this document records the decisions, architecture, and
> acceptance gates for the optional LibreOffice Writer surface requested after
> the core specification was frozen.
>
> **Implementation status:** code complete and covered by a pure-logic test
> suite (127 tests at the time of writing). The in-Writer manual gate is **not
> yet signed off** because the implementation sandbox has no LibreOffice
> runtime. See [§12 Manual Writer acceptance gate](#12-manual-writer-acceptance-gate).

---

## 1. Purpose and relationship to Documents 01–20

Documents 01–20 specify a Tauri + React desktop application. This addendum
extends the same product with a **LibreOffice Writer extension** that reuses the
existing local backend and the same transcript/export/sync concepts. It does not
replace the desktop app, change the backend's trust model, or introduce a cloud
service.

Where this document and an earlier document disagree about the *extension*, this
document wins. Where they disagree about the core desktop app, the earlier
document still wins.

The extension is deliberately **thin**: all transcription, model management, and
audio decoding remain in the ShreeOOS backend. The extension is a client and a
Writer document editor.

### 1.1 Goals

1. Transcribe local audio from inside Writer and insert the result with the same
   export options defined by Document 11.
2. Highlight the word being spoken while audio plays, and let the user seek by
   clicking a word (Document 10 semantics).
3. Support Marathi and Sanskrit as first-class languages, with correct
   Devanagari shaping, matras, conjuncts, and no tofu.
4. Allow the user to choose output fonts, install their own fonts, and embed
   fonts in the document.
5. Convert legacy Marathi fonts (Kruti Dev/DevLys built in) and transliterate
   Devanagari ↔ IAST/ITRANS/Harvard-Kyoto.
6. Import finished transcripts from the local API **and** open exported
   transcript files from disk.
7. Start, monitor, and cancel transcription jobs without leaving Writer.
8. Start an **already installed** backend when it is not running, and offer a
   one-time model download through that backend when the selected model is
   missing. The add-on cannot install Python, ffmpeg, Whisper, or a backend.
9. Remain fully offline in normal operation. The only network peer is the
   loopback backend; a user-requested model download is performed by that
   backend, never by the Writer process.

### 1.2 Non-goals

- Editing the backend database directly.
- Bundling Python, ffmpeg, faster-whisper, Whisper weights, or the backend
  itself inside the `.oxt`.
- Downloading model files **from the Writer process**. The extension may ask the
  local backend to download one after the user starts a job with a missing
  model; the backend performs the one-time HTTPS download.
- Speaker diarization, which is a non-goal for v1 in Document 01.
- Replacing Writer's own spell-check, grammar, or tracked-changes features.
- Shipping guessed mappings for Shivaji, DVB-TT, or other legacy fonts. A wrong
  mapping silently corrupts Marathi; the extension requires a verified JSON
  table instead.
- Claiming byte-for-byte ITRANS compatibility with every historical variant.
  The extension implements the common, documented token set (see §9).

---

## 2. Architecture Decision Records (ADRs)

The playbook in Document 17 requires deviations and new architectural choices
to be recorded. These ADRs are normative for the addendum.

### ADR-EXT-001 — Ship a Python UNO `.oxt`, not an OOXML-only macro

**Context:** The product requirement is in-Writer transcription, insertion,
highlighting, fonts, and conversion. A DOCX-only pipeline cannot highlight while
audio plays or manipulate the live document.

**Decision:** Build a LibreOffice extension (`.oxt`) whose component is a Python
UNO `ProtocolHandler`, with AWT dialogs. Target LibreOffice 7.2+ (bundled Python
3.8+); code is kept Python-3.9-syntax-compatible for LO 24.8 and later.

**Consequences:**
- Full access to Writer ranges, bookmarks, styles, fonts, and export filters.
- Requires a UNO runtime that cannot be exercised in the implementation sandbox;
  the manual gate in §12 is mandatory.
- Python modules are cached by LibreOffice; a restart is required after code
  changes.

### ADR-EXT-002 — Two transcript sources: loopback API and local files

**Context:** Users may have just transcribed in ShreeOOS, or may have a JSON/SRT/
VTT/TXT/DOCX/ODT file from an earlier session. A closed Writer window must not
force a re-transcription.

**Decision:** Support both. The API client is loopback-only; the file loader uses
the standard library and never touches the database.

**Consequences:** Users can work without the backend for review/convert/export.
The backend is required only for new transcription jobs and API browsing.

### ADR-EXT-003 — LibreOffice media player first, external player fallback

**Context:** `com.sun.star.media` is present in most desktop builds but absent in
some minimal/headless packages. A silent failure would break the core promise
("highlight as the audio plays").

**Decision:** Try `com.sun.star.media.Manager`; if unavailable, fall back to
`ffplay`, `mpv`, `cvlc`/`vlc`, or `mplayer`; if none exists, offer a silent
review clock so the user can still proof timing. `SHREEOOS_PLAYER` forces a
specific external player.

**Consequences:** Highlighting is available even without an audio device or a
media backend, but silent review is not audible and is labelled as such.

### ADR-EXT-004 — Install fonts per user; embed at document level

**Context:** An extension cannot reliably inject a private font into a running
LibreOffice process, and users need Devanagari fonts that may not be installed.

**Decision:** Copy user-chosen TTF/OTF/TTC/OTC files into the per-user font
directory, refresh the platform font cache, and tell the user to restart Writer
if the font list is stale. Enable Writer's document font-embedding settings for
ODT/DOCX.

**Consequences:** Installed fonts become available to all applications (the
platform's font model). Embedding fidelity depends on the Writer version and
output filter; ODT is the most reliable.

### ADR-EXT-005 — Verified legacy mappings only

**Context:** Kruti Dev/DevLys mappings are well documented and testable. Shivaji
and DVB-TT mappings are inconsistently published; a guess produces plausible-
looking but wrong Marathi.

**Decision:** Ship Kruti Dev 010 and DevLys 010 (same table) with known-answer
tests. For every other legacy font, require a user-supplied JSON mapping
(`forward`, `reverse`, optional `consonants` and control characters).

**Consequences:** The extension refuses to pretend it can convert unsupported
fonts. The UI explains how to load a verified mapping.

### ADR-EXT-006 — Segment bookmarks + a user-defined property

**Context:** Word-level bookmarks for a multi-hour transcript would create tens
of thousands of document objects. Writer becomes slow and fragile.

**Decision:** Insert one bookmark pair per segment
(`SHREEOOS_<block_id>_S####_A/_B`). Store timings, language, font, and audio path
as JSON in the document user property `ShreeOOS.Transcripts` (version 1, at most
12 blocks). Word *n* is the *n*-th whitespace-delimited token inside the segment
range.

**Consequences:**
- Word lookup is proportional to the tokens in one segment, not the whole
  document.
- If a user deletes a segment's bookmarks, only that segment stops syncing.
- A format that drops user-defined properties loses timing after save/reopen;
  the text remains, and the user can re-insert/load the transcript.


### ADR-EXT-007 — Loopback-only, no telemetry, no redirects

**Context:** Document 15 makes offline/privacy non-negotiable. A local service
could be compromised or misconfigured and redirect the extension to the
internet.

**Decision:**
- `Config`/`ApiClient` accept only `http(s)://127.0.0.1`, `localhost`, or `::1`.
- Absolute URLs passed to the transport are rejected.
- Redirects to non-loopback hosts are rejected.
- No cookies, credentials, telemetry, update checks, or crash uploads.
- The extension does not read the ShreeOOS database directly.

**Consequences:** A remote backend URL cannot be configured, even deliberately.
This is a product invariant, not a preference.

### ADR-EXT-008 — Launch an installed backend; model download is backend-owned

**Context:** The Writer add-on is a client. A fresh user can install the `.oxt`
and still see "backend offline" because the Python/Whisper backend is a separate
product. Bundling that stack in a LibreOffice extension is not viable (Python
ABI, native wheels, ffmpeg, and multi-GB weights). Conversely, a first
transcription can fail because the selected model is not installed.

**Decision:**
- On panel open/refresh, if the loopback health check fails, try known install
  locations (and an explicit `SHREEOOS_BACKEND_CMD` / `backend_command`
  override) and launch one detached candidate, hidden on Windows. Poll `/health/`
  for readiness. Never use a shell.
- If no backend is installed, show an actionable message; do not pretend to
  install one.
- When the selected model is absent, call the backend's
  `POST /api/v1/models/{size}/download` endpoint, poll the download job, then
  create the transcription job. The download is user-initiated by pressing
  **Start transcription**; the Writer process never contacts Hugging Face.
- Keep the config switch `auto_download_models` (default on) so a user can
  require the CLI path instead.

**Consequences:** A normal installed backend becomes one-click from Writer. A
machine with only the `.oxt` still needs a one-time backend install. The
download endpoint must be present in the backend version being used; older
backends produce a clear "update ShreeOOS" message instead of a silent failure.

---

## 3. Component map

```
Addons.xcu / ProtocolHandler.xcu
        │  org.shreeoos.writer:Panel | Transcribe | Tools | Help | About
        ▼
dispatch.py  (UNO ProtocolHandler, implementation org.shreeoos.writer.Handler)
        │
        ├── dialogs.py ── uno_ui.py  (AWT modeless dialogs, pickers, timer)
        │      ├── api_client.py       loopback HTTP client
        │      ├── backend_launcher.py launch an installed backend (detached)
        │      ├── config.py           atomic JSON settings
        │      ├── transcript.py       JSON/SRT/VTT/TXT/DOCX/ODT import + exports
        │      ├── layout.py           pure paragraph/run plan (Doc 11 parity)
        │      ├── sync.py             position → word/segment
        │      ├── player.py           UNO media → external → silent
        │      ├── fonts.py            install, family names, script stacks
        │      ├── legacy_fonts.py     Kruti Dev/DevLys → Unicode
        │      └── transliteration.py  Devanagari ↔ IAST/ITRANS/HK
        │
        └── document_ops.py  (UNO: insert, styles, bookmarks, highlight,
                              font embedding, legacy/transliteration selection,
                              export, transcript save)
```

**Pure modules** (`api_client`, `backend_launcher`, `config`, `transcript`, `layout`, `sync`,
`fonts`, `legacy_fonts`, `transliteration`, `document_convert`, `formatting`)
must not import `uno`, so they run in CI without LibreOffice. `dialogs`,
`document_ops`, `player`, `uno_ui`, and `dispatch` import UNO and are exercised
only inside Writer.

---

## 4. Functional requirements

### 4.1 Transcription

- The panel lists completed jobs from `GET /api/v1/transcribe/`.
- `POST /api/v1/transcribe/` starts a job with `audio_path`, `model_size`, and
  `language` (`auto`, `mr`, `sa`, `hi`, `en`, plus the backend's supported set).
- The panel polls `GET /api/v1/transcribe/{id}` every 700 ms and shows progress.
- `POST /api/v1/transcribe/{id}/cancel` cancels a queued/running job.
- On completion, the panel fetches `GET /api/v1/transcribe/{id}/transcript` and
  builds a `Transcript`.
- API errors are shown in the panel with a plain-language next step; the
  extension never crashes Writer on a network error.
- If the backend is not running, the panel tries the configured/detected
  backend once and polls `/health/` for up to 25 s. If none is installed, the
  status bar says so and points at Help.
- Before creating a job, the panel checks `GET /api/v1/models/`. If the selected
  model is missing and `auto_download_models` is on, it starts the backend
  download and waits for completion, then queues the job.

### 4.2 Transcript import

| Format | Source | Timing | Words |
|---|---|---|---|
| ShreeOOS JSON | API or file | Exact | Exact if `words[]` present |
| SRT | File | Cue-level | Interpolated within each cue |
| WebVTT | File | Cue-level | Interpolated within each cue |
| TXT/Markdown | File | `[MM:SS]`/`[HH:MM:SS]` prefixes or whole-file distribution | Interpolated |
| DOCX | File | Paragraph-level | Interpolated |
| ODT | File | Paragraph-level | Interpolated |

DOCX/ODT extraction uses `zipfile` + XML parsing, not `python-docx`/`odfpy`,
because LibreOffice may not have those packages. Tables are skipped so metadata
tables are not mistaken for transcript text.

### 4.3 Insertion (Document 11 parity)

The insert panel offers:

- title;
- metadata rows (`name`, `duration`, `language`, `model`, `transcribed_at`,
  `total_words`, `total_segments`, `audio_path` where available);
- optional timestamps with `MM:SS`, `HH:MM:SS`, or seconds;
- optional low-confidence highlighting (below the configured threshold);
- font family and size;
- configurable line spacing and page margins (margins are opt-in and apply to the current page style);
- insert at end (default) or at the cursor.

Paragraph styles `ShreeOOS Body`, `ShreeOOS Title`, `ShreeOOS Metadata`, and the
character style `ShreeOOS Timestamp` are created on first insert. Latin, Asian,
and Complex font slots are all set, because Writer chooses among them by script.
RTL paragraphs get right alignment and, where supported, `RL_TB` writing mode.

### 4.4 Playback and sync

- Play/Pause, Stop, Seek-to-cursor, time display, click-to-seek checkbox.
- The current word receives a temporary background colour; the previous colour
  is restored when the word changes or playback stops.
- Word lookup tolerates small gaps (≤0.75 s) and a short tail (≤0.5 s) to avoid
  flicker.
- Placing the cursor in a word seeks to `word.start - 0.05 s` when click-to-seek
  is enabled.
- If audio is missing/unplayable, silent review advances a monotonic clock so
  highlighting and proofing still work.

### 4.5 Fonts

- Curated Devanagari fonts: Noto Sans/Serif Devanagari, Nirmala UI, Mangal,
  Kohinoor Devanagari, Lohit Devanagari, Sahadeva, Shobhika, Sanskrit 2003,
  Kokila, Aparajita, Utsaah, Arial Unicode MS.
- Curated Arabic/Hebrew/CJK fonts for RTL and CJK documents.
- User font loading from TTF/OTF/TTC/OTC; family name read from the font `name`
  table without external libraries.
- Script-aware default font selection; the user can type any family name.
- Document font embedding for ODT/DOCX.

### 4.6 Legacy conversion

- Built in: Kruti Dev 010 and DevLys 010 (one verified table).
- Correct visual-order handling: short-i moves after the consonant cluster;
  reph moves before it; nukta and conjuncts are preserved; Devanagari digits are
  optional.
- Convert selection or document runs whose font is a known legacy font.
- Custom JSON mapping for any other verified font.
- Explicit refusal + guidance for unknown fonts.

### 4.7 Transliteration

- Devanagari ↔ IAST, ITRANS-style, Harvard-Kyoto.
- Longest-match greedy scanning, with lookahead for ambiguous Latin sequences
  (e.g. `ai`, `au`, `tha` vs `t`+`ha`).
- Round-trip tests for Marathi and Sanskrit samples, including `ळ`, `ॲ`, `ॐ`,
  `क्ष`, `ज्ञ`, `श्री`, and visarga/anusvara.
- Marathi-specific letters: ळ, ऱ, ॲ, ऑ; Sanskrit marks: ं, ँ, ः, ॐ.

### 4.8 Export

| Format | Path | Notes |
|---|---|---|
| ODT | Writer `writer8` | Best font embedding |
| DOCX | Writer `MS Word 2007 XML` | Opens in Word and Writer |
| PDF | Writer `writer_pdf_Export` | Visual fidelity; not editable |
| HTML | Writer `HTML (StarWriter)` | For web/preview |
| TXT | Generated (UTF-8) | Transcript or document text |
| SRT | Generated | Cue-level subtitles |
| VTT | Generated | WebVTT |
| JSON | Generated | `shreeoos.transcript/1` |

---

## 5. Data contracts

### 5.1 API payloads reused

The extension consumes the existing API shapes from Document 05:

- job: `job_id`, `status`, `progress`, `name`, `audio_path`, `language`,
  `detected_language`, `model_size`, `duration_seconds`, `error`.
- transcript: `segments[]` with `index`, `start`, `end`, `text`, `words[]`;
  each word has `start`, `end`, `text`, `confidence`.

`from_api` accepts both the current nested shape and a legacy flat `words[]`
list, and renumbers global word indices deterministically.

### 5.2 Document property

```json
{
  "version": 1,
  "blocks": [
    {
      "block_id": "20261224120000-a1b2c3",
      "job_id": "…",
      "name": "interview",
      "title": "interview",
      "audio_path": "/home/user/audio/interview.wav",
      "language": "mr",
      "model_size": "small",
      "duration": 123.4,
      "font_family": "Noto Sans Devanagari",
      "font_size": 12.0,
      "inserted_at": "2026-12-24T12:00:00",
      "segments": [
        {
          "index": 0,
          "start": 0.0,
          "end": 2.8,
          "word_count": 5,
          "global_word_start": 0,
          "bookmark_start": "SHREEOOS_…_S0000_A",
          "bookmark_end": "SHREEOOS_…_S0000_B"
        }
      ],
      "words": [[0.0, 0.42], [0.5, 0.91]]
    }
  ]
}
```

The property is best-effort: if the document format drops it, the transcript text
remains and the user can reload the source transcript.

### 5.3 Bookmark naming

`SHREEOOS_<block_id>_S<segment:04d>_A` and `…_B`. Names are unique within the
document; `_bookmark()` reuses an existing name rather than duplicating it.

---

## 6. Offline and security invariants

These are release-blocking, matching Document 15:

1. No outbound network connection except loopback HTTP to the backend.
2. No absolute/remote API URLs; no redirect to a non-loopback host.
3. No credentials, cookies, telemetry, analytics, or update checks.
4. No user content (audio path, transcript text, filenames) in logs or error
   dialogs sent anywhere off-machine.
5. No direct SQLite access from the extension.
6. External players are launched only with an explicit local file path and a
   fixed argument vector (no shell interpolation).
7. Settings are written atomically under the user's config directory; corrupt
   settings fall back to defaults.

The automated suite tests (1)–(3) and (7). A firewall-blocked end-to-end run is
part of §12.

---

## 7. Packaging

An `.oxt` is a ZIP whose root contains `description.xml` and `META-INF/`.

Required entries:

- `description.xml` — identifier `org.shreeoos.writer`, version, minimal LO
  version, display name, icon, publisher, release notes.
- `META-INF/manifest.xml` — every file, with media types:
  - `application/vnd.sun.star.uno-component;type=Python` for `dispatch.py`;
  - `application/vnd.sun.star.configuration-data` for the two XCU files;
  - `text/x-python` for the package modules;
  - `application/vnd.sun.star.package-bundle-description` for `description.xml`.
- `Addons.xcu` — `AddonUI › AddonMenu`, `OfficeMenuBar`, and `OfficeToolBar`,
  all scoped to `com.sun.star.text.TextDocument`.
- `ProtocolHandler.xcu` — `HandlerSet` node named exactly
  `org.shreeoos.writer.Handler`, `Protocols = org.shreeoos.writer:*`.
- `dispatch.py` — component at package root.
- `pythonpath/shreeoos_writer/` — importable package.

Build:

```bash
python3 writer-extension/build.py
# -> writer-extension/dist/shreeoos-writer.oxt
```

`build.py` fails if a Python file is missing from the manifest, if a required
file is absent, or if any XML/XCU file does not parse. The build output is a
generated artifact and is therefore excluded from Git.

---

## 8. Test strategy

### 8.1 Automated (no LibreOffice required)

`writer-extension/tests/` covers:

- API client: success paths, 404/409 mapping, offline error, absolute-URL
  rejection, redirect rejection, list-shape normalization.
- Config: loopback validation, IPv6 bracketing, atomic save/load, corrupt-file
  fallback.
- Transcript: API nested/flat payloads, NFC, ZWJ/ZWNJ, SRT/VTT round-trip, TXT
  timestamps, JSON round-trip, DOCX/ODT extraction and table skipping.
- Formatting: timestamp styles, durations, script detection, RTL, font stacks.
- Layout: title/metadata/runs, confidence marks, RTL alignment, options.
- Sync: boundary/gap/tail tolerance, callbacks, segment lookup.
- Legacy fonts: known Kruti Dev vectors, digits, Marathi ळ, round-trip, custom
  mapping, unknown-font refusal.
- Transliteration: round-trip and expected outputs for IAST/ITRANS/HK.
- Fonts: synthetic TTF `name` table, install, invalid magic, curated dedupe.
- Document convert: filter names/extensions, transcript bytes, filenames.
- Packaging: build, manifest completeness, XML parsing, no `.pyc`, Python 3.9
  syntax compatibility, ruff lint/format clean.
- Dialog control names: every control referenced by a dialog is built (static
  guard against `getControl()` typos).

Run:

```bash
PYTHONPATH=writer-extension/pythonpath .venv/bin/python -m pytest writer-extension/tests -q
.venv/bin/ruff check writer-extension --config writer-extension/pyproject.toml
.venv/bin/ruff format --check writer-extension --config writer-extension/pyproject.toml
```

### 8.2 UNO smoke harness (optional local)

A full fake-UNO harness for dialogs is **not** claimed here; mocking every AWT
service tends to test the mock. Instead, the manual gate below is the source of
truth for UNO integration, and the pure modules carry the automated coverage.

---

## 9. Known limitations and deviations

| Item | Limitation | Mitigation |
|---|---|---|
| No LO in implementation sandbox | Dialog geometry, listener signatures, media calls, and XCU loading are unverified at runtime | Mandatory §12 gate on a real Writer install |
| Legacy fonts other than Kruti/DevLys | No verified built-in mapping | Load a JSON mapping; do not auto-detect |
| ITRANS | Common token set, not every historical variant | IAST is the reference; round-trip tests |
| DOCX/ODT import | No word timings | Interpolated timing; use JSON/SRT/VTT/API for exact sync |
| External player pause | No portable IPC | Pause = stop + remember position |
| Font embedding | Depends on LO version/filter | Prefer ODT; verify DOCX on target machine |
| Deleted bookmarks | Segment stops syncing | Re-insert or reload the transcript |
| `ShreeOOS.Transcripts` dropped by format | Timing lost after reopen | Text remains; reload source |
| Silent review | Not audible | Clearly labelled in the panel |
| Backend not installed | Auto-start has nothing to launch; the `.oxt` ships no Python/Whisper | Panel says "not installed" and points at the one-time backend setup; auto-start works once installed |
| Older backend | No model-download endpoint | Clear "update ShreeOOS" message; CLI downloader still works |
| Large model download | `large-v3` is ~3 GB and needs internet once | User initiates it by pressing Start; progress is shown; never downloaded on panel open |

---

## 10. Requirements traceability

| Requirement (user request) | Where implemented | Verification |
|---|---|---|
| Insert transcripts with Doc 11 options | `layout.py`, `document_ops.insert_transcript` | `test_layout.py`, manual §12 |
| Highlight while audio plays | `sync.py`, `player.py`, `document_ops.word_range` | `test_sync.py`, manual §12 |
| Change/load/embed fonts | `fonts.py`, `document_ops.apply_font/set_embed_fonts` | `test_fonts.py`, manual §12 |
| Legacy conversion | `legacy_fonts.py`, `document_ops.convert_*` | `test_legacy_fonts.py`, manual §12 |
| Devanagari ↔ IAST/ITRANS/HK | `transliteration.py` | `test_transliteration.py` |
| Multilingual, Marathi/Sanskrit primary | `formatting.LANGUAGES`, font stacks, UI | `test_formatting.py`, manual §12 |
| Browse API + open files | `api_client.py`, `transcript.load_file` | `test_api_client.py`, `test_transcript.py` |
| Start/cancel/monitor jobs | `api_client.py`, `dialogs.MainDialog` | `test_api_client.py`, manual §12 |
| Fully offline | `config.py`, `api_client.py` | `test_config.py`, `test_api_client.py`, firewall run |
| Windows 10/11 + Linux | stdlib-only pure code; platform font dirs/players | manual §12 on both |
| Auto-start installed backend | `backend_launcher.py`, `dialogs._list_jobs_with_autostart` | `test_backend_launcher.py`, manual §12 |
| One-time model download | `api_client`, `dialogs`, backend model route | `test_model_download_service.py`, manual §12 |
| Tests runnable without LO | pure modules + package tests | 127 tests pass |

---

## 11. Rollout

1. Land the extension code and automated tests (this branch).
2. Build the `.oxt` in CI and attach it to the release artifact (not committed
   to Git).
3. Run §12 on Windows 10/11 with LibreOffice 7.2+ and on Linux with LO 24.8+.
4. Fix any runtime findings; re-run automated tests.
5. Sign off §13 and update `20_MASTER_CHECKLIST.md` section 9.
6. Only then call the extension "released"; until then it is "code complete,
   pending Writer gate".

---

## 12. Manual Writer acceptance gate

Prerequisites: LibreOffice 7.2+, ShreeOOS backend on `127.0.0.1:8765`, and (for
step 3) the fake engine for deterministic Devanagari.

1. Install `dist/shreeoos-writer.oxt` via **Tools ▸ Extension Manager ▸ Add**;
   restart Writer. The **ShreeOOS** menu and toolbar appear; **Tools ▸ Add-Ons**
   also lists the panel and help.
2. Open a Writer document. **ShreeOOS ▸ Open ShreeOOS Panel** opens one modeless
   window (the heading shows the extension version). Re-invoking the command
   focuses the existing window, not a duplicate. Click the title-bar **X** and
   confirm the panel closes; reopen it and confirm there is still only one.
3. With the backend stopped, reopen the panel and confirm it auto-starts an
   installed backend and re-queues any job left in `queued`/`processing` by a
   previous shutdown. Then start the backend manually for the deterministic test:
   ```bash
   cd backend
   SHREEOOS_TRANSCRIPTION_ENGINE=fake uvicorn main:app --host 127.0.0.1 --port 8765
   ```
   Select a WAV, **Marathi (मराठी)**, **small**, **Start transcription**.
   Progress reaches 100%, the transcript loads, and the list shows the job.
   Also test auto-start: stop the backend, reopen the panel. If the backend is
   installed in a known location (or `SHREEOOS_BACKEND_CMD` is set), the panel
   starts it and connects without a manual command. With only the `.oxt`
   installed, confirm the panel says the backend is not installed rather than
   hanging or crashing.
4. With the backend running and `small` removed from `models/`, press
   **Start transcription**. Confirm the panel reports the download, waits, then
   queues the job; confirm no Writer process opens a non-loopback connection.
5. Press **Insert transcript**. Title, metadata table, Devanagari body, and
   timestamps (if enabled) appear. The document remains editable. The paragraph
   styles exist in the style list.
6. Press **Play**. The current word highlights and advances; **Pause** stops the
   clock; **Stop** clears the highlight and restores the original background.
7. Enable **Click in a word to seek**, place the cursor in a word, and confirm
   audio seeks near that word.
8. Close and reopen Writer. The panel restores the block from
   `ShreeOOS.Transcripts`; **Play** still highlights (bookmarks intact).
9. **Tools ▸ Load font file…** install a Devanagari font. Apply it to a
   selection. Save as DOCX, reopen, confirm no tofu and correct matras.
10. **Tools ▸ Fonts & Conversion**. Paste Kruti Dev text
   `Hkkjr ,d fo'kky ns'k gSA`, set the run's font to Kruti Dev 010, choose
   **Convert document**; expect `भारत एक विशाल देश है।`.
11. Select `श्री गणेशाय नमः`, transliterate to IAST; expect
    `śrī gaṇeśāya namaḥ`; convert back.
12. Export ODT, DOCX, PDF, HTML; save SRT, VTT, JSON, TXT. Reopen each and
    inspect. DOCX must open in Word.
13. Block all non-loopback traffic (firewall or network disconnect) and repeat
    steps 3–11. Nothing fails, and no outbound connection is observed.
14. Check a Marathi document with conjuncts (`क्ष`, `ज्ञ`, `श्री`), matras, ळ,
    and a Sanskrit `ॐ`/visarga sample. No boxes, no reordering, no missing
    diacritics.
15. Open an Arabic sample; confirm right alignment and shaped glyphs. (Arabic is
    not a transcription target, but the UI and layout must not corrupt it.)

Record OS, LibreOffice version, font versions, and pass/fail per step in the
release ticket. Any failure blocks release.

---

## 13. Acceptance checklist (addendum)

- [ ] `.oxt` builds from a clean checkout with `python3 writer-extension/build.py`
- [ ] `META-INF/manifest.xml` lists every packaged file
- [ ] `description.xml`, `Addons.xcu`, and `ProtocolHandler.xcu` parse and load
- [ ] 127 automated tests pass without LibreOffice
- [ ] Ruff check and format check pass for `writer-extension/`
- [ ] Python 3.9 syntax check passes for every extension module
- [ ] Menu, toolbar, and Tools ▸ Add-Ons entries appear in Writer
- [ ] Panel opens once and focuses on repeat invocation
- [ ] Transcription start/monitor/cancel works against the local backend
- [ ] An installed backend is auto-started; a missing one produces an actionable message
- [ ] A missing model is downloaded once through the backend, then the job runs
- [ ] Insert preserves all selected Doc 11 options
- [ ] Playback highlights the current word and restores colour on stop
- [ ] Click-to-seek moves audio to the selected word
- [ ] Bookmarks and `ShreeOOS.Transcripts` survive save/reopen
- [ ] User font installs and embeds; DOCX/ODT reopen without tofu
- [ ] Kruti Dev known-answer conversion passes in a real document
- [ ] IAST/ITRANS/HK conversion passes on the same selection
- [ ] ODT/DOCX/PDF/HTML/SRT/VTT/JSON/TXT export each reopen correctly
- [ ] Firewall-blocked run completes with no outbound traffic
- [ ] Windows 10/11 and Linux both pass this gate

---

## 14. Document history

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-24 | ShreeOOS engineering | Addendum created: ADRs, architecture, requirements, packaging, test strategy, manual gate |
| 1.1 | 2026-12-24 | ShreeOOS engineering | Backend auto-start and one-time, backend-owned model download (ADR-EXT-008); amended §1.2 non-goals; added download endpoints and acceptance steps |
| 1.2 | 2026-12-24 | ShreeOOS engineering | Explicitly closeable dialogs (title-bar X), version in the panel heading, and restart recovery for queued/processing jobs |
| 1.3 | 2026-12-24 | ShreeOOS engineering | Whisper transcription no longer calls ffprobe for duration (compressed audio decodes via PyAV); Cancel/Refresh recover the real terminal job status instead of a stale “Queued” label |
| 1.4 | 2026-12-24 | ShreeOOS engineering | Pin PyAV <19 (faster-whisper 1.2.1 calls the removed `av.open(metadata_errors=...)`); report the mismatch as a clear engine error |
| 1.5 | 2026-12-24 | ShreeOOS engineering | Keep the panel live during long CPU jobs: watchdog recovers a dropped UNO timer callback, and the status line shows elapsed seconds while processing |
| 1.6 | 2026-12-24 | ShreeOOS engineering | Poll thread wakes the UI directly; Refresh reads the backend synchronously; an opened panel attaches to a running job and names the job blocking a queued one |
| 1.7 | 2026-12-24 | ShreeOOS engineering | Wake an idle LibreOffice on Windows: post WM_NULL to the dialog HWND after queueing the async callback, so progress repaints without a click |
| 1.8 | 2026-12-24 | ShreeOOS engineering | Force a dialog peer repaint after label/progress changes and write a local UI-plumbing trace to `%TEMP%\shreeoos-writer.log` for field diagnosis |
| 1.9 | 2026-12-24 | ShreeOOS engineering | Fix the repaint call: `XWindowPeer.invalidate` takes an InvalidateStyle short, not a Rectangle. The old call raised CannotConvertException on every update, so the model changed but the panel never repainted |
| 2.0 | 2026-12-24 | ShreeOOS engineering | Set the completed-jobs list through `UnoControlListBoxModel.StringItemList` (the control method is not present on every build) and assert a real row in the LibreOffice smoke test |
| 2.1 | 2026-12-24 | ShreeOOS engineering | Offer `large-v3-turbo` (~1.6 GB): near large-v3 accuracy with a four-layer decoder, much faster than large-v3 on CPU |

---

**End of Document 21: LibreOffice Writer Extension (Addendum)**
