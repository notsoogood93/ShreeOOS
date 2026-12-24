# Document 19 of 20: Task Breakdown

---

# 19_TASK_BREAKDOWN.md

## Purpose of This Document

This document atomizes the milestones defined in `18_PROJECT_ROADMAP.md` into individually completable tasks. Each task is scoped to be a single work session for one contributor (human or AI agent) — small enough to verify against the Definition of Done in `17_AI_DEVELOPMENT_PLAYBOOK.md`, large enough to represent real progress.

Every task includes: an ID, the milestone it belongs to, its dependencies, the specification document(s) governing its correctness, and explicit acceptance criteria. Tasks without acceptance criteria should not be started — if criteria are unclear, resolve the ambiguity (via ADR, per Document 17) before writing code.

---

## Task ID Convention

Tasks are numbered `M{milestone}-{sequence}`, e.g., `M0-01`, `M2-14`. This makes dependency references unambiguous across the whole breakdown. Task status is tracked as one of: `TODO`, `IN PROGRESS`, `BLOCKED`, `DONE`. This document lists tasks in their initial `TODO` state as a template — an actual project tracker (issue tracker, kanban board, etc.) should mirror this list and update status live.

---

## Milestone 0: Environment & Repository Bootstrap

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M0-01 | Scaffold repository directory tree | — | 06, 07 | Directory structure matches frontend/backend architecture docs exactly; no extraneous top-level folders |
| M0-02 | Pin toolchain versions (Node, Python, Rust, Tauri CLI) | M0-01 | 01 | `package.json`, `pyproject.toml`/`requirements.txt`, and `rust-toolchain.toml` all specify exact versions matching the technology stack table |
| M0-03 | Initialize Git repository, commit skeleton | M0-01 | 13 | `.gitignore` excludes build artifacts, models, and local DB files; first commit contains only skeleton |
| M0-04 | Set up FastAPI app with `/health` endpoint | M0-02 | 05, 07 | `GET /health` returns `200 OK` with a JSON body containing at least a status field |
| M0-05 | Set up Tauri shell to launch blank window and spawn backend process | M0-02, M0-04 | 03, 07 | `npm run tauri dev` opens a window; backend process is spawned and reachable from the frontend |
| M0-06 | Configure SQLite with WAL mode and busy timeout | M0-04 | 04 | `PRAGMA journal_mode` returns `wal`; busy timeout set to the value specified in Document 04 |
| M0-07 | Set up linting/formatting tooling (frontend and backend) | M0-01 | 13 | `npm run lint` and the Python linter/formatter both run clean on the skeleton with zero errors |
| M0-08 | Set up CI skeleton (lint + build on push) | M0-07 | 16 | CI pipeline runs on push and fails the build if lint or build fails |
| M0-09 | Verify zero network activity at startup | M0-05, M0-06 | 15 | Packet capture or firewall-blocked smoke test shows no outbound connection attempts during app startup |
| M0-10 | Write and pass Milestone 0 exit-criteria smoke test | M0-01 through M0-09 | 18 (Milestone 0 section) | All exit criteria in Document 18's Milestone 0 section pass |

---

## Milestone 1: Walking Skeleton (v0.1)

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M1-01 | Implement native file-open dialog | M0-05 | 06 | User can select a `.wav` or `.mp3` file via OS-native dialog; path is passed to backend |
| M1-02 | Implement FFmpeg-based audio metadata probe endpoint | M0-04 | 05, 08 | Endpoint returns duration, sample rate, and channel count for a valid audio file; returns a structured error for invalid/corrupt files |
| M1-03 | Implement audio decoding pipeline for waveform data | M1-02 | 08 | Backend produces downsampled peak data suitable for waveform rendering without loading the full file into memory at once |
| M1-04 | Render waveform component in frontend | M1-03 | 06, 12 | Waveform renders correctly for both mono and stereo test files; renders correctly at various zoom levels |
| M1-05 | Implement playback engine (play/pause/seek) | M1-01 | 06, 08 | Play, pause, and seek-by-click-on-waveform all function correctly; playback position updates the UI in real time |
| M1-06 | Handle unusual audio inputs gracefully | M1-02, M1-05 | 08 | App does not crash on unusual sample rates, very short (<1s) clips, or silent-only audio; user-facing error shown for unsupported formats |
| M1-07 | Perform minimal end-to-end packaging dry run | M1-05 | 16 | A near-empty app packages successfully into an installable artifact, surfacing packaging issues early per the roadmap's risk register |
| M1-08 | Write and pass Milestone 1 exit-criteria smoke test | M1-01 through M1-07 | 18 (Milestone 1 section) | All exit criteria in Document 18's Milestone 1 section pass, including the `.wav`/`.mp3` open-and-play test and the zero-network-activity check |

---

## Milestone 2: First Transcript (v0.3)

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M2-01 | Create transcription job schema in SQLite | M0-06 | 04 | Schema matches Document 04 exactly; migration is reversible |
| M2-02 | Implement job submission endpoint | M2-01, M1-02 | 05 | Submitting a valid audio file path creates a job row in `queued` status and returns a job ID |
| M2-03 | Integrate faster-whisper with smallest model size | M2-02 | 09 | Given a queued job, backend loads the tiny/base model locally and produces a transcript with word-level timestamps |
| M2-04 | Implement job status polling endpoint | M2-02 | 05 | Endpoint correctly reflects `queued` → `processing` → `complete`/`failed` transitions |
| M2-05 | Implement job queue/worker to process one job at a time | M2-03 | 07, 09 | Jobs process sequentially without race conditions; a second submitted job remains `queued` until the first completes |
| M2-06 | Benchmark tiny/base model performance on reference low-end hardware | M2-03 | 18 (Risk Register) | Benchmark results recorded; minimum hardware requirements documented per the roadmap's risk mitigation |
| M2-07 | Display plain-text transcript with timestamps in frontend | M2-04 | 06, 10 | Completed job's transcript displays as plain text; word-level timestamps are present in underlying data even though not yet editable |
| M2-08 | Verify Unicode correctness for non-Latin transcription output | M2-03 | 09, 14 | A Hindi or Arabic test clip transcribes with correct Unicode output; no mojibake, no dropped diacritics/combining marks |
| M2-09 | Handle transcription failures gracefully | M2-05 | 09 | Corrupt audio, silent audio, and unsupported language inputs produce a `failed` status with a clear, non-leaking error message (no stack traces exposed to the user) |
| M2-10 | Verify model loads from local filesystem only, no download attempt mid-session | M2-03 | 15 | Once a model file is present on disk, no network call occurs during job processing |
| M2-11 | Write and pass Milestone 2 exit-criteria smoke test | M2-01 through M2-10 | 18 (Milestone 2 section) | All exit criteria in Document 18's Milestone 2 section pass |

---

## Milestone 3: Proofing Alpha (v0.5)

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M3-01 | Implement synced text/audio editor component shell | M2-07 | 10, 06 | Editor renders transcript text with word-level spans mapped to timestamps |
| M3-02 | Implement click-to-seek on word | M3-01, M1-05 | 10 | Clicking any word seeks playback to within the tolerance defined in Document 10 |
| M3-03 | Implement playback cursor highlighting | M3-01, M1-05 | 10 | Currently playing word is visually highlighted and updates in sync with audio position |
| M3-04 | Implement text editing with timestamp preservation | M3-01 | 10 | Editing a word's text does not corrupt its timestamp; inserting/deleting words correctly shifts or preserves timestamps of neighboring words per the rules in Document 10 |
| M3-05 | Implement undo/redo | M3-04 | 10, 13 | Undo/redo correctly reverses/reapplies both text and timestamp-affecting edits |
| M3-06 | Implement autosave | M3-04 | 04, 10 | Edits persist to SQLite on a defined interval or on blur/pause; app restart restores the last autosaved state exactly |
| M3-07 | Verify RTL and complex-script editing correctness | M3-04 | 10, 14 | Cursor movement, selection, and editing behave correctly for Arabic/Hebrew (RTL) and Devanagari (complex script) test fixtures |
| M3-08 | Implement keyboard-first navigation for the editor | M3-01 | 12 | All editor actions (seek, play/pause, edit, undo/redo) are reachable via documented keyboard shortcuts without a mouse |
| M3-09 | Write and pass Milestone 3 exit-criteria smoke test | M3-01 through M3-08 | 18 (Milestone 3 section) | All exit criteria in Document 18's Milestone 3 section pass |

---

