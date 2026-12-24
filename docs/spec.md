# Document 1 of 20: Project Overview

> **Addendum:** The LibreOffice Writer extension requested after this
> specification was frozen is specified in
> [`21_LIBREOFFICE_EXTENSION.md`](21_LIBREOFFICE_EXTENSION.md). It is a binding
> addendum to Documents 01–20 and does not renumber the core series.

I'll create each document with production-grade quality. Let's begin with the foundational document.

---

# 01\_PROJECT\_OVERVIEW.md

## Project Vision

The \*\*Offline Multilingual Audio Transcription & Proofing Suite\*\* is a privacy-first, completely offline desktop application that empowers users to transcribe, edit, and export audio content with professional-grade accuracy while maintaining absolute data sovereignty.

In an era where cloud-based services dominate transcription workflows, this project represents a fundamental shift back to user-controlled, offline-first technology. We envision a tool that serves linguists, researchers, journalists, content creators, and organizations that cannot compromise on privacy, work in low-connectivity environments, or handle sensitive audio data.

This is not just transcription software—it is a complete audio proofing suite with synchronized playback, intelligent word-level editing, and extensible export capabilities designed for multilingual use cases.

---

## Mission

\*\*To deliver a professional-grade, completely offline transcription and proofing environment that respects user privacy, handles Unicode-first multilingual content, and provides a seamless desktop experience without dependency on cloud services or internet connectivity.\*\*

We are building for:

- \*\*Privacy\*\*: No telemetry, no tracking, no cloud uploads

- \*\*Sovereignty\*\*: User data never leaves the local machine

- \*\*Accessibility\*\*: Works offline, anywhere, anytime

- \*\*Quality\*\*: Production-grade architecture and UX

- \*\*Extensibility\*\*: Plugin-ready for future workflows

---

## Goals

### Primary Goals

1. \*\*Complete Offline Functionality\*\*

- Application runs entirely on local machine after installation

- All AI models, dependencies, and processing are local

- No internet required for core features

- No phone-home, no analytics, no crash reporting to external servers

2. \*\*Privacy-First Architecture\*\*

- Zero data exfiltration

- No cloud dependencies

- User files remain on local filesystem

- Transparent data handling

3. \*\*Multilingual & Unicode Excellence\*\*

- First-class support for non-Latin scripts (Devanagari, Arabic, Chinese, etc.)

- Unicode normalization and handling throughout

- Font subsetting and embedding in exports

- RTL and complex script rendering

4. \*\*Production-Grade Transcription\*\*

- Powered by faster-whisper (local Whisper implementation)

- Word-level timestamps with confidence scores

- Support for multiple Whisper model sizes

- CPU and GPU acceleration

5. \*\*Professional Proofing Workflow\*\*

- Audio-synced text editor

- Click-to-play word/sentence

- Visual waveform with playback cursor

- Undo/redo, autosave, timestamp preservation

6. \*\*Clean Export Pipeline\*\*

- DOCX export with full Unicode support

- Future plugin architecture for custom formats

- Embedded fonts where applicable

- Formatting preservation

7. \*\*Desktop-Native Experience\*\*

- React + TypeScript frontend

- Tauri shell for OS integration

- Keyboard-first navigation

- Responsive, accessible UI

---

### Secondary Goals

- \*\*Modular Architecture\*\*: Clean separation between frontend, backend, and engines

- \*\*AI-Agent Friendly\*\*: Codebase designed for AI-assisted development

- \*\*Extensibility\*\*: Plugin system for future transcription models, export formats

- \*\*Performance\*\*: Handle multi-hour audio files efficiently

- \*\*Cross-Platform Foundation\*\*: Windows-first, but architected for future Linux/macOS support

---

## Non-Goals

### Explicit Non-Goals (Out of Scope)

1. \*\*Cloud Integration\*\*

- No cloud storage sync (Dropbox, Google Drive, etc.)

- No cloud-based transcription APIs

- No online collaboration features

- No SaaS model

2. \*\*Real-Time Transcription\*\*

- Not a live captioning tool

- Not designed for streaming audio

- Focus is on file-based workflows

3. \*\*Audio Editing\*\*

- Not a digital audio workstation (DAW)

- No audio effects, cutting, splicing

- Playback and visualization only

4. \*\*Video Processing\*\*

- Audio extraction not included in v1

- Video player not in scope

- Focus on audio-only workflows

5. \*\*Mobile Support\*\*

- Desktop-only application

- No mobile apps, no web app

6. \*\*Multi-User / Collaboration\*\*

- Single-user application

- No user accounts, no permissions

- No real-time co-editing

7. \*\*Advanced Linguistic Features (v1)\*\*

- No speaker diarization (future roadmap)

- No automatic punctuation restoration beyond Whisper's capabilities

- No sentiment analysis or NLP pipelines

---

## Target Users

### Primary Personas

#### 1. \*\*The Academic Researcher\*\*

- \*\*Profile\*\*: PhD student or professor working with interview recordings

- \*\*Needs\*\*: Transcribe hours of field recordings in low-resource languages

- \*\*Pain Points\*\*: Cannot use cloud services due to IRB restrictions, needs Unicode support

- \*\*Use Case\*\*: Transcribe, proof, export to DOCX for qualitative analysis software

#### 2. \*\*The Journalist\*\*

- \*\*Profile\*\*: Investigative reporter handling sensitive interviews

- \*\*Needs\*\*: Fast, accurate transcription with absolute privacy

- \*\*Pain Points\*\*: Cannot risk cloud leaks, needs offline workflow in the field

- \*\*Use Case\*\*: Transcribe interviews, edit while listening, export for article writing

#### 3. \*\*The Content Creator\*\*

- \*\*Profile\*\*: Podcaster, YouTuber creating multilingual content

- \*\*Needs\*\*: Transcribe episodes for show notes, accessibility, SEO

- \*\*Pain Points\*\*: Subscription fatigue, wants one-time purchase, privacy-conscious

- \*\*Use Case\*\*: Batch transcribe episodes, light editing, export to various formats

#### 4. \*\*The Legal/Medical Professional\*\*

- \*\*Profile\*\*: Court reporter, medical transcriptionist

- \*\*Needs\*\*: HIPAA/confidentiality compliance, professional accuracy

- \*\*Pain Points\*\*: Cloud services are non-compliant, needs audit trail

- \*\*Use Case\*\*: Transcribe depositions/dictations, proof with timestamps, secure export

#### 5. \*\*The NGO/Human Rights Worker\*\*

- \*\*Profile\*\*: Worker in low-connectivity, high-sensitivity environments

- \*\*Needs\*\*: Document testimonials, interviews in conflict zones

- \*\*Pain Points\*\*: No reliable internet, cannot use cloud for security reasons

- \*\*Use Case\*\*: Offline transcription, multilingual support, secure local storage

---

### Secondary Personas

- \*\*Linguists\*\*: Building corpora, need word-level timestamps

- \*\*Accessibility Advocates\*\*: Creating captions/transcripts for Deaf/HoH communities

- \*\*Archivists\*\*: Digitizing and transcribing historical audio collections

- \*\*Small Businesses\*\*: Meeting transcription without subscription costs

---

## Technology Stack

### Frontend

| Component | Technology | Rationale |

|-----------|-----------|-----------|

| \*\*UI Framework\*\* | React 18+ | Component-based, mature ecosystem, AI-friendly |

| \*\*Language\*\* | TypeScript 5+ | Type safety, better IDE support, maintainability |

| \*\*Desktop Shell\*\* | Tauri 1.5+ | Lightweight, secure, Rust-based, cross-platform |

| \*\*State Management\*\* | Zustand / React Context | Lightweight, avoids Redux complexity |

| \*\*Styling\*\* | CSS Modules + Tailwind | Scoped styles, utility-first, responsive |

| \*\*Audio Playback\*\* | Web Audio API + Howler.js | Browser-native, waveform visualization |

| \*\*Waveform\*\* | WaveSurfer.js or custom Canvas | Visual feedback, seek, regions |

| \*\*Routing\*\* | React Router 6 | Client-side navigation |

| \*\*Forms\*\* | React Hook Form | Performance, validation |

| \*\*Rich Text Editing\*\* | Custom contentEditable or Lexical | Word-level control, timestamp preservation |

### Backend

| Component | Technology | Rationale |

|-----------|-----------|-----------|

| \*\*API Framework\*\* | FastAPI (Python 3.10+) | Async, modern, auto-docs, type hints |

| \*\*Transcription Engine\*\* | faster-whisper | Optimized Whisper, CTranslate2 backend |

| \*\*Audio Processing\*\* | FFmpeg | Format conversion, metadata extraction |

| \*\*Database\*\* | SQLite 3.40+ | Serverless, file-based, ACID, cross-platform |

| \*\*ORM/Query\*\* | SQLAlchemy 2.0 (optional) or raw SQL | Type safety, migrations |

| \*\*DOCX Export\*\* | python-docx | Mature, Unicode-aware, OOXML manipulation |

| \*\*HTTP Server\*\* | Uvicorn | ASGI server for FastAPI |

| \*\*Process Management\*\* | Tauri (spawns FastAPI) | Single packaged application |

### Infrastructure

| Component | Technology | Rationale |

|-----------|-----------|-----------|

| \*\*Packaging\*\* | PyInstaller / PyOxidizer | Bundle Python backend |

| \*\*Desktop Packaging\*\* | Tauri Bundler | MSI/EXE for Windows, future DEB/AppImage |

| \*\*Build Tool\*\* | Vite | Fast, modern, optimized bundling |

| \*\*Version Control\*\* | Git | Industry standard |

| \*\*CI/CD\*\* | GitHub Actions (future) | Automated builds, tests |

### AI Models

| Component | Technology | Rationale |

|-----------|-----------|-----------|

| \*\*Whisper Models\*\* | OpenAI Whisper (tiny/base/small/medium/large) | State-of-the-art, multilingual, local |

| \*\*Model Format\*\* | CTranslate2 | Optimized inference, faster-whisper backend |

| \*\*Model Storage\*\* | Local filesystem (`models/` directory) | Offline-first, user-controlled |

---

## Guiding Principles

### 1. \*\*Offline First, Offline Always\*\*

- Every feature must work without internet after initial installation

- No graceful degradation—offline is the only mode

- No hidden network calls, no update checks without user consent

### 2. \*\*Privacy is Non-Negotiable\*\*

- No telemetry, no analytics, no crash reporting to external servers

- User data never leaves the local machine unless explicitly exported

- No hidden data collection, no fingerprinting

- Source code transparency (future open-source potential)

### 3. \*\*Unicode First, Not ASCII Plus\*\*

- Design for Devanagari, Arabic, Chinese from day one

- UTF-8 everywhere

- Test with non-Latin scripts continuously

- Font handling is a first-class concern

### 4. \*\*Desktop-Native, Not Web-in-a-Box\*\*

- Leverage OS capabilities (file dialogs, notifications, shortcuts)

- Keyboard-first navigation

- Native window controls and behaviors

- Performance expectations of desktop apps, not web apps

### 5. \*\*Modular and Extensible\*\*

- Clean separation of concerns (frontend, backend, engines)

- Plugin architecture for future expansion

- Avoid monolithic components

- Dependency injection over tight coupling

### 6. \*\*Production Quality from Day One\*\*

- No "we'll refactor later" mindset

- Proper error handling, logging, validation

- Graceful failures, user-friendly messages

- Performance monitoring and optimization

### 7. \*\*AI-Assisted Development Ready\*\*

- Clear architecture boundaries

- Comprehensive documentation

- Type safety (TypeScript, Python type hints)

- Minimal implicit behavior

- Code generation-friendly patterns

### 8. \*\*User Agency and Control\*\*

- User chooses Whisper model size (speed vs. accuracy tradeoff)

- User controls GPU/CPU usage

- User controls autosave frequency

- Transparent operations, no magic

---

## Development Philosophy

### Architecture Philosophy

\*\*Clean Architecture + Modular Monolith\*\*

We adopt a layered architecture with clear boundaries:

```

┌─────────────────────────────────────┐

│ Presentation Layer │ React UI Components

│ (Tauri Frontend) │

├─────────────────────────────────────┤

│ Application Layer │ FastAPI Endpoints, State Management

├─────────────────────────────────────┤

│ Domain Layer │ Business Logic, Entities, Services

├─────────────────────────────────────┤

│ Infrastructure Layer │ SQLite, FileSystem, Whisper, FFmpeg

└─────────────────────────────────────┘

```

- \*\*No circular dependencies\*\*

- \*\*Domain layer knows nothing about UI or infrastructure\*\*

- \*\*Interfaces/abstractions at layer boundaries\*\*

- \*\*Testability through dependency inversion\*\*

---

### Code Quality Philosophy

1. \*\*Type Safety Everywhere\*\*

- TypeScript strict mode

- Python type hints + mypy

- Pydantic for data validation

2. \*\*Explicit Over Implicit\*\*

- No magic globals

- No hidden side effects

- Clear function signatures

3. \*\*Fail Fast and Loudly\*\*

- Validate early

- Throw meaningful errors

- Never silently fail

4. \*\*Logging is Documentation\*\*

- Structured logging

- Log state transitions

- Debug-friendly, production-safe

5. \*\*Tests are Specifications\*\*

- Unit tests document behavior

- Integration tests validate workflows

- E2E tests capture user journeys

---

### AI Development Philosophy

This project is \*\*designed to be built by multiple AI coding agents\*\*. Therefore:

1. \*\*Document-Driven Development\*\*

- Architecture documents are the source of truth

- Code implements what documents specify

- Conflicts resolved by updating documents first

2. \*\*Task Atomicity\*\*

- Tasks are small (< 2 hours)

- Clear inputs and outputs

- Minimal dependencies between tasks

3. \*\*Prompt-Friendly Structure\*\*

- Consistent naming conventions

- Predictable folder structure

- Self-documenting code

4. \*\*Verification Over Trust\*\*

- Every AI-generated component has acceptance criteria

- Human review at integration points

- Automated testing catches regressions

5. \*\*Preserve Architecture\*\*

- AI agents follow architectural patterns

- No ad-hoc abstractions

- Changes propagate through proper layers

---

### Extensibility Philosophy

\*\*Build for Today, Design for Tomorrow\*\*

1. \*\*Plugin Architecture\*\*

- Export plugins (DOCX today, SRT/JSON/custom tomorrow)

- Model plugins (Whisper today, future fine-tuned models)

- UI plugins (future visualizations, analytics)

2. \*\*Configuration Over Code\*\*

- User settings in config files

- Feature flags for experimental features

- Environment-driven behavior

3. \*\*Database Migrations\*\*

- Schema versioning from day one

- Forward-compatible changes

- Backup before migration

4. \*\*API Versioning\*\*

- Internal API versioning strategy

- Deprecation policy for breaking changes

---

### Performance Philosophy

\*\*Responsive UI, Efficient Processing\*\*

1. \*\*UI Responsiveness\*\*

- 60fps target for interactions

- Debounced/throttled heavy operations

- Async state updates

2. \*\*Background Processing\*\*

- Transcription in background workers

- Progress reporting to UI

- Cancellation support

3. \*\*Large File Handling\*\*

- Streaming where possible

- Chunked processing

- Memory-conscious algorithms

4. \*\*Database Optimization\*\*

- Proper indexing

- Query optimization

- Connection pooling (if needed)

---

### Security Philosophy

\*\*Secure by Default, Transparent to Users\*\*

1. \*\*Localhost-Only Backend\*\*

- No network exposure

- No authentication needed (single-user, local)

- Future: optional auth if multi-user ever added

2. \*\*Input Validation\*\*

- Validate all file uploads

- Sanitize user input

- Prevent path traversal

3. \*\*Safe Defaults\*\*

- Minimal permissions

- No auto-execute

- User confirmation for destructive operations

4. \*\*Dependency Security\*\*

- Regular dependency audits

- Minimal dependency footprint

- Vendored critical dependencies if needed

---

## Success Criteria

### Technical Success

- ✅ Application runs completely offline after installation

- ✅ Zero network calls during normal operation

- ✅ Supports audio files up to 4 hours without performance degradation

- ✅ Transcription accuracy matches Whisper baseline

- ✅ Exports handle Unicode correctly in 20+ tested languages

- ✅ UI responsive (<100ms for interactions)

- ✅ Installer < 2GB (including medium Whisper model)

- ✅ Passes all security and privacy audits

### User Success

- ✅ User can transcribe a 1-hour audio file in < 30 minutes (medium model, GPU)

- ✅ User can proof and edit transcript with synchronized playback

- ✅ User can export to DOCX with proper formatting

- ✅ User experiences no data loss (autosave, crash recovery)

- ✅ User can work in Devanagari, Arabic, Chinese without issues

- ✅ User feels confident in privacy guarantees

### Business Success (if applicable)

- Future licensing model

- Community adoption

- Potential open-source release

- Partnership opportunities with privacy-focused organizations

---

## Project Constraints

### Hard Constraints

1. \*\*No Internet Dependency\*\*: After installation, must work in air-gapped environments

2. \*\*Windows First\*\*: Initial release targets Windows 10/11 x64

3. \*\*Desktop Only\*\*: No mobile, no web version

4. \*\*Single User\*\*: No multi-user or collaboration features

5. \*\*Local Processing\*\*: No cloud APIs, no remote computation

### Soft Constraints

1. \*\*Budget\*\*: Open-source/free tools preferred

2. \*\*Timeline\*\*: Aggressive but realistic milestones

3. \*\*Team Size\*\*: Designed for small team + AI agents

4. \*\*Installer Size\*\*: Keep under 2GB if possible

---

## Key Risks and Mitigations

| Risk | Impact | Likelihood | Mitigation |

|------|--------|------------|------------|

| Whisper model size too large | High | Medium | Offer multiple model sizes, document tradeoffs |

| Poor transcription accuracy | High | Low | Use proven faster-whisper, allow model selection |

| Unicode rendering issues | High | Medium | Test early and often with diverse scripts, embed fonts |

| Performance with large files | Medium | Medium | Streaming, chunking, profiling, optimization |

| Tauri + FastAPI integration complexity | Medium | Medium | POC early, document IPC patterns |

| Installer size bloat | Low | Medium | Optimize dependencies, optional model downloads |

| Cross-platform compatibility | Low | Low | Windows-first, but architect for portability |

---

## Project Stakeholders

### Internal Stakeholders

- \*\*Development Team\*\*: Engineers, AI agents following these docs

- \*\*QA Team\*\*: Testers, acceptance criteria validators

- \*\*Product Owner\*\*: PRD author, priority setter

- \*\*Architect\*\*: Owner of these technical documents

### External Stakeholders (Future)

- \*\*End Users\*\*: See target personas

- \*\*Open Source Community\*\*: If project goes open-source

- \*\*Privacy Advocates\*\*: Validation of privacy claims

- \*\*Accessibility Community\*\*: Validation of a11y compliance

---

## Related Documents

- \*\*[02\_PRODUCT\_REQUIREMENTS\_DOCUMENT.md](02\_PRODUCT\_REQUIREMENTS\_DOCUMENT.md)\*\*: Detailed feature requirements

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: Technical architecture and component design

- \*\*[17\_AI\_DEVELOPMENT\_PLAYBOOK.md](17\_AI\_DEVELOPMENT\_PLAYBOOK.md)\*\*: Guide for AI agents building this project

- \*\*[18\_PROJECT\_ROADMAP.md](18\_PROJECT\_ROADMAP.md)\*\*: Milestones and timeline

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial creation |

---

\*\*End of Document 01: Project Overview\*\*

# Document 2 of 20: Product Requirements Document

---

# 02\_PRODUCT\_REQUIREMENTS\_DOCUMENT.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Product Management |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Engineering Lead, QA Lead, Product Owner |

---

## Executive Summary

The \*\*Offline Multilingual Audio Transcription & Proofing Suite\*\* addresses a critical gap in the transcription software market: the need for a completely offline, privacy-first solution that handles multilingual content with professional-grade quality.

This PRD defines the functional and non-functional requirements for version 1.0 of the product, targeting a Windows desktop application that enables users to:

1. Import audio files

2. Transcribe using local AI (Whisper)

3. Proof transcripts with synchronized audio playback

4. Edit with word-level precision

5. Export to DOCX with full Unicode support

\*\*Key Differentiators:\*\*

- 100% offline operation (no cloud, no internet dependency)

- Privacy-first architecture (no telemetry, no data exfiltration)

- Unicode-first design (supports 99+ languages)

- Professional proofing workflow (audio-synced editing)

- One-time installation (no subscriptions)

---

## Business Goals

### Primary Business Objectives

1. \*\*Market Positioning\*\*

- Establish product as the go-to offline transcription solution

- Capture privacy-conscious users unwilling to use cloud services

- Serve niches underserved by mainstream tools (researchers, journalists, legal)

2. \*\*Revenue Model (Future)\*\*

- Initial release: Free or one-time license

- Future: Optional premium features (advanced models, plugins)

- Enterprise licensing for organizations

3. \*\*Strategic Goals\*\*

- Build foundation for open-source community

- Establish reputation for privacy and quality

- Create extensible platform for future features

### Success Metrics

| Metric | Target (6 months post-launch) | Measurement Method |

|--------|-------------------------------|-------------------|

| \*\*Active Users\*\* | 10,000+ installations | Opt-in anonymous usage ping (user consent) |

| \*\*User Retention\*\* | 40% monthly active | Return usage patterns |

| \*\*Average Session Duration\*\* | 45+ minutes | Indicates real workflow adoption |

| \*\*Transcription Accuracy\*\* | 90%+ WER match to Whisper baseline | Benchmark testing |

| \*\*Crash Rate\*\* | <1% of sessions | Local crash logs (if user opts in) |

| \*\*User Satisfaction\*\* | 4.5/5 average rating | Surveys, reviews |

| \*\*Export Success Rate\*\* | 95%+ exports complete without errors | Error telemetry (opt-in) |

### Anti-Metrics (What We Won't Optimize For)

- User engagement in ways that compromise privacy

- Cloud adoption rates (we're offline-only)

- Subscription renewals (not a subscription product)

- Data collection for ads (we don't collect data)

---

## User Personas (Detailed)

### Persona 1: Dr. Sarah Chen - Academic Researcher

\*\*Demographics:\*\*

- Age: 34

- Role: Assistant Professor, Anthropology

- Education: PhD

- Location: University in mid-sized US city

- Technical Skill: Moderate (comfortable with software, not a developer)

\*\*Context:\*\*

- Conducts ethnographic research with IRB-approved interviews

- Records 20-40 hours of interviews per research project

- Works with multilingual subjects (English, Mandarin, Spanish)

- Subject to strict data privacy regulations (IRB compliance)

\*\*Goals:\*\*

- Transcribe interview recordings accurately

- Preserve timestamps for qualitative coding

- Export to formats compatible with NVivo, Atlas.ti

- Ensure confidentiality of sensitive participant data

\*\*Pain Points:\*\*

- Cannot use cloud transcription services (IRB restrictions)

- Commercial tools are expensive and require subscriptions

- Existing offline tools have poor Unicode support for Mandarin

- Manual transcription is prohibitively time-consuming

\*\*User Journey:\*\*

1. Imports audio file from field recorder

2. Selects appropriate Whisper model (medium for quality)

3. Starts transcription, continues other work

4. Reviews transcript while listening to audio

5. Corrects misheard technical terms and proper nouns

6. Exports to DOCX for import into qualitative analysis software

\*\*Success Criteria:\*\*

- Can transcribe 1-hour interview in under 45 minutes (including proofing)

- Unicode characters display correctly

- No data leaves her computer

- Timestamps preserved for coding workflow

---

### Persona 2: Marcus Johnson - Investigative Journalist

\*\*Demographics:\*\*

- Age: 42

- Role: Freelance investigative journalist

- Education: BA in Journalism

- Location: Works remotely, travels frequently

- Technical Skill: High (privacy-conscious, uses VPNs, encrypted tools)

\*\*Context:\*\*

- Conducts sensitive interviews with whistleblowers, sources

- Cannot risk cloud leaks or subpoenas to cloud providers

- Works in low-connectivity environments (rural areas, other countries)

- Needs fast turnaround for breaking stories

\*\*Goals:\*\*

- Quickly transcribe interviews for quote extraction

- Maintain source confidentiality at all costs

- Work offline in the field

- Produce accurate transcripts for fact-checking

\*\*Pain Points:\*\*

- Cloud services are security risks

- Cannot trust closed-source software with proprietary tracking

- Needs software that works on airplane, in remote locations

- Existing offline tools lack quality or are clunky

\*\*User Journey:\*\*

1. Records interview on portable recorder

2. Imports to laptop immediately after interview

3. Transcribes using large model for maximum accuracy

4. Proofs while writing article, extracting quotes

5. Exports sections to include in story drafts

6. Deletes audio/transcript after publication for source protection

\*\*Success Criteria:\*\*

- Zero network activity during use

- Can verify no telemetry in source code or network monitoring

- High transcription accuracy (minimize fact-checking errors)

- Fast workflow (under 1 hour for 30-minute interview)

---

### Persona 3: Priya Sharma - Content Creator (Multilingual Podcaster)

\*\*Demographics:\*\*

- Age: 28

- Role: Independent podcaster, YouTuber

- Education: Self-taught

- Location: Mumbai, India

- Technical Skill: Moderate-High (edits audio/video, uses various tools)

\*\*Context:\*\*

- Produces bilingual podcast (Hindi-English code-switching)

- Creates 2-3 episodes per week (30-60 minutes each)

- Needs transcripts for YouTube captions, show notes, SEO

- Budget-conscious (subscription fatigue)

\*\*Goals:\*\*

- Batch-transcribe multiple episodes

- Handle Hindi (Devanagari script) correctly

- Generate show notes and timestamps for chapters

- Improve accessibility for Deaf/HoH audience

\*\*Pain Points:\*\*

- Cloud services struggle with code-switching

- Devanagari rendering issues in exports

- Monthly subscription costs add up

- Internet unreliable during Mumbai monsoon season

\*\*User Journey:\*\*

1. Exports podcast audio from DAW

2. Imports multiple episodes in batch queue (future feature)

3. Transcribes overnight using medium model

4. Reviews and light edits for obvious errors

5. Exports to DOCX, copies to show notes template

6. Uses transcript to create YouTube SRT file (future export format)

\*\*Success Criteria:\*\*

- Devanagari displays correctly in editor and export

- Can handle 60-minute files smoothly

- One-time purchase, no recurring costs

- Works during internet outages

---

### Persona 4: Emily Roberts - Legal Transcriptionist

\*\*Demographics:\*\*

- Age: 51

- Role: Freelance legal transcriptionist

- Education: Certification in legal transcription

- Location: Home office, suburban USA

- Technical Skill: Low-Moderate (uses specific legal software, resistant to change)

\*\*Context:\*\*

- Transcribes depositions, hearings, attorney dictations

- Must maintain client confidentiality (attorney-client privilege)

- Works with medical, legal terminology

- Needs high accuracy (legal standard)

\*\*Goals:\*\*

- Transcribe legal proceedings accurately

- Maintain absolute confidentiality

- Produce professional-formatted documents

- Efficient workflow to maximize billable hours

\*\*Pain Points:\*\*

- Cloud services violate confidentiality agreements

- Legal terminology often misrecognized

- Needs to verify every word (liability)

- Existing legal software is expensive and outdated

\*\*User Journey:\*\*

1. Receives audio file from attorney (encrypted email)

2. Imports to transcription software

3. Transcribes using large model for best accuracy

4. Proofs meticulously, correcting legal terms

5. Adds custom legal terms to dictionary (future feature)

6. Exports to DOCX with specific formatting (future template support)

7. Delivers to client, deletes local copy per retention policy

\*\*Success Criteria:\*\*

- No internet connectivity required (confidentiality)

- Can slow down audio playback for complex sections

- Word-level editing for precise corrections

- Professional DOCX output

---

### Persona 5: Ahmed Al-Farsi - Human Rights Researcher

\*\*Demographics:\*\*

- Age: 37

- Role: Field researcher for international NGO

- Education: MA in Human Rights

- Location: Various (Middle East, North Africa)

- Technical Skill: Moderate (uses secure communication tools)

\*\*Context:\*\*

- Documents testimonials from conflict zones

- Works in low/no connectivity environments

- Handles extremely sensitive content (witness protection)

- Multilingual work (Arabic, English, French)

\*\*Goals:\*\*

- Transcribe testimonials offline for security

- Preserve exact wording for legal accountability

- Work in hostile environments without internet

- Protect sources at all costs

\*\*Pain Points:\*\*

- Internet connectivity unreliable or monitored

- Cloud services are security risks

- Arabic RTL rendering issues in most tools

- Needs software that doesn't "phone home"

\*\*User Journey:\*\*

1. Records testimony on secure device

2. Transcribes on air-gapped laptop

3. Uses small model for speed (limited laptop resources)

4. Proofs critical sections carefully

5. Exports to encrypted USB drive

6. Deletes local copy after secure transfer

\*\*Success Criteria:\*\*

- Verifiable offline operation (air-gapped environment)

- Arabic RTL text displays correctly

- No telemetry or network activity

- Lightweight enough for modest laptop hardware

---

## User Stories & Use Cases

### Epic 1: Audio Import & Management

#### US-1.1: Import Single Audio File

\*\*As a\*\* user

\*\*I want to\*\* import an audio file from my filesystem

\*\*So that\*\* I can transcribe it

\*\*Acceptance Criteria:\*\*

- [ ] User can click "Import Audio" button

- [ ] System opens native file picker dialog

- [ ] Supported formats: MP3, WAV, M4A, FLAC, OGG, WMA

- [ ] File metadata extracted (duration, sample rate, channels)

- [ ] Audio file copied or linked to project database

- [ ] Waveform preview generated

- [ ] Large files (>500MB) import without UI freeze

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* None

---

#### US-1.2: View Audio Library

\*\*As a\*\* user

\*\*I want to\*\* see a list of all imported audio files

\*\*So that\*\* I can select which file to work on

\*\*Acceptance Criteria:\*\*

- [ ] User sees list/grid of audio files

- [ ] Each item shows: filename, duration, date imported, transcription status

- [ ] User can sort by name, date, duration

- [ ] User can search by filename

- [ ] User can select file to open in editor

- [ ] User can delete file from library (with confirmation)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-1.1

---

#### US-1.3: Handle Unsupported Audio Format

\*\*As a\*\* user

\*\*I want to\*\* be notified if my audio file format is unsupported

\*\*So that\*\* I understand why import failed

\*\*Acceptance Criteria:\*\*

- [ ] System detects unsupported format on import attempt

- [ ] User sees clear error message: "Unsupported format: .xyz. Supported formats: MP3, WAV, M4A, FLAC, OGG, WMA"

- [ ] User has option to view supported formats documentation

- [ ] Import is cancelled gracefully (no partial state)

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-1.1

---

### Epic 2: Transcription

#### US-2.1: Start Transcription

\*\*As a\*\* user

\*\*I want to\*\* start transcribing an imported audio file

\*\*So that\*\* I can get a text version of the audio

\*\*Acceptance Criteria:\*\*

- [ ] User selects audio file from library

- [ ] User clicks "Transcribe" button

- [ ] System presents model selection dialog (tiny, base, small, medium, large)

- [ ] Each model shows: size, speed estimate, accuracy level, disk space required

- [ ] User selects model and confirms

- [ ] Transcription starts in background

- [ ] UI remains responsive during transcription

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Large

\*\*Dependencies:\*\* US-1.1, Whisper integration

---

#### US-2.2: Monitor Transcription Progress

\*\*As a\*\* user

\*\*I want to\*\* see transcription progress in real-time

\*\*So that\*\* I know how long I need to wait

\*\*Acceptance Criteria:\*\*

- [ ] Progress bar shows percentage complete (0-100%)

- [ ] Estimated time remaining displayed (updates dynamically)

- [ ] Current processing speed shown (e.g., "3.2x realtime")

- [ ] User can minimize progress window and continue other work

- [ ] User receives notification when transcription completes

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-2.1

---

#### US-2.3: Cancel Transcription

\*\*As a\*\* user

\*\*I want to\*\* cancel an in-progress transcription

\*\*So that\*\* I can stop if I selected wrong file or model

\*\*Acceptance Criteria:\*\*

- [ ] User clicks "Cancel" button during transcription

- [ ] System prompts: "Cancel transcription? Progress will be lost."

- [ ] On confirmation, transcription stops immediately

- [ ] Partial transcript is discarded

- [ ] Resources (GPU/CPU) are released

- [ ] User returns to file library

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-2.1

---

#### US-2.4: Handle Transcription Errors

\*\*As a\*\* user

\*\*I want to\*\* be informed if transcription fails

\*\*So that\*\* I can take corrective action

\*\*Acceptance Criteria:\*\*

- [ ] System detects transcription errors (file corruption, out of memory, model load failure)

- [ ] User sees specific error message with cause

- [ ] System suggests remediation (e.g., "Try smaller model" for OOM errors)

- [ ] Error logged to local log file for debugging

- [ ] User can retry with different settings

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-2.1

---

#### US-2.5: Select Language (Optional)

\*\*As a\*\* user

\*\*I want to\*\* specify the audio language before transcription

\*\*So that\*\* Whisper can optimize for that language

\*\*Acceptance Criteria:\*\*

- [ ] Model selection dialog includes optional language dropdown

- [ ] Dropdown lists all 99 Whisper-supported languages

- [ ] "Auto-detect" is default option

- [ ] Selected language passed to Whisper engine

- [ ] Language choice saved with project for re-transcription

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-2.1

---

### Epic 3: Audio Playback & Synchronization

#### US-3.1: Play/Pause Audio

\*\*As a\*\* user

\*\*I want to\*\* play and pause the audio

\*\*So that\*\* I can listen while proofing the transcript

\*\*Acceptance Criteria:\*\*

- [ ] User clicks play button, audio starts from current position

- [ ] User clicks pause button, audio stops

- [ ] Spacebar toggles play/pause

- [ ] Playback position indicator updates in real-time

- [ ] Waveform visualizes current playback position

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-1.1

---

#### US-3.2: Seek to Position

\*\*As a\*\* user

\*\*I want to\*\* jump to a specific position in the audio

\*\*So that\*\* I can replay sections quickly

\*\*Acceptance Criteria:\*\*

- [ ] User clicks on waveform, audio jumps to that position

- [ ] User drags playback cursor to new position

- [ ] User uses arrow keys to skip forward/backward (5-second increments)

- [ ] Seeking is smooth (no lag or buffering)

- [ ] Current position time displayed (MM:SS format)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-3.1

---

#### US-3.3: Adjust Playback Speed

\*\*As a\*\* user

\*\*I want to\*\* slow down or speed up audio playback

\*\*So that\*\* I can proof difficult sections or work faster on clear audio

\*\*Acceptance Criteria:\*\*

- [ ] User selects playback speed: 0.5x, 0.75x, 1.0x, 1.25x, 1.5x, 2.0x

- [ ] Pitch remains constant (time-stretching, not pitch-shifting)

- [ ] Speed change applies immediately

- [ ] Current speed displayed in UI

- [ ] Speed preference saved per project

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-3.1

---

#### US-3.4: Click Word to Play

\*\*As a\*\* user

\*\*I want to\*\* click a word in the transcript to play audio from that point

\*\*So that\*\* I can quickly verify unclear transcriptions

\*\*Acceptance Criteria:\*\*

- [ ] User clicks on any word in transcript

- [ ] Audio jumps to timestamp of that word

- [ ] Playback starts automatically (or on next spacebar press, configurable)

- [ ] Current word highlighted during playback

- [ ] Works for all words with valid timestamps

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Large

\*\*Dependencies:\*\* US-3.1, US-4.1

---

#### US-3.5: Visual Waveform Display

\*\*As a\*\* user

\*\*I want to\*\* see a visual waveform of the audio

\*\*So that\*\* I can identify sections visually (silence, loud speech, etc.)

\*\*Acceptance Criteria:\*\*

- [ ] Waveform displayed above or below transcript

- [ ] Waveform amplitude accurately reflects audio

- [ ] Playback cursor moves along waveform during playback

- [ ] User can zoom in/out on waveform

- [ ] Waveform renders performantly for multi-hour files

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Large

\*\*Dependencies:\*\* US-3.1

---

### Epic 4: Transcript Editing

#### US-4.1: View Transcript

\*\*As a\*\* user

\*\*I want to\*\* see the transcribed text

\*\*So that\*\* I can read and edit it

\*\*Acceptance Criteria:\*\*

- [ ] Transcript displayed in scrollable editor

- [ ] Text is selectable and copyable

- [ ] Font size adjustable (accessibility)

- [ ] Unicode characters render correctly (Devanagari, Arabic, Chinese, etc.)

- [ ] Long transcripts load without freezing UI (virtualization)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-2.1

---

#### US-4.2: Edit Transcript Text

\*\*As a\*\* user

\*\*I want to\*\* edit words in the transcript

\*\*So that\*\* I can correct transcription errors

\*\*Acceptance Criteria:\*\*

- [ ] User can click into transcript and type

- [ ] Standard text editing shortcuts work (Ctrl+C, Ctrl+V, Ctrl+X, etc.)

- [ ] Word-level editing preserves timestamps for unchanged words

- [ ] Edited words marked as "manually edited" (visual indicator optional)

- [ ] Edits saved automatically (autosave)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Large

\*\*Dependencies:\*\* US-4.1

---

#### US-4.3: Undo/Redo Edits

\*\*As a\*\* user

\*\*I want to\*\* undo and redo my edits

\*\*So that\*\* I can experiment without fear of losing work

\*\*Acceptance Criteria:\*\*

- [ ] Ctrl+Z undoes last edit

- [ ] Ctrl+Y or Ctrl+Shift+Z redoes

- [ ] Undo/redo stack supports at least 50 actions

- [ ] Undo/redo works across autosave events

- [ ] Undo/redo buttons in UI (optional)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.2

---

#### US-4.4: Find and Replace

\*\*As a\*\* user

\*\*I want to\*\* find and replace text in the transcript

\*\*So that\*\* I can quickly fix repeated errors (e.g., proper nouns)

\*\*Acceptance Criteria:\*\*

- [ ] Ctrl+F opens find dialog

- [ ] User enters search term, occurrences highlighted

- [ ] Next/Previous navigation buttons

- [ ] Replace single occurrence

- [ ] Replace all occurrences (with confirmation)

- [ ] Case-sensitive option

- [ ] Whole word match option

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.2

---

#### US-4.5: Split Long Sentences

\*\*As a\*\* user

\*\*I want to\*\* split a long sentence into multiple sentences

\*\*So that\*\* I can improve readability

\*\*Acceptance Criteria:\*\*

- [ ] User places cursor at split point

- [ ] User presses Enter or clicks "Split" button

- [ ] Sentence splits at cursor, new paragraph created

- [ ] Timestamps redistributed appropriately

- [ ] Action is undoable

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.2

---

#### US-4.6: Merge Sentences

\*\*As a\*\* user

\*\*I want to\*\* merge two sentences into one

\*\*So that\*\* I can fix over-segmentation

\*\*Acceptance Criteria:\*\*

- [ ] User selects two adjacent sentences

- [ ] User clicks "Merge" button or presses shortcut

- [ ] Sentences merge into single sentence

- [ ] Timestamps preserved

- [ ] Action is undoable

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.2

---

#### US-4.7: View Word Confidence Scores

\*\*As a\*\* user

\*\*I want to\*\* see which words have low confidence scores

\*\*So that\*\* I can focus proofing on uncertain transcriptions

\*\*Acceptance Criteria:\*\*

- [ ] Words with confidence <70% highlighted in yellow

- [ ] Words with confidence <50% highlighted in red

- [ ] User can toggle confidence visualization on/off

- [ ] Confidence threshold configurable in settings

- [ ] Hovering over word shows exact confidence percentage

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.1, Whisper word-level confidence

---

### Epic 5: Export

#### US-5.1: Export to DOCX

\*\*As a\*\* user

\*\*I want to\*\* export my proofed transcript to DOCX

\*\*So that\*\* I can use it in Word, Google Docs, or other tools

\*\*Acceptance Criteria:\*\*

- [ ] User clicks "Export" button

- [ ] System opens export dialog with format selection (DOCX selected by default)

- [ ] User chooses save location via native file picker

- [ ] DOCX file generated with full transcript text

- [ ] Unicode characters preserved correctly

- [ ] Basic formatting applied (paragraphs, line breaks)

- [ ] File opens successfully in Microsoft Word and LibreOffice

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.1, python-docx integration

---

#### US-5.2: Export with Timestamps

\*\*As a\*\* user

\*\*I want to\*\* optionally include timestamps in the exported document

\*\*So that\*\* I can reference specific moments in the audio

\*\*Acceptance Criteria:\*\*

- [ ] Export dialog has "Include timestamps" checkbox

- [ ] If checked, timestamps appear before each sentence or paragraph

- [ ] Timestamp format: [HH:MM:SS] or [MM:SS.mmm] (configurable)

- [ ] Timestamps styled differently (e.g., smaller font, gray color)

- [ ] Option saved as user preference

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-5.1

---

#### US-5.3: Export Font Embedding

\*\*As a\*\* user

\*\*I want to\*\* ensure exported DOCX displays correctly on systems without specialized fonts

\*\*So that\*\* Unicode text renders properly for recipients

\*\*Acceptance Criteria:\*\*

- [ ] Export dialog has "Embed fonts" option

- [ ] If checked, necessary fonts embedded in DOCX (for Devanagari, Arabic, etc.)

- [ ] Font subsetting to minimize file size

- [ ] Exported file displays correctly on systems without fonts installed

- [ ] User warned if font embedding increases file size significantly

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Large

\*\*Dependencies:\*\* US-5.1

---

#### US-5.4: Export Metadata

\*\*As a\*\* user

\*\*I want to\*\* include metadata in exported documents

\*\*So that\*\* I can track source audio, transcription date, etc.

\*\*Acceptance Criteria:\*\*

- [ ] DOCX metadata includes: audio filename, transcription date, model used, language

- [ ] Metadata viewable in Word's document properties

- [ ] Optionally include custom metadata (user-defined fields)

- [ ] Metadata does not appear in printed document (background only)

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-5.1

---

#### US-5.5: Export Progress Indicator

\*\*As a\*\* user

\*\*I want to\*\* see export progress for large transcripts

\*\*So that\*\* I know the export hasn't frozen

\*\*Acceptance Criteria:\*\*

- [ ] For transcripts >10,000 words, progress dialog appears

- [ ] Progress bar shows percentage complete

- [ ] Export completes without UI freeze

- [ ] User can cancel export mid-process (confirmation required)

- [ ] Success notification when export completes

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-5.1

---

### Epic 6: Project Management

#### US-6.1: Auto-Save Edits

\*\*As a\*\* user

\*\*I want to\*\* have my edits saved automatically

\*\*So that\*\* I don't lose work if the application crashes

\*\*Acceptance Criteria:\*\*

- [ ] Edits auto-saved every 30 seconds (default, configurable)

- [ ] Auto-save happens in background (no UI interruption)

- [ ] Visual indicator when auto-save occurs ("Saved at HH:MM:SS")

- [ ] User can manually trigger save (Ctrl+S)

- [ ] Auto-save frequency configurable in settings (15s, 30s, 60s, 120s)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-4.2

---

#### US-6.2: Crash Recovery

\*\*As a\*\* user

\*\*I want to\*\* recover my work if the application crashes

\*\*So that\*\* I don't lose hours of proofing

\*\*Acceptance Criteria:\*\*

- [ ] On crash, transcript state saved to recovery file

- [ ] On next launch, user prompted: "Recover unsaved work?"

- [ ] User can choose to recover or discard

- [ ] Recovery file deleted after successful recovery

- [ ] Multiple crash recovery files preserved (timestamped)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* US-6.1

---

#### US-6.3: Delete Project

\*\*As a\*\* user

\*\*I want to\*\* delete a project and all its data

\*\*So that\*\* I can manage disk space and remove sensitive content

\*\*Acceptance Criteria:\*\*

- [ ] User selects project from library

- [ ] User clicks "Delete" button

- [ ] Confirmation dialog: "Delete project 'XYZ'? This will remove audio, transcript, and all data. This cannot be undone."

- [ ] On confirmation, all associated files deleted (audio, transcript DB entries, temp files)

- [ ] User returned to library

- [ ] Deletion logged (for debugging, if user opts in)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-1.2

---

#### US-6.4: Project Statistics

\*\*As a\*\* user

\*\*I want to\*\* see statistics about my project

\*\*So that\*\* I can track progress and quality

\*\*Acceptance Criteria:\*\*

- [ ] Statistics panel shows: total words, total duration, transcription model used, language detected

- [ ] Editing statistics: words edited, percent proofed

- [ ] Timestamp coverage: percent of words with valid timestamps

- [ ] Average word confidence score

- [ ] Statistics update in real-time as user edits

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Small

\*\*Dependencies:\*\* US-4.1

---

### Epic 7: Settings & Configuration

#### US-7.1: Application Settings

\*\*As a\*\* user

\*\*I want to\*\* configure application behavior

\*\*So that\*\* I can customize the tool to my workflow

\*\*Acceptance Criteria:\*\*

- [ ] Settings accessible via menu or shortcut

- [ ] Categories: General, Transcription, Editor, Export, Performance

- [ ] Settings persist between sessions (stored in local config file)

- [ ] Settings validation (prevent invalid configurations)

- [ ] "Reset to defaults" option

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* None

---

#### US-7.2: Model Management

\*\*As a\*\* user

\*\*I want to\*\* download and manage Whisper models

\*\*So that\*\* I can choose the right balance of speed and accuracy

\*\*Acceptance Criteria:\*\*

- [ ] Settings panel lists all Whisper models (tiny, base, small, medium, large)

- [ ] Each model shows: size, download status, disk space required

- [ ] User can download models on-demand

- [ ] Download progress displayed

- [ ] User can delete models to free disk space

- [ ] At least one model bundled with installer (e.g., base or small)

\*\*Priority:\*\* P0 (Must Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* Whisper model download infrastructure

---

#### US-7.3: GPU/CPU Selection

\*\*As a\*\* user

\*\*I want to\*\* choose whether to use GPU or CPU for transcription

\*\*So that\*\* I can optimize performance or compatibility

\*\*Acceptance Criteria:\*\*

- [ ] Settings panel has "Compute Device" dropdown: Auto, CPU, GPU (NVIDIA CUDA), GPU (AMD ROCm - future)

- [ ] "Auto" detects GPU availability and uses it if available

- [ ] If GPU selected but unavailable, fallback to CPU with warning

- [ ] Choice saved and applied to all future transcriptions

- [ ] Performance implications documented in tooltip/help

\*\*Priority:\*\* P1 (Should Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* faster-whisper GPU support

---

#### US-7.4: Theme Selection

\*\*As a\*\* user

\*\*I want to\*\* choose between light and dark themes

\*\*So that\*\* I can reduce eye strain in different lighting conditions

\*\*Acceptance Criteria:\*\*

- [ ] Settings panel has "Theme" dropdown: Light, Dark, System Default

- [ ] Theme applies immediately (no restart required)

- [ ] All UI components support both themes

- [ ] High contrast accessibility themes (future)

- [ ] Theme preference saved

\*\*Priority:\*\* P2 (Nice to Have)

\*\*Effort:\*\* Medium

\*\*Dependencies:\*\* None

---

#### US-7.5: Language UI Localization (Future)

\*\*As a\*\* user

\*\*I want to\*\* use the application in my preferred language

\*\*So that\*\* I can work comfortably in my native language

\*\*Acceptance Criteria:\*\*

- [ ] Settings panel has "UI Language" dropdown

- [ ] Supported languages: English (default), Spanish, French, German, Hindi, Mandarin (future roadmap)

- [ ] All UI text, menus, dialogs translated

- [ ] Language change requires restart

- [ ] Localization files use standard format (i18n JSON)

\*\*Priority:\*\* P3 (Future Roadmap)

\*\*Effort:\*\* Large

\*\*Dependencies:\*\* Internationalization framework

---

## Non-Functional Requirements

### Performance Requirements

| Requirement | Target | Measurement |

|-------------|--------|-------------|

| \*\*UI Responsiveness\*\* | <100ms for all interactions | Click-to-response latency testing |

| \*\*Transcription Speed\*\* | 3x realtime minimum (medium model, GPU) | Benchmark with standard audio files |

| \*\*Large File Support\*\* | 4-hour audio files without degradation | Load testing with 4-hour WAV |

| \*\*Auto-save Performance\*\* | <50ms interruption | Profiling during auto-save |

| \*\*Export Speed\*\* | <5 seconds for 10,000-word transcript | Export benchmarking |

| \*\*Application Startup\*\* | <3 seconds to main window | Cold start timing |

| \*\*Memory Usage\*\* | <2GB RAM during transcription | Memory profiling |

| \*\*Waveform Rendering\*\* | 60fps scrolling and zooming | Frame rate monitoring |

---

### Reliability Requirements

| Requirement | Target | Verification |

|-------------|--------|--------------|

| \*\*Crash Rate\*\* | <1% of sessions | Crash telemetry (opt-in) |

| \*\*Data Loss Prevention\*\* | Zero data loss on crash | Crash recovery testing |

| \*\*Auto-save Reliability\*\* | 100% save success rate | Automated testing |

| \*\*Export Success Rate\*\* | >95% successful exports | Error logging and analysis |

| \*\*Transcription Accuracy\*\* | Match Whisper baseline (>90% WER on common languages) | Benchmark against Whisper |

---

### Usability Requirements

| Requirement | Target | Verification |

|-------------|--------|--------------|

| \*\*Onboarding\*\* | New user completes first transcription in <10 minutes | User testing |

| \*\*Keyboard Navigation\*\* | 100% of features accessible via keyboard | Accessibility audit |

| \*\*Error Messages\*\* | All errors have actionable user guidance | Error message review |

| \*\*Help Documentation\*\* | In-app help for all major features | Documentation completeness check |

| \*\*Accessibility\*\* | WCAG 2.1 AA compliance | Accessibility testing tools |

---

### Security & Privacy Requirements

| Requirement | Description | Verification |

|-------------|-------------|--------------|

| \*\*Offline Operation\*\* | Zero network calls during normal use | Network monitoring during testing |

| \*\*No Telemetry\*\* | No analytics, tracking, or crash reporting without explicit opt-in | Code audit, network capture |

| \*\*Local Data Only\*\* | All user data stored locally, never transmitted | Architecture review |

| \*\*Input Validation\*\* | All file inputs validated to prevent exploits | Security testing |

| \*\*Dependency Audit\*\* | All dependencies reviewed for security vulnerabilities | Regular dependency scanning |

| \*\*Localhost-Only Backend\*\* | FastAPI binds to 127.0.0.1 only | Configuration review |

---

### Compatibility Requirements

| Category | Requirement |

|----------|-------------|

| \*\*Operating System\*\* | Windows 10 (64-bit) version 1809 or later, Windows 11 |

| \*\*Processor\*\* | x86-64 architecture, minimum dual-core 2.0 GHz |

| \*\*RAM\*\* | Minimum 8GB (16GB recommended for large models) |

| \*\*Disk Space\*\* | Minimum 5GB free (10GB recommended with all models) |

| \*\*GPU (Optional)\*\* | NVIDIA GPU with CUDA 11.x support for acceleration |

| \*\*Audio Codecs\*\* | Support for MP3, WAV, M4A, FLAC, OGG, WMA (via FFmpeg) |

| \*\*Display\*\* | Minimum 1280x720 resolution (1920x1080 recommended) |

---

### Scalability Requirements

| Requirement | Target |

|-------------|--------|

| \*\*Audio File Size\*\* | Up to 2GB single file |

| \*\*Audio Duration\*\* | Up to 8 hours continuous audio |

| \*\*Transcript Size\*\* | Up to 100,000 words per project |

| \*\*Concurrent Projects\*\* | User can have 100+ projects in library |

| \*\*Model Size\*\* | Support Whisper large-v3 (~3GB) |

---

## Feature Prioritization (MoSCoW)

### Must Have (P0) - Version 1.0

- Audio import (MP3, WAV, M4A, FLAC)

- Transcription with Whisper (tiny, base, small, medium models)

- Audio playback with waveform

- Transcript editing with undo/redo

- Click-to-play word synchronization

- Auto-save

- Export to DOCX with Unicode support

- Crash recovery

- Model management (download, delete)

- Basic settings panel

### Should Have (P1) - Version 1.0 or 1.1

- Large Whisper model support

- Playback speed adjustment

- Find and replace

- Export with timestamps

- GPU acceleration support

- Batch project management

- Dark theme

- Keyboard shortcuts documentation

- Advanced audio seeking (keyboard shortcuts)

### Could Have (P2) - Version 1.1 or 1.2

- Confidence score visualization

- Sentence split/merge

- Export font embedding

- Project statistics

- Custom export templates

- Speaker detection (if Whisper supports)

- Audio bookmarks/regions

- Custom dictionary for terminology

### Won't Have (P3) - Future Roadmap

- Multi-user collaboration

- Cloud sync

- Video transcription

- Real-time transcription

- Mobile apps

- Advanced NLP features

- Plugin marketplace

---

## User Acceptance Criteria (Overall Product)

The product is considered \*\*acceptable for release\*\* when:

### Functional Acceptance

1. ✅ User can import audio, transcribe with at least 3 model sizes, edit, and export to DOCX

2. ✅ Transcription accuracy matches Whisper baseline on benchmark dataset

3. ✅ Audio-transcript synchronization is accurate (word timestamps within ±200ms)

4. ✅ Application works completely offline (verified via network disconnection)

5. ✅ Unicode rendering correct for 5 tested languages (English, Spanish, Hindi, Arabic, Mandarin)

6. ✅ No data loss in crash scenarios (100% recovery success rate in testing)

7. ✅ Export DOCX opens correctly in Microsoft Word and LibreOffice

### Performance Acceptance

1. ✅ Transcription speed ≥3x realtime (medium model, GPU) on reference hardware

2. ✅ UI interactions respond in <100ms (95th percentile)

3. ✅ Application handles 4-hour audio files without crash or severe slowdown

4. ✅ Startup time <3 seconds on reference hardware

### Quality Acceptance

1. ✅ Zero P0 bugs in production testing

2. ✅ <5 P1 bugs in production testing (with workarounds documented)

3. ✅ Crash rate <1% in beta testing

4. ✅ User satisfaction ≥4.0/5.0 in beta user surveys

### Privacy Acceptance

1. ✅ Network monitoring confirms zero external network calls during use

2. ✅ Code audit finds no telemetry or tracking code

3. ✅ Security review passes with no high-severity findings

---

## Future Roadmap (Post-1.0)

### Version 1.1 (3-6 months post-launch)

- \*\*Speaker Diarization\*\*: Identify and label different speakers

- \*\*Additional Export Formats\*\*: SRT (subtitles), JSON, plain text

- \*\*Advanced Editing\*\*: Multi-level undo, edit history

- \*\*Custom Dictionaries\*\*: User-defined terminology for improved accuracy

- \*\*Batch Transcription\*\*: Queue multiple files for overnight processing

### Version 1.2 (6-12 months post-launch)

- \*\*Plugin System\*\*: Third-party export formats and custom workflows

- \*\*Fine-tuning Support\*\*: User can fine-tune Whisper on custom data

- \*\*Advanced Audio Tools\*\*: Noise reduction, normalization (via FFmpeg)

- \*\*macOS and Linux Support\*\*: Cross-platform desktop builds

### Version 2.0 (12-18 months post-launch)

- \*\*Collaborative Proofing\*\* (optional, requires architecture changes): Multi-user editing with conflict resolution

- \*\*Advanced NLP\*\*: Automatic punctuation improvement, sentiment analysis

- \*\*Integration APIs\*\*: Programmatic access for researchers

- \*\*Cloud Backup Option\*\* (user-controlled): Encrypted backup to user's own cloud storage

### Research & Exploration

- \*\*Custom ASR Models\*\*: Support for models beyond Whisper

- \*\*Live Transcription\*\*: Real-time captioning mode

- \*\*Mobile Companion App\*\*: View/edit transcripts on mobile (read-only initially)

---

## Risks & Mitigations

| Risk | Probability | Impact | Mitigation Strategy |

|------|-------------|--------|---------------------|

| \*\*Whisper model accuracy insufficient for some languages\*\* | Medium | High | Offer model selection, document language support clearly, allow re-transcription |

| \*\*GPU compatibility issues\*\* | Medium | Medium | Fallback to CPU, extensive hardware testing, clear GPU requirements documentation |

| \*\*Unicode rendering bugs\*\* | High | High | Test early with diverse scripts, use proven font libraries, extensive QA |

| \*\*Large file performance degradation\*\* | Medium | Medium | Implement streaming, chunking, profiling, optimize early |

| \*\*Installer size too large\*\* | Medium | Low | Model downloads post-install, compression, dependency optimization |

| \*\*Cross-platform complexity\*\* | Low | Medium | Windows-first approach, architect for future portability |

| \*\*User confusion with model selection\*\* | High | Low | Clear explanations, presets ("Fast", "Balanced", "Accurate"), tooltips |

| \*\*Export format compatibility\*\* | Medium | Medium | Test with multiple Office versions, LibreOffice, Google Docs import |

---

## Dependencies & Assumptions

### External Dependencies

- \*\*faster-whisper\*\*: Continues to be maintained, compatible with latest Whisper models

- \*\*FFmpeg\*\*: Available and bundlable for Windows

- \*\*python-docx\*\*: Supports latest DOCX standards, Unicode-safe

- \*\*Tauri\*\*: Stable 1.x releases, Windows support solid

- \*\*React/TypeScript\*\*: Ecosystem remains stable

### Assumptions

- Users have basic computer literacy (can install software, navigate file systems)

- Users understand transcription is not 100% accurate (requires proofing)

- Users have adequate hardware (8GB+ RAM for medium/large models)

- Windows 10/11 remains dominant OS for target users in near term

- Whisper remains state-of-the-art for offline transcription

---

## Success Metrics (Detailed)

### Adoption Metrics

- \*\*Downloads\*\*: 10,000 in first 6 months

- \*\*Active Users\*\*: 40% of downloaders use within first week

- \*\*Retention\*\*: 30% monthly active users (MAU) at 6 months

### Engagement Metrics

- \*\*Average Session Duration\*\*: 45 minutes (indicates real usage)

- \*\*Transcriptions per User\*\*: Average 5 projects in first month

- \*\*Export Rate\*\*: 80% of transcriptions are exported (indicates completion)

### Quality Metrics

- \*\*Transcription Accuracy\*\*: 90%+ WER on benchmark dataset

- \*\*Crash Rate\*\*: <1% of sessions

- \*\*User-Reported Bugs\*\*: <20 per month at steady state

- \*\*User Satisfaction\*\*: 4.5/5 average rating

### Privacy Metrics

- \*\*Zero Data Leaks\*\*: No incidents of unintended data transmission

- \*\*User Trust\*\*: 90%+ of surveyed users trust privacy claims

---

## Compliance & Standards

### Accessibility

- \*\*WCAG 2.1 Level AA\*\*: Target compliance for UI

- \*\*Keyboard Navigation\*\*: 100% of features accessible

- \*\*Screen Reader Support\*\*: ARIA labels, semantic HTML

- \*\*High Contrast Mode\*\*: Support for OS high-contrast themes

### Data Privacy

- \*\*GDPR Compliance\*\*: No personal data collected (N/A offline app)

- \*\*HIPAA Considerations\*\*: Architecture supports HIPAA workflows (no guarantees, user responsibility)

- \*\*No Cookies/Tracking\*\*: Not applicable (desktop app)

### Security

- \*\*OWASP Top 10\*\*: Review for applicable vulnerabilities

- \*\*Dependency Scanning\*\*: Regular audits via Snyk or Dependabot

- \*\*Code Signing\*\*: Windows binaries signed with valid certificate

---

## Documentation Requirements

### User Documentation

- \*\*Quick Start Guide\*\*: 5-minute tutorial for first transcription

- \*\*User Manual\*\*: Comprehensive feature documentation

- \*\*FAQ\*\*: Common questions and troubleshooting

- \*\*Video Tutorials\*\*: For onboarding and advanced features

### Developer Documentation

- \*\*Architecture Guide\*\*: For contributors (if open-source)

- \*\*API Reference\*\*: Internal API documentation

- \*\*Plugin Development Guide\*\*: For future plugin system

---

## Internationalization (Future)

### Phase 1 (Post-1.0)

- UI localization framework setup

- English, Spanish, French

### Phase 2 (Post-1.1)

- Hindi, Mandarin, Arabic

- RTL text support in UI

---

## Related Documents

- \*\*[01\_PROJECT\_OVERVIEW.md](01\_PROJECT\_OVERVIEW.md)\*\*: Vision, goals, technology stack

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: Technical implementation architecture

- \*\*[12\_UI\_UX\_GUIDELINES.md](12\_UI\_UX\_GUIDELINES.md)\*\*: Design system and UX patterns

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: QA approach and test plans

- \*\*[18\_PROJECT\_ROADMAP.md](18\_PROJECT\_ROADMAP.md)\*\*: Timeline and milestones

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Product Owner\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*QA Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*UX Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial PRD creation |

---

\*\*End of Document 02: Product Requirements Document\*\*

# Document 3 of 20: System Architecture

---

# 03\_SYSTEM\_ARCHITECTURE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Architecture Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | CTO, Engineering Lead, Senior Engineers |

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)

2. [System Context](#system-context)

3. [High-Level Architecture](#high-level-architecture)

4. [Component Architecture](#component-architecture)

5. [Data Flow](#data-flow)

6. [Technology Stack Deep Dive](#technology-stack-deep-dive)

7. [Folder Structure](#folder-structure)

8. [Startup & Shutdown Sequences](#startup--shutdown-sequences)

9. [Architecture Decision Records (ADRs)](#architecture-decision-records-adrs)

10. [Deployment Architecture](#deployment-architecture)

11. [Cross-Cutting Concerns](#cross-cutting-concerns)

12. [Future Architecture Evolution](#future-architecture-evolution)

---

## Architecture Overview

### Architectural Style

The \*\*Offline Multilingual Audio Transcription & Proofing Suite\*\* follows a \*\*Layered Architecture\*\* with \*\*Clean Architecture\*\* principles, implemented as a \*\*Desktop Application with Embedded Backend\*\*.

\*\*Core Architectural Patterns:\*\*

- \*\*Layered Architecture\*\*: Clear separation between Presentation, Application, Domain, and Infrastructure layers

- \*\*Client-Server (Local)\*\*: React frontend communicates with FastAPI backend via HTTP over localhost

- \*\*Repository Pattern\*\*: Database access abstracted through repository interfaces

- \*\*Service Layer\*\*: Business logic encapsulated in service classes

- \*\*Event-Driven UI\*\*: React state management with async backend communication

- \*\*Plugin Architecture\*\* (Future): Extensible export and model systems

### Architecture Principles

1. \*\*Offline-First\*\*: No external network dependencies after installation

2. \*\*Single-Process Desktop App\*\*: Tauri manages both frontend and backend lifecycle

3. \*\*Separation of Concerns\*\*: UI, business logic, and data persistence are independent

4. \*\*Dependency Inversion\*\*: High-level modules don't depend on low-level modules

5. \*\*Fail-Safe Defaults\*\*: Graceful degradation, comprehensive error handling

6. \*\*Stateless Backend\*\*: Backend API is stateless; state managed in database and frontend

7. \*\*Type Safety\*\*: TypeScript on frontend, Python type hints on backend

8. \*\*Testability\*\*: Components designed for unit and integration testing

---

## System Context

### System Context Diagram

```mermaid

graph TB

User([User])

App[Offline Transcription Suite]

AudioFiles[(Audio Files<br/>Local Filesystem)]

WhisperModels[(Whisper Models<br/>Local Filesystem)]

Database[(SQLite Database<br/>Local Filesystem)]

ExportFiles[(Exported Documents<br/>Local Filesystem)]

User -->|Interacts via UI| App

App -->|Reads| AudioFiles

App -->|Loads| WhisperModels

App -->|Reads/Writes| Database

App -->|Writes| ExportFiles

style App fill:#4A90E2,stroke:#333,stroke-width:4px,color:#fff

style User fill:#50E3C2,stroke:#333,stroke-width:2px

```

### External Entities

| Entity | Description | Interface | Data Flow |

|--------|-------------|-----------|-----------|

| \*\*User\*\* | End user interacting with desktop application | Mouse, keyboard, display | Bidirectional |

| \*\*Audio Files\*\* | User's audio recordings on local filesystem | File system API | Read-only |

| \*\*Whisper Models\*\* | Pre-trained AI models stored locally | File system API | Read-only |

| \*\*SQLite Database\*\* | Project metadata, transcripts, settings | SQLAlchemy ORM | Read/Write |

| \*\*Exported Documents\*\* | DOCX files generated by application | File system API | Write-only |

\*\*No External Network Services\*\*: Zero dependencies on cloud APIs, internet services, or remote servers.

---

## High-Level Architecture

### Layered Architecture Diagram

```mermaid

graph TB

subgraph "Presentation Layer"

UI[React UI Components]

Router[React Router]

StateManagement[Zustand State Store]

end

subgraph "Application Layer"

TauriAPI[Tauri IPC Layer]

FastAPI[FastAPI REST Endpoints]

DTOs[Request/Response Models]

end

subgraph "Domain Layer"

TranscriptionService[Transcription Service]

AudioService[Audio Service]

EditorService[Editor Service]

ExportService[Export Service]

ProjectService[Project Service]

end

subgraph "Infrastructure Layer"

WhisperEngine[Whisper Engine<br/>faster-whisper]

AudioEngine[Audio Processing<br/>FFmpeg]

DatabaseRepo[Database Repository<br/>SQLAlchemy]

FileStorage[File Storage<br/>Filesystem]

ExportEngine[Export Engine<br/>python-docx]

end

UI --> Router

UI --> StateManagement

UI --> TauriAPI

TauriAPI --> FastAPI

FastAPI --> DTOs

DTOs --> TranscriptionService

DTOs --> AudioService

DTOs --> EditorService

DTOs --> ExportService

DTOs --> ProjectService

TranscriptionService --> WhisperEngine

TranscriptionService --> DatabaseRepo

AudioService --> AudioEngine

AudioService --> FileStorage

EditorService --> DatabaseRepo

ExportService --> ExportEngine

ExportService --> DatabaseRepo

ProjectService --> DatabaseRepo

ProjectService --> FileStorage

style UI fill:#E8F4F8,stroke:#333,stroke-width:2px

style FastAPI fill:#B8E6B8,stroke:#333,stroke-width:2px

style TranscriptionService fill:#FFE6CC,stroke:#333,stroke-width:2px

style WhisperEngine fill:#E6CCE6,stroke:#333,stroke-width:2px

```

### Layer Responsibilities

#### 1. Presentation Layer (React Frontend)

\*\*Responsibilities:\*\*

- Render UI components

- Handle user interactions

- Manage client-side state

- Communicate with backend via HTTP

- Display audio waveforms and playback controls

\*\*Technologies:\*\*

- React 18+

- TypeScript 5+

- Zustand (state management)

- React Router (navigation)

- WaveSurfer.js (waveform)

- CSS Modules + Tailwind

\*\*Key Components:\*\*

- Audio player

- Transcript editor

- Project library

- Settings panel

- Export wizard

---

#### 2. Application Layer (FastAPI Backend)

\*\*Responsibilities:\*\*

- Expose REST API endpoints

- Validate requests

- Coordinate service layer calls

- Handle errors and return appropriate responses

- Manage background tasks (transcription progress)

\*\*Technologies:\*\*

- FastAPI

- Pydantic (data validation)

- Uvicorn (ASGI server)

- Python 3.10+

\*\*Key Endpoints:\*\*

- `/api/projects` - Project CRUD

- `/api/transcribe` - Transcription management

- `/api/audio` - Audio operations

- `/api/editor` - Transcript editing

- `/api/export` - Export operations

- `/api/settings` - Configuration

---

#### 3. Domain Layer (Business Logic)

\*\*Responsibilities:\*\*

- Implement core business rules

- Orchestrate complex workflows

- Maintain domain entities

- Enforce data integrity

- Independent of UI and infrastructure

\*\*Key Services:\*\*

- \*\*TranscriptionService\*\*: Manages transcription lifecycle, model selection, progress tracking

- \*\*AudioService\*\*: Audio file validation, metadata extraction, format conversion

- \*\*EditorService\*\*: Transcript manipulation, undo/redo, timestamp management

- \*\*ExportService\*\*: Document generation, formatting, font embedding

- \*\*ProjectService\*\*: Project lifecycle, auto-save, crash recovery

---

#### 4. Infrastructure Layer (Technical Implementation)

\*\*Responsibilities:\*\*

- Database access

- File system operations

- External library integration (Whisper, FFmpeg, python-docx)

- Logging and monitoring

\*\*Key Components:\*\*

- \*\*WhisperEngine\*\*: Wrapper around faster-whisper, model loading, inference

- \*\*AudioEngine\*\*: FFmpeg integration, audio processing

- \*\*DatabaseRepository\*\*: SQLAlchemy ORM, query optimization

- \*\*FileStorage\*\*: Filesystem abstraction, file management

- \*\*ExportEngine\*\*: DOCX generation, Unicode handling

---

## Component Architecture

### Frontend Component Hierarchy

```mermaid

graph TB

App[App Component]

App --> AppRouter[App Router]

App --> GlobalState[Global State Provider]

AppRouter --> HomePage[Home Page]

AppRouter --> ProjectPage[Project Page]

AppRouter --> SettingsPage[Settings Page]

ProjectPage --> AudioPlayer[Audio Player Component]

ProjectPage --> TranscriptEditor[Transcript Editor Component]

ProjectPage --> Toolbar[Toolbar Component]

AudioPlayer --> WaveformView[Waveform View]

AudioPlayer --> PlaybackControls[Playback Controls]

AudioPlayer --> Timeline[Timeline Component]

TranscriptEditor --> EditorCanvas[Editor Canvas]

TranscriptEditor --> WordHighlighter[Word Highlighter]

TranscriptEditor --> ContextMenu[Context Menu]

Toolbar --> ImportButton[Import Button]

Toolbar --> TranscribeButton[Transcribe Button]

Toolbar --> ExportButton[Export Button]

Toolbar --> SettingsButton[Settings Button]

HomePage --> ProjectList[Project List]

HomePage --> CreateProject[Create Project Button]

SettingsPage --> GeneralSettings[General Settings]

SettingsPage --> ModelManager[Model Manager]

SettingsPage --> PerformanceSettings[Performance Settings]

style App fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff

style ProjectPage fill:#50E3C2,stroke:#333,stroke-width:2px

style AudioPlayer fill:#FFE6CC,stroke:#333,stroke-width:2px

style TranscriptEditor fill:#E6CCE6,stroke:#333,stroke-width:2px

```

### Backend Service Architecture

```mermaid

graph LR

subgraph "API Layer"

ProjectAPI[Project API]

TranscribeAPI[Transcribe API]

AudioAPI[Audio API]

EditorAPI[Editor API]

ExportAPI[Export API]

end

subgraph "Service Layer"

ProjectService[Project Service]

TranscriptionService[Transcription Service]

AudioService[Audio Service]

EditorService[Editor Service]

ExportService[Export Service]

end

subgraph "Repository Layer"

ProjectRepo[Project Repository]

TranscriptRepo[Transcript Repository]

SettingsRepo[Settings Repository]

end

subgraph "Engine Layer"

WhisperEngine[Whisper Engine]

AudioEngine[Audio Engine]

ExportEngine[Export Engine]

end

ProjectAPI --> ProjectService

TranscribeAPI --> TranscriptionService

AudioAPI --> AudioService

EditorAPI --> EditorService

ExportAPI --> ExportService

ProjectService --> ProjectRepo

TranscriptionService --> WhisperEngine

TranscriptionService --> TranscriptRepo

AudioService --> AudioEngine

EditorService --> TranscriptRepo

ExportService --> ExportEngine

ExportService --> TranscriptRepo

style ProjectAPI fill:#B8E6B8,stroke:#333,stroke-width:2px

style ProjectService fill:#FFE6CC,stroke:#333,stroke-width:2px

style ProjectRepo fill:#E6CCE6,stroke:#333,stroke-width:2px

style WhisperEngine fill:#FFB3BA,stroke:#333,stroke-width:2px

```

---

## Data Flow

### Transcription Workflow (Sequence Diagram)

```mermaid

sequenceDiagram

actor User

participant UI as React UI

participant Tauri as Tauri Shell

participant API as FastAPI

participant Service as Transcription Service

participant Whisper as Whisper Engine

participant DB as SQLite Database

User->>UI: Click "Transcribe"

UI->>UI: Show model selection dialog

User->>UI: Select model (e.g., medium)

UI->>Tauri: IPC: Start transcription

Tauri->>API: POST /api/transcribe

API->>Service: start\_transcription(project\_id, model)

Service->>DB: Update project status: "transcribing"

Service->>Whisper: Load model (medium)

Whisper-->>Service: Model loaded

Service->>Whisper: Transcribe audio file

loop Progress Updates

Whisper-->>Service: Progress: 25%

Service->>DB: Update progress

Service-->>API: WebSocket/SSE: Progress event

API-->>Tauri: Progress update

Tauri-->>UI: Update progress bar

end

Whisper-->>Service: Transcription complete

Service->>DB: Save transcript with timestamps

Service->>DB: Update project status: "completed"

Service-->>API: Return success

API-->>Tauri: 200 OK

Tauri-->>UI: Transcription complete

UI->>UI: Navigate to editor view

```

### Audio Playback Synchronization (Sequence Diagram)

```mermaid

sequenceDiagram

actor User

participant UI as React UI

participant AudioPlayer as Audio Player Component

participant Editor as Transcript Editor

participant WebAudio as Web Audio API

User->>Editor: Click word in transcript

Editor->>Editor: Get word timestamp (e.g., 45.2s)

Editor->>AudioPlayer: seekTo(45.2)

AudioPlayer->>WebAudio: Set currentTime = 45.2

AudioPlayer->>WebAudio: Play audio

loop Playback

WebAudio-->>AudioPlayer: timeupdate event

AudioPlayer->>Editor: updateCurrentTime(currentTime)

Editor->>Editor: Highlight current word

Editor->>UI: Update visual cursor

end

User->>AudioPlayer: Click pause

AudioPlayer->>WebAudio: Pause playback

WebAudio-->>AudioPlayer: Playback stopped

```

### Export Workflow (Sequence Diagram)

```mermaid

sequenceDiagram

actor User

participant UI as React UI

participant API as FastAPI

participant ExportService as Export Service

participant ExportEngine as Export Engine

participant DB as SQLite Database

participant FileSystem as File System

User->>UI: Click "Export to DOCX"

UI->>UI: Show export dialog

User->>UI: Select options (timestamps: yes, font embedding: no)

User->>UI: Choose save location

UI->>API: POST /api/export {format: "docx", options: {...}}

API->>ExportService: export\_transcript(project\_id, options)

ExportService->>DB: Fetch transcript data

DB-->>ExportService: Transcript with metadata

ExportService->>ExportEngine: generate\_docx(transcript, options)

ExportEngine->>ExportEngine: Create DOCX structure

ExportEngine->>ExportEngine: Add paragraphs with Unicode text

ExportEngine->>ExportEngine: Add timestamps if enabled

ExportEngine->>ExportEngine: Apply formatting

ExportEngine-->>ExportService: DOCX bytes

ExportService->>FileSystem: Write DOCX to user path

FileSystem-->>ExportService: Write successful

ExportService-->>API: Export complete

API-->>UI: 200 OK {file\_path: "/path/to/export.docx"}

UI->>User: Show success notification

UI->>UI: Offer "Open File" button

```

---

## Technology Stack Deep Dive

### Frontend Stack

#### React + TypeScript

\*\*Choice Rationale:\*\*

- \*\*React\*\*: Component-based, mature ecosystem, excellent for desktop apps via Tauri

- \*\*TypeScript\*\*: Type safety reduces bugs, better IDE support, AI-friendly codebase

\*\*Architecture Pattern:\*\*

- Functional components with hooks

- Custom hooks for shared logic (useAudioPlayer, useTranscript)

- Context API for global state (theme, settings)

- Zustand for complex state (project data, editor state)

\*\*Key Libraries:\*\*

| Library | Purpose | Version |

|---------|---------|---------|

| `react` | UI framework | 18.x |

| `react-dom` | DOM rendering | 18.x |

| `react-router-dom` | Client-side routing | 6.x |

| `zustand` | State management | 4.x |

| `wavesurfer.js` | Waveform visualization | 7.x |

| `howler` | Audio playback (alternative to native) | 2.x |

| `@tanstack/react-query` | Async state management | 5.x |

| `axios` | HTTP client | 1.x |

---

#### Tauri (Desktop Shell)

\*\*Choice Rationale:\*\*

- Lightweight (Rust-based, uses OS webview)

- Secure (no Node.js runtime on frontend)

- Cross-platform foundation (Windows, macOS, Linux)

- IPC abstraction for frontend-backend communication

\*\*Tauri Configuration:\*\*

```json

{

"build": {

"beforeDevCommand": "npm run dev",

"beforeBuildCommand": "npm run build",

"devPath": "http://localhost:5173",

"distDir": "../dist"

},

"package": {

"productName": "Transcription Suite",

"version": "1.0.0"

},

"tauri": {

"bundle": {

"active": true,

"targets": ["msi", "nsis"],

"identifier": "com.transcriptionsuite.app",

"icon": [

"icons/32x32.png",

"icons/128x128.png",

"icons/icon.ico"

]

},

"allowlist": {

"all": false,

"shell": {

"open": true

},

"dialog": {

"open": true,

"save": true

},

"fs": {

"scope": ["$APPDATA/\*\*", "$AUDIO/\*\*"]

}

},

"windows": [

{

"title": "Offline Transcription Suite",

"width": 1280,

"height": 720,

"minWidth": 1024,

"minHeight": 600,

"resizable": true,

"fullscreen": false

}

],

"security": {

"csp": "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"

}

}

}

```

\*\*Tauri Commands (Rust):\*\*

```rust

// Example: Spawn FastAPI backend on startup

#[tauri::command]

fn start\_backend() -> Result<String, String> {

// Spawn Python backend process

// Bind to localhost:8000

// Return status

}

#[tauri::command]

async fn open\_file\_dialog() -> Result<String, String> {

// Native file picker

}

```

---

### Backend Stack

#### FastAPI (Python 3.10+)

\*\*Choice Rationale:\*\*

- Modern async framework

- Automatic OpenAPI documentation

- Type hints with Pydantic validation

- Excellent performance for local IPC

\*\*Project Structure:\*\*

```

backend/

├── main.py # FastAPI app entry point

├── config.py # Configuration management

├── api/

│ ├── \_\_init\_\_.py

│ ├── dependencies.py # Dependency injection

│ ├── projects.py # Project endpoints

│ ├── transcribe.py # Transcription endpoints

│ ├── audio.py # Audio endpoints

│ ├── editor.py # Editor endpoints

│ └── export.py # Export endpoints

├── services/

│ ├── \_\_init\_\_.py

│ ├── transcription\_service.py

│ ├── audio\_service.py

│ ├── editor\_service.py

│ ├── export\_service.py

│ └── project\_service.py

├── repositories/

│ ├── \_\_init\_\_.py

│ ├── project\_repository.py

│ ├── transcript\_repository.py

│ └── settings\_repository.py

├── engines/

│ ├── \_\_init\_\_.py

│ ├── whisper\_engine.py

│ ├── audio\_engine.py

│ └── export\_engine.py

├── models/

│ ├── \_\_init\_\_.py

│ ├── project.py # SQLAlchemy models

│ ├── transcript.py

│ └── settings.py

├── schemas/

│ ├── \_\_init\_\_.py

│ ├── project\_schema.py # Pydantic schemas

│ ├── transcript\_schema.py

│ └── export\_schema.py

└── utils/

├── \_\_init\_\_.py

├── logger.py

├── validators.py

└── exceptions.py

```

\*\*FastAPI App Initialization:\*\*

```python

# backend/main.py

from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from api import projects, transcribe, audio, editor, export

from config import settings

from utils.logger import setup\_logging

app = FastAPI(

title="Transcription Suite API",

version="1.0.0",

docs\_url="/api/docs" if settings.DEBUG else None,

redoc\_url=None

)

# CORS: Only allow localhost frontend

app.add\_middleware(

CORSMiddleware,

allow\_origins=["http://localhost:5173", "tauri://localhost"],

allow\_credentials=True,

allow\_methods=["\*"],

allow\_headers=["\*"],

)

# Include routers

app.include\_router(projects.router, prefix="/api/projects", tags=["projects"])

app.include\_router(transcribe.router, prefix="/api/transcribe", tags=["transcribe"])

app.include\_router(audio.router, prefix="/api/audio", tags=["audio"])

app.include\_router(editor.router, prefix="/api/editor", tags=["editor"])

app.include\_router(export.router, prefix="/api/export", tags=["export"])

@app.on\_event("startup")

async def startup\_event():

setup\_logging()

# Initialize database

# Load default settings

@app.on\_event("shutdown")

async def shutdown\_event():

# Cleanup resources

pass

```

---

#### faster-whisper (Transcription Engine)

\*\*Choice Rationale:\*\*

- Optimized Whisper implementation (CTranslate2 backend)

- 4x faster than OpenAI Whisper

- Lower memory usage

- CPU and GPU support

\*\*Integration:\*\*

```python

# backend/engines/whisper\_engine.py

from faster\_whisper import WhisperModel

from typing import Generator, Dict, Any

class WhisperEngine:

def \_\_init\_\_(self, model\_size: str = "base", device: str = "auto"):

self.model\_size = model\_size

self.device = device

self.model = None

def load\_model(self):

"""Load Whisper model from local storage"""

model\_path = f"models/whisper-{self.model\_size}"

self.model = WhisperModel(

model\_path,

device=self.device,

compute\_type="float16" if self.device == "cuda" else "int8"

)

def transcribe(

self,

audio\_path: str,

language: str = None,

task: str = "transcribe"

) -> Generator[Dict[str, Any], None, None]:

"""

Transcribe audio file, yielding progress updates

Yields:

{

"type": "progress" | "segment" | "complete",

"data": {...}

}

"""

if not self.model:

self.load\_model()

segments, info = self.model.transcribe(

audio\_path,

language=language,

task=task,

word\_timestamps=True,

vad\_filter=True,

vad\_parameters=dict(min\_silence\_duration\_ms=500)

)

# Yield detected language

yield {

"type": "info",

"data": {

"language": info.language,

"language\_probability": info.language\_probability,

"duration": info.duration

}

}

# Process segments

for segment in segments:

yield {

"type": "segment",

"data": {

"id": segment.id,

"start": segment.start,

"end": segment.end,

"text": segment.text,

"words": [

{

"word": word.word,

"start": word.start,

"end": word.end,

"probability": word.probability

}

for word in segment.words

] if segment.words else []

}

}

yield {"type": "complete", "data": {}}

```

---

#### SQLite (Database)

\*\*Choice Rationale:\*\*

- Serverless, file-based

- ACID compliant

- Cross-platform

- No network exposure

- Excellent for single-user desktop apps

\*\*Schema Design\*\* (see [04\_DATABASE\_DESIGN.md](04\_DATABASE\_DESIGN.md) for full schema)

\*\*SQLAlchemy Models:\*\*

```python

# backend/models/project.py

from sqlalchemy import Column, Integer, String, DateTime, Float, Text, Enum

from sqlalchemy.orm import relationship

from datetime import datetime

import enum

class TranscriptionStatus(enum.Enum):

PENDING = "pending"

TRANSCRIBING = "transcribing"

COMPLETED = "completed"

FAILED = "failed"

class Project(Base):

\_\_tablename\_\_ = "projects"

id = Column(Integer, primary\_key=True, index=True)

name = Column(String(255), nullable=False)

audio\_path = Column(String(512), nullable=False)

audio\_duration = Column(Float, nullable=True)

status = Column(Enum(TranscriptionStatus), default=TranscriptionStatus.PENDING)

model\_used = Column(String(50), nullable=True)

language = Column(String(10), nullable=True)

created\_at = Column(DateTime, default=datetime.utcnow)

updated\_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Relationships

transcript = relationship("Transcript", back\_populates="project", uselist=False)

settings = relationship("ProjectSettings", back\_populates="project", uselist=False)

```

---

#### python-docx (Export Engine)

\*\*Choice Rationale:\*\*

- Pure Python, no external dependencies

- Full OOXML support

- Unicode-safe

- Programmatic document generation

\*\*Export Implementation:\*\*

```python

# backend/engines/export\_engine.py

from docx import Document

from docx.shared import Pt, Inches, RGBColor

from docx.enum.text import WD\_ALIGN\_PARAGRAPH

from typing import List, Dict, Any

class ExportEngine:

def \_\_init\_\_(self):

self.document = None

def generate\_docx(

self,

transcript\_data: List[Dict[str, Any]],

options: Dict[str, Any]

) -> bytes:

"""

Generate DOCX document from transcript

Args:

transcript\_data: List of segments with text and timestamps

options: Export options (include\_timestamps, font\_embedding, etc.)

Returns:

DOCX file as bytes

"""

self.document = Document()

# Set document properties

self.\_set\_document\_properties(options.get("metadata", {}))

# Add title

if options.get("include\_title", True):

self.\_add\_title(options.get("project\_name", "Transcript"))

# Add transcript content

for segment in transcript\_data:

self.\_add\_segment(segment, options)

# Save to bytes

from io import BytesIO

buffer = BytesIO()

self.document.save(buffer)

buffer.seek(0)

return buffer.read()

def \_add\_segment(self, segment: Dict[str, Any], options: Dict[str, Any]):

"""Add a transcript segment to document"""

paragraph = self.document.add\_paragraph()

# Add timestamp if enabled

if options.get("include\_timestamps", False):

timestamp\_run = paragraph.add\_run(f"[{segment['start']:.2f}s] ")

timestamp\_run.font.size = Pt(9)

timestamp\_run.font.color.rgb = RGBColor(128, 128, 128)

# Add text

text\_run = paragraph.add\_run(segment["text"])

text\_run.font.size = Pt(options.get("font\_size", 12))

text\_run.font.name = options.get("font\_family", "Arial")

# Add spacing

paragraph.paragraph\_format.space\_after = Pt(6)

```

---

## Folder Structure

### Complete Project Structure

```

transcription-suite/

├── README.md

├── LICENSE

├── .gitignore

├── .env.example

│

├── docs/ # All engineering documentation

│ ├── 01\_PROJECT\_OVERVIEW.md

│ ├── 02\_PRODUCT\_REQUIREMENTS\_DOCUMENT.md

│ ├── 03\_SYSTEM\_ARCHITECTURE.md

│ ├── ... (all 20 documents)

│ └── diagrams/

│ ├── architecture.png

│ └── workflows.png

│

├── frontend/ # React + TypeScript + Tauri

│ ├── public/

│ │ ├── index.html

│ │ └── assets/

│ ├── src/

│ │ ├── main.tsx # Entry point

│ │ ├── App.tsx # Root component

│ │ ├── components/

│ │ │ ├── AudioPlayer/

│ │ │ │ ├── AudioPlayer.tsx

│ │ │ │ ├── Waveform.tsx

│ │ │ │ ├── PlaybackControls.tsx

│ │ │ │ └── index.ts

│ │ │ ├── TranscriptEditor/

│ │ │ │ ├── TranscriptEditor.tsx

│ │ │ │ ├── WordHighlighter.tsx

│ │ │ │ ├── EditorToolbar.tsx

│ │ │ │ └── index.ts

│ │ │ ├── ProjectLibrary/

│ │ │ ├── Settings/

│ │ │ ├── Dialogs/

│ │ │ └── Common/

│ │ │ ├── Button.tsx

│ │ │ ├── Input.tsx

│ │ │ ├── Modal.tsx

│ │ │ └── index.ts

│ │ ├── pages/

│ │ │ ├── HomePage.tsx

│ │ │ ├── ProjectPage.tsx

│ │ │ └── SettingsPage.tsx

│ │ ├── hooks/

│ │ │ ├── useAudioPlayer.ts

│ │ │ ├── useTranscript.ts

│ │ │ ├── useProject.ts

│ │ │ └── useKeyboardShortcuts.ts

│ │ ├── store/

│ │ │ ├── projectStore.ts

│ │ │ ├── editorStore.ts

│ │ │ ├── settingsStore.ts

│ │ │ └── index.ts

│ │ ├── services/

│ │ │ ├── api.ts # Axios instance

│ │ │ ├── projectService.ts

│ │ │ ├── transcriptionService.ts

│ │ │ └── exportService.ts

│ │ ├── types/

│ │ │ ├── project.ts

│ │ │ ├── transcript.ts

│ │ │ └── api.ts

│ │ ├── utils/

│ │ │ ├── formatTime.ts

│ │ │ ├── validators.ts

│ │ │ └── constants.ts

│ │ └── styles/

│ │ ├── globals.css

│ │ └── themes.css

│ ├── src-tauri/ # Tauri Rust code

│ │ ├── Cargo.toml

│ │ ├── tauri.conf.json

│ │ ├── build.rs

│ │ ├── src/

│ │ │ ├── main.rs

│ │ │ ├── commands.rs # Tauri commands

│ │ │ └── backend\_manager.rs # FastAPI lifecycle

│ │ └── icons/

│ ├── package.json

│ ├── tsconfig.json

│ ├── vite.config.ts

│ └── tailwind.config.js

│

├── backend/ # FastAPI + Python

│ ├── main.py

│ ├── config.py

│ ├── requirements.txt

│ ├── api/

│ │ ├── \_\_init\_\_.py

│ │ ├── dependencies.py

│ │ ├── projects.py

│ │ ├── transcribe.py

│ │ ├── audio.py

│ │ ├── editor.py

│ │ └── export.py

│ ├── services/

│ │ ├── \_\_init\_\_.py

│ │ ├── transcription\_service.py

│ │ ├── audio\_service.py

│ │ ├── editor\_service.py

│ │ ├── export\_service.py

│ │ └── project\_service.py

│ ├── repositories/

│ │ ├── \_\_init\_\_.py

│ │ ├── base\_repository.py

│ │ ├── project\_repository.py

│ │ ├── transcript\_repository.py

│ │ └── settings\_repository.py

│ ├── engines/

│ │ ├── \_\_init\_\_.py

│ │ ├── whisper\_engine.py

│ │ ├── audio\_engine.py

│ │ └── export\_engine.py

│ ├── models/

│ │ ├── \_\_init\_\_.py

│ │ ├── base.py

│ │ ├── project.py

│ │ ├── transcript.py

│ │ ├── word.py

│ │ └── settings.py

│ ├── schemas/

│ │ ├── \_\_init\_\_.py

│ │ ├── project\_schema.py

│ │ ├── transcript\_schema.py

│ │ ├── audio\_schema.py

│ │ └── export\_schema.py

│ ├── utils/

│ │ ├── \_\_init\_\_.py

│ │ ├── logger.py

│ │ ├── validators.py

│ │ ├── exceptions.py

│ │ └── file\_utils.py

│ ├── migrations/ # Alembic migrations

│ │ ├── alembic.ini

│ │ ├── env.py

│ │ └── versions/

│ └── tests/

│ ├── \_\_init\_\_.py

│ ├── conftest.py

│ ├── test\_services/

│ ├── test\_repositories/

│ └── test\_engines/

│

├── models/ # Whisper models (downloaded)

│ ├── whisper-tiny/

│ ├── whisper-base/

│ ├── whisper-small/

│ ├── whisper-medium/

│ └── whisper-large/

│

├── scripts/ # Build and deployment scripts

│ ├── setup.sh

│ ├── build.sh

│ ├── package.sh

│ ├── download\_models.py

│ └── test\_offline.sh

│

├── tests/ # Integration and E2E tests

│ ├── integration/

│ │ ├── test\_transcription\_workflow.py

│ │ └── test\_export\_workflow.py

│ └── e2e/

│ ├── test\_user\_journeys.spec.ts

│ └── fixtures/

│

└── installer/ # Windows installer configuration

├── nsis\_config.nsi

├── wix\_config.wxs

└── assets/

├── icon.ico

├── banner.bmp

└── license.rtf

```

---

## Startup & Shutdown Sequences

### Application Startup Sequence

```mermaid

sequenceDiagram

actor User

participant OS as Operating System

participant Tauri as Tauri Process

participant Backend as FastAPI Backend

participant DB as SQLite Database

participant UI as React UI

User->>OS: Launch application

OS->>Tauri: Start Tauri process

Tauri->>Tauri: Initialize Rust runtime

Tauri->>Backend: Spawn Python backend (subprocess)

Backend->>Backend: Initialize FastAPI app

Backend->>DB: Connect to database

DB-->>Backend: Connection established

Backend->>Backend: Run migrations (if needed)

Backend->>Backend: Load default settings

Backend->>Backend: Verify models directory

Backend-->>Tauri: Backend ready (localhost:8000)

Tauri->>UI: Load React app (webview)

UI->>UI: Initialize React components

UI->>UI: Setup state management

UI->>Backend: GET /api/health

Backend-->>UI: 200 OK {"status": "ready"}

UI->>Backend: GET /api/settings

Backend->>DB: Fetch user settings

DB-->>Backend: Settings data

Backend-->>UI: Settings response

UI->>UI: Apply settings (theme, defaults)

UI->>Backend: GET /api/projects

Backend->>DB: Fetch project list

DB-->>Backend: Projects data

Backend-->>UI: Projects response

UI-->>User: Display home page with project library

```

### Application Shutdown Sequence

```mermaid

sequenceDiagram

actor User

participant UI as React UI

participant Tauri as Tauri Process

participant Backend as FastAPI Backend

participant DB as SQLite Database

User->>UI: Click close window

UI->>UI: Check for unsaved changes

alt Has unsaved changes

UI->>User: Confirm: "Save changes before closing?"

User->>UI: Confirm save

UI->>Backend: POST /api/editor/save

Backend->>DB: Save transcript

DB-->>Backend: Save successful

Backend-->>UI: 200 OK

end

UI->>Tauri: Window close event

Tauri->>Backend: POST /api/shutdown

Backend->>Backend: Cancel ongoing transcriptions

Backend->>DB: Flush pending writes

DB-->>Backend: Flush complete

Backend->>DB: Close database connections

Backend-->>Tauri: Shutdown complete

Tauri->>Backend: Terminate Python process

Tauri->>Tauri: Cleanup Rust resources

Tauri->>OS: Exit application

```

---

## Architecture Decision Records (ADRs)

### ADR-001: Use FastAPI Instead of Flask

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Architecture Team

\*\*Context:\*\*

Need to choose Python web framework for backend API. Options considered:

- Flask

- FastAPI

- Django

\*\*Decision:\*\*

Use \*\*FastAPI\*\* for backend API.

\*\*Rationale:\*\*

1. \*\*Async Support\*\*: Native async/await for concurrent transcription tasks

2. \*\*Type Safety\*\*: Pydantic integration provides runtime validation and documentation

3. \*\*Performance\*\*: Faster than Flask, suitable for local IPC

4. \*\*Auto-Documentation\*\*: OpenAPI/Swagger docs auto-generated (useful for development)

5. \*\*Modern\*\*: Type hints, Python 3.10+ features

\*\*Consequences:\*\*

- Positive: Better performance, type safety, modern patterns

- Negative: Smaller ecosystem than Flask, team learning curve (mitigated by good documentation)

- Neutral: Async paradigm may complicate some simple operations

---

### ADR-002: Use Tauri Instead of Electron

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Architecture Team

\*\*Context:\*\*

Need desktop shell for React frontend. Options:

- Electron

- Tauri

- NW.js

\*\*Decision:\*\*

Use \*\*Tauri\*\* for desktop application shell.

\*\*Rationale:\*\*

1. \*\*Size\*\*: Much smaller bundle size (~10MB vs 100MB+ for Electron)

2. \*\*Performance\*\*: Uses OS webview, less memory usage

3. \*\*Security\*\*: Rust-based, no Node.js on frontend, smaller attack surface

4. \*\*Modern\*\*: Active development, growing ecosystem

5. \*\*Cross-Platform\*\*: Windows, macOS, Linux support

\*\*Consequences:\*\*

- Positive: Smaller installer, better performance, more secure

- Negative: Smaller community, fewer resources than Electron

- Risk: Webview differences across OS (mitigated by focusing on Windows first)

---

### ADR-003: Use SQLite Instead of PostgreSQL

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Architecture Team

\*\*Context:\*\*

Need database for storing projects, transcripts, settings. Options:

- SQLite

- PostgreSQL

- JSON files

\*\*Decision:\*\*

Use \*\*SQLite\*\* for local database.

\*\*Rationale:\*\*

1. \*\*Serverless\*\*: No separate database process, file-based

2. \*\*Offline-First\*\*: Perfect for offline-only application

3. \*\*Portability\*\*: Single file, easy backup and migration

4. \*\*Sufficient\*\*: Adequate performance for single-user desktop app

5. \*\*ACID\*\*: Full transactional support despite being file-based

\*\*Consequences:\*\*

- Positive: Simple deployment, no network exposure, easy backup

- Negative: Not suitable for concurrent multi-user (not a requirement)

- Limitation: Limited to ~1TB database size (far beyond our needs)

---

### ADR-004: Use faster-whisper Instead of OpenAI Whisper

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Architecture Team

\*\*Context:\*\*

Need transcription engine. Options:

- OpenAI Whisper (official)

- faster-whisper (CTranslate2 backend)

- whisper.cpp (C++ port)

\*\*Decision:\*\*

Use \*\*faster-whisper\*\* as primary transcription engine.

\*\*Rationale:\*\*

1. \*\*Performance\*\*: 4x faster than official Whisper

2. \*\*Memory Efficiency\*\*: Lower VRAM usage, int8 quantization

3. \*\*Compatibility\*\*: Same models, same API surface

4. \*\*Python Integration\*\*: Pure Python, easy integration with FastAPI

5. \*\*Active Development\*\*: Well-maintained, regular updates

\*\*Consequences:\*\*

- Positive: Better performance, lower resource usage

- Positive: Easier Python integration than whisper.cpp

- Negative: Slight dependency on third-party (CTranslate2)

- Mitigation: CTranslate2 is widely used, stable

---

### ADR-005: Use Zustand Instead of Redux for State Management

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Frontend Team

\*\*Context:\*\*

Need state management for React frontend. Options:

- Redux Toolkit

- Zustand

- Jotai

- React Context only

\*\*Decision:\*\*

Use \*\*Zustand\*\* for complex state, React Context for simple global state.

\*\*Rationale:\*\*

1. \*\*Simplicity\*\*: Less boilerplate than Redux

2. \*\*TypeScript Support\*\*: Excellent type inference

3. \*\*Performance\*\*: Optimized re-renders

4. \*\*Size\*\*: Tiny bundle size (~1KB)

5. \*\*Sufficient\*\*: Adequate for single-user app state complexity

\*\*Consequences:\*\*

- Positive: Faster development, less code, easier maintenance

- Negative: Smaller ecosystem than Redux (acceptable for our use case)

- Decision: Use React Context for theme, settings; Zustand for project/editor state

---

### ADR-006: Backend as Subprocess vs. Sidecar Binary

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Architecture Team

\*\*Context:\*\*

How should Tauri manage the Python backend? Options:

1. Spawn as subprocess (Python interpreter + scripts)

2. PyInstaller sidecar binary

3. Embedded Python interpreter

\*\*Decision:\*\*

\*\*Spawn FastAPI as subprocess\*\* using bundled Python runtime.

\*\*Rationale:\*\*

1. \*\*Development Simplicity\*\*: Easier development workflow (no recompilation)

2. \*\*Debugging\*\*: Can run backend independently for testing

3. \*\*Flexibility\*\*: Can update backend without rebuilding Tauri

4. \*\*Packaging\*\*: PyInstaller bundles backend into single executable, Tauri spawns it

\*\*Implementation:\*\*

- Development: Tauri spawns `python backend/main.py`

- Production: Tauri spawns `backend.exe` (PyInstaller bundle)

\*\*Consequences:\*\*

- Positive: Clean separation, easier development

- Negative: Slightly larger installer (Python runtime included)

- Mitigation: PyInstaller with `--onefile` and `--exclude` for size optimization

---

### ADR-007: REST API Over WebSockets for Backend Communication

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Architecture Team

\*\*Context:\*\*

How should frontend communicate with backend? Options:

- REST API (HTTP)

- WebSockets

- gRPC

- Tauri IPC commands (Rust to Python bridge)

\*\*Decision:\*\*

Use \*\*REST API (HTTP)\*\* for primary communication, \*\*Server-Sent Events (SSE)\*\* for progress updates.

\*\*Rationale:\*\*

1. \*\*Simplicity\*\*: RESTful patterns are well-understood

2. \*\*Stateless\*\*: Backend remains stateless, easier to reason about

3. \*\*Tooling\*\*: Excellent debugging tools (browser DevTools, Postman)

4. \*\*FastAPI Strength\*\*: FastAPI excels at REST APIs

5. \*\*SSE for Streaming\*\*: Server-Sent Events for transcription progress (simpler than WebSockets)

\*\*Implementation:\*\*

- CRUD operations: REST (GET, POST, PUT, DELETE)

- Long-running tasks: POST to start, GET for status, SSE for progress

- Real-time updates: SSE endpoint `/api/transcribe/progress/{project\_id}`

\*\*Consequences:\*\*

- Positive: Simple, stateless, debuggable

- Negative: SSE is one-way (sufficient for our use case)

- Alternative: Could add WebSockets later if bidirectional needed

---

### ADR-008: Word-Level Timestamps vs. Sentence-Level

\*\*Status:\*\* Accepted

\*\*Date:\*\* 2025-XX-XX

\*\*Deciders:\*\* Product Team

\*\*Context:\*\*

What granularity of timestamps should we store? Options:

- Sentence-level only

- Word-level

- Phoneme-level

\*\*Decision:\*\*

Store \*\*word-level timestamps\*\* as primary data.

\*\*Rationale:\*\*

1. \*\*Precision\*\*: Enables click-to-play on individual words

2. \*\*Editing Flexibility\*\*: Users can split/merge sentences without losing timestamp accuracy

3. \*\*Whisper Support\*\*: Whisper provides word-level timestamps natively

4. \*\*Future Features\*\*: Enables advanced features (alignment visualization, karaoke-style highlighting)

\*\*Data Model:\*\*

- Each word stored with `start\_time`, `end\_time`, `confidence`

- Sentences derived from word groupings (can be recomputed)

\*\*Consequences:\*\*

- Positive: Maximum flexibility, better UX

- Negative: Larger database (acceptable for local SQLite)

- Performance: Need efficient word-level queries (mitigated with indexes)

---

## Deployment Architecture

### Development Environment

```mermaid

graph LR

subgraph "Developer Machine"

Git[Git Repository]

VSCode[VS Code / IDE]

subgraph "Frontend Dev"

Vite[Vite Dev Server<br/>:5173]

React[React Hot Reload]

end

subgraph "Backend Dev"

Uvicorn[Uvicorn Dev Server<br/>:8000]

FastAPI[FastAPI with reload]

end

subgraph "Local Data"

SQLiteDB[(SQLite DB<br/>dev.db)]

AudioFiles[Test Audio Files]

Models[Whisper Models]

end

VSCode --> Git

VSCode --> Vite

VSCode --> Uvicorn

Vite --> React

Uvicorn --> FastAPI

FastAPI --> SQLiteDB

FastAPI --> AudioFiles

FastAPI --> Models

end

```

\*\*Development Stack:\*\*

- Frontend: `npm run dev` (Vite dev server)

- Backend: `uvicorn main:app --reload`

- Database: `dev.db` in `backend/data/`

- Models: Downloaded to `models/` directory

---

### Production Build

```mermaid

graph TB

subgraph "Build Process"

Source[Source Code]

Source --> FrontendBuild[Frontend Build<br/>npm run build]

Source --> BackendBuild[Backend Build<br/>PyInstaller]

FrontendBuild --> TauriBuild[Tauri Build<br/>Rust + Webview]

BackendBuild --> BackendExe[backend.exe]

TauriBuild --> Installer[NSIS Installer]

BackendExe --> Installer

Models[Whisper Models<br/>base model bundled] --> Installer

Installer --> MSI[TranscriptionSuite-1.0.0-setup.exe]

end

subgraph "User Machine (Post-Install)"

InstallDir[C:\Program Files\TranscriptionSuite\]

AppData[C:\Users\{user}\AppData\Local\TranscriptionSuite\]

MSI --> InstallDir

InstallDir --> TauriApp[TranscriptionSuite.exe]

InstallDir --> BackendBundle[backend\backend.exe]

InstallDir --> ModelsDir[models\whisper-base\]

TauriApp --> AppData

AppData --> UserDB[(user.db)]

AppData --> UserProjects[projects\]

AppData --> UserSettings[settings.json]

end

```

\*\*Production Structure:\*\*

```

C:\Program Files\TranscriptionSuite\

├── TranscriptionSuite.exe # Tauri app

├── backend\

│ └── backend.exe # PyInstaller bundle (includes Python runtime)

├── models\

│ └── whisper-base\ # Base model bundled

│ ├── model.bin

│ └── config.json

├── resources\

│ ├── icon.ico

│ └── LICENSE.txt

└── uninstall.exe

C:\Users\{user}\AppData\Local\TranscriptionSuite\

├── user.db # SQLite database

├── settings.json # User settings

├── projects\ # User project files

│ ├── project\_1\

│ │ ├── audio.mp3

│ │ └── autosave.json

│ └── project\_2\

└── logs\

└── app.log

```

---

## Cross-Cutting Concerns

### Logging

\*\*Strategy:\*\*

- \*\*Structured Logging\*\*: JSON format for machine readability

- \*\*Log Levels\*\*: DEBUG, INFO, WARNING, ERROR, CRITICAL

- \*\*Log Rotation\*\*: Daily rotation, keep 30 days

- \*\*Privacy\*\*: No PII in logs, sanitize file paths

\*\*Backend Logger:\*\*

```python

# backend/utils/logger.py

import logging

from logging.handlers import RotatingFileHandler

import json

from pathlib import Path

def setup\_logging():

log\_dir = Path.home() / "AppData" / "Local" / "TranscriptionSuite" / "logs"

log\_dir.mkdir(parents=True, exist\_ok=True)

logger = logging.getLogger("transcription\_suite")

logger.setLevel(logging.INFO)

# File handler

handler = RotatingFileHandler(

log\_dir / "app.log",

maxBytes=10\*1024\*1024, # 10MB

backupCount=5

)

# JSON formatter

class JSONFormatter(logging.Formatter):

def format(self, record):

log\_data = {

"timestamp": self.formatTime(record),

"level": record.levelname,

"module": record.module,

"message": record.getMessage(),

"function": record.funcName

}

if record.exc\_info:

log\_data["exception"] = self.formatException(record.exc\_info)

return json.dumps(log\_data)

handler.setFormatter(JSONFormatter())

logger.addHandler(handler)

return logger

```

\*\*Frontend Logging:\*\*

```typescript

// frontend/src/utils/logger.ts

enum LogLevel {

DEBUG = 'DEBUG',

INFO = 'INFO',

WARN = 'WARN',

ERROR = 'ERROR',

}

class Logger {

private enabled: boolean = process.env.NODE\_ENV === 'development';

log(level: LogLevel, message: string, context?: Record<string, any>) {

if (!this.enabled && level !== LogLevel.ERROR) return;

const logEntry = {

timestamp: new Date().toISOString(),

level,

message,

...context,

};

// Console output

console[level.toLowerCase()](logEntry);

// Send to backend for persistent logging (errors only)

if (level === LogLevel.ERROR) {

this.sendToBackend(logEntry);

}

}

private async sendToBackend(logEntry: Record<string, any>) {

try {

await fetch('http://localhost:8000/api/logs', {

method: 'POST',

headers: { 'Content-Type': 'application/json' },

body: JSON.stringify(logEntry),

});

} catch (e) {

// Fail silently

}

}

}

export const logger = new Logger();

```

---

### Error Handling

\*\*Backend Error Handling:\*\*

```python

# backend/utils/exceptions.py

from fastapi import HTTPException, Request

from fastapi.responses import JSONResponse

from typing import Optional

class TranscriptionError(Exception):

"""Base exception for transcription errors"""

def \_\_init\_\_(self, message: str, code: str, details: Optional[dict] = None):

self.message = message

self.code = code

self.details = details or {}

super().\_\_init\_\_(self.message)

class ModelNotFoundError(TranscriptionError):

"""Whisper model not found"""

def \_\_init\_\_(self, model\_name: str):

super().\_\_init\_\_(

message=f"Whisper model '{model\_name}' not found",

code="MODEL\_NOT\_FOUND",

details={"model\_name": model\_name}

)

class AudioFileError(TranscriptionError):

"""Audio file invalid or corrupted"""

pass

# Global exception handler

async def transcription\_exception\_handler(request: Request, exc: TranscriptionError):

return JSONResponse(

status\_code=400,

content={

"error": exc.code,

"message": exc.message,

"details": exc.details

}

)

```

\*\*Frontend Error Handling:\*\*

```typescript

// frontend/src/services/errorHandler.ts

interface APIError {

error: string;

message: string;

details?: Record<string, any>;

}

export class ErrorHandler {

static handle(error: unknown): string {

if (axios.isAxiosError(error) && error.response) {

const apiError = error.response.data as APIError;

return this.formatUserMessage(apiError);

}

if (error instanceof Error) {

return error.message;

}

return 'An unexpected error occurred. Please try again.';

}

private static formatUserMessage(apiError: APIError): string {

const messages: Record<string, string> = {

MODEL\_NOT\_FOUND: 'The selected transcription model is not installed. Please download it in Settings.',

AUDIO\_FILE\_ERROR: 'The audio file appears to be corrupted or in an unsupported format.',

TRANSCRIPTION\_FAILED: 'Transcription failed. Try using a smaller model or check the audio file.',

};

return messages[apiError.error] || apiError.message;

}

}

```

---

### Configuration Management

\*\*Backend Configuration:\*\*

```python

# backend/config.py

from pydantic import BaseSettings

from pathlib import Path

class Settings(BaseSettings):

# Application

APP\_NAME: str = "Transcription Suite"

VERSION: str = "1.0.0"

DEBUG: bool = False

# Server

HOST: str = "127.0.0.1"

PORT: int = 8000

# Paths

BASE\_DIR: Path = Path(\_\_file\_\_).parent

DATA\_DIR: Path = Path.home() / "AppData" / "Local" / "TranscriptionSuite"

MODELS\_DIR: Path = BASE\_DIR.parent / "models"

# Database

DATABASE\_URL: str = f"sqlite:///{DATA\_DIR}/user.db"

# Whisper

DEFAULT\_MODEL: str = "base"

COMPUTE\_DEVICE: str = "auto" # auto, cpu, cuda

# Audio

MAX\_AUDIO\_SIZE\_MB: int = 2000

SUPPORTED\_FORMATS: list = ["mp3", "wav", "m4a", "flac", "ogg"]

# Performance

MAX\_WORKERS: int = 2

AUTOSAVE\_INTERVAL\_SECONDS: int = 30

class Config:

env\_file = ".env"

case\_sensitive = True

settings = Settings()

```

---

### Security

\*\*Backend Security:\*\*

1. \*\*CORS\*\*: Restrict to localhost origins only

2. \*\*Input Validation\*\*: All inputs validated via Pydantic

3. \*\*Path Traversal Prevention\*\*: Sanitize all file paths

4. \*\*No External Network\*\*: Firewall rules can block backend port

\*\*Frontend Security:\*\*

1. \*\*CSP\*\*: Content Security Policy via Tauri

2. \*\*Sanitize User Input\*\*: Prevent XSS in transcript editor

3. \*\*Tauri Allowlist\*\*: Minimal permissions (filesystem access scoped)

---

## Future Architecture Evolution

### Phase 2: Plugin System

\*\*Architecture:\*\*

```

backend/

├── plugins/

│ ├── plugin\_interface.py # Abstract base class

│ ├── export\_plugins/

│ │ ├── srt\_exporter.py

│ │ ├── json\_exporter.py

│ │ └── custom\_exporter.py

│ └── model\_plugins/

│ └── custom\_whisper.py

```

\*\*Plugin Interface:\*\*

```python

# backend/plugins/plugin\_interface.py

from abc import ABC, abstractmethod

from typing import Dict, Any

class ExportPlugin(ABC):

@abstractmethod

def get\_name(self) -> str:

"""Return plugin display name"""

pass

@abstractmethod

def get\_file\_extension(self) -> str:

"""Return file extension (e.g., 'srt', 'json')"""

pass

@abstractmethod

def export(self, transcript\_data: Dict[str, Any], options: Dict[str, Any]) -> bytes:

"""Generate export file"""

pass

```

---

### Phase 3: Collaboration (Optional)

\*\*If collaboration is ever added (requires major architecture changes):\*\*

- Introduce user authentication

- Add project sharing/permissions

- Implement operational transforms for concurrent editing

- Add sync service (still local-first, optional cloud backup)

---

## Related Documents

- \*\*[01\_PROJECT\_OVERVIEW.md](01\_PROJECT\_OVERVIEW.md)\*\*: Project vision and principles

- \*\*[04\_DATABASE\_DESIGN.md](04\_DATABASE\_DESIGN.md)\*\*: Database schema and design

- \*\*[05\_API\_SPECIFICATION.md](05\_API\_SPECIFICATION.md)\*\*: REST API endpoint details

- \*\*[06\_FRONTEND\_ARCHITECTURE.md](06\_FRONTEND\_ARCHITECTURE.md)\*\*: React component architecture

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: FastAPI service layer design

- \*\*[16\_DEPLOYMENT\_GUIDE.md](16\_DEPLOYMENT\_GUIDE.md)\*\*: Build and deployment procedures

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*CTO\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Senior Backend Engineer\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Senior Frontend Engineer\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial architecture document |

---

\*\*End of Document 03: System Architecture\*\*

# Document 4 of 20: Database Design

---

# 04\_DATABASE\_DESIGN.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Database Architect |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Engineering Lead, Backend Lead, Data Architect |

---

## Table of Contents

1. [Database Overview](#database-overview)

2. [Schema Design](#schema-design)

3. [Entity Relationship Diagram](#entity-relationship-diagram)

4. [Table Specifications](#table-specifications)

5. [Indexes and Performance](#indexes-and-performance)

6. [Data Integrity and Constraints](#data-integrity-and-constraints)

7. [Migration Strategy](#migration-strategy)

8. [Backup and Recovery](#backup-and-recovery)

9. [Query Patterns](#query-patterns)

10. [Future Extensibility](#future-extensibility)

---

## Database Overview

### Database Technology

\*\*SQLite 3.40+\*\*

\*\*Rationale:\*\*

- \*\*Serverless\*\*: No separate database process, embedded in application

- \*\*File-Based\*\*: Single file database, easy backup and portability

- \*\*ACID Compliant\*\*: Full transactional support

- \*\*Cross-Platform\*\*: Identical behavior on all platforms

- \*\*Zero Configuration\*\*: No installation or setup required

- \*\*Offline-First\*\*: Perfect for local-only application

- \*\*Sufficient Performance\*\*: Adequate for single-user desktop application

### Database Location

\*\*Development:\*\*

```

backend/data/dev.db

```

\*\*Production:\*\*

```

C:\Users\{username}\AppData\Local\TranscriptionSuite\user.db

```

\*\*Backup Location:\*\*

```

C:\Users\{username}\AppData\Local\TranscriptionSuite\backups\

```

---

### Database Characteristics

| Characteristic | Value | Notes |

|----------------|-------|-------|

| \*\*Max Database Size\*\* | ~281 TB (SQLite limit) | Far exceeds our needs |

| \*\*Max Row Size\*\* | ~1 GB | Adequate for large transcripts |

| \*\*Max Rows per Table\*\* | 2^64 | Effectively unlimited |

| \*\*Concurrent Readers\*\* | Unlimited | Multiple read transactions |

| \*\*Concurrent Writers\*\* | 1 | Sufficient for single-user app |

| \*\*Transaction Isolation\*\* | Serializable | Highest isolation level |

| \*\*Journal Mode\*\* | WAL (Write-Ahead Logging) | Better concurrency |

| \*\*Page Size\*\* | 4096 bytes | Default, good balance |

---

## Schema Design

### Design Principles

1. \*\*Normalization\*\*: 3rd Normal Form (3NF) to reduce redundancy

2. \*\*Denormalization\*\*: Strategic denormalization for read performance where needed

3. \*\*Auditability\*\*: Created/updated timestamps on all entities

4. \*\*Soft Deletes\*\*: Preserve data integrity, allow recovery

5. \*\*Unicode First\*\*: All text columns support UTF-8

6. \*\*Version Control\*\*: Schema versioning for migrations

7. \*\*Future-Proof\*\*: Design for extensibility (plugin support, features)

---

### Schema Version

\*\*Current Version:\*\* `1.0.0`

\*\*Version History:\*\*

| Version | Date | Description |

|---------|------|-------------|

| 1.0.0 | 2025-XX-XX | Initial schema |

---

## Entity Relationship Diagram

### High-Level ERD

```mermaid

erDiagram

PROJECTS ||--o| TRANSCRIPTS : has

PROJECTS ||--o| PROJECT\_SETTINGS : has

TRANSCRIPTS ||--o{ SEGMENTS : contains

SEGMENTS ||--o{ WORDS : contains

PROJECTS ||--o{ EXPORTS : generates

PROJECTS ||--o{ AUTOSAVES : has

PROJECTS {

int id PK

string name

string audio\_path

float audio\_duration

string status

string model\_used

string language

datetime created\_at

datetime updated\_at

boolean is\_deleted

}

TRANSCRIPTS {

int id PK

int project\_id FK

string language\_detected

float language\_probability

int total\_segments

int total\_words

float total\_duration

datetime transcribed\_at

datetime updated\_at

}

SEGMENTS {

int id PK

int transcript\_id FK

int segment\_index

float start\_time

float end\_time

text text\_content

float avg\_confidence

datetime created\_at

datetime updated\_at

}

WORDS {

int id PK

int segment\_id FK

int word\_index

string word\_text

float start\_time

float end\_time

float confidence

boolean manually\_edited

datetime created\_at

datetime updated\_at

}

PROJECT\_SETTINGS {

int id PK

int project\_id FK

string playback\_speed

boolean show\_timestamps

boolean show\_confidence

int autosave\_interval

string editor\_font\_size

json custom\_settings

datetime updated\_at

}

EXPORTS {

int id PK

int project\_id FK

string export\_format

string file\_path

json export\_options

int file\_size\_bytes

datetime exported\_at

}

AUTOSAVES {

int id PK

int project\_id FK

json editor\_state

int word\_count

datetime saved\_at

}

```

---

### Detailed ERD with Relationships

```mermaid

erDiagram

PROJECTS ||--o| TRANSCRIPTS : "1:1"

PROJECTS ||--o| PROJECT\_SETTINGS : "1:1"

PROJECTS ||--o{ EXPORTS : "1:N"

PROJECTS ||--o{ AUTOSAVES : "1:N"

TRANSCRIPTS ||--|{ SEGMENTS : "1:N"

SEGMENTS ||--|{ WORDS : "1:N"

SETTINGS {

int id PK

string key

string value

string data\_type

datetime updated\_at

}

```

---

## Table Specifications

### Table: `projects`

\*\*Purpose:\*\* Store project metadata and audio file information

```sql

CREATE TABLE projects (

id INTEGER PRIMARY KEY AUTOINCREMENT,

name VARCHAR(255) NOT NULL,

audio\_path VARCHAR(512) NOT NULL,

audio\_format VARCHAR(10) NOT NULL,

audio\_duration REAL,

audio\_sample\_rate INTEGER,

audio\_channels INTEGER,

audio\_file\_size INTEGER,

status VARCHAR(20) NOT NULL DEFAULT 'pending',

model\_used VARCHAR(50),

language VARCHAR(10),

transcription\_progress REAL DEFAULT 0.0,

created\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

updated\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

is\_deleted BOOLEAN NOT NULL DEFAULT 0,

deleted\_at DATETIME,

CHECK (status IN ('pending', 'transcribing', 'completed', 'failed', 'cancelled')),

CHECK (transcription\_progress >= 0.0 AND transcription\_progress <= 100.0),

CHECK (audio\_duration >= 0),

CHECK (is\_deleted IN (0, 1))

);

CREATE INDEX idx\_projects\_status ON projects(status) WHERE is\_deleted = 0;

CREATE INDEX idx\_projects\_created\_at ON projects(created\_at DESC) WHERE is\_deleted = 0;

CREATE INDEX idx\_projects\_name ON projects(name) WHERE is\_deleted = 0;

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `name` | VARCHAR(255) | NO | - | User-friendly project name |

| `audio\_path` | VARCHAR(512) | NO | - | Absolute path to audio file |

| `audio\_format` | VARCHAR(10) | NO | - | File extension (mp3, wav, etc.) |

| `audio\_duration` | REAL | YES | NULL | Duration in seconds |

| `audio\_sample\_rate` | INTEGER | YES | NULL | Sample rate (e.g., 44100) |

| `audio\_channels` | INTEGER | YES | NULL | Number of channels (1=mono, 2=stereo) |

| `audio\_file\_size` | INTEGER | YES | NULL | File size in bytes |

| `status` | VARCHAR(20) | NO | 'pending' | Transcription status |

| `model\_used` | VARCHAR(50) | YES | NULL | Whisper model name (e.g., "medium") |

| `language` | VARCHAR(10) | YES | NULL | Language code (ISO 639-1, e.g., "en") |

| `transcription\_progress` | REAL | NO | 0.0 | Progress percentage (0-100) |

| `created\_at` | DATETIME | NO | NOW | Project creation timestamp |

| `updated\_at` | DATETIME | NO | NOW | Last update timestamp |

| `is\_deleted` | BOOLEAN | NO | 0 | Soft delete flag |

| `deleted\_at` | DATETIME | YES | NULL | Deletion timestamp |

\*\*Status Values:\*\*

- `pending`: Audio imported, not yet transcribed

- `transcribing`: Transcription in progress

- `completed`: Transcription finished successfully

- `failed`: Transcription failed

- `cancelled`: User cancelled transcription

---

### Table: `transcripts`

\*\*Purpose:\*\* Store transcript metadata and aggregate statistics

```sql

CREATE TABLE transcripts (

id INTEGER PRIMARY KEY AUTOINCREMENT,

project\_id INTEGER NOT NULL UNIQUE,

language\_detected VARCHAR(10),

language\_probability REAL,

total\_segments INTEGER NOT NULL DEFAULT 0,

total\_words INTEGER NOT NULL DEFAULT 0,

total\_duration REAL NOT NULL DEFAULT 0.0,

avg\_confidence REAL,

transcribed\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

updated\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (project\_id) REFERENCES projects(id) ON DELETE CASCADE,

CHECK (language\_probability >= 0.0 AND language\_probability <= 1.0),

CHECK (avg\_confidence >= 0.0 AND avg\_confidence <= 1.0),

CHECK (total\_segments >= 0),

CHECK (total\_words >= 0)

);

CREATE INDEX idx\_transcripts\_project\_id ON transcripts(project\_id);

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `project\_id` | INTEGER | NO | - | Foreign key to projects (1:1) |

| `language\_detected` | VARCHAR(10) | YES | NULL | Auto-detected language |

| `language\_probability` | REAL | YES | NULL | Detection confidence (0-1) |

| `total\_segments` | INTEGER | NO | 0 | Number of segments |

| `total\_words` | INTEGER | NO | 0 | Number of words |

| `total\_duration` | REAL | NO | 0.0 | Total audio duration covered |

| `avg\_confidence` | REAL | YES | NULL | Average word confidence |

| `transcribed\_at` | DATETIME | NO | NOW | Transcription completion time |

| `updated\_at` | DATETIME | NO | NOW | Last edit timestamp |

---

### Table: `segments`

\*\*Purpose:\*\* Store transcript segments (sentences/paragraphs)

```sql

CREATE TABLE segments (

id INTEGER PRIMARY KEY AUTOINCREMENT,

transcript\_id INTEGER NOT NULL,

segment\_index INTEGER NOT NULL,

start\_time REAL NOT NULL,

end\_time REAL NOT NULL,

text\_content TEXT NOT NULL,

avg\_confidence REAL,

word\_count INTEGER NOT NULL DEFAULT 0,

created\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

updated\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (transcript\_id) REFERENCES transcripts(id) ON DELETE CASCADE,

UNIQUE (transcript\_id, segment\_index),

CHECK (start\_time >= 0),

CHECK (end\_time > start\_time),

CHECK (avg\_confidence >= 0.0 AND avg\_confidence <= 1.0),

CHECK (word\_count >= 0)

);

CREATE INDEX idx\_segments\_transcript\_id ON segments(transcript\_id);

CREATE INDEX idx\_segments\_start\_time ON segments(transcript\_id, start\_time);

CREATE INDEX idx\_segments\_index ON segments(transcript\_id, segment\_index);

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `transcript\_id` | INTEGER | NO | - | Foreign key to transcripts |

| `segment\_index` | INTEGER | NO | - | Sequence number (0-based) |

| `start\_time` | REAL | NO | - | Segment start time (seconds) |

| `end\_time` | REAL | NO | - | Segment end time (seconds) |

| `text\_content` | TEXT | NO | - | Full segment text (UTF-8) |

| `avg\_confidence` | REAL | YES | NULL | Average confidence of words |

| `word\_count` | INTEGER | NO | 0 | Number of words in segment |

| `created\_at` | DATETIME | NO | NOW | Creation timestamp |

| `updated\_at` | DATETIME | NO | NOW | Last edit timestamp |

\*\*Design Notes:\*\*

- `segment\_index` ensures ordering is preserved

- `text\_content` is denormalized for performance (also computed from words)

- Supports Unicode (Devanagari, Arabic, Chinese, etc.)

---

### Table: `words`

\*\*Purpose:\*\* Store individual words with timestamps and metadata

```sql

CREATE TABLE words (

id INTEGER PRIMARY KEY AUTOINCREMENT,

segment\_id INTEGER NOT NULL,

word\_index INTEGER NOT NULL,

word\_text VARCHAR(255) NOT NULL,

start\_time REAL NOT NULL,

end\_time REAL NOT NULL,

confidence REAL NOT NULL,

manually\_edited BOOLEAN NOT NULL DEFAULT 0,

original\_text VARCHAR(255),

created\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

updated\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (segment\_id) REFERENCES segments(id) ON DELETE CASCADE,

UNIQUE (segment\_id, word\_index),

CHECK (start\_time >= 0),

CHECK (end\_time > start\_time),

CHECK (confidence >= 0.0 AND confidence <= 1.0),

CHECK (manually\_edited IN (0, 1))

);

CREATE INDEX idx\_words\_segment\_id ON words(segment\_id);

CREATE INDEX idx\_words\_start\_time ON words(segment\_id, start\_time);

CREATE INDEX idx\_words\_confidence ON words(confidence) WHERE confidence < 0.7;

CREATE INDEX idx\_words\_edited ON words(manually\_edited) WHERE manually\_edited = 1;

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `segment\_id` | INTEGER | NO | - | Foreign key to segments |

| `word\_index` | INTEGER | NO | - | Position in segment (0-based) |

| `word\_text` | VARCHAR(255) | NO | - | Word text (UTF-8) |

| `start\_time` | REAL | NO | - | Word start time (seconds) |

| `end\_time` | REAL | NO | - | Word end time (seconds) |

| `confidence` | REAL | NO | - | Whisper confidence (0-1) |

| `manually\_edited` | BOOLEAN | NO | 0 | User edited flag |

| `original\_text` | VARCHAR(255) | YES | NULL | Original Whisper output (if edited) |

| `created\_at` | DATETIME | NO | NOW | Creation timestamp |

| `updated\_at` | DATETIME | NO | NOW | Last edit timestamp |

\*\*Design Notes:\*\*

- Word-level granularity enables precise click-to-play

- `manually\_edited` and `original\_text` support undo/redo and audit trail

- Index on low-confidence words for proofing workflow

---

### Table: `project\_settings`

\*\*Purpose:\*\* Store per-project user preferences

```sql

CREATE TABLE project\_settings (

id INTEGER PRIMARY KEY AUTOINCREMENT,

project\_id INTEGER NOT NULL UNIQUE,

playback\_speed REAL NOT NULL DEFAULT 1.0,

show\_timestamps BOOLEAN NOT NULL DEFAULT 0,

show\_confidence BOOLEAN NOT NULL DEFAULT 0,

confidence\_threshold REAL NOT NULL DEFAULT 0.7,

autosave\_interval INTEGER NOT NULL DEFAULT 30,

editor\_font\_size INTEGER NOT NULL DEFAULT 14,

editor\_font\_family VARCHAR(50) NOT NULL DEFAULT 'Arial',

waveform\_zoom REAL NOT NULL DEFAULT 1.0,

custom\_settings JSON,

updated\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (project\_id) REFERENCES projects(id) ON DELETE CASCADE,

CHECK (playback\_speed > 0 AND playback\_speed <= 2.0),

CHECK (show\_timestamps IN (0, 1)),

CHECK (show\_confidence IN (0, 1)),

CHECK (confidence\_threshold >= 0.0 AND confidence\_threshold <= 1.0),

CHECK (autosave\_interval >= 10 AND autosave\_interval <= 300),

CHECK (editor\_font\_size >= 8 AND editor\_font\_size <= 32),

CHECK (waveform\_zoom >= 0.1 AND waveform\_zoom <= 10.0)

);

CREATE INDEX idx\_project\_settings\_project\_id ON project\_settings(project\_id);

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `project\_id` | INTEGER | NO | - | Foreign key to projects (1:1) |

| `playback\_speed` | REAL | NO | 1.0 | Audio playback speed (0.5-2.0) |

| `show\_timestamps` | BOOLEAN | NO | 0 | Display timestamps in editor |

| `show\_confidence` | BOOLEAN | NO | 0 | Highlight low-confidence words |

| `confidence\_threshold` | REAL | NO | 0.7 | Threshold for highlighting |

| `autosave\_interval` | INTEGER | NO | 30 | Autosave frequency (seconds) |

| `editor\_font\_size` | INTEGER | NO | 14 | Font size in editor (8-32) |

| `editor\_font\_family` | VARCHAR(50) | NO | 'Arial' | Font family |

| `waveform\_zoom` | REAL | NO | 1.0 | Waveform zoom level |

| `custom\_settings` | JSON | YES | NULL | Extension point for future settings |

| `updated\_at` | DATETIME | NO | NOW | Last update timestamp |

---

### Table: `exports`

\*\*Purpose:\*\* Track export history

```sql

CREATE TABLE exports (

id INTEGER PRIMARY KEY AUTOINCREMENT,

project\_id INTEGER NOT NULL,

export\_format VARCHAR(10) NOT NULL,

file\_path VARCHAR(512) NOT NULL,

export\_options JSON,

file\_size\_bytes INTEGER,

word\_count INTEGER,

include\_timestamps BOOLEAN NOT NULL DEFAULT 0,

exported\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (project\_id) REFERENCES projects(id) ON DELETE CASCADE,

CHECK (export\_format IN ('docx', 'txt', 'srt', 'json')),

CHECK (file\_size\_bytes >= 0),

CHECK (include\_timestamps IN (0, 1))

);

CREATE INDEX idx\_exports\_project\_id ON exports(project\_id);

CREATE INDEX idx\_exports\_exported\_at ON exports(exported\_at DESC);

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `project\_id` | INTEGER | NO | - | Foreign key to projects |

| `export\_format` | VARCHAR(10) | NO | - | Format (docx, txt, srt, json) |

| `file\_path` | VARCHAR(512) | NO | - | Path to exported file |

| `export\_options` | JSON | YES | NULL | Export configuration snapshot |

| `file\_size\_bytes` | INTEGER | YES | NULL | File size in bytes |

| `word\_count` | INTEGER | YES | NULL | Number of words exported |

| `include\_timestamps` | BOOLEAN | NO | 0 | Timestamps included flag |

| `exported\_at` | DATETIME | NO | NOW | Export timestamp |

---

### Table: `autosaves`

\*\*Purpose:\*\* Store periodic editor state for crash recovery

```sql

CREATE TABLE autosaves (

id INTEGER PRIMARY KEY AUTOINCREMENT,

project\_id INTEGER NOT NULL,

editor\_state JSON NOT NULL,

cursor\_position INTEGER,

scroll\_position REAL,

word\_count INTEGER,

saved\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (project\_id) REFERENCES projects(id) ON DELETE CASCADE,

CHECK (cursor\_position >= 0),

CHECK (word\_count >= 0)

);

CREATE INDEX idx\_autosaves\_project\_id ON autosaves(project\_id);

CREATE INDEX idx\_autosaves\_saved\_at ON autosaves(project\_id, saved\_at DESC);

-- Trigger to keep only last 10 autosaves per project

CREATE TRIGGER limit\_autosaves

AFTER INSERT ON autosaves

BEGIN

DELETE FROM autosaves

WHERE project\_id = NEW.project\_id

AND id NOT IN (

SELECT id FROM autosaves

WHERE project\_id = NEW.project\_id

ORDER BY saved\_at DESC

LIMIT 10

);

END;

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `project\_id` | INTEGER | NO | - | Foreign key to projects |

| `editor\_state` | JSON | NO | - | Serialized editor state (selections, edits) |

| `cursor\_position` | INTEGER | YES | NULL | Cursor position in text |

| `scroll\_position` | REAL | YES | NULL | Scroll position (0-1) |

| `word\_count` | INTEGER | YES | NULL | Total words at save time |

| `saved\_at` | DATETIME | NO | NOW | Autosave timestamp |

\*\*Design Notes:\*\*

- Trigger limits to 10 most recent autosaves per project

- `editor\_state` JSON can include undo/redo stack, selections, etc.

---

### Table: `settings`

\*\*Purpose:\*\* Store global application settings

```sql

CREATE TABLE settings (

id INTEGER PRIMARY KEY AUTOINCREMENT,

key VARCHAR(100) NOT NULL UNIQUE,

value TEXT NOT NULL,

data\_type VARCHAR(20) NOT NULL,

description TEXT,

updated\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

CHECK (data\_type IN ('string', 'integer', 'float', 'boolean', 'json'))

);

CREATE UNIQUE INDEX idx\_settings\_key ON settings(key);

-- Seed default settings

INSERT INTO settings (key, value, data\_type, description) VALUES

('default\_model', 'base', 'string', 'Default Whisper model'),

('compute\_device', 'auto', 'string', 'Compute device (auto, cpu, cuda)'),

('theme', 'light', 'string', 'UI theme (light, dark, system)'),

('autosave\_interval', '30', 'integer', 'Global autosave interval (seconds)'),

('show\_onboarding', 'true', 'boolean', 'Show onboarding tutorial'),

('telemetry\_enabled', 'false', 'boolean', 'Opt-in telemetry'),

('last\_update\_check', '', 'string', 'Last update check timestamp'),

('installed\_models', '["base"]', 'json', 'List of installed Whisper models');

```

\*\*Columns:\*\*

| Column | Type | Nullable | Default | Description |

|--------|------|----------|---------|-------------|

| `id` | INTEGER | NO | AUTO | Primary key |

| `key` | VARCHAR(100) | NO | - | Setting key (unique) |

| `value` | TEXT | NO | - | Setting value (serialized) |

| `data\_type` | VARCHAR(20) | NO | - | Type for deserialization |

| `description` | TEXT | YES | NULL | Human-readable description |

| `updated\_at` | DATETIME | NO | NOW | Last update timestamp |

---

## Indexes and Performance

### Index Strategy

\*\*Primary Indexes (Automatically Created):\*\*

- All `PRIMARY KEY` constraints create unique indexes

- All `UNIQUE` constraints create unique indexes

\*\*Secondary Indexes:\*\*

| Table | Index Name | Columns | Purpose |

|-------|-----------|---------|---------|

| `projects` | `idx\_projects\_status` | `status` (WHERE is\_deleted=0) | Filter by status |

| `projects` | `idx\_projects\_created\_at` | `created\_at DESC` (WHERE is\_deleted=0) | Sort by date |

| `projects` | `idx\_projects\_name` | `name` (WHERE is\_deleted=0) | Search by name |

| `transcripts` | `idx\_transcripts\_project\_id` | `project\_id` | Join optimization |

| `segments` | `idx\_segments\_transcript\_id` | `transcript\_id` | Join optimization |

| `segments` | `idx\_segments\_start\_time` | `transcript\_id, start\_time` | Seek by time |

| `segments` | `idx\_segments\_index` | `transcript\_id, segment\_index` | Ordered retrieval |

| `words` | `idx\_words\_segment\_id` | `segment\_id` | Join optimization |

| `words` | `idx\_words\_start\_time` | `segment\_id, start\_time` | Seek by time |

| `words` | `idx\_words\_confidence` | `confidence` (WHERE <0.7) | Low-confidence queries |

| `words` | `idx\_words\_edited` | `manually\_edited` (WHERE =1) | Edited words filter |

| `exports` | `idx\_exports\_project\_id` | `project\_id` | Export history |

| `autosaves` | `idx\_autosaves\_project\_id` | `project\_id, saved\_at DESC` | Recent autosaves |

\*\*Full-Text Search (Future):\*\*

```sql

-- Virtual table for full-text search on transcript text

CREATE VIRTUAL TABLE segments\_fts USING fts5(

text\_content,

content=segments,

content\_rowid=id

);

-- Trigger to keep FTS index in sync

CREATE TRIGGER segments\_fts\_insert AFTER INSERT ON segments

BEGIN

INSERT INTO segments\_fts(rowid, text\_content)

VALUES (NEW.id, NEW.text\_content);

END;

CREATE TRIGGER segments\_fts\_update AFTER UPDATE ON segments

BEGIN

UPDATE segments\_fts SET text\_content = NEW.text\_content

WHERE rowid = NEW.id;

END;

CREATE TRIGGER segments\_fts\_delete AFTER DELETE ON segments

BEGIN

DELETE FROM segments\_fts WHERE rowid = OLD.id;

END;

```

---

### Query Performance Optimization

\*\*Enable WAL Mode:\*\*

```sql

PRAGMA journal\_mode = WAL;

```

- Better concurrency (readers don't block writers)

- Improved performance for desktop apps

\*\*Optimize Page Size:\*\*

```sql

PRAGMA page\_size = 4096;

```

\*\*Enable Foreign Keys:\*\*

```sql

PRAGMA foreign\_keys = ON;

```

\*\*Set Cache Size:\*\*

```sql

PRAGMA cache\_size = -64000; -- 64MB cache

```

\*\*Analyze Statistics:\*\*

```sql

ANALYZE;

```

- Run periodically to update query planner statistics

---

## Data Integrity and Constraints

### Foreign Key Constraints

All foreign keys use `ON DELETE CASCADE` to maintain referential integrity:

```sql

-- Example: Deleting a project deletes all related data

DELETE FROM projects WHERE id = 1;

-- Automatically deletes:

-- - transcripts (via FK)

-- - segments (via FK from transcripts)

-- - words (via FK from segments)

-- - project\_settings (via FK)

-- - exports (via FK)

-- - autosaves (via FK)

```

---

### Check Constraints

\*\*Enforce Data Validity:\*\*

```sql

-- Ensure timestamps are logical

CHECK (end\_time > start\_time)

-- Ensure percentages are valid

CHECK (confidence >= 0.0 AND confidence <= 1.0)

-- Ensure enums are valid

CHECK (status IN ('pending', 'transcribing', 'completed', 'failed', 'cancelled'))

-- Ensure positive values

CHECK (audio\_duration >= 0)

```

---

### Triggers

\*\*Auto-Update Timestamps:\*\*

```sql

CREATE TRIGGER update\_projects\_timestamp

AFTER UPDATE ON projects

FOR EACH ROW

BEGIN

UPDATE projects SET updated\_at = CURRENT\_TIMESTAMP WHERE id = OLD.id;

END;

-- Similar triggers for transcripts, segments, words, etc.

```

\*\*Maintain Aggregate Counts:\*\*

```sql

-- Update total\_words in transcripts when words are added/deleted

CREATE TRIGGER update\_transcript\_word\_count\_insert

AFTER INSERT ON words

BEGIN

UPDATE transcripts

SET total\_words = total\_words + 1,

updated\_at = CURRENT\_TIMESTAMP

WHERE id = (SELECT transcript\_id FROM segments WHERE id = NEW.segment\_id);

END;

CREATE TRIGGER update\_transcript\_word\_count\_delete

AFTER DELETE ON words

BEGIN

UPDATE transcripts

SET total\_words = total\_words - 1,

updated\_at = CURRENT\_TIMESTAMP

WHERE id = (SELECT transcript\_id FROM segments WHERE id = OLD.segment\_id);

END;

```

\*\*Denormalize Segment Text:\*\*

```sql

-- Rebuild segment text\_content when words change

CREATE TRIGGER rebuild\_segment\_text

AFTER UPDATE OF word\_text ON words

BEGIN

UPDATE segments

SET text\_content = (

SELECT GROUP\_CONCAT(word\_text, ' ')

FROM words

WHERE segment\_id = OLD.segment\_id

ORDER BY word\_index

),

updated\_at = CURRENT\_TIMESTAMP

WHERE id = OLD.segment\_id;

END;

```

---

## Migration Strategy

### Migration Framework

\*\*Use Alembic for schema migrations:\*\*

```python

# backend/migrations/env.py

from alembic import context

from sqlalchemy import engine\_from\_config, pool

from models.base import Base

def run\_migrations\_online():

connectable = engine\_from\_config(

config.get\_section(config.config\_ini\_section),

prefix="sqlalchemy.",

poolclass=pool.NullPool,

)

with connectable.connect() as connection:

context.configure(connection=connection, target\_metadata=Base.metadata)

with context.begin\_transaction():

context.run\_migrations()

```

### Migration File Structure

```

backend/migrations/

├── alembic.ini

├── env.py

├── script.py.mako

└── versions/

├── 001\_initial\_schema.py

├── 002\_add\_confidence\_index.py

└── 003\_add\_fts\_search.py

```

### Example Migration

```python

# backend/migrations/versions/001\_initial\_schema.py

"""Initial schema

Revision ID: 001

Revises:

Create Date: 2025-XX-XX

"""

from alembic import op

import sqlalchemy as sa

revision = '001'

down\_revision = None

branch\_labels = None

depends\_on = None

def upgrade():

# Projects table

op.create\_table(

'projects',

sa.Column('id', sa.Integer(), nullable=False),

sa.Column('name', sa.String(length=255), nullable=False),

sa.Column('audio\_path', sa.String(length=512), nullable=False),

sa.Column('audio\_format', sa.String(length=10), nullable=False),

sa.Column('audio\_duration', sa.Float(), nullable=True),

sa.Column('status', sa.String(length=20), nullable=False),

sa.Column('created\_at', sa.DateTime(), nullable=False),

sa.Column('updated\_at', sa.DateTime(), nullable=False),

sa.PrimaryKeyConstraint('id')

)

# ... (create all tables)

def downgrade():

op.drop\_table('projects')

# ... (drop all tables in reverse order)

```

### Migration Execution

\*\*Development:\*\*

```bash

# Create migration

alembic revision --autogenerate -m "Add new feature"

# Apply migrations

alembic upgrade head

# Rollback

alembic downgrade -1

```

\*\*Production (Automatic on Startup):\*\*

```python

# backend/main.py

@app.on\_event("startup")

async def startup\_event():

# Run migrations automatically

from alembic.config import Config

from alembic import command

alembic\_cfg = Config("migrations/alembic.ini")

command.upgrade(alembic\_cfg, "head")

```

---

### Schema Versioning

\*\*Track schema version in database:\*\*

```sql

CREATE TABLE schema\_version (

version VARCHAR(20) PRIMARY KEY,

applied\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP

);

INSERT INTO schema\_version (version) VALUES ('1.0.0');

```

---

## Backup and Recovery

### Backup Strategy

\*\*Automatic Backups:\*\*

```python

# backend/utils/backup.py

import sqlite3

import shutil

from pathlib import Path

from datetime import datetime

def backup\_database(db\_path: Path, backup\_dir: Path):

"""Create timestamped backup of database"""

timestamp = datetime.now().strftime("%Y%m%d\_%H%M%S")

backup\_path = backup\_dir / f"user\_backup\_{timestamp}.db"

# Use SQLite backup API (online backup)

source = sqlite3.connect(str(db\_path))

dest = sqlite3.connect(str(backup\_path))

with dest:

source.backup(dest)

source.close()

dest.close()

# Cleanup old backups (keep last 30)

cleanup\_old\_backups(backup\_dir, keep=30)

return backup\_path

def cleanup\_old\_backups(backup\_dir: Path, keep: int = 30):

"""Remove old backups, keeping most recent N"""

backups = sorted(backup\_dir.glob("user\_backup\_\*.db"), reverse=True)

for old\_backup in backups[keep:]:

old\_backup.unlink()

```

\*\*Backup Schedule:\*\*

- \*\*On Application Shutdown\*\*: Always backup

- \*\*Daily\*\*: Automatic backup if app used

- \*\*Before Major Operations\*\*: Before migrations, batch operations

\*\*Backup Location:\*\*

```

C:\Users\{user}\AppData\Local\TranscriptionSuite\backups\

├── user\_backup\_20250115\_093000.db

├── user\_backup\_20250114\_183000.db

└── user\_backup\_20250113\_120000.db

```

---

### Recovery Procedures

\*\*Restore from Backup:\*\*

```python

def restore\_from\_backup(backup\_path: Path, db\_path: Path):

"""Restore database from backup"""

# Verify backup integrity

try:

conn = sqlite3.connect(str(backup\_path))

conn.execute("PRAGMA integrity\_check")

conn.close()

except Exception as e:

raise ValueError(f"Backup file corrupted: {e}")

# Backup current database before restore

if db\_path.exists():

emergency\_backup = db\_path.parent / f"emergency\_backup\_{datetime.now().timestamp()}.db"

shutil.copy(db\_path, emergency\_backup)

# Restore

shutil.copy(backup\_path, db\_path)

```

\*\*Crash Recovery:\*\*

```python

@app.on\_event("startup")

async def startup\_event():

db\_path = Path(settings.DATABASE\_PATH)

# Check for WAL file (indicates unclean shutdown)

wal\_path = db\_path.with\_suffix(".db-wal")

if wal\_path.exists():

logger.warning("Unclean shutdown detected, recovering...")

# SQLite will auto-recover from WAL

conn = sqlite3.connect(str(db\_path))

conn.execute("PRAGMA wal\_checkpoint(TRUNCATE)")

conn.close()

logger.info("Database recovered successfully")

```

---

## Query Patterns

### Common Queries

\*\*1. Get Project with Full Transcript:\*\*

```sql

SELECT

p.id AS project\_id,

p.name,

p.audio\_duration,

s.id AS segment\_id,

s.start\_time,

s.end\_time,

s.text\_content,

w.id AS word\_id,

w.word\_text,

w.start\_time AS word\_start,

w.end\_time AS word\_end,

w.confidence

FROM projects p

JOIN transcripts t ON p.id = t.project\_id

JOIN segments s ON t.id = s.transcript\_id

JOIN words w ON s.id = w.segment\_id

WHERE p.id = ? AND p.is\_deleted = 0

ORDER BY s.segment\_index, w.word\_index;

```

\*\*2. Find Low-Confidence Words:\*\*

```sql

SELECT

w.id,

w.word\_text,

w.confidence,

s.text\_content AS segment\_text,

p.name AS project\_name

FROM words w

JOIN segments s ON w.segment\_id = s.id

JOIN transcripts t ON s.transcript\_id = t.id

JOIN projects p ON t.project\_id = p.id

WHERE w.confidence < 0.7

AND w.manually\_edited = 0

AND p.id = ?

ORDER BY w.confidence ASC

LIMIT 50;

```

\*\*3. Full-Text Search:\*\*

```sql

-- Search transcript for phrase

SELECT

s.id,

s.start\_time,

s.text\_content,

p.name AS project\_name

FROM segments\_fts fts

JOIN segments s ON fts.rowid = s.id

JOIN transcripts t ON s.transcript\_id = t.id

JOIN projects p ON t.project\_id = p.id

WHERE segments\_fts MATCH 'important phrase'

AND p.is\_deleted = 0

ORDER BY rank;

```

\*\*4. Get Words in Time Range:\*\*

```sql

SELECT

w.id,

w.word\_text,

w.start\_time,

w.end\_time

FROM words w

JOIN segments s ON w.segment\_id = s.id

WHERE s.transcript\_id = ?

AND w.start\_time >= ?

AND w.end\_time <= ?

ORDER BY w.start\_time;

```

\*\*5. Project Statistics:\*\*

```sql

SELECT

p.id,

p.name,

p.audio\_duration,

t.total\_words,

t.avg\_confidence,

COUNT(DISTINCT e.id) AS export\_count,

SUM(CASE WHEN w.manually\_edited = 1 THEN 1 ELSE 0 END) AS edited\_words\_count

FROM projects p

LEFT JOIN transcripts t ON p.id = t.project\_id

LEFT JOIN exports e ON p.id = e.project\_id

LEFT JOIN segments s ON t.id = s.transcript\_id

LEFT JOIN words w ON s.id = w.segment\_id

WHERE p.id = ?

GROUP BY p.id;

```

---

### Performance Benchmarks

\*\*Target Query Performance (on typical hardware):\*\*

| Query Type | Target Time | Dataset Size |

|------------|-------------|--------------|

| Fetch project list | <50ms | 100 projects |

| Load single project with transcript | <200ms | 1-hour audio, 10k words |

| Search transcript (full-text) | <100ms | 50k words |

| Get words in time range | <20ms | Any size |

| Update single word | <10ms | Any size |

| Autosave editor state | <50ms | Any size |

| Export query (gather data) | <500ms | 10k words |

---

## Future Extensibility

### Planned Extensions

\*\*1. Speaker Diarization (Future):\*\*

```sql

-- New table for speaker information

CREATE TABLE speakers (

id INTEGER PRIMARY KEY AUTOINCREMENT,

transcript\_id INTEGER NOT NULL,

speaker\_label VARCHAR(50) NOT NULL,

speaker\_name VARCHAR(255),

created\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (transcript\_id) REFERENCES transcripts(id) ON DELETE CASCADE

);

-- Add speaker\_id to segments

ALTER TABLE segments ADD COLUMN speaker\_id INTEGER REFERENCES speakers(id);

```

\*\*2. Custom Dictionaries:\*\*

```sql

CREATE TABLE custom\_dictionaries (

id INTEGER PRIMARY KEY AUTOINCREMENT,

project\_id INTEGER,

term VARCHAR(255) NOT NULL,

replacement VARCHAR(255) NOT NULL,

case\_sensitive BOOLEAN NOT NULL DEFAULT 0,

created\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (project\_id) REFERENCES projects(id) ON DELETE CASCADE

);

CREATE INDEX idx\_custom\_dictionaries\_project ON custom\_dictionaries(project\_id);

```

\*\*3. Annotation/Tags:\*\*

```sql

CREATE TABLE annotations (

id INTEGER PRIMARY KEY AUTOINCREMENT,

segment\_id INTEGER NOT NULL,

annotation\_type VARCHAR(50) NOT NULL,

annotation\_text TEXT,

start\_time REAL,

end\_time REAL,

created\_by VARCHAR(100),

created\_at DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

FOREIGN KEY (segment\_id) REFERENCES segments(id) ON DELETE CASCADE,

CHECK (annotation\_type IN ('note', 'bookmark', 'tag', 'issue'))

);

```

\*\*4. Audit Log (Enterprise Feature):\*\*

```sql

CREATE TABLE audit\_log (

id INTEGER PRIMARY KEY AUTOINCREMENT,

table\_name VARCHAR(50) NOT NULL,

record\_id INTEGER NOT NULL,

action VARCHAR(20) NOT NULL,

old\_values JSON,

new\_values JSON,

user\_id VARCHAR(100),

timestamp DATETIME NOT NULL DEFAULT CURRENT\_TIMESTAMP,

CHECK (action IN ('INSERT', 'UPDATE', 'DELETE'))

);

CREATE INDEX idx\_audit\_log\_table\_record ON audit\_log(table\_name, record\_id);

CREATE INDEX idx\_audit\_log\_timestamp ON audit\_log(timestamp DESC);

```

---

### Extension Points

\*\*JSON Columns for Flexibility:\*\*

- `project\_settings.custom\_settings`: Store plugin-specific settings

- `exports.export\_options`: Store format-specific options

- `autosaves.editor\_state`: Store arbitrary editor state

\*\*Soft Deletes:\*\*

- `projects.is\_deleted`: Enable "trash" functionality

- Recovery workflow before permanent deletion

\*\*Metadata Columns:\*\*

- All tables have `created\_at`, `updated\_at` for auditability

- Supports future features like "show recently modified"

---

## Data Model Validation

### SQLAlchemy Models (Python)

```python

# backend/models/project.py

from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Enum

from sqlalchemy.orm import relationship

from datetime import datetime

import enum

from .base import Base

class ProjectStatus(enum.Enum):

PENDING = "pending"

TRANSCRIBING = "transcribing"

COMPLETED = "completed"

FAILED = "failed"

CANCELLED = "cancelled"

class Project(Base):

\_\_tablename\_\_ = "projects"

id = Column(Integer, primary\_key=True, index=True)

name = Column(String(255), nullable=False)

audio\_path = Column(String(512), nullable=False)

audio\_format = Column(String(10), nullable=False)

audio\_duration = Column(Float, nullable=True)

audio\_sample\_rate = Column(Integer, nullable=True)

audio\_channels = Column(Integer, nullable=True)

audio\_file\_size = Column(Integer, nullable=True)

status = Column(Enum(ProjectStatus), default=ProjectStatus.PENDING, nullable=False)

model\_used = Column(String(50), nullable=True)

language = Column(String(10), nullable=True)

transcription\_progress = Column(Float, default=0.0, nullable=False)

created\_at = Column(DateTime, default=datetime.utcnow, nullable=False)

updated\_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

is\_deleted = Column(Boolean, default=False, nullable=False)

deleted\_at = Column(DateTime, nullable=True)

# Relationships

transcript = relationship("Transcript", back\_populates="project", uselist=False, cascade="all, delete-orphan")

settings = relationship("ProjectSettings", back\_populates="project", uselist=False, cascade="all, delete-orphan")

exports = relationship("Export", back\_populates="project", cascade="all, delete-orphan")

autosaves = relationship("Autosave", back\_populates="project", cascade="all, delete-orphan")

def \_\_repr\_\_(self):

return f"<Project(id={self.id}, name='{self.name}', status='{self.status.value}')>"

```

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: Overall system architecture

- \*\*[05\_API\_SPECIFICATION.md](05\_API\_SPECIFICATION.md)\*\*: API endpoints using this schema

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Repository pattern implementation

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Database testing approach

- \*\*[19\_TASK\_BREAKDOWN.md](19\_TASK\_BREAKDOWN.md)\*\*: Implementation tasks

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Database Architect\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial database design |

---

\*\*End of Document 04: Database Design\*\*

# Document 5 of 20: API Specification

---

# 05\_API\_SPECIFICATION.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Backend API Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Backend Lead, Frontend Lead, QA Lead |

---

## Table of Contents

1. [API Overview](#api-overview)

2. [Authentication & Security](#authentication--security)

3. [Common Patterns](#common-patterns)

4. [Error Handling](#error-handling)

5. [API Endpoints](#api-endpoints)

6. [Request/Response Models](#requestresponse-models)

7. [Status Codes](#status-codes)

8. [Versioning Strategy](#versioning-strategy)

9. [Rate Limiting](#rate-limiting)

10. [WebSocket/SSE Events](#websocketsse-events)

---

## API Overview

### Base Information

| Attribute | Value |

|-----------|-------|

| \*\*Base URL\*\* | `http://127.0.0.1:8000` |

| \*\*Protocol\*\* | HTTP/1.1 |

| \*\*API Prefix\*\* | `/api` |

| \*\*Documentation\*\* | `/api/docs` (Swagger UI, dev only) |

| \*\*OpenAPI Spec\*\* | `/api/openapi.json` |

| \*\*Content Type\*\* | `application/json` |

| \*\*Charset\*\* | `UTF-8` |

### API Characteristics

- \*\*RESTful Design\*\*: Resource-based URLs, HTTP verbs

- \*\*Stateless\*\*: No session state on server

- \*\*Localhost-Only\*\*: Binds to 127.0.0.1, no network exposure

- \*\*Synchronous\*\*: Most endpoints return immediately

- \*\*Asynchronous Tasks\*\*: Long-running operations (transcription) use SSE for progress

- \*\*Type-Safe\*\*: Pydantic models for all requests/responses

---

### Technology Stack

- \*\*Framework\*\*: FastAPI 0.100+

- \*\*Server\*\*: Uvicorn (ASGI)

- \*\*Validation\*\*: Pydantic v2

- \*\*Documentation\*\*: Auto-generated OpenAPI 3.0

---

## Authentication & Security

### Current State (v1.0)

\*\*No Authentication Required\*\*

\*\*Rationale:\*\*

- Application runs on localhost (127.0.0.1)

- Single-user desktop application

- No network exposure

- Backend process spawned and managed by Tauri

- OS-level security (user account permissions)

\*\*Security Measures:\*\*

- Backend binds to `127.0.0.1` only (no LAN access)

- CORS restricted to Tauri origin

- Input validation on all endpoints

- Path traversal prevention

- File access scoped to user's data directory

---

### Future Authentication (v2.0+)

\*\*If multi-user or remote access ever required:\*\*

```python

# Example: JWT-based authentication

from fastapi import Depends, HTTPException, status

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def verify\_token(credentials: HTTPAuthorizationCredentials = Depends(security)):

token = credentials.credentials

# Verify JWT token

if not is\_valid\_token(token):

raise HTTPException(

status\_code=status.HTTP\_401\_UNAUTHORIZED,

detail="Invalid authentication credentials"

)

return decode\_token(token)

```

\*\*Not implemented in v1.0\*\*

---

## Common Patterns

### Request Headers

\*\*Standard Headers:\*\*

```http

Content-Type: application/json; charset=utf-8

Accept: application/json

```

\*\*No Custom Headers Required\*\* (v1.0)

---

### Response Format

\*\*Success Response:\*\*

```json

{

"success": true,

"data": {

// Resource data

},

"message": "Operation completed successfully"

}

```

\*\*Error Response:\*\*

```json

{

"success": false,

"error": {

"code": "RESOURCE\_NOT\_FOUND",

"message": "Project with ID 123 not found",

"details": {

"project\_id": 123

}

}

}

```

\*\*List Response (Paginated):\*\*

```json

{

"success": true,

"data": {

"items": [...],

"total": 42,

"page": 1,

"page\_size": 20,

"total\_pages": 3

}

}

```

---

### Pagination

\*\*Query Parameters:\*\*

- `page`: Page number (1-indexed, default: 1)

- `page\_size`: Items per page (default: 20, max: 100)

\*\*Example:\*\*

```http

GET /api/projects?page=2&page\_size=10

```

\*\*Response:\*\*

```json

{

"success": true,

"data": {

"items": [...],

"page": 2,

"page\_size": 10,

"total": 42,

"total\_pages": 5,

"has\_next": true,

"has\_prev": true

}

}

```

---

### Sorting

\*\*Query Parameter:\*\*

- `sort`: Field name with optional direction (`+` ascending, `-` descending)

\*\*Examples:\*\*

```http

GET /api/projects?sort=-created\_at # Newest first

GET /api/projects?sort=+name # Alphabetical

GET /api/projects?sort=-updated\_at # Recently updated

```

---

### Filtering

\*\*Query Parameters:\*\* Field-specific filters

\*\*Examples:\*\*

```http

GET /api/projects?status=completed

GET /api/projects?language=en

GET /api/projects?status=completed&sort=-created\_at

```

---

## Error Handling

### Error Response Structure

```typescript

interface ErrorResponse {

success: false;

error: {

code: string; // Machine-readable error code

message: string; // Human-readable message

details?: object; // Optional additional context

field\_errors?: object; // Validation errors per field

};

}

```

### Error Codes

| Code | HTTP Status | Description |

|------|-------------|-------------|

| `VALIDATION\_ERROR` | 400 | Request validation failed |

| `RESOURCE\_NOT\_FOUND` | 404 | Requested resource doesn't exist |

| `DUPLICATE\_RESOURCE` | 409 | Resource already exists |

| `TRANSCRIPTION\_FAILED` | 500 | Transcription process failed |

| `MODEL\_NOT\_FOUND` | 404 | Whisper model not available |

| `AUDIO\_FILE\_INVALID` | 400 | Audio file corrupted or unsupported |

| `EXPORT\_FAILED` | 500 | Export generation failed |

| `DATABASE\_ERROR` | 500 | Database operation failed |

| `FILE\_NOT\_FOUND` | 404 | File not found on filesystem |

| `INSUFFICIENT\_DISK\_SPACE` | 507 | Not enough disk space |

| `OPERATION\_CANCELLED` | 409 | User cancelled operation |

---

### Validation Errors

\*\*Pydantic Validation:\*\*

```json

{

"success": false,

"error": {

"code": "VALIDATION\_ERROR",

"message": "Request validation failed",

"field\_errors": {

"name": ["Field required"],

"audio\_duration": ["Ensure this value is greater than 0"]

}

}

}

```

---

## API Endpoints

### Endpoint Summary

| Category | Endpoint | Method | Description |

|----------|----------|--------|-------------|

| \*\*Health\*\* | `/api/health` | GET | Health check |

| \*\*Projects\*\* | `/api/projects` | GET | List projects |

| | `/api/projects` | POST | Create project |

| | `/api/projects/{id}` | GET | Get project details |

| | `/api/projects/{id}` | PUT | Update project |

| | `/api/projects/{id}` | DELETE | Delete project |

| \*\*Transcription\*\* | `/api/transcribe` | POST | Start transcription |

| | `/api/transcribe/{id}` | GET | Get transcription status |

| | `/api/transcribe/{id}/cancel` | POST | Cancel transcription |

| | `/api/transcribe/{id}/progress` | GET (SSE) | Stream progress updates |

| \*\*Transcript\*\* | `/api/transcripts/{id}` | GET | Get full transcript |

| | `/api/transcripts/{id}/segments` | GET | Get segments |

| | `/api/transcripts/{id}/words` | GET | Get words in range |

| \*\*Editor\*\* | `/api/editor/words/{id}` | PUT | Update word |

| | `/api/editor/segments/{id}` | PUT | Update segment |

| | `/api/editor/split` | POST | Split segment |

| | `/api/editor/merge` | POST | Merge segments |

| | `/api/editor/search` | POST | Search transcript |

| \*\*Export\*\* | `/api/export` | POST | Export transcript |

| | `/api/exports/{project\_id}` | GET | List exports |

| \*\*Audio\*\* | `/api/audio/upload` | POST | Upload audio file |

| | `/api/audio/{id}/metadata` | GET | Get audio metadata |

| \*\*Settings\*\* | `/api/settings` | GET | Get all settings |

| | `/api/settings` | PUT | Update settings |

| | `/api/settings/{key}` | GET | Get setting by key |

| \*\*Models\*\* | `/api/models` | GET | List Whisper models |

| | `/api/models/{name}/download` | POST | Download model |

| | `/api/models/{name}` | DELETE | Delete model |

---

## API Endpoints (Detailed)

### Health Check

#### `GET /api/health`

\*\*Description:\*\* Check if backend is running and ready

\*\*Request:\*\*

```http

GET /api/health HTTP/1.1

Host: 127.0.0.1:8000

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"status": "healthy",

"version": "1.0.0",

"uptime\_seconds": 3600,

"database\_connected": true,

"models\_available": ["tiny", "base", "small"]

}

}

```

---

### Projects

#### `GET /api/projects`

\*\*Description:\*\* List all projects (excluding soft-deleted)

\*\*Query Parameters:\*\*

| Parameter | Type | Required | Default | Description |

|-----------|------|----------|---------|-------------|

| `page` | integer | No | 1 | Page number |

| `page\_size` | integer | No | 20 | Items per page (max 100) |

| `sort` | string | No | `-created\_at` | Sort field and direction |

| `status` | string | No | - | Filter by status |

| `search` | string | No | - | Search by project name |

\*\*Request:\*\*

```http

GET /api/projects?page=1&page\_size=20&sort=-created\_at HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"items": [

{

"id": 1,

"name": "Interview with John Doe",

"audio\_path": "C:\\Users\\..\\audio.mp3",

"audio\_format": "mp3",

"audio\_duration": 3600.5,

"status": "completed",

"model\_used": "medium",

"language": "en",

"transcription\_progress": 100.0,

"created\_at": "2025-01-15T10:30:00Z",

"updated\_at": "2025-01-15T11:45:00Z",

"transcript\_summary": {

"total\_words": 5432,

"total\_segments": 234,

"avg\_confidence": 0.89

}

}

],

"total": 42,

"page": 1,

"page\_size": 20,

"total\_pages": 3,

"has\_next": true,

"has\_prev": false

}

}

```

---

#### `POST /api/projects`

\*\*Description:\*\* Create new project (import audio file)

\*\*Request Body:\*\*

```json

{

"name": "My Interview",

"audio\_path": "C:\\Users\\Alice\\audio.mp3",

"language": "en" // Optional: Language hint for transcription

}

```

\*\*Request:\*\*

```http

POST /api/projects HTTP/1.1

Content-Type: application/json

{

"name": "My Interview",

"audio\_path": "C:\\Users\\Alice\\audio.mp3"

}

```

\*\*Response (201 Created):\*\*

```json

{

"success": true,

"data": {

"id": 43,

"name": "My Interview",

"audio\_path": "C:\\Users\\Alice\\audio.mp3",

"audio\_format": "mp3",

"audio\_duration": 1234.5,

"audio\_sample\_rate": 44100,

"audio\_channels": 2,

"audio\_file\_size": 29847563,

"status": "pending",

"model\_used": null,

"language": "en",

"transcription\_progress": 0.0,

"created\_at": "2025-01-16T09:00:00Z",

"updated\_at": "2025-01-16T09:00:00Z"

},

"message": "Project created successfully"

}

```

\*\*Validation:\*\*

- `name`: Required, 1-255 characters

- `audio\_path`: Required, must exist, must be supported format

- `language`: Optional, ISO 639-1 code (2 chars)

\*\*Error Responses:\*\*

```json

// 400 Bad Request - Invalid audio file

{

"success": false,

"error": {

"code": "AUDIO\_FILE\_INVALID",

"message": "Audio file is corrupted or in unsupported format",

"details": {

"audio\_path": "C:\\Users\\Alice\\audio.mp3",

"supported\_formats": ["mp3", "wav", "m4a", "flac", "ogg"]

}

}

}

// 404 Not Found - File doesn't exist

{

"success": false,

"error": {

"code": "FILE\_NOT\_FOUND",

"message": "Audio file not found at specified path",

"details": {

"audio\_path": "C:\\Users\\Alice\\audio.mp3"

}

}

}

```

---

#### `GET /api/projects/{id}`

\*\*Description:\*\* Get project details with transcript summary

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Project ID |

\*\*Request:\*\*

```http

GET /api/projects/1 HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"id": 1,

"name": "Interview with John Doe",

"audio\_path": "C:\\Users\\..\\audio.mp3",

"audio\_format": "mp3",

"audio\_duration": 3600.5,

"audio\_sample\_rate": 44100,

"audio\_channels": 2,

"audio\_file\_size": 86123456,

"status": "completed",

"model\_used": "medium",

"language": "en",

"transcription\_progress": 100.0,

"created\_at": "2025-01-15T10:30:00Z",

"updated\_at": "2025-01-15T11:45:00Z",

"transcript": {

"id": 1,

"language\_detected": "en",

"language\_probability": 0.98,

"total\_segments": 234,

"total\_words": 5432,

"total\_duration": 3600.5,

"avg\_confidence": 0.89,

"transcribed\_at": "2025-01-15T11:45:00Z"

},

"settings": {

"playback\_speed": 1.0,

"show\_timestamps": false,

"show\_confidence": true,

"confidence\_threshold": 0.7

}

}

}

```

\*\*Error Response (404):\*\*

```json

{

"success": false,

"error": {

"code": "RESOURCE\_NOT\_FOUND",

"message": "Project with ID 999 not found",

"details": {

"project\_id": 999

}

}

}

```

---

#### `PUT /api/projects/{id}`

\*\*Description:\*\* Update project metadata

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Project ID |

\*\*Request Body:\*\*

```json

{

"name": "Updated Project Name"

}

```

\*\*Request:\*\*

```http

PUT /api/projects/1 HTTP/1.1

Content-Type: application/json

{

"name": "Updated Interview Title"

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"id": 1,

"name": "Updated Interview Title",

"updated\_at": "2025-01-16T10:00:00Z"

},

"message": "Project updated successfully"

}

```

---

#### `DELETE /api/projects/{id}`

\*\*Description:\*\* Soft-delete project (sets `is\_deleted = true`)

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Project ID |

\*\*Request:\*\*

```http

DELETE /api/projects/1 HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"message": "Project deleted successfully"

}

```

\*\*Note:\*\* Soft delete preserves data. Hard delete can be implemented as separate admin endpoint.

---

### Transcription

#### `POST /api/transcribe`

\*\*Description:\*\* Start transcription for a project

\*\*Request Body:\*\*

```json

{

"project\_id": 1,

"model": "medium", // tiny, base, small, medium, large

"language": "en", // Optional: Language hint

"task": "transcribe", // transcribe | translate (to English)

"word\_timestamps": true, // Default: true

"vad\_filter": true // Voice Activity Detection

}

```

\*\*Request:\*\*

```http

POST /api/transcribe HTTP/1.1

Content-Type: application/json

{

"project\_id": 1,

"model": "medium",

"language": "en"

}

```

\*\*Response (202 Accepted):\*\*

```json

{

"success": true,

"data": {

"transcription\_id": "txn\_abc123",

"project\_id": 1,

"status": "started",

"estimated\_duration\_seconds": 180,

"progress\_url": "/api/transcribe/txn\_abc123/progress"

},

"message": "Transcription started"

}

```

\*\*Error Responses:\*\*

```json

// 404 - Model not found

{

"success": false,

"error": {

"code": "MODEL\_NOT\_FOUND",

"message": "Whisper model 'large' not found. Please download it first.",

"details": {

"model": "large",

"available\_models": ["tiny", "base", "small", "medium"]

}

}

}

// 409 - Project already transcribing

{

"success": false,

"error": {

"code": "OPERATION\_IN\_PROGRESS",

"message": "Project is already being transcribed",

"details": {

"project\_id": 1,

"current\_status": "transcribing"

}

}

}

```

---

#### `GET /api/transcribe/{id}`

\*\*Description:\*\* Get transcription status

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | string | Transcription ID |

\*\*Request:\*\*

```http

GET /api/transcribe/txn\_abc123 HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"transcription\_id": "txn\_abc123",

"project\_id": 1,

"status": "in\_progress", // started, in\_progress, completed, failed, cancelled

"progress": 67.5, // Percentage (0-100)

"current\_segment": 158,

"total\_segments": 234,

"elapsed\_seconds": 120,

"estimated\_remaining\_seconds": 60,

"started\_at": "2025-01-16T10:00:00Z",

"updated\_at": "2025-01-16T10:02:00Z"

}

}

```

---

#### `POST /api/transcribe/{id}/cancel`

\*\*Description:\*\* Cancel in-progress transcription

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | string | Transcription ID |

\*\*Request:\*\*

```http

POST /api/transcribe/txn\_abc123/cancel HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"transcription\_id": "txn\_abc123",

"status": "cancelled"

},

"message": "Transcription cancelled"

}

```

---

#### `GET /api/transcribe/{id}/progress` (Server-Sent Events)

\*\*Description:\*\* Stream real-time transcription progress

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | string | Transcription ID |

\*\*Request:\*\*

```http

GET /api/transcribe/txn\_abc123/progress HTTP/1.1

Accept: text/event-stream

```

\*\*Response (200 OK, streaming):\*\*

```http

HTTP/1.1 200 OK

Content-Type: text/event-stream

Cache-Control: no-cache

Connection: keep-alive

event: progress

data: {"progress": 10.5, "segment": 24, "total\_segments": 234}

event: progress

data: {"progress": 25.0, "segment": 58, "total\_segments": 234}

event: segment\_complete

data: {"segment\_id": 58, "text": "This is the transcribed text...", "start": 120.5, "end": 125.3}

event: progress

data: {"progress": 100.0, "segment": 234, "total\_segments": 234}

event: complete

data: {"transcription\_id": "txn\_abc123", "status": "completed"}

```

\*\*Event Types:\*\*

- `progress`: Progress update

- `segment\_complete`: Segment transcribed

- `info`: Language detection info

- `complete`: Transcription finished

- `error`: Transcription failed

---

### Transcript

#### `GET /api/transcripts/{id}`

\*\*Description:\*\* Get full transcript with all segments and words

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Transcript ID (same as project ID) |

\*\*Query Parameters:\*\*

| Parameter | Type | Required | Default | Description |

|-----------|------|----------|---------|-------------|

| `include\_words` | boolean | No | true | Include word-level data |

\*\*Request:\*\*

```http

GET /api/transcripts/1?include\_words=true HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"id": 1,

"project\_id": 1,

"language\_detected": "en",

"language\_probability": 0.98,

"total\_segments": 234,

"total\_words": 5432,

"total\_duration": 3600.5,

"avg\_confidence": 0.89,

"segments": [

{

"id": 1,

"segment\_index": 0,

"start\_time": 0.0,

"end\_time": 5.3,

"text\_content": "This is the first sentence of the transcript.",

"avg\_confidence": 0.92,

"word\_count": 8,

"words": [

{

"id": 1,

"word\_index": 0,

"word\_text": "This",

"start\_time": 0.0,

"end\_time": 0.3,

"confidence": 0.95,

"manually\_edited": false

},

{

"id": 2,

"word\_index": 1,

"word\_text": "is",

"start\_time": 0.3,

"end\_time": 0.5,

"confidence": 0.98,

"manually\_edited": false

}

// ... more words

]

}

// ... more segments

]

}

}

```

\*\*Note:\*\* For large transcripts, consider pagination on segments.

---

#### `GET /api/transcripts/{id}/segments`

\*\*Description:\*\* Get segments with pagination

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Transcript ID |

\*\*Query Parameters:\*\*

| Parameter | Type | Required | Default | Description |

|-----------|------|----------|---------|-------------|

| `page` | integer | No | 1 | Page number |

| `page\_size` | integer | No | 50 | Segments per page |

| `include\_words` | boolean | No | false | Include word data |

\*\*Request:\*\*

```http

GET /api/transcripts/1/segments?page=1&page\_size=50 HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"items": [

{

"id": 1,

"segment\_index": 0,

"start\_time": 0.0,

"end\_time": 5.3,

"text\_content": "Segment text...",

"avg\_confidence": 0.92,

"word\_count": 8

}

],

"total": 234,

"page": 1,

"page\_size": 50,

"total\_pages": 5

}

}

```

---

#### `GET /api/transcripts/{id}/words`

\*\*Description:\*\* Get words in a time range (for audio sync)

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Transcript ID |

\*\*Query Parameters:\*\*

| Parameter | Type | Required | Default | Description |

|-----------|------|----------|---------|-------------|

| `start\_time` | float | Yes | - | Start time (seconds) |

| `end\_time` | float | Yes | - | End time (seconds) |

\*\*Request:\*\*

```http

GET /api/transcripts/1/words?start\_time=120.0&end\_time=180.0 HTTP/1.1

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"words": [

{

"id": 543,

"word\_text": "example",

"start\_time": 125.3,

"end\_time": 125.8,

"confidence": 0.89,

"segment\_id": 12

}

// ... words in range

],

"total": 87

}

}

```

---

### Editor

#### `PUT /api/editor/words/{id}`

\*\*Description:\*\* Update a single word (user edit)

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Word ID |

\*\*Request Body:\*\*

```json

{

"word\_text": "corrected",

"preserve\_timestamp": true // Keep original timestamps

}

```

\*\*Request:\*\*

```http

PUT /api/editor/words/543 HTTP/1.1

Content-Type: application/json

{

"word\_text": "corrected"

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"id": 543,

"word\_text": "corrected",

"original\_text": "example",

"manually\_edited": true,

"updated\_at": "2025-01-16T11:00:00Z"

},

"message": "Word updated successfully"

}

```

\*\*Side Effects:\*\*

- Sets `manually\_edited = true`

- Stores `original\_text`

- Updates parent segment's `text\_content` (trigger)

- Updates segment's `updated\_at`

---

#### `PUT /api/editor/segments/{id}`

\*\*Description:\*\* Update segment text (bulk edit)

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | integer | Segment ID |

\*\*Request Body:\*\*

```json

{

"text\_content": "This is the new segment text."

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"id": 1,

"text\_content": "This is the new segment text.",

"updated\_at": "2025-01-16T11:05:00Z"

},

"message": "Segment updated successfully"

}

```

\*\*Note:\*\* This replaces entire segment text. Word-level timestamps may be lost if words are added/removed. Consider re-tokenizing.

---

#### `POST /api/editor/split`

\*\*Description:\*\* Split a segment at cursor position

\*\*Request Body:\*\*

```json

{

"segment\_id": 1,

"split\_position": 45 // Character position in segment text

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"original\_segment\_id": 1,

"new\_segment\_id": 235,

"segments": [

{

"id": 1,

"text\_content": "First part of the segment.",

"start\_time": 0.0,

"end\_time": 2.5

},

{

"id": 235,

"text\_content": "Second part of the segment.",

"start\_time": 2.5,

"end\_time": 5.3

}

]

},

"message": "Segment split successfully"

}

```

\*\*Logic:\*\*

- Redistribute words between segments

- Adjust timestamps based on word boundaries

- Update segment indices for all following segments

---

#### `POST /api/editor/merge`

\*\*Description:\*\* Merge two adjacent segments

\*\*Request Body:\*\*

```json

{

"segment\_ids": [1, 2] // Must be consecutive

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"merged\_segment\_id": 1,

"deleted\_segment\_id": 2,

"segment": {

"id": 1,

"text\_content": "First segment. Second segment.",

"start\_time": 0.0,

"end\_time": 10.5,

"word\_count": 15

}

},

"message": "Segments merged successfully"

}

```

---

#### `POST /api/editor/search`

\*\*Description:\*\* Full-text search in transcript

\*\*Request Body:\*\*

```json

{

"transcript\_id": 1,

"query": "important phrase",

"case\_sensitive": false,

"whole\_word": false

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"results": [

{

"segment\_id": 45,

"segment\_text": "...contains important phrase in context...",

"start\_time": 234.5,

"end\_time": 240.2,

"match\_position": 12,

"match\_length": 16

}

],

"total\_matches": 3

}

}

```

---

### Export

#### `POST /api/export`

\*\*Description:\*\* Export transcript to document format

\*\*Request Body:\*\*

```json

{

"project\_id": 1,

"format": "docx", // docx, txt, srt, json

"options": {

"include\_timestamps": true,

"timestamp\_format": "MM:SS", // HH:MM:SS, MM:SS, seconds

"font\_family": "Arial",

"font\_size": 12,

"embed\_fonts": false,

"include\_metadata": true,

"include\_confidence": false

}

}

```

\*\*Request:\*\*

```http

POST /api/export HTTP/1.1

Content-Type: application/json

{

"project\_id": 1,

"format": "docx",

"options": {

"include\_timestamps": true

}

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"export\_id": 12,

"file\_path": "C:\\Users\\Alice\\Documents\\transcript\_20250116.docx",

"file\_size\_bytes": 45678,

"word\_count": 5432,

"format": "docx",

"exported\_at": "2025-01-16T12:00:00Z"

},

"message": "Export completed successfully"

}

```

\*\*For large exports, use async pattern:\*\*

```json

// Response (202 Accepted)

{

"success": true,

"data": {

"export\_id": 12,

"status": "processing",

"status\_url": "/api/export/12/status"

}

}

```

---

#### `GET /api/exports/{project\_id}`

\*\*Description:\*\* List export history for a project

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `project\_id` | integer | Project ID |

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"exports": [

{

"id": 12,

"format": "docx",

"file\_path": "C:\\Users\\Alice\\Documents\\transcript\_20250116.docx",

"file\_size\_bytes": 45678,

"exported\_at": "2025-01-16T12:00:00Z"

}

],

"total": 3

}

}

```

---

### Audio

#### `POST /api/audio/upload`

\*\*Description:\*\* Upload audio file (alternative to file path)

\*\*Request:\*\*

```http

POST /api/audio/upload HTTP/1.1

Content-Type: multipart/form-data; boundary=----WebKitFormBoundary

------WebKitFormBoundary

Content-Disposition: form-data; name="file"; filename="interview.mp3"

Content-Type: audio/mpeg

[binary audio data]

------WebKitFormBoundary--

```

\*\*Response (201 Created):\*\*

```json

{

"success": true,

"data": {

"file\_id": "aud\_xyz789",

"file\_path": "C:\\Users\\Alice\\AppData\\Local\\TranscriptionSuite\\audio\\aud\_xyz789.mp3",

"file\_size": 29847563,

"duration": 1234.5,

"format": "mp3",

"sample\_rate": 44100,

"channels": 2

},

"message": "Audio uploaded successfully"

}

```

\*\*Note:\*\* Use this to copy audio to managed directory. File path approach is also supported.

---

#### `GET /api/audio/{id}/metadata`

\*\*Description:\*\* Get audio file metadata

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `id` | string | File ID or project ID |

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"duration": 1234.5,

"sample\_rate": 44100,

"channels": 2,

"bit\_rate": 192000,

"format": "mp3",

"codec": "mp3",

"file\_size": 29847563

}

}

```

---

### Settings

#### `GET /api/settings`

\*\*Description:\*\* Get all application settings

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"default\_model": "base",

"compute\_device": "auto",

"theme": "light",

"autosave\_interval": 30,

"show\_onboarding": false,

"telemetry\_enabled": false,

"installed\_models": ["tiny", "base", "small", "medium"]

}

}

```

---

#### `PUT /api/settings`

\*\*Description:\*\* Update multiple settings

\*\*Request Body:\*\*

```json

{

"default\_model": "medium",

"theme": "dark",

"autosave\_interval": 60

}

```

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"updated\_settings": ["default\_model", "theme", "autosave\_interval"]

},

"message": "Settings updated successfully"

}

```

---

#### `GET /api/settings/{key}`

\*\*Description:\*\* Get single setting by key

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `key` | string | Setting key |

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"key": "default\_model",

"value": "medium",

"data\_type": "string"

}

}

```

---

### Models

#### `GET /api/models`

\*\*Description:\*\* List all Whisper models (available and installed)

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"models": [

{

"name": "tiny",

"size\_mb": 75,

"installed": true,

"path": "C:\\..\\models\\whisper-tiny",

"description": "Fastest, lowest accuracy"

},

{

"name": "base",

"size\_mb": 142,

"installed": true,

"path": "C:\\..\\models\\whisper-base",

"description": "Good balance for quick tasks"

},

{

"name": "small",

"size\_mb": 466,

"installed": true,

"path": "C:\\..\\models\\whisper-small",

"description": "Better accuracy, slower"

},

{

"name": "medium",

"size\_mb": 1464,

"installed": false,

"download\_url": "internal",

"description": "High accuracy, requires GPU"

},

{

"name": "large-v2",

"size\_mb": 2870,

"installed": false,

"download\_url": "internal",

"description": "Best accuracy, very slow"

}

]

}

}

```

---

#### `POST /api/models/{name}/download`

\*\*Description:\*\* Download and install a Whisper model

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `name` | string | Model name (tiny, base, small, medium, large-v2) |

\*\*Response (202 Accepted):\*\*

```json

{

"success": true,

"data": {

"download\_id": "dl\_abc123",

"model\_name": "medium",

"status": "downloading",

"progress\_url": "/api/models/medium/download/status"

},

"message": "Model download started"

}

```

\*\*Progress (SSE):\*\*

```http

GET /api/models/medium/download/status HTTP/1.1

Accept: text/event-stream

event: progress

data: {"progress": 35.5, "downloaded\_mb": 520, "total\_mb": 1464}

event: complete

data: {"model\_name": "medium", "path": "C:\\..\\models\\whisper-medium"}

```

---

#### `DELETE /api/models/{name}`

\*\*Description:\*\* Delete installed model to free disk space

\*\*Path Parameters:\*\*

| Parameter | Type | Description |

|-----------|------|-------------|

| `name` | string | Model name |

\*\*Response (200 OK):\*\*

```json

{

"success": true,

"data": {

"model\_name": "medium",

"freed\_space\_mb": 1464

},

"message": "Model deleted successfully"

}

```

---

## Request/Response Models

### Pydantic Schemas

```python

# backend/schemas/project\_schema.py

from pydantic import BaseModel, Field, field\_validator

from typing import Optional

from datetime import datetime

class ProjectCreate(BaseModel):

name: str = Field(..., min\_length=1, max\_length=255)

audio\_path: str = Field(..., min\_length=1, max\_length=512)

language: Optional[str] = Field(None, min\_length=2, max\_length=10)

@field\_validator('audio\_path')

def validate\_audio\_path(cls, v):

from pathlib import Path

if not Path(v).exists():

raise ValueError(f"Audio file not found: {v}")

return v

class ProjectResponse(BaseModel):

id: int

name: str

audio\_path: str

audio\_format: str

audio\_duration: Optional[float]

status: str

model\_used: Optional[str]

language: Optional[str]

transcription\_progress: float

created\_at: datetime

updated\_at: datetime

class Config:

from\_attributes = True

class ProjectUpdate(BaseModel):

name: Optional[str] = Field(None, min\_length=1, max\_length=255)

```

```python

# backend/schemas/transcription\_schema.py

from pydantic import BaseModel, Field

from typing import Optional, Literal

class TranscriptionRequest(BaseModel):

project\_id: int

model: Literal["tiny", "base", "small", "medium", "large", "large-v2"]

language: Optional[str] = None

task: Literal["transcribe", "translate"] = "transcribe"

word\_timestamps: bool = True

vad\_filter: bool = True

class TranscriptionResponse(BaseModel):

transcription\_id: str

project\_id: int

status: str

estimated\_duration\_seconds: Optional[int]

progress\_url: str

```

```python

# backend/schemas/export\_schema.py

from pydantic import BaseModel

from typing import Optional, Dict, Any

class ExportRequest(BaseModel):

project\_id: int

format: Literal["docx", "txt", "srt", "json"]

options: Optional[Dict[str, Any]] = {}

class ExportResponse(BaseModel):

export\_id: int

file\_path: str

file\_size\_bytes: int

word\_count: int

format: str

exported\_at: datetime

```

---

## Status Codes

### HTTP Status Code Usage

| Status Code | Usage | Example |

|-------------|-------|---------|

| \*\*200 OK\*\* | Successful GET, PUT, DELETE | Project retrieved |

| \*\*201 Created\*\* | Successful POST (resource created) | Project created |

| \*\*202 Accepted\*\* | Async operation started | Transcription started |

| \*\*204 No Content\*\* | Successful DELETE (no response body) | - |

| \*\*400 Bad Request\*\* | Validation error, invalid input | Invalid audio format |

| \*\*404 Not Found\*\* | Resource doesn't exist | Project not found |

| \*\*409 Conflict\*\* | Resource conflict, duplicate | Project already transcribing |

| \*\*422 Unprocessable Entity\*\* | Pydantic validation error | Missing required field |

| \*\*500 Internal Server Error\*\* | Server error | Database error |

| \*\*507 Insufficient Storage\*\* | Disk space error | Not enough space for model download |

---

## Versioning Strategy

### Current Approach (v1.0)

\*\*No Versioning in URLs\*\*

- API is internal (localhost only)

- Breaking changes will be avoided

- If needed, prefix with `/api/v2/` in future

### Future Versioning (v2.0+)

\*\*URL Versioning:\*\*

```

/api/v1/projects

/api/v2/projects

```

\*\*Header Versioning (Alternative):\*\*

```http

Accept: application/vnd.transcription.v2+json

```

\*\*Deprecation Policy:\*\*

- Announce breaking changes 6 months in advance

- Support both versions during transition

- Sunset old version after migration period

---

## Rate Limiting

### Current State (v1.0)

\*\*No Rate Limiting\*\*

- Single-user, local-only application

- No risk of abuse

- Backend resources controlled by single user

### Future (v2.0+)

If remote access is added:

```python

from fastapi import Request

from slowapi import Limiter

from slowapi.util import get\_remote\_address

limiter = Limiter(key\_func=get\_remote\_address)

@app.get("/api/projects")

@limiter.limit("100/minute")

async def get\_projects(request: Request):

...

```

---

## WebSocket/SSE Events

### Server-Sent Events (SSE)

\*\*Used for:\*\*

- Transcription progress

- Model download progress

- Long-running exports

\*\*Format:\*\*

```

event: <event\_type>

data: <json\_payload>

```

\*\*Example Client (TypeScript):\*\*

```typescript

const eventSource = new EventSource('http://localhost:8000/api/transcribe/txn\_abc123/progress');

eventSource.addEventListener('progress', (event) => {

const data = JSON.parse(event.data);

console.log(`Progress: ${data.progress}%`);

});

eventSource.addEventListener('complete', (event) => {

console.log('Transcription complete');

eventSource.close();

});

eventSource.addEventListener('error', (event) => {

console.error('SSE error', event);

eventSource.close();

});

```

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: System architecture context

- \*\*[04\_DATABASE\_DESIGN.md](04\_DATABASE\_DESIGN.md)\*\*: Database models backing this API

- \*\*[06\_FRONTEND\_ARCHITECTURE.md](06\_FRONTEND\_ARCHITECTURE.md)\*\*: Frontend consuming this API

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Backend implementation

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: API coding conventions

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*QA Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial API specification |

---

\*\*End of Document 05: API Specification\*\*

# Document 6 of 20: Frontend Architecture

---

# 06\_FRONTEND\_ARCHITECTURE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Frontend Architecture Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Frontend Lead, UX Lead, Engineering Lead |

---

## Table of Contents

1. [Frontend Overview](#frontend-overview)

2. [Technology Stack](#technology-stack)

3. [Project Structure](#project-structure)

4. [Component Architecture](#component-architecture)

5. [State Management](#state-management)

6. [Routing](#routing)

7. [Data Flow](#data-flow)

8. [Custom Hooks](#custom-hooks)

9. [UI Component Library](#ui-component-library)

10. [Styling Strategy](#styling-strategy)

11. [Performance Optimization](#performance-optimization)

12. [Error Handling](#error-handling)

13. [Testing Strategy](#testing-strategy)

14. [Accessibility](#accessibility)

---

## Frontend Overview

### Architecture Pattern

\*\*Component-Based Architecture with Hooks\*\*

The frontend follows a \*\*modern React architecture\*\* with:

- \*\*Functional components\*\* with hooks (no class components)

- \*\*Composition over inheritance\*\*

- \*\*Unidirectional data flow\*\*

- \*\*Separated concerns\*\* (presentation, logic, state)

- \*\*Type safety\*\* with TypeScript

### Design Philosophy

1. \*\*Component Isolation\*\*: Each component is self-contained and reusable

2. \*\*Single Responsibility\*\*: Components do one thing well

3. \*\*Declarative UI\*\*: Describe what to render, not how

4. \*\*Minimal State\*\*: Keep state as close to usage as possible

5. \*\*Performance First\*\*: Lazy loading, memoization, virtualization

6. \*\*Accessibility First\*\*: WCAG 2.1 AA compliance from start

---

## Technology Stack

### Core Technologies

| Technology | Version | Purpose |

|------------|---------|---------|

| \*\*React\*\* | 18.2+ | UI framework |

| \*\*TypeScript\*\* | 5.0+ | Type safety |

| \*\*Vite\*\* | 5.0+ | Build tool and dev server |

| \*\*Tauri\*\* | 1.5+ | Desktop shell |

### State Management

| Library | Purpose |

|---------|---------|

| \*\*Zustand\*\* | Global state (projects, editor) |

| \*\*React Context\*\* | Theme, settings, auth (future) |

| \*\*React Query\*\* | Server state caching |

| \*\*React Hook Form\*\* | Form state |

### UI & Styling

| Library | Purpose |

|---------|---------|

| \*\*Tailwind CSS\*\* | Utility-first styling |

| \*\*CSS Modules\*\* | Component-scoped styles |

| \*\*Headless UI\*\* | Unstyled accessible components |

| \*\*Radix UI\*\* | Accessible primitives (alternative) |

| \*\*Lucide React\*\* | Icon library |

### Audio & Waveform

| Library | Purpose |

|---------|---------|

| \*\*WaveSurfer.js\*\* | Waveform visualization |

| \*\*Howler.js\*\* | Audio playback (alternative to native) |

| \*\*Web Audio API\*\* | Native browser audio |

### Utilities

| Library | Purpose |

|---------|---------|

| \*\*Axios\*\* | HTTP client |

| \*\*date-fns\*\* | Date manipulation |

| \*\*clsx\*\* | Conditional className utility |

| \*\*react-hot-toast\*\* | Toast notifications |

| \*\*react-error-boundary\*\* | Error boundaries |

---

## Project Structure

### Folder Structure

```

frontend/

├── public/

│ ├── index.html

│ └── assets/

│ ├── logo.svg

│ └── fonts/

│

├── src/

│ ├── main.tsx # Entry point

│ ├── App.tsx # Root component

│ ├── vite-env.d.ts # Vite type definitions

│ │

│ ├── components/ # React components

│ │ ├── AudioPlayer/

│ │ │ ├── AudioPlayer.tsx

│ │ │ ├── AudioPlayer.module.css

│ │ │ ├── Waveform.tsx

│ │ │ ├── PlaybackControls.tsx

│ │ │ ├── Timeline.tsx

│ │ │ ├── VolumeControl.tsx

│ │ │ └── index.ts # Barrel export

│ │ │

│ │ ├── TranscriptEditor/

│ │ │ ├── TranscriptEditor.tsx

│ │ │ ├── TranscriptEditor.module.css

│ │ │ ├── EditorToolbar.tsx

│ │ │ ├── WordHighlighter.tsx

│ │ │ ├── ConfidenceBadge.tsx

│ │ │ ├── TimestampMarker.tsx

│ │ │ └── index.ts

│ │ │

│ │ ├── ProjectLibrary/

│ │ │ ├── ProjectLibrary.tsx

│ │ │ ├── ProjectCard.tsx

│ │ │ ├── ProjectList.tsx

│ │ │ ├── ProjectGrid.tsx

│ │ │ ├── SearchBar.tsx

│ │ │ ├── FilterPanel.tsx

│ │ │ └── index.ts

│ │ │

│ │ ├── Dialogs/

│ │ │ ├── TranscribeDialog.tsx

│ │ │ ├── ExportDialog.tsx

│ │ │ ├── SettingsDialog.tsx

│ │ │ ├── ConfirmDialog.tsx

│ │ │ └── index.ts

│ │ │

│ │ ├── Settings/

│ │ │ ├── SettingsPanel.tsx

│ │ │ ├── GeneralSettings.tsx

│ │ │ ├── ModelManager.tsx

│ │ │ ├── PerformanceSettings.tsx

│ │ │ ├── AppearanceSettings.tsx

│ │ │ └── index.ts

│ │ │

│ │ └── Common/ # Reusable UI components

│ │ ├── Button.tsx

│ │ ├── Input.tsx

│ │ ├── Select.tsx

│ │ ├── Modal.tsx

│ │ ├── Tooltip.tsx

│ │ ├── Spinner.tsx

│ │ ├── ProgressBar.tsx

│ │ ├── Badge.tsx

│ │ ├── Card.tsx

│ │ └── index.ts

│ │

│ ├── pages/ # Page-level components

│ │ ├── HomePage.tsx

│ │ ├── ProjectPage.tsx

│ │ ├── SettingsPage.tsx

│ │ └── NotFoundPage.tsx

│ │

│ ├── hooks/ # Custom React hooks

│ │ ├── useAudioPlayer.ts

│ │ ├── useTranscript.ts

│ │ ├── useProject.ts

│ │ ├── useKeyboardShortcuts.ts

│ │ ├── useAutosave.ts

│ │ ├── useDebounce.ts

│ │ ├── useLocalStorage.ts

│ │ └── index.ts

│ │

│ ├── store/ # Zustand stores

│ │ ├── projectStore.ts

│ │ ├── editorStore.ts

│ │ ├── audioStore.ts

│ │ ├── settingsStore.ts

│ │ └── index.ts

│ │

│ ├── services/ # API and external services

│ │ ├── api.ts # Axios instance

│ │ ├── projectService.ts

│ │ ├── transcriptionService.ts

│ │ ├── audioService.ts

│ │ ├── exportService.ts

│ │ ├── settingsService.ts

│ │ └── index.ts

│ │

│ ├── types/ # TypeScript type definitions

│ │ ├── project.ts

│ │ ├── transcript.ts

│ │ ├── audio.ts

│ │ ├── export.ts

│ │ ├── api.ts

│ │ └── index.ts

│ │

│ ├── utils/ # Utility functions

│ │ ├── formatTime.ts

│ │ ├── formatBytes.ts

│ │ ├── validators.ts

│ │ ├── constants.ts

│ │ ├── logger.ts

│ │ └── index.ts

│ │

│ ├── contexts/ # React contexts

│ │ ├── ThemeContext.tsx

│ │ ├── SettingsContext.tsx

│ │ └── index.ts

│ │

│ ├── styles/ # Global styles

│ │ ├── globals.css

│ │ ├── themes.css

│ │ ├── typography.css

│ │ └── utilities.css

│ │

│ └── assets/ # Static assets

│ ├── icons/

│ ├── images/

│ └── fonts/

│

├── src-tauri/ # Tauri Rust code

│ ├── Cargo.toml

│ ├── tauri.conf.json

│ ├── build.rs

│ ├── src/

│ │ ├── main.rs

│ │ ├── commands.rs # Tauri IPC commands

│ │ ├── backend\_manager.rs # FastAPI process manager

│ │ └── file\_utils.rs

│ └── icons/

│

├── package.json

├── tsconfig.json

├── tsconfig.node.json

├── vite.config.ts

├── tailwind.config.js

├── postcss.config.js

└── .eslintrc.json

```

---

## Component Architecture

### Component Hierarchy

```mermaid

graph TB

App[App.tsx]

App --> Router[Router]

App --> ThemeProvider[ThemeProvider]

App --> ToastProvider[ToastProvider]

Router --> HomePage[HomePage]

Router --> ProjectPage[ProjectPage]

Router --> SettingsPage[SettingsPage]

HomePage --> ProjectLibrary[ProjectLibrary]

ProjectLibrary --> ProjectCard[ProjectCard]

ProjectLibrary --> SearchBar[SearchBar]

ProjectPage --> AudioPlayer[AudioPlayer]

ProjectPage --> TranscriptEditor[TranscriptEditor]

ProjectPage --> Toolbar[Toolbar]

AudioPlayer --> Waveform[Waveform]

AudioPlayer --> PlaybackControls[PlaybackControls]

TranscriptEditor --> EditorCanvas[EditorCanvas]

TranscriptEditor --> WordHighlighter[WordHighlighter]

SettingsPage --> SettingsPanel[SettingsPanel]

SettingsPanel --> GeneralSettings[GeneralSettings]

SettingsPanel --> ModelManager[ModelManager]

style App fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff

style ProjectPage fill:#50E3C2,stroke:#333,stroke-width:2px

style AudioPlayer fill:#FFE6CC,stroke:#333,stroke-width:2px

style TranscriptEditor fill:#E6CCE6,stroke:#333,stroke-width:2px

```

---

### Component Types

#### 1. Page Components

\*\*Responsibility:\*\* Top-level route components, layout, data fetching

\*\*Example:\*\*

```typescript

// src/pages/ProjectPage.tsx

import React, { useEffect } from 'react';

import { useParams } from 'react-router-dom';

import { AudioPlayer } from '../components/AudioPlayer';

import { TranscriptEditor } from '../components/TranscriptEditor';

import { useProject } from '../hooks/useProject';

export const ProjectPage: React.FC = () => {

const { projectId } = useParams<{ projectId: string }>();

const { project, transcript, isLoading, error } = useProject(projectId);

if (isLoading) return <LoadingSpinner />;

if (error) return <ErrorMessage error={error} />;

if (!project) return <NotFound />;

return (

<div className="project-page">

<ProjectHeader project={project} />

<div className="project-content">

<AudioPlayer audioPath={project.audio\_path} />

<TranscriptEditor transcript={transcript} />

</div>

</div>

);

};

```

---

#### 2. Feature Components

\*\*Responsibility:\*\* Complex domain features, compose smaller components

\*\*Example:\*\*

```typescript

// src/components/AudioPlayer/AudioPlayer.tsx

import React, { useRef, useEffect } from 'react';

import WaveSurfer from 'wavesurfer.js';

import { PlaybackControls } from './PlaybackControls';

import { Waveform } from './Waveform';

import { useAudioPlayer } from '../../hooks/useAudioPlayer';

import styles from './AudioPlayer.module.css';

interface AudioPlayerProps {

audioPath: string;

onTimeUpdate?: (time: number) => void;

}

export const AudioPlayer: React.FC<AudioPlayerProps> = ({

audioPath,

onTimeUpdate

}) => {

const {

isPlaying,

currentTime,

duration,

playbackSpeed,

play,

pause,

seekTo,

setPlaybackSpeed,

} = useAudioPlayer(audioPath);

useEffect(() => {

if (onTimeUpdate) {

onTimeUpdate(currentTime);

}

}, [currentTime, onTimeUpdate]);

return (

<div className={styles.audioPlayer}>

<Waveform

audioPath={audioPath}

currentTime={currentTime}

onSeek={seekTo}

/>

<PlaybackControls

isPlaying={isPlaying}

currentTime={currentTime}

duration={duration}

playbackSpeed={playbackSpeed}

onPlay={play}

onPause={pause}

onSeek={seekTo}

onSpeedChange={setPlaybackSpeed}

/>

</div>

);

};

```

---

#### 3. Presentation Components

\*\*Responsibility:\*\* Pure UI rendering, no business logic

\*\*Example:\*\*

```typescript

// src/components/Common/Button.tsx

import React from 'react';

import clsx from 'clsx';

import styles from './Button.module.css';

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {

variant?: 'primary' | 'secondary' | 'danger' | 'ghost';

size?: 'sm' | 'md' | 'lg';

isLoading?: boolean;

leftIcon?: React.ReactNode;

rightIcon?: React.ReactNode;

}

export const Button: React.FC<ButtonProps> = ({

children,

variant = 'primary',

size = 'md',

isLoading = false,

leftIcon,

rightIcon,

className,

disabled,

...props

}) => {

return (

<button

className={clsx(

styles.button,

styles[variant],

styles[size],

isLoading && styles.loading,

className

)}

disabled={disabled || isLoading}

{...props}

>

{isLoading && <Spinner className={styles.spinner} />}

{!isLoading && leftIcon && <span className={styles.leftIcon}>{leftIcon}</span>}

<span className={styles.label}>{children}</span>

{!isLoading && rightIcon && <span className={styles.rightIcon}>{rightIcon}</span>}

</button>

);

};

```

---

#### 4. Container Components (Custom Hooks Pattern)

\*\*Responsibility:\*\* Data fetching, state management logic

\*\*Example:\*\*

```typescript

// src/hooks/useProject.ts

import { useQuery } from '@tanstack/react-query';

import { projectService } from '../services/projectService';

export const useProject = (projectId: string | undefined) => {

const { data, isLoading, error, refetch } = useQuery({

queryKey: ['project', projectId],

queryFn: () => projectService.getProject(Number(projectId)),

enabled: !!projectId,

staleTime: 30000, // 30 seconds

});

return {

project: data?.data,

transcript: data?.data?.transcript,

isLoading,

error,

refetch,

};

};

```

---

### Component Patterns

#### Compound Components

\*\*Use Case:\*\* Components with shared implicit state

\*\*Example:\*\*

```typescript

// src/components/Tabs/Tabs.tsx

interface TabsContextValue {

activeTab: string;

setActiveTab: (tab: string) => void;

}

const TabsContext = React.createContext<TabsContextValue | undefined>(undefined);

export const Tabs: React.FC<{ defaultTab: string; children: React.ReactNode }> = ({

defaultTab,

children,

}) => {

const [activeTab, setActiveTab] = React.useState(defaultTab);

return (

<TabsContext.Provider value={{ activeTab, setActiveTab }}>

<div className="tabs">{children}</div>

</TabsContext.Provider>

);

};

export const TabList: React.FC<{ children: React.ReactNode }> = ({ children }) => {

return <div className="tab-list">{children}</div>;

};

export const Tab: React.FC<{ id: string; children: React.ReactNode }> = ({ id, children }) => {

const context = React.useContext(TabsContext);

if (!context) throw new Error('Tab must be used within Tabs');

return (

<button

className={context.activeTab === id ? 'active' : ''}

onClick={() => context.setActiveTab(id)}

>

{children}

</button>

);

};

export const TabPanel: React.FC<{ id: string; children: React.ReactNode }> = ({ id, children }) => {

const context = React.useContext(TabsContext);

if (!context) throw new Error('TabPanel must be used within Tabs');

return context.activeTab === id ? <div className="tab-panel">{children}</div> : null;

};

// Usage:

<Tabs defaultTab="general">

<TabList>

<Tab id="general">General</Tab>

<Tab id="models">Models</Tab>

</TabList>

<TabPanel id="general"><GeneralSettings /></TabPanel>

<TabPanel id="models"><ModelManager /></TabPanel>

</Tabs>

```

---

#### Render Props (Minimal Use)

\*\*Use Case:\*\* Share logic with maximum flexibility

\*\*Example:\*\*

```typescript

// src/components/VirtualList/VirtualList.tsx

interface VirtualListProps<T> {

items: T[];

itemHeight: number;

containerHeight: number;

renderItem: (item: T, index: number) => React.ReactNode;

}

export function VirtualList<T>({

items,

itemHeight,

containerHeight,

renderItem,

}: VirtualListProps<T>) {

const [scrollTop, setScrollTop] = React.useState(0);

const startIndex = Math.floor(scrollTop / itemHeight);

const endIndex = Math.ceil((scrollTop + containerHeight) / itemHeight);

const visibleItems = items.slice(startIndex, endIndex);

return (

<div

style={{ height: containerHeight, overflow: 'auto' }}

onScroll={(e) => setScrollTop(e.currentTarget.scrollTop)}

>

<div style={{ height: items.length \* itemHeight, position: 'relative' }}>

{visibleItems.map((item, index) => (

<div

key={startIndex + index}

style={{

position: 'absolute',

top: (startIndex + index) \* itemHeight,

height: itemHeight,

}}

>

{renderItem(item, startIndex + index)}

</div>

))}

</div>

</div>

);

}

```

---

## State Management

### State Architecture

```mermaid

graph LR

subgraph "Component State"

LocalState[useState]

FormState[React Hook Form]

end

subgraph "Global State (Zustand)"

ProjectStore[Project Store]

EditorStore[Editor Store]

AudioStore[Audio Store]

SettingsStore[Settings Store]

end

subgraph "Server State"

ReactQuery[React Query Cache]

end

subgraph "Context State"

ThemeContext[Theme Context]

SettingsContext[Settings Context]

end

LocalState --> Components[Components]

FormState --> Components

ProjectStore --> Components

EditorStore --> Components

AudioStore --> Components

SettingsStore --> Components

ReactQuery --> Components

ThemeContext --> Components

SettingsContext --> Components

```

---

### Zustand Stores

#### Project Store

```typescript

// src/store/projectStore.ts

import { create } from 'zustand';

import { devtools, persist } from 'zustand/middleware';

import { Project } from '../types/project';

interface ProjectState {

// State

projects: Project[];

currentProject: Project | null;

isLoading: boolean;

error: string | null;

// Actions

setProjects: (projects: Project[]) => void;

setCurrentProject: (project: Project | null) => void;

addProject: (project: Project) => void;

updateProject: (id: number, updates: Partial<Project>) => void;

deleteProject: (id: number) => void;

setLoading: (isLoading: boolean) => void;

setError: (error: string | null) => void;

clearError: () => void;

}

export const useProjectStore = create<ProjectState>()(

devtools(

persist(

(set) => ({

// Initial state

projects: [],

currentProject: null,

isLoading: false,

error: null,

// Actions

setProjects: (projects) => set({ projects }),

setCurrentProject: (project) => set({ currentProject: project }),

addProject: (project) =>

set((state) => ({ projects: [...state.projects, project] })),

updateProject: (id, updates) =>

set((state) => ({

projects: state.projects.map((p) =>

p.id === id ? { ...p, ...updates } : p

),

currentProject:

state.currentProject?.id === id

? { ...state.currentProject, ...updates }

: state.currentProject,

})),

deleteProject: (id) =>

set((state) => ({

projects: state.projects.filter((p) => p.id !== id),

currentProject:

state.currentProject?.id === id ? null : state.currentProject,

})),

setLoading: (isLoading) => set({ isLoading }),

setError: (error) => set({ error }),

clearError: () => set({ error: null }),

}),

{

name: 'project-storage',

partialize: (state) => ({ projects: state.projects }), // Only persist projects list

}

)

)

);

```

---

#### Editor Store

```typescript

// src/store/editorStore.ts

import { create } from 'zustand';

import { Transcript, Segment, Word } from '../types/transcript';

interface EditorState {

// State

transcript: Transcript | null;

selectedWordId: number | null;

selectedSegmentId: number | null;

cursorPosition: number;

scrollPosition: number;

undoStack: any[];

redoStack: any[];

isDirty: boolean;

lastSavedAt: Date | null;

// Actions

setTranscript: (transcript: Transcript) => void;

updateWord: (wordId: number, updates: Partial<Word>) => void;

updateSegment: (segmentId: number, updates: Partial<Segment>) => void;

selectWord: (wordId: number | null) => void;

selectSegment: (segmentId: number | null) => void;

setCursorPosition: (position: number) => void;

setScrollPosition: (position: number) => void;

undo: () => void;

redo: () => void;

markClean: () => void;

addToUndoStack: (action: any) => void;

}

export const useEditorStore = create<EditorState>()((set, get) => ({

// Initial state

transcript: null,

selectedWordId: null,

selectedSegmentId: null,

cursorPosition: 0,

scrollPosition: 0,

undoStack: [],

redoStack: [],

isDirty: false,

lastSavedAt: null,

// Actions

setTranscript: (transcript) => set({ transcript }),

updateWord: (wordId, updates) =>

set((state) => {

if (!state.transcript) return state;

// Find and update word

const updatedSegments = state.transcript.segments.map((segment) => ({

...segment,

words: segment.words.map((word) =>

word.id === wordId ? { ...word, ...updates, manually\_edited: true } : word

),

}));

return {

transcript: { ...state.transcript, segments: updatedSegments },

isDirty: true,

};

}),

updateSegment: (segmentId, updates) =>

set((state) => {

if (!state.transcript) return state;

const updatedSegments = state.transcript.segments.map((segment) =>

segment.id === segmentId ? { ...segment, ...updates } : segment

);

return {

transcript: { ...state.transcript, segments: updatedSegments },

isDirty: true,

};

}),

selectWord: (wordId) => set({ selectedWordId: wordId }),

selectSegment: (segmentId) => set({ selectedSegmentId: segmentId }),

setCursorPosition: (position) => set({ cursorPosition: position }),

setScrollPosition: (position) => set({ scrollPosition: position }),

undo: () => {

const { undoStack, redoStack } = get();

if (undoStack.length === 0) return;

const lastAction = undoStack[undoStack.length - 1];

// Apply undo logic (implementation depends on action structure)

set({

undoStack: undoStack.slice(0, -1),

redoStack: [...redoStack, lastAction],

isDirty: true,

});

},

redo: () => {

const { undoStack, redoStack } = get();

if (redoStack.length === 0) return;

const lastAction = redoStack[redoStack.length - 1];

// Apply redo logic

set({

undoStack: [...undoStack, lastAction],

redoStack: redoStack.slice(0, -1),

isDirty: true,

});

},

markClean: () => set({ isDirty: false, lastSavedAt: new Date() }),

addToUndoStack: (action) =>

set((state) => ({

undoStack: [...state.undoStack, action],

redoStack: [], // Clear redo stack on new action

})),

}));

```

---

#### Audio Store

```typescript

// src/store/audioStore.ts

import { create } from 'zustand';

interface AudioState {

// State

isPlaying: boolean;

currentTime: number;

duration: number;

playbackSpeed: number;

volume: number;

isMuted: boolean;

isLoading: boolean;

// Actions

setPlaying: (isPlaying: boolean) => void;

setCurrentTime: (time: number) => void;

setDuration: (duration: number) => void;

setPlaybackSpeed: (speed: number) => void;

setVolume: (volume: number) => void;

toggleMute: () => void;

setLoading: (isLoading: boolean) => void;

reset: () => void;

}

export const useAudioStore = create<AudioState>()((set) => ({

// Initial state

isPlaying: false,

currentTime: 0,

duration: 0,

playbackSpeed: 1.0,

volume: 1.0,

isMuted: false,

isLoading: false,

// Actions

setPlaying: (isPlaying) => set({ isPlaying }),

setCurrentTime: (time) => set({ currentTime: time }),

setDuration: (duration) => set({ duration }),

setPlaybackSpeed: (speed) => set({ playbackSpeed: speed }),

setVolume: (volume) => set({ volume }),

toggleMute: () => set((state) => ({ isMuted: !state.isMuted })),

setLoading: (isLoading) => set({ isLoading }),

reset: () =>

set({

isPlaying: false,

currentTime: 0,

duration: 0,

playbackSpeed: 1.0,

}),

}));

```

---

### React Query (Server State)

```typescript

// src/hooks/useProjects.ts

import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';

import { projectService } from '../services/projectService';

import { toast } from 'react-hot-toast';

export const useProjects = () => {

return useQuery({

queryKey: ['projects'],

queryFn: projectService.getProjects,

staleTime: 30000, // 30 seconds

});

};

export const useCreateProject = () => {

const queryClient = useQueryClient();

return useMutation({

mutationFn: projectService.createProject,

onSuccess: () => {

queryClient.invalidateQueries({ queryKey: ['projects'] });

toast.success('Project created successfully');

},

onError: (error: any) => {

toast.error(error.response?.data?.error?.message || 'Failed to create project');

},

});

};

export const useDeleteProject = () => {

const queryClient = useQueryClient();

return useMutation({

mutationFn: projectService.deleteProject,

onSuccess: () => {

queryClient.invalidateQueries({ queryKey: ['projects'] });

toast.success('Project deleted');

},

onError: (error: any) => {

toast.error(error.response?.data?.error?.message || 'Failed to delete project');

},

});

};

```

---

## Routing

### React Router Setup

```typescript

// src/App.tsx

import React from 'react';

import { BrowserRouter, Routes, Route } from 'react-router-dom';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

import { Toaster } from 'react-hot-toast';

import { ThemeProvider } from './contexts/ThemeContext';

import { HomePage } from './pages/HomePage';

import { ProjectPage } from './pages/ProjectPage';

import { SettingsPage } from './pages/SettingsPage';

import { NotFoundPage } from './pages/NotFoundPage';

import { ErrorBoundary } from 'react-error-boundary';

import { ErrorFallback } from './components/ErrorFallback';

const queryClient = new QueryClient({

defaultOptions: {

queries: {

retry: 1,

refetchOnWindowFocus: false,

},

},

});

export const App: React.FC = () => {

return (

<ErrorBoundary FallbackComponent={ErrorFallback}>

<QueryClientProvider client={queryClient}>

<ThemeProvider>

<BrowserRouter>

<Routes>

<Route path="/" element={<HomePage />} />

<Route path="/project/:projectId" element={<ProjectPage />} />

<Route path="/settings" element={<SettingsPage />} />

<Route path="\*" element={<NotFoundPage />} />

</Routes>

</BrowserRouter>

<Toaster position="top-right" />

</ThemeProvider>

</QueryClientProvider>

</ErrorBoundary>

);

};

```

---

### Route Structure

| Path | Component | Description |

|------|-----------|-------------|

| `/` | `HomePage` | Project library, create new project |

| `/project/:projectId` | `ProjectPage` | Audio player + transcript editor |

| `/settings` | `SettingsPage` | Application settings |

| `\*` | `NotFoundPage` | 404 page |

---

## Data Flow

### Data Flow Diagram

```mermaid

sequenceDiagram

participant User

participant Component

participant Hook

participant ReactQuery

participant Service

participant API

User->>Component: Click "Load Project"

Component->>Hook: useProject(projectId)

Hook->>ReactQuery: useQuery(['project', id])

alt Data in cache

ReactQuery-->>Hook: Return cached data

Hook-->>Component: { project, isLoading: false }

else Data not in cache

ReactQuery->>Service: projectService.getProject(id)

Service->>API: GET /api/projects/:id

API-->>Service: Response

Service-->>ReactQuery: Parsed data

ReactQuery-->>Hook: Data + cache update

Hook-->>Component: { project, isLoading: false }

end

Component-->>User: Render project data

```

---

### Unidirectional Data Flow

```

User Action → Event Handler → State Update → Re-render

↓

API Call (if needed)

↓

Update React Query Cache

↓

Update Zustand Store

↓

Components Re-render

```

---

## Custom Hooks

### useAudioPlayer

```typescript

// src/hooks/useAudioPlayer.ts

import { useRef, useEffect, useState } from 'react';

import WaveSurfer from 'wavesurfer.js';

import { useAudioStore } from '../store/audioStore';

export const useAudioPlayer = (audioPath: string) => {

const wavesurferRef = useRef<WaveSurfer | null>(null);

const containerRef = useRef<HTMLDivElement>(null);

const {

isPlaying,

currentTime,

duration,

playbackSpeed,

setPlaying,

setCurrentTime,

setDuration,

setPlaybackSpeed,

setLoading,

} = useAudioStore();

useEffect(() => {

if (!containerRef.current) return;

setLoading(true);

const wavesurfer = WaveSurfer.create({

container: containerRef.current,

waveColor: '#ddd',

progressColor: '#4A90E2',

cursorColor: '#333',

barWidth: 2,

barRadius: 3,

height: 100,

normalize: true,

});

wavesurfer.load(audioPath);

wavesurfer.on('ready', () => {

setDuration(wavesurfer.getDuration());

setLoading(false);

});

wavesurfer.on('audioprocess', () => {

setCurrentTime(wavesurfer.getCurrentTime());

});

wavesurfer.on('finish', () => {

setPlaying(false);

});

wavesurferRef.current = wavesurfer;

return () => {

wavesurfer.destroy();

};

}, [audioPath]);

const play = () => {

wavesurferRef.current?.play();

setPlaying(true);

};

const pause = () => {

wavesurferRef.current?.pause();

setPlaying(false);

};

const seekTo = (time: number) => {

if (duration > 0) {

wavesurferRef.current?.seekTo(time / duration);

}

};

const changeSpeed = (speed: number) => {

wavesurferRef.current?.setPlaybackRate(speed);

setPlaybackSpeed(speed);

};

return {

containerRef,

isPlaying,

currentTime,

duration,

playbackSpeed,

play,

pause,

seekTo,

setPlaybackSpeed: changeSpeed,

};

};

```

---

### useAutosave

```typescript

// src/hooks/useAutosave.ts

import { useEffect, useRef } from 'react';

import { useEditorStore } from '../store/editorStore';

import { editorService } from '../services/editorService';

import { toast } from 'react-hot-toast';

export const useAutosave = (projectId: number, interval: number = 30000) => {

const { isDirty, transcript, markClean } = useEditorStore();

const timeoutRef = useRef<NodeJS.Timeout | null>(null);

useEffect(() => {

if (!isDirty || !transcript) return;

// Clear existing timeout

if (timeoutRef.current) {

clearTimeout(timeoutRef.current);

}

// Set new timeout

timeoutRef.current = setTimeout(async () => {

try {

await editorService.autosave(projectId, transcript);

markClean();

toast.success('Auto-saved', { duration: 2000 });

} catch (error) {

console.error('Autosave failed:', error);

toast.error('Autosave failed');

}

}, interval);

return () => {

if (timeoutRef.current) {

clearTimeout(timeoutRef.current);

}

};

}, [isDirty, transcript, interval, projectId]);

};

```

---

### useKeyboardShortcuts

```typescript

// src/hooks/useKeyboardShortcuts.ts

import { useEffect } from 'react';

interface Shortcut {

key: string;

ctrl?: boolean;

shift?: boolean;

alt?: boolean;

callback: () => void;

}

export const useKeyboardShortcuts = (shortcuts: Shortcut[]) => {

useEffect(() => {

const handleKeyDown = (event: KeyboardEvent) => {

shortcuts.forEach((shortcut) => {

const ctrlMatch = shortcut.ctrl ? event.ctrlKey || event.metaKey : !event.ctrlKey;

const shiftMatch = shortcut.shift ? event.shiftKey : !event.shiftKey;

const altMatch = shortcut.alt ? event.altKey : !event.altKey;

if (

event.key === shortcut.key &&

ctrlMatch &&

shiftMatch &&

altMatch

) {

event.preventDefault();

shortcut.callback();

}

});

};

window.addEventListener('keydown', handleKeyDown);

return () => window.removeEventListener('keydown', handleKeyDown);

}, [shortcuts]);

};

// Usage:

useKeyboardShortcuts([

{ key: 's', ctrl: true, callback: () => saveProject() },

{ key: 'z', ctrl: true, callback: () => undo() },

{ key: 'z', ctrl: true, shift: true, callback: () => redo() },

{ key: ' ', callback: () => togglePlayPause() },

]);

```

---

## UI Component Library

### Button Component

```typescript

// src/components/Common/Button.tsx

import React from 'react';

import clsx from 'clsx';

import { Loader2 } from 'lucide-react';

import styles from './Button.module.css';

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {

variant?: 'primary' | 'secondary' | 'danger' | 'ghost';

size?: 'sm' | 'md' | 'lg';

isLoading?: boolean;

leftIcon?: React.ReactNode;

rightIcon?: React.ReactNode;

fullWidth?: boolean;

}

export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(

(

{

children,

variant = 'primary',

size = 'md',

isLoading = false,

leftIcon,

rightIcon,

fullWidth = false,

className,

disabled,

...props

},

ref

) => {

return (

<button

ref={ref}

className={clsx(

styles.button,

styles[variant],

styles[size],

fullWidth && styles.fullWidth,

isLoading && styles.loading,

className

)}

disabled={disabled || isLoading}

{...props}

>

{isLoading && <Loader2 className={styles.spinner} />}

{!isLoading && leftIcon && <span className={styles.icon}>{leftIcon}</span>}

<span>{children}</span>

{!isLoading && rightIcon && <span className={styles.icon}>{rightIcon}</span>}

</button>

);

}

);

Button.displayName = 'Button';

```

```css

/\* src/components/Common/Button.module.css \*/

.button {

display: inline-flex;

align-items: center;

justify-content: center;

gap: 0.5rem;

border: none;

border-radius: 0.375rem;

font-weight: 500;

cursor: pointer;

transition: all 0.2s;

}

.button:disabled {

opacity: 0.5;

cursor: not-allowed;

}

/\* Variants \*/

.primary {

background-color: var(--color-primary);

color: white;

}

.primary:hover:not(:disabled) {

background-color: var(--color-primary-dark);

}

.secondary {

background-color: var(--color-secondary);

color: var(--color-text);

border: 1px solid var(--color-border);

}

.danger {

background-color: var(--color-danger);

color: white;

}

/\* Sizes \*/

.sm {

padding: 0.375rem 0.75rem;

font-size: 0.875rem;

}

.md {

padding: 0.5rem 1rem;

font-size: 1rem;

}

.lg {

padding: 0.75rem 1.5rem;

font-size: 1.125rem;

}

/\* States \*/

.loading {

position: relative;

}

.spinner {

animation: spin 1s linear infinite;

}

@keyframes spin {

from { transform: rotate(0deg); }

to { transform: rotate(360deg); }

}

.fullWidth {

width: 100%;

}

```

---

### Modal Component

```typescript

// src/components/Common/Modal.tsx

import React, { useEffect } from 'react';

import { createPortal } from 'react-dom';

import { X } from 'lucide-react';

import clsx from 'clsx';

import styles from './Modal.module.css';

export interface ModalProps {

isOpen: boolean;

onClose: () => void;

title?: string;

children: React.ReactNode;

size?: 'sm' | 'md' | 'lg' | 'xl';

showCloseButton?: boolean;

}

export const Modal: React.FC<ModalProps> = ({

isOpen,

onClose,

title,

children,

size = 'md',

showCloseButton = true,

}) => {

useEffect(() => {

if (isOpen) {

document.body.style.overflow = 'hidden';

} else {

document.body.style.overflow = 'unset';

}

return () => {

document.body.style.overflow = 'unset';

};

}, [isOpen]);

useEffect(() => {

const handleEscape = (e: KeyboardEvent) => {

if (e.key === 'Escape') {

onClose();

}

};

if (isOpen) {

window.addEventListener('keydown', handleEscape);

}

return () => window.removeEventListener('keydown', handleEscape);

}, [isOpen, onClose]);

if (!isOpen) return null;

return createPortal(

<div className={styles.overlay} onClick={onClose}>

<div

className={clsx(styles.modal, styles[size])}

onClick={(e) => e.stopPropagation()}

role="dialog"

aria-modal="true"

aria-labelledby="modal-title"

>

{(title || showCloseButton) && (

<div className={styles.header}>

{title && <h2 id="modal-title" className={styles.title}>{title}</h2>}

{showCloseButton && (

<button

className={styles.closeButton}

onClick={onClose}

aria-label="Close modal"

>

<X size={20} />

</button>

)}

</div>

)}

<div className={styles.content}>{children}</div>

</div>

</div>,

document.body

);

};

```

---

## Styling Strategy

### CSS Architecture

\*\*Hybrid Approach:\*\*

1. \*\*Tailwind CSS\*\*: Utility classes for rapid development

2. \*\*CSS Modules\*\*: Component-scoped styles for complex components

3. \*\*Global CSS\*\*: Theme variables, typography, resets

### CSS Variables (Theme)

```css

/\* src/styles/themes.css \*/

:root {

/\* Colors \*/

--color-primary: #4A90E2;

--color-primary-dark: #357ABD;

--color-primary-light: #7DB3F5;

--color-secondary: #F5F7FA;

--color-danger: #E74C3C;

--color-warning: #F39C12;

--color-success: #27AE60;

--color-text: #2C3E50;

--color-text-secondary: #7F8C8D;

--color-text-muted: #BDC3C7;

--color-background: #FFFFFF;

--color-surface: #F5F7FA;

--color-border: #E1E8ED;

/\* Spacing \*/

--spacing-xs: 0.25rem;

--spacing-sm: 0.5rem;

--spacing-md: 1rem;

--spacing-lg: 1.5rem;

--spacing-xl: 2rem;

--spacing-2xl: 3rem;

/\* Typography \*/

--font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;

--font-mono: 'JetBrains Mono', 'Fira Code', monospace;

--font-size-xs: 0.75rem;

--font-size-sm: 0.875rem;

--font-size-md: 1rem;

--font-size-lg: 1.125rem;

--font-size-xl: 1.25rem;

--font-size-2xl: 1.5rem;

/\* Shadows \*/

--shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);

--shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);

--shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);

/\* Transitions \*/

--transition-fast: 150ms ease-in-out;

--transition-medium: 300ms ease-in-out;

/\* Border radius \*/

--radius-sm: 0.25rem;

--radius-md: 0.375rem;

--radius-lg: 0.5rem;

}

[data-theme="dark"] {

--color-text: #ECEFF1;

--color-text-secondary: #B0BEC5;

--color-background: #1E1E1E;

--color-surface: #2D2D2D;

--color-border: #3E3E3E;

}

```

---

### Tailwind Configuration

```javascript

// tailwind.config.js

/\*\* @type {import('tailwindcss').Config} \*/

export default {

content: ['./index.html', './src/\*\*/\*.{js,ts,jsx,tsx}'],

theme: {

extend: {

colors: {

primary: {

DEFAULT: 'var(--color-primary)',

dark: 'var(--color-primary-dark)',

light: 'var(--color-primary-light)',

},

danger: 'var(--color-danger)',

warning: 'var(--color-warning)',

success: 'var(--color-success)',

},

fontFamily: {

sans: 'var(--font-sans)',

mono: 'var(--font-mono)',

},

spacing: {

xs: 'var(--spacing-xs)',

sm: 'var(--spacing-sm)',

md: 'var(--spacing-md)',

lg: 'var(--spacing-lg)',

xl: 'var(--spacing-xl)',

'2xl': 'var(--spacing-2xl)',

},

},

},

plugins: [],

};

```

---

## Performance Optimization

### Code Splitting

```typescript

// Lazy load pages

import { lazy, Suspense } from 'react';

const ProjectPage = lazy(() => import('./pages/ProjectPage'));

const SettingsPage = lazy(() => import('./pages/SettingsPage'));

// Usage with Suspense

<Suspense fallback={<LoadingSpinner />}>

<Routes>

<Route path="/project/:id" element={<ProjectPage />} />

<Route path="/settings" element={<SettingsPage />} />

</Routes>

</Suspense>

```

---

### Memoization

```typescript

import React, { memo, useMemo, useCallback } from 'react';

// Memo component (prevent re-render if props unchanged)

export const WordComponent = memo<WordProps>(({ word, onEdit }) => {

return <span onClick={() => onEdit(word.id)}>{word.text}</span>;

});

// useMemo for expensive computations

const sortedSegments = useMemo(() => {

return segments.sort((a, b) => a.start\_time - b.start\_time);

}, [segments]);

// useCallback for stable function references

const handleWordClick = useCallback((wordId: number) => {

selectWord(wordId);

seekToWord(wordId);

}, [selectWord, seekToWord]);

```

---

### Virtual Scrolling

```typescript

// Use react-window for large lists

import { FixedSizeList } from 'react-window';

const TranscriptList: React.FC<{ segments: Segment[] }> = ({ segments }) => {

return (

<FixedSizeList

height={600}

itemCount={segments.length}

itemSize={50}

width="100%"

>

{({ index, style }) => (

<div style={style}>

<SegmentRow segment={segments[index]} />

</div>

)}

</FixedSizeList>

);

};

```

---

## Error Handling

### Error Boundary

```typescript

// src/components/ErrorBoundary.tsx

import React from 'react';

import { ErrorBoundary as ReactErrorBoundary } from 'react-error-boundary';

import { AlertTriangle } from 'lucide-react';

const ErrorFallback: React.FC<{ error: Error; resetErrorBoundary: () => void }> = ({

error,

resetErrorBoundary,

}) => {

return (

<div className="error-fallback">

<AlertTriangle size={48} />

<h2>Something went wrong</h2>

<pre>{error.message}</pre>

<button onClick={resetErrorBoundary}>Try again</button>

</div>

);

};

export const ErrorBoundary: React.FC<{ children: React.ReactNode }> = ({ children }) => {

return (

<ReactErrorBoundary FallbackComponent={ErrorFallback} onReset={() => window.location.reload()}>

{children}

</ReactErrorBoundary>

);

};

```

---

## Testing Strategy

### Unit Tests (Component)

```typescript

// src/components/Common/Button.test.tsx

import { render, screen, fireEvent } from '@testing-library/react';

import { Button } from './Button';

describe('Button', () => {

it('renders with children', () => {

render(<Button>Click me</Button>);

expect(screen.getByText('Click me')).toBeInTheDocument();

});

it('calls onClick when clicked', () => {

const handleClick = jest.fn();

render(<Button onClick={handleClick}>Click me</Button>);

fireEvent.click(screen.getByText('Click me'));

expect(handleClick).toHaveBeenCalledTimes(1);

});

it('shows loading state', () => {

render(<Button isLoading>Submit</Button>);

expect(screen.getByRole('button')).toBeDisabled();

});

});

```

---

### Integration Tests (Hooks)

```typescript

// src/hooks/useProject.test.ts

import { renderHook, waitFor } from '@testing-library/react';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

import { useProject } from './useProject';

const createWrapper = () => {

const queryClient = new QueryClient();

return ({ children }: { children: React.ReactNode }) => (

<QueryClientProvider client={queryClient}>{children}</QueryClientProvider>

);

};

describe('useProject', () => {

it('fetches project data', async () => {

const { result } = renderHook(() => useProject('1'), { wrapper: createWrapper() });

await waitFor(() => {

expect(result.current.project).toBeDefined();

});

});

});

```

---

## Accessibility

### ARIA Labels

```typescript

<button

aria-label="Play audio"

aria-pressed={isPlaying}

onClick={togglePlayback}

>

{isPlaying ? <Pause /> : <Play />}

</button>

```

### Keyboard Navigation

```typescript

const handleKeyDown = (e: React.KeyboardEvent) => {

switch (e.key) {

case 'ArrowLeft':

seekBackward();

break;

case 'ArrowRight':

seekForward();

break;

case ' ':

e.preventDefault();

togglePlayback();

break;

}

};

```

### Focus Management

```typescript

import { useEffect, useRef } from 'react';

export const Modal: React.FC<ModalProps> = ({ isOpen, children }) => {

const modalRef = useRef<HTMLDivElement>(null);

useEffect(() => {

if (isOpen && modalRef.current) {

modalRef.current.focus();

}

}, [isOpen]);

return (

<div ref={modalRef} tabIndex={-1} role="dialog">

{children}

</div>

);

};

```

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: Overall system architecture

- \*\*[05\_API\_SPECIFICATION.md](05\_API\_SPECIFICATION.md)\*\*: Backend API consumed by frontend

- \*\*[12\_UI\_UX\_GUIDELINES.md](12\_UI\_UX\_GUIDELINES.md)\*\*: Design system and UX patterns

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: TypeScript coding standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Frontend testing approach

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*UX Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial frontend architecture |

---

\*\*End of Document 06: Frontend Architecture\*\*

# Document 7 of 20: Backend Architecture

---

# 07\_BACKEND\_ARCHITECTURE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Backend Architecture Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Backend Lead, Engineering Lead, Security Lead |

---

## Table of Contents

1. [Backend Overview](#backend-overview)

2. [Architectural Principles](#architectural-principles)

3. [Clean Architecture Implementation](#clean-architecture-implementation)

4. [Project Structure](#project-structure)

5. [Application Layers](#application-layers)

6. [Dependency Injection](#dependency-injection)

7. [Service Layer Design](#service-layer-design)

8. [Repository Pattern](#repository-pattern)

9. [Engine Architecture](#engine-architecture)

10. [Configuration Management](#configuration-management)

11. [Error Handling](#error-handling)

12. [Logging Strategy](#logging-strategy)

13. [Background Tasks](#background-tasks)

14. [Testing Architecture](#testing-architecture)

15. [Performance Optimization](#performance-optimization)

---

## Backend Overview

### Architecture Philosophy

The backend implements \*\*Clean Architecture\*\* principles with a \*\*layered, modular design\*\*:

```

┌─────────────────────────────────────────┐

│ Presentation Layer │ FastAPI Routes

│ (API Controllers) │

├─────────────────────────────────────────┤

│ Application Layer │ Use Cases, Services

│ (Business Logic) │

├─────────────────────────────────────────┤

│ Domain Layer │ Entities, Value Objects

│ (Core Business Rules) │

├─────────────────────────────────────────┤

│ Infrastructure Layer │ Database, File System,

│ (External Dependencies) │ Whisper, FFmpeg

└─────────────────────────────────────────┘

```

### Key Characteristics

- \*\*Stateless\*\*: No session state on server

- \*\*Type-Safe\*\*: Pydantic models everywhere, Python type hints

- \*\*Async-First\*\*: FastAPI async endpoints where beneficial

- \*\*Testable\*\*: Dependency injection enables mocking

- \*\*Localhost-Only\*\*: Binds to 127.0.0.1, no network exposure

- \*\*Single-User\*\*: No authentication (v1.0), designed for one user

- \*\*Offline\*\*: Zero external API dependencies

---

## Architectural Principles

### 1. Separation of Concerns

\*\*Each layer has a single responsibility:\*\*

- \*\*API Layer\*\*: HTTP request/response handling, validation, serialization

- \*\*Service Layer\*\*: Business logic orchestration, use case implementation

- \*\*Repository Layer\*\*: Data access abstraction, query composition

- \*\*Engine Layer\*\*: External library integration (Whisper, FFmpeg, python-docx)

\*\*Rule\*\*: No business logic in routes. No database queries in services (use repositories).

---

### 2. Dependency Inversion

\*\*High-level modules don't depend on low-level modules; both depend on abstractions.\*\*

```python

# BAD: Service directly depends on SQLAlchemy

class TranscriptionService:

def \_\_init\_\_(self):

self.db = SessionLocal() # Tight coupling

# GOOD: Service depends on abstract repository

class TranscriptionService:

def \_\_init\_\_(self, repo: TranscriptRepository):

self.repo = repo # Loose coupling, testable

```

---

### 3. Single Responsibility Principle

\*\*Each class/module has one reason to change.\*\*

```python

# BAD: Service does too much

class ProjectService:

def create\_project(self):

# Validate input

# Save to database

# Send notification

# Log activity

pass

# GOOD: Separate concerns

class ProjectService:

def \_\_init\_\_(self, repo, validator, logger):

self.repo = repo

self.validator = validator

self.logger = logger

def create\_project(self, data):

self.validator.validate(data)

project = self.repo.create(data)

self.logger.info(f"Project {project.id} created")

return project

```

---

### 4. Explicit is Better Than Implicit

\*\*No magic, no hidden behavior.\*\*

```python

# BAD: Hidden side effects

def save\_project(project):

db.add(project)

db.commit() # Hidden commit

send\_email() # Hidden side effect

# GOOD: Explicit operations

def save\_project(project, commit=True):

db.add(project)

if commit:

db.commit()

return project

```

---

### 5. Fail Fast

\*\*Validate early, fail loudly.\*\*

```python

from pydantic import BaseModel, Field, field\_validator

class ProjectCreate(BaseModel):

name: str = Field(..., min\_length=1, max\_length=255)

audio\_path: str

@field\_validator('audio\_path')

@classmethod

def validate\_audio\_path(cls, v):

from pathlib import Path

if not Path(v).exists():

raise ValueError(f"Audio file not found: {v}")

if not Path(v).suffix.lower() in ['.mp3', '.wav', '.m4a', '.flac']:

raise ValueError(f"Unsupported audio format: {Path(v).suffix}")

return v

```

---

## Clean Architecture Implementation

### Architecture Diagram

```mermaid

graph TB

subgraph "API Layer (Presentation)"

Routes[FastAPI Routes]

Schemas[Pydantic Schemas]

Dependencies[FastAPI Dependencies]

end

subgraph "Application Layer"

Services[Services]

UseCases[Use Cases]

DTOs[DTOs]

end

subgraph "Domain Layer"

Entities[Domain Entities]

ValueObjects[Value Objects]

DomainServices[Domain Services]

end

subgraph "Infrastructure Layer"

Repositories[Repositories]

ORMModels[SQLAlchemy Models]

Engines[Engines: Whisper, FFmpeg, Export]

FileSystem[File System]

end

Routes --> Schemas

Routes --> Services

Routes --> Dependencies

Services --> Repositories

Services --> Engines

Services --> DomainServices

Repositories --> ORMModels

Engines --> FileSystem

style Routes fill:#B8E6B8,stroke:#333,stroke-width:2px

style Services fill:#FFE6CC,stroke:#333,stroke-width:2px

style Entities fill:#E6CCE6,stroke:#333,stroke-width:2px

style Repositories fill:#FFB3BA,stroke:#333,stroke-width:2px

```

---

### Dependency Flow Rules

\*\*The Dependency Rule: Source code dependencies must point inward.\*\*

```

Infrastructure → Application → Domain

↓ ↓ ↑

(depends) (depends) (independent)

```

- \*\*Domain Layer\*\*: Pure business logic, no dependencies on outer layers

- \*\*Application Layer\*\*: Depends on Domain, orchestrates use cases

- \*\*Infrastructure Layer\*\*: Depends on Application, implements interfaces

\*\*Example:\*\*

```python

# domain/entities.py (innermost, no external deps)

class Project:

def \_\_init\_\_(self, name: str, audio\_path: str):

self.name = name

self.audio\_path = audio\_path

# application/services.py (depends on domain)

from domain.entities import Project

class ProjectService:

def create\_project(self, name: str, audio\_path: str) -> Project:

return Project(name, audio\_path)

# infrastructure/repositories.py (depends on application & domain)

from application.services import ProjectService

from models.project import ProjectModel

class ProjectRepository:

def save(self, project: Project):

# Convert domain entity to ORM model

model = ProjectModel(name=project.name, audio\_path=project.audio\_path)

db.add(model)

db.commit()

```

---

## Project Structure

### Complete Backend Structure

```

backend/

├── main.py # FastAPI application entry point

├── config.py # Configuration management

├── requirements.txt # Python dependencies

├── .env.example # Environment variables template

│

├── api/ # API Layer (Presentation)

│ ├── \_\_init\_\_.py

│ ├── dependencies.py # FastAPI dependencies (DI)

│ ├── v1/ # API version 1

│ │ ├── \_\_init\_\_.py

│ │ ├── routes/

│ │ │ ├── \_\_init\_\_.py

│ │ │ ├── projects.py # Project CRUD endpoints

│ │ │ ├── transcribe.py # Transcription endpoints

│ │ │ ├── transcripts.py # Transcript read endpoints

│ │ │ ├── editor.py # Editor endpoints

│ │ │ ├── export.py # Export endpoints

│ │ │ ├── audio.py # Audio endpoints

│ │ │ ├── settings.py # Settings endpoints

│ │ │ └── models.py # Model management endpoints

│ │ └── schemas/ # Pydantic schemas (request/response)

│ │ ├── \_\_init\_\_.py

│ │ ├── project.py

│ │ ├── transcription.py

│ │ ├── transcript.py

│ │ ├── editor.py

│ │ ├── export.py

│ │ └── common.py # Common schemas (pagination, etc.)

│

├── services/ # Application Layer (Business Logic)

│ ├── \_\_init\_\_.py

│ ├── project\_service.py # Project business logic

│ ├── transcription\_service.py # Transcription orchestration

│ ├── audio\_service.py # Audio processing logic

│ ├── editor\_service.py # Editor operations

│ ├── export\_service.py # Export orchestration

│ ├── settings\_service.py # Settings management

│ └── model\_service.py # Model download/management

│

├── repositories/ # Data Access Layer

│ ├── \_\_init\_\_.py

│ ├── base\_repository.py # Base repository with common methods

│ ├── project\_repository.py # Project data access

│ ├── transcript\_repository.py # Transcript data access

│ ├── segment\_repository.py # Segment data access

│ ├── word\_repository.py # Word data access

│ ├── settings\_repository.py # Settings data access

│ └── export\_repository.py # Export history data access

│

├── engines/ # Infrastructure Layer (External Integrations)

│ ├── \_\_init\_\_.py

│ ├── whisper\_engine.py # Whisper integration

│ ├── audio\_engine.py # FFmpeg integration

│ ├── export\_engine.py # python-docx integration

│ └── model\_manager.py # Model download/storage

│

├── models/ # SQLAlchemy ORM Models

│ ├── \_\_init\_\_.py

│ ├── base.py # Base model with common fields

│ ├── project.py # Project model

│ ├── transcript.py # Transcript model

│ ├── segment.py # Segment model

│ ├── word.py # Word model

│ ├── project\_settings.py # Project settings model

│ ├── export.py # Export model

│ ├── autosave.py # Autosave model

│ └── settings.py # Global settings model

│

├── domain/ # Domain Layer (Pure Business Logic)

│ ├── \_\_init\_\_.py

│ ├── entities/ # Domain entities (business objects)

│ │ ├── \_\_init\_\_.py

│ │ ├── project.py

│ │ └── transcript.py

│ ├── value\_objects/ # Value objects (immutable)

│ │ ├── \_\_init\_\_.py

│ │ ├── timestamp.py

│ │ └── confidence\_score.py

│ └── exceptions/ # Domain-specific exceptions

│ ├── \_\_init\_\_.py

│ ├── project\_exceptions.py

│ └── transcription\_exceptions.py

│

├── utils/ # Utilities (cross-cutting concerns)

│ ├── \_\_init\_\_.py

│ ├── logger.py # Logging configuration

│ ├── validators.py # Validation utilities

│ ├── file\_utils.py # File system utilities

│ ├── time\_utils.py # Time formatting utilities

│ ├── exceptions.py # Base exception classes

│ └── constants.py # Application constants

│

├── database/ # Database utilities

│ ├── \_\_init\_\_.py

│ ├── session.py # SQLAlchemy session management

│ ├── migrations/ # Alembic migrations

│ │ ├── alembic.ini

│ │ ├── env.py

│ │ ├── script.py.mako

│ │ └── versions/

│ │ └── 001\_initial\_schema.py

│ └── seed.py # Seed data (if needed)

│

├── tests/ # Tests

│ ├── \_\_init\_\_.py

│ ├── conftest.py # Pytest configuration

│ ├── unit/ # Unit tests

│ │ ├── test\_services/

│ │ ├── test\_repositories/

│ │ └── test\_engines/

│ ├── integration/ # Integration tests

│ │ ├── test\_api/

│ │ └── test\_workflows/

│ └── fixtures/ # Test fixtures

│ ├── audio\_samples/

│ └── mock\_data.py

│

└── core/ # Core application setup

├── \_\_init\_\_.py

├── app.py # FastAPI app factory

├── events.py # Startup/shutdown event handlers

└── middleware.py # Custom middleware

```

---

## Application Layers

### 1. API Layer (Presentation)

\*\*Responsibility\*\*: Handle HTTP requests/responses, validation, serialization

#### FastAPI Route Example

```python

# backend/api/v1/routes/projects.py

from fastapi import APIRouter, Depends, HTTPException, status

from typing import List

from api.dependencies import get\_project\_service

from api.v1.schemas.project import ProjectCreate, ProjectResponse, ProjectUpdate

from services.project\_service import ProjectService

from utils.exceptions import ResourceNotFoundError

router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("/", response\_model=List[ProjectResponse])

async def get\_projects(

skip: int = 0,

limit: int = 100,

service: ProjectService = Depends(get\_project\_service)

):

"""

Retrieve all projects (excluding soft-deleted).

- \*\*skip\*\*: Number of records to skip (pagination)

- \*\*limit\*\*: Maximum number of records to return

"""

projects = await service.get\_all\_projects(skip=skip, limit=limit)

return projects

@router.post("/", response\_model=ProjectResponse, status\_code=status.HTTP\_201\_CREATED)

async def create\_project(

project\_data: ProjectCreate,

service: ProjectService = Depends(get\_project\_service)

):

"""

Create a new project.

- \*\*name\*\*: Project name (1-255 characters)

- \*\*audio\_path\*\*: Path to audio file on local filesystem

- \*\*language\*\*: Optional language hint (ISO 639-1 code)

"""

try:

project = await service.create\_project(project\_data)

return project

except Exception as e:

raise HTTPException(

status\_code=status.HTTP\_400\_BAD\_REQUEST,

detail=str(e)

)

@router.get("/{project\_id}", response\_model=ProjectResponse)

async def get\_project(

project\_id: int,

service: ProjectService = Depends(get\_project\_service)

):

"""

Retrieve a single project by ID.

"""

try:

project = await service.get\_project\_by\_id(project\_id)

return project

except ResourceNotFoundError as e:

raise HTTPException(

status\_code=status.HTTP\_404\_NOT\_FOUND,

detail=str(e)

)

@router.put("/{project\_id}", response\_model=ProjectResponse)

async def update\_project(

project\_id: int,

project\_data: ProjectUpdate,

service: ProjectService = Depends(get\_project\_service)

):

"""

Update project metadata.

"""

try:

project = await service.update\_project(project\_id, project\_data)

return project

except ResourceNotFoundError as e:

raise HTTPException(

status\_code=status.HTTP\_404\_NOT\_FOUND,

detail=str(e)

)

@router.delete("/{project\_id}", status\_code=status.HTTP\_204\_NO\_CONTENT)

async def delete\_project(

project\_id: int,

service: ProjectService = Depends(get\_project\_service)

):

"""

Soft-delete a project.

"""

await service.delete\_project(project\_id)

return None

```

#### Pydantic Schemas

```python

# backend/api/v1/schemas/project.py

from pydantic import BaseModel, Field, field\_validator

from typing import Optional

from datetime import datetime

from pathlib import Path

class ProjectBase(BaseModel):

name: str = Field(..., min\_length=1, max\_length=255)

language: Optional[str] = Field(None, min\_length=2, max\_length=10)

class ProjectCreate(ProjectBase):

audio\_path: str = Field(..., min\_length=1)

@field\_validator('audio\_path')

@classmethod

def validate\_audio\_path(cls, v):

path = Path(v)

if not path.exists():

raise ValueError(f"Audio file not found: {v}")

supported\_formats = ['.mp3', '.wav', '.m4a', '.flac', '.ogg', '.wma']

if path.suffix.lower() not in supported\_formats:

raise ValueError(f"Unsupported format. Supported: {', '.join(supported\_formats)}")

return str(path.absolute())

class ProjectUpdate(BaseModel):

name: Optional[str] = Field(None, min\_length=1, max\_length=255)

class ProjectResponse(ProjectBase):

id: int

audio\_path: str

audio\_format: str

audio\_duration: Optional[float]

status: str

model\_used: Optional[str]

transcription\_progress: float

created\_at: datetime

updated\_at: datetime

class Config:

from\_attributes = True # Pydantic v2 (was orm\_mode in v1)

class ProjectWithTranscript(ProjectResponse):

transcript: Optional["TranscriptResponse"] = None

class Config:

from\_attributes = True

```

---

### 2. Service Layer (Application)

\*\*Responsibility\*\*: Business logic orchestration, use case implementation

```python

# backend/services/project\_service.py

from typing import List, Optional

from pathlib import Path

from repositories.project\_repository import ProjectRepository

from repositories.transcript\_repository import TranscriptRepository

from api.v1.schemas.project import ProjectCreate, ProjectUpdate

from models.project import Project

from engines.audio\_engine import AudioEngine

from utils.exceptions import ResourceNotFoundError, ValidationError

from utils.logger import get\_logger

logger = get\_logger(\_\_name\_\_)

class ProjectService:

"""

Service for project-related business logic.

Responsibilities:

- Validate business rules

- Orchestrate repository calls

- Coordinate with audio engine for metadata extraction

- Apply business logic transformations

"""

def \_\_init\_\_(

self,

project\_repo: ProjectRepository,

transcript\_repo: TranscriptRepository,

audio\_engine: AudioEngine

):

self.project\_repo = project\_repo

self.transcript\_repo = transcript\_repo

self.audio\_engine = audio\_engine

async def get\_all\_projects(

self,

skip: int = 0,

limit: int = 100,

status: Optional[str] = None

) -> List[Project]:

"""

Retrieve all projects with optional filtering.

"""

logger.info(f"Fetching projects: skip={skip}, limit={limit}, status={status}")

projects = await self.project\_repo.get\_all(

skip=skip,

limit=limit,

filters={'status': status} if status else None

)

logger.info(f"Retrieved {len(projects)} projects")

return projects

async def get\_project\_by\_id(self, project\_id: int) -> Project:

"""

Retrieve a single project by ID.

Raises:

ResourceNotFoundError: If project doesn't exist

"""

logger.info(f"Fetching project with ID: {project\_id}")

project = await self.project\_repo.get\_by\_id(project\_id)

if not project:

logger.warning(f"Project {project\_id} not found")

raise ResourceNotFoundError(f"Project with ID {project\_id} not found")

logger.info(f"Retrieved project: {project.name}")

return project

async def create\_project(self, project\_data: ProjectCreate) -> Project:

"""

Create a new project.

Steps:

1. Validate audio file exists and is readable

2. Extract audio metadata (duration, format, etc.)

3. Create project record

4. Return created project

Raises:

ValidationError: If audio file is invalid

"""

logger.info(f"Creating project: {project\_data.name}")

# Extract audio metadata

try:

audio\_metadata = self.audio\_engine.extract\_metadata(project\_data.audio\_path)

except Exception as e:

logger.error(f"Failed to extract audio metadata: {e}")

raise ValidationError(f"Invalid audio file: {e}")

# Create project

project = Project(

name=project\_data.name,

audio\_path=project\_data.audio\_path,

audio\_format=audio\_metadata['format'],

audio\_duration=audio\_metadata['duration'],

audio\_sample\_rate=audio\_metadata['sample\_rate'],

audio\_channels=audio\_metadata['channels'],

audio\_file\_size=audio\_metadata['file\_size'],

language=project\_data.language,

status='pending'

)

created\_project = await self.project\_repo.create(project)

logger.info(f"Project created: ID={created\_project.id}, name={created\_project.name}")

return created\_project

async def update\_project(self, project\_id: int, project\_data: ProjectUpdate) -> Project:

"""

Update project metadata.

"""

logger.info(f"Updating project {project\_id}")

# Ensure project exists

project = await self.get\_project\_by\_id(project\_id)

# Update fields

update\_dict = project\_data.model\_dump(exclude\_unset=True)

updated\_project = await self.project\_repo.update(project\_id, update\_dict)

logger.info(f"Project {project\_id} updated")

return updated\_project

async def delete\_project(self, project\_id: int) -> None:

"""

Soft-delete a project.

"""

logger.info(f"Deleting project {project\_id}")

# Ensure project exists

await self.get\_project\_by\_id(project\_id)

# Soft delete

await self.project\_repo.soft\_delete(project\_id)

logger.info(f"Project {project\_id} deleted")

async def get\_project\_statistics(self, project\_id: int) -> dict:

"""

Get project statistics (word count, duration, etc.)

"""

project = await self.get\_project\_by\_id(project\_id)

transcript = await self.transcript\_repo.get\_by\_project\_id(project\_id)

if not transcript:

return {

'project\_id': project\_id,

'has\_transcript': False

}

return {

'project\_id': project\_id,

'has\_transcript': True,

'total\_words': transcript.total\_words,

'total\_segments': transcript.total\_segments,

'avg\_confidence': transcript.avg\_confidence,

'total\_duration': transcript.total\_duration,

'language\_detected': transcript.language\_detected,

}

```

---

### 3. Repository Layer (Infrastructure)

\*\*Responsibility\*\*: Data access abstraction, database queries

```python

# backend/repositories/base\_repository.py

from typing import Generic, TypeVar, Type, List, Optional, Dict, Any

from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select, update, delete

from sqlalchemy.orm import selectinload

from models.base import Base

ModelType = TypeVar("ModelType", bound=Base)

class BaseRepository(Generic[ModelType]):

"""

Base repository with common CRUD operations.

All repositories should inherit from this class and can override methods

to implement custom logic.

"""

def \_\_init\_\_(self, model: Type[ModelType], db: AsyncSession):

self.model = model

self.db = db

async def get\_by\_id(self, id: int) -> Optional[ModelType]:

"""

Get a single record by ID.

"""

result = await self.db.execute(

select(self.model).where(self.model.id == id)

)

return result.scalars().first()

async def get\_all(

self,

skip: int = 0,

limit: int = 100,

filters: Optional[Dict[str, Any]] = None,

order\_by: Optional[Any] = None

) -> List[ModelType]:

"""

Get all records with optional filtering and pagination.

"""

query = select(self.model)

# Apply filters

if filters:

for key, value in filters.items():

if value is not None:

query = query.where(getattr(self.model, key) == value)

# Apply ordering

if order\_by is not None:

query = query.order\_by(order\_by)

# Apply pagination

query = query.offset(skip).limit(limit)

result = await self.db.execute(query)

return result.scalars().all()

async def create(self, obj: ModelType) -> ModelType:

"""

Create a new record.

"""

self.db.add(obj)

await self.db.commit()

await self.db.refresh(obj)

return obj

async def update(self, id: int, data: Dict[str, Any]) -> Optional[ModelType]:

"""

Update a record by ID.

"""

await self.db.execute(

update(self.model)

.where(self.model.id == id)

.values(\*\*data)

)

await self.db.commit()

return await self.get\_by\_id(id)

async def delete(self, id: int) -> None:

"""

Hard delete a record.

"""

await self.db.execute(

delete(self.model).where(self.model.id == id)

)

await self.db.commit()

async def soft\_delete(self, id: int) -> None:

"""

Soft delete a record (set is\_deleted=True).

"""

if hasattr(self.model, 'is\_deleted'):

await self.update(id, {

'is\_deleted': True,

'deleted\_at': datetime.utcnow()

})

else:

raise NotImplementedError("Model does not support soft delete")

async def count(self, filters: Optional[Dict[str, Any]] = None) -> int:

"""

Count records with optional filtering.

"""

from sqlalchemy import func

query = select(func.count(self.model.id))

if filters:

for key, value in filters.items():

if value is not None:

query = query.where(getattr(self.model, key) == value)

result = await self.db.execute(query)

return result.scalar()

```

```python

# backend/repositories/project\_repository.py

from typing import List, Optional

from sqlalchemy import select

from sqlalchemy.ext.asyncio import AsyncSession

from repositories.base\_repository import BaseRepository

from models.project import Project

class ProjectRepository(BaseRepository[Project]):

"""

Repository for Project entity.

Provides data access methods specific to projects.

"""

def \_\_init\_\_(self, db: AsyncSession):

super().\_\_init\_\_(Project, db)

async def get\_by\_status(self, status: str, limit: int = 100) -> List[Project]:

"""

Get projects by status.

"""

result = await self.db.execute(

select(Project)

.where(Project.status == status)

.where(Project.is\_deleted == False)

.limit(limit)

)

return result.scalars().all()

async def get\_with\_transcript(self, project\_id: int) -> Optional[Project]:

"""

Get project with transcript eagerly loaded.

"""

from sqlalchemy.orm import selectinload

result = await self.db.execute(

select(Project)

.options(selectinload(Project.transcript))

.where(Project.id == project\_id)

)

return result.scalars().first()

async def search\_by\_name(self, search\_term: str, limit: int = 100) -> List[Project]:

"""

Search projects by name (case-insensitive).

"""

result = await self.db.execute(

select(Project)

.where(Project.name.ilike(f"%{search\_term}%"))

.where(Project.is\_deleted == False)

.limit(limit)

)

return result.scalars().all()

```

---

### 4. Engine Layer (Infrastructure)

\*\*Responsibility\*\*: Integration with external libraries and tools

```python

# backend/engines/whisper\_engine.py

from typing import Generator, Dict, Any, Optional

from pathlib import Path

import logging

from faster\_whisper import WhisperModel

from utils.exceptions import ModelNotFoundError, TranscriptionError

logger = logging.getLogger(\_\_name\_\_)

class WhisperEngine:

"""

Whisper transcription engine using faster-whisper.

Responsibilities:

- Load Whisper models

- Perform transcription with word-level timestamps

- Stream progress updates

- Handle GPU/CPU computation

"""

def \_\_init\_\_(self, models\_dir: Path, device: str = "auto", compute\_type: str = "auto"):

self.models\_dir = models\_dir

self.device = device

self.compute\_type = compute\_type

self.loaded\_model: Optional[WhisperModel] = None

self.current\_model\_name: Optional[str] = None

def load\_model(self, model\_name: str) -> None:

"""

Load a Whisper model.

Args:

model\_name: Model size (tiny, base, small, medium, large)

Raises:

ModelNotFoundError: If model is not installed

"""

model\_path = self.models\_dir / f"whisper-{model\_name}"

if not model\_path.exists():

raise ModelNotFoundError(

f"Model '{model\_name}' not found at {model\_path}. "

"Please download it first."

)

logger.info(f"Loading Whisper model: {model\_name} from {model\_path}")

# Determine compute type

if self.compute\_type == "auto":

compute\_type = "float16" if self.device == "cuda" else "int8"

else:

compute\_type = self.compute\_type

try:

self.loaded\_model = WhisperModel(

str(model\_path),

device=self.device,

compute\_type=compute\_type

)

self.current\_model\_name = model\_name

logger.info(f"Model loaded successfully: {model\_name}")

except Exception as e:

logger.error(f"Failed to load model {model\_name}: {e}")

raise TranscriptionError(f"Failed to load model: {e}")

def transcribe(

self,

audio\_path: str,

language: Optional[str] = None,

task: str = "transcribe",

word\_timestamps: bool = True,

vad\_filter: bool = True

) -> Generator[Dict[str, Any], None, None]:

"""

Transcribe audio file with progress updates.

Args:

audio\_path: Path to audio file

language: Language code (e.g., 'en', 'es', 'hi')

task: 'transcribe' or 'translate' (to English)

word\_timestamps: Generate word-level timestamps

vad\_filter: Apply voice activity detection

Yields:

Progress updates and segment data

Raises:

TranscriptionError: If transcription fails

"""

if not self.loaded\_model:

raise TranscriptionError("No model loaded. Call load\_model() first.")

logger.info(f"Starting transcription: {audio\_path}")

logger.info(f"Language: {language}, Task: {task}, VAD: {vad\_filter}")

try:

segments, info = self.loaded\_model.transcribe(

audio\_path,

language=language,

task=task,

word\_timestamps=word\_timestamps,

vad\_filter=vad\_filter,

vad\_parameters=dict(min\_silence\_duration\_ms=500)

)

# Yield language detection info

yield {

"type": "info",

"data": {

"language": info.language,

"language\_probability": info.language\_probability,

"duration": info.duration

}

}

# Process segments

total\_segments = 0

for segment in segments:

total\_segments += 1

# Prepare word data

words\_data = []

if word\_timestamps and segment.words:

for word in segment.words:

words\_data.append({

"word": word.word,

"start": word.start,

"end": word.end,

"probability": word.probability

})

# Yield segment data

yield {

"type": "segment",

"data": {

"id": segment.id,

"start": segment.start,

"end": segment.end,

"text": segment.text,

"words": words\_data,

"avg\_logprob": segment.avg\_logprob,

"no\_speech\_prob": segment.no\_speech\_prob

}

}

# Yield progress update

progress = (segment.end / info.duration) \* 100 if info.duration > 0 else 0

yield {

"type": "progress",

"data": {

"progress": min(progress, 100.0),

"current\_time": segment.end,

"total\_duration": info.duration,

"segments\_processed": total\_segments

}

}

# Yield completion

yield {

"type": "complete",

"data": {

"total\_segments": total\_segments,

"total\_duration": info.duration

}

}

logger.info(f"Transcription complete: {total\_segments} segments")

except Exception as e:

logger.error(f"Transcription failed: {e}")

raise TranscriptionError(f"Transcription failed: {e}")

def unload\_model(self) -> None:

"""

Unload the current model to free memory.

"""

if self.loaded\_model:

logger.info(f"Unloading model: {self.current\_model\_name}")

del self.loaded\_model

self.loaded\_model = None

self.current\_model\_name = None

```

---

## Dependency Injection

### FastAPI Dependencies

```python

# backend/api/dependencies.py

from typing import Generator

from fastapi import Depends

from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get\_db

from repositories.project\_repository import ProjectRepository

from repositories.transcript\_repository import TranscriptRepository

from services.project\_service import ProjectService

from services.transcription\_service import TranscriptionService

from engines.whisper\_engine import WhisperEngine

from engines.audio\_engine import AudioEngine

from config import settings

# Database dependency

async def get\_database() -> Generator[AsyncSession, None, None]:

"""

Get database session.

Yields a session and ensures it's closed after use.

"""

async with get\_db() as db:

yield db

# Repository dependencies

def get\_project\_repository(db: AsyncSession = Depends(get\_database)) -> ProjectRepository:

return ProjectRepository(db)

def get\_transcript\_repository(db: AsyncSession = Depends(get\_database)) -> TranscriptRepository:

return TranscriptRepository(db)

# Engine dependencies

def get\_whisper\_engine() -> WhisperEngine:

return WhisperEngine(

models\_dir=settings.MODELS\_DIR,

device=settings.COMPUTE\_DEVICE,

compute\_type="auto"

)

def get\_audio\_engine() -> AudioEngine:

return AudioEngine()

# Service dependencies

def get\_project\_service(

project\_repo: ProjectRepository = Depends(get\_project\_repository),

transcript\_repo: TranscriptRepository = Depends(get\_transcript\_repository),

audio\_engine: AudioEngine = Depends(get\_audio\_engine)

) -> ProjectService:

return ProjectService(project\_repo, transcript\_repo, audio\_engine)

def get\_transcription\_service(

project\_repo: ProjectRepository = Depends(get\_project\_repository),

transcript\_repo: TranscriptRepository = Depends(get\_transcript\_repository),

whisper\_engine: WhisperEngine = Depends(get\_whisper\_engine)

) -> TranscriptionService:

return TranscriptionService(project\_repo, transcript\_repo, whisper\_engine)

```

\*\*Usage in Routes:\*\*

```python

@router.post("/transcribe")

async def start\_transcription(

request: TranscriptionRequest,

service: TranscriptionService = Depends(get\_transcription\_service)

):

result = await service.start\_transcription(request)

return result

```

---

## Configuration Management

### Environment Configuration

```python

# backend/config.py

from pydantic\_settings import BaseSettings

from pathlib import Path

from typing import List

class Settings(BaseSettings):

"""

Application configuration.

All settings can be overridden via environment variables.

Example: export DATABASE\_URL="sqlite:///custom.db"

"""

# Application

APP\_NAME: str = "Transcription Suite API"

VERSION: str = "1.0.0"

DEBUG: bool = False

# Server

HOST: str = "127.0.0.1"

PORT: int = 8000

RELOAD: bool = False # Hot reload (dev only)

# Paths

BASE\_DIR: Path = Path(\_\_file\_\_).parent

DATA\_DIR: Path = Path.home() / "AppData" / "Local" / "TranscriptionSuite"

MODELS\_DIR: Path = BASE\_DIR.parent / "models"

AUDIO\_TEMP\_DIR: Path = DATA\_DIR / "temp"

# Database

DATABASE\_URL: str = f"sqlite+aiosqlite:///{DATA\_DIR}/user.db"

# Whisper

DEFAULT\_MODEL: str = "base"

COMPUTE\_DEVICE: str = "auto" # auto, cpu, cuda

SUPPORTED\_MODELS: List[str] = ["tiny", "base", "small", "medium", "large", "large-v2"]

# Audio

MAX\_AUDIO\_SIZE\_MB: int = 2000

SUPPORTED\_AUDIO\_FORMATS: List[str] = [".mp3", ".wav", ".m4a", ".flac", ".ogg", ".wma"]

# Performance

MAX\_WORKERS: int = 2

AUTOSAVE\_INTERVAL\_SECONDS: int = 30

# Logging

LOG\_LEVEL: str = "INFO"

LOG\_FILE: Path = DATA\_DIR / "logs" / "api.log"

# CORS

CORS\_ORIGINS: List[str] = ["http://localhost:5173", "tauri://localhost"]

class Config:

env\_file = ".env"

case\_sensitive = True

# Global settings instance

settings = Settings()

# Ensure directories exist

settings.DATA\_DIR.mkdir(parents=True, exist\_ok=True)

settings.MODELS\_DIR.mkdir(parents=True, exist\_ok=True)

settings.AUDIO\_TEMP\_DIR.mkdir(parents=True, exist\_ok=True)

settings.LOG\_FILE.parent.mkdir(parents=True, exist\_ok=True)

```

---

## Error Handling

### Exception Hierarchy

```python

# backend/utils/exceptions.py

class ApplicationError(Exception):

"""Base exception for all application errors."""

def \_\_init\_\_(self, message: str, code: str = "APPLICATION\_ERROR", details: dict = None):

self.message = message

self.code = code

self.details = details or {}

super().\_\_init\_\_(self.message)

class ValidationError(ApplicationError):

"""Validation error (user input)."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "VALIDATION\_ERROR", details)

class ResourceNotFoundError(ApplicationError):

"""Resource not found error."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "RESOURCE\_NOT\_FOUND", details)

class DuplicateResourceError(ApplicationError):

"""Duplicate resource error."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "DUPLICATE\_RESOURCE", details)

class TranscriptionError(ApplicationError):

"""Transcription-related error."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "TRANSCRIPTION\_ERROR", details)

class ModelNotFoundError(ApplicationError):

"""Whisper model not found."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "MODEL\_NOT\_FOUND", details)

class AudioFileError(ApplicationError):

"""Audio file error (invalid, corrupted, etc.)."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "AUDIO\_FILE\_ERROR", details)

class ExportError(ApplicationError):

"""Export generation error."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "EXPORT\_ERROR", details)

class DatabaseError(ApplicationError):

"""Database operation error."""

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "DATABASE\_ERROR", details)

```

### Global Exception Handler

```python

# backend/main.py

from fastapi import FastAPI, Request, status

from fastapi.responses import JSONResponse

from utils.exceptions import ApplicationError

app = FastAPI()

@app.exception\_handler(ApplicationError)

async def application\_error\_handler(request: Request, exc: ApplicationError):

"""

Handle all application errors uniformly.

"""

status\_code\_map = {

"VALIDATION\_ERROR": status.HTTP\_400\_BAD\_REQUEST,

"RESOURCE\_NOT\_FOUND": status.HTTP\_404\_NOT\_FOUND,

"DUPLICATE\_RESOURCE": status.HTTP\_409\_CONFLICT,

"MODEL\_NOT\_FOUND": status.HTTP\_404\_NOT\_FOUND,

"AUDIO\_FILE\_ERROR": status.HTTP\_400\_BAD\_REQUEST,

"TRANSCRIPTION\_ERROR": status.HTTP\_500\_INTERNAL\_SERVER\_ERROR,

"EXPORT\_ERROR": status.HTTP\_500\_INTERNAL\_SERVER\_ERROR,

"DATABASE\_ERROR": status.HTTP\_500\_INTERNAL\_SERVER\_ERROR,

}

status\_code = status\_code\_map.get(exc.code, status.HTTP\_500\_INTERNAL\_SERVER\_ERROR)

return JSONResponse(

status\_code=status\_code,

content={

"success": False,

"error": {

"code": exc.code,

"message": exc.message,

"details": exc.details

}

}

)

@app.exception\_handler(Exception)

async def generic\_exception\_handler(request: Request, exc: Exception):

"""

Catch-all for unexpected errors.

"""

logger.exception("Unhandled exception", exc\_info=exc)

return JSONResponse(

status\_code=status.HTTP\_500\_INTERNAL\_SERVER\_ERROR,

content={

"success": False,

"error": {

"code": "INTERNAL\_SERVER\_ERROR",

"message": "An unexpected error occurred",

"details": {}

}

}

)

```

---

## Logging Strategy

### Structured Logging

```python

# backend/utils/logger.py

import logging

import json

from pathlib import Path

from datetime import datetime

from logging.handlers import RotatingFileHandler

from config import settings

class JSONFormatter(logging.Formatter):

"""

Custom formatter to output logs as JSON.

"""

def format(self, record: logging.LogRecord) -> str:

log\_data = {

"timestamp": datetime.utcnow().isoformat(),

"level": record.levelname,

"logger": record.name,

"message": record.getMessage(),

"module": record.module,

"function": record.funcName,

"line": record.lineno,

}

# Add exception info if present

if record.exc\_info:

log\_data["exception"] = self.formatException(record.exc\_info)

# Add extra fields

if hasattr(record, "extra"):

log\_data.update(record.extra)

return json.dumps(log\_data)

def setup\_logging():

"""

Configure application logging.

"""

# Root logger

logger = logging.getLogger()

logger.setLevel(settings.LOG\_LEVEL)

# Console handler (human-readable)

console\_handler = logging.StreamHandler()

console\_handler.setLevel(logging.INFO)

console\_formatter = logging.Formatter(

'%(asctime)s - %(name)s - %(levelname)s - %(message)s'

)

console\_handler.setFormatter(console\_formatter)

logger.addHandler(console\_handler)

# File handler (JSON format)

file\_handler = RotatingFileHandler(

settings.LOG\_FILE,

maxBytes=10 \* 1024 \* 1024, # 10MB

backupCount=5

)

file\_handler.setLevel(logging.DEBUG)

file\_handler.setFormatter(JSONFormatter())

logger.addHandler(file\_handler)

# Silence noisy loggers

logging.getLogger("uvicorn.access").setLevel(logging.WARNING)

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

return logger

def get\_logger(name: str) -> logging.Logger:

"""

Get a logger instance.

"""

return logging.getLogger(name)

```

\*\*Usage:\*\*

```python

from utils.logger import get\_logger

logger = get\_logger(\_\_name\_\_)

logger.info("Project created", extra={"project\_id": 123, "user\_id": 1})

logger.error("Transcription failed", exc\_info=True)

```

---

## Background Tasks

### Async Transcription with Progress

```python

# backend/services/transcription\_service.py

import asyncio

from typing import Optional, Dict, Any

from uuid import uuid4

from repositories.project\_repository import ProjectRepository

from repositories.transcript\_repository import TranscriptRepository

from engines.whisper\_engine import WhisperEngine

from models.transcript import Transcript

from models.segment import Segment

from models.word import Word

from utils.logger import get\_logger

logger = get\_logger(\_\_name\_\_)

class TranscriptionService:

"""

Service for managing transcription workflows.

"""

def \_\_init\_\_(

self,

project\_repo: ProjectRepository,

transcript\_repo: TranscriptRepository,

whisper\_engine: WhisperEngine

):

self.project\_repo = project\_repo

self.transcript\_repo = transcript\_repo

self.whisper\_engine = whisper\_engine

self.active\_transcriptions: Dict[str, Dict[str, Any]] = {}

async def start\_transcription(

self,

project\_id: int,

model\_name: str,

language: Optional[str] = None

) -> str:

"""

Start transcription in background.

Returns:

transcription\_id: Unique ID to track progress

"""

# Generate unique transcription ID

transcription\_id = f"txn\_{uuid4().hex[:12]}"

# Update project status

await self.project\_repo.update(project\_id, {

"status": "transcribing",

"model\_used": model\_name,

"transcription\_progress": 0.0

})

# Store transcription state

self.active\_transcriptions[transcription\_id] = {

"project\_id": project\_id,

"status": "started",

"progress": 0.0,

"model": model\_name

}

# Start transcription in background

asyncio.create\_task(

self.\_transcribe\_project(transcription\_id, project\_id, model\_name, language)

)

logger.info(f"Transcription started: {transcription\_id} for project {project\_id}")

return transcription\_id

async def \_transcribe\_project(

self,

transcription\_id: str,

project\_id: int,

model\_name: str,

language: Optional[str]

):

"""

Background task: Perform transcription and save results.

"""

try:

# Get project

project = await self.project\_repo.get\_by\_id(project\_id)

if not project:

raise Exception(f"Project {project\_id} not found")

# Load Whisper model

self.whisper\_engine.load\_model(model\_name)

# Create transcript record

transcript = Transcript(project\_id=project\_id)

transcript = await self.transcript\_repo.create(transcript)

# Transcribe with progress updates

segments\_data = []

for update in self.whisper\_engine.transcribe(

project.audio\_path,

language=language

):

if update["type"] == "info":

# Update transcript with detected language

await self.transcript\_repo.update(transcript.id, {

"language\_detected": update["data"]["language"],

"language\_probability": update["data"]["language\_probability"],

"total\_duration": update["data"]["duration"]

})

elif update["type"] == "segment":

segments\_data.append(update["data"])

elif update["type"] == "progress":

# Update progress

progress = update["data"]["progress"]

await self.project\_repo.update(project\_id, {

"transcription\_progress": progress

})

self.active\_transcriptions[transcription\_id]["progress"] = progress

# Save segments and words to database

await self.\_save\_segments(transcript.id, segments\_data)

# Update transcript statistics

total\_words = sum(len(seg["words"]) for seg in segments\_data)

await self.transcript\_repo.update(transcript.id, {

"total\_segments": len(segments\_data),

"total\_words": total\_words

})

# Update project status

await self.project\_repo.update(project\_id, {

"status": "completed",

"transcription\_progress": 100.0

})

# Update transcription state

self.active\_transcriptions[transcription\_id]["status"] = "completed"

logger.info(f"Transcription completed: {transcription\_id}")

except Exception as e:

logger.error(f"Transcription failed: {transcription\_id}", exc\_info=True)

# Update project status

await self.project\_repo.update(project\_id, {

"status": "failed"

})

# Update transcription state

self.active\_transcriptions[transcription\_id]["status"] = "failed"

self.active\_transcriptions[transcription\_id]["error"] = str(e)

finally:

# Unload model to free memory

self.whisper\_engine.unload\_model()

async def \_save\_segments(self, transcript\_id: int, segments\_data: list):

"""

Save segments and words to database.

"""

from repositories.segment\_repository import SegmentRepository

from repositories.word\_repository import WordRepository

# This would use proper repositories in real implementation

# For brevity, simplified here

pass

def get\_transcription\_status(self, transcription\_id: str) -> Optional[Dict[str, Any]]:

"""

Get current status of a transcription.

"""

return self.active\_transcriptions.get(transcription\_id)

```

---

## Testing Architecture

### Unit Test Example

```python

# backend/tests/unit/test\_services/test\_project\_service.py

import pytest

from unittest.mock import Mock, AsyncMock

from services.project\_service import ProjectService

from models.project import Project

from utils.exceptions import ResourceNotFoundError

@pytest.fixture

def mock\_project\_repo():

return Mock()

@pytest.fixture

def mock\_transcript\_repo():

return Mock()

@pytest.fixture

def mock\_audio\_engine():

return Mock()

@pytest.fixture

def project\_service(mock\_project\_repo, mock\_transcript\_repo, mock\_audio\_engine):

return ProjectService(mock\_project\_repo, mock\_transcript\_repo, mock\_audio\_engine)

@pytest.mark.asyncio

async def test\_get\_project\_by\_id\_success(project\_service, mock\_project\_repo):

# Arrange

expected\_project = Project(id=1, name="Test Project")

mock\_project\_repo.get\_by\_id = AsyncMock(return\_value=expected\_project)

# Act

result = await project\_service.get\_project\_by\_id(1)

# Assert

assert result == expected\_project

mock\_project\_repo.get\_by\_id.assert\_called\_once\_with(1)

@pytest.mark.asyncio

async def test\_get\_project\_by\_id\_not\_found(project\_service, mock\_project\_repo):

# Arrange

mock\_project\_repo.get\_by\_id = AsyncMock(return\_value=None)

# Act & Assert

with pytest.raises(ResourceNotFoundError) as exc\_info:

await project\_service.get\_project\_by\_id(999)

assert "Project with ID 999 not found" in str(exc\_info.value)

```

---

## Performance Optimization

### Database Query Optimization

```python

# Use select\_related / joinedload to avoid N+1 queries

from sqlalchemy.orm import selectinload

async def get\_projects\_with\_transcripts(self):

result = await self.db.execute(

select(Project)

.options(selectinload(Project.transcript))

.where(Project.is\_deleted == False)

)

return result.scalars().all()

```

### Async Database Operations

```python

# backend/database/session.py

from sqlalchemy.ext.asyncio import AsyncSession, create\_async\_engine, async\_sessionmaker

from config import settings

engine = create\_async\_engine(

settings.DATABASE\_URL,

echo=settings.DEBUG,

future=True

)

AsyncSessionLocal = async\_sessionmaker(

engine,

class\_=AsyncSession,

expire\_on\_commit=False

)

async def get\_db() -> AsyncSession:

async with AsyncSessionLocal() as session:

yield session

```

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: Overall system design

- \*\*[04\_DATABASE\_DESIGN.md](04\_DATABASE\_DESIGN.md)\*\*: Database schema

- \*\*[05\_API\_SPECIFICATION.md](05\_API\_SPECIFICATION.md)\*\*: API endpoints

- \*\*[09\_TRANSCRIPTION\_ENGINE.md](09\_TRANSCRIPTION\_ENGINE.md)\*\*: Whisper integration details

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: Python coding standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Backend testing approach

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Security Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial backend architecture |

---

\*\*End of Document 07: Backend Architecture\*\*

# Document 8 of 20: Audio Engine Design

---

# 08\_AUDIO\_ENGINE\_DESIGN.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Audio Engineering Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Backend Lead, Frontend Lead, Engineering Lead |

---

## Table of Contents

1. [Audio Engine Overview](#audio-engine-overview)

2. [Architecture](#architecture)

3. [Audio Import Pipeline](#audio-import-pipeline)

4. [Audio Playback System](#audio-playback-system)

5. [Waveform Generation](#waveform-generation)

6. [Time Synchronization](#time-synchronization)

7. [Format Support](#format-support)

8. [Performance Optimization](#performance-optimization)

9. [Error Handling](#error-handling)

10. [Testing Strategy](#testing-strategy)

---

## Audio Engine Overview

### Purpose

The Audio Engine is responsible for all audio-related operations in the application:

1. \*\*Import & Validation\*\*: Accept audio files, validate format and integrity

2. \*\*Metadata Extraction\*\*: Extract duration, sample rate, channels, codec info

3. \*\*Format Conversion\*\*: Convert unsupported formats to standardized format (if needed)

4. \*\*Playback Control\*\*: Provide playback functionality (handled by frontend, metadata by backend)

5. \*\*Waveform Data\*\*: Generate waveform visualization data

6. \*\*Time Mapping\*\*: Map timestamps to audio positions for transcript synchronization

### Key Requirements

- \*\*Offline Operation\*\*: No cloud APIs, all processing local

- \*\*Format Support\*\*: MP3, WAV, M4A, FLAC, OGG, WMA

- \*\*Large File Handling\*\*: Support files up to 2GB, 8+ hours duration

- \*\*Performance\*\*: Fast metadata extraction (<1 second for most files)

- \*\*Accuracy\*\*: Precise timestamp mapping (±10ms accuracy)

- \*\*Memory Efficiency\*\*: Stream processing for large files

---

## Architecture

### Component Diagram

```mermaid

graph TB

subgraph "Frontend (React)"

AudioPlayer[Audio Player Component]

Waveform[Waveform Component]

PlaybackControls[Playback Controls]

end

subgraph "Backend (Python)"

AudioService[Audio Service]

AudioEngine[Audio Engine]

FFmpegWrapper[FFmpeg Wrapper]

MetadataExtractor[Metadata Extractor]

WaveformGenerator[Waveform Generator]

end

subgraph "External Tools"

FFmpeg[FFmpeg Binary]

end

subgraph "Storage"

AudioFiles[(Audio Files)]

WaveformCache[(Waveform Cache)]

end

AudioPlayer --> AudioService

Waveform --> AudioService

AudioService --> AudioEngine

AudioEngine --> FFmpegWrapper

AudioEngine --> MetadataExtractor

AudioEngine --> WaveformGenerator

FFmpegWrapper --> FFmpeg

FFmpeg --> AudioFiles

WaveformGenerator --> WaveformCache

style AudioEngine fill:#FFE6CC,stroke:#333,stroke-width:2px

style FFmpeg fill:#E6CCE6,stroke:#333,stroke-width:2px

```

---

### Technology Stack

| Component | Technology | Purpose |

|-----------|-----------|---------|

| \*\*Backend Audio Processing\*\* | FFmpeg | Format conversion, metadata extraction |

| \*\*Python Wrapper\*\* | `ffmpeg-python` | Pythonic FFmpeg interface |

| \*\*Alternative\*\* | `pydub` | Simpler API (optional) |

| \*\*Frontend Playback\*\* | Web Audio API | Native browser audio playback |

| \*\*Waveform Visualization\*\* | WaveSurfer.js | Waveform rendering |

| \*\*Alternative Waveform\*\* | Canvas API | Custom waveform (if needed) |

---

## Audio Import Pipeline

### Import Workflow

```mermaid

sequenceDiagram

participant User

participant Frontend

participant API

participant AudioService

participant AudioEngine

participant FFmpeg

participant Database

User->>Frontend: Select audio file

Frontend->>API: POST /api/projects {audio\_path}

API->>AudioService: create\_project(audio\_path)

AudioService->>AudioEngine: validate\_audio\_file(path)

AudioEngine->>FFmpeg: probe audio file

FFmpeg-->>AudioEngine: metadata

AudioEngine-->>AudioService: validation result + metadata

alt File is valid

AudioService->>Database: Create project record

Database-->>AudioService: Project created

AudioService-->>API: Project data

API-->>Frontend: 201 Created

Frontend-->>User: Project created successfully

else File is invalid

AudioEngine-->>AudioService: ValidationError

AudioService-->>API: Error

API-->>Frontend: 400 Bad Request

Frontend-->>User: Error message

end

```

---

### Backend Audio Engine

```python

# backend/engines/audio\_engine.py

import subprocess

import json

from pathlib import Path

from typing import Dict, Any, Optional

import logging

from utils.exceptions import AudioFileError

logger = logging.getLogger(\_\_name\_\_)

class AudioEngine:

"""

Audio processing engine using FFmpeg.

Responsibilities:

- Validate audio files

- Extract metadata (duration, format, sample rate, etc.)

- Convert audio formats (if needed)

- Generate waveform data

"""

def \_\_init\_\_(self, ffmpeg\_path: str = "ffmpeg", ffprobe\_path: str = "ffprobe"):

self.ffmpeg\_path = ffmpeg\_path

self.ffprobe\_path = ffprobe\_path

self.\_verify\_ffmpeg\_installed()

def \_verify\_ffmpeg\_installed(self):

"""

Verify FFmpeg is installed and accessible.

"""

try:

result = subprocess.run(

[self.ffprobe\_path, "-version"],

capture\_output=True,

text=True,

timeout=5

)

if result.returncode != 0:

raise AudioFileError("FFmpeg/FFprobe not found or not working")

logger.info(f"FFmpeg verified: {result.stdout.split()[0]}")

except FileNotFoundError:

raise AudioFileError(

"FFmpeg not found. Please install FFmpeg and ensure it's in PATH."

)

except subprocess.TimeoutExpired:

raise AudioFileError("FFmpeg verification timed out")

def validate\_audio\_file(self, audio\_path: str) -> bool:

"""

Validate that the file is a readable audio file.

Args:

audio\_path: Path to audio file

Returns:

True if valid

Raises:

AudioFileError: If file is invalid

"""

path = Path(audio\_path)

# Check file exists

if not path.exists():

raise AudioFileError(f"Audio file not found: {audio\_path}")

# Check file is readable

if not path.is\_file():

raise AudioFileError(f"Path is not a file: {audio\_path}")

# Check file size

file\_size\_mb = path.stat().st\_size / (1024 \* 1024)

if file\_size\_mb > 2000: # 2GB limit

raise AudioFileError(

f"File too large: {file\_size\_mb:.1f}MB. Maximum: 2000MB"

)

# Check format via FFprobe

try:

metadata = self.extract\_metadata(audio\_path)

if not metadata.get('format\_name'):

raise AudioFileError("Unable to detect audio format")

except Exception as e:

raise AudioFileError(f"Invalid audio file: {e}")

return True

def extract\_metadata(self, audio\_path: str) -> Dict[str, Any]:

"""

Extract audio file metadata using FFprobe.

Args:

audio\_path: Path to audio file

Returns:

Dictionary with metadata:

- duration (float): Duration in seconds

- format\_name (str): Container format (e.g., 'mp3', 'wav')

- codec\_name (str): Audio codec (e.g., 'mp3', 'pcm\_s16le')

- sample\_rate (int): Sample rate in Hz

- channels (int): Number of audio channels

- bit\_rate (int): Bit rate in bits/second

- file\_size (int): File size in bytes

Raises:

AudioFileError: If metadata extraction fails

"""

try:

# Run FFprobe to get JSON metadata

command = [

self.ffprobe\_path,

"-v", "quiet",

"-print\_format", "json",

"-show\_format",

"-show\_streams",

audio\_path

]

result = subprocess.run(

command,

capture\_output=True,

text=True,

timeout=10

)

if result.returncode != 0:

raise AudioFileError(f"FFprobe failed: {result.stderr}")

# Parse JSON output

probe\_data = json.loads(result.stdout)

# Extract format info

format\_info = probe\_data.get('format', {})

# Find audio stream

audio\_stream = None

for stream in probe\_data.get('streams', []):

if stream.get('codec\_type') == 'audio':

audio\_stream = stream

break

if not audio\_stream:

raise AudioFileError("No audio stream found in file")

# Build metadata dictionary

metadata = {

'duration': float(format\_info.get('duration', 0)),

'format\_name': format\_info.get('format\_name', '').split(',')[0],

'codec\_name': audio\_stream.get('codec\_name', 'unknown'),

'sample\_rate': int(audio\_stream.get('sample\_rate', 0)),

'channels': int(audio\_stream.get('channels', 0)),

'bit\_rate': int(format\_info.get('bit\_rate', 0)),

'file\_size': int(format\_info.get('size', 0)),

'format\_long\_name': format\_info.get('format\_long\_name', ''),

'codec\_long\_name': audio\_stream.get('codec\_long\_name', ''),

}

# Detect file extension

metadata['file\_extension'] = Path(audio\_path).suffix.lower()

logger.info(f"Extracted metadata for {Path(audio\_path).name}: "

f"{metadata['duration']:.1f}s, {metadata['format\_name']}, "

f"{metadata['sample\_rate']}Hz")

return metadata

except subprocess.TimeoutExpired:

raise AudioFileError("Metadata extraction timed out (file may be corrupted)")

except json.JSONDecodeError:

raise AudioFileError("Failed to parse FFprobe output")

except Exception as e:

logger.error(f"Metadata extraction failed: {e}", exc\_info=True)

raise AudioFileError(f"Metadata extraction failed: {e}")

def convert\_to\_wav(

self,

input\_path: str,

output\_path: str,

sample\_rate: int = 16000,

channels: int = 1

) -> str:

"""

Convert audio file to WAV format (useful for Whisper preprocessing).

Args:

input\_path: Source audio file

output\_path: Destination WAV file

sample\_rate: Target sample rate (default 16kHz for Whisper)

channels: Target channels (1=mono, 2=stereo)

Returns:

Path to converted file

Raises:

AudioFileError: If conversion fails

"""

try:

command = [

self.ffmpeg\_path,

"-i", input\_path,

"-ar", str(sample\_rate),

"-ac", str(channels),

"-y", # Overwrite output file

output\_path

]

logger.info(f"Converting {Path(input\_path).name} to WAV...")

result = subprocess.run(

command,

capture\_output=True,

text=True,

timeout=300 # 5 minutes max

)

if result.returncode != 0:

raise AudioFileError(f"Audio conversion failed: {result.stderr}")

logger.info(f"Conversion complete: {output\_path}")

return output\_path

except subprocess.TimeoutExpired:

raise AudioFileError("Audio conversion timed out")

except Exception as e:

logger.error(f"Audio conversion failed: {e}", exc\_info=True)

raise AudioFileError(f"Audio conversion failed: {e}")

def generate\_waveform\_data(

self,

audio\_path: str,

width: int = 1000,

height: int = 100

) -> Dict[str, Any]:

"""

Generate waveform data for visualization.

Args:

audio\_path: Path to audio file

width: Number of data points (samples)

height: Maximum amplitude value

Returns:

Dictionary with waveform data:

- samples: List of amplitude values

- duration: Audio duration in seconds

- sample\_rate: Samples per second

Raises:

AudioFileError: If waveform generation fails

"""

try:

# Extract raw audio samples

command = [

self.ffmpeg\_path,

"-i", audio\_path,

"-f", "f32le", # 32-bit float PCM

"-ac", "1", # Mono

"-ar", "8000", # 8kHz sample rate (sufficient for visualization)

"-" # Output to stdout

]

logger.info(f"Generating waveform data for {Path(audio\_path).name}...")

result = subprocess.run(

command,

capture\_output=True,

timeout=60

)

if result.returncode != 0:

raise AudioFileError("Failed to extract audio samples")

# Parse binary samples

import struct

samples = struct.unpack(f"{len(result.stdout) // 4}f", result.stdout)

# Downsample to desired width

chunk\_size = max(1, len(samples) // width)

downsampled = []

for i in range(0, len(samples), chunk\_size):

chunk = samples[i:i + chunk\_size]

if chunk:

# Take maximum absolute value in chunk

max\_val = max(abs(s) for s in chunk)

downsampled.append(int(max\_val \* height))

# Get duration

metadata = self.extract\_metadata(audio\_path)

return {

'samples': downsampled[:width], # Ensure exact width

'duration': metadata['duration'],

'sample\_rate': width / metadata['duration'],

'width': width,

'height': height

}

except subprocess.TimeoutExpired:

raise AudioFileError("Waveform generation timed out")

except Exception as e:

logger.error(f"Waveform generation failed: {e}", exc\_info=True)

raise AudioFileError(f"Waveform generation failed: {e}")

def get\_audio\_segment(

self,

audio\_path: str,

start\_time: float,

end\_time: float,

output\_path: str

) -> str:

"""

Extract a segment of audio (useful for testing or previews).

Args:

audio\_path: Source audio file

start\_time: Start time in seconds

end\_time: End time in seconds

output\_path: Output file path

Returns:

Path to extracted segment

Raises:

AudioFileError: If extraction fails

"""

try:

duration = end\_time - start\_time

command = [

self.ffmpeg\_path,

"-i", audio\_path,

"-ss", str(start\_time),

"-t", str(duration),

"-c", "copy", # Copy codec (fast)

"-y",

output\_path

]

result = subprocess.run(

command,

capture\_output=True,

text=True,

timeout=60

)

if result.returncode != 0:

raise AudioFileError(f"Segment extraction failed: {result.stderr}")

return output\_path

except Exception as e:

raise AudioFileError(f"Segment extraction failed: {e}")

```

---

### Audio Service Layer

```python

# backend/services/audio\_service.py

from pathlib import Path

from typing import Dict, Any, Optional

import logging

from engines.audio\_engine import AudioEngine

from utils.exceptions import AudioFileError, ValidationError

from config import settings

logger = logging.getLogger(\_\_name\_\_)

class AudioService:

"""

Service layer for audio operations.

Orchestrates audio engine calls and business logic.

"""

def \_\_init\_\_(self, audio\_engine: AudioEngine):

self.audio\_engine = audio\_engine

self.supported\_formats = settings.SUPPORTED\_AUDIO\_FORMATS

def validate\_and\_extract\_metadata(self, audio\_path: str) -> Dict[str, Any]:

"""

Validate audio file and extract metadata.

This is typically called during project creation.

Args:

audio\_path: Path to audio file

Returns:

Metadata dictionary

Raises:

ValidationError: If file is invalid

"""

# Check file extension

file\_ext = Path(audio\_path).suffix.lower()

if file\_ext not in self.supported\_formats:

raise ValidationError(

f"Unsupported audio format: {file\_ext}. "

f"Supported formats: {', '.join(self.supported\_formats)}"

)

# Validate file

try:

self.audio\_engine.validate\_audio\_file(audio\_path)

except AudioFileError as e:

raise ValidationError(str(e))

# Extract metadata

try:

metadata = self.audio\_engine.extract\_metadata(audio\_path)

except AudioFileError as e:

raise ValidationError(f"Failed to read audio file: {e}")

# Additional business logic validation

if metadata['duration'] == 0:

raise ValidationError("Audio file has zero duration")

if metadata['duration'] > 28800: # 8 hours

logger.warning(f"Very long audio file: {metadata['duration']}s")

return metadata

def get\_waveform\_data(

self,

audio\_path: str,

width: int = 1000,

use\_cache: bool = True

) -> Dict[str, Any]:

"""

Get waveform data, with optional caching.

Args:

audio\_path: Path to audio file

width: Number of waveform samples

use\_cache: Whether to use cached waveform data

Returns:

Waveform data dictionary

"""

# Check cache (if enabled)

if use\_cache:

cache\_path = self.\_get\_waveform\_cache\_path(audio\_path, width)

if cache\_path.exists():

logger.info(f"Using cached waveform: {cache\_path}")

import json

with open(cache\_path, 'r') as f:

return json.load(f)

# Generate waveform

waveform\_data = self.audio\_engine.generate\_waveform\_data(audio\_path, width)

# Cache result

if use\_cache:

cache\_path = self.\_get\_waveform\_cache\_path(audio\_path, width)

cache\_path.parent.mkdir(parents=True, exist\_ok=True)

import json

with open(cache\_path, 'w') as f:

json.dump(waveform\_data, f)

logger.info(f"Waveform cached: {cache\_path}")

return waveform\_data

def \_get\_waveform\_cache\_path(self, audio\_path: str, width: int) -> Path:

"""

Get cache file path for waveform data.

"""

import hashlib

# Create hash of audio file path + width

cache\_key = hashlib.md5(f"{audio\_path}\_{width}".encode()).hexdigest()

cache\_dir = settings.DATA\_DIR / "waveform\_cache"

return cache\_dir / f"{cache\_key}.json"

```

---

## Audio Playback System

### Frontend Audio Player

```typescript

// frontend/src/hooks/useAudioPlayer.ts

import { useRef, useState, useEffect, useCallback } from 'react';

interface UseAudioPlayerOptions {

onTimeUpdate?: (currentTime: number) => void;

onEnded?: () => void;

onError?: (error: Error) => void;

}

export const useAudioPlayer = (

audioUrl: string,

options: UseAudioPlayerOptions = {}

) => {

const audioRef = useRef<HTMLAudioElement | null>(null);

const [isPlaying, setIsPlaying] = useState(false);

const [currentTime, setCurrentTime] = useState(0);

const [duration, setDuration] = useState(0);

const [playbackRate, setPlaybackRate] = useState(1.0);

const [volume, setVolume] = useState(1.0);

const [isMuted, setIsMuted] = useState(false);

const [isLoading, setIsLoading] = useState(true);

const [error, setError] = useState<Error | null>(null);

// Initialize audio element

useEffect(() => {

const audio = new Audio(audioUrl);

audioRef.current = audio;

// Event listeners

const handleLoadedMetadata = () => {

setDuration(audio.duration);

setIsLoading(false);

};

const handleTimeUpdate = () => {

setCurrentTime(audio.currentTime);

options.onTimeUpdate?.(audio.currentTime);

};

const handleEnded = () => {

setIsPlaying(false);

options.onEnded?.();

};

const handleError = (e: ErrorEvent) => {

const error = new Error('Failed to load audio');

setError(error);

setIsLoading(false);

options.onError?.(error);

};

const handleCanPlay = () => {

setIsLoading(false);

};

const handleWaiting = () => {

setIsLoading(true);

};

audio.addEventListener('loadedmetadata', handleLoadedMetadata);

audio.addEventListener('timeupdate', handleTimeUpdate);

audio.addEventListener('ended', handleEnded);

audio.addEventListener('error', handleError as any);

audio.addEventListener('canplay', handleCanPlay);

audio.addEventListener('waiting', handleWaiting);

// Cleanup

return () => {

audio.pause();

audio.removeEventListener('loadedmetadata', handleLoadedMetadata);

audio.removeEventListener('timeupdate', handleTimeUpdate);

audio.removeEventListener('ended', handleEnded);

audio.removeEventListener('error', handleError as any);

audio.removeEventListener('canplay', handleCanPlay);

audio.removeEventListener('waiting', handleWaiting);

audio.src = '';

};

}, [audioUrl]);

// Play

const play = useCallback(async () => {

if (!audioRef.current) return;

try {

await audioRef.current.play();

setIsPlaying(true);

} catch (error) {

console.error('Playback failed:', error);

setError(error as Error);

}

}, []);

// Pause

const pause = useCallback(() => {

if (!audioRef.current) return;

audioRef.current.pause();

setIsPlaying(false);

}, []);

// Toggle play/pause

const togglePlayPause = useCallback(() => {

if (isPlaying) {

pause();

} else {

play();

}

}, [isPlaying, play, pause]);

// Seek to time

const seekTo = useCallback((time: number) => {

if (!audioRef.current) return;

audioRef.current.currentTime = Math.max(0, Math.min(time, duration));

setCurrentTime(audioRef.current.currentTime);

}, [duration]);

// Seek forward/backward

const seekBy = useCallback((seconds: number) => {

seekTo(currentTime + seconds);

}, [currentTime, seekTo]);

// Change playback rate

const changePlaybackRate = useCallback((rate: number) => {

if (!audioRef.current) return;

const clampedRate = Math.max(0.25, Math.min(rate, 2.0));

audioRef.current.playbackRate = clampedRate;

setPlaybackRate(clampedRate);

}, []);

// Change volume

const changeVolume = useCallback((vol: number) => {

if (!audioRef.current) return;

const clampedVolume = Math.max(0, Math.min(vol, 1.0));

audioRef.current.volume = clampedVolume;

setVolume(clampedVolume);

}, []);

// Toggle mute

const toggleMute = useCallback(() => {

if (!audioRef.current) return;

audioRef.current.muted = !audioRef.current.muted;

setIsMuted(audioRef.current.muted);

}, []);

return {

// State

isPlaying,

currentTime,

duration,

playbackRate,

volume,

isMuted,

isLoading,

error,

// Controls

play,

pause,

togglePlayPause,

seekTo,

seekBy,

changePlaybackRate,

changeVolume,

toggleMute,

};

};

```

---

## Waveform Generation

### Frontend Waveform Component

```typescript

// frontend/src/components/AudioPlayer/Waveform.tsx

import React, { useEffect, useRef } from 'react';

import WaveSurfer from 'wavesurfer.js';

interface WaveformProps {

audioUrl: string;

currentTime: number;

onSeek: (time: number) => void;

height?: number;

}

export const Waveform: React.FC<WaveformProps> = ({

audioUrl,

currentTime,

onSeek,

height = 128,

}) => {

const containerRef = useRef<HTMLDivElement>(null);

const wavesurferRef = useRef<WaveSurfer | null>(null);

useEffect(() => {

if (!containerRef.current) return;

// Initialize WaveSurfer

const wavesurfer = WaveSurfer.create({

container: containerRef.current,

waveColor: '#D9DCFF',

progressColor: '#4353FF',

cursorColor: '#4353FF',

barWidth: 2,

barGap: 1,

height: height,

responsive: true,

normalize: true,

backend: 'WebAudio',

});

// Load audio

wavesurfer.load(audioUrl);

// Handle seek

wavesurfer.on('seek', (progress) => {

const time = progress \* wavesurfer.getDuration();

onSeek(time);

});

wavesurferRef.current = wavesurfer;

return () => {

wavesurfer.destroy();

};

}, [audioUrl, height]);

// Update playback position

useEffect(() => {

if (!wavesurferRef.current) return;

const duration = wavesurferRef.current.getDuration();

if (duration > 0) {

const progress = currentTime / duration;

wavesurferRef.current.seekTo(progress);

}

}, [currentTime]);

return (

<div className="waveform-container">

<div ref={containerRef} className="waveform" />

</div>

);

};

```

---

## Time Synchronization

### Timestamp-to-Audio Mapping

```typescript

// frontend/src/utils/audioSync.ts

/\*\*

\* Find the word at a specific playback time

\*/

export function findWordAtTime(

segments: Segment[],

currentTime: number

): Word | null {

for (const segment of segments) {

for (const word of segment.words) {

if (currentTime >= word.start\_time && currentTime <= word.end\_time) {

return word;

}

}

}

return null;

}

/\*\*

\* Find all words in a time range

\*/

export function findWordsInRange(

segments: Segment[],

startTime: number,

endTime: number

): Word[] {

const words: Word[] = [];

for (const segment of segments) {

for (const word of segment.words) {

if (word.start\_time >= startTime && word.end\_time <= endTime) {

words.push(word);

}

}

}

return words;

}

/\*\*

\* Calculate the time to seek to for a specific word

\*/

export function getWordSeekTime(word: Word): number {

// Seek to 100ms before word start for context

return Math.max(0, word.start\_time - 0.1);

}

/\*\*

\* Auto-scroll editor to keep current word visible

\*/

export function scrollToWord(wordElement: HTMLElement) {

wordElement.scrollIntoView({

behavior: 'smooth',

block: 'center',

inline: 'nearest',

});

}

```

---

## Format Support

### Supported Audio Formats

| Format | Extension | Codec | Notes |

|--------|-----------|-------|-------|

| \*\*MP3\*\* | `.mp3` | MPEG Layer 3 | Most common, good compression |

| \*\*WAV\*\* | `.wav` | PCM | Uncompressed, best quality |

| \*\*M4A\*\* | `.m4a` | AAC | Apple format, good compression |

| \*\*FLAC\*\* | `.flac` | FLAC | Lossless compression |

| \*\*OGG\*\* | `.ogg` | Vorbis | Open format |

| \*\*WMA\*\* | `.wma` | Windows Media Audio | Windows format |

### Format Detection

```python

# backend/utils/audio\_utils.py

from pathlib import Path

from typing import Optional

AUDIO\_FORMATS = {

'.mp3': 'MPEG Audio',

'.wav': 'WAV Audio',

'.m4a': 'AAC Audio',

'.flac': 'FLAC Audio',

'.ogg': 'Ogg Vorbis',

'.wma': 'Windows Media Audio',

}

def get\_format\_name(file\_path: str) -> Optional[str]:

"""Get human-readable format name from file extension."""

ext = Path(file\_path).suffix.lower()

return AUDIO\_FORMATS.get(ext)

def is\_supported\_format(file\_path: str) -> bool:

"""Check if file format is supported."""

ext = Path(file\_path).suffix.lower()

return ext in AUDIO\_FORMATS

```

---

## Performance Optimization

### Large File Handling

```python

# backend/engines/audio\_engine.py (continued)

class AudioEngine:

# ... (previous methods)

def stream\_waveform\_data(

self,

audio\_path: str,

chunk\_duration: float = 60.0,

width\_per\_chunk: int = 1000

):

"""

Generate waveform data in chunks for large files.

Yields chunks of waveform data to avoid loading entire file in memory.

Args:

audio\_path: Path to audio file

chunk\_duration: Duration of each chunk in seconds

width\_per\_chunk: Number of samples per chunk

Yields:

Dictionary with chunk data

"""

metadata = self.extract\_metadata(audio\_path)

total\_duration = metadata['duration']

num\_chunks = int(total\_duration / chunk\_duration) + 1

for i in range(num\_chunks):

start\_time = i \* chunk\_duration

end\_time = min((i + 1) \* chunk\_duration, total\_duration)

if start\_time >= total\_duration:

break

# Extract chunk

import tempfile

with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:

chunk\_path = tmp.name

try:

self.get\_audio\_segment(audio\_path, start\_time, end\_time, chunk\_path)

chunk\_waveform = self.generate\_waveform\_data(chunk\_path, width\_per\_chunk)

yield {

'chunk\_index': i,

'start\_time': start\_time,

'end\_time': end\_time,

'waveform': chunk\_waveform,

}

finally:

Path(chunk\_path).unlink(missing\_ok=True)

```

---

## Error Handling

### Audio-Specific Errors

```python

# backend/utils/exceptions.py (audio-specific)

class AudioFileError(ApplicationError):

"""Base class for audio file errors."""

pass

class UnsupportedFormatError(AudioFileError):

"""Audio format not supported."""

def \_\_init\_\_(self, format: str, supported\_formats: list):

super().\_\_init\_\_(

f"Unsupported audio format: {format}. Supported: {', '.join(supported\_formats)}",

"UNSUPPORTED\_FORMAT",

{"format": format, "supported\_formats": supported\_formats}

)

class CorruptedAudioError(AudioFileError):

"""Audio file is corrupted or unreadable."""

def \_\_init\_\_(self, file\_path: str):

super().\_\_init\_\_(

f"Audio file is corrupted or unreadable: {file\_path}",

"CORRUPTED\_AUDIO",

{"file\_path": file\_path}

)

class AudioTooLargeError(AudioFileError):

"""Audio file exceeds size limit."""

def \_\_init\_\_(self, size\_mb: float, max\_size\_mb: int):

super().\_\_init\_\_(

f"Audio file too large: {size\_mb:.1f}MB. Maximum: {max\_size\_mb}MB",

"AUDIO\_TOO\_LARGE",

{"size\_mb": size\_mb, "max\_size\_mb": max\_size\_mb}

)

```

---

## Testing Strategy

### Unit Tests

```python

# backend/tests/unit/test\_engines/test\_audio\_engine.py

import pytest

from pathlib import Path

from engines.audio\_engine import AudioEngine

from utils.exceptions import AudioFileError

@pytest.fixture

def audio\_engine():

return AudioEngine()

@pytest.fixture

def sample\_audio\_path():

# Path to test audio file

return "tests/fixtures/audio\_samples/test\_audio.mp3"

def test\_validate\_audio\_file\_success(audio\_engine, sample\_audio\_path):

# Should not raise exception

result = audio\_engine.validate\_audio\_file(sample\_audio\_path)

assert result is True

def test\_validate\_audio\_file\_not\_found(audio\_engine):

with pytest.raises(AudioFileError, match="not found"):

audio\_engine.validate\_audio\_file("nonexistent.mp3")

def test\_extract\_metadata(audio\_engine, sample\_audio\_path):

metadata = audio\_engine.extract\_metadata(sample\_audio\_path)

assert 'duration' in metadata

assert 'format\_name' in metadata

assert 'sample\_rate' in metadata

assert metadata['duration'] > 0

assert metadata['sample\_rate'] > 0

def test\_generate\_waveform\_data(audio\_engine, sample\_audio\_path):

waveform = audio\_engine.generate\_waveform\_data(sample\_audio\_path, width=100)

assert 'samples' in waveform

assert 'duration' in waveform

assert len(waveform['samples']) == 100

assert all(isinstance(s, int) for s in waveform['samples'])

```

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: Overall architecture

- \*\*[06\_FRONTEND\_ARCHITECTURE.md](06\_FRONTEND\_ARCHITECTURE.md)\*\*: Frontend audio player

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Backend integration

- \*\*[09\_TRANSCRIPTION\_ENGINE.md](09\_TRANSCRIPTION\_ENGINE.md)\*\*: Whisper audio processing

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Testing approach

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Audio Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial audio engine design |

---

\*\*End of Document 08: Audio Engine Design\*\*

# Document 9 of 20: Transcription Engine

---

# 09\_TRANSCRIPTION\_ENGINE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | AI/ML Engineering Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Backend Lead, ML Lead, Engineering Lead |

---

## Table of Contents

1. [Transcription Engine Overview](#transcription-engine-overview)

2. [Whisper Integration](#whisper-integration)

3. [Model Management](#model-management)

4. [Transcription Pipeline](#transcription-pipeline)

5. [Progress Tracking](#progress-tracking)

6. [Word-Level Timestamps](#word-level-timestamps)

7. [Language Detection](#language-detection)

8. [Performance Optimization](#performance-optimization)

9. [Error Handling](#error-handling)

10. [Testing Strategy](#testing-strategy)

---

## Transcription Engine Overview

### Purpose

The Transcription Engine is the core AI component responsible for converting audio to text using OpenAI's Whisper model via the `faster-whisper` library.

### Key Responsibilities

1. \*\*Model Loading\*\*: Load and manage Whisper models (tiny to large-v3)

2. \*\*Audio Transcription\*\*: Convert speech to text with word-level timestamps

3. \*\*Language Detection\*\*: Auto-detect audio language

4. \*\*Progress Reporting\*\*: Stream real-time transcription progress

5. \*\*Resource Management\*\*: Handle CPU/GPU computation, memory optimization

6. \*\*Quality Assurance\*\*: Provide confidence scores for transcribed words

### Architecture Overview

```mermaid

graph TB

subgraph "API Layer"

TranscribeEndpoint[POST /api/transcribe]

end

subgraph "Service Layer"

TranscriptionService[Transcription Service]

ProgressTracker[Progress Tracker]

end

subgraph "Engine Layer"

WhisperEngine[Whisper Engine]

ModelLoader[Model Loader]

AudioPreprocessor[Audio Preprocessor]

end

subgraph "External Libraries"

FasterWhisper[faster-whisper]

CTranslate2[CTranslate2]

FFmpeg[FFmpeg]

end

subgraph "Storage"

ModelStorage[(Whisper Models)]

AudioFiles[(Audio Files)]

Database[(SQLite - Transcripts)]

end

TranscribeEndpoint --> TranscriptionService

TranscriptionService --> WhisperEngine

TranscriptionService --> ProgressTracker

WhisperEngine --> ModelLoader

WhisperEngine --> AudioPreprocessor

WhisperEngine --> FasterWhisper

FasterWhisper --> CTranslate2

AudioPreprocessor --> FFmpeg

ModelLoader --> ModelStorage

AudioPreprocessor --> AudioFiles

TranscriptionService --> Database

style WhisperEngine fill:#FFE6CC,stroke:#333,stroke-width:2px

style FasterWhisper fill:#E6CCE6,stroke:#333,stroke-width:2px

```

---

## Whisper Integration

### faster-whisper Overview

\*\*Library\*\*: `faster-whisper`

\*\*Backend\*\*: CTranslate2 (optimized inference engine)

\*\*Advantages\*\*:

- 4x faster than original Whisper implementation

- Lower memory usage (up to 2x reduction)

- Same model weights and accuracy as OpenAI Whisper

- Support for CPU and GPU (CUDA)

- Quantization support (int8, float16)

\*\*Installation\*\*:

```bash

pip install faster-whisper

```

\*\*GPU Support\*\* (optional):

```bash

# NVIDIA CUDA support

pip install faster-whisper[cuda]

```

---

### Whisper Engine Implementation

```python

# backend/engines/whisper\_engine.py

from typing import Generator, Dict, Any, Optional, List

from pathlib import Path

import logging

from dataclasses import dataclass

from faster\_whisper import WhisperModel

from faster\_whisper.transcribe import Segment, Word as WhisperWord

from utils.exceptions import ModelNotFoundError, TranscriptionError

from config import settings

logger = logging.getLogger(\_\_name\_\_)

@dataclass

class TranscriptionSegment:

"""Structured segment data"""

id: int

start: float

end: float

text: str

words: List[Dict[str, Any]]

avg\_logprob: float

no\_speech\_prob: float

compression\_ratio: float

@dataclass

class TranscriptionInfo:

"""Metadata about transcription"""

language: str

language\_probability: float

duration: float

duration\_after\_vad: float

class WhisperEngine:

"""

Whisper transcription engine using faster-whisper.

This engine handles:

- Model loading and management

- Audio transcription with word-level timestamps

- Language detection

- Progress tracking

- GPU/CPU computation

Example usage:

engine = WhisperEngine(models\_dir=Path("models"))

engine.load\_model("medium")

for update in engine.transcribe("audio.mp3"):

if update["type"] == "segment":

print(update["data"]["text"])

"""

# Model specifications

MODEL\_SPECS = {

"tiny": {"size\_mb": 75, "vram\_gb": 1, "speed\_factor": 32, "accuracy": "Low"},

"base": {"size\_mb": 142, "vram\_gb": 1, "speed\_factor": 16, "accuracy": "Medium"},

"small": {"size\_mb": 466, "vram\_gb": 2, "speed\_factor": 6, "accuracy": "Good"},

"medium": {"size\_mb": 1464, "vram\_gb": 5, "speed\_factor": 2, "accuracy": "High"},

"large-v2": {"size\_mb": 2870, "vram\_gb": 10, "speed\_factor": 1, "accuracy": "Best"},

"large-v3": {"size\_mb": 2870, "vram\_gb": 10, "speed\_factor": 1, "accuracy": "Best"},

}

def \_\_init\_\_(

self,

models\_dir: Path,

device: str = "auto",

compute\_type: str = "auto"

):

"""

Initialize Whisper engine.

Args:

models\_dir: Directory containing Whisper models

device: Computation device ("auto", "cpu", "cuda")

compute\_type: Computation precision ("auto", "int8", "float16", "float32")

"""

self.models\_dir = Path(models\_dir)

self.device = self.\_resolve\_device(device)

self.compute\_type = self.\_resolve\_compute\_type(compute\_type)

self.loaded\_model: Optional[WhisperModel] = None

self.current\_model\_name: Optional[str] = None

logger.info(f"WhisperEngine initialized: device={self.device}, compute\_type={self.compute\_type}")

def \_resolve\_device(self, device: str) -> str:

"""Resolve device (auto-detect CUDA if available)"""

if device == "auto":

try:

import torch

return "cuda" if torch.cuda.is\_available() else "cpu"

except ImportError:

return "cpu"

return device

def \_resolve\_compute\_type(self, compute\_type: str) -> str:

"""Resolve compute type based on device"""

if compute\_type == "auto":

if self.device == "cuda":

return "float16" # FP16 for GPU

else:

return "int8" # INT8 quantization for CPU

return compute\_type

def get\_model\_path(self, model\_name: str) -> Path:

"""Get path to model directory"""

return self.models\_dir / f"whisper-{model\_name}"

def is\_model\_installed(self, model\_name: str) -> bool:

"""Check if model is installed locally"""

model\_path = self.get\_model\_path(model\_name)

return model\_path.exists() and (model\_path / "model.bin").exists()

def load\_model(self, model\_name: str) -> None:

"""

Load a Whisper model into memory.

Args:

model\_name: Model size (tiny, base, small, medium, large-v2, large-v3)

Raises:

ModelNotFoundError: If model is not installed

TranscriptionError: If model loading fails

"""

if model\_name not in self.MODEL\_SPECS:

raise ModelNotFoundError(

f"Unknown model: {model\_name}. "

f"Available: {', '.join(self.MODEL\_SPECS.keys())}"

)

if not self.is\_model\_installed(model\_name):

raise ModelNotFoundError(

f"Model '{model\_name}' not installed. "

f"Please download it first via Settings > Models."

)

model\_path = self.get\_model\_path(model\_name)

logger.info(f"Loading Whisper model: {model\_name}")

logger.info(f" Path: {model\_path}")

logger.info(f" Device: {self.device}")

logger.info(f" Compute type: {self.compute\_type}")

try:

# Unload previous model

if self.loaded\_model is not None:

self.unload\_model()

# Load new model

self.loaded\_model = WhisperModel(

str(model\_path),

device=self.device,

compute\_type=self.compute\_type,

cpu\_threads=settings.MAX\_WORKERS if self.device == "cpu" else 0,

num\_workers=1 # Single worker for transcription

)

self.current\_model\_name = model\_name

logger.info(f"Model '{model\_name}' loaded successfully")

except Exception as e:

logger.error(f"Failed to load model '{model\_name}': {e}", exc\_info=True)

raise TranscriptionError(f"Failed to load model: {e}")

def unload\_model(self) -> None:

"""Unload current model to free memory"""

if self.loaded\_model is not None:

logger.info(f"Unloading model: {self.current\_model\_name}")

del self.loaded\_model

self.loaded\_model = None

self.current\_model\_name = None

# Force garbage collection

import gc

gc.collect()

if self.device == "cuda":

try:

import torch

torch.cuda.empty\_cache()

except ImportError:

pass

def transcribe(

self,

audio\_path: str,

language: Optional[str] = None,

task: str = "transcribe",

word\_timestamps: bool = True,

vad\_filter: bool = True,

beam\_size: int = 5,

best\_of: int = 5,

temperature: float = 0.0,

condition\_on\_previous\_text: bool = True

) -> Generator[Dict[str, Any], None, None]:

"""

Transcribe audio file with progress updates.

Args:

audio\_path: Path to audio file

language: Language code (e.g., 'en', 'es', 'hi'). None for auto-detect.

task: 'transcribe' or 'translate' (translate to English)

word\_timestamps: Generate word-level timestamps

vad\_filter: Use voice activity detection to filter silence

beam\_size: Beam search size (higher = more accurate, slower)

best\_of: Number of candidates for sampling (higher = better quality)

temperature: Sampling temperature (0 = deterministic)

condition\_on\_previous\_text: Use previous text for context

Yields:

Dictionary with progress updates:

- type: "info" | "segment" | "progress" | "complete"

- data: Type-specific data

Raises:

TranscriptionError: If transcription fails

"""

if self.loaded\_model is None:

raise TranscriptionError("No model loaded. Call load\_model() first.")

logger.info(f"Starting transcription: {Path(audio\_path).name}")

logger.info(f" Model: {self.current\_model\_name}")

logger.info(f" Language: {language or 'auto-detect'}")

logger.info(f" Task: {task}")

logger.info(f" Word timestamps: {word\_timestamps}")

logger.info(f" VAD filter: {vad\_filter}")

try:

# Configure VAD parameters

vad\_parameters = None

if vad\_filter:

vad\_parameters = dict(

threshold=0.5,

min\_speech\_duration\_ms=250,

max\_speech\_duration\_s=float('inf'),

min\_silence\_duration\_ms=2000,

window\_size\_samples=1024,

speech\_pad\_ms=400

)

# Perform transcription

segments, info = self.loaded\_model.transcribe(

audio\_path,

language=language,

task=task,

beam\_size=beam\_size,

best\_of=best\_of,

temperature=temperature,

condition\_on\_previous\_text=condition\_on\_previous\_text,

word\_timestamps=word\_timestamps,

vad\_filter=vad\_filter,

vad\_parameters=vad\_parameters

)

# Yield transcription info

transcription\_info = TranscriptionInfo(

language=info.language,

language\_probability=info.language\_probability,

duration=info.duration,

duration\_after\_vad=info.duration\_after\_vad

)

yield {

"type": "info",

"data": {

"language": transcription\_info.language,

"language\_probability": transcription\_info.language\_probability,

"duration": transcription\_info.duration,

"duration\_after\_vad": transcription\_info.duration\_after\_vad

}

}

logger.info(f"Language detected: {info.language} (probability: {info.language\_probability:.2f})")

logger.info(f"Audio duration: {info.duration:.2f}s")

# Process segments

segment\_count = 0

total\_words = 0

for segment in segments:

segment\_count += 1

# Extract word data

words\_data = []

if word\_timestamps and segment.words:

for word in segment.words:

words\_data.append({

"word": word.word.strip(),

"start": round(word.start, 3),

"end": round(word.end, 3),

"probability": round(word.probability, 4)

})

total\_words += 1

# Build segment data

segment\_data = TranscriptionSegment(

id=segment.id,

start=round(segment.start, 3),

end=round(segment.end, 3),

text=segment.text.strip(),

words=words\_data,

avg\_logprob=segment.avg\_logprob,

no\_speech\_prob=segment.no\_speech\_prob,

compression\_ratio=segment.compression\_ratio

)

# Yield segment

yield {

"type": "segment",

"data": {

"id": segment\_data.id,

"start": segment\_data.start,

"end": segment\_data.end,

"text": segment\_data.text,

"words": segment\_data.words,

"avg\_logprob": segment\_data.avg\_logprob,

"no\_speech\_prob": segment\_data.no\_speech\_prob,

"compression\_ratio": segment\_data.compression\_ratio

}

}

# Yield progress update

if info.duration > 0:

progress = min((segment.end / info.duration) \* 100, 100.0)

yield {

"type": "progress",

"data": {

"progress": round(progress, 2),

"current\_time": segment.end,

"total\_duration": info.duration,

"segments\_processed": segment\_count,

"words\_processed": total\_words

}

}

# Yield completion

yield {

"type": "complete",

"data": {

"total\_segments": segment\_count,

"total\_words": total\_words,

"total\_duration": info.duration,

"language": info.language

}

}

logger.info(f"Transcription complete: {segment\_count} segments, {total\_words} words")

except Exception as e:

logger.error(f"Transcription failed: {e}", exc\_info=True)

raise TranscriptionError(f"Transcription failed: {e}")

def get\_model\_info(self, model\_name: str) -> Dict[str, Any]:

"""Get information about a model"""

if model\_name not in self.MODEL\_SPECS:

raise ModelNotFoundError(f"Unknown model: {model\_name}")

specs = self.MODEL\_SPECS[model\_name]

model\_path = self.get\_model\_path(model\_name)

return {

"name": model\_name,

"installed": self.is\_model\_installed(model\_name),

"path": str(model\_path),

"size\_mb": specs["size\_mb"],

"vram\_gb": specs["vram\_gb"],

"speed\_factor": specs["speed\_factor"],

"accuracy": specs["accuracy"],

"description": self.\_get\_model\_description(model\_name)

}

def \_get\_model\_description(self, model\_name: str) -> str:

"""Get human-readable model description"""

descriptions = {

"tiny": "Fastest, lowest accuracy. Good for quick drafts.",

"base": "Fast, decent accuracy. Good balance for most use cases.",

"small": "Moderate speed, good accuracy. Recommended for general use.",

"medium": "Slower, high accuracy. Best for important transcriptions.",

"large-v2": "Slowest, best accuracy. Professional-grade quality.",

"large-v3": "Latest model, best accuracy. Professional-grade quality.",

}

return descriptions.get(model\_name, "")

```

---

## Model Management

### Model Download Service

```python

# backend/services/model\_service.py

import asyncio

import aiohttp

from pathlib import Path

from typing import Dict, Any, AsyncGenerator

import logging

import hashlib

from config import settings

from utils.exceptions import ModelNotFoundError, DownloadError

logger = logging.getLogger(\_\_name\_\_)

class ModelService:

"""

Service for managing Whisper model downloads.

Handles:

- Model download from Hugging Face

- Progress tracking

- Checksum verification

- Disk space validation

"""

# Hugging Face model URLs

MODEL\_URLS = {

"tiny": "https://huggingface.co/guillaumekln/faster-whisper-tiny/resolve/main",

"base": "https://huggingface.co/guillaumekln/faster-whisper-base/resolve/main",

"small": "https://huggingface.co/guillaumekln/faster-whisper-small/resolve/main",

"medium": "https://huggingface.co/guillaumekln/faster-whisper-medium/resolve/main",

"large-v2": "https://huggingface.co/guillaumekln/faster-whisper-large-v2/resolve/main",

"large-v3": "https://huggingface.co/guillaumekln/faster-whisper-large-v3/resolve/main",

}

# Required model files

MODEL\_FILES = [

"model.bin",

"config.json",

"vocabulary.txt",

"tokenizer.json",

]

def \_\_init\_\_(self, models\_dir: Path):

self.models\_dir = Path(models\_dir)

self.models\_dir.mkdir(parents=True, exist\_ok=True)

async def download\_model(

self,

model\_name: str

) -> AsyncGenerator[Dict[str, Any], None]:

"""

Download a Whisper model from Hugging Face.

Args:

model\_name: Model to download (tiny, base, small, medium, large-v2, large-v3)

Yields:

Progress updates:

- type: "downloading" | "extracting" | "complete"

- progress: 0-100

- downloaded\_mb: Bytes downloaded

- total\_mb: Total size

Raises:

ModelNotFoundError: If model is unknown

DownloadError: If download fails

"""

if model\_name not in self.MODEL\_URLS:

raise ModelNotFoundError(f"Unknown model: {model\_name}")

base\_url = self.MODEL\_URLS[model\_name]

model\_dir = self.models\_dir / f"whisper-{model\_name}"

model\_dir.mkdir(parents=True, exist\_ok=True)

logger.info(f"Downloading model: {model\_name}")

logger.info(f" Destination: {model\_dir}")

try:

total\_size = 0

downloaded\_size = 0

# Download each file

async with aiohttp.ClientSession() as session:

for filename in self.MODEL\_FILES:

file\_url = f"{base\_url}/{filename}"

file\_path = model\_dir / filename

logger.info(f"Downloading {filename}...")

async with session.get(file\_url) as response:

if response.status != 200:

raise DownloadError(f"Failed to download {filename}: HTTP {response.status}")

file\_size = int(response.headers.get('content-length', 0))

total\_size += file\_size

# Download file with progress

with open(file\_path, 'wb') as f:

async for chunk in response.content.iter\_chunked(1024 \* 1024): # 1MB chunks

f.write(chunk)

downloaded\_size += len(chunk)

# Yield progress

progress = (downloaded\_size / total\_size \* 100) if total\_size > 0 else 0

yield {

"type": "downloading",

"progress": round(progress, 2),

"downloaded\_mb": round(downloaded\_size / (1024 \* 1024), 2),

"total\_mb": round(total\_size / (1024 \* 1024), 2),

"current\_file": filename

}

logger.info(f"Downloaded {filename} ({file\_size / (1024\*1024):.1f}MB)")

# Verify installation

if self.\_verify\_model\_installation(model\_dir):

yield {

"type": "complete",

"progress": 100.0,

"model\_name": model\_name,

"model\_path": str(model\_dir)

}

logger.info(f"Model '{model\_name}' downloaded successfully")

else:

raise DownloadError("Model installation verification failed")

except aiohttp.ClientError as e:

logger.error(f"Download failed: {e}", exc\_info=True)

raise DownloadError(f"Download failed: {e}")

except Exception as e:

logger.error(f"Unexpected error during download: {e}", exc\_info=True)

raise DownloadError(f"Download failed: {e}")

def \_verify\_model\_installation(self, model\_dir: Path) -> bool:

"""Verify all required files are present"""

for filename in self.MODEL\_FILES:

file\_path = model\_dir / filename

if not file\_path.exists():

logger.error(f"Missing file: {filename}")

return False

return True

def delete\_model(self, model\_name: str) -> int:

"""

Delete a model to free disk space.

Args:

model\_name: Model to delete

Returns:

Freed space in bytes

Raises:

ModelNotFoundError: If model is not installed

"""

model\_dir = self.models\_dir / f"whisper-{model\_name}"

if not model\_dir.exists():

raise ModelNotFoundError(f"Model '{model\_name}' is not installed")

# Calculate size before deletion

total\_size = sum(f.stat().st\_size for f in model\_dir.rglob('\*') if f.is\_file())

# Delete directory

import shutil

shutil.rmtree(model\_dir)

logger.info(f"Deleted model '{model\_name}' (freed {total\_size / (1024\*1024):.1f}MB)")

return total\_size

def list\_models(self) -> Dict[str, Dict[str, Any]]:

"""

List all available models with installation status.

Returns:

Dictionary mapping model names to info

"""

from engines.whisper\_engine import WhisperEngine

engine = WhisperEngine(self.models\_dir)

models\_info = {}

for model\_name in self.MODEL\_URLS.keys():

models\_info[model\_name] = engine.get\_model\_info(model\_name)

return models\_info

```

---

## Transcription Pipeline

### Transcription Service

```python

# backend/services/transcription\_service.py

import asyncio

from typing import Dict, Any, Optional

from uuid import uuid4

from datetime import datetime

import logging

from repositories.project\_repository import ProjectRepository

from repositories.transcript\_repository import TranscriptRepository

from repositories.segment\_repository import SegmentRepository

from repositories.word\_repository import WordRepository

from engines.whisper\_engine import WhisperEngine

from models.transcript import Transcript

from models.segment import Segment

from models.word import Word

from utils.exceptions import ResourceNotFoundError, TranscriptionError

from config import settings

logger = logging.getLogger(\_\_name\_\_)

class TranscriptionService:

"""

Service for managing transcription workflows.

Orchestrates:

- Transcription initiation and tracking

- Progress reporting

- Database persistence

- Error handling and recovery

"""

def \_\_init\_\_(

self,

project\_repo: ProjectRepository,

transcript\_repo: TranscriptRepository,

segment\_repo: SegmentRepository,

word\_repo: WordRepository,

whisper\_engine: WhisperEngine

):

self.project\_repo = project\_repo

self.transcript\_repo = transcript\_repo

self.segment\_repo = segment\_repo

self.word\_repo = word\_repo

self.whisper\_engine = whisper\_engine

# Track active transcriptions

self.active\_transcriptions: Dict[str, Dict[str, Any]] = {}

async def start\_transcription(

self,

project\_id: int,

model\_name: str,

language: Optional[str] = None,

task: str = "transcribe"

) -> str:

"""

Start a new transcription job.

Args:

project\_id: Project to transcribe

model\_name: Whisper model to use

language: Optional language hint

task: 'transcribe' or 'translate'

Returns:

transcription\_id: Unique ID to track progress

Raises:

ResourceNotFoundError: If project doesn't exist

"""

# Verify project exists

project = await self.project\_repo.get\_by\_id(project\_id)

if not project:

raise ResourceNotFoundError(f"Project {project\_id} not found")

# Generate transcription ID

transcription\_id = f"txn\_{uuid4().hex[:12]}"

# Update project status

await self.project\_repo.update(project\_id, {

"status": "transcribing",

"model\_used": model\_name,

"transcription\_progress": 0.0

})

# Initialize transcription state

self.active\_transcriptions[transcription\_id] = {

"project\_id": project\_id,

"status": "started",

"progress": 0.0,

"model": model\_name,

"started\_at": datetime.utcnow(),

"error": None

}

# Start background task

asyncio.create\_task(

self.\_run\_transcription(

transcription\_id,

project\_id,

project.audio\_path,

model\_name,

language,

task

)

)

logger.info(f"Transcription started: {transcription\_id} for project {project\_id}")

return transcription\_id

async def \_run\_transcription(

self,

transcription\_id: str,

project\_id: int,

audio\_path: str,

model\_name: str,

language: Optional[str],

task: str

):

"""

Background task: Execute transcription and save results.

"""

try:

# Load model

self.whisper\_engine.load\_model(model\_name)

# Create transcript record

transcript = Transcript(project\_id=project\_id)

transcript = await self.transcript\_repo.create(transcript)

# Collect segments

segments\_data = []

# Perform transcription

for update in self.whisper\_engine.transcribe(

audio\_path,

language=language,

task=task

):

if update["type"] == "info":

# Update transcript with language info

await self.transcript\_repo.update(transcript.id, {

"language\_detected": update["data"]["language"],

"language\_probability": update["data"]["language\_probability"],

"total\_duration": update["data"]["duration"]

})

elif update["type"] == "segment":

# Store segment data

segments\_data.append(update["data"])

elif update["type"] == "progress":

# Update progress

progress = update["data"]["progress"]

await self.project\_repo.update(project\_id, {

"transcription\_progress": progress

})

self.active\_transcriptions[transcription\_id]["progress"] = progress

self.active\_transcriptions[transcription\_id]["status"] = "in\_progress"

# Save all segments and words to database

await self.\_save\_transcript\_data(transcript.id, segments\_data)

# Calculate statistics

total\_words = sum(len(seg["words"]) for seg in segments\_data)

avg\_confidence = self.\_calculate\_avg\_confidence(segments\_data)

# Update transcript

await self.transcript\_repo.update(transcript.id, {

"total\_segments": len(segments\_data),

"total\_words": total\_words,

"avg\_confidence": avg\_confidence,

"transcribed\_at": datetime.utcnow()

})

# Update project status

await self.project\_repo.update(project\_id, {

"status": "completed",

"transcription\_progress": 100.0

})

# Update transcription state

self.active\_transcriptions[transcription\_id]["status"] = "completed"

self.active\_transcriptions[transcription\_id]["completed\_at"] = datetime.utcnow()

logger.info(f"Transcription completed: {transcription\_id}")

except Exception as e:

logger.error(f"Transcription failed: {transcription\_id}", exc\_info=True)

# Update project status

await self.project\_repo.update(project\_id, {

"status": "failed"

})

# Update transcription state

self.active\_transcriptions[transcription\_id]["status"] = "failed"

self.active\_transcriptions[transcription\_id]["error"] = str(e)

finally:

# Unload model to free memory

self.whisper\_engine.unload\_model()

async def \_save\_transcript\_data(

self,

transcript\_id: int,

segments\_data: list

):

"""

Save segments and words to database.

This method handles bulk insertion for performance.

"""

for seg\_index, seg\_data in enumerate(segments\_data):

# Create segment

segment = Segment(

transcript\_id=transcript\_id,

segment\_index=seg\_index,

start\_time=seg\_data["start"],

end\_time=seg\_data["end"],

text\_content=seg\_data["text"],

avg\_confidence=self.\_calculate\_segment\_confidence(seg\_data["words"]),

word\_count=len(seg\_data["words"])

)

segment = await self.segment\_repo.create(segment)

# Create words

for word\_index, word\_data in enumerate(seg\_data["words"]):

word = Word(

segment\_id=segment.id,

word\_index=word\_index,

word\_text=word\_data["word"],

start\_time=word\_data["start"],

end\_time=word\_data["end"],

confidence=word\_data["probability"],

manually\_edited=False

)

await self.word\_repo.create(word)

def \_calculate\_segment\_confidence(self, words: list) -> float:

"""Calculate average confidence for segment"""

if not words:

return 0.0

return sum(w["probability"] for w in words) / len(words)

def \_calculate\_avg\_confidence(self, segments\_data: list) -> float:

"""Calculate overall average confidence"""

all\_probs = []

for seg in segments\_data:

all\_probs.extend(w["probability"] for w in seg["words"])

return sum(all\_probs) / len(all\_probs) if all\_probs else 0.0

def get\_transcription\_status(self, transcription\_id: str) -> Optional[Dict[str, Any]]:

"""

Get current status of a transcription.

Returns:

Status dictionary or None if not found

"""

return self.active\_transcriptions.get(transcription\_id)

async def cancel\_transcription(self, transcription\_id: str):

"""

Cancel an in-progress transcription.

Note: In current implementation, transcription cannot be truly cancelled

mid-processing. This sets status to 'cancelled' for future cleanup.

"""

if transcription\_id in self.active\_transcriptions:

state = self.active\_transcriptions[transcription\_id]

state["status"] = "cancelled"

# Update project

await self.project\_repo.update(state["project\_id"], {

"status": "cancelled"

})

logger.info(f"Transcription cancelled: {transcription\_id}")

```

---

## Progress Tracking

### Server-Sent Events (SSE) for Real-Time Progress

```python

# backend/api/v1/routes/transcribe.py

from fastapi import APIRouter, Depends, HTTPException

from fastapi.responses import StreamingResponse

from typing import AsyncGenerator

import asyncio

import json

from api.dependencies import get\_transcription\_service

from services.transcription\_service import TranscriptionService

from api.v1.schemas.transcription import TranscriptionRequest, TranscriptionResponse

router = APIRouter(prefix="/transcribe", tags=["transcription"])

@router.post("/", response\_model=TranscriptionResponse)

async def start\_transcription(

request: TranscriptionRequest,

service: TranscriptionService = Depends(get\_transcription\_service)

):

"""

Start a new transcription job.

Returns transcription\_id for tracking progress via SSE endpoint.

"""

transcription\_id = await service.start\_transcription(

project\_id=request.project\_id,

model\_name=request.model,

language=request.language,

task=request.task

)

return TranscriptionResponse(

transcription\_id=transcription\_id,

project\_id=request.project\_id,

status="started",

progress\_url=f"/api/transcribe/{transcription\_id}/progress"

)

@router.get("/{transcription\_id}/progress")

async def stream\_transcription\_progress(

transcription\_id: str,

service: TranscriptionService = Depends(get\_transcription\_service)

):

"""

Stream real-time transcription progress via Server-Sent Events.

Event types:

- progress: Progress update (0-100%)

- complete: Transcription finished

- error: Transcription failed

"""

async def event\_generator() -> AsyncGenerator[str, None]:

"""Generate SSE events"""

try:

while True:

status = service.get\_transcription\_status(transcription\_id)

if not status:

yield f"event: error\ndata: {json.dumps({'error': 'Transcription not found'})}\n\n"

break

# Send progress update

yield f"event: progress\ndata: {json.dumps(status)}\n\n"

# Check if complete or failed

if status["status"] in ["completed", "failed", "cancelled"]:

yield f"event: {status['status']}\ndata: {json.dumps(status)}\n\n"

break

# Wait before next update

await asyncio.sleep(1)

except asyncio.CancelledError:

# Client disconnected

pass

return StreamingResponse(

event\_generator(),

media\_type="text/event-stream",

headers={

"Cache-Control": "no-cache",

"Connection": "keep-alive",

}

)

```

---

## Word-Level Timestamps

### Timestamp Accuracy

Whisper provides word-level timestamps with the following characteristics:

- \*\*Accuracy\*\*: ±50-200ms depending on audio quality and speech rate

- \*\*Granularity\*\*: Start and end time for each word

- \*\*Alignment\*\*: Forced alignment using attention weights

### Example Word Timestamp Data

```python

{

"word": "Hello",

"start": 0.5, # Start time in seconds

"end": 0.8, # End time in seconds

"probability": 0.95 # Confidence score (0-1)

}

```

### Handling Timestamp Edge Cases

```python

def validate\_word\_timestamps(words: list) -> list:

"""

Validate and clean word timestamps.

Fixes:

- Overlapping timestamps

- Negative durations

- Out-of-order timestamps

"""

cleaned\_words = []

prev\_end = 0.0

for word in words:

start = max(word["start"], prev\_end)

end = max(word["end"], start + 0.01) # Minimum 10ms duration

cleaned\_words.append({

\*\*word,

"start": start,

"end": end

})

prev\_end = end

return cleaned\_words

```

---

## Language Detection

### Supported Languages

Whisper supports 99 languages. Most common:

| Language | Code | Notes |

|----------|------|-------|

| English | `en` | Best accuracy |

| Spanish | `es` | Excellent |

| French | `fr` | Excellent |

| German | `de` | Excellent |

| Italian | `it` | Excellent |

| Portuguese | `pt` | Excellent |

| Russian | `ru` | Very good |

| Chinese | `zh` | Very good |

| Japanese | `ja` | Very good |

| Hindi | `hi` | Good |

| Arabic | `ar` | Good |

### Auto-Detection

If no language is specified, Whisper automatically detects the language:

```python

# Auto-detect language

segments, info = model.transcribe(audio\_path, language=None)

print(f"Detected: {info.language} (probability: {info.language\_probability})")

```

\*\*Detection Accuracy\*\*:

- Typically >95% accurate for clear audio

- Based on first 30 seconds of audio

- Returns probability score (0-1)

---

## Performance Optimization

### CPU vs GPU Performance

| Model | CPU (i7) | GPU (RTX 3060) | Speedup |

|-------|----------|----------------|---------|

| tiny | 10x realtime | 50x realtime | 5x |

| base | 5x realtime | 30x realtime | 6x |

| small | 2x realtime | 12x realtime | 6x |

| medium | 0.8x realtime | 5x realtime | 6x |

| large-v2 | 0.3x realtime | 2x realtime | 7x |

### Memory Optimization

```python

# Use INT8 quantization on CPU for lower memory

model = WhisperModel("medium", device="cpu", compute\_type="int8")

# Use FP16 on GPU for speed

model = WhisperModel("medium", device="cuda", compute\_type="float16")

```

### Batch Processing

For multiple files:

```python

async def batch\_transcribe(audio\_files: list, model\_name: str):

"""

Transcribe multiple files sequentially.

Note: Whisper doesn't support true batch inference,

so files are processed one at a time.

"""

whisper\_engine = WhisperEngine(models\_dir=Path("models"))

whisper\_engine.load\_model(model\_name)

results = []

for audio\_path in audio\_files:

segments = []

for update in whisper\_engine.transcribe(audio\_path):

if update["type"] == "segment":

segments.append(update["data"])

results.append(segments)

whisper\_engine.unload\_model()

return results

```

---

## Error Handling

### Transcription-Specific Errors

```python

# backend/utils/exceptions.py (transcription-specific)

class TranscriptionError(ApplicationError):

"""Base transcription error"""

pass

class ModelLoadError(TranscriptionError):

"""Model failed to load"""

def \_\_init\_\_(self, model\_name: str, reason: str):

super().\_\_init\_\_(

f"Failed to load model '{model\_name}': {reason}",

"MODEL\_LOAD\_ERROR",

{"model\_name": model\_name, "reason": reason}

)

class OutOfMemoryError(TranscriptionError):

"""Insufficient memory for transcription"""

def \_\_init\_\_(self, model\_name: str):

super().\_\_init\_\_(

f"Out of memory. Try a smaller model than '{model\_name}'.",

"OUT\_OF\_MEMORY",

{"model\_name": model\_name}

)

class AudioTooLongError(TranscriptionError):

"""Audio file too long for model"""

def \_\_init\_\_(self, duration: float, max\_duration: float = 28800):

super().\_\_init\_\_(

f"Audio too long: {duration:.0f}s. Maximum: {max\_duration:.0f}s",

"AUDIO\_TOO\_LONG",

{"duration": duration, "max\_duration": max\_duration}

)

```

---

## Testing Strategy

### Unit Tests

```python

# backend/tests/unit/test\_engines/test\_whisper\_engine.py

import pytest

from pathlib import Path

from engines.whisper\_engine import WhisperEngine

from utils.exceptions import ModelNotFoundError, TranscriptionError

@pytest.fixture

def whisper\_engine(tmp\_path):

return WhisperEngine(models\_dir=tmp\_path)

def test\_model\_specs(whisper\_engine):

"""Test model specifications are defined"""

assert "tiny" in whisper\_engine.MODEL\_SPECS

assert "large-v3" in whisper\_engine.MODEL\_SPECS

assert whisper\_engine.MODEL\_SPECS["medium"]["accuracy"] == "High"

def test\_model\_path(whisper\_engine, tmp\_path):

"""Test model path generation"""

path = whisper\_engine.get\_model\_path("medium")

expected = tmp\_path / "whisper-medium"

assert path == expected

def test\_load\_model\_not\_found(whisper\_engine):

"""Test loading non-existent model raises error"""

with pytest.raises(ModelNotFoundError):

whisper\_engine.load\_model("medium")

@pytest.mark.integration

def test\_transcription\_with\_real\_audio(whisper\_engine):

"""

Integration test with real audio file.

Requires:

- Downloaded model

- Test audio file

"""

# This would use a real test audio file

# For brevity, skipped here

pass

```

---

## Related Documents

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Backend integration

- \*\*[08\_AUDIO\_ENGINE\_DESIGN.md](08\_AUDIO\_ENGINE\_DESIGN.md)\*\*: Audio preprocessing

- \*\*[10\_EDITOR\_ENGINE.md](10\_EDITOR\_ENGINE.md)\*\*: Transcript editing

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Testing approach

- \*\*[19\_TASK\_BREAKDOWN.md](19\_TASK\_BREAKDOWN.md)\*\*: Implementation tasks

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*ML Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial transcription engine design |

---

\*\*End of Document 09: Transcription Engine\*\*

# Document 10 of 20: Editor Engine

---

# 10\_EDITOR\_ENGINE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Frontend Engineering Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Frontend Lead, Backend Lead, UX Lead |

---

## Table of Contents

1. [Editor Engine Overview](#editor-engine-overview)

2. [Architecture](#architecture)

3. [Word-Level Editing](#word-level-editing)

4. [Audio Synchronization](#audio-synchronization)

5. [Undo/Redo System](#undoredo-system)

6. [Autosave Strategy](#autosave-strategy)

7. [Search and Replace](#search-and-replace)

8. [Segment Operations](#segment-operations)

9. [Performance Optimization](#performance-optimization)

10. [Accessibility](#accessibility)

---

## Editor Engine Overview

### Purpose

The Editor Engine is the core component for transcript editing, providing:

1. \*\*Rich Text Editing\*\*: Word-level editing with timestamp preservation

2. \*\*Audio Synchronization\*\*: Click-to-play, auto-scroll, highlight current word

3. \*\*Undo/Redo\*\*: Full history management with timestamp preservation

4. \*\*Autosave\*\*: Automatic background saving to prevent data loss

5. \*\*Search\*\*: Full-text search with jump-to-word functionality

6. \*\*Segment Manipulation\*\*: Split, merge, and reorder segments

### Key Requirements

- \*\*Precision\*\*: Word-level editing granularity

- \*\*Performance\*\*: Handle 50,000+ word transcripts smoothly

- \*\*Preservation\*\*: Maintain timestamps through all operations

- \*\*Responsiveness\*\*: <100ms interaction latency

- \*\*Undo Stack\*\*: Support 100+ undo operations

- \*\*Unicode\*\*: Full support for all scripts (Devanagari, Arabic, Chinese, etc.)

---

## Architecture

### Component Diagram

```mermaid

graph TB

subgraph "Frontend Components"

TranscriptEditor[Transcript Editor Component]

SegmentRenderer[Segment Renderer]

WordComponent[Word Component]

EditorToolbar[Editor Toolbar]

end

subgraph "Editor Engine"

EditorCore[Editor Core]

UndoManager[Undo Manager]

SyncEngine[Audio Sync Engine]

SearchEngine[Search Engine]

AutosaveManager[Autosave Manager]

end

subgraph "State Management"

EditorStore[Editor Store - Zustand]

AudioStore[Audio Store]

end

subgraph "Backend API"

EditorAPI[Editor API Endpoints]

AutosaveAPI[Autosave API]

end

TranscriptEditor --> EditorCore

TranscriptEditor --> EditorToolbar

SegmentRenderer --> WordComponent

EditorCore --> UndoManager

EditorCore --> SyncEngine

EditorCore --> SearchEngine

EditorCore --> AutosaveManager

EditorCore --> EditorStore

SyncEngine --> AudioStore

AutosaveManager --> AutosaveAPI

EditorCore --> EditorAPI

style EditorCore fill:#FFE6CC,stroke:#333,stroke-width:2px

style EditorStore fill:#E6CCE6,stroke:#333,stroke-width:2px

```

---

### Technology Stack

| Component | Technology | Purpose |

|-----------|-----------|---------|

| \*\*Editor Core\*\* | TypeScript | Business logic, state management |

| \*\*UI Framework\*\* | React 18+ | Component rendering |

| \*\*State\*\* | Zustand | Global editor state |

| \*\*Virtualization\*\* | TanStack Virtual | Efficient rendering of large transcripts |

| \*\*Diff Algorithm\*\* | Custom | Minimal DOM updates |

| \*\*Debouncing\*\* | Lodash | Autosave optimization |

---

## Word-Level Editing

### Data Model

```typescript

// frontend/src/types/transcript.ts

export interface Word {

id: number;

word\_index: number;

word\_text: string;

start\_time: number;

end\_time: number;

confidence: number;

manually\_edited: boolean;

original\_text?: string;

segment\_id: number;

}

export interface Segment {

id: number;

segment\_index: number;

start\_time: number;

end\_time: number;

text\_content: string;

avg\_confidence: number;

word\_count: number;

words: Word[];

transcript\_id: number;

}

export interface Transcript {

id: number;

project\_id: number;

language\_detected: string;

language\_probability: number;

total\_segments: number;

total\_words: number;

total\_duration: number;

avg\_confidence: number;

segments: Segment[];

}

```

---

### Word Component

```typescript

// frontend/src/components/TranscriptEditor/WordComponent.tsx

import React, { useRef, useEffect, useState } from 'react';

import clsx from 'clsx';

import { Word } from '@/types/transcript';

interface WordComponentProps {

word: Word;

isActive: boolean; // Currently playing

isSelected: boolean; // Selected by user

showConfidence: boolean; // Show confidence indicator

confidenceThreshold: number;

onWordClick: (wordId: number) => void;

onWordEdit: (wordId: number, newText: string) => void;

}

export const WordComponent: React.FC<WordComponentProps> = ({

word,

isActive,

isSelected,

showConfidence,

confidenceThreshold,

onWordClick,

onWordEdit,

}) => {

const wordRef = useRef<HTMLSpanElement>(null);

const [isEditing, setIsEditing] = useState(false);

const [editText, setEditText] = useState(word.word\_text);

// Auto-scroll to active word

useEffect(() => {

if (isActive && wordRef.current) {

wordRef.current.scrollIntoView({

behavior: 'smooth',

block: 'center',

inline: 'nearest',

});

}

}, [isActive]);

// Determine if word has low confidence

const isLowConfidence = word.confidence < confidenceThreshold;

// Handle double-click to edit

const handleDoubleClick = () => {

setIsEditing(true);

};

// Handle edit submission

const handleEditSubmit = () => {

if (editText !== word.word\_text) {

onWordEdit(word.id, editText);

}

setIsEditing(false);

};

// Handle edit cancel

const handleEditCancel = () => {

setEditText(word.word\_text);

setIsEditing(false);

};

// Render editable input

if (isEditing) {

return (

<input

type="text"

value={editText}

onChange={(e) => setEditText(e.target.value)}

onBlur={handleEditSubmit}

onKeyDown={(e) => {

if (e.key === 'Enter') handleEditSubmit();

if (e.key === 'Escape') handleEditCancel();

}}

autoFocus

className="inline-block px-1 border border-blue-500 rounded"

style={{ width: `${editText.length + 1}ch` }}

/>

);

}

// Render word

return (

<span

ref={wordRef}

className={clsx(

'word',

'cursor-pointer',

'px-0.5',

'rounded',

'transition-colors',

'hover:bg-gray-100',

isActive && 'bg-blue-200 font-semibold',

isSelected && 'bg-blue-100',

isLowConfidence && showConfidence && 'bg-yellow-50 border-b-2 border-yellow-400',

word.manually\_edited && 'text-green-700 italic'

)}

onClick={() => onWordClick(word.id)}

onDoubleClick={handleDoubleClick}

title={`Confidence: ${(word.confidence \* 100).toFixed(1)}%${

word.manually\_edited ? ' (Edited)' : ''

}`}

data-word-id={word.id}

data-start-time={word.start\_time}

data-end-time={word.end\_time}

>

{word.word\_text}

</span>

);

};

```

---

### Segment Renderer

```typescript

// frontend/src/components/TranscriptEditor/SegmentRenderer.tsx

import React from 'react';

import { Segment } from '@/types/transcript';

import { WordComponent } from './WordComponent';

interface SegmentRendererProps {

segment: Segment;

activeWordId: number | null;

selectedWordIds: number[];

showConfidence: boolean;

confidenceThreshold: number;

showTimestamps: boolean;

onWordClick: (wordId: number) => void;

onWordEdit: (wordId: number, newText: string) => void;

}

export const SegmentRenderer: React.FC<SegmentRendererProps> = ({

segment,

activeWordId,

selectedWordIds,

showConfidence,

confidenceThreshold,

showTimestamps,

onWordClick,

onWordEdit,

}) => {

return (

<div className="segment mb-4 p-3 bg-white rounded-lg shadow-sm hover:shadow-md transition-shadow">

{showTimestamps && (

<div className="timestamp text-xs text-gray-500 mb-1">

{formatTime(segment.start\_time)} - {formatTime(segment.end\_time)}

</div>

)}

<div className="segment-text leading-relaxed">

{segment.words.map((word) => (

<React.Fragment key={word.id}>

<WordComponent

word={word}

isActive={word.id === activeWordId}

isSelected={selectedWordIds.includes(word.id)}

showConfidence={showConfidence}

confidenceThreshold={confidenceThreshold}

onWordClick={onWordClick}

onWordEdit={onWordEdit}

/>

{' '}

</React.Fragment>

))}

</div>

{showConfidence && (

<div className="segment-stats text-xs text-gray-400 mt-2">

Avg confidence: {(segment.avg\_confidence \* 100).toFixed(1)}%

{' · '}

{segment.word\_count} words

</div>

)}

</div>

);

};

// Time formatting utility

function formatTime(seconds: number): string {

const hours = Math.floor(seconds / 3600);

const minutes = Math.floor((seconds % 3600) / 60);

const secs = Math.floor(seconds % 60);

if (hours > 0) {

return `${hours}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;

}

return `${minutes}:${secs.toString().padStart(2, '0')}`;

}

```

---

### Virtualized Transcript Editor

```typescript

// frontend/src/components/TranscriptEditor/TranscriptEditor.tsx

import React, { useMemo } from 'react';

import { useVirtualizer } from '@tanstack/react-virtual';

import { useEditorStore } from '@/store/editorStore';

import { useAudioStore } from '@/store/audioStore';

import { SegmentRenderer } from './SegmentRenderer';

import { EditorToolbar } from './EditorToolbar';

export const TranscriptEditor: React.FC = () => {

const {

segments,

selectedWordIds,

showConfidence,

confidenceThreshold,

showTimestamps,

updateWord,

} = useEditorStore();

const { currentTime } = useAudioStore();

const parentRef = React.useRef<HTMLDivElement>(null);

// Find active word based on current playback time

const activeWordId = useMemo(() => {

for (const segment of segments) {

for (const word of segment.words) {

if (currentTime >= word.start\_time && currentTime <= word.end\_time) {

return word.id;

}

}

}

return null;

}, [segments, currentTime]);

// Virtualize segments for performance

const rowVirtualizer = useVirtualizer({

count: segments.length,

getScrollElement: () => parentRef.current,

estimateSize: () => 100, // Estimated segment height

overscan: 5,

});

const handleWordClick = (wordId: number) => {

// Find word and seek to its timestamp

for (const segment of segments) {

const word = segment.words.find((w) => w.id === wordId);

if (word) {

// Seek to 100ms before word start for context

const seekTime = Math.max(0, word.start\_time - 0.1);

// This would trigger audio player seek

useAudioStore.getState().seekTo(seekTime);

break;

}

}

};

const handleWordEdit = async (wordId: number, newText: string) => {

await updateWord(wordId, newText);

};

return (

<div className="transcript-editor flex flex-col h-full">

<EditorToolbar />

<div

ref={parentRef}

className="transcript-content flex-1 overflow-auto p-4 bg-gray-50"

style={{ height: '100%' }}

>

<div

style={{

height: `${rowVirtualizer.getTotalSize()}px`,

width: '100%',

position: 'relative',

}}

>

{rowVirtualizer.getVirtualItems().map((virtualRow) => {

const segment = segments[virtualRow.index];

return (

<div

key={virtualRow.key}

style={{

position: 'absolute',

top: 0,

left: 0,

width: '100%',

transform: `translateY(${virtualRow.start}px)`,

}}

>

<SegmentRenderer

segment={segment}

activeWordId={activeWordId}

selectedWordIds={selectedWordIds}

showConfidence={showConfidence}

confidenceThreshold={confidenceThreshold}

showTimestamps={showTimestamps}

onWordClick={handleWordClick}

onWordEdit={handleWordEdit}

/>

</div>

);

})}

</div>

</div>

</div>

);

};

```

---

## Audio Synchronization

### Sync Engine

```typescript

// frontend/src/hooks/useAudioSync.ts

import { useEffect, useCallback } from 'react';

import { useEditorStore } from '@/store/editorStore';

import { useAudioStore } from '@/store/audioStore';

export const useAudioSync = () => {

const { segments } = useEditorStore();

const { currentTime, isPlaying } = useAudioStore();

// Find word at current time

const findWordAtTime = useCallback((time: number) => {

for (const segment of segments) {

for (const word of segment.words) {

if (time >= word.start\_time && time <= word.end\_time) {

return word;

}

}

}

return null;

}, [segments]);

// Auto-highlight current word

useEffect(() => {

if (isPlaying) {

const currentWord = findWordAtTime(currentTime);

if (currentWord) {

// Update active word in store (triggers re-render)

useEditorStore.setState({ activeWordId: currentWord.id });

}

}

}, [currentTime, isPlaying, findWordAtTime]);

// Seek to word

const seekToWord = useCallback((wordId: number) => {

for (const segment of segments) {

const word = segment.words.find((w) => w.id === wordId);

if (word) {

const seekTime = Math.max(0, word.start\_time - 0.1);

useAudioStore.getState().seekTo(seekTime);

return;

}

}

}, [segments]);

return {

findWordAtTime,

seekToWord,

};

};

```

---

## Undo/Redo System

### Undo Manager

```typescript

// frontend/src/lib/undoManager.ts

import { Segment, Word } from '@/types/transcript';

export interface EditorAction {

type: 'UPDATE\_WORD' | 'UPDATE\_SEGMENT' | 'SPLIT\_SEGMENT' | 'MERGE\_SEGMENTS';

timestamp: number;

data: any;

inverse?: EditorAction; // Action to undo this action

}

export class UndoManager {

private undoStack: EditorAction[] = [];

private redoStack: EditorAction[] = [];

private maxStackSize: number;

constructor(maxStackSize: number = 100) {

this.maxStackSize = maxStackSize;

}

/\*\*

\* Add an action to the undo stack

\*/

pushAction(action: EditorAction): void {

// Add to undo stack

this.undoStack.push(action);

// Limit stack size

if (this.undoStack.length > this.maxStackSize) {

this.undoStack.shift();

}

// Clear redo stack (can't redo after new action)

this.redoStack = [];

}

/\*\*

\* Undo the last action

\*/

undo(): EditorAction | null {

const action = this.undoStack.pop();

if (!action || !action.inverse) return null;

// Move to redo stack

this.redoStack.push(action);

return action.inverse;

}

/\*\*

\* Redo the last undone action

\*/

redo(): EditorAction | null {

const action = this.redoStack.pop();

if (!action) return null;

// Move back to undo stack

this.undoStack.push(action);

return action;

}

/\*\*

\* Check if undo is available

\*/

canUndo(): boolean {

return this.undoStack.length > 0;

}

/\*\*

\* Check if redo is available

\*/

canRedo(): boolean {

return this.redoStack.length > 0;

}

/\*\*

\* Clear all history

\*/

clear(): void {

this.undoStack = [];

this.redoStack = [];

}

}

```

---

### Editor Store with Undo/Redo

```typescript

// frontend/src/store/editorStore.ts

import { create } from 'zustand';

import { Segment, Word } from '@/types/transcript';

import { UndoManager, EditorAction } from '@/lib/undoManager';

import { editorService } from '@/services/editorService';

interface EditorState {

// Data

segments: Segment[];

activeWordId: number | null;

selectedWordIds: number[];

// UI state

showTimestamps: boolean;

showConfidence: boolean;

confidenceThreshold: number;

// Undo/Redo

undoManager: UndoManager;

// Actions

setSegments: (segments: Segment[]) => void;

updateWord: (wordId: number, newText: string) => Promise<void>;

updateSegment: (segmentId: number, newText: string) => Promise<void>;

undo: () => void;

redo: () => void;

canUndo: () => boolean;

canRedo: () => boolean;

}

export const useEditorStore = create<EditorState>((set, get) => ({

// Initial state

segments: [],

activeWordId: null,

selectedWordIds: [],

showTimestamps: false,

showConfidence: true,

confidenceThreshold: 0.7,

undoManager: new UndoManager(100),

// Actions

setSegments: (segments) => set({ segments }),

updateWord: async (wordId, newText) => {

const state = get();

// Find word

let oldWord: Word | undefined;

let segmentId: number | undefined;

for (const segment of state.segments) {

const word = segment.words.find((w) => w.id === wordId);

if (word) {

oldWord = { ...word };

segmentId = segment.id;

break;

}

}

if (!oldWord || !segmentId) return;

// Create undo action

const action: EditorAction = {

type: 'UPDATE\_WORD',

timestamp: Date.now(),

data: { wordId, newText },

inverse: {

type: 'UPDATE\_WORD',

timestamp: Date.now(),

data: { wordId, newText: oldWord.word\_text },

},

};

// Update word in state

const updatedSegments = state.segments.map((segment) =>

segment.id === segmentId

? {

...segment,

words: segment.words.map((word) =>

word.id === wordId

? { ...word, word\_text: newText, manually\_edited: true }

: word

),

}

: segment

);

set({ segments: updatedSegments });

// Add to undo stack

state.undoManager.pushAction(action);

// Persist to backend

try {

await editorService.updateWord(wordId, { word\_text: newText });

} catch (error) {

console.error('Failed to update word:', error);

// Optionally revert on error

}

},

undo: () => {

const state = get();

const inverseAction = state.undoManager.undo();

if (inverseAction) {

// Apply inverse action

if (inverseAction.type === 'UPDATE\_WORD') {

const { wordId, newText } = inverseAction.data;

const updatedSegments = state.segments.map((segment) => ({

...segment,

words: segment.words.map((word) =>

word.id === wordId ? { ...word, word\_text: newText } : word

),

}));

set({ segments: updatedSegments });

}

}

},

redo: () => {

const state = get();

const action = state.undoManager.redo();

if (action) {

// Re-apply action

if (action.type === 'UPDATE\_WORD') {

const { wordId, newText } = action.data;

const updatedSegments = state.segments.map((segment) => ({

...segment,

words: segment.words.map((word) =>

word.id === wordId ? { ...word, word\_text: newText } : word

),

}));

set({ segments: updatedSegments });

}

}

},

canUndo: () => get().undoManager.canUndo(),

canRedo: () => get().undoManager.canRedo(),

}));

```

---

## Autosave Strategy

### Autosave Hook

```typescript

// frontend/src/hooks/useAutosave.ts

import { useEffect, useRef } from 'react';

import { useEditorStore } from '@/store/editorStore';

import { editorService } from '@/services/editorService';

import { debounce } from 'lodash';

import { toast } from 'react-hot-toast';

export const useAutosave = (projectId: number, interval: number = 30000) => {

const { segments } = useEditorStore();

const lastSavedRef = useRef<string>('');

const saveTimeoutRef = useRef<NodeJS.Timeout | null>(null);

// Debounced save function

const debouncedSave = useRef(

debounce(async (projectId: number, segments: any) => {

try {

const currentState = JSON.stringify(segments);

// Only save if changed

if (currentState === lastSavedRef.current) return;

await editorService.autosave(projectId, segments);

lastSavedRef.current = currentState;

toast.success('Auto-saved', { duration: 1000, position: 'bottom-right' });

} catch (error) {

console.error('Autosave failed:', error);

toast.error('Autosave failed', { duration: 2000 });

}

}, interval)

).current;

// Trigger autosave on segment changes

useEffect(() => {

debouncedSave(projectId, segments);

return () => {

debouncedSave.cancel();

};

}, [segments, projectId, debouncedSave]);

// Save on unmount

useEffect(() => {

return () => {

if (saveTimeoutRef.current) {

clearTimeout(saveTimeoutRef.current);

}

// Force immediate save on unmount

editorService.autosave(projectId, segments);

};

}, [projectId, segments]);

};

```

---

### Backend Autosave Endpoint

```python

# backend/api/v1/routes/editor.py

from fastapi import APIRouter, Depends

from typing import List

from api.dependencies import get\_editor\_service

from api.v1.schemas.editor import AutosaveRequest

from services.editor\_service import EditorService

router = APIRouter(prefix="/editor", tags=["editor"])

@router.post("/autosave")

async def autosave\_editor\_state(

request: AutosaveRequest,

service: EditorService = Depends(get\_editor\_service)

):

"""

Save current editor state.

This endpoint is called periodically (every 30s by default)

to prevent data loss.

"""

await service.autosave(

project\_id=request.project\_id,

segments=request.segments

)

return {"success": True, "message": "Editor state saved"}

```

---

## Search and Replace

### Search Engine

```typescript

// frontend/src/lib/searchEngine.ts

import { Segment, Word } from '@/types/transcript';

export interface SearchResult {

segmentId: number;

segmentIndex: number;

wordId: number;

wordIndex: number;

word: Word;

context: string; // Surrounding text for preview

}

export class SearchEngine {

/\*\*

\* Search for text in transcript

\*/

static search(

segments: Segment[],

query: string,

options: {

caseSensitive?: boolean;

wholeWord?: boolean;

useRegex?: boolean;

} = {}

): SearchResult[] {

const results: SearchResult[] = [];

if (!query) return results;

const {

caseSensitive = false,

wholeWord = false,

useRegex = false,

} = options;

// Prepare search pattern

let pattern: RegExp;

if (useRegex) {

try {

pattern = new RegExp(query, caseSensitive ? 'g' : 'gi');

} catch (e) {

// Invalid regex

return results;

}

} else {

const escapedQuery = query.replace(/[.\*+?^${}()|[\]\\]/g, '\\$&');

const wordBoundary = wholeWord ? '\\b' : '';

pattern = new RegExp(

`${wordBoundary}${escapedQuery}${wordBoundary}`,

caseSensitive ? 'g' : 'gi'

);

}

// Search through segments

for (const segment of segments) {

for (const word of segment.words) {

if (pattern.test(word.word\_text)) {

// Get context (5 words before and after)

const wordIndex = segment.words.indexOf(word);

const contextStart = Math.max(0, wordIndex - 5);

const contextEnd = Math.min(segment.words.length, wordIndex + 6);

const context = segment.words

.slice(contextStart, contextEnd)

.map((w) => w.word\_text)

.join(' ');

results.push({

segmentId: segment.id,

segmentIndex: segment.segment\_index,

wordId: word.id,

wordIndex: word.word\_index,

word,

context,

});

}

}

}

return results;

}

/\*\*

\* Replace text in transcript

\*/

static replace(

segments: Segment[],

searchQuery: string,

replaceText: string,

options: {

caseSensitive?: boolean;

wholeWord?: boolean;

replaceAll?: boolean;

} = {}

): { segments: Segment[]; replacedCount: number } {

const { caseSensitive = false, wholeWord = false, replaceAll = false } = options;

let replacedCount = 0;

const updatedSegments = segments.map((segment) => ({

...segment,

words: segment.words.map((word) => {

// Skip if already replaced and not replaceAll

if (!replaceAll && replacedCount > 0) return word;

// Check if word matches

const matches = wholeWord

? word.word\_text === searchQuery

: caseSensitive

? word.word\_text.includes(searchQuery)

: word.word\_text.toLowerCase().includes(searchQuery.toLowerCase());

if (matches) {

replacedCount++;

return {

...word,

word\_text: replaceText,

manually\_edited: true,

};

}

return word;

}),

}));

return { segments: updatedSegments, replacedCount };

}

}

```

---

### Search UI Component

```typescript

// frontend/src/components/TranscriptEditor/SearchPanel.tsx

import React, { useState } from 'react';

import { SearchEngine, SearchResult } from '@/lib/searchEngine';

import { useEditorStore } from '@/store/editorStore';

import { MagnifyingGlassIcon, XMarkIcon } from '@heroicons/react/24/outline';

export const SearchPanel: React.FC = () => {

const { segments, setSegments } = useEditorStore();

const [searchQuery, setSearchQuery] = useState('');

const [replaceText, setReplaceText] = useState('');

const [caseSensitive, setCaseSensitive] = useState(false);

const [wholeWord, setWholeWord] = useState(false);

const [results, setResults] = useState<SearchResult[]>([]);

const [currentResultIndex, setCurrentResultIndex] = useState(0);

const handleSearch = () => {

const searchResults = SearchEngine.search(segments, searchQuery, {

caseSensitive,

wholeWord,

});

setResults(searchResults);

setCurrentResultIndex(0);

};

const handleReplace = () => {

const { segments: updatedSegments, replacedCount } = SearchEngine.replace(

segments,

searchQuery,

replaceText,

{ caseSensitive, wholeWord, replaceAll: false }

);

setSegments(updatedSegments);

toast.success(`Replaced ${replacedCount} occurrence(s)`);

};

const handleReplaceAll = () => {

const { segments: updatedSegments, replacedCount } = SearchEngine.replace(

segments,

searchQuery,

replaceText,

{ caseSensitive, wholeWord, replaceAll: true }

);

setSegments(updatedSegments);

toast.success(`Replaced ${replacedCount} occurrence(s)`);

};

const handleNextResult = () => {

if (results.length > 0) {

const nextIndex = (currentResultIndex + 1) % results.length;

setCurrentResultIndex(nextIndex);

// Scroll to result (implementation needed)

}

};

const handlePreviousResult = () => {

if (results.length > 0) {

const prevIndex = (currentResultIndex - 1 + results.length) % results.length;

setCurrentResultIndex(prevIndex);

}

};

return (

<div className="search-panel p-4 bg-white border-b">

<div className="flex items-center gap-2 mb-2">

<input

type="text"

placeholder="Search..."

value={searchQuery}

onChange={(e) => setSearchQuery(e.target.value)}

onKeyDown={(e) => e.key === 'Enter' && handleSearch()}

className="flex-1 px-3 py-2 border rounded"

/>

<button onClick={handleSearch} className="btn btn-primary">

<MagnifyingGlassIcon className="w-5 h-5" />

</button>

</div>

<div className="flex items-center gap-2 mb-2">

<input

type="text"

placeholder="Replace with..."

value={replaceText}

onChange={(e) => setReplaceText(e.target.value)}

className="flex-1 px-3 py-2 border rounded"

/>

<button onClick={handleReplace} className="btn btn-secondary">

Replace

</button>

<button onClick={handleReplaceAll} className="btn btn-secondary">

Replace All

</button>

</div>

<div className="flex items-center gap-4 text-sm">

<label className="flex items-center gap-1">

<input

type="checkbox"

checked={caseSensitive}

onChange={(e) => setCaseSensitive(e.target.checked)}

/>

Case sensitive

</label>

<label className="flex items-center gap-1">

<input

type="checkbox"

checked={wholeWord}

onChange={(e) => setWholeWord(e.target.checked)}

/>

Whole word

</label>

</div>

{results.length > 0 && (

<div className="mt-2 text-sm text-gray-600">

{results.length} result(s) found

{' · '}

Result {currentResultIndex + 1} of {results.length}

</div>

)}

</div>

);

};

```

---

## Segment Operations

### Split Segment

```typescript

// frontend/src/lib/segmentOperations.ts

import { Segment, Word } from '@/types/transcript';

export class SegmentOperations {

/\*\*

\* Split a segment at a specific word index

\*/

static splitSegment(

segment: Segment,

splitAtWordIndex: number

): [Segment, Segment] {

if (splitAtWordIndex <= 0 || splitAtWordIndex >= segment.words.length) {

throw new Error('Invalid split position');

}

// Split words

const firstWords = segment.words.slice(0, splitAtWordIndex);

const secondWords = segment.words.slice(splitAtWordIndex);

// Create first segment

const firstSegment: Segment = {

...segment,

end\_time: firstWords[firstWords.length - 1].end\_time,

text\_content: firstWords.map((w) => w.word\_text).join(' '),

words: firstWords.map((w, i) => ({ ...w, word\_index: i })),

word\_count: firstWords.length,

};

// Create second segment (new ID will be assigned by backend)

const secondSegment: Segment = {

...segment,

id: segment.id + 1, // Temporary ID

segment\_index: segment.segment\_index + 1,

start\_time: secondWords[0].start\_time,

text\_content: secondWords.map((w) => w.word\_text).join(' '),

words: secondWords.map((w, i) => ({ ...w, word\_index: i })),

word\_count: secondWords.length,

};

return [firstSegment, secondSegment];

}

/\*\*

\* Merge two consecutive segments

\*/

static mergeSegments(segment1: Segment, segment2: Segment): Segment {

if (segment2.segment\_index !== segment1.segment\_index + 1) {

throw new Error('Segments must be consecutive');

}

// Merge words

const mergedWords = [

...segment1.words,

...segment2.words.map((w, i) => ({

...w,

word\_index: segment1.words.length + i,

})),

];

// Create merged segment

const mergedSegment: Segment = {

...segment1,

end\_time: segment2.end\_time,

text\_content: mergedWords.map((w) => w.word\_text).join(' '),

words: mergedWords,

word\_count: mergedWords.length,

avg\_confidence:

(segment1.avg\_confidence \* segment1.word\_count +

segment2.avg\_confidence \* segment2.word\_count) /

(segment1.word\_count + segment2.word\_count),

};

return mergedSegment;

}

}

```

---

## Performance Optimization

### Optimization Strategies

1. \*\*Virtualization\*\*: Only render visible segments (TanStack Virtual)

2. \*\*Memoization\*\*: Memo expensive components

3. \*\*Debouncing\*\*: Debounce autosave and search

4. \*\*Web Workers\*\*: Offload search to background thread (for very large transcripts)

5. \*\*Code Splitting\*\*: Lazy load editor components

### Performance Monitoring

```typescript

// frontend/src/hooks/usePerformanceMonitor.ts

import { useEffect, useRef } from 'react';

export const usePerformanceMonitor = (componentName: string) => {

const renderCountRef = useRef(0);

const renderTimeRef = useRef<number>(0);

useEffect(() => {

renderCountRef.current++;

const startTime = performance.now();

return () => {

const endTime = performance.now();

const renderTime = endTime - startTime;

renderTimeRef.current = renderTime;

if (renderTime > 16) { // Slower than 60fps

console.warn(

`[Performance] ${componentName} render took ${renderTime.toFixed(2)}ms ` +

`(render #${renderCountRef.current})`

);

}

};

});

};

```

---

## Accessibility

### Keyboard Shortcuts

```typescript

// frontend/src/hooks/useEditorShortcuts.ts

import { useEffect } from 'react';

import { useEditorStore } from '@/store/editorStore';

import { useAudioStore } from '@/store/audioStore';

export const useEditorShortcuts = () => {

const { undo, redo, canUndo, canRedo } = useEditorStore();

const { togglePlayPause, seekBy } = useAudioStore();

useEffect(() => {

const handleKeyDown = (e: KeyboardEvent) => {

// Ctrl/Cmd + Z: Undo

if ((e.ctrlKey || e.metaKey) && e.key === 'z' && !e.shiftKey) {

if (canUndo()) {

e.preventDefault();

undo();

}

}

// Ctrl/Cmd + Shift + Z or Ctrl/Cmd + Y: Redo

if (

((e.ctrlKey || e.metaKey) && e.key === 'z' && e.shiftKey) ||

((e.ctrlKey || e.metaKey) && e.key === 'y')

) {

if (canRedo()) {

e.preventDefault();

redo();

}

}

// Spacebar: Toggle play/pause (when not editing)

if (e.key === ' ' && !(e.target as HTMLElement).isContentEditable) {

e.preventDefault();

togglePlayPause();

}

// Arrow Left: Rewind 5 seconds

if (e.key === 'ArrowLeft' && !e.ctrlKey) {

e.preventDefault();

seekBy(-5);

}

// Arrow Right: Forward 5 seconds

if (e.key === 'ArrowRight' && !e.ctrlKey) {

e.preventDefault();

seekBy(5);

}

// Ctrl/Cmd + F: Open search

if ((e.ctrlKey || e.metaKey) && e.key === 'f') {

e.preventDefault();

// Open search panel

}

};

window.addEventListener('keydown', handleKeyDown);

return () => window.removeEventListener('keydown', handleKeyDown);

}, [undo, redo, canUndo, canRedo, togglePlayPause, seekBy]);

};

```

### ARIA Labels

```typescript

// Ensure all interactive elements have proper ARIA labels

<button

aria-label="Undo last edit"

disabled={!canUndo()}

onClick={undo}

>

<UndoIcon />

</button>

<div

role="textbox"

aria-multiline="true"

aria-label="Transcript editor"

tabIndex={0}

>

{/\* Editor content \*/}

</div>

```

---

## Related Documents

- \*\*[06\_FRONTEND\_ARCHITECTURE.md](06\_FRONTEND\_ARCHITECTURE.md)\*\*: Frontend component structure

- \*\*[08\_AUDIO\_ENGINE\_DESIGN.md](08\_AUDIO\_ENGINE\_DESIGN.md)\*\*: Audio synchronization

- \*\*[12\_UI\_UX\_GUIDELINES.md](12\_UI\_UX\_GUIDELINES.md)\*\*: Design patterns

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: TypeScript standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Editor testing

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*UX Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial editor engine design |

---

\*\*End of Document 10: Editor Engine\*\*

# Document 11 of 20: Export Engine

---

# 11\_EXPORT\_ENGINE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Backend Engineering Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Backend Lead, Product Lead, Engineering Lead |

---

## Table of Contents

1. [Export Engine Overview](#export-engine-overview)

2. [Architecture](#architecture)

3. [DOCX Export Implementation](#docx-export-implementation)

4. [Unicode Strategy](#unicode-strategy)

5. [Font Handling](#font-handling)

6. [Export Options](#export-options)

7. [Plugin Architecture](#plugin-architecture)

8. [Performance Optimization](#performance-optimization)

9. [Error Handling](#error-handling)

10. [Testing Strategy](#testing-strategy)

---

## Export Engine Overview

### Purpose

The Export Engine is responsible for converting transcripts into various document formats with full Unicode support, focusing on \*\*DOCX\*\* (Microsoft Word format) as the primary export target.

### Key Responsibilities

1. \*\*DOCX Generation\*\*: Create properly formatted Word documents

2. \*\*Unicode Preservation\*\*: Handle all scripts (Devanagari, Arabic, Chinese, etc.)

3. \*\*Font Embedding\*\*: Embed fonts for non-Latin scripts

4. \*\*Timestamp Inclusion\*\*: Optionally include word/segment timestamps

5. \*\*Formatting\*\*: Apply proper paragraph styles, headings, metadata

6. \*\*Plugin System\*\*: Extensible architecture for future formats (SRT, JSON, TXT)

### Requirements

- \*\*Format Support\*\*: DOCX (v1.0), TXT, SRT, JSON (future)

- \*\*Unicode\*\*: Full UTF-8 support, proper normalization

- \*\*File Size\*\*: Efficient generation, minimal overhead

- \*\*Compatibility\*\*: Output compatible with MS Word, LibreOffice, Google Docs

- \*\*Performance\*\*: Export 10,000-word transcript in <5 seconds

---

## Architecture

### Component Diagram

```mermaid

graph TB

subgraph "API Layer"

ExportEndpoint[POST /api/export]

end

subgraph "Service Layer"

ExportService[Export Service]

ExportOrchestrator[Export Orchestrator]

end

subgraph "Engine Layer"

DOCXEngine[DOCX Engine]

TXTEngine[TXT Engine - Future]

SRTEngine[SRT Engine - Future]

JSONEngine[JSON Engine - Future]

end

subgraph "Utilities"

FontManager[Font Manager]

UnicodeNormalizer[Unicode Normalizer]

StyleFormatter[Style Formatter]

end

subgraph "External Libraries"

PythonDOCX[python-docx]

end

subgraph "Storage"

Database[(SQLite - Transcripts)]

ExportFiles[(Export Files)]

end

ExportEndpoint --> ExportService

ExportService --> ExportOrchestrator

ExportOrchestrator --> DOCXEngine

ExportOrchestrator --> TXTEngine

ExportOrchestrator --> SRTEngine

ExportOrchestrator --> JSONEngine

DOCXEngine --> PythonDOCX

DOCXEngine --> FontManager

DOCXEngine --> UnicodeNormalizer

DOCXEngine --> StyleFormatter

ExportService --> Database

ExportService --> ExportFiles

style DOCXEngine fill:#FFE6CC,stroke:#333,stroke-width:2px

style PythonDOCX fill:#E6CCE6,stroke:#333,stroke-width:2px

```

---

### Technology Stack

| Component | Technology | Purpose |

|-----------|-----------|---------|

| \*\*DOCX Library\*\* | `python-docx` | Microsoft Word document generation |

| \*\*Font Management\*\* | `fontTools` | Font subsetting and embedding |

| \*\*Unicode\*\* | Python `unicodedata` | Unicode normalization |

| \*\*XML\*\* | `lxml` | Direct OOXML manipulation (if needed) |

| \*\*Future: SRT\*\* | Custom implementation | Subtitle format |

| \*\*Future: JSON\*\* | Python `json` | Structured export |

---

## DOCX Export Implementation

### DOCX Engine

```python

# backend/engines/export\_engine.py

from pathlib import Path

from typing import Dict, Any, List, Optional, BinaryIO

from io import BytesIO

import logging

from docx import Document

from docx.shared import Pt, Inches, RGBColor

from docx.enum.text import WD\_ALIGN\_PARAGRAPH

from docx.oxml.ns import qn

from docx.oxml import OxmlElement

from utils.exceptions import ExportError

from config import settings

logger = logging.getLogger(\_\_name\_\_)

class DOCXEngine:

"""

DOCX export engine using python-docx.

Handles:

- Document structure creation

- Unicode text insertion

- Font management

- Style application

- Metadata insertion

Example:

engine = DOCXEngine()

docx\_bytes = engine.generate(

segments=transcript\_segments,

options={

"include\_timestamps": True,

"font\_family": "Arial",

"font\_size": 12

}

)

"""

DEFAULT\_OPTIONS = {

"include\_timestamps": False,

"timestamp\_format": "MM:SS", # HH:MM:SS, MM:SS, seconds

"font\_family": "Arial",

"font\_size": 12,

"line\_spacing": 1.15,

"include\_metadata": True,

"include\_title": True,

"title": "Transcript",

"include\_confidence": False,

"confidence\_threshold": 0.7,

"embed\_fonts": False,

"page\_margins": {

"top": 1.0,

"bottom": 1.0,

"left": 1.0,

"right": 1.0

}

}

def \_\_init\_\_(self):

self.document: Optional[Document] = None

def generate(

self,

segments: List[Dict[str, Any]],

project\_metadata: Dict[str, Any],

options: Optional[Dict[str, Any]] = None

) -> bytes:

"""

Generate DOCX document from transcript segments.

Args:

segments: List of segment dictionaries with words

project\_metadata: Project information (name, language, etc.)

options: Export options (fonts, timestamps, etc.)

Returns:

DOCX file as bytes

Raises:

ExportError: If document generation fails

"""

# Merge options with defaults

opts = {\*\*self.DEFAULT\_OPTIONS, \*\*(options or {})}

logger.info(f"Generating DOCX export with {len(segments)} segments")

try:

# Create document

self.document = Document()

# Set document properties

self.\_set\_document\_properties(project\_metadata)

# Set page margins

self.\_set\_page\_margins(opts["page\_margins"])

# Add title

if opts["include\_title"]:

self.\_add\_title(opts["title"] or project\_metadata.get("name", "Transcript"))

# Add metadata section

if opts["include\_metadata"]:

self.\_add\_metadata\_section(project\_metadata)

# Add segments

for segment in segments:

self.\_add\_segment(segment, opts)

# Save to bytes

buffer = BytesIO()

self.document.save(buffer)

buffer.seek(0)

docx\_bytes = buffer.read()

logger.info(f"DOCX generated: {len(docx\_bytes)} bytes")

return docx\_bytes

except Exception as e:

logger.error(f"DOCX generation failed: {e}", exc\_info=True)

raise ExportError(f"Failed to generate DOCX: {e}")

def \_set\_document\_properties(self, metadata: Dict[str, Any]):

"""Set document metadata (properties)"""

core\_properties = self.document.core\_properties

core\_properties.title = metadata.get("name", "Transcript")

core\_properties.author = "Transcription Suite"

core\_properties.subject = "Audio Transcription"

core\_properties.comments = (

f"Transcribed using Whisper model: {metadata.get('model\_used', 'unknown')}\n"

f"Language: {metadata.get('language', 'unknown')}"

)

core\_properties.category = "Transcription"

def \_set\_page\_margins(self, margins: Dict[str, float]):

"""Set page margins in inches"""

sections = self.document.sections

for section in sections:

section.top\_margin = Inches(margins.get("top", 1.0))

section.bottom\_margin = Inches(margins.get("bottom", 1.0))

section.left\_margin = Inches(margins.get("left", 1.0))

section.right\_margin = Inches(margins.get("right", 1.0))

def \_add\_title(self, title: str):

"""Add document title"""

heading = self.document.add\_heading(title, level=1)

heading.alignment = WD\_ALIGN\_PARAGRAPH.CENTER

# Style title

for run in heading.runs:

run.font.size = Pt(24)

run.font.bold = True

run.font.color.rgb = RGBColor(0, 0, 0)

def \_add\_metadata\_section(self, metadata: Dict[str, Any]):

"""Add metadata section with project information"""

self.document.add\_paragraph() # Spacing

# Metadata table

table = self.document.add\_table(rows=0, cols=2)

table.style = 'Light Grid Accent 1'

# Add rows

metadata\_items = [

("Project", metadata.get("name", "N/A")),

("Duration", self.\_format\_duration(metadata.get("duration", 0))),

("Language", metadata.get("language", "N/A")),

("Model Used", metadata.get("model\_used", "N/A")),

("Transcribed", metadata.get("transcribed\_at", "N/A")),

("Total Words", str(metadata.get("total\_words", 0))),

("Total Segments", str(metadata.get("total\_segments", 0))),

]

for label, value in metadata\_items:

row = table.add\_row()

row.cells[0].text = label

row.cells[1].text = str(value)

# Style cells

for cell in row.cells:

for paragraph in cell.paragraphs:

for run in paragraph.runs:

run.font.size = Pt(10)

self.document.add\_paragraph() # Spacing

# Add horizontal rule

self.document.add\_paragraph("\_" \* 80)

self.document.add\_paragraph()

def \_add\_segment(self, segment: Dict[str, Any], options: Dict[str, Any]):

"""Add a transcript segment to the document"""

paragraph = self.document.add\_paragraph()

# Add timestamp if enabled

if options["include\_timestamps"]:

timestamp\_text = self.\_format\_timestamp(

segment["start\_time"],

options["timestamp\_format"]

)

timestamp\_run = paragraph.add\_run(f"[{timestamp\_text}] ")

timestamp\_run.font.size = Pt(options["font\_size"] - 2)

timestamp\_run.font.color.rgb = RGBColor(128, 128, 128)

timestamp\_run.font.italic = True

# Add words

for word in segment.get("words", []):

word\_text = word["word"]

word\_run = paragraph.add\_run(word\_text + " ")

# Apply font

word\_run.font.name = options["font\_family"]

word\_run.font.size = Pt(options["font\_size"])

# Highlight low confidence words

if options["include\_confidence"] and word["confidence"] < options["confidence\_threshold"]:

word\_run.font.highlight\_color = 7 # Yellow

# Mark manually edited words

if word.get("manually\_edited"):

word\_run.font.color.rgb = RGBColor(0, 128, 0) # Green

# Set paragraph formatting

paragraph\_format = paragraph.paragraph\_format

paragraph\_format.line\_spacing = options["line\_spacing"]

paragraph\_format.space\_after = Pt(6)

def \_format\_timestamp(self, seconds: float, format\_type: str) -> str:

"""Format timestamp in various formats"""

hours = int(seconds // 3600)

minutes = int((seconds % 3600) // 60)

secs = int(seconds % 60)

if format\_type == "HH:MM:SS":

return f"{hours:02d}:{minutes:02d}:{secs:02d}"

elif format\_type == "MM:SS":

total\_minutes = int(seconds // 60)

return f"{total\_minutes:02d}:{secs:02d}"

elif format\_type == "seconds":

return f"{seconds:.1f}s"

else:

return f"{minutes:02d}:{secs:02d}"

def \_format\_duration(self, seconds: float) -> str:

"""Format duration as human-readable string"""

hours = int(seconds // 3600)

minutes = int((seconds % 3600) // 60)

secs = int(seconds % 60)

if hours > 0:

return f"{hours}h {minutes}m {secs}s"

elif minutes > 0:

return f"{minutes}m {secs}s"

else:

return f"{secs}s"

```

---

## Unicode Strategy

### Unicode Normalization

```python

# backend/utils/unicode\_utils.py

import unicodedata

from typing import str

class UnicodeNormalizer:

"""

Unicode text normalization utilities.

Ensures consistent representation of Unicode characters

across different platforms and applications.

"""

@staticmethod

def normalize(text: str, form: str = "NFC") -> str:

"""

Normalize Unicode text.

Args:

text: Input text

form: Normalization form (NFC, NFD, NFKC, NFKD)

- NFC: Canonical composition (recommended for most use cases)

- NFD: Canonical decomposition

- NFKC: Compatibility composition

- NFKD: Compatibility decomposition

Returns:

Normalized text

"""

return unicodedata.normalize(form, text)

@staticmethod

def is\_rtl(text: str) -> bool:

"""

Detect if text contains right-to-left characters.

Useful for Arabic, Hebrew, etc.

"""

rtl\_categories = {'R', 'AL'} # Right-to-Left, Arabic Letter

for char in text:

if unicodedata.bidirectional(char) in rtl\_categories:

return True

return False

@staticmethod

def get\_script(text: str) -> str:

"""

Detect the primary script of text.

Returns script name (e.g., 'Latin', 'Devanagari', 'Han')

"""

if not text:

return "Unknown"

# Count characters per script

script\_counts = {}

for char in text:

if char.isspace():

continue

script = unicodedata.name(char, "UNKNOWN").split()[0]

script\_counts[script] = script\_counts.get(script, 0) + 1

if not script\_counts:

return "Unknown"

# Return most common script

return max(script\_counts, key=script\_counts.get)

@staticmethod

def remove\_control\_characters(text: str) -> str:

"""Remove Unicode control characters"""

return ''.join(

char for char in text

if unicodedata.category(char)[0] != 'C' or char in '\n\r\t'

)

```

---

### Script-Specific Handling

```python

# backend/engines/export\_engine.py (continued)

class DOCXEngine:

# ... (previous methods)

SCRIPT\_FONTS = {

"Devanagari": "Noto Sans Devanagari",

"Arabic": "Noto Sans Arabic",

"Hebrew": "Noto Sans Hebrew",

"Thai": "Noto Sans Thai",

"Chinese": "Noto Sans SC", # Simplified Chinese

"Japanese": "Noto Sans JP",

"Korean": "Noto Sans KR",

"Latin": "Arial",

}

def \_detect\_and\_apply\_font(self, text: str, run):

"""

Detect text script and apply appropriate font.

This ensures proper rendering of non-Latin scripts.

"""

from utils.unicode\_utils import UnicodeNormalizer

script = UnicodeNormalizer.get\_script(text)

font\_name = self.SCRIPT\_FONTS.get(script, "Arial")

# Apply font

run.font.name = font\_name

# For complex scripts, also set the font for East Asian text

if script in ["Chinese", "Japanese", "Korean"]:

run.\_element.rPr.rFonts.set(qn('w:eastAsia'), font\_name)

```

---

## Font Handling

### Font Subsetting and Embedding

```python

# backend/utils/font\_manager.py

from pathlib import Path

from typing import List, Optional

import logging

from fontTools import subset

from fontTools.ttLib import TTFont

logger = logging.getLogger(\_\_name\_\_)

class FontManager:

"""

Font management utilities.

Handles:

- Font subsetting (extract only used characters)

- Font embedding in DOCX

- Font file management

"""

def \_\_init\_\_(self, fonts\_dir: Path):

self.fonts\_dir = Path(fonts\_dir)

self.fonts\_dir.mkdir(parents=True, exist\_ok=True)

def subset\_font(

self,

font\_path: Path,

text: str,

output\_path: Optional[Path] = None

) -> Path:

"""

Create a subset of a font containing only characters used in text.

This dramatically reduces font file size for embedding.

Args:

font\_path: Path to original font file (TTF/OTF)

text: Text to extract characters from

output\_path: Output path for subset font

Returns:

Path to subset font file

"""

if output\_path is None:

output\_path = self.fonts\_dir / f"subset\_{font\_path.name}"

# Extract unique characters

chars = set(text)

# Load font

font = TTFont(str(font\_path))

# Create subsetter

subsetter = subset.Subsetter()

# Add characters

subsetter.populate(text=text)

# Subset font

subsetter.subset(font)

# Save subset font

font.save(str(output\_path))

original\_size = font\_path.stat().st\_size

subset\_size = output\_path.stat().st\_size

logger.info(

f"Font subset created: {font\_path.name} "

f"({original\_size / 1024:.1f}KB → {subset\_size / 1024:.1f}KB, "

f"{(1 - subset\_size / original\_size) \* 100:.1f}% reduction)"

)

return output\_path

def embed\_font\_in\_docx(self, docx\_path: Path, font\_path: Path):

"""

Embed a font file in a DOCX document.

Note: Direct font embedding in DOCX is complex and requires

manipulating the OOXML structure. For v1.0, we recommend

installing fonts on the system instead.

This is a placeholder for future implementation.

"""

# Future implementation using lxml to modify DOCX's internal XML

logger.warning("Font embedding not yet implemented")

pass

```

---

## Export Options

### Export Options Schema

```python

# backend/api/v1/schemas/export.py

from pydantic import BaseModel, Field

from typing import Optional, Dict, Any, Literal

class ExportOptions(BaseModel):

"""Export configuration options"""

# Timestamp options

include\_timestamps: bool = Field(False, description="Include timestamps in export")

timestamp\_format: Literal["HH:MM:SS", "MM:SS", "seconds"] = Field(

"MM:SS",

description="Timestamp format"

)

# Font options

font\_family: str = Field("Arial", description="Font family name")

font\_size: int = Field(12, ge=8, le=32, description="Font size in points")

line\_spacing: float = Field(1.15, ge=1.0, le=3.0, description="Line spacing")

# Content options

include\_title: bool = Field(True, description="Include document title")

title: Optional[str] = Field(None, description="Custom title (default: project name)")

include\_metadata: bool = Field(True, description="Include metadata section")

# Confidence options

include\_confidence: bool = Field(False, description="Highlight low-confidence words")

confidence\_threshold: float = Field(0.7, ge=0.0, le=1.0, description="Confidence threshold")

# Font embedding (future)

embed\_fonts: bool = Field(False, description="Embed fonts in document")

# Page margins (inches)

page\_margins: Dict[str, float] = Field(

default\_factory=lambda: {"top": 1.0, "bottom": 1.0, "left": 1.0, "right": 1.0},

description="Page margins in inches"

)

class ExportRequest(BaseModel):

"""Export request model"""

project\_id: int = Field(..., description="Project to export")

format: Literal["docx", "txt", "srt", "json"] = Field("docx", description="Export format")

options: Optional[ExportOptions] = Field(None, description="Export options")

class ExportResponse(BaseModel):

"""Export response model"""

export\_id: int

project\_id: int

format: str

file\_path: str

file\_size\_bytes: int

word\_count: int

exported\_at: str

```

---

### Export Service

```python

# backend/services/export\_service.py

from pathlib import Path

from typing import Dict, Any, Optional

import logging

from datetime import datetime

from repositories.transcript\_repository import TranscriptRepository

from repositories.export\_repository import ExportRepository

from engines.export\_engine import DOCXEngine

from models.export import Export

from utils.exceptions import ExportError, ResourceNotFoundError

from config import settings

logger = logging.getLogger(\_\_name\_\_)

class ExportService:

"""

Service for managing transcript exports.

Orchestrates:

- Export format selection

- Engine invocation

- File storage

- Export history tracking

"""

def \_\_init\_\_(

self,

transcript\_repo: TranscriptRepository,

export\_repo: ExportRepository,

docx\_engine: DOCXEngine

):

self.transcript\_repo = transcript\_repo

self.export\_repo = export\_repo

self.docx\_engine = docx\_engine

self.export\_dir = settings.DATA\_DIR / "exports"

self.export\_dir.mkdir(parents=True, exist\_ok=True)

async def export\_transcript(

self,

project\_id: int,

export\_format: str,

options: Optional[Dict[str, Any]] = None

) -> Export:

"""

Export a transcript to specified format.

Args:

project\_id: Project to export

export\_format: Format (docx, txt, srt, json)

options: Export options

Returns:

Export record with file path

Raises:

ResourceNotFoundError: If transcript doesn't exist

ExportError: If export fails

"""

# Get transcript with all segments and words

transcript = await self.transcript\_repo.get\_by\_project\_id(

project\_id,

include\_segments=True,

include\_words=True

)

if not transcript:

raise ResourceNotFoundError(f"No transcript found for project {project\_id}")

logger.info(f"Exporting project {project\_id} to {export\_format}")

# Generate export based on format

if export\_format == "docx":

export\_bytes, file\_extension = await self.\_export\_docx(transcript, options)

elif export\_format == "txt":

export\_bytes, file\_extension = await self.\_export\_txt(transcript, options)

elif export\_format == "srt":

export\_bytes, file\_extension = await self.\_export\_srt(transcript, options)

elif export\_format == "json":

export\_bytes, file\_extension = await self.\_export\_json(transcript, options)

else:

raise ExportError(f"Unsupported export format: {export\_format}")

# Generate file path

timestamp = datetime.now().strftime("%Y%m%d\_%H%M%S")

filename = f"transcript\_{project\_id}\_{timestamp}.{file\_extension}"

file\_path = self.export\_dir / filename

# Write file

with open(file\_path, 'wb') as f:

f.write(export\_bytes)

file\_size = len(export\_bytes)

logger.info(f"Export saved: {file\_path} ({file\_size / 1024:.1f}KB)")

# Create export record

export\_record = Export(

project\_id=project\_id,

export\_format=export\_format,

file\_path=str(file\_path),

export\_options=options,

file\_size\_bytes=file\_size,

word\_count=transcript.total\_words,

include\_timestamps=options.get("include\_timestamps", False) if options else False

)

export\_record = await self.export\_repo.create(export\_record)

return export\_record

async def \_export\_docx(

self,

transcript: Any,

options: Optional[Dict[str, Any]]

) -> tuple[bytes, str]:

"""Export to DOCX format"""

# Prepare segments data

segments\_data = []

for segment in transcript.segments:

segments\_data.append({

"id": segment.id,

"start\_time": segment.start\_time,

"end\_time": segment.end\_time,

"text": segment.text\_content,

"words": [

{

"word": word.word\_text,

"start": word.start\_time,

"end": word.end\_time,

"confidence": word.confidence,

"manually\_edited": word.manually\_edited

}

for word in segment.words

]

})

# Prepare metadata

project\_metadata = {

"name": transcript.project.name,

"duration": transcript.total\_duration,

"language": transcript.language\_detected,

"model\_used": transcript.project.model\_used,

"transcribed\_at": transcript.transcribed\_at.isoformat(),

"total\_words": transcript.total\_words,

"total\_segments": transcript.total\_segments,

}

# Generate DOCX

docx\_bytes = self.docx\_engine.generate(

segments=segments\_data,

project\_metadata=project\_metadata,

options=options

)

return docx\_bytes, "docx"

async def \_export\_txt(

self,

transcript: Any,

options: Optional[Dict[str, Any]]

) -> tuple[bytes, str]:

"""Export to plain text format"""

lines = []

# Add header if metadata enabled

if options and options.get("include\_metadata", True):

lines.append(f"Transcript: {transcript.project.name}")

lines.append(f"Language: {transcript.language\_detected}")

lines.append(f"Duration: {transcript.total\_duration:.1f}s")

lines.append("=" \* 80)

lines.append("")

# Add segments

for segment in transcript.segments:

if options and options.get("include\_timestamps", False):

timestamp = self.\_format\_timestamp(segment.start\_time, "MM:SS")

lines.append(f"[{timestamp}] {segment.text\_content}")

else:

lines.append(segment.text\_content)

lines.append("")

text = "\n".join(lines)

return text.encode("utf-8"), "txt"

async def \_export\_srt(

self,

transcript: Any,

options: Optional[Dict[str, Any]]

) -> tuple[bytes, str]:

"""Export to SRT subtitle format"""

lines = []

for i, segment in enumerate(transcript.segments, 1):

# Subtitle index

lines.append(str(i))

# Timestamps (SRT format: HH:MM:SS,mmm)

start\_time = self.\_format\_srt\_timestamp(segment.start\_time)

end\_time = self.\_format\_srt\_timestamp(segment.end\_time)

lines.append(f"{start\_time} --> {end\_time}")

# Text

lines.append(segment.text\_content)

# Blank line

lines.append("")

srt\_text = "\n".join(lines)

return srt\_text.encode("utf-8"), "srt"

async def \_export\_json(

self,

transcript: Any,

options: Optional[Dict[str, Any]]

) -> tuple[bytes, str]:

"""Export to JSON format"""

import json

# Build JSON structure

data = {

"project": {

"id": transcript.project.id,

"name": transcript.project.name,

"duration": transcript.total\_duration,

"language": transcript.language\_detected,

},

"segments": [

{

"id": segment.id,

"index": segment.segment\_index,

"start\_time": segment.start\_time,

"end\_time": segment.end\_time,

"text": segment.text\_content,

"words": [

{

"index": word.word\_index,

"text": word.word\_text,

"start\_time": word.start\_time,

"end\_time": word.end\_time,

"confidence": word.confidence,

"manually\_edited": word.manually\_edited

}

for word in segment.words

]

}

for segment in transcript.segments

]

}

json\_text = json.dumps(data, indent=2, ensure\_ascii=False)

return json\_text.encode("utf-8"), "json"

def \_format\_timestamp(self, seconds: float, format\_type: str) -> str:

"""Format timestamp"""

minutes = int(seconds // 60)

secs = int(seconds % 60)

return f"{minutes:02d}:{secs:02d}"

def \_format\_srt\_timestamp(self, seconds: float) -> str:

"""Format timestamp for SRT format (HH:MM:SS,mmm)"""

hours = int(seconds // 3600)

minutes = int((seconds % 3600) // 60)

secs = int(seconds % 60)

millis = int((seconds % 1) \* 1000)

return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

```

---

## Plugin Architecture

### Export Plugin Interface

```python

# backend/plugins/export\_plugin.py

from abc import ABC, abstractmethod

from typing import Dict, Any, List

class ExportPlugin(ABC):

"""

Abstract base class for export plugins.

Implement this interface to add new export formats.

"""

@abstractmethod

def get\_name(self) -> str:

"""Return plugin name (e.g., 'PDF Export')"""

pass

@abstractmethod

def get\_format\_id(self) -> str:

"""Return format identifier (e.g., 'pdf')"""

pass

@abstractmethod

def get\_file\_extension(self) -> str:

"""Return file extension (e.g., 'pdf')"""

pass

@abstractmethod

def export(

self,

segments: List[Dict[str, Any]],

metadata: Dict[str, Any],

options: Dict[str, Any]

) -> bytes:

"""

Generate export file.

Args:

segments: Transcript segments with words

metadata: Project metadata

options: Export options

Returns:

File content as bytes

"""

pass

def validate\_options(self, options: Dict[str, Any]) -> bool:

"""

Validate export options (optional override).

Returns:

True if valid, False otherwise

"""

return True

```

---

### Example: PDF Plugin (Future)

```python

# backend/plugins/pdf\_export\_plugin.py

from typing import Dict, Any, List

from plugins.export\_plugin import ExportPlugin

class PDFExportPlugin(ExportPlugin):

"""

PDF export plugin (future implementation).

Would use libraries like ReportLab or WeasyPrint

to generate PDF documents.

"""

def get\_name(self) -> str:

return "PDF Export"

def get\_format\_id(self) -> str:

return "pdf"

def get\_file\_extension(self) -> str:

return "pdf"

def export(

self,

segments: List[Dict[str, Any]],

metadata: Dict[str, Any],

options: Dict[str, Any]

) -> bytes:

# Implementation would use ReportLab or similar

raise NotImplementedError("PDF export coming in v1.1")

```

---

## Performance Optimization

### Streaming Large Exports

```python

# For very large transcripts, stream generation

async def stream\_export(

self,

transcript: Any,

export\_format: str,

options: Dict[str, Any]

):

"""

Stream export generation for large transcripts.

Yields chunks of export data to avoid loading

entire document in memory.

"""

if export\_format == "txt":

# Stream text chunks

for segment in transcript.segments:

yield segment.text\_content.encode("utf-8")

yield b"\n\n"

else:

# For DOCX, generate in memory (simpler with python-docx)

full\_export = await self.\_export\_docx(transcript, options)

yield full\_export[0]

```

---

### Caching Export Templates

```python

# Cache DOCX templates to speed up generation

from functools import lru\_cache

@lru\_cache(maxsize=10)

def get\_docx\_template(template\_name: str) -> Document:

"""

Load and cache DOCX templates.

Templates can include pre-configured styles,

headers, footers, etc.

"""

template\_path = Path("templates") / f"{template\_name}.docx"

if template\_path.exists():

return Document(str(template\_path))

return Document()

```

---

## Error Handling

### Export-Specific Errors

```python

# backend/utils/exceptions.py (export-specific)

class ExportError(ApplicationError):

"""Base export error"""

pass

class UnsupportedFormatError(ExportError):

"""Export format not supported"""

def \_\_init\_\_(self, format: str):

super().\_\_init\_\_(

f"Export format '{format}' is not supported",

"UNSUPPORTED\_FORMAT",

{"format": format}

)

class ExportGenerationError(ExportError):

"""Export generation failed"""

def \_\_init\_\_(self, format: str, reason: str):

super().\_\_init\_\_(

f"Failed to generate {format.upper()} export: {reason}",

"EXPORT\_GENERATION\_ERROR",

{"format": format, "reason": reason}

)

class FontNotFoundError(ExportError):

"""Required font not found"""

def \_\_init\_\_(self, font\_name: str):

super().\_\_init\_\_(

f"Font '{font\_name}' not found",

"FONT\_NOT\_FOUND",

{"font\_name": font\_name}

)

```

---

## Testing Strategy

### Unit Tests

```python

# backend/tests/unit/test\_engines/test\_export\_engine.py

import pytest

from pathlib import Path

from engines.export\_engine import DOCXEngine

from docx import Document

@pytest.fixture

def docx\_engine():

return DOCXEngine()

@pytest.fixture

def sample\_segments():

return [

{

"id": 1,

"start\_time": 0.0,

"end\_time": 5.0,

"text": "This is a test segment.",

"words": [

{"word": "This", "start": 0.0, "end": 0.3, "confidence": 0.95, "manually\_edited": False},

{"word": "is", "start": 0.3, "end": 0.5, "confidence": 0.98, "manually\_edited": False},

{"word": "a", "start": 0.5, "end": 0.6, "confidence": 0.99, "manually\_edited": False},

{"word": "test", "start": 0.6, "end": 1.0, "confidence": 0.92, "manually\_edited": False},

{"word": "segment", "start": 1.0, "end": 1.5, "confidence": 0.88, "manually\_edited": False},

]

}

]

@pytest.fixture

def sample\_metadata():

return {

"name": "Test Project",

"duration": 60.0,

"language": "en",

"model\_used": "medium",

"total\_words": 100,

"total\_segments": 10,

}

def test\_docx\_generation(docx\_engine, sample\_segments, sample\_metadata):

"""Test basic DOCX generation"""

docx\_bytes = docx\_engine.generate(

segments=sample\_segments,

project\_metadata=sample\_metadata

)

assert isinstance(docx\_bytes, bytes)

assert len(docx\_bytes) > 0

# Verify it's a valid DOCX

from io import BytesIO

doc = Document(BytesIO(docx\_bytes))

assert len(doc.paragraphs) > 0

def test\_docx\_with\_timestamps(docx\_engine, sample\_segments, sample\_metadata):

"""Test DOCX generation with timestamps"""

docx\_bytes = docx\_engine.generate(

segments=sample\_segments,

project\_metadata=sample\_metadata,

options={"include\_timestamps": True}

)

doc = Document(BytesIO(docx\_bytes))

# Check that timestamps are present in text

text = "\n".join([p.text for p in doc.paragraphs])

assert "[" in text and "]" in text

def test\_unicode\_handling(docx\_engine, sample\_metadata):

"""Test Unicode text handling"""

unicode\_segments = [

{

"id": 1,

"start\_time": 0.0,

"end\_time": 5.0,

"text": "नमस्ते दुनिया", # Hindi

"words": [

{"word": "नमस्ते", "start": 0.0, "end": 1.0, "confidence": 0.9, "manually\_edited": False},

{"word": "दुनिया", "start": 1.0, "end": 2.0, "confidence": 0.9, "manually\_edited": False},

]

}

]

docx\_bytes = docx\_engine.generate(

segments=unicode\_segments,

project\_metadata=sample\_metadata

)

doc = Document(BytesIO(docx\_bytes))

text = "\n".join([p.text for p in doc.paragraphs])

assert "नमस्ते" in text

```

---

## Related Documents

- \*\*[04\_DATABASE\_DESIGN.md](04\_DATABASE\_DESIGN.md)\*\*: Export table schema

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Service layer integration

- \*\*[10\_EDITOR\_ENGINE.md](10\_EDITOR\_ENGINE.md)\*\*: Transcript data source

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: Python coding standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Testing approach

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Product Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial export engine design |

---

\*\*End of Document 11: Export Engine\*\*

# Document 12 of 20: UI/UX Guidelines

---

# 12\_UI\_UX\_GUIDELINES.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | UX/UI Design Team |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | UX Lead, Frontend Lead, Product Lead |

---

## Table of Contents

1. [Design Philosophy](#design-philosophy)

2. [Design System](#design-system)

3. [Typography](#typography)

4. [Color Palette](#color-palette)

5. [Spacing and Layout](#spacing-and-layout)

6. [Component Library](#component-library)

7. [Interaction Patterns](#interaction-patterns)

8. [Accessibility](#accessibility)

9. [Dark Mode](#dark-mode)

10. [Responsive Design](#responsive-design)

---

## Design Philosophy

### Core Principles

#### 1. \*\*Desktop-First, Native Feel\*\*

This is a \*\*desktop application\*\*, not a web app in disguise.

- Use native OS patterns (Windows 10/11 design language)

- Keyboard-first navigation

- Context menus (right-click)

- Drag-and-drop where appropriate

- Native file dialogs

- System notifications

\*\*Anti-patterns to avoid:\*\*

- ❌ Mobile-first responsive breakpoints

- ❌ Hamburger menus

- ❌ Touch-optimized (large tap targets)

- ❌ Web-style navigation (back buttons)

---

#### 2. \*\*Content Over Chrome\*\*

Maximize screen space for the transcript and audio waveform.

```

┌─────────────────────────────────────────────────┐

│ Minimal Header (Toolbar) │ ← 48px

├─────────────────────────────────────────────────┤

│ │

│ Audio Waveform (Visual Focus) │ ← 15% height

│ │

├─────────────────────────────────────────────────┤

│ │

│ │

│ Transcript Editor (Primary Content) │ ← 75% height

│ │

│ │

├─────────────────────────────────────────────────┤

│ Minimal Footer (Status Bar) │ ← 32px

└─────────────────────────────────────────────────┘

```

---

#### 3. \*\*Clarity and Readability\*\*

This is a \*\*professional tool\*\* for reading and editing text.

- Large, readable fonts (14-16px base)

- High contrast (WCAG AA minimum)

- Generous line spacing (1.5-1.6)

- Clear visual hierarchy

- Minimal visual noise

---

#### 4. \*\*Immediate Feedback\*\*

Users should always know what's happening.

- Loading states for all async operations

- Progress bars for long operations (transcription)

- Success/error notifications (toasts)

- Visual confirmation of actions (highlight, animation)

- Disabled states with tooltips explaining why

---

#### 5. \*\*Forgiving UX\*\*

Support exploratory workflows and mistakes.

- Undo/Redo for all editing actions

- Autosave (no "Are you sure you want to exit?")

- Confirmation dialogs only for destructive actions

- Search instead of memorization

- Inline help and tooltips

---

## Design System

### Design Tokens

Design tokens are the atomic values that define the visual language.

```typescript

// frontend/src/styles/tokens.ts

export const tokens = {

// Colors

colors: {

// Primary brand color

primary: {

50: '#EFF6FF',

100: '#DBEAFE',

200: '#BFDBFE',

300: '#93C5FD',

400: '#60A5FA',

500: '#3B82F6', // Main brand color

600: '#2563EB',

700: '#1D4ED8',

800: '#1E40AF',

900: '#1E3A8A',

},

// Neutral grays

gray: {

50: '#F9FAFB',

100: '#F3F4F6',

200: '#E5E7EB',

300: '#D1D5DB',

400: '#9CA3AF',

500: '#6B7280',

600: '#4B5563',

700: '#374151',

800: '#1F2937',

900: '#111827',

},

// Semantic colors

success: '#10B981',

warning: '#F59E0B',

error: '#EF4444',

info: '#3B82F6',

// Confidence indicators

highConfidence: '#10B981',

mediumConfidence: '#F59E0B',

lowConfidence: '#EF4444',

},

// Typography

fontSize: {

xs: '0.75rem', // 12px

sm: '0.875rem', // 14px

base: '1rem', // 16px

lg: '1.125rem', // 18px

xl: '1.25rem', // 20px

'2xl': '1.5rem', // 24px

'3xl': '1.875rem', // 30px

},

fontWeight: {

normal: 400,

medium: 500,

semibold: 600,

bold: 700,

},

lineHeight: {

tight: 1.25,

normal: 1.5,

relaxed: 1.75,

},

// Spacing (4px base)

spacing: {

0: '0',

1: '0.25rem', // 4px

2: '0.5rem', // 8px

3: '0.75rem', // 12px

4: '1rem', // 16px

5: '1.25rem', // 20px

6: '1.5rem', // 24px

8: '2rem', // 32px

10: '2.5rem', // 40px

12: '3rem', // 48px

16: '4rem', // 64px

},

// Border radius

borderRadius: {

none: '0',

sm: '0.125rem', // 2px

base: '0.25rem', // 4px

md: '0.375rem', // 6px

lg: '0.5rem', // 8px

xl: '0.75rem', // 12px

full: '9999px',

},

// Shadows

shadow: {

sm: '0 1px 2px 0 rgba(0, 0, 0, 0.05)',

base: '0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06)',

md: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',

lg: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',

xl: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)',

},

// Transitions

transition: {

fast: '150ms cubic-bezier(0.4, 0, 0.2, 1)',

base: '200ms cubic-bezier(0.4, 0, 0.2, 1)',

slow: '300ms cubic-bezier(0.4, 0, 0.2, 1)',

},

// Z-index layers

zIndex: {

base: 0,

dropdown: 1000,

modal: 2000,

popover: 3000,

tooltip: 4000,

notification: 5000,

},

};

```

---

## Typography

### Font Family

\*\*Primary Font:\*\* Inter (sans-serif)

```css

/\* frontend/src/styles/typography.css \*/

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {

--font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI',

'Roboto', 'Helvetica Neue', Arial, sans-serif;

--font-mono: 'JetBrains Mono', 'Fira Code', 'Courier New', monospace;

}

body {

font-family: var(--font-sans);

font-size: 16px;

line-height: 1.5;

-webkit-font-smoothing: antialiased;

-moz-osx-font-smoothing: grayscale;

}

```

\*\*Multilingual Fonts:\*\*

For non-Latin scripts, use Noto Sans family:

```css

/\* Devanagari (Hindi, Marathi, etc.) \*/

@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap');

/\* Arabic \*/

@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400;500;600;700&display=swap');

/\* Chinese Simplified \*/

@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700&display=swap');

.text-devanagari {

font-family: 'Noto Sans Devanagari', var(--font-sans);

}

.text-arabic {

font-family: 'Noto Sans Arabic', var(--font-sans);

direction: rtl;

}

.text-chinese {

font-family: 'Noto Sans SC', var(--font-sans);

}

```

---

### Typography Scale

```css

/\* Headings \*/

h1 {

font-size: 1.875rem; /\* 30px \*/

font-weight: 700;

line-height: 1.2;

letter-spacing: -0.02em;

}

h2 {

font-size: 1.5rem; /\* 24px \*/

font-weight: 600;

line-height: 1.3;

}

h3 {

font-size: 1.25rem; /\* 20px \*/

font-weight: 600;

line-height: 1.4;

}

h4 {

font-size: 1.125rem; /\* 18px \*/

font-weight: 600;

line-height: 1.5;

}

/\* Body text \*/

body, p {

font-size: 1rem; /\* 16px \*/

font-weight: 400;

line-height: 1.6;

}

/\* Small text \*/

small, .text-sm {

font-size: 0.875rem; /\* 14px \*/

line-height: 1.5;

}

/\* Extra small text \*/

.text-xs {

font-size: 0.75rem; /\* 12px \*/

line-height: 1.4;

}

/\* Large text \*/

.text-lg {

font-size: 1.125rem; /\* 18px \*/

line-height: 1.6;

}

```

---

### Editor-Specific Typography

```css

/\* Transcript editor \*/

.transcript-editor {

font-size: 16px;

line-height: 1.6;

letter-spacing: 0.01em;

}

/\* Word component (clickable) \*/

.word {

font-size: inherit;

line-height: inherit;

cursor: pointer;

padding: 2px 1px;

border-radius: 2px;

transition: background-color 150ms ease;

}

.word:hover {

background-color: rgba(59, 130, 246, 0.1);

}

.word.active {

background-color: rgba(59, 130, 246, 0.2);

font-weight: 600;

}

/\* Timestamp \*/

.timestamp {

font-family: var(--font-mono);

font-size: 0.75rem;

color: var(--color-gray-500);

font-weight: 500;

}

/\* Confidence indicator \*/

.confidence-low {

background-color: rgba(239, 68, 68, 0.1);

border-bottom: 2px solid #EF4444;

}

.confidence-medium {

background-color: rgba(245, 158, 11, 0.1);

border-bottom: 2px solid #F59E0B;

}

```

---

## Color Palette

### Light Mode (Default)

```css

:root {

/\* Background colors \*/

--color-bg-primary: #FFFFFF;

--color-bg-secondary: #F9FAFB;

--color-bg-tertiary: #F3F4F6;

/\* Surface colors \*/

--color-surface: #FFFFFF;

--color-surface-raised: #FFFFFF;

--color-surface-overlay: #FFFFFF;

/\* Text colors \*/

--color-text-primary: #111827;

--color-text-secondary: #6B7280;

--color-text-tertiary: #9CA3AF;

--color-text-disabled: #D1D5DB;

/\* Border colors \*/

--color-border: #E5E7EB;

--color-border-strong: #D1D5DB;

/\* Interactive colors \*/

--color-primary: #3B82F6;

--color-primary-hover: #2563EB;

--color-primary-active: #1D4ED8;

/\* Status colors \*/

--color-success: #10B981;

--color-warning: #F59E0B;

--color-error: #EF4444;

--color-info: #3B82F6;

/\* Transcript-specific \*/

--color-word-active: rgba(59, 130, 246, 0.2);

--color-word-hover: rgba(59, 130, 246, 0.1);

--color-word-edited: #059669;

--color-confidence-low: #EF4444;

--color-confidence-medium: #F59E0B;

--color-confidence-high: #10B981;

}

```

---

### Color Usage Guidelines

\*\*Do:\*\*

- ✅ Use primary color for CTAs and key actions

- ✅ Use semantic colors consistently (green = success, red = error)

- ✅ Maintain 4.5:1 contrast ratio for text (WCAG AA)

- ✅ Use subtle backgrounds for grouping (gray-50, gray-100)

\*\*Don't:\*\*

- ❌ Use color as the only indicator (add icons or text)

- ❌ Use more than 3-4 colors on a single screen

- ❌ Use bright, saturated colors for large areas

- ❌ Mix semantic meanings (e.g., red for success)

---

## Spacing and Layout

### Spacing System (4px Base Grid)

```css

/\* All spacing should be multiples of 4px \*/

.p-1 { padding: 4px; }

.p-2 { padding: 8px; }

.p-3 { padding: 12px; }

.p-4 { padding: 16px; }

.p-5 { padding: 20px; }

.p-6 { padding: 24px; }

.p-8 { padding: 32px; }

.p-10 { padding: 40px; }

.p-12 { padding: 48px; }

/\* Margins follow the same pattern \*/

```

---

### Layout Grid

```css

/\* Main application layout \*/

.app-layout {

display: grid;

grid-template-rows: auto 1fr auto;

height: 100vh;

}

.app-header {

height: 48px;

padding: 0 16px;

border-bottom: 1px solid var(--color-border);

}

.app-content {

display: grid;

grid-template-rows: minmax(120px, 15%) 1fr;

overflow: hidden;

}

.audio-section {

border-bottom: 1px solid var(--color-border);

padding: 16px;

}

.editor-section {

overflow: auto;

padding: 24px;

}

.app-footer {

height: 32px;

padding: 0 16px;

border-top: 1px solid var(--color-border);

display: flex;

align-items: center;

justify-content: space-between;

}

```

---

### Responsive Breakpoints

While this is a desktop app, support different window sizes:

```css

/\* Minimum supported window size \*/

.app-container {

min-width: 1024px;

min-height: 600px;

}

/\* Optimal window size \*/

@media (min-width: 1280px) {

/\* Wider layouts, more columns \*/

}

@media (min-width: 1920px) {

/\* Ultra-wide layouts \*/

}

```

---

## Component Library

### Button Component

```typescript

// frontend/src/components/Common/Button.tsx

import React from 'react';

import clsx from 'clsx';

import styles from './Button.module.css';

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {

variant?: 'primary' | 'secondary' | 'ghost' | 'danger';

size?: 'sm' | 'md' | 'lg';

isLoading?: boolean;

leftIcon?: React.ReactNode;

rightIcon?: React.ReactNode;

fullWidth?: boolean;

}

export const Button: React.FC<ButtonProps> = ({

children,

variant = 'primary',

size = 'md',

isLoading = false,

leftIcon,

rightIcon,

fullWidth = false,

className,

disabled,

...props

}) => {

return (

<button

className={clsx(

styles.button,

styles[variant],

styles[size],

fullWidth && styles.fullWidth,

isLoading && styles.loading,

className

)}

disabled={disabled || isLoading}

{...props}

>

{isLoading ? (

<span className={styles.spinner} />

) : (

<>

{leftIcon && <span className={styles.icon}>{leftIcon}</span>}

<span>{children}</span>

{rightIcon && <span className={styles.icon}>{rightIcon}</span>}

</>

)}

</button>

);

};

```

```css

/\* frontend/src/components/Common/Button.module.css \*/

.button {

display: inline-flex;

align-items: center;

justify-content: center;

gap: 0.5rem;

border: none;

border-radius: 0.375rem;

font-weight: 500;

cursor: pointer;

transition: all 150ms ease;

font-family: inherit;

}

.button:focus-visible {

outline: 2px solid var(--color-primary);

outline-offset: 2px;

}

.button:disabled {

opacity: 0.5;

cursor: not-allowed;

}

/\* Variants \*/

.primary {

background-color: var(--color-primary);

color: white;

}

.primary:hover:not(:disabled) {

background-color: var(--color-primary-hover);

}

.secondary {

background-color: var(--color-bg-tertiary);

color: var(--color-text-primary);

border: 1px solid var(--color-border);

}

.secondary:hover:not(:disabled) {

background-color: var(--color-bg-secondary);

}

.ghost {

background-color: transparent;

color: var(--color-text-primary);

}

.ghost:hover:not(:disabled) {

background-color: var(--color-bg-tertiary);

}

.danger {

background-color: var(--color-error);

color: white;

}

.danger:hover:not(:disabled) {

background-color: #DC2626;

}

/\* Sizes \*/

.sm {

padding: 0.375rem 0.75rem;

font-size: 0.875rem;

height: 32px;

}

.md {

padding: 0.5rem 1rem;

font-size: 1rem;

height: 40px;

}

.lg {

padding: 0.75rem 1.5rem;

font-size: 1.125rem;

height: 48px;

}

.fullWidth {

width: 100%;

}

.spinner {

width: 16px;

height: 16px;

border: 2px solid currentColor;

border-right-color: transparent;

border-radius: 50%;

animation: spin 0.6s linear infinite;

}

@keyframes spin {

to { transform: rotate(360deg); }

}

```

---

### Input Component

```typescript

// frontend/src/components/Common/Input.tsx

import React, { forwardRef } from 'react';

import clsx from 'clsx';

import styles from './Input.module.css';

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {

label?: string;

error?: string;

helperText?: string;

leftIcon?: React.ReactNode;

rightIcon?: React.ReactNode;

}

export const Input = forwardRef<HTMLInputElement, InputProps>(

({ label, error, helperText, leftIcon, rightIcon, className, ...props }, ref) => {

return (

<div className={styles.wrapper}>

{label && (

<label className={styles.label} htmlFor={props.id}>

{label}

{props.required && <span className={styles.required}>\*</span>}

</label>

)}

<div className={styles.inputWrapper}>

{leftIcon && <span className={styles.leftIcon}>{leftIcon}</span>}

<input

ref={ref}

className={clsx(

styles.input,

error && styles.error,

leftIcon && styles.hasLeftIcon,

rightIcon && styles.hasRightIcon,

className

)}

aria-invalid={error ? 'true' : 'false'}

aria-describedby={error ? `${props.id}-error` : undefined}

{...props}

/>

{rightIcon && <span className={styles.rightIcon}>{rightIcon}</span>}

</div>

{error && (

<p className={styles.errorText} id={`${props.id}-error`}>

{error}

</p>

)}

{helperText && !error && (

<p className={styles.helperText}>{helperText}</p>

)}

</div>

);

}

);

Input.displayName = 'Input';

```

---

### Modal Component

```typescript

// frontend/src/components/Common/Modal.tsx

import React, { useEffect } from 'react';

import { createPortal } from 'react-dom';

import { XMarkIcon } from '@heroicons/react/24/outline';

import clsx from 'clsx';

import styles from './Modal.module.css';

export interface ModalProps {

isOpen: boolean;

onClose: () => void;

title?: string;

children: React.ReactNode;

size?: 'sm' | 'md' | 'lg' | 'xl';

showCloseButton?: boolean;

closeOnOverlayClick?: boolean;

closeOnEscape?: boolean;

}

export const Modal: React.FC<ModalProps> = ({

isOpen,

onClose,

title,

children,

size = 'md',

showCloseButton = true,

closeOnOverlayClick = true,

closeOnEscape = true,

}) => {

// Prevent body scroll when modal is open

useEffect(() => {

if (isOpen) {

document.body.style.overflow = 'hidden';

} else {

document.body.style.overflow = 'unset';

}

return () => {

document.body.style.overflow = 'unset';

};

}, [isOpen]);

// Handle escape key

useEffect(() => {

if (!closeOnEscape || !isOpen) return;

const handleEscape = (e: KeyboardEvent) => {

if (e.key === 'Escape') {

onClose();

}

};

window.addEventListener('keydown', handleEscape);

return () => window.removeEventListener('keydown', handleEscape);

}, [isOpen, onClose, closeOnEscape]);

if (!isOpen) return null;

return createPortal(

<div className={styles.overlay} onClick={closeOnOverlayClick ? onClose : undefined}>

<div

className={clsx(styles.modal, styles[size])}

onClick={(e) => e.stopPropagation()}

role="dialog"

aria-modal="true"

aria-labelledby={title ? 'modal-title' : undefined}

>

{(title || showCloseButton) && (

<div className={styles.header}>

{title && <h2 id="modal-title" className={styles.title}>{title}</h2>}

{showCloseButton && (

<button

onClick={onClose}

className={styles.closeButton}

aria-label="Close modal"

>

<XMarkIcon className={styles.closeIcon} />

</button>

)}

</div>

)}

<div className={styles.content}>

{children}

</div>

</div>

</div>,

document.body

);

};

```

---

## Interaction Patterns

### Click-to-Play Word

```typescript

// Word click interaction

const handleWordClick = (word: Word) => {

// 1. Seek audio to word's timestamp (100ms before for context)

const seekTime = Math.max(0, word.start\_time - 0.1);

audioPlayer.seekTo(seekTime);

// 2. Auto-play (optional, based on user preference)

if (settings.autoPlayOnWordClick) {

audioPlayer.play();

}

// 3. Visual feedback

setActiveWordId(word.id);

// 4. Scroll into view if needed

wordElement.scrollIntoView({ behavior: 'smooth', block: 'center' });

};

```

\*\*Visual States:\*\*

- \*\*Default\*\*: Subtle hover effect

- \*\*Hover\*\*: Light background highlight

- \*\*Active (playing)\*\*: Bold, distinct background color

- \*\*Low Confidence\*\*: Yellow underline

- \*\*Edited\*\*: Green text color

---

### Keyboard Shortcuts

```

Global Shortcuts:

- Space → Play/Pause

- Ctrl/Cmd + S → Save (manual)

- Ctrl/Cmd + Z → Undo

- Ctrl/Cmd + Y → Redo

- Ctrl/Cmd + F → Search

- Esc → Close modal/dialog

Audio Navigation:

- Arrow Left → Rewind 5 seconds

- Arrow Right → Forward 5 seconds

- Shift + Left → Previous segment

- Shift + Right → Next segment

- [ → Slow down (0.75x)

- ] → Speed up (1.25x)

Editing:

- Double-click → Edit word

- Enter → Confirm edit

- Esc → Cancel edit

- Ctrl/Cmd + A → Select all

```

---

### Loading States

```typescript

// Skeleton loading for transcript

<div className="segment-skeleton">

<div className="skeleton-line" style={{ width: '80%' }} />

<div className="skeleton-line" style={{ width: '60%' }} />

<div className="skeleton-line" style={{ width: '90%' }} />

</div>

// Spinner for actions

<Button isLoading>Processing...</Button>

// Progress bar for transcription

<ProgressBar value={75} label="Transcribing... 75%" />

```

---

### Toast Notifications

```typescript

// Success

toast.success('Transcript exported successfully');

// Error

toast.error('Failed to save changes. Please try again.');

// Info

toast.info('Autosaved at 10:32 AM');

// Warning

toast.warning('Unsaved changes will be lost');

// With action

toast.success('Export complete', {

action: {

label: 'Open',

onClick: () => openFile(exportPath),

},

});

```

\*\*Position:\*\* Bottom-right (default) or top-right

\*\*Duration:\*\* 3-5 seconds (dismissible)

\*\*Max visible:\*\* 3 toasts at once

---

## Accessibility

### WCAG 2.1 AA Compliance

#### Color Contrast

```css

/\* Minimum contrast ratios \*/

--text-on-light: #111827; /\* 15:1 on white \*/

--text-secondary: #6B7280; /\* 5:1 on white \*/

--primary-on-white: #2563EB; /\* 4.5:1 \*/

/\* Test contrast at: https://webaim.org/resources/contrastchecker/ \*/

```

---

#### Focus Indicators

```css

/\* Visible focus ring for keyboard navigation \*/

\*:focus-visible {

outline: 2px solid var(--color-primary);

outline-offset: 2px;

}

/\* Don't remove focus outlines! \*/

\*:focus {

outline: none; /\* Only if you provide custom :focus-visible \*/

}

button:focus-visible,

input:focus-visible,

textarea:focus-visible {

outline: 2px solid var(--color-primary);

outline-offset: 2px;

}

```

---

#### ARIA Labels

```tsx

// Buttons with icon only

<button aria-label="Play audio">

<PlayIcon />

</button>

// Form inputs

<input

id="project-name"

aria-label="Project name"

aria-required="true"

aria-invalid={hasError}

aria-describedby="project-name-error"

/>

// Dynamic content

<div

role="status"

aria-live="polite"

aria-atomic="true"

>

Transcription 75% complete

</div>

// Modals

<div

role="dialog"

aria-modal="true"

aria-labelledby="modal-title"

>

<h2 id="modal-title">Export Transcript</h2>

</div>

```

---

#### Keyboard Navigation

\*\*Requirements:\*\*

- ✅ All interactive elements must be keyboard-accessible

- ✅ Logical tab order (top to bottom, left to right)

- ✅ Skip links for long content

- ✅ Focus trap in modals

- ✅ Escape key closes modals/dropdowns

```tsx

// Skip to content link

<a href="#main-content" className="skip-link">

Skip to main content

</a>

<main id="main-content">

{/\* Content \*/}

</main>

```

```css

.skip-link {

position: absolute;

top: -40px;

left: 0;

background: var(--color-primary);

color: white;

padding: 8px;

text-decoration: none;

z-index: 100;

}

.skip-link:focus {

top: 0;

}

```

---

#### Screen Reader Support

```tsx

// Visually hidden but accessible to screen readers

<span className="sr-only">

Currently playing word: {activeWord.text}

</span>

// Live regions for dynamic updates

<div aria-live="polite" aria-atomic="true" className="sr-only">

{transcriptionProgress}% complete

</div>

```

```css

.sr-only {

position: absolute;

width: 1px;

height: 1px;

padding: 0;

margin: -1px;

overflow: hidden;

clip: rect(0, 0, 0, 0);

white-space: nowrap;

border-width: 0;

}

```

---

## Dark Mode

### Color Tokens (Dark Mode)

```css

[data-theme="dark"] {

/\* Background colors \*/

--color-bg-primary: #111827;

--color-bg-secondary: #1F2937;

--color-bg-tertiary: #374151;

/\* Surface colors \*/

--color-surface: #1F2937;

--color-surface-raised: #374151;

/\* Text colors \*/

--color-text-primary: #F9FAFB;

--color-text-secondary: #D1D5DB;

--color-text-tertiary: #9CA3AF;

--color-text-disabled: #6B7280;

/\* Border colors \*/

--color-border: #374151;

--color-border-strong: #4B5563;

/\* Interactive colors (slightly adjusted for dark bg) \*/

--color-primary: #60A5FA;

--color-primary-hover: #3B82F6;

/\* Status colors (slightly lighter for dark bg) \*/

--color-success: #34D399;

--color-warning: #FBBF24;

--color-error: #F87171;

/\* Transcript-specific \*/

--color-word-active: rgba(96, 165, 250, 0.3);

--color-word-hover: rgba(96, 165, 250, 0.15);

}

```

---

### Theme Toggle

```typescript

// frontend/src/hooks/useTheme.ts

import { useEffect } from 'react';

import { useSettingsStore } from '@/store/settingsStore';

export const useTheme = () => {

const { theme, setTheme } = useSettingsStore();

useEffect(() => {

const root = document.documentElement;

if (theme === 'system') {

const systemTheme = window.matchMedia('(prefers-color-scheme: dark)').matches

? 'dark'

: 'light';

root.setAttribute('data-theme', systemTheme);

} else {

root.setAttribute('data-theme', theme);

}

}, [theme]);

const toggleTheme = () => {

const newTheme = theme === 'light' ? 'dark' : 'light';

setTheme(newTheme);

};

return { theme, setTheme, toggleTheme };

};

```

---

## Responsive Design

### Window Size Handling

```typescript

// Minimum supported window size

const MIN\_WINDOW\_WIDTH = 1024;

const MIN\_WINDOW\_HEIGHT = 600;

// Warn user if window is too small

useEffect(() => {

const handleResize = () => {

if (window.innerWidth < MIN\_WINDOW\_WIDTH || window.innerHeight < MIN\_WINDOW\_HEIGHT) {

toast.warning(

`Window too small. Minimum size: ${MIN\_WINDOW\_WIDTH}x${MIN\_WINDOW\_HEIGHT}px`

);

}

};

window.addEventListener('resize', handleResize);

return () => window.removeEventListener('resize', handleResize);

}, []);

```

---

### Layout Adjustments

```css

/\* Compact layout for smaller windows \*/

@media (max-width: 1280px) {

.app-header {

padding: 0 12px;

}

.editor-section {

padding: 16px;

}

.transcript-editor {

font-size: 15px;

}

}

/\* Spacious layout for large windows \*/

@media (min-width: 1920px) {

.app-content {

max-width: 1600px;

margin: 0 auto;

}

.transcript-editor {

font-size: 17px;

}

}

```

---

## Related Documents

- \*\*[06\_FRONTEND\_ARCHITECTURE.md](06\_FRONTEND\_ARCHITECTURE.md)\*\*: Component implementation

- \*\*[10\_EDITOR\_ENGINE.md](10\_EDITOR\_ENGINE.md)\*\*: Editor UX patterns

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: CSS/styling standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Accessibility testing

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*UX Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Product Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial UI/UX guidelines |

---

\*\*End of Document 12: UI/UX Guidelines\*\*

# Document 13 of 20: Coding Standards

---

# 13\_CODING\_STANDARDS.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Engineering Lead |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Engineering Lead, Backend Lead, Frontend Lead |

---

## Table of Contents

1. [Overview](#overview)

2. [Python Standards (Backend)](#python-standards-backend)

3. [TypeScript Standards (Frontend)](#typescript-standards-frontend)

4. [File Organization](#file-organization)

5. [Naming Conventions](#naming-conventions)

6. [Documentation Standards](#documentation-standards)

7. [Error Handling](#error-handling)

8. [Logging Standards](#logging-standards)

9. [Testing Standards](#testing-standards)

10. [Git Workflow](#git-workflow)

11. [Code Review Checklist](#code-review-checklist)

---

## Overview

### Philosophy

Our coding standards are designed to:

1. \*\*Maximize Readability\*\*: Code is read far more often than written

2. \*\*Enable AI Collaboration\*\*: Clear patterns for AI coding agents

3. \*\*Ensure Maintainability\*\*: Make changes safe and predictable

4. \*\*Prevent Bugs\*\*: Catch errors at compile/lint time, not runtime

5. \*\*Support Onboarding\*\*: New developers (human or AI) can understand quickly

### Core Principles

1. \*\*Explicit Over Implicit\*\*: No magic, no hidden behavior

2. \*\*Type Safety First\*\*: Use TypeScript strict mode, Python type hints

3. \*\*DRY with Judgment\*\*: Don't repeat yourself, but don't over-abstract

4. \*\*YAGNI\*\*: You Aren't Gonna Need It (no speculative features)

5. \*\*Fail Fast\*\*: Validate early, throw meaningful errors

6. \*\*Document Intent\*\*: Comments explain \*why\*, code explains \*what\*

---

## Python Standards (Backend)

### Python Version

\*\*Python 3.10+\*\* (for pattern matching, better type hints)

---

### Code Style

\*\*PEP 8\*\* with modifications via \*\*Black\*\* formatter.

```bash

# Install tools

pip install black isort mypy pylint

# Format code

black backend/

isort backend/

# Type checking

mypy backend/

# Linting

pylint backend/

```

---

### Configuration Files

\*\*pyproject.toml:\*\*

```toml

[tool.black]

line-length = 100

target-version = ['py310']

include = '\.pyi?$'

extend-exclude = '''

/(

# directories

\.eggs

| \.git

| \.mypy\_cache

| \.venv

| build

| dist

)/

'''

[tool.isort]

profile = "black"

line\_length = 100

multi\_line\_output = 3

include\_trailing\_comma = true

force\_grid\_wrap = 0

use\_parentheses = true

ensure\_newline\_before\_comments = true

[tool.mypy]

python\_version = "3.10"

warn\_return\_any = true

warn\_unused\_configs = true

disallow\_untyped\_defs = true

disallow\_incomplete\_defs = true

check\_untyped\_defs = true

no\_implicit\_optional = true

warn\_redundant\_casts = true

warn\_unused\_ignores = true

warn\_no\_return = true

strict\_equality = true

[tool.pylint.messages\_control]

max-line-length = 100

disable = [

"C0111", # missing-docstring

"C0103", # invalid-name (handled by naming conventions)

]

```

---

### Type Hints

\*\*All functions must have type hints.\*\*

```python

# ✅ GOOD

def get\_project\_by\_id(project\_id: int) -> Optional[Project]:

"""

Retrieve a project by ID.

Args:

project\_id: Project ID to retrieve

Returns:

Project if found, None otherwise

"""

return db.query(Project).filter(Project.id == project\_id).first()

# ❌ BAD (no type hints)

def get\_project\_by\_id(project\_id):

return db.query(Project).filter(Project.id == project\_id).first()

```

---

### Function Length

\*\*Maximum 50 lines per function.\*\* If longer, refactor into smaller functions.

```python

# ✅ GOOD (broken into smaller functions)

def process\_transcription(project\_id: int, model: str) -> Transcript:

"""Process transcription workflow."""

project = \_validate\_project(project\_id)

model\_instance = \_load\_model(model)

segments = \_transcribe\_audio(project.audio\_path, model\_instance)

transcript = \_save\_transcript(project\_id, segments)

\_cleanup\_resources(model\_instance)

return transcript

def \_validate\_project(project\_id: int) -> Project:

project = get\_project\_by\_id(project\_id)

if not project:

raise ResourceNotFoundError(f"Project {project\_id} not found")

return project

# ❌ BAD (100+ line monolithic function)

def process\_transcription(project\_id, model):

# Validation

# Model loading

# Transcription

# Saving

# Cleanup

# Error handling

# ... 100+ lines

```

---

### Imports

\*\*Order:\*\*

1. Standard library imports

2. Third-party imports

3. Local application imports

\*\*Use absolute imports, not relative.\*\*

```python

# ✅ GOOD

import os

import sys

from pathlib import Path

from typing import List, Optional

from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from repositories.project\_repository import ProjectRepository

from services.transcription\_service import TranscriptionService

from utils.exceptions import ResourceNotFoundError

# ❌ BAD (relative imports)

from ..repositories.project\_repository import ProjectRepository

from .transcription\_service import TranscriptionService

```

---

### Docstrings

\*\*Google Style Docstrings\*\* for all public functions, classes, and modules.

```python

def transcribe\_audio(

audio\_path: str,

model\_name: str,

language: Optional[str] = None

) -> List[Segment]:

"""

Transcribe audio file using Whisper.

This function orchestrates the transcription process, including

model loading, audio preprocessing, and segment extraction.

Args:

audio\_path: Path to audio file (MP3, WAV, M4A, FLAC)

model\_name: Whisper model size (tiny, base, small, medium, large)

language: Optional language code (ISO 639-1). Auto-detect if None.

Returns:

List of transcribed segments with word-level timestamps.

Raises:

ModelNotFoundError: If specified model is not installed

AudioFileError: If audio file is invalid or corrupted

TranscriptionError: If transcription fails

Examples:

>>> segments = transcribe\_audio("interview.mp3", "medium", "en")

>>> print(segments[0].text)

"This is the first segment."

"""

# Implementation

```

---

### Error Handling

\*\*Use custom exceptions, not generic Exception.\*\*

```python

# ✅ GOOD

try:

project = get\_project\_by\_id(project\_id)

except ResourceNotFoundError as e:

logger.error(f"Project not found: {e}")

raise

except DatabaseError as e:

logger.error(f"Database error: {e}", exc\_info=True)

raise

# ❌ BAD (catching generic Exception)

try:

project = get\_project\_by\_id(project\_id)

except Exception as e:

print(f"Error: {e}")

```

\*\*Always re-raise or handle, never silently swallow exceptions.\*\*

```python

# ✅ GOOD

try:

process\_transcription(project\_id, model)

except TranscriptionError as e:

logger.error(f"Transcription failed: {e}", exc\_info=True)

# Update project status to 'failed'

update\_project\_status(project\_id, "failed")

raise # Re-raise for upstream handling

# ❌ BAD (silent failure)

try:

process\_transcription(project\_id, model)

except Exception:

pass # Error is hidden!

```

---

### Logging

\*\*Use structured logging with proper levels.\*\*

```python

import logging

logger = logging.getLogger(\_\_name\_\_)

# ✅ GOOD

logger.info(f"Starting transcription for project {project\_id}")

logger.debug(f"Using model: {model\_name}, language: {language}")

logger.warning(f"Large file detected: {file\_size\_mb}MB")

logger.error(f"Transcription failed: {error}", exc\_info=True)

# ❌ BAD (print statements)

print(f"Starting transcription for {project\_id}")

```

\*\*Never log sensitive data (passwords, tokens, PII).\*\*

---

### Async/Await

\*\*Use async/await for I/O-bound operations.\*\*

```python

# ✅ GOOD (async for database operations)

async def get\_project\_by\_id(project\_id: int) -> Optional[Project]:

async with get\_db() as db:

result = await db.execute(

select(Project).where(Project.id == project\_id)

)

return result.scalars().first()

# ❌ BAD (blocking database call in async function)

async def get\_project\_by\_id(project\_id: int) -> Optional[Project]:

db = SessionLocal() # Blocking!

return db.query(Project).filter(Project.id == project\_id).first()

```

---

### Constants

\*\*Use UPPER\_CASE for constants.\*\*

```python

# ✅ GOOD

MAX\_AUDIO\_SIZE\_MB = 2000

SUPPORTED\_AUDIO\_FORMATS = [".mp3", ".wav", ".m4a", ".flac", ".ogg"]

DEFAULT\_WHISPER\_MODEL = "base"

API\_VERSION = "1.0.0"

# ❌ BAD (variable-style naming)

max\_audio\_size = 2000

supportedFormats = [".mp3", ".wav"]

```

---

### Code Comments

\*\*Comments explain WHY, not WHAT.\*\*

```python

# ✅ GOOD

# Use int8 quantization on CPU for lower memory usage

# FP16 would exceed available RAM on most systems

compute\_type = "int8" if device == "cpu" else "float16"

# ❌ BAD (comment repeats code)

# Set compute\_type to int8 if device is cpu, otherwise float16

compute\_type = "int8" if device == "cpu" else "float16"

```

\*\*Remove dead code and TODO comments before committing.\*\*

```python

# ❌ BAD (dead code)

# def old\_transcription\_logic():

# # This was replaced in v0.5

# pass

# ❌ BAD (vague TODO)

# TODO: Fix this later

# ✅ GOOD (if TODO is necessary, create a GitHub issue)

# TODO(#123): Implement speaker diarization for multi-speaker audio

```

---

## TypeScript Standards (Frontend)

### TypeScript Version

\*\*TypeScript 5.0+\*\* with strict mode enabled.

---

### TypeScript Configuration

\*\*tsconfig.json:\*\*

```json

{

"compilerOptions": {

"target": "ES2022",

"lib": ["ES2022", "DOM", "DOM.Iterable"],

"module": "ESNext",

"moduleResolution": "bundler",

"jsx": "react-jsx",

"strict": true,

"noUncheckedIndexedAccess": true,

"noImplicitReturns": true,

"noFallthroughCasesInSwitch": true,

"noUnusedLocals": true,

"noUnusedParameters": true,

"skipLibCheck": true,

"esModuleInterop": true,

"allowSyntheticDefaultImports": true,

"forceConsistentCasingInFileNames": true,

"resolveJsonModule": true,

"isolatedModules": true,

"baseUrl": ".",

"paths": {

"@/\*": ["src/\*"],

"@components/\*": ["src/components/\*"],

"@hooks/\*": ["src/hooks/\*"],

"@services/\*": ["src/services/\*"],

"@store/\*": ["src/store/\*"],

"@types/\*": ["src/types/\*"],

"@utils/\*": ["src/utils/\*"]

}

},

"include": ["src"],

"exclude": ["node\_modules", "dist"]

}

```

---

### Code Style

\*\*Prettier\*\* for formatting, \*\*ESLint\*\* for linting.

\*\*prettier.config.js:\*\*

```javascript

module.exports = {

printWidth: 100,

tabWidth: 2,

useTabs: false,

semi: true,

singleQuote: true,

quoteProps: 'as-needed',

jsxSingleQuote: false,

trailingComma: 'es5',

bracketSpacing: true,

bracketSameLine: false,

arrowParens: 'always',

endOfLine: 'lf',

};

```

\*\*.eslintrc.json:\*\*

```json

{

"extends": [

"eslint:recommended",

"plugin:@typescript-eslint/recommended",

"plugin:react/recommended",

"plugin:react-hooks/recommended",

"prettier"

],

"parser": "@typescript-eslint/parser",

"parserOptions": {

"ecmaVersion": 2022,

"sourceType": "module",

"ecmaFeatures": {

"jsx": true

}

},

"plugins": ["@typescript-eslint", "react", "react-hooks"],

"rules": {

"@typescript-eslint/explicit-function-return-type": "off",

"@typescript-eslint/no-unused-vars": ["error", { "argsIgnorePattern": "^\_" }],

"react/react-in-jsx-scope": "off",

"react/prop-types": "off"

},

"settings": {

"react": {

"version": "detect"

}

}

}

```

---

### Type Definitions

\*\*Always define explicit types for props, state, and return values.\*\*

```typescript

// ✅ GOOD

interface WordComponentProps {

word: Word;

isActive: boolean;

onWordClick: (wordId: number) => void;

}

export const WordComponent: React.FC<WordComponentProps> = ({ word, isActive, onWordClick }) => {

// Implementation

};

// ❌ BAD (implicit any types)

export const WordComponent = ({ word, isActive, onWordClick }) => {

// TypeScript has no idea what these types are

};

```

\*\*Use type inference where obvious, explicit types where helpful.\*\*

```typescript

// ✅ GOOD (inference is clear)

const [count, setCount] = useState(0);

const name = 'John Doe';

// ✅ GOOD (explicit type for clarity)

const [projects, setProjects] = useState<Project[]>([]);

const handleSubmit = (data: FormData): Promise<void> => {

// ...

};

// ❌ BAD (unnecessary explicit type)

const name: string = 'John Doe'; // Type is obvious

```

---

### Component Structure

\*\*Functional components with hooks, no class components.\*\*

```typescript

// ✅ GOOD (functional component)

import React, { useState, useEffect } from 'react';

interface CounterProps {

initialCount?: number;

}

export const Counter: React.FC<CounterProps> = ({ initialCount = 0 }) => {

const [count, setCount] = useState(initialCount);

useEffect(() => {

console.log(`Count changed to ${count}`);

}, [count]);

return (

<div>

<p>Count: {count}</p>

<button onClick={() => setCount(count + 1)}>Increment</button>

</div>

);

};

// ❌ BAD (class component)

class Counter extends React.Component {

// Avoid class components

}

```

---

### Custom Hooks

\*\*Extract reusable logic into custom hooks.\*\*

```typescript

// ✅ GOOD

function useDebounce<T>(value: T, delay: number): T {

const [debouncedValue, setDebouncedValue] = useState(value);

useEffect(() => {

const handler = setTimeout(() => {

setDebouncedValue(value);

}, delay);

return () => {

clearTimeout(handler);

};

}, [value, delay]);

return debouncedValue;

}

// Usage

const debouncedSearchTerm = useDebounce(searchTerm, 500);

```

---

### Naming Conventions

```typescript

// Components: PascalCase

export const AudioPlayer: React.FC = () => {};

// Hooks: camelCase, prefix with 'use'

export const useAudioPlayer = () => {};

// Constants: UPPER\_SNAKE\_CASE

export const MAX\_FILE\_SIZE\_MB = 2000;

// Variables: camelCase

const projectId = 123;

// Types/Interfaces: PascalCase

interface Project {

id: number;

name: string;

}

// Enums: PascalCase (keys and name)

enum TranscriptionStatus {

Pending = 'pending',

InProgress = 'in\_progress',

Completed = 'completed',

Failed = 'failed',

}

```

---

### Imports

\*\*Use named imports, avoid default imports when possible.\*\*

```typescript

// ✅ GOOD (named imports)

import { useState, useEffect } from 'react';

import { Button, Input } from '@/components/Common';

// ❌ BAD (mixing default and named)

import React from 'react'; // Unnecessary default import

import { useState } from 'react';

```

\*\*Order imports:\*\*

1. React

2. Third-party libraries

3. Internal components

4. Types

5. Styles

```typescript

// ✅ GOOD

import React, { useState } from 'react';

import { useQuery } from '@tanstack/react-query';

import { Button } from '@/components/Common';

import { useAudioPlayer } from '@/hooks/useAudioPlayer';

import type { Project } from '@/types/project';

import styles from './AudioPlayer.module.css';

```

---

### JSX/TSX

\*\*Keep JSX readable and clean.\*\*

```tsx

// ✅ GOOD

return (

<div className="project-card">

<h3>{project.name}</h3>

<p>{formatDuration(project.duration)}</p>

<Button onClick={() => handleOpen(project.id)}>Open</Button>

</div>

);

// ❌ BAD (inline complex logic)

return (

<div className="project-card">

<h3>{project.name}</h3>

<p>

{project.duration

? `${Math.floor(project.duration / 60)}:${(project.duration % 60)

.toString()

.padStart(2, '0')}`

: 'N/A'}

</p>

<Button onClick={() => dispatch({ type: 'OPEN\_PROJECT', payload: project.id })}>

Open

</Button>

</div>

);

```

\*\*Extract complex JSX into separate components.\*\*

```tsx

// ✅ GOOD

const ProjectCard: React.FC<{ project: Project }> = ({ project }) => {

return (

<Card>

<ProjectHeader project={project} />

<ProjectMetadata project={project} />

<ProjectActions project={project} />

</Card>

);

};

```

---

### Error Handling

\*\*Use error boundaries for component errors.\*\*

```tsx

// Error boundary

import { ErrorBoundary } from 'react-error-boundary';

<ErrorBoundary

FallbackComponent={ErrorFallback}

onError={(error, errorInfo) => {

console.error('Component error:', error, errorInfo);

}}

>

<ProjectPage />

</ErrorBoundary>

```

\*\*Handle async errors explicitly.\*\*

```typescript

// ✅ GOOD

const handleSubmit = async (data: FormData) => {

try {

await createProject(data);

toast.success('Project created');

} catch (error) {

if (error instanceof ValidationError) {

setFormError(error.message);

} else {

toast.error('Failed to create project');

}

}

};

// ❌ BAD (unhandled async error)

const handleSubmit = async (data: FormData) => {

await createProject(data); // Error not caught

toast.success('Project created');

};

```

---

## File Organization

### Backend Structure

```

backend/

├── api/

│ └── v1/

│ ├── routes/

│ │ └── {resource}.py # One file per resource

│ └── schemas/

│ └── {resource}\_schema.py # Pydantic schemas

├── services/

│ └── {resource}\_service.py # Business logic

├── repositories/

│ └── {resource}\_repository.py # Data access

├── engines/

│ └── {engine}\_engine.py # External integrations

├── models/

│ └── {model}.py # SQLAlchemy models

├── utils/

│ └── {utility}.py # Utilities

└── tests/

├── unit/

├── integration/

└── conftest.py

```

---

### Frontend Structure

```

frontend/src/

├── components/

│ ├── AudioPlayer/

│ │ ├── AudioPlayer.tsx

│ │ ├── AudioPlayer.module.css

│ │ ├── Waveform.tsx

│ │ └── index.ts # Barrel export

│ └── Common/

│ ├── Button.tsx

│ ├── Button.module.css

│ └── index.ts

├── pages/

│ └── {Page}Page.tsx

├── hooks/

│ └── use{Feature}.ts

├── store/

│ └── {feature}Store.ts

├── services/

│ └── {resource}Service.ts

├── types/

│ └── {domain}.ts

└── utils/

└── {utility}.ts

```

---

## Naming Conventions

### General Rules

1. \*\*Use descriptive names\*\*: `getUserById` not `getUser`

2. \*\*Avoid abbreviations\*\*: `project` not `proj`, `transcription` not `txn`

3. \*\*Boolean variables\*\*: Prefix with `is`, `has`, `should`, `can`

4. \*\*Functions\*\*: Use verbs (`get`, `create`, `update`, `delete`, `handle`)

5. \*\*Event handlers\*\*: Prefix with `handle` (`handleClick`, `handleSubmit`)

### Python Naming

```python

# Modules: lowercase\_with\_underscores

# audio\_engine.py

# Classes: PascalCase

class TranscriptionService:

pass

# Functions/methods: lowercase\_with\_underscores

def get\_project\_by\_id(project\_id: int) -> Optional[Project]:

pass

# Variables: lowercase\_with\_underscores

project\_name = "My Project"

is\_active = True

# Constants: UPPER\_SNAKE\_CASE

MAX\_FILE\_SIZE\_MB = 2000

DEFAULT\_MODEL = "base"

# Private methods/variables: prefix with \_

def \_internal\_helper():

pass

\_cache = {}

```

---

### TypeScript Naming

```typescript

// Files: PascalCase for components, camelCase for others

// AudioPlayer.tsx

// useAudioPlayer.ts

// projectService.ts

// Components: PascalCase

const AudioPlayer: React.FC = () => {};

// Functions: camelCase

function formatDuration(seconds: number): string {}

// Variables: camelCase

const projectId = 123;

const isLoading = false;

// Constants: UPPER\_SNAKE\_CASE

const MAX\_FILE\_SIZE\_MB = 2000;

// Types/Interfaces: PascalCase

interface Project {}

type ProjectStatus = 'pending' | 'completed';

// Enums: PascalCase

enum Status {

Pending = 'pending',

Completed = 'completed',

}

// Private properties: prefix with \_ (by convention)

class AudioService {

private \_audioContext: AudioContext;

}

```

---

## Documentation Standards

### README Files

Every major module/package should have a README.

```markdown

# Audio Engine

Audio processing engine for the Transcription Suite.

## Responsibilities

- Audio file validation

- Metadata extraction (duration, format, sample rate)

- Format conversion (via FFmpeg)

- Waveform data generation

## Usage

```python

from engines.audio\_engine import AudioEngine

engine = AudioEngine()

metadata = engine.extract\_metadata("audio.mp3")

print(f"Duration: {metadata['duration']}s")

```

## Dependencies

- FFmpeg (must be installed and in PATH)

- python-ffmpeg

## Testing

```bash

pytest tests/unit/test\_engines/test\_audio\_engine.py

```

```

---

### Inline Documentation

\*\*When to comment:\*\*

- Complex algorithms

- Non-obvious workarounds

- Business logic decisions

- Performance optimizations

\*\*When NOT to comment:\*\*

- Self-explanatory code

- Restating the obvious

```python

# ✅ GOOD

# Use VAD (Voice Activity Detection) to filter out silence

# This reduces transcription time by ~30% on average

segments = model.transcribe(audio\_path, vad\_filter=True)

# ❌ BAD

# Transcribe the audio file

segments = model.transcribe(audio\_path)

```

---

## Error Handling

### Python Error Handling

\*\*Define custom exception hierarchy.\*\*

```python

# utils/exceptions.py

class ApplicationError(Exception):

"""Base exception for all application errors."""

def \_\_init\_\_(self, message: str, code: str, details: dict = None):

self.message = message

self.code = code

self.details = details or {}

super().\_\_init\_\_(self.message)

class ValidationError(ApplicationError):

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "VALIDATION\_ERROR", details)

class ResourceNotFoundError(ApplicationError):

def \_\_init\_\_(self, message: str, details: dict = None):

super().\_\_init\_\_(message, "RESOURCE\_NOT\_FOUND", details)

```

\*\*Always provide context in exceptions.\*\*

```python

# ✅ GOOD

raise ResourceNotFoundError(

f"Project with ID {project\_id} not found",

details={"project\_id": project\_id}

)

# ❌ BAD

raise Exception("Not found")

```

---

### TypeScript Error Handling

\*\*Use custom error classes.\*\*

```typescript

// utils/errors.ts

export class ApplicationError extends Error {

constructor(

message: string,

public code: string,

public details?: Record<string, any>

) {

super(message);

this.name = 'ApplicationError';

}

}

export class ValidationError extends ApplicationError {

constructor(message: string, details?: Record<string, any>) {

super(message, 'VALIDATION\_ERROR', details);

this.name = 'ValidationError';

}

}

// Usage

throw new ValidationError('Invalid project name', { name: projectName });

```

---

## Logging Standards

### Python Logging

\*\*Use structured logging.\*\*

```python

import logging

logger = logging.getLogger(\_\_name\_\_)

# ✅ GOOD

logger.info(f"Transcription started: project\_id={project\_id}, model={model\_name}")

logger.error(f"Transcription failed: {error}", exc\_info=True, extra={"project\_id": project\_id})

# ❌ BAD

print(f"Transcription started for {project\_id}")

```

\*\*Log levels:\*\*

- `DEBUG`: Detailed diagnostic information

- `INFO`: General informational messages

- `WARNING`: Warning messages (recoverable issues)

- `ERROR`: Error messages (operation failed)

- `CRITICAL`: Critical issues (system failure)

---

### TypeScript Logging

\*\*Use console methods appropriately.\*\*

```typescript

// Development

console.log('Audio loaded:', metadata);

console.debug('Playback state:', state);

// Production (via logger utility)

logger.info('User action', { action: 'play', timestamp: currentTime });

logger.error('Playback failed', { error: error.message });

```

---

## Testing Standards

### Python Testing

\*\*Use pytest, aim for 80%+ coverage.\*\*

```python

# tests/unit/test\_services/test\_project\_service.py

import pytest

from unittest.mock import Mock, AsyncMock

from services.project\_service import ProjectService

from utils.exceptions import ResourceNotFoundError

@pytest.fixture

def project\_service():

mock\_repo = Mock()

mock\_audio\_engine = Mock()

return ProjectService(mock\_repo, mock\_audio\_engine)

def test\_get\_project\_by\_id\_found(project\_service):

# Arrange

expected\_project = Mock(id=1, name="Test")

project\_service.project\_repo.get\_by\_id = AsyncMock(return\_value=expected\_project)

# Act

result = await project\_service.get\_project\_by\_id(1)

# Assert

assert result == expected\_project

project\_service.project\_repo.get\_by\_id.assert\_called\_once\_with(1)

def test\_get\_project\_by\_id\_not\_found(project\_service):

# Arrange

project\_service.project\_repo.get\_by\_id = AsyncMock(return\_value=None)

# Act & Assert

with pytest.raises(ResourceNotFoundError):

await project\_service.get\_project\_by\_id(999)

```

---

### TypeScript Testing

\*\*Use Vitest + React Testing Library.\*\*

```typescript

// src/components/Button.test.tsx

import { describe, it, expect, vi } from 'vitest';

import { render, screen, fireEvent } from '@testing-library/react';

import { Button } from './Button';

describe('Button', () => {

it('renders children correctly', () => {

render(<Button>Click me</Button>);

expect(screen.getByText('Click me')).toBeInTheDocument();

});

it('calls onClick when clicked', () => {

const handleClick = vi.fn();

render(<Button onClick={handleClick}>Click me</Button>);

fireEvent.click(screen.getByText('Click me'));

expect(handleClick).toHaveBeenCalledTimes(1);

});

it('is disabled when isLoading is true', () => {

render(<Button isLoading>Loading</Button>);

expect(screen.getByRole('button')).toBeDisabled();

});

});

```

---

## Git Workflow

### Branch Naming

```

feature/{feature-name} # New features

bugfix/{bug-description} # Bug fixes

hotfix/{critical-fix} # Critical production fixes

refactor/{component-name} # Code refactoring

docs/{documentation-topic} # Documentation changes

```

\*\*Examples:\*\*

- `feature/audio-playback-controls`

- `bugfix/transcription-progress-not-updating`

- `refactor/editor-store-cleanup`

---

### Commit Messages

\*\*Format: `type(scope): description`\*\*

\*\*Types:\*\*

- `feat`: New feature

- `fix`: Bug fix

- `refactor`: Code refactoring

- `docs`: Documentation changes

- `test`: Adding/updating tests

- `chore`: Maintenance tasks

- `perf`: Performance improvements

\*\*Examples:\*\*

```

feat(editor): add word-level click-to-play functionality

fix(transcription): resolve progress not updating on Windows

refactor(audio): extract waveform generation to separate hook

docs(api): update export endpoint documentation

test(editor): add tests for undo/redo functionality

```

\*\*Message body (optional):\*\*

```

feat(editor): add word-level click-to-play functionality

- Clicking a word now seeks audio to that timestamp

- Added visual feedback (highlight) for active word

- Implemented auto-scroll to keep active word in view

Closes #42

```

---

### Pull Request Template

```markdown

## Description

Brief description of changes.

## Type of Change

- [ ] Bug fix

- [ ] New feature

- [ ] Refactoring

- [ ] Documentation update

## Checklist

- [ ] Code follows style guidelines

- [ ] Self-review completed

- [ ] Tests added/updated

- [ ] Documentation updated

- [ ] No breaking changes (or documented)

## Testing

How was this tested?

## Screenshots (if applicable)

Add screenshots for UI changes.

## Related Issues

Closes #123

```

---

## Code Review Checklist

### General

- [ ] Code follows project style guidelines

- [ ] No unnecessary complexity

- [ ] No dead code or commented-out code

- [ ] No hardcoded values (use constants)

- [ ] No console.log or print statements (use logger)

### Functionality

- [ ] Code solves the intended problem

- [ ] Edge cases handled

- [ ] Error handling is comprehensive

- [ ] No potential null/undefined errors

### Performance

- [ ] No unnecessary re-renders (React)

- [ ] Efficient algorithms used

- [ ] Large lists virtualized

- [ ] Images/assets optimized

### Security

- [ ] Input validation present

- [ ] No SQL injection vulnerabilities

- [ ] No exposed secrets or API keys

- [ ] File paths sanitized

### Testing

- [ ] Unit tests added/updated

- [ ] Tests pass locally

- [ ] Edge cases covered

- [ ] Integration tests added (if needed)

### Documentation

- [ ] Complex logic documented

- [ ] Public APIs documented (docstrings/JSDoc)

- [ ] README updated (if needed)

- [ ] Breaking changes documented

---

## Related Documents

- \*\*[06\_FRONTEND\_ARCHITECTURE.md](06\_FRONTEND\_ARCHITECTURE.md)\*\*: Frontend patterns

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Backend patterns

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Testing approach

- \*\*[17\_AI\_DEVELOPMENT\_PLAYBOOK.md](17\_AI\_DEVELOPMENT\_PLAYBOOK.md)\*\*: AI agent guidelines

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial coding standards |

---

\*\*End of Document 13: Coding Standards\*\*

# Document 14 of 20: Testing Strategy

---

# 14\_TESTING\_STRATEGY.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | QA Lead |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | QA Lead, Engineering Lead, Backend Lead, Frontend Lead |

---

## Table of Contents

1. [Testing Philosophy](#testing-philosophy)

2. [Testing Pyramid](#testing-pyramid)

3. [Unit Testing](#unit-testing)

4. [Integration Testing](#integration-testing)

5. [End-to-End Testing](#end-to-end-testing)

6. [Performance Testing](#performance-testing)

7. [Accessibility Testing](#accessibility-testing)

8. [Offline Verification](#offline-verification)

9. [Test Data Management](#test-data-management)

10. [CI/CD Integration](#cicd-integration)

11. [Testing Checklist](#testing-checklist)

---

## Testing Philosophy

### Core Principles

1. \*\*Test Behavior, Not Implementation\*\*: Tests should verify what the code does, not how it does it

2. \*\*Test Coverage ≠ Quality\*\*: Aim for meaningful tests, not just high percentage

3. \*\*Fast Feedback Loop\*\*: Tests should run quickly to encourage frequent execution

4. \*\*Confidence Over Completeness\*\*: Focus on critical paths and edge cases

5. \*\*Maintainable Tests\*\*: Tests should be as clean as production code

### Testing Goals

- \*\*80%+ Code Coverage\*\*: For critical business logic

- \*\*100% Coverage\*\*: For error handling and edge cases

- \*\*All User Journeys\*\*: E2E tests for complete workflows

- \*\*Performance Baselines\*\*: Establish and monitor performance metrics

- \*\*Accessibility Compliance\*\*: WCAG 2.1 AA compliance

---

## Testing Pyramid

```

┌─────────────┐

│ E2E (5%) │ Slow, expensive, high value

│ │

├─────────────┤

│Integration │ Medium speed, medium cost

│ (15%) │

├─────────────┤

│ Unit │ Fast, cheap, many tests

│ (80%) │

└─────────────┘

```

### Test Distribution

| Test Type | Percentage | Count (Estimate) | Purpose |

|-----------|-----------|------------------|---------|

| Unit Tests | 80% | ~500 | Test individual functions/components |

| Integration Tests | 15% | ~100 | Test module interactions |

| E2E Tests | 5% | ~30 | Test complete user workflows |

---

## Unit Testing

### Backend Unit Tests (Python + pytest)

#### Setup

```bash

# Install dependencies

pip install pytest pytest-asyncio pytest-cov pytest-mock

# Run tests

pytest backend/tests/unit/

# With coverage

pytest --cov=backend --cov-report=html backend/tests/unit/

# Watch mode

pytest-watch backend/tests/unit/

```

---

#### Test Structure

```python

# backend/tests/unit/test\_services/test\_project\_service.py

import pytest

from unittest.mock import Mock, AsyncMock, patch

from datetime import datetime

from services.project\_service import ProjectService

from models.project import Project

from utils.exceptions import ResourceNotFoundError, ValidationError

class TestProjectService:

"""Test suite for ProjectService."""

@pytest.fixture

def mock\_project\_repo(self):

"""Mock project repository."""

return Mock()

@pytest.fixture

def mock\_transcript\_repo(self):

"""Mock transcript repository."""

return Mock()

@pytest.fixture

def mock\_audio\_engine(self):

"""Mock audio engine."""

return Mock()

@pytest.fixture

def project\_service(self, mock\_project\_repo, mock\_transcript\_repo, mock\_audio\_engine):

"""Create ProjectService instance with mocked dependencies."""

return ProjectService(

project\_repo=mock\_project\_repo,

transcript\_repo=mock\_transcript\_repo,

audio\_engine=mock\_audio\_engine

)

# Happy path tests

@pytest.mark.asyncio

async def test\_get\_project\_by\_id\_success(self, project\_service, mock\_project\_repo):

"""Test successfully retrieving a project by ID."""

# Arrange

expected\_project = Project(

id=1,

name="Test Project",

audio\_path="/path/to/audio.mp3",

status="completed"

)

mock\_project\_repo.get\_by\_id = AsyncMock(return\_value=expected\_project)

# Act

result = await project\_service.get\_project\_by\_id(1)

# Assert

assert result == expected\_project

mock\_project\_repo.get\_by\_id.assert\_called\_once\_with(1)

# Error path tests

@pytest.mark.asyncio

async def test\_get\_project\_by\_id\_not\_found(self, project\_service, mock\_project\_repo):

"""Test retrieving non-existent project raises error."""

# Arrange

mock\_project\_repo.get\_by\_id = AsyncMock(return\_value=None)

# Act & Assert

with pytest.raises(ResourceNotFoundError) as exc\_info:

await project\_service.get\_project\_by\_id(999)

assert "Project with ID 999 not found" in str(exc\_info.value)

mock\_project\_repo.get\_by\_id.assert\_called\_once\_with(999)

# Edge cases

@pytest.mark.asyncio

async def test\_create\_project\_with\_invalid\_audio\_path(

self, project\_service, mock\_audio\_engine

):

"""Test creating project with invalid audio file raises error."""

# Arrange

from api.v1.schemas.project import ProjectCreate

project\_data = ProjectCreate(

name="Test",

audio\_path="/nonexistent/file.mp3"

)

mock\_audio\_engine.extract\_metadata.side\_effect = Exception("File not found")

# Act & Assert

with pytest.raises(ValidationError) as exc\_info:

await project\_service.create\_project(project\_data)

assert "Invalid audio file" in str(exc\_info.value)

# Integration with multiple mocks

@pytest.mark.asyncio

async def test\_create\_project\_full\_workflow(

self, project\_service, mock\_project\_repo, mock\_audio\_engine

):

"""Test complete project creation workflow."""

# Arrange

from api.v1.schemas.project import ProjectCreate

project\_data = ProjectCreate(

name="My Project",

audio\_path="/path/to/audio.mp3"

)

mock\_audio\_metadata = {

"format": "mp3",

"duration": 120.5,

"sample\_rate": 44100,

"channels": 2,

"file\_size": 2048000

}

mock\_audio\_engine.extract\_metadata.return\_value = mock\_audio\_metadata

created\_project = Project(

id=1,

name="My Project",

audio\_path="/path/to/audio.mp3",

audio\_format="mp3",

audio\_duration=120.5,

status="pending"

)

mock\_project\_repo.create = AsyncMock(return\_value=created\_project)

# Act

result = await project\_service.create\_project(project\_data)

# Assert

assert result.id == 1

assert result.name == "My Project"

assert result.audio\_duration == 120.5

mock\_audio\_engine.extract\_metadata.assert\_called\_once\_with("/path/to/audio.mp3")

mock\_project\_repo.create.assert\_called\_once()

```

---

#### Testing Patterns

\*\*1. Arrange-Act-Assert (AAA)\*\*

```python

def test\_example():

# Arrange: Set up test data and dependencies

service = MyService()

input\_data = {"key": "value"}

# Act: Execute the code under test

result = service.process(input\_data)

# Assert: Verify the expected outcome

assert result == expected\_value

```

\*\*2. Parameterized Tests\*\*

```python

@pytest.mark.parametrize("audio\_format,expected\_valid", [

("mp3", True),

("wav", True),

("flac", True),

("xyz", False),

("", False),

])

def test\_validate\_audio\_format(audio\_format, expected\_valid):

result = validate\_audio\_format(audio\_format)

assert result == expected\_valid

```

\*\*3. Fixture Factories\*\*

```python

@pytest.fixture

def project\_factory():

"""Factory for creating test Project instances."""

def \_create\_project(\*\*kwargs):

defaults = {

"id": 1,

"name": "Test Project",

"audio\_path": "/test/audio.mp3",

"status": "pending"

}

defaults.update(kwargs)

return Project(\*\*defaults)

return \_create\_project

def test\_with\_factory(project\_factory):

project = project\_factory(name="Custom Name", status="completed")

assert project.name == "Custom Name"

```

---

### Frontend Unit Tests (TypeScript + Vitest + React Testing Library)

#### Setup

```bash

# Install dependencies

npm install -D vitest @testing-library/react @testing-library/jest-dom @testing-library/user-event

# Run tests

npm run test

# With coverage

npm run test:coverage

# Watch mode

npm run test:watch

```

\*\*vite.config.ts:\*\*

```typescript

import { defineConfig } from 'vitest/config';

import react from '@vitejs/plugin-react';

export default defineConfig({

plugins: [react()],

test: {

globals: true,

environment: 'jsdom',

setupFiles: './src/test/setup.ts',

coverage: {

provider: 'v8',

reporter: ['text', 'html', 'lcov'],

exclude: ['node\_modules/', 'src/test/'],

},

},

});

```

---

#### Component Testing

```typescript

// src/components/Common/Button.test.tsx

import { describe, it, expect, vi } from 'vitest';

import { render, screen, fireEvent } from '@testing-library/react';

import userEvent from '@testing-library/user-event';

import { Button } from './Button';

describe('Button', () => {

describe('Rendering', () => {

it('renders children correctly', () => {

render(<Button>Click me</Button>);

expect(screen.getByText('Click me')).toBeInTheDocument();

});

it('renders with left icon', () => {

const Icon = () => <span data-testid="icon">Icon</span>;

render(<Button leftIcon={<Icon />}>With Icon</Button>);

expect(screen.getByTestId('icon')).toBeInTheDocument();

});

it('applies correct variant class', () => {

const { container } = render(<Button variant="danger">Delete</Button>);

const button = container.querySelector('button');

expect(button).toHaveClass('danger');

});

});

describe('Interactions', () => {

it('calls onClick when clicked', async () => {

const handleClick = vi.fn();

const user = userEvent.setup();

render(<Button onClick={handleClick}>Click me</Button>);

await user.click(screen.getByText('Click me'));

expect(handleClick).toHaveBeenCalledTimes(1);

});

it('does not call onClick when disabled', async () => {

const handleClick = vi.fn();

const user = userEvent.setup();

render(<Button onClick={handleClick} disabled>Click me</Button>);

await user.click(screen.getByText('Click me'));

expect(handleClick).not.toHaveBeenCalled();

});

it('does not call onClick when loading', async () => {

const handleClick = vi.fn();

const user = userEvent.setup();

render(<Button onClick={handleClick} isLoading>Click me</Button>);

await user.click(screen.getByRole('button'));

expect(handleClick).not.toHaveBeenCalled();

});

});

describe('States', () => {

it('is disabled when disabled prop is true', () => {

render(<Button disabled>Disabled</Button>);

expect(screen.getByRole('button')).toBeDisabled();

});

it('shows spinner when loading', () => {

render(<Button isLoading>Loading</Button>);

expect(screen.getByRole('button')).toContainHTML('spinner');

});

it('hides content when loading', () => {

render(<Button isLoading>Click me</Button>);

expect(screen.queryByText('Click me')).not.toBeInTheDocument();

});

});

describe('Accessibility', () => {

it('has correct ARIA attributes', () => {

render(<Button aria-label="Close dialog">X</Button>);

expect(screen.getByLabelText('Close dialog')).toBeInTheDocument();

});

it('is keyboard accessible', async () => {

const handleClick = vi.fn();

const user = userEvent.setup();

render(<Button onClick={handleClick}>Press Enter</Button>);

const button = screen.getByText('Press Enter');

button.focus();

await user.keyboard('{Enter}');

expect(handleClick).toHaveBeenCalled();

});

});

});

```

---

#### Custom Hook Testing

```typescript

// src/hooks/useDebounce.test.ts

import { describe, it, expect, vi } from 'vitest';

import { renderHook, waitFor } from '@testing-library/react';

import { useDebounce } from './useDebounce';

describe('useDebounce', () => {

it('debounces value changes', async () => {

const { result, rerender } = renderHook(

({ value, delay }) => useDebounce(value, delay),

{ initialProps: { value: 'initial', delay: 500 } }

);

expect(result.current).toBe('initial');

// Update value

rerender({ value: 'updated', delay: 500 });

// Value should not change immediately

expect(result.current).toBe('initial');

// Wait for debounce delay

await waitFor(() => {

expect(result.current).toBe('updated');

}, { timeout: 600 });

});

it('cancels previous timeout on rapid changes', async () => {

vi.useFakeTimers();

const { result, rerender } = renderHook(

({ value }) => useDebounce(value, 500),

{ initialProps: { value: 'first' } }

);

rerender({ value: 'second' });

vi.advanceTimersByTime(300);

rerender({ value: 'third' });

vi.advanceTimersByTime(300);

// Should still be 'first' (not enough time for any debounce to complete)

expect(result.current).toBe('first');

vi.advanceTimersByTime(500);

// Should now be 'third' (last value)

expect(result.current).toBe('third');

vi.useRealTimers();

});

});

```

---

#### Store Testing (Zustand)

```typescript

// src/store/editorStore.test.ts

import { describe, it, expect, beforeEach } from 'vitest';

import { renderHook, act } from '@testing-library/react';

import { useEditorStore } from './editorStore';

describe('editorStore', () => {

beforeEach(() => {

// Reset store before each test

useEditorStore.setState({

segments: [],

selectedWordIds: [],

showTimestamps: false,

});

});

it('updates word text and marks as edited', () => {

const { result } = renderHook(() => useEditorStore());

// Set initial segments

act(() => {

result.current.setSegments([

{

id: 1,

words: [

{ id: 1, word\_text: 'original', manually\_edited: false },

],

},

]);

});

// Update word

act(() => {

result.current.updateWord(1, 'corrected');

});

const updatedWord = result.current.segments[0].words[0];

expect(updatedWord.word\_text).toBe('corrected');

expect(updatedWord.manually\_edited).toBe(true);

});

it('supports undo operation', () => {

const { result } = renderHook(() => useEditorStore());

// Initial state

act(() => {

result.current.setSegments([

{ id: 1, words: [{ id: 1, word\_text: 'original' }] },

]);

});

// Make change

act(() => {

result.current.updateWord(1, 'changed');

});

expect(result.current.segments[0].words[0].word\_text).toBe('changed');

// Undo

act(() => {

result.current.undo();

});

expect(result.current.segments[0].words[0].word\_text).toBe('original');

});

});

```

---

## Integration Testing

### Backend Integration Tests

\*\*Test API endpoints with real database (SQLite in-memory).\*\*

```python

# backend/tests/integration/test\_api/test\_projects\_api.py

import pytest

from httpx import AsyncClient

from sqlalchemy.ext.asyncio import AsyncSession, create\_async\_engine, async\_sessionmaker

from sqlalchemy.pool import StaticPool

from main import app

from database.session import get\_db

from models.base import Base

@pytest.fixture

async def db\_engine():

"""Create in-memory SQLite database for testing."""

engine = create\_async\_engine(

"sqlite+aiosqlite:///:memory:",

connect\_args={"check\_same\_thread": False},

poolclass=StaticPool,

)

async with engine.begin() as conn:

await conn.run\_sync(Base.metadata.create\_all)

yield engine

async with engine.begin() as conn:

await conn.run\_sync(Base.metadata.drop\_all)

@pytest.fixture

async def db\_session(db\_engine):

"""Create database session for testing."""

async\_session = async\_sessionmaker(

db\_engine, class\_=AsyncSession, expire\_on\_commit=False

)

async with async\_session() as session:

yield session

@pytest.fixture

async def client(db\_session):

"""Create test client with database override."""

async def override\_get\_db():

yield db\_session

app.dependency\_overrides[get\_db] = override\_get\_db

async with AsyncClient(app=app, base\_url="http://test") as ac:

yield ac

app.dependency\_overrides.clear()

class TestProjectsAPI:

"""Integration tests for projects API."""

@pytest.mark.asyncio

async def test\_create\_project\_success(self, client):

"""Test creating a new project via API."""

# Arrange

project\_data = {

"name": "Test Project",

"audio\_path": "/path/to/test.mp3" # Would need valid file in real test

}

# Act

response = await client.post("/api/projects", json=project\_data)

# Assert

assert response.status\_code == 201

data = response.json()

assert data["name"] == "Test Project"

assert data["status"] == "pending"

assert "id" in data

@pytest.mark.asyncio

async def test\_get\_projects\_empty(self, client):

"""Test retrieving projects when none exist."""

# Act

response = await client.get("/api/projects")

# Assert

assert response.status\_code == 200

data = response.json()

assert data["items"] == []

assert data["total"] == 0

@pytest.mark.asyncio

async def test\_get\_project\_not\_found(self, client):

"""Test retrieving non-existent project returns 404."""

# Act

response = await client.get("/api/projects/999")

# Assert

assert response.status\_code == 404

data = response.json()

assert data["error"]["code"] == "RESOURCE\_NOT\_FOUND"

```

---

### Frontend Integration Tests

\*\*Test component interactions and data flow.\*\*

```typescript

// src/pages/HomePage.test.tsx

import { describe, it, expect, beforeEach, vi } from 'vitest';

import { render, screen, waitFor } from '@testing-library/react';

import userEvent from '@testing-library/user-event';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

import { HomePage } from './HomePage';

import \* as projectService from '@/services/projectService';

// Mock API calls

vi.mock('@/services/projectService');

describe('HomePage Integration', () => {

let queryClient: QueryClient;

beforeEach(() => {

queryClient = new QueryClient({

defaultOptions: {

queries: { retry: false },

},

});

});

const renderWithProviders = (component: React.ReactElement) => {

return render(

<QueryClientProvider client={queryClient}>

{component}

</QueryClientProvider>

);

};

it('displays project list after loading', async () => {

// Arrange

const mockProjects = [

{ id: 1, name: 'Project 1', status: 'completed' },

{ id: 2, name: 'Project 2', status: 'pending' },

];

vi.mocked(projectService.getProjects).mockResolvedValue(mockProjects);

// Act

renderWithProviders(<HomePage />);

// Assert

// Loading state

expect(screen.getByText(/loading/i)).toBeInTheDocument();

// Wait for data

await waitFor(() => {

expect(screen.getByText('Project 1')).toBeInTheDocument();

expect(screen.getByText('Project 2')).toBeInTheDocument();

});

});

it('handles error state', async () => {

// Arrange

vi.mocked(projectService.getProjects).mockRejectedValue(

new Error('Failed to fetch projects')

);

// Act

renderWithProviders(<HomePage />);

// Assert

await waitFor(() => {

expect(screen.getByText(/error/i)).toBeInTheDocument();

});

});

it('creates new project on button click', async () => {

// Arrange

const user = userEvent.setup();

const mockCreate = vi.fn().mockResolvedValue({ id: 3, name: 'New Project' });

vi.mocked(projectService.createProject).mockImplementation(mockCreate);

renderWithProviders(<HomePage />);

// Act

const createButton = screen.getByText(/create project/i);

await user.click(createButton);

// Fill form (assumes modal opens)

const nameInput = screen.getByLabelText(/project name/i);

await user.type(nameInput, 'New Project');

const submitButton = screen.getByText(/submit/i);

await user.click(submitButton);

// Assert

await waitFor(() => {

expect(mockCreate).toHaveBeenCalledWith({

name: 'New Project',

// ... other fields

});

});

});

});

```

---

## End-to-End Testing

### E2E Testing with Playwright

\*\*Setup:\*\*

```bash

npm install -D @playwright/test

npx playwright install

```

\*\*playwright.config.ts:\*\*

```typescript

import { defineConfig, devices } from '@playwright/test';

export default defineConfig({

testDir: './e2e',

fullyParallel: false,

forbidOnly: !!process.env.CI,

retries: process.env.CI ? 2 : 0,

workers: 1,

reporter: 'html',

use: {

baseURL: 'http://localhost:1420',

trace: 'on-first-retry',

screenshot: 'only-on-failure',

},

projects: [

{

name: 'chromium',

use: { ...devices['Desktop Chrome'] },

},

],

webServer: {

command: 'npm run tauri:dev',

port: 1420,

reuseExistingServer: !process.env.CI,

},

});

```

---

\*\*E2E Test Example:\*\*

```typescript

// e2e/transcription-workflow.spec.ts

import { test, expect } from '@playwright/test';

test.describe('Transcription Workflow', () => {

test('complete transcription journey', async ({ page }) => {

// Step 1: Navigate to home page

await page.goto('/');

await expect(page).toHaveTitle(/Transcription Suite/);

// Step 2: Import audio file

await page.click('text=Import Audio');

// Mock file picker (Tauri-specific, may need custom implementation)

const [fileChooser] = await Promise.all([

page.waitForEvent('filechooser'),

page.click('text=Choose File'),

]);

await fileChooser.setFiles('e2e/fixtures/test-audio.mp3');

// Step 3: Verify project created

await expect(page.locator('text=test-audio.mp3')).toBeVisible();

// Step 4: Start transcription

await page.click('text=Transcribe');

await page.click('text=medium'); // Select model

await page.click('text=Start Transcription');

// Step 5: Wait for transcription to complete (with timeout)

await expect(page.locator('text=Transcription Complete')).toBeVisible({

timeout: 60000, // 1 minute

});

// Step 6: Verify transcript appears

const transcript = page.locator('.transcript-editor');

await expect(transcript).toBeVisible();

// Step 7: Test word click-to-play

const firstWord = transcript.locator('.word').first();

await firstWord.click();

// Verify audio player seeks to word's timestamp

const currentTime = await page.locator('.audio-player .current-time').textContent();

expect(currentTime).not.toBe('00:00');

// Step 8: Edit a word

await firstWord.dblclick();

await page.keyboard.type('corrected');

await page.keyboard.press('Enter');

// Verify word updated

await expect(firstWord).toContainText('corrected');

// Step 9: Export to DOCX

await page.click('text=Export');

await page.click('text=DOCX');

await page.click('text=Export to DOCX');

// Verify export success

await expect(page.locator('text=Export successful')).toBeVisible();

});

test('handles transcription errors gracefully', async ({ page }) => {

await page.goto('/');

// Import invalid audio file

await page.click('text=Import Audio');

// ... (attempt to import corrupted file)

// Verify error message

await expect(page.locator('text=Invalid audio file')).toBeVisible();

});

});

```

---

## Performance Testing

### Backend Performance Tests

\*\*Test transcription speed and memory usage.\*\*

```python

# backend/tests/performance/test\_transcription\_performance.py

import pytest

import time

import psutil

from pathlib import Path

from engines.whisper\_engine import WhisperEngine

@pytest.mark.performance

class TestTranscriptionPerformance:

"""Performance benchmarks for transcription engine."""

@pytest.fixture

def whisper\_engine(self):

models\_dir = Path("models")

return WhisperEngine(models\_dir, device="cpu")

def test\_small\_model\_speed(self, whisper\_engine, benchmark\_audio\_1min):

"""Benchmark small model transcription speed."""

whisper\_engine.load\_model("small")

start\_time = time.time()

start\_memory = psutil.Process().memory\_info().rss / 1024 / 1024 # MB

# Transcribe 1-minute audio

segments = list(whisper\_engine.transcribe(benchmark\_audio\_1min))

end\_time = time.time()

end\_memory = psutil.Process().memory\_info().rss / 1024 / 1024 # MB

duration = end\_time - start\_time

memory\_used = end\_memory - start\_memory

# Assertions

assert duration < 30 # Should complete in under 30 seconds

assert memory\_used < 500 # Should use less than 500MB additional memory

print(f"Duration: {duration:.2f}s")

print(f"Memory: {memory\_used:.2f}MB")

print(f"Speed: {60 / duration:.2f}x realtime")

def test\_large\_file\_handling(self, whisper\_engine, benchmark\_audio\_1hour):

"""Test handling of large audio files (1+ hour)."""

whisper\_engine.load\_model("base")

start\_memory = psutil.Process().memory\_info().rss / 1024 / 1024

# Process in streaming mode

segment\_count = 0

for update in whisper\_engine.transcribe(benchmark\_audio\_1hour):

if update["type"] == "segment":

segment\_count += 1

# Check memory hasn't grown excessively

current\_memory = psutil.Process().memory\_info().rss / 1024 / 1024

memory\_growth = current\_memory - start\_memory

assert memory\_growth < 1000 # Max 1GB growth

assert segment\_count > 0

```

---

### Frontend Performance Tests

\*\*Measure render performance and interaction latency.\*\*

```typescript

// src/tests/performance/editor-performance.test.ts

import { describe, it, expect } from 'vitest';

import { render } from '@testing-library/react';

import { TranscriptEditor } from '@/components/TranscriptEditor';

import { generateMockSegments } from '@/test/fixtures';

describe('Editor Performance', () => {

it('renders 10,000 words efficiently', () => {

// Generate large transcript

const segments = generateMockSegments(500); // ~10,000 words

// Measure render time

const startTime = performance.now();

const { container } = render(<TranscriptEditor segments={segments} />);

const endTime = performance.now();

const renderTime = endTime - startTime;

// Should render in under 500ms even with large transcript

expect(renderTime).toBeLessThan(500);

console.log(`Render time: ${renderTime.toFixed(2)}ms`);

});

it('handles rapid word clicks without lag', async () => {

const segments = generateMockSegments(100);

const { container } = render(<TranscriptEditor segments={segments} />);

const words = container.querySelectorAll('.word');

// Measure click response time

const clickTimes: number[] = [];

for (let i = 0; i < 10; i++) {

const startTime = performance.now();

words[i].dispatchEvent(new MouseEvent('click', { bubbles: true }));

const endTime = performance.now();

clickTimes.push(endTime - startTime);

}

const avgClickTime = clickTimes.reduce((a, b) => a + b) / clickTimes.length;

// Average click response should be under 16ms (60fps)

expect(avgClickTime).toBeLessThan(16);

});

});

```

---

## Accessibility Testing

### Automated Accessibility Tests

```typescript

// src/tests/accessibility/button-a11y.test.tsx

import { describe, it } from 'vitest';

import { render } from '@testing-library/react';

import { axe, toHaveNoViolations } from 'jest-axe';

import { Button } from '@/components/Common/Button';

expect.extend(toHaveNoViolations);

describe('Button Accessibility', () => {

it('has no accessibility violations', async () => {

const { container } = render(<Button>Click me</Button>);

const results = await axe(container);

expect(results).toHaveNoViolations();

});

it('has proper ARIA attributes', async () => {

const { container } = render(

<Button aria-label="Close dialog" disabled>

X

</Button>

);

const results = await axe(container);

expect(results).toHaveNoViolations();

});

it('meets color contrast requirements', async () => {

const { container } = render(<Button variant="primary">Submit</Button>);

const results = await axe(container, {

rules: {

'color-contrast': { enabled: true },

},

});

expect(results).toHaveNoViolations();

});

});

```

---

### Manual Accessibility Checklist

- [ ] All interactive elements keyboard accessible

- [ ] Logical tab order throughout application

- [ ] Focus indicators visible on all elements

- [ ] ARIA labels on icon-only buttons

- [ ] Form inputs have associated labels

- [ ] Error messages linked to inputs (aria-describedby)

- [ ] Color contrast meets WCAG AA (4.5:1 for text)

- [ ] Screen reader tested (NVDA on Windows)

- [ ] No keyboard traps in modals

- [ ] Skip links provided for main content

---

## Offline Verification

### Test Offline Functionality

```typescript

// e2e/offline-verification.spec.ts

import { test, expect } from '@playwright/test';

test.describe('Offline Functionality', () => {

test('app works without internet connection', async ({ page, context }) => {

// Go online first to load the app

await page.goto('/');

// Import and transcribe a file

// ... (setup steps)

// Go offline

await context.setOffline(true);

// Verify app still functions

await page.click('text=Export');

await expect(page.locator('text=Export to DOCX')).toBeVisible();

// Verify no network requests fail

page.on('requestfailed', (request) => {

// Should not have any failed requests

throw new Error(`Network request failed while offline: ${request.url()}`);

});

// Test core features

await page.click('.transcript-editor .word');

// ... verify playback, editing, etc.

// Go back online

await context.setOffline(false);

});

test('no telemetry or analytics calls', async ({ page }) => {

const networkCalls: string[] = [];

page.on('request', (request) => {

const url = request.url();

// Record all external network calls

if (!url.startsWith('http://localhost') && !url.startsWith('tauri://')) {

networkCalls.push(url);

}

});

await page.goto('/');

// Use app for a while

await page.waitForTimeout(5000);

// Verify no external calls

expect(networkCalls).toHaveLength(0);

});

});

```

---

## Test Data Management

### Test Fixtures

```python

# backend/tests/fixtures/audio\_fixtures.py

import pytest

from pathlib import Path

@pytest.fixture

def sample\_audio\_mp3():

"""Path to sample MP3 audio file for testing."""

return Path("tests/fixtures/audio/test\_audio\_10s.mp3")

@pytest.fixture

def sample\_audio\_1min():

"""Path to 1-minute audio file."""

return Path("tests/fixtures/audio/test\_audio\_1min.mp3")

@pytest.fixture

def corrupted\_audio():

"""Path to corrupted audio file for error testing."""

return Path("tests/fixtures/audio/corrupted.mp3")

@pytest.fixture

def multilingual\_audio():

"""Audio with multiple languages for testing language detection."""

return Path("tests/fixtures/audio/multilingual\_sample.mp3")

```

```typescript

// frontend/src/test/fixtures/mockData.ts

import type { Project, Transcript, Segment, Word } from '@/types';

export function generateMockWord(overrides?: Partial<Word>): Word {

return {

id: 1,

word\_index: 0,

word\_text: 'test',

start\_time: 0.0,

end\_time: 0.5,

confidence: 0.95,

manually\_edited: false,

segment\_id: 1,

...overrides,

};

}

export function generateMockSegment(overrides?: Partial<Segment>): Segment {

return {

id: 1,

segment\_index: 0,

start\_time: 0.0,

end\_time: 5.0,

text\_content: 'This is a test segment.',

avg\_confidence: 0.92,

word\_count: 5,

words: [

generateMockWord({ id: 1, word\_text: 'This' }),

generateMockWord({ id: 2, word\_text: 'is' }),

generateMockWord({ id: 3, word\_text: 'a' }),

generateMockWord({ id: 4, word\_text: 'test' }),

generateMockWord({ id: 5, word\_text: 'segment' }),

],

transcript\_id: 1,

...overrides,

};

}

export function generateMockSegments(count: number): Segment[] {

return Array.from({ length: count }, (\_, i) =>

generateMockSegment({

id: i + 1,

segment\_index: i,

start\_time: i \* 5,

end\_time: (i + 1) \* 5,

})

);

}

```

---

## CI/CD Integration

### GitHub Actions Workflow

```yaml

# .github/workflows/test.yml

name: Tests

on:

push:

branches: [main, develop]

pull\_request:

branches: [main, develop]

jobs:

backend-tests:

runs-on: ubuntu-latest

steps:

- uses: actions/checkout@v3

- name: Set up Python

uses: actions/setup-python@v4

with:

python-version: '3.10'

- name: Install dependencies

run: |

cd backend

pip install -r requirements.txt

pip install pytest pytest-cov pytest-asyncio

- name: Run unit tests

run: |

cd backend

pytest tests/unit/ --cov=. --cov-report=xml

- name: Run integration tests

run: |

cd backend

pytest tests/integration/

- name: Upload coverage

uses: codecov/codecov-action@v3

with:

file: ./backend/coverage.xml

frontend-tests:

runs-on: ubuntu-latest

steps:

- uses: actions/checkout@v3

- name: Set up Node.js

uses: actions/setup-node@v3

with:

node-version: '18'

- name: Install dependencies

run: |

cd frontend

npm ci

- name: Run unit tests

run: |

cd frontend

npm run test:coverage

- name: Upload coverage

uses: codecov/codecov-action@v3

with:

file: ./frontend/coverage/lcov.info

e2e-tests:

runs-on: windows-latest # Desktop app

steps:

- uses: actions/checkout@v3

- name: Set up Node.js

uses: actions/setup-node@v3

with:

node-version: '18'

- name: Install dependencies

run: npm ci

- name: Install Playwright

run: npx playwright install --with-deps

- name: Run E2E tests

run: npm run test:e2e

- name: Upload test results

if: always()

uses: actions/upload-artifact@v3

with:

name: playwright-report

path: playwright-report/

```

---

## Testing Checklist

### Pre-Commit Checklist

- [ ] All unit tests pass locally

- [ ] New tests added for new features

- [ ] Test coverage maintained or improved

- [ ] No `.only` or `.skip` in test files

- [ ] Mock data realistic and comprehensive

- [ ] Error cases tested

- [ ] Edge cases covered

### Pre-Release Checklist

- [ ] All unit tests pass

- [ ] All integration tests pass

- [ ] All E2E tests pass

- [ ] Performance benchmarks met

- [ ] Accessibility tests pass

- [ ] Offline functionality verified

- [ ] No network calls detected

- [ ] Memory leaks checked

- [ ] Large file handling verified

- [ ] Unicode rendering tested (5+ languages)

- [ ] Manual testing completed on target OS (Windows 10/11)

---

## Related Documents

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: Code quality standards

- \*\*[17\_AI\_DEVELOPMENT\_PLAYBOOK.md](17\_AI\_DEVELOPMENT\_PLAYBOOK.md)\*\*: AI agent testing guidelines

- \*\*[19\_TASK\_BREAKDOWN.md](19\_TASK\_BREAKDOWN.md)\*\*: Test implementation tasks

- \*\*[20\_MASTER\_CHECKLIST.md](20\_MASTER\_CHECKLIST.md)\*\*: Complete testing verification

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*QA Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Backend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Frontend Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial testing strategy |

---

\*\*End of Document 14: Testing Strategy\*\*

# Document 15 of 20: Security and Privacy

---

# 15\_SECURITY\_AND\_PRIVACY.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | Security Lead |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | Security Lead, Engineering Lead, Privacy Officer |

---

## Table of Contents

1. [Security Philosophy](#security-philosophy)

2. [Threat Model](#threat-model)

3. [Privacy Guarantees](#privacy-guarantees)

4. [Authentication & Authorization](#authentication--authorization)

5. [Data Security](#data-security)

6. [Input Validation](#input-validation)

7. [Dependency Security](#dependency-security)

8. [Secure Communication](#secure-communication)

9. [Logging & Monitoring](#logging--monitoring)

10. [Incident Response](#incident-response)

11. [Security Checklist](#security-checklist)

---

## Security Philosophy

### Core Principles

1. \*\*Privacy by Design\*\*: Privacy is a core feature, not an afterthought

2. \*\*Offline-First Security\*\*: No network means no network attacks

3. \*\*Defense in Depth\*\*: Multiple layers of security controls

4. \*\*Principle of Least Privilege\*\*: Minimal permissions by default

5. \*\*Secure Defaults\*\*: Safe configuration out-of-the-box

6. \*\*Transparency\*\*: User knows exactly what data is stored and where

### Security Posture

```

┌────────────────────────────────────────────────┐

│ Attack Surface │

├────────────────────────────────────────────────┤

│ ❌ Network Attacks → N/A (Offline) │

│ ❌ Cloud Data Breaches → N/A (No Cloud) │

│ ❌ MITM Attacks → N/A (No Network) │

│ ✅ Local File Access → OS Permissions │

│ ✅ Code Injection → Input Validation │

│ ✅ Dependency Exploits → Regular Audits │

│ ✅ Malicious Audio Files → File Validation │

└────────────────────────────────────────────────┘

```

\*\*Key Advantage\*\*: Being offline eliminates ~70% of common attack vectors.

---

## Threat Model

### Threat Actors

| Actor | Motivation | Capability | Likelihood |

|-------|------------|-----------|------------|

| \*\*Malicious User\*\* | Data theft, tampering | Low-Medium | Low |

| \*\*Malware on System\*\* | Data exfiltration | High | Medium |

| \*\*Insider Threat\*\* | Unauthorized access to user's files | Medium | Low |

| \*\*Supply Chain Attack\*\* | Compromise via dependencies | High | Low |

| \*\*Physical Access\*\* | Direct file access | Medium | Medium |

---

### Attack Vectors

#### 1. \*\*Malicious Audio Files\*\*

\*\*Threat\*\*: User imports specially crafted audio file designed to exploit vulnerabilities in FFmpeg or Whisper.

\*\*Mitigation\*\*:

- Validate file headers and structure before processing

- Run FFmpeg with restricted permissions

- Sandbox audio processing (future: use OS-level sandboxing)

- Limit file size (2GB max)

- Timeout protection for parsing

```python

# backend/engines/audio\_engine.py

def validate\_audio\_file(self, audio\_path: str) -> bool:

"""Validate audio file before processing."""

path = Path(audio\_path)

# Check file exists and is readable

if not path.exists() or not path.is\_file():

raise AudioFileError(f"Invalid file: {audio\_path}")

# Check file size

file\_size\_mb = path.stat().st\_size / (1024 \* 1024)

if file\_size\_mb > MAX\_AUDIO\_SIZE\_MB:

raise AudioFileError(f"File too large: {file\_size\_mb:.1f}MB")

# Validate file header (magic bytes)

with open(path, 'rb') as f:

header = f.read(12)

if not self.\_is\_valid\_audio\_header(header):

raise AudioFileError("Invalid audio file format")

# Use FFprobe with timeout

try:

metadata = self.extract\_metadata(audio\_path)

except subprocess.TimeoutExpired:

raise AudioFileError("Audio file parsing timed out (possible malicious file)")

return True

def \_is\_valid\_audio\_header(self, header: bytes) -> bool:

"""Check if file header matches known audio formats."""

# MP3: ID3 or FFFB/FFF3

if header[:3] == b'ID3' or header[:2] in (b'\xFF\xFB', b'\xFF\xF3'):

return True

# WAV: RIFF....WAVE

if header[:4] == b'RIFF' and header[8:12] == b'WAVE':

return True

# M4A/MP4: ftyp

if header[4:8] == b'ftyp':

return True

# FLAC: fLaC

if header[:4] == b'fLaC':

return True

# OGG: OggS

if header[:4] == b'OggS':

return True

return False

```

---

#### 2. \*\*Path Traversal\*\*

\*\*Threat\*\*: User provides malicious file path like `../../system32/sensitive.db` to access files outside allowed directories.

\*\*Mitigation\*\*:

- Resolve and validate all file paths

- Restrict file access to user's data directory

- Normalize paths before use

- Use OS-level access controls

```python

# backend/utils/file\_utils.py

from pathlib import Path

from utils.exceptions import SecurityError

def validate\_file\_path(file\_path: str, allowed\_base: Path) -> Path:

"""

Validate and resolve file path to prevent traversal attacks.

Args:

file\_path: User-provided file path

allowed\_base: Base directory where access is allowed

Returns:

Validated, resolved Path object

Raises:

SecurityError: If path attempts to escape allowed directory

"""

# Resolve to absolute path

resolved = Path(file\_path).resolve()

allowed\_base\_resolved = allowed\_base.resolve()

# Check if resolved path is within allowed base

try:

resolved.relative\_to(allowed\_base\_resolved)

except ValueError:

raise SecurityError(

f"Access denied: Path '{file\_path}' is outside allowed directory",

details={"file\_path": file\_path, "allowed\_base": str(allowed\_base)}

)

return resolved

# Usage

data\_dir = Path.home() / "AppData" / "Local" / "TranscriptionSuite"

safe\_path = validate\_file\_path(user\_provided\_path, data\_dir)

```

---

#### 3. \*\*SQL Injection\*\*

\*\*Threat\*\*: User input contains SQL commands that manipulate database queries.

\*\*Mitigation\*\*:

- \*\*Use SQLAlchemy ORM\*\* (parameterized queries by default)

- Never concatenate SQL strings with user input

- Input validation on all user-provided data

```python

# ✅ SAFE (parameterized query via SQLAlchemy)

async def get\_project\_by\_name(name: str) -> Optional[Project]:

result = await db.execute(

select(Project).where(Project.name == name)

)

return result.scalars().first()

# ❌ UNSAFE (string concatenation - DO NOT DO THIS)

async def get\_project\_by\_name\_unsafe(name: str):

query = f"SELECT \* FROM projects WHERE name = '{name}'"

return await db.execute(query) # Vulnerable to: name = "'; DROP TABLE projects; --"

```

---

#### 4. \*\*Cross-Site Scripting (XSS)\*\*

\*\*Threat\*\*: User enters malicious script in transcript editor that executes when viewed.

\*\*Mitigation\*\*:

- React escapes content by default

- Use `dangerouslySetInnerHTML` only when absolutely necessary (and sanitize)

- Content Security Policy (CSP) via Tauri

```typescript

// ✅ SAFE (React escapes by default)

const WordComponent: React.FC<{ word: Word }> = ({ word }) => {

return <span>{word.word\_text}</span>; // React auto-escapes

};

// ❌ UNSAFE (if you must use innerHTML, sanitize first)

import DOMPurify from 'dompurify';

const DangerousComponent: React.FC<{ html: string }> = ({ html }) => {

const sanitized = DOMPurify.sanitize(html);

return <div dangerouslySetInnerHTML={{ \_\_html: sanitized }} />;

};

```

\*\*Tauri CSP:\*\*

```json

// src-tauri/tauri.conf.json

{

"tauri": {

"security": {

"csp": "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'"

}

}

}

```

---

#### 5. \*\*Command Injection\*\*

\*\*Threat\*\*: User input passed to FFmpeg or system commands could execute arbitrary commands.

\*\*Mitigation\*\*:

- Use subprocess with argument lists, not shell strings

- Validate and sanitize all inputs to external commands

- Never use `shell=True` in subprocess calls

```python

# ✅ SAFE (argument list)

import subprocess

def extract\_metadata\_safe(audio\_path: str):

command = [

self.ffprobe\_path,

"-v", "quiet",

"-print\_format", "json",

"-show\_format",

audio\_path # Passed as argument, not interpolated

]

result = subprocess.run(

command,

capture\_output=True,

text=True,

timeout=10,

shell=False # Critical: do not use shell

)

return result.stdout

# ❌ UNSAFE (shell injection risk)

def extract\_metadata\_unsafe(audio\_path: str):

# If audio\_path = "file.mp3; rm -rf /"

command = f"ffprobe {audio\_path}"

result = subprocess.run(command, shell=True, capture\_output=True)

```

---

#### 6. \*\*Dependency Vulnerabilities\*\*

\*\*Threat\*\*: Third-party libraries contain known security vulnerabilities.

\*\*Mitigation\*\*:

- Regular dependency audits

- Automated vulnerability scanning (Snyk, Dependabot)

- Pin dependency versions

- Review dependency licenses and maintainership

```bash

# Python dependencies

pip install safety

safety check --full-report

# Or use pip-audit

pip install pip-audit

pip-audit

# JavaScript dependencies

npm audit

npm audit fix

# Or use Snyk

npx snyk test

```

\*\*Automated Scanning (GitHub Actions):\*\*

```yaml

# .github/workflows/security-scan.yml

name: Security Scan

on:

push:

branches: [main, develop]

schedule:

- cron: '0 0 \* \* 0' # Weekly

jobs:

python-security:

runs-on: ubuntu-latest

steps:

- uses: actions/checkout@v3

- name: Run safety check

run: |

pip install safety

safety check --json

javascript-security:

runs-on: ubuntu-latest

steps:

- uses: actions/checkout@v3

- name: Run npm audit

run: |

cd frontend

npm audit --production

```

---

## Privacy Guarantees

### Data Collection: ZERO

\*\*We collect NO data:\*\*

- ❌ No telemetry

- ❌ No analytics

- ❌ No crash reports (unless user explicitly enables)

- ❌ No usage statistics

- ❌ No update checks without user consent

- ❌ No phone-home

\*\*Network Activity Audit:\*\*

```typescript

// frontend/src/utils/networkMonitor.ts

/\*\*

\* Development-only network activity monitor.

\*

\* Alerts developers if any network requests are made,

\* ensuring offline-first compliance.

\*/

if (import.meta.env.DEV) {

const originalFetch = window.fetch;

window.fetch = async (...args) => {

const url = args[0] as string;

// Allow localhost only (backend communication)

if (!url.startsWith('http://localhost') && !url.startsWith('http://127.0.0.1')) {

console.error('PRIVACY VIOLATION: External network request detected:', url);

throw new Error(`Blocked external network request: ${url}`);

}

return originalFetch(...args);

};

}

```

---

### Data Storage

\*\*All data stored locally:\*\*

```

Windows:

C:\Users\{username}\AppData\Local\TranscriptionSuite\

├── user.db # SQLite database

├── projects\ # Project data

│ └── project\_1\

│ ├── audio.mp3 # Original audio (user file)

│ └── autosave.json # Editor autosave

├── exports\ # Exported documents

│ └── transcript\_123.docx

├── logs\ # Application logs

│ └── app.log

└── settings.json # User preferences

No data stored in:

- Cloud

- Registry (except installer info)

- Shared locations

- Temp directories (cleared on exit)

```

\*\*Data Access:\*\*

- Only accessible to user's Windows account

- Standard NTFS permissions apply

- No elevated privileges required

---

### Privacy-Preserving Logging

\*\*Log Sanitization:\*\*

```python

# backend/utils/logger.py

import re

from pathlib import Path

class PrivacyLogger:

"""Logger with automatic PII redaction."""

SENSITIVE\_PATTERNS = [

(r'C:\\Users\\[^\\]+', 'C:\\Users\\<REDACTED>'), # User paths

(r'/home/[^/]+', '/home/<REDACTED>'),

(r'file://.\*?/', 'file://<REDACTED>/'),

(r'\b\d{3}-\d{2}-\d{4}\b', '<SSN-REDACTED>'), # SSN pattern

(r'\b[A-Za-z0-9.\_%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '<EMAIL-REDACTED>'),

]

@staticmethod

def sanitize(message: str) -> str:

"""Remove potentially sensitive information from log message."""

sanitized = message

for pattern, replacement in PrivacyLogger.SENSITIVE\_PATTERNS:

sanitized = re.sub(pattern, replacement, sanitized)

return sanitized

# Usage

logger.info(PrivacyLogger.sanitize(f"Processing file: {user\_file\_path}"))

# Output: "Processing file: C:\Users\<REDACTED>\audio.mp3"

```

---

### Transparency Report

\*\*User-Facing Privacy Statement:\*\*

```markdown

# Privacy Statement

## Data Collection

We collect ZERO data. This application:

- Does not connect to the internet (after installation)

- Does not send telemetry or analytics

- Does not track your usage

- Does not upload your files

## Data Storage

All data is stored locally on your computer at:

`C:\Users\{YourUsername}\AppData\Local\TranscriptionSuite\`

You have full control over this data.

## Network Activity

After installation, this application makes ZERO network requests.

You can verify this by:

1. Disconnecting from the internet

2. The application will work identically

## Source Code

This application is open-source (future). You can audit the code yourself.

## Contact

If you discover any privacy violations, please report immediately to:

security@transcriptionsuite.com

```

---

## Authentication & Authorization

### Current State (v1.0)

\*\*No Authentication Required\*\*

This is a single-user, offline desktop application. Authentication is not needed because:

- Only one user per installation (Windows user account)

- No remote access

- OS-level access control sufficient

\*\*Backend Security:\*\*

```python

# backend/main.py

from fastapi import FastAPI

app = FastAPI()

# Backend binds to localhost ONLY

if \_\_name\_\_ == "\_\_main\_\_":

import uvicorn

uvicorn.run(

app,

host="127.0.0.1", # Localhost only, not 0.0.0.0

port=8000,

log\_level="info"

)

```

\*\*Tauri Security:\*\*

```json

// src-tauri/tauri.conf.json

{

"tauri": {

"allowlist": {

"all": false,

"fs": {

"scope": ["$APPDATA/TranscriptionSuite/\*\*"]

},

"dialog": {

"open": true,

"save": true

},

"shell": {

"open": true

}

}

}

}

```

---

### Future Authentication (v2.0+)

\*\*If multi-user or cloud sync ever added:\*\*

```python

# backend/auth/jwt\_auth.py (Future)

from datetime import datetime, timedelta

from jose import JWTError, jwt

from passlib.context import CryptContext

SECRET\_KEY = "generated-securely-and-stored-in-env"

ALGORITHM = "HS256"

ACCESS\_TOKEN\_EXPIRE\_MINUTES = 30

pwd\_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create\_access\_token(data: dict) -> str:

"""Create JWT access token."""

to\_encode = data.copy()

expire = datetime.utcnow() + timedelta(minutes=ACCESS\_TOKEN\_EXPIRE\_MINUTES)

to\_encode.update({"exp": expire})

return jwt.encode(to\_encode, SECRET\_KEY, algorithm=ALGORITHM)

def verify\_password(plain\_password: str, hashed\_password: str) -> bool:

"""Verify password against hash."""

return pwd\_context.verify(plain\_password, hashed\_password)

def hash\_password(password: str) -> str:

"""Hash password using bcrypt."""

return pwd\_context.hash(password)

```

\*\*Not implemented in v1.0.\*\*

---

## Data Security

### Data at Rest

\*\*SQLite Database Encryption (Future):\*\*

```python

# backend/database/session.py (Future enhancement)

from sqlalchemy import create\_engine, event

from sqlalchemy.engine import Engine

# Enable SQLite encryption extension (requires SQLCipher)

DATABASE\_URL = "sqlite+pysqlcipher:///:memory:?cipher=aes-256-cfb&kdf\_iter=64000"

@event.listens\_for(Engine, "connect")

def set\_sqlite\_pragma(dbapi\_conn, connection\_record):

"""Enable encryption and security settings."""

cursor = dbapi\_conn.cursor()

cursor.execute("PRAGMA key = 'user-provided-encryption-key'")

cursor.execute("PRAGMA cipher\_page\_size = 4096")

cursor.close()

```

\*\*Note\*\*: Database encryption adds complexity and performance overhead. For v1.0, we rely on OS-level file permissions.

---

### Secure File Deletion

```python

# backend/utils/secure\_delete.py

import os

from pathlib import Path

def secure\_delete(file\_path: Path, passes: int = 3) -> None:

"""

Securely delete file by overwriting with random data.

Args:

file\_path: File to delete

passes: Number of overwrite passes (default: 3)

Note: On modern SSDs with wear leveling, this may not be fully effective.

Consider using OS-level secure delete tools for sensitive data.

"""

if not file\_path.exists():

return

file\_size = file\_path.stat().st\_size

# Overwrite file multiple times

with open(file\_path, 'rb+') as f:

for \_ in range(passes):

f.seek(0)

f.write(os.urandom(file\_size))

f.flush()

os.fsync(f.fileno())

# Finally, delete file

file\_path.unlink()

```

---

### Memory Security

\*\*Clear sensitive data from memory:\*\*

```python

# backend/engines/whisper\_engine.py

import gc

def unload\_model(self) -> None:

"""Unload model and clear from memory."""

if self.loaded\_model is not None:

logger.info(f"Unloading model: {self.current\_model\_name}")

# Delete model reference

del self.loaded\_model

self.loaded\_model = None

self.current\_model\_name = None

# Force garbage collection

gc.collect()

# Clear GPU memory if using CUDA

if self.device == "cuda":

try:

import torch

torch.cuda.empty\_cache()

except ImportError:

pass

```

---

## Input Validation

### Pydantic Validation (Backend)

```python

# backend/api/v1/schemas/project.py

from pydantic import BaseModel, Field, field\_validator

from pathlib import Path

class ProjectCreate(BaseModel):

name: str = Field(..., min\_length=1, max\_length=255)

audio\_path: str = Field(..., min\_length=1)

language: Optional[str] = Field(None, pattern=r'^[a-z]{2}$') # ISO 639-1

@field\_validator('name')

@classmethod

def validate\_name(cls, v):

# Prevent path traversal in project names

if any(char in v for char in ['/', '\\', '..', '\0']):

raise ValueError("Project name contains invalid characters")

return v

@field\_validator('audio\_path')

@classmethod

def validate\_audio\_path(cls, v):

path = Path(v)

# File must exist

if not path.exists():

raise ValueError(f"Audio file not found: {v}")

# Must be a file, not directory

if not path.is\_file():

raise ValueError(f"Path is not a file: {v}")

# Check extension

if path.suffix.lower() not in SUPPORTED\_AUDIO\_FORMATS:

raise ValueError(f"Unsupported format: {path.suffix}")

return str(path.absolute())

```

---

### Frontend Validation (TypeScript)

```typescript

// frontend/src/utils/validators.ts

import { z } from 'zod';

export const projectNameSchema = z

.string()

.min(1, 'Project name is required')

.max(255, 'Project name too long')

.refine(

(name) => !/[\/\\:\\*\?"<>\|]/.test(name),

'Project name contains invalid characters'

);

export const audioPathSchema = z

.string()

.min(1, 'Audio file is required')

.refine(

(path) => !path.includes('..'),

'Invalid file path'

);

// Usage with React Hook Form

import { zodResolver } from '@hookform/resolvers/zod';

import { useForm } from 'react-hook-form';

const createProjectSchema = z.object({

name: projectNameSchema,

audioPath: audioPathSchema,

});

type CreateProjectForm = z.infer<typeof createProjectSchema>;

const CreateProjectDialog = () => {

const { register, handleSubmit, formState: { errors } } = useForm<CreateProjectForm>({

resolver: zodResolver(createProjectSchema),

});

const onSubmit = (data: CreateProjectForm) => {

// Data is already validated

createProject(data);

};

return (

<form onSubmit={handleSubmit(onSubmit)}>

<input {...register('name')} />

{errors.name && <span>{errors.name.message}</span>}

{/\* ... \*/}

</form>

);

};

```

---

## Dependency Security

### Dependency Management

\*\*Python Dependencies:\*\*

```bash

# Generate requirements with hashes for integrity

pip-compile --generate-hashes requirements.in -o requirements.txt

# Verify during installation

pip install --require-hashes -r requirements.txt

```

\*\*JavaScript Dependencies:\*\*

```bash

# Lock file ensures consistent installs

npm ci # Use in production, not npm install

# Verify integrity

npm audit signatures

```

---

### Dependency Audit Schedule

| Frequency | Action | Tool |

|-----------|--------|------|

| \*\*Every PR\*\* | Automated vulnerability scan | GitHub Dependabot, Snyk |

| \*\*Weekly\*\* | Manual review of dependency updates | `npm audit`, `safety check` |

| \*\*Monthly\*\* | Update dependencies with security patches | Renovate, Dependabot |

| \*\*Quarterly\*\* | Full security audit | External security firm (future) |

---

### Minimal Dependency Strategy

\*\*Keep dependencies minimal to reduce attack surface:\*\*

```python

# ✅ GOOD: Only essential dependencies

# requirements.txt

fastapi==0.104.1

uvicorn[standard]==0.24.0

sqlalchemy[asyncio]==2.0.23

pydantic==2.5.0

faster-whisper==0.10.0

python-docx==1.1.0

# ❌ BAD: Unnecessary dependencies increase risk

# requests # Not needed (no network calls)

# beautifulsoup4 # Not needed

# pandas # Too heavy for our use case

```

---

## Secure Communication

### Localhost-Only Communication

\*\*Backend binds to 127.0.0.1 only:\*\*

```python

# backend/main.py

if \_\_name\_\_ == "\_\_main\_\_":

import uvicorn

# SECURITY: Only bind to localhost

# This prevents network access from other machines

uvicorn.run(

app,

host="127.0.0.1", # NOT "0.0.0.0"

port=8000,

log\_level="info"

)

```

\*\*Frontend verifies backend URL:\*\*

```typescript

// frontend/src/services/api.ts

const API\_BASE\_URL = 'http://127.0.0.1:8000/api';

// Verify we're only connecting to localhost

if (!API\_BASE\_URL.startsWith('http://127.0.0.1') &&

!API\_BASE\_URL.startsWith('http://localhost')) {

throw new Error('SECURITY: Backend must be on localhost');

}

```

---

### CORS Configuration

```python

# backend/main.py

from fastapi.middleware.cors import CORSMiddleware

app.add\_middleware(

CORSMiddleware,

allow\_origins=[

"http://localhost:5173", # Vite dev server

"http://localhost:1420", # Tauri dev

"tauri://localhost", # Tauri production

],

allow\_credentials=True,

allow\_methods=["\*"],

allow\_headers=["\*"],

)

```

---

## Logging & Monitoring

### Security Event Logging

```python

# backend/utils/security\_logger.py

import logging

from typing import Optional

security\_logger = logging.getLogger("security")

class SecurityEvent:

"""Log security-relevant events."""

@staticmethod

def log\_file\_access\_denied(user: str, file\_path: str, reason: str):

security\_logger.warning(

"File access denied",

extra={

"event": "file\_access\_denied",

"user": user,

"file\_path": file\_path,

"reason": reason

}

)

@staticmethod

def log\_suspicious\_input(endpoint: str, input\_data: str):

security\_logger.warning(

"Suspicious input detected",

extra={

"event": "suspicious\_input",

"endpoint": endpoint,

"input": input\_data[:100] # Truncate

}

)

@staticmethod

def log\_rate\_limit\_exceeded(user: str, endpoint: str):

security\_logger.warning(

"Rate limit exceeded",

extra={

"event": "rate\_limit\_exceeded",

"user": user,

"endpoint": endpoint

}

)

```

---

### Audit Trail

\*\*Track security-sensitive operations:\*\*

```python

# backend/models/audit\_log.py

from sqlalchemy import Column, Integer, String, DateTime, JSON

from datetime import datetime

class AuditLog(Base):

"""Audit trail for security-sensitive operations."""

\_\_tablename\_\_ = "audit\_logs"

id = Column(Integer, primary\_key=True)

timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)

event\_type = Column(String(50), nullable=False) # project\_deleted, export\_created, etc.

user\_id = Column(String(100)) # Future: actual user ID

resource\_type = Column(String(50)) # project, transcript, export

resource\_id = Column(Integer)

action = Column(String(50)) # create, read, update, delete

details = Column(JSON) # Additional context

ip\_address = Column(String(45)) # 127.0.0.1 (always localhost)

def \_\_repr\_\_(self):

return f"<AuditLog {self.event\_type} on {self.resource\_type}:{self.resource\_id}>"

# Usage

def log\_project\_deletion(project\_id: int):

audit = AuditLog(

event\_type="project\_deleted",

resource\_type="project",

resource\_id=project\_id,

action="delete",

details={"reason": "user\_requested"}

)

db.add(audit)

db.commit()

```

---

## Incident Response

### Security Incident Response Plan

\*\*1. Detection\*\*

- User reports suspicious behavior

- Automated security scan detects vulnerability

- Dependency audit reveals CVE

\*\*2. Assessment\*\*

- Severity: Critical | High | Medium | Low

- Impact: Data breach | Code execution | DoS | Information disclosure

- Affected versions

\*\*3. Containment\*\*

- Immediate: Disable affected feature (if possible)

- Short-term: Release hotfix

- Long-term: Architectural fix

\*\*4. Communication\*\*

- Notify users via in-app notification

- Publish security advisory

- Update documentation

\*\*5. Recovery\*\*

- Release patched version

- Provide migration guide

- Monitor for exploitation

\*\*6. Post-Incident\*\*

- Root cause analysis

- Update security practices

- Add regression tests

---

### Vulnerability Disclosure Policy

```markdown

# Security Vulnerability Disclosure

## Reporting

If you discover a security vulnerability, please email:

security@transcriptionsuite.com

Please include:

- Description of vulnerability

- Steps to reproduce

- Affected versions

- Suggested fix (optional)

## Response Timeline

- \*\*24 hours\*\*: Initial acknowledgment

- \*\*7 days\*\*: Severity assessment

- \*\*30 days\*\*: Patch development

- \*\*90 days\*\*: Public disclosure (coordinated)

## Scope

In scope:

- Code execution vulnerabilities

- Privilege escalation

- Data exfiltration

- Path traversal

Out of scope:

- Social engineering

- Physical access attacks

- Known issues in dependencies (report to upstream)

## Recognition

We maintain a Hall of Fame for security researchers who responsibly disclose vulnerabilities.

```

---

## Security Checklist

### Development Checklist

\*\*Before Every Commit:\*\*

- [ ] No hardcoded secrets or API keys

- [ ] All user input validated

- [ ] SQL queries parameterized (no string concatenation)

- [ ] File paths validated (no path traversal)

- [ ] External commands use argument lists (no shell=True)

- [ ] No sensitive data in logs

- [ ] No console.log in production code

\*\*Before Every Release:\*\*

- [ ] Dependency audit passed (no high/critical CVEs)

- [ ] Security scan passed (Snyk, npm audit, safety)

- [ ] No network calls except localhost (verified with network monitor)

- [ ] All data stored locally (verified file paths)

- [ ] CSP configured correctly (Tauri)

- [ ] File permissions correct (user-only access)

- [ ] Logs sanitized (no PII)

- [ ] Error messages don't leak internals

---

### Security Testing Checklist

\*\*Input Validation:\*\*

- [ ] Tested with long strings (>10,000 chars)

- [ ] Tested with special characters (', ", <, >, \, etc.)

- [ ] Tested with null bytes (\0)

- [ ] Tested with Unicode characters (emoji, RTL, etc.)

- [ ] Tested with path traversal attempts (../, ..\)

\*\*File Handling:\*\*

- [ ] Tested with large files (>2GB)

- [ ] Tested with corrupted files

- [ ] Tested with files with wrong extensions

- [ ] Tested with symlinks

- [ ] Tested with files in restricted directories

\*\*Offline Verification:\*\*

- [ ] Application works with network disabled

- [ ] No error dialogs about network issues

- [ ] Network monitor shows zero external calls

- [ ] All features functional offline

---

### Privacy Audit Checklist

\*\*Data Collection:\*\*

- [ ] No telemetry code present

- [ ] No analytics libraries included

- [ ] No crash reporting to external services

- [ ] No update checks without consent

\*\*Data Storage:\*\*

- [ ] All data in documented local directory

- [ ] No data in temp folders (or cleaned on exit)

- [ ] No data in registry beyond installer info

- [ ] No data in shared locations

\*\*Transparency:\*\*

- [ ] Privacy policy clearly states "no data collection"

- [ ] User can see exactly where data is stored

- [ ] Source code available for audit (future open-source)

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: System architecture

- \*\*[07\_BACKEND\_ARCHITECTURE.md](07\_BACKEND\_ARCHITECTURE.md)\*\*: Backend security patterns

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: Secure coding standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Security testing

- \*\*[16\_DEPLOYMENT\_GUIDE.md](16\_DEPLOYMENT\_GUIDE.md)\*\*: Secure deployment

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*Security Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Privacy Officer\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Legal\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial security and privacy document |

---

\*\*End of Document 15: Security and Privacy\*\*

# Document 16 of 20: Deployment Guide

---

# 16\_DEPLOYMENT\_GUIDE.md

## Document Information

| Attribute | Value |

|-----------|-------|

| \*\*Document Version\*\* | 1.0 |

| \*\*Status\*\* | Draft → Approved |

| \*\*Owner\*\* | DevOps Lead |

| \*\*Last Updated\*\* | 2025-XX-XX |

| \*\*Approval Required From\*\* | DevOps Lead, Engineering Lead, QA Lead |

---

## Table of Contents

1. [Deployment Overview](#deployment-overview)

2. [Development Environment Setup](#development-environment-setup)

3. [Build Process](#build-process)

4. [Packaging](#packaging)

5. [Installer Creation](#installer-creation)

6. [Windows Deployment](#windows-deployment)

7. [Release Checklist](#release-checklist)

8. [Version Management](#version-management)

9. [Update Mechanism](#update-mechanism)

10. [Troubleshooting](#troubleshooting)

---

## Deployment Overview

### Deployment Architecture

```mermaid

graph LR

subgraph "Development"

Source[Source Code]

DevEnv[Dev Environment]

end

subgraph "Build Pipeline"

Build[Build Process]

Test[Test Suite]

Package[Package]

end

subgraph "Distribution"

Installer[Windows Installer]

GitHub[GitHub Releases]

Website[Download Page]

end

subgraph "User Machine"

Install[Installation]

AppData[AppData Folder]

Desktop[Desktop Shortcut]

end

Source --> DevEnv

DevEnv --> Build

Build --> Test

Test --> Package

Package --> Installer

Installer --> GitHub

Installer --> Website

Website --> Install

Install --> AppData

Install --> Desktop

```

---

### Deployment Targets

| Target | Platform | Architecture | Priority |

|--------|----------|--------------|----------|

| \*\*Windows 10\*\* | x64 | 64-bit | P0 (v1.0) |

| \*\*Windows 11\*\* | x64 | 64-bit | P0 (v1.0) |

| \*\*Linux\*\* | x64 | 64-bit | P2 (v1.2+) |

| \*\*macOS\*\* | ARM64, x64 | Apple Silicon, Intel | P2 (v1.2+) |

---

### Package Contents

\*\*Final Installer Includes:\*\*

- Tauri application executable

- Bundled Python runtime (embedded)

- FastAPI backend (PyInstaller bundle)

- Whisper base model (pre-downloaded)

- FFmpeg binaries (bundled)

- SQLite (bundled with Python)

- Required DLLs and dependencies

- Desktop shortcut

- Start menu entry

- Uninstaller

\*\*Estimated Installer Size:\*\* 400-600 MB (with base Whisper model)

---

## Development Environment Setup

### Prerequisites

\*\*Required Software:\*\*

| Software | Version | Purpose |

|----------|---------|---------|

| \*\*Node.js\*\* | 18.x LTS or 20.x | Frontend build |

| \*\*npm\*\* | 9.x+ | Package management |

| \*\*Python\*\* | 3.10+ | Backend development |

| \*\*Rust\*\* | 1.70+ | Tauri compilation |

| \*\*Git\*\* | 2.x | Version control |

| \*\*Visual Studio Build Tools\*\* | 2019/2022 | C++ compilation (Windows) |

---

### Step-by-Step Setup

#### 1. Install Node.js and npm

```bash

# Download from https://nodejs.org/

# Verify installation

node --version # Should be v18.x or v20.x

npm --version # Should be v9.x+

```

---

#### 2. Install Python

```bash

# Download from https://python.org/

# Make sure to check "Add Python to PATH"

# Verify installation

python --version # Should be 3.10+

pip --version

```

---

#### 3. Install Rust

```bash

# Download from https://rustup.rs/

# Or use installer: https://forge.rust-lang.org/infra/other-installation-methods.html

# Verify installation

rustc --version

cargo --version

```

---

#### 4. Install Visual Studio Build Tools (Windows)

```bash

# Download Visual Studio Build Tools 2022

# https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022

# Required components:

# - MSVC v142+ (latest)

# - Windows 10 SDK (latest)

# - C++ CMake tools for Windows

```

---

#### 5. Clone Repository

```bash

git clone https://github.com/your-org/transcription-suite.git

cd transcription-suite

```

---

#### 6. Install Frontend Dependencies

```bash

cd frontend

npm install

# Install Tauri CLI

npm install -g @tauri-apps/cli

```

---

#### 7. Install Backend Dependencies

```bash

cd backend

python -m venv venv

# Activate virtual environment

# Windows:

venv\Scripts\activate

# Linux/Mac:

source venv/bin/activate

# Install dependencies

pip install -r requirements.txt

pip install -r requirements-dev.txt

```

---

#### 8. Download Whisper Models

```bash

# Run model download script

cd backend

python scripts/download\_models.py --model base

```

---

#### 9. Verify Setup

```bash

# Start backend (in backend directory)

uvicorn main:app --reload

# Start frontend (in frontend directory, new terminal)

npm run dev

# Should open at http://localhost:5173

```

---

## Build Process

### Build Configuration

\*\*Environment Variables:\*\*

```bash

# .env.production

NODE\_ENV=production

VITE\_API\_URL=http://127.0.0.1:8000

VITE\_APP\_VERSION=1.0.0

```

---

### Build Steps

#### 1. Clean Previous Builds

```bash

# Frontend

cd frontend

rm -rf dist/

rm -rf src-tauri/target/

# Backend

cd backend

rm -rf build/

rm -rf dist/

```

---

#### 2. Build Frontend

```bash

cd frontend

# Install dependencies

npm ci --production

# Build Vite app

npm run build

# Output: frontend/dist/

```

\*\*package.json scripts:\*\*

```json

{

"scripts": {

"dev": "vite",

"build": "tsc && vite build",

"preview": "vite preview",

"tauri": "tauri",

"tauri:dev": "tauri dev",

"tauri:build": "tauri build"

}

}

```

---

#### 3. Build Backend with PyInstaller

```bash

cd backend

# Activate virtual environment

source venv/bin/activate # Linux/Mac

# OR

venv\Scripts\activate # Windows

# Install PyInstaller

pip install pyinstaller

# Build backend executable

pyinstaller backend.spec

```

\*\*backend.spec:\*\*

```python

# backend/backend.spec

# -\*- mode: python ; coding: utf-8 -\*-

import sys

from pathlib import Path

block\_cipher = None

# Collect all backend modules

a = Analysis(

['main.py'],

pathex=[],

binaries=[],

datas=[

('models', 'models'), # Include Whisper models

],

hiddenimports=[

'uvicorn.logging',

'uvicorn.loops',

'uvicorn.loops.auto',

'uvicorn.protocols',

'uvicorn.protocols.http',

'uvicorn.protocols.http.auto',

'uvicorn.protocols.websockets',

'uvicorn.protocols.websockets.auto',

'uvicorn.lifespan',

'uvicorn.lifespan.on',

'faster\_whisper',

'ctranslate2',

],

hookspath=[],

hooksconfig={},

runtime\_hooks=[],

excludes=[],

win\_no\_prefer\_redirects=False,

win\_private\_assemblies=False,

cipher=block\_cipher,

noarchive=False,

)

pyz = PYZ(a.pure, a.zipped\_data, cipher=block\_cipher)

exe = EXE(

pyz,

a.scripts,

a.binaries,

a.zipfiles,

a.datas,

[],

name='transcription-backend',

debug=False,

bootloader\_ignore\_signals=False,

strip=False,

upx=True,

upx\_exclude=[],

runtime\_tmpdir=None,

console=False, # No console window

disable\_windowed\_traceback=False,

argv\_emulation=False,

target\_arch=None,

codesign\_identity=None,

entitlements\_file=None,

icon='../frontend/src-tauri/icons/icon.ico'

)

```

\*\*Output:\*\* `backend/dist/transcription-backend.exe`

---

#### 4. Build Tauri Application

```bash

cd frontend

# Build Tauri with bundled backend

npm run tauri build

```

\*\*tauri.conf.json (Build Configuration):\*\*

```json

{

"package": {

"productName": "Transcription Suite",

"version": "1.0.0"

},

"build": {

"beforeDevCommand": "npm run dev",

"beforeBuildCommand": "npm run build",

"devPath": "http://localhost:5173",

"distDir": "../dist",

"withGlobalTauri": false

},

"tauri": {

"bundle": {

"active": true,

"targets": ["msi", "nsis"],

"identifier": "com.transcriptionsuite.app",

"icon": [

"icons/32x32.png",

"icons/128x128.png",

"icons/128x128@2x.png",

"icons/icon.icns",

"icons/icon.ico"

],

"resources": [

"../../backend/dist/transcription-backend.exe",

"../../backend/models/\*\*/\*"

],

"externalBin": [

"resources/transcription-backend"

],

"windows": {

"certificateThumbprint": null,

"digestAlgorithm": "sha256",

"timestampUrl": "",

"wix": {

"language": "en-US"

}

}

}

}

}

```

\*\*Output:\*\*

- `frontend/src-tauri/target/release/bundle/msi/Transcription Suite\_1.0.0\_x64\_en-US.msi`

- `frontend/src-tauri/target/release/bundle/nsis/Transcription Suite\_1.0.0\_x64-setup.exe`

---

## Packaging

### Bundle Structure

\*\*Installed Application Structure:\*\*

```

C:\Program Files\Transcription Suite\

├── Transcription Suite.exe # Tauri application

├── resources\

│ ├── transcription-backend.exe # FastAPI backend

│ ├── models\

│ │ └── whisper-base\ # Bundled Whisper model

│ │ ├── model.bin

│ │ ├── config.json

│ │ └── vocabulary.txt

│ └── ffmpeg\

│ ├── ffmpeg.exe

│ └── ffprobe.exe

├── WebView2Loader.dll # Tauri dependency

└── unins000.exe # Uninstaller

```

---

### Resource Bundling

\*\*Backend Startup Script (Tauri Command):\*\*

```rust

// src-tauri/src/backend\_manager.rs

use std::process::{Command, Child};

use std::path::PathBuf;

pub struct BackendManager {

process: Option<Child>,

}

impl BackendManager {

pub fn new() -> Self {

BackendManager { process: None }

}

pub fn start(&mut self) -> Result<(), String> {

// Get resource path

let resource\_dir = std::env::current\_exe()

.map\_err(|e| e.to\_string())?

.parent()

.ok\_or("Failed to get parent directory")?

.join("resources");

let backend\_exe = resource\_dir.join("transcription-backend.exe");

if !backend\_exe.exists() {

return Err(format!("Backend not found at {:?}", backend\_exe));

}

// Start backend process

let child = Command::new(backend\_exe)

.current\_dir(resource\_dir)

.spawn()

.map\_err(|e| format!("Failed to start backend: {}", e))?;

self.process = Some(child);

// Wait for backend to be ready (poll localhost:8000)

self.wait\_for\_backend()?;

Ok(())

}

fn wait\_for\_backend(&self) -> Result<(), String> {

use std::thread;

use std::time::Duration;

for \_ in 0..30 { // 30 seconds timeout

thread::sleep(Duration::from\_secs(1));

if let Ok(\_) = reqwest::blocking::get("http://127.0.0.1:8000/api/health") {

return Ok(());

}

}

Err("Backend failed to start within timeout".to\_string())

}

pub fn stop(&mut self) {

if let Some(mut child) = self.process.take() {

let \_ = child.kill();

}

}

}

impl Drop for BackendManager {

fn drop(&mut self) {

self.stop();

}

}

```

---

## Installer Creation

### Windows Installer (NSIS)

\*\*NSIS Configuration:\*\*

```nsis

; installer/windows/installer.nsi

!define APP\_NAME "Transcription Suite"

!define APP\_VERSION "1.0.0"

!define PUBLISHER "Your Organization"

!define INSTALL\_DIR "$PROGRAMFILES64\${APP\_NAME}"

; Includes

!include "MUI2.nsh"

!include "x64.nsh"

; Installer attributes

Name "${APP\_NAME}"

OutFile "Transcription-Suite-Setup-${APP\_VERSION}.exe"

InstallDir "${INSTALL\_DIR}"

RequestExecutionLevel admin

; Modern UI Configuration

!define MUI\_ICON "icons\icon.ico"

!define MUI\_UNICON "icons\icon.ico"

!define MUI\_WELCOMEFINISHPAGE\_BITMAP "installer\banner.bmp"

!define MUI\_ABORTWARNING

; Pages

!insertmacro MUI\_PAGE\_WELCOME

!insertmacro MUI\_PAGE\_LICENSE "LICENSE.txt"

!insertmacro MUI\_PAGE\_DIRECTORY

!insertmacro MUI\_PAGE\_INSTFILES

!insertmacro MUI\_PAGE\_FINISH

!insertmacro MUI\_UNPAGE\_CONFIRM

!insertmacro MUI\_UNPAGE\_INSTFILES

; Languages

!insertmacro MUI\_LANGUAGE "English"

; Installer Section

Section "Install"

SetOutPath "$INSTDIR"

; Copy application files

File /r "bundle\\*.\*"

; Create shortcuts

CreateDirectory "$SMPROGRAMS\${APP\_NAME}"

CreateShortcut "$SMPROGRAMS\${APP\_NAME}\${APP\_NAME}.lnk" "$INSTDIR\Transcription Suite.exe"

CreateShortcut "$DESKTOP\${APP\_NAME}.lnk" "$INSTDIR\Transcription Suite.exe"

; Create uninstaller

WriteUninstaller "$INSTDIR\Uninstall.exe"

; Registry entries

WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP\_NAME}" "DisplayName" "${APP\_NAME}"

WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP\_NAME}" "UninstallString" "$INSTDIR\Uninstall.exe"

WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP\_NAME}" "DisplayIcon" "$INSTDIR\Transcription Suite.exe"

WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP\_NAME}" "Publisher" "${PUBLISHER}"

WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP\_NAME}" "DisplayVersion" "${APP\_VERSION}"

SectionEnd

; Uninstaller Section

Section "Uninstall"

; Remove files

Delete "$INSTDIR\\*.\*"

RMDir /r "$INSTDIR"

; Remove shortcuts

Delete "$SMPROGRAMS\${APP\_NAME}\${APP\_NAME}.lnk"

RMDir "$SMPROGRAMS\${APP\_NAME}"

Delete "$DESKTOP\${APP\_NAME}.lnk"

; Remove registry entries

DeleteRegKey HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP\_NAME}"

SectionEnd

```

---

### Code Signing (Optional but Recommended)

\*\*Sign Executables to Avoid Windows SmartScreen:\*\*

```bash

# Install signtool (part of Windows SDK)

# Obtain code signing certificate

# Sign executable

signtool sign /f "certificate.pfx" /p "password" /t "http://timestamp.digicert.com" "Transcription Suite.exe"

# Sign installer

signtool sign /f "certificate.pfx" /p "password" /t "http://timestamp.digicert.com" "Transcription-Suite-Setup-1.0.0.exe"

```

\*\*Certificate Options:\*\*

- \*\*EV Code Signing Certificate\*\* (Extended Validation): ~$300-500/year, instant SmartScreen reputation

- \*\*Standard Code Signing\*\*: ~$100-200/year, builds reputation over time

- \*\*Self-Signed\*\*: Free, but triggers SmartScreen warnings

---

## Windows Deployment

### Installation Process

\*\*User Installation Steps:\*\*

1. \*\*Download Installer\*\*

- From GitHub Releases or official website

- File: `Transcription-Suite-Setup-1.0.0.exe`

- Size: ~500 MB

2. \*\*Run Installer\*\*

- UAC prompt (requires admin rights for Program Files installation)

- Welcome screen

- License agreement

- Choose installation directory (default: `C:\Program Files\Transcription Suite`)

- Installation progress bar

- Finish

3. \*\*First Launch\*\*

- Desktop shortcut or Start menu

- Initial setup wizard (optional)

- Choose default Whisper model

- Set autosave interval

- Theme preference

- Application ready to use

---

### Post-Installation File Structure

```

# Application Files

C:\Program Files\Transcription Suite\

├── Transcription Suite.exe

├── resources\

│ ├── transcription-backend.exe

│ └── models\whisper-base\

└── Uninstall.exe

# User Data (per-user)

C:\Users\{Username}\AppData\Local\TranscriptionSuite\

├── user.db # SQLite database

├── settings.json # User preferences

├── projects\ # Project files

│ └── project\_1\

│ └── autosave.json

├── exports\ # Exported documents

├── logs\ # Application logs

│ └── app.log

└── models\ # Additional downloaded models

├── whisper-small\

└── whisper-medium\

# Start Menu

C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Transcription Suite\

└── Transcription Suite.lnk

# Desktop

C:\Users\{Username}\Desktop\

└── Transcription Suite.lnk

```

---

### Uninstallation Process

\*\*Uninstaller Behavior:\*\*

1. \*\*Remove Application Files\*\*

- Delete `C:\Program Files\Transcription Suite\`

- Remove Start Menu shortcuts

- Remove Desktop shortcut

2. \*\*Preserve User Data (Default)\*\*

- Keep `AppData\Local\TranscriptionSuite\`

- Prompt user: "Keep your projects and settings?"

- If user chooses "Remove all data", delete AppData folder

3. \*\*Registry Cleanup\*\*

- Remove uninstall registry keys

- Remove file associations (if added in future)

---

## Release Checklist

### Pre-Release Checklist

#### Code Quality

- [ ] All unit tests passing

- [ ] All integration tests passing

- [ ] All E2E tests passing

- [ ] Code review completed

- [ ] No `console.log` or debug code

- [ ] No TODO comments without GitHub issues

- [ ] Linting passes (ESLint, Pylint)

- [ ] Type checking passes (TypeScript, mypy)

#### Security

- [ ] Dependency audit passed (no high/critical vulnerabilities)

- [ ] Network activity verified (zero external calls)

- [ ] Code signing completed (if applicable)

- [ ] Security review completed

- [ ] Privacy policy reviewed

#### Documentation

- [ ] README updated

- [ ] Changelog updated (version, features, fixes)

- [ ] User guide updated

- [ ] API documentation updated

- [ ] Release notes drafted

#### Build Verification

- [ ] Clean build on fresh machine

- [ ] Installer tested on Windows 10

- [ ] Installer tested on Windows 11

- [ ] Uninstaller tested

- [ ] Upgrade from previous version tested (if applicable)

#### Functional Testing

- [ ] Audio import works (all supported formats)

- [ ] Transcription completes successfully

- [ ] Transcript editing functional

- [ ] Audio-transcript sync accurate

- [ ] Export to DOCX works

- [ ] Unicode rendering correct (5+ languages tested)

- [ ] Large file handling (1+ hour audio)

- [ ] Offline functionality verified

- [ ] Autosave recovery works

#### Performance

- [ ] Startup time <5 seconds

- [ ] Transcription speed meets benchmarks

- [ ] UI remains responsive during transcription

- [ ] Memory usage acceptable (<2GB during transcription)

- [ ] No memory leaks detected

---

### Build Automation Script

```bash

#!/bin/bash

# scripts/build-release.sh

set -e # Exit on error

VERSION="1.0.0"

echo "Building Transcription Suite v${VERSION}..."

# 1. Clean previous builds

echo "Cleaning previous builds..."

rm -rf frontend/dist

rm -rf frontend/src-tauri/target/release

rm -rf backend/dist

rm -rf backend/build

# 2. Install dependencies

echo "Installing frontend dependencies..."

cd frontend

npm ci --production

echo "Installing backend dependencies..."

cd ../backend

pip install -r requirements.txt

pip install pyinstaller

# 3. Run tests

echo "Running tests..."

cd ../backend

pytest tests/

cd ../frontend

npm run test

# 4. Build backend

echo "Building backend..."

cd ../backend

pyinstaller backend.spec

# 5. Build frontend + Tauri

echo "Building Tauri application..."

cd ../frontend

npm run tauri build

# 6. Copy artifacts

echo "Copying build artifacts..."

mkdir -p ../release

cp src-tauri/target/release/bundle/msi/\*.msi ../release/

cp src-tauri/target/release/bundle/nsis/\*-setup.exe ../release/

# 7. Generate checksums

echo "Generating checksums..."

cd ../release

sha256sum \* > SHA256SUMS.txt

echo "Build complete! Artifacts in ./release/"

ls -lh

```

---

### Release Process

\*\*1. Version Bump\*\*

```bash

# Update version in all files

# package.json

# tauri.conf.json

# backend/\_\_version\_\_.py

# Cargo.toml

git commit -am "Bump version to 1.0.0"

git tag -a v1.0.0 -m "Release v1.0.0"

git push origin main --tags

```

\*\*2. Build Release\*\*

```bash

# Run build script

./scripts/build-release.sh

```

\*\*3. Create GitHub Release\*\*

```bash

# Using GitHub CLI

gh release create v1.0.0 \

--title "Transcription Suite v1.0.0" \

--notes-file RELEASE\_NOTES.md \

release/Transcription-Suite-Setup-1.0.0.exe \

release/SHA256SUMS.txt

```

\*\*4. Upload to Website\*\*

```bash

# Upload to download server

scp release/\* user@downloadserver:/var/www/downloads/v1.0.0/

```

\*\*5. Announce Release\*\*

- Update website download page

- Post announcement (blog, social media)

- Notify users (email list, Discord, etc.)

---

## Version Management

### Semantic Versioning

\*\*Format:\*\* `MAJOR.MINOR.PATCH`

- \*\*MAJOR\*\*: Breaking changes (API changes, incompatible data format)

- \*\*MINOR\*\*: New features (backward compatible)

- \*\*PATCH\*\*: Bug fixes (backward compatible)

\*\*Examples:\*\*

- `1.0.0` → Initial release

- `1.0.1` → Bug fix (transcription progress not updating)

- `1.1.0` → New feature (SRT export added)

- `2.0.0` → Breaking change (database schema change requiring migration)

---

### Version Files

\*\*package.json:\*\*

```json

{

"name": "transcription-suite",

"version": "1.0.0"

}

```

\*\*tauri.conf.json:\*\*

```json

{

"package": {

"version": "1.0.0"

}

}

```

\*\*backend/\_\_version\_\_.py:\*\*

```python

\_\_version\_\_ = "1.0.0"

\_\_build\_\_ = "20250116"

```

\*\*Cargo.toml:\*\*

```toml

[package]

name = "transcription-suite"

version = "1.0.0"

```

---

## Update Mechanism

### Current State (v1.0)

\*\*No Auto-Update\*\*

- User manually downloads new version

- Installer detects existing installation

- Offers upgrade (preserves user data)

---

### Future Update System (v1.1+)

\*\*Manual Update Check:\*\*

```typescript

// frontend/src/services/updateService.ts

export async function checkForUpdates(): Promise<UpdateInfo | null> {

// Only check if user explicitly clicks "Check for Updates"

// No automatic checks without user consent

try {

const response = await fetch('https://api.transcriptionsuite.com/updates/latest');

const data = await response.json();

const currentVersion = '1.0.0';

if (compareVersions(data.version, currentVersion) > 0) {

return {

version: data.version,

releaseNotes: data.releaseNotes,

downloadUrl: data.downloadUrl,

};

}

return null; // No update available

} catch (error) {

// Fail silently (offline mode)

return null;

}

}

```

\*\*User-Initiated Update Flow:\*\*

1. User clicks "Check for Updates" in Settings

2. Application queries update server (if online)

3. If update available, show dialog with release notes

4. User clicks "Download"

5. Opens browser to download page

6. User runs new installer manually

---

## Troubleshooting

### Common Build Issues

#### Issue: PyInstaller fails to bundle backend

\*\*Error:\*\*

```

ModuleNotFoundError: No module named 'faster\_whisper'

```

\*\*Solution:\*\*

```bash

# Add to hiddenimports in backend.spec

hiddenimports=[

'faster\_whisper',

'ctranslate2',

'faster\_whisper.transcribe',

'faster\_whisper.vad',

]

```

---

#### Issue: Tauri build fails on Windows

\*\*Error:\*\*

```

error: linker `link.exe` not found

```

\*\*Solution:\*\*

```bash

# Install Visual Studio Build Tools

# Ensure "Desktop development with C++" workload is installed

# Restart terminal after installation

```

---

#### Issue: Frontend build runs out of memory

\*\*Error:\*\*

```

FATAL ERROR: Reached heap limit Allocation failed - JavaScript heap out of memory

```

\*\*Solution:\*\*

```bash

# Increase Node.js memory limit

export NODE\_OPTIONS="--max-old-space-size=4096"

npm run build

```

---

#### Issue: SQLite database locked

\*\*Error:\*\*

```

sqlite3.OperationalError: database is locked

```

\*\*Solution:\*\*

```python

# Ensure WAL mode is enabled

PRAGMA journal\_mode=WAL;

# Ensure proper connection pooling

# Set busy timeout

connection.execute("PRAGMA busy\_timeout = 5000")

```

---

### Deployment Issues

#### Issue: Application won't start after installation

\*\*Symptoms:\*\*

- Double-click icon, nothing happens

- No error message

\*\*Diagnosis:\*\*

```bash

# Run from command line to see errors

"C:\Program Files\Transcription Suite\Transcription Suite.exe"

# Check Windows Event Viewer

# Application Logs > Application

```

\*\*Common Causes:\*\*

- Missing Visual C++ Redistributable

- Antivirus blocking execution

- Corrupted installation

\*\*Solution:\*\*

```bash

# Install VC++ Redistributable

# https://aka.ms/vs/17/release/vc\_redist.x64.exe

# Add exception to antivirus

# Re-install application

```

---

#### Issue: Backend fails to start

\*\*Symptoms:\*\*

- Frontend loads but shows "Cannot connect to backend"

\*\*Diagnosis:\*\*

```bash

# Check if port 8000 is already in use

netstat -ano | findstr :8000

# Check backend logs

C:\Users\{User}\AppData\Local\TranscriptionSuite\logs\backend.log

```

\*\*Solution:\*\*

```bash

# Kill process using port 8000

taskkill /PID {PID} /F

# Or configure backend to use different port (future feature)

```

---

## Related Documents

- \*\*[03\_SYSTEM\_ARCHITECTURE.md](03\_SYSTEM\_ARCHITECTURE.md)\*\*: System architecture

- \*\*[13\_CODING\_STANDARDS.md](13\_CODING\_STANDARDS.md)\*\*: Code quality standards

- \*\*[14\_TESTING\_STRATEGY.md](14\_TESTING\_STRATEGY.md)\*\*: Testing before release

- \*\*[15\_SECURITY\_AND\_PRIVACY.md](15\_SECURITY\_AND\_PRIVACY.md)\*\*: Security considerations

- \*\*[20\_MASTER\_CHECKLIST.md](20\_MASTER\_CHECKLIST.md)\*\*: Complete release checklist

---

## Approval & Sign-off

| Role | Name | Signature | Date |

|------|------|-----------|------|

| \*\*DevOps Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Engineering Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*QA Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

| \*\*Security Lead\*\* | [Name] | \_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_ |

---

## Document History

| Version | Date | Author | Changes |

|---------|------|--------|---------|

| 1.0 | 2025-XX-XX | AI Development Team | Initial deployment guide |

---

\*\*End of Document 16: Deployment Guide\*\*

This comprehensive deployment guide covers the complete process from development environment setup through production release, including build automation, packaging, installation, and troubleshooting.

**We have completed 16 of 20 documents. Remaining (4 critical documents):**

1. **AI Development Playbook** *(THE MOST CRITICAL - guides AI agents)*
2. Project Roadmap
3. Task Breakdown *(atomized implementation tasks)*
4. Master Checklist

Document 17 (AI Development Playbook) is the most important document for ensuring AI agents can successfully build this project. It will include:

* How to interpret these documents
* Step-by-step implementation workflow
* Prompt templates for AI agents
* Code generation guidelines
* Verification procedures
* Common pitfalls and how to avoid them

Shall I continue with Document 17: AI Development Playbook?