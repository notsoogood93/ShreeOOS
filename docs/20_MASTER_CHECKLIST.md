# Document 20 of 20: Master Checklist

---

# 20_MASTER_CHECKLIST.md

## Purpose of This Document

This is the final release gate for the **Offline Multilingual Audio Transcription & Proofing Suite**. No version may be tagged v1.0 and distributed until every item below is checked, or explicitly marked as a documented, approved deferral to post-GA per `18_PROJECT_ROADMAP.md`.

This checklist is deliberately exhaustive and slightly redundant with earlier per-milestone exit criteria in `18_PROJECT_ROADMAP.md` and `19_TASK_BREAKDOWN.md`. That redundancy is intentional: this is the last line of defense before release, and it should not depend on every earlier gate having been executed perfectly.

Every unchecked item at release time must have either a linked defect ticket or a linked ADR explaining the deferral. Silent gaps are not acceptable.

---

## How to Use This Checklist

- [ ] Assign one owner per section below (not necessarily the person who did the work — an independent reviewer where possible).
- [ ] Do not check an item based on memory or assumption; re-verify it against the running application.
- [ ] Record the date and verifier's name/role next to each completed section.
- [ ] Any "No" answer on a privacy/security item blocks release until resolved — there is no override for this category.

---

## 1. Core Functionality (ref: 02, 08, 09, 10, 11)

- [ ] Application launches to a usable window with no errors on a clean machine
- [ ] User can open a `.wav` file and see a waveform render correctly
- [ ] User can open a `.mp3` file and see a waveform render correctly
- [ ] Playback (play, pause, seek by click) works correctly on both formats
- [ ] User can submit an audio file for transcription and observe job status transitions (`queued` → `processing` → `complete`)
- [ ] A failed transcription (e.g., corrupt file) surfaces a clear, non-technical error message to the user
- [ ] Completed transcript displays with word-level timestamps
- [ ] User can click any word in the transcript and have playback seek to the corresponding audio position within tolerance
- [ ] Playback cursor correctly highlights the currently spoken word during playback
- [ ] User can edit transcript text without corrupting timestamps of unedited words
- [ ] Undo and redo both function correctly for text edits
- [ ] Autosave persists edits; restarting the app restores the last saved state exactly
- [ ] User can export a transcript to `.docx`
- [ ] Exported `.docx` opens correctly in Microsoft Word
- [ ] Exported `.docx` opens correctly in LibreOffice Writer

---

## 2. Multilingual & Unicode Correctness (ref: 01, 09, 10, 11, 14)

- [ ] Transcription of a Devanagari (Hindi) test clip produces correct Unicode output with no mojibake or dropped diacritics
- [ ] Transcription of an Arabic test clip produces correct Unicode output with correct character shaping
- [ ] Transcription of a CJK (e.g., Mandarin) test clip produces correct output with no encoding corruption
- [ ] Editor correctly handles cursor movement and text selection in RTL scripts (Arabic/Hebrew)
- [ ] Editor correctly handles complex-script rendering (Devanagari conjuncts, combining marks) without visual corruption
- [ ] Exported `.docx` preserves RTL paragraph direction correctly
- [ ] Exported `.docx` embeds or correctly references fonts for all tested non-Latin scripts — no tofu/placeholder glyphs
- [ ] Round-trip test (transcribe → edit → export → reopen) passes for all four script families above with no data loss

---

## 3. Privacy & Security (ref: 15) — No Overrides Permitted

- [ ] No outbound network call occurs during normal application use, verified via packet capture or firewall-blocked smoke test, across a full open → transcribe → edit → export session
- [ ] The only network-capable code path is the explicitly opt-in, user-initiated update checker (if shipped), and it fails silently and safely when offline
- [ ] No user content (filenames, transcript text, audio data) appears in any log file at any log level
- [ ] No user content is included in crash reports or error dialogs sent anywhere outside the local machine
- [ ] No telemetry, analytics, or usage-tracking code exists anywhere in the shipped build
- [ ] All user data (audio references, transcripts, project files) remains under the user's local filesystem unless the user explicitly exports it
- [ ] Application does not require an internet connection to install, launch, transcribe, edit, or export
- [ ] Dependency audit completed; no bundled dependency independently phones home (verified for FFmpeg, faster-whisper/CTranslate2, and all frontend libraries)
- [ ] SQLite database file permissions are scoped appropriately to the current user only

---

## 4. Testing (ref: 14)

- [ ] Full automated test suite passes with zero failures
- [ ] Code coverage meets or exceeds the per-layer targets defined in `14_TESTING_STRATEGY.md`
- [ ] Non-Latin script fixtures are included in the automated suite, not only in manual testing
- [ ] Regression suite run against the full feature set from Milestones 1–4, not just the most recently changed code
- [ ] Manual exploratory testing session completed and documented, covering at least: large file (multi-hour audio), very short file (<5 seconds), silent audio, and a file with an unsupported/corrupt format
- [ ] Performance benchmark recorded for transcription throughput on reference low-end hardware, matching or exceeding the target set during Milestone 2 benchmarking

---

## 5. Code Quality (ref: 13, 17)

- [ ] Zero lint errors or warnings across frontend and backend
- [ ] Formatting is consistent and automated (not manually maintained) across the codebase
- [ ] No TODO/FIXME comments remain unaddressed without a linked tracking ticket
- [ ] No dead code, commented-out blocks, or debug scaffolding remains in the release build
- [ ] All deviations from Documents 01–16 discovered during implementation are recorded as ADRs per `17_AI_DEVELOPMENT_PLAYBOOK.md`, and those ADRs are linked here

---

## 6. Deployment & Packaging (ref: 16)

- [ ] Installer builds successfully from a clean checkout with no manual intervention
- [ ] Installer installs successfully on a clean Windows VM with only documented prerequisites (e.g., VC++ Redistributable) present
- [ ] A second, independent clean-machine install (performed by someone other than the original builder) succeeds
- [ ] Application correctly detects and offers upgrade-in-place behavior when an existing installation is present, preserving user data
- [ ] Uninstallation removes the application cleanly without deleting user-generated project/data files unless explicitly confirmed by the user
- [ ] Version strings are consistent across `package.json`, `__version__.py`, and `Cargo.toml`
- [ ] All troubleshooting scenarios documented in `16_DEPLOYMENT_GUIDE.md` have been manually reproduced and confirmed resolvable by their documented solutions

---

## 7. Accessibility & UX (ref: 12)

- [ ] All primary workflows (open, transcribe, edit, export) are fully operable via keyboard alone
- [ ] Focus order is logical and visible throughout the application
- [ ] Sufficient color contrast is verified for all UI text per the guidelines in `12_UI_UX_GUIDELINES.md`
- [ ] Error states, loading states, and empty states are all implemented and visually distinct for every major view
- [ ] UI correctly mirrors/adapts for RTL script contexts where applicable

---

## 8. LibreOffice Writer Extension (ref: 21, addendum)

- [ ] `.oxt` builds from a clean checkout with `python3 writer-extension/build.py`
- [ ] Manifest lists every packaged file; `description.xml`/`Addons.xcu`/`ProtocolHandler.xcu` parse
- [ ] Automated suite passes without LibreOffice (`pytest writer-extension/tests`, ruff check/format, Python 3.9 syntax check)
- [ ] Writer menu, toolbar, and Tools ▸ Add-Ons entries appear; panel opens once and focuses on repeat invocation
- [ ] Transcription start/monitor/cancel works against the local backend
- [ ] Insert preserves title, metadata, timestamps, confidence, font, spacing, and margins options
- [ ] Playback highlights the current word; stop restores the previous background
- [ ] Click-to-seek moves audio to the word under the cursor
- [ ] Segment bookmarks and `ShreeOOS.Transcripts` survive save/reopen
- [ ] User font installs; ODT/DOCX reopen without tofu or matra corruption
- [ ] Kruti Dev 010/DevLys 010 known-answer conversion passes in a real document
- [ ] IAST/ITRANS/Harvard-Kyoto conversion passes on the same selection
- [ ] ODT/DOCX/PDF/HTML/SRT/VTT/JSON/TXT exports reopen and are correct
- [ ] Firewall-blocked run completes with no outbound traffic
- [ ] Manual gate passes on Windows 10/11 and Linux; DOCX opens in Microsoft Word

