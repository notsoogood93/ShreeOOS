# Document 18 of 20: Project Roadmap

---

# 18_PROJECT_ROADMAP.md

## Purpose of This Document

This document sequences the work described in Documents 01–17 into a concrete, time-boxed roadmap. Where `17_AI_DEVELOPMENT_PLAYBOOK.md` describes *how* to build (workflow, gates, pitfalls), this document describes *in what order and over what horizon*. It exists so that any contributor — human or AI agent — can answer "what should be worked on right now, and what comes next" without re-deriving priorities from scratch.

This roadmap is guidance, not gospel. Sequencing may shift as real implementation surfaces unknowns, but changes to sequencing should be recorded (see ADR process in Document 17) rather than made silently.

---

## Roadmap Philosophy

1. **Walking skeleton before feature richness.** The fastest way to catch architectural mistakes is to get a thin, real, end-to-end path working before investing in breadth.
2. **Privacy and offline guarantees are never "phase 2."** They are enforced from Milestone 0 onward, not bolted on later.
3. **Multilingual correctness is validated continuously**, not as a single late-stage localization pass. Every milestone that touches text must include non-Latin script verification.
4. **Each milestone ends with a working, demoable build.** "Demoable" means a person can open the app and do the thing, not just that code compiles.
5. **No milestone is "done" without its exit criteria met**, mirroring the Definition of Done in Document 17.

---

## Release Model

| Release | Codename | Scope |
|---------|----------|-------|
| v0.1 | Walking Skeleton | Phase 0–1 of the playbook: open, play, view waveform |
| v0.3 | First Transcript | Phase 2: transcription pipeline functional |
| v0.5 | Proofing Alpha | Phase 3: synced editor, editing, autosave |
| v0.7 | Export Beta | Phase 4: DOCX export with full Unicode fidelity |
| v0.8 | Writer Add-on | Document 21 addendum: LibreOffice Writer extension (transcribe, insert, highlight, fonts, conversion, export) |
| v0.9 | Release Candidate | Phase 5: hardening, tests, security/privacy audit |
| v1.0 | General Availability | Phase 6 complete, packaged installer, Master Checklist passed |
| v1.1+ | Post-GA | Secondary goals: batch processing, additional export formats, plugin system |

---

## Milestone Breakdown

### Milestone 0: Environment & Repository Bootstrap

**Target window:** Week 1

**Scope:**
- Repository skeleton per `06_FRONTEND_ARCHITECTURE.md` and `07_BACKEND_ARCHITECTURE.md`
- Toolchain pinned and documented (Node, Python, Rust, Tauri CLI versions)
- Empty Tauri shell launches; FastAPI backend responds on `/health`
- CI skeleton in place (lint + build, even if tests are empty)

**Exit criteria:**
- `npm run tauri dev` opens a blank window
- Backend `/health` returns `200 OK`
- No network calls occur during startup (verified by packet capture or a firewall-blocked smoke test)

---

### Milestone 1: Walking Skeleton — v0.1

**Target window:** Weeks 2–3

**Scope:**
- Native file-open dialog (Tauri)
- Backend audio metadata probe via FFmpeg (`08_AUDIO_ENGINE_DESIGN.md`)
- Basic waveform rendering
- Play/pause/seek controls

**Exit criteria:**
- A real audio file (tested with at least one `.wav` and one `.mp3`) can be opened, its waveform displayed, and playback controlled
- No crash on files with unusual sample rates or mono/stereo variants
- No network activity during the entire flow

---

### Milestone 2: First Transcript — v0.3

**Target window:** Weeks 4–6

**Scope:**
- Transcription job table and status lifecycle per `04_DATABASE_DESIGN.md`
- `faster-whisper` integration, smallest model size only, per `09_TRANSCRIPTION_ENGINE.md`
- Job submission/status/result endpoints per `05_API_SPECIFICATION.md`
- Plain-text transcript display with word-level timestamps stored (not yet editable)

**Exit criteria:**
- A short clip (under 60 seconds) in English transcribes successfully end to end
- A short clip in at least one non-Latin-script language (e.g., Hindi or Arabic) transcribes with correct Unicode output (no mojibake, no lost diacritics)
- Job status transitions (queued → processing → complete/failed) are correctly reflected in the UI
- Model download/load happens once, locally, with no external calls once the model file is present on disk

---