## Milestone 4: Export Beta (v0.7)

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M4-01 | Implement DOCX export pipeline using python-docx | M3-06 | 11 | Exporting a completed, edited transcript produces a valid `.docx` file |
| M4-02 | Implement font embedding/subsetting for exported documents | M4-01 | 11 | Exported documents referencing non-Latin scripts embed or reference appropriate fonts so text does not fall back to tofu/placeholder glyphs |
| M4-03 | Implement formatting preservation (paragraphs, optional timestamp annotations) | M4-01 | 11, 12 | Paragraph breaks in the editor are preserved in the export; optional timestamp annotations can be toggled per Document 11 |
| M4-04 | Verify round-trip fidelity across script fixtures | M4-01, M4-02 | 11, 14 | Latin, Devanagari, Arabic, and CJK fixtures export and reopen correctly in both Microsoft Word and LibreOffice Writer with no reordering or mojibake |
| M4-05 | Verify RTL paragraph direction is preserved in export | M4-01 | 11 | Arabic/Hebrew paragraphs render right-to-left when the exported document is opened |
| M4-06 | Write and pass Milestone 4 exit-criteria smoke test | M4-01 through M4-05 | 18 (Milestone 4 section) | All exit criteria in Document 18's Milestone 4 section pass |

---

## Milestone 5: Hardening (v0.9 Release Candidate)

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M5-01 | Run full lint/format pass across frontend and backend | All prior milestones | 13 | Zero lint errors or warnings across the entire codebase |
| M5-02 | Reach test coverage targets | All prior milestones | 14 | Coverage meets or exceeds the per-layer targets defined in Document 14 |
| M5-03 | Perform full security/privacy audit | All prior milestones | 15 | No outbound network calls found outside the documented, opt-in update checker; no user content found in logs or crash reports |
| M5-04 | Build installer and test on a clean machine | M5-01, M5-02, M5-03 | 16 | Installer completes successfully on a clean Windows VM with only documented prerequisites installed |
| M5-05 | Resolve all Critical and High severity defects | All prior milestones | 14 | Defect tracker shows zero open Critical/High items |
| M5-06 | Reconcile documentation with actual shipped behavior | All prior milestones | 17 (ADR process) | Any deviations from Documents 01–16 are captured as ADRs and, where appropriate, folded back into the relevant document |
| M5-07 | Write and pass Milestone 5 exit-criteria checklist | M5-01 through M5-06 | 18 (Milestone 5 section), 20 | All items in `20_MASTER_CHECKLIST.md` pass except items explicitly deferred to post-GA |

---

## Milestone 6: General Availability (v1.0)

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria |
|----|------|-----------|-------------------|----------------------|
| M6-01 | Finalize packaging and, if applicable, code signing | M5-04 | 16 | Final installer artifact produced and versioned per Document 16's versioning scheme |
| M6-02 | Write release notes | M6-01 | 18 | Release notes accurately describe shipped v1.0 scope, referencing the milestone list in Document 18 |
| M6-03 | Perform independent clean-machine install verification | M6-01 | 16, 20 | A second, independent clean-machine install succeeds without intervention |
| M6-04 | Execute full Master Checklist sign-off | M6-01 through M6-03 | 20 | All roles listed in Document 20's approval section sign off |

---

## Post-GA Task Placeholders (Not Scheduled for v1.0)

These tasks are recorded for continuity but are explicitly out of the v1.0 critical path per `18_PROJECT_ROADMAP.md`. They should not be picked up before Milestone 6 is complete without an ADR justifying the reprioritization.

| ID | Task | Governing Doc(s) |
|----|------|-------------------|
| PG-01 | Implement user-initiated update checker | 16 |
| PG-02 | Implement configurable backend port | 16 |
| PG-03 | Implement batch transcription of multiple files | 01, 18 |
| PG-04 | Implement additional export formats (SRT, VTT, timed plain text) | 11, 18 |
| PG-05 | Design and implement plugin architecture | 01, 03, 18 |
| PG-06 | Linux packaging | 16, 18 |
| PG-07 | macOS packaging | 16, 18 |
| PG-08 | Speaker diarization research spike | 18 |

---

## How to Use This Breakdown

1. Pick the lowest-ID `TODO` task in the current milestone whose dependencies are all `DONE`.
2. Read the governing document(s) listed for that task before writing any code.
3. Complete the task per the Definition of Done in `17_AI_DEVELOPMENT_PLAYBOOK.md`.
4. Verify the task's specific acceptance criteria above, not just the general Definition of Done.
5. Mark the task `DONE` in the project tracker and move to the next eligible task.
6. Do not begin a task from a later milestone while earlier-milestone tasks remain incomplete, except where Document 18 explicitly allows parallelization (e.g., UI/UX polish alongside Milestone 2 backend work).