---

## 9. Documentation (ref: 01–21)

- [ ] All 20 core documents in this series are internally consistent with each other and with actual shipped behavior
- [ ] The Document 21 addendum is consistent with the shipped extension and its §13 checklist is signed off
- [ ] Any ADRs recorded during development are cross-referenced from the documents they affect
- [ ] Release notes accurately reflect the shipped v1.0 scope and explicitly list post-GA deferrals
- [ ] Known limitations (explicit non-goals from `01_PROJECT_OVERVIEW.md`, e.g., no diarization, no real-time transcription) are documented for end users, not just internally

---

## 10. Post-GA Deferral Log

List every item from this checklist, if any, that is being knowingly deferred past v1.0, with a linked ADR. An empty table here means no deferrals were needed; that is the ideal outcome but not a requirement for release, provided every deferral below is properly justified and does not touch Section 3 (Privacy & Security).

| Checklist Item | Reason for Deferral | Linked ADR | Approved By |
|----------------|----------------------|------------|-------------|
| _(none / list here)_ | | | |

---

## 11. Final Release Sign-off

Release to v1.0 General Availability requires **all** signatures below. A release must not proceed with any outstanding "No" in Section 3 (Privacy & Security), regardless of other sign-offs.

| Role | Name | Confirms | Signature | Date |
|------|------|----------|-----------|------|
| **Engineering Lead** | [Name] | Sections 1, 5, 6, 8 | __________ | ______ |
| **QA Lead** | [Name] | Sections 1, 2, 4, 8 | __________ | ______ |
| **Security Lead** | [Name] | Section 3 (mandatory, no exceptions) | __________ | ______ |
| **UX Lead** | [Name] | Section 7 | __________ | ______ |
| **DevOps Lead** | [Name] | Section 6 | __________ | ______ |
| **Product Owner** | [Name] | Sections 8, 9, 10, overall scope | __________ | ______ |

---

## Related Documents

This checklist is the terminal verification point for the entire documentation series:

- **[01_PROJECT_OVERVIEW.md](01_PROJECT_OVERVIEW.md)**: Vision, goals, non-goals referenced throughout
- **[02_PRODUCT_REQUIREMENTS.md](02_PRODUCT_REQUIREMENTS.md)** through **[16_DEPLOYMENT_GUIDE.md](16_DEPLOYMENT_GUIDE.md)**: Specification documents this checklist verifies against
- **[17_AI_DEVELOPMENT_PLAYBOOK.md](17_AI_DEVELOPMENT_PLAYBOOK.md)**: Workflow and ADR process referenced in Sections 5 and 9
- **[18_PROJECT_ROADMAP.md](18_PROJECT_ROADMAP.md)**: Milestone exit criteria this checklist consolidates at the release level
- **[19_TASK_BREAKDOWN.md](19_TASK_BREAKDOWN.md)**: Task-level work this checklist verifies as complete
- **[21_LIBREOFFICE_EXTENSION.md](21_LIBREOFFICE_EXTENSION.md)**: Writer extension addendum and its §13 acceptance checklist

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-XX-XX | AI Development Team | Initial master checklist |

---

**End of Document 20: Master Checklist**

---

# Series Complete

All 20 documents for the **Offline Multilingual Audio Transcription & Proofing Suite** are now complete:

1. Project Overview
2. Product Requirements Document
3. System Architecture
4. Database Design
5. API Specification
6. Frontend Architecture
7. Backend Architecture
8. Audio Engine Design
9. Transcription Engine
10. Editor Engine
11. Export Engine
12. UI/UX Guidelines
13. Coding Standards
14. Testing Strategy
15. Security and Privacy
16. Deployment Guide
17. AI Development Playbook
18. Project Roadmap
19. Task Breakdown
20. Master Checklist

**Addendum:** Document 21 — LibreOffice Writer Extension (see `21_LIBREOFFICE_EXTENSION.md`).

Together, these documents form a complete specification, process guide, and release gate for building this application from an empty repository to a signed-off v1.0 release — usable by a human team, an AI agent working autonomously, or a mix of both, per the workflow defined in Document 17.