### Milestone 3: Proofing Alpha — v0.5

**Target window:** Weeks 7–10

**Scope:**
- Synced text/audio editor per `10_EDITOR_ENGINE.md`
- Click-to-seek on word
- Playback cursor highlighting
- Text editing with timestamp preservation
- Undo/redo
- Autosave

**Exit criteria:**
- Editing text does not corrupt underlying word-level timestamp data
- Clicking any word seeks audio playback to within the expected tolerance defined in `10_EDITOR_ENGINE.md`
- Closing and reopening the app restores the last autosaved state exactly
- Editor behaves correctly with RTL (Arabic/Hebrew) and complex-script (Devanagari) text, including cursor movement and selection

---

### Milestone 4: Export Beta — v0.7

**Target window:** Weeks 11–13

**Scope:**
- DOCX export per `11_EXPORT_ENGINE.md`
- Font embedding/subsetting where applicable
- Formatting preservation (paragraphs, timestamps as optional annotations)

**Exit criteria:**
- Exported DOCX opens correctly in Microsoft Word and LibreOffice Writer
- Round-trip fidelity verified for Latin, Devanagari, Arabic, and CJK test fixtures (see `14_TESTING_STRATEGY.md` fixture set)
- No font substitution artifacts or reordering issues in RTL text

---

### Milestone 5: Hardening — v0.9 (Release Candidate)

**Target window:** Weeks 14–17

**Scope:**
- Full lint/format pass per `13_CODING_STANDARDS.md`
- Test coverage targets met per `14_TESTING_STRATEGY.md`
- Security/privacy audit per `15_SECURITY_AND_PRIVACY.md`
- Installer build and clean-machine install test per `16_DEPLOYMENT_GUIDE.md`

**Exit criteria:**
- All items in `20_MASTER_CHECKLIST.md` pass except items explicitly deferred to post-GA
- No open defects classified as Critical or High in the defect tracker
- Fresh install on a clean Windows VM succeeds without manual dependency installation beyond documented prerequisites (e.g., VC++ Redistributable)

---

### Milestone 6: General Availability — v1.0

**Target window:** Week 18

**Scope:**
- Final packaging, signing (if applicable), and release notes
- Documentation finalized (all 20 documents reconciled with actual shipped behavior)

**Exit criteria:**
- `20_MASTER_CHECKLIST.md` fully signed off
- Installer published and verified by at least one independent clean-machine install

---

### Milestone 7 (Addendum): LibreOffice Writer Extension — v0.8

**Target window:** Parallel to Milestones 3–5; governed by `21_LIBREOFFICE_EXTENSION.md`.

**Scope:**
- Python UNO `.oxt` with a Writer menu, toolbar, and modeless panel
- Transcription jobs via the existing loopback API, plus direct transcript-file import
- Document insertion with Document 11 options; segment bookmarks + `ShreeOOS.Transcripts`
- Playback highlighting and click-to-seek (UNO media → external player → silent review)
- User font installation, script-aware font stacks, document font embedding
- Kruti Dev/DevLys legacy conversion and IAST/ITRANS/HK transliteration
- ODT/DOCX/PDF/HTML/SRT/VTT/JSON/TXT export
- Package build, manifest/XCU validation, pure-logic test suite

**Exit criteria:**
- All §8 automated tests pass without LibreOffice
- `python3 writer-extension/build.py` produces a manifest-complete `.oxt`
- The §12 manual Writer gate passes on Windows 10/11 and Linux
- Firewall-blocked run shows no outbound traffic
- Document 21 §13 checklist signed off

---

### Post-GA: v1.1 and Beyond

These are explicitly **not** part of the v1.0 critical path. Pulling any of these forward into an earlier milestone must go through the ADR process (Document 17) since it risks delaying the core offline/privacy/transcription/proofing/export loop that defines v1.0.

| Feature | Rationale for Deferral |
|---------|------------------------|
| Speaker diarization | Explicit non-goal for v1 per `01_PROJECT_OVERVIEW.md` |
| Batch transcription of multiple files | Secondary goal; depends on stable single-file pipeline first |
| Additional export formats (SRT, VTT, plain text with timing) | Delivered early by the Document 21 Writer addendum; the desktop export engine remains extensible |
| Plugin architecture | Requires a stable, proven core before an extension API is frozen |
| Linux/macOS packaging | Windows-first per technology stack rationale; architecture should already accommodate this, but packaging work is deferred |
| User-initiated update checker | Explicitly deferred in `16_DEPLOYMENT_GUIDE.md` to v1.1 |
| Configurable backend port | Deferred convenience feature noted in `16_DEPLOYMENT_GUIDE.md` troubleshooting section |

---

## Dependency Graph Between Milestones

```
Milestone 0 (Bootstrap)
        │
        ▼
Milestone 1 (Walking Skeleton — audio in/out)
        │
        ▼
Milestone 2 (Transcription pipeline)
        │
        ▼
Milestone 3 (Editor — depends on transcript + timestamps existing)
        │
        ▼
Milestone 4 (Export — depends on edited transcript data model being stable)
        │
        ▼
Milestone 5 (Hardening — depends on full feature set existing to test against)
        │
        ▼
Milestone 6 (GA)

Parallel addendum track (not on the v1.0 critical path):
Document 21 (Writer extension) → v0.8 → manual Writer gate
```

No milestone should begin substantive work before its predecessor's exit criteria are met. Partial parallelization is acceptable for genuinely independent work (e.g., UI/UX polish per `12_UI_UX_GUIDELINES.md` can proceed alongside Milestone 2 backend work), but the core chain above is strictly sequential because each stage's data model depends on the previous stage's output being real and stable.

---

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| faster-whisper performance inadequate on low-end CPUs | Medium | High | Benchmark early in Milestone 2 with tiny/base models; document minimum hardware requirements |
| Unicode/RTL bugs surface late, after editor architecture is set | Medium | High | Mandate non-Latin test fixtures from Milestone 1 onward, not just at export stage |
| Tauri/PyInstaller packaging friction discovered only at Milestone 5 | Medium | Medium | Perform a minimal end-to-end packaging dry run as early as Milestone 1, even with a near-empty app |
| Scope creep from secondary goals pulled into v1.0 | Medium | Medium | Enforce ADR process for any deviation from this roadmap |
| Word-level timestamp drift after text editing | Low | High | Cover explicitly in `14_TESTING_STRATEGY.md`; verify at every Milestone 3 iteration |
| SQLite contention under concurrent read/write from playback + editing | Low | Medium | WAL mode and busy timeout configured from Milestone 0, not retrofitted later |

---

## How This Roadmap Interacts With the Task Breakdown

`19_TASK_BREAKDOWN.md` atomizes each milestone above into individual, independently completable tasks. The roadmap defines the *milestone-level* sequencing and exit criteria; the task breakdown defines the *task-level* granularity an individual contributor or AI agent picks up in a single work session. When in doubt about whether a task belongs in the current milestone, check this document's scope list for that milestone before starting the task.

---

## Related Documents

- **[17_AI_DEVELOPMENT_PLAYBOOK.md](17_AI_DEVELOPMENT_PLAYBOOK.md)**: Workflow, verification gates, and pitfalls this roadmap's milestones are executed under
- **[02_PRODUCT_REQUIREMENTS.md](02_PRODUCT_REQUIREMENTS.md)**: Source of feature scope referenced in each milestone
- **[14_TESTING_STRATEGY.md](14_TESTING_STRATEGY.md)**: Fixture sets and coverage targets referenced in exit criteria
- **[19_TASK_BREAKDOWN.md](19_TASK_BREAKDOWN.md)**: Task-level atomization of this roadmap
- **[20_MASTER_CHECKLIST.md](20_MASTER_CHECKLIST.md)**: Final release gate referenced by Milestones 5 and 6

---

## Approval & Sign-off

| Role | Name | Signature | Date |
|------|------|-----------|------|
| **Product Owner** | [Name] | __________ | ______ |
| **Engineering Lead** | [Name] | __________ | ______ |
| **QA Lead** | [Name] | __________ | ______ |

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-XX-XX | AI Development Team | Initial project roadmap |

---

**End of Document 18: Project Roadmap**

This roadmap sequences the specification and process documents (01–17) into concrete milestones with exit criteria, from environment bootstrap through General Availability, and explicitly defers secondary goals to post-GA to protect the v1.0 critical path.

**We have completed 18 of 20 documents. Remaining (2 documents):**

1. Task Breakdown *(atomized implementation tasks)*
2. Master Checklist

Shall I continue with Document 19: Task Breakdown?