---

## Addendum Track: LibreOffice Writer Extension (Document 21)

These tasks are not part of the original six-milestone critical path. They are
governed by `21_LIBREOFFICE_EXTENSION.md` and must meet its §12 manual gate.

| ID | Task | Depends On | Governing Doc(s) | Acceptance Criteria | Status |
|----|------|-----------|-------------------|----------------------|--------|
| M7-01 | Implement loopback-only API client and settings | — | 05, 15, 21 | Only 127.0.0.1/localhost/::1 accepted; absolute URLs and non-loopback redirects rejected; corrupt settings fall back | DONE |
| M7-02 | Implement transcript import (JSON/SRT/VTT/TXT/DOCX/ODT) | M7-01 | 05, 11, 21 | Marathi/Sanskrit fixtures parse; DOCX/ODT tables skipped; word indices renumbered | DONE |
| M7-03 | Implement Document 11 layout parity | M7-02 | 11, 21 | Title/metadata/timestamps/confidence/fonts/RTL options produce expected runs | DONE |
| M7-04 | Implement UNO insertion, bookmarks, and document property | M7-03 | 10, 11, 21 | Transcript inserts with styles; segment bookmarks; `ShreeOOS.Transcripts` survives reopen | DONE (runtime pending §12) |
| M7-05 | Implement playback adapters and sync | M7-04 | 10, 21 | UNO media first; external fallback; silent review; word/segment lookup tolerances tested | DONE |
| M7-06 | Implement font install, family-name parsing, and embedding | M7-03 | 11, 12, 21 | TTF/OTF/TTC installed per user; synthetic name table parsed; embed settings applied | DONE |
| M7-07 | Implement legacy conversion and transliteration | M7-02 | 11, 21 | Kruti Dev known vectors pass; IAST/ITRANS/HK round-trip; unknown fonts refused | DONE |
| M7-08 | Implement dialogs, menus, toolbar, and protocol handler | M7-04, M7-05 | 12, 21 | Panel focuses on repeat invocation; Tools/Help/About dispatch; no duplicate window | DONE (runtime pending §12) |
| M7-09 | Package `.oxt`, manifest, description, icon, build script | M7-08 | 16, 21 | Build fails on missing manifest entry; all XML parses; `.oxt` installs | DONE |
| M7-10 | Automated pure-logic test suite | M7-01…M7-09 | 14, 21 | Tests run without LibreOffice; lint/format clean; Python 3.9 syntax check passes | DONE |
| M7-11 | Execute manual Writer acceptance gate | M7-10 | 21 §12, 20 §9 | Windows 10/11 + Linux pass; firewall-blocked run; no tofu/reordering; DOCX opens in Word | BLOCKED |

---

## Related Documents

- **[17_AI_DEVELOPMENT_PLAYBOOK.md](17_AI_DEVELOPMENT_PLAYBOOK.md)**: Definition of Done and workflow governing execution of every task in this document
- **[18_PROJECT_ROADMAP.md](18_PROJECT_ROADMAP.md)**: Milestone-level scope and exit criteria this task breakdown atomizes
- **[14_TESTING_STRATEGY.md](14_TESTING_STRATEGY.md)**: Coverage targets and fixture sets referenced in acceptance criteria
- **[20_MASTER_CHECKLIST.md](20_MASTER_CHECKLIST.md)**: Final release gate referenced by Milestones 5 and 6 tasks
- **[21_LIBREOFFICE_EXTENSION.md](21_LIBREOFFICE_EXTENSION.md)**: Writer extension addendum and M7 acceptance criteria

---

## Approval & Sign-off

| Role | Name | Signature | Date |
|------|------|-----------|------|
| **Engineering Lead** | [Name] | __________ | ______ |
| **QA Lead** | [Name] | __________ | ______ |
| **Product Owner** | [Name] | __________ | ______ |

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-XX-XX | AI Development Team | Initial task breakdown |

---

**End of Document 19: Task Breakdown**

This document atomizes all six milestones from the Project Roadmap into individually completable tasks with explicit dependencies, governing specifications, and acceptance criteria, plus a placeholder list of post-GA tasks that are explicitly out of scope for v1.0.

**We have completed 19 of 20 core documents. Remaining (1 core document):**

1. Master Checklist

Document 21 is a post-specification addendum for the LibreOffice Writer extension and does not renumber the core series.
