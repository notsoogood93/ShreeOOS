"""SQLite database bootstrap.

WAL mode + busy timeout are set once here so every connection inherits them.

Schema versioning: every init checks the recorded version and runs the
migrations for anything behind. Migrations are idempotent and additive —
no data is lost or rewritten by them.
"""
from __future__ import annotations

import sqlite3

from config import settings
from utils.logger import get_logger

logger = get_logger(__name__)

SCHEMA_V1 = """
CREATE TABLE IF NOT EXISTS schema_version (
    version INTEGER PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS projects (
    id TEXT PRIMARY KEY,
    audio_path TEXT NOT NULL,
    name TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS transcripts (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL,
    language TEXT,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS words (
    id TEXT PRIMARY KEY,
    transcript_id TEXT NOT NULL,
    start REAL NOT NULL,
    end REAL NOT NULL,
    text TEXT NOT NULL,
    confidence REAL
);
"""

SCHEMA_V2 = """
CREATE TABLE IF NOT EXISTS transcription_jobs (
    id TEXT PRIMARY KEY,
    audio_path TEXT NOT NULL,
    name TEXT,
    status TEXT NOT NULL DEFAULT 'queued',
    progress REAL NOT NULL DEFAULT 0.0,
    detected_language TEXT,
    duration_seconds REAL,
    segments_count INTEGER NOT NULL DEFAULT 0,
    words_count INTEGER NOT NULL DEFAULT 0,
    error TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_transcription_jobs_status ON transcription_jobs (status);
"""

SCHEMA_V3 = """
CREATE TABLE IF NOT EXISTS segments (
    id TEXT PRIMARY KEY,
    transcript_id TEXT NOT NULL,
    segment_index INTEGER NOT NULL,
    start_time REAL NOT NULL,
    end_time REAL NOT NULL,
    text_content TEXT NOT NULL,
    avg_confidence REAL,
    word_count INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    UNIQUE (transcript_id, segment_index),
    CHECK (start_time >= 0),
    CHECK (end_time >= start_time),
    CHECK (word_count >= 0)
);
CREATE INDEX IF NOT EXISTS idx_segments_transcript_id ON segments (transcript_id);
CREATE INDEX IF NOT EXISTS idx_segments_start_time ON segments (transcript_id, start_time);
CREATE INDEX IF NOT EXISTS idx_segments_index ON segments (transcript_id, segment_index);
CREATE INDEX IF NOT EXISTS idx_words_transcript_start ON words (transcript_id, start);
"""

SCHEMA_VERSION = 3


def _get_version(conn: sqlite3.Connection) -> int:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS schema_version (version INTEGER PRIMARY KEY)"
    )
    row = conn.execute("SELECT version FROM schema_version").fetchone()
    return row[0] if row else 0


def _migrate_to_1(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA_V1)
    conn.execute("INSERT INTO schema_version (version) VALUES (1)")


def _migrate_to_2(conn: sqlite3.Connection) -> None:
    # Rebuild transcripts: v1 had project_id NOT NULL and no detected_language.
    # v2 makes project_id optional (no real projects yet) and adds detected_language.
    conn.executescript(SCHEMA_V2)
    columns = [r[1] for r in conn.execute("PRAGMA table_info(transcripts)").fetchall()]
    if "detected_language" not in columns:
        conn.executescript(
            """
            CREATE TABLE transcripts_new (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                language TEXT,
                detected_language TEXT,
                status TEXT NOT NULL DEFAULT 'pending',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            INSERT INTO transcripts_new (id, project_id, language, detected_language, status,
                created_at, updated_at)
                SELECT id, project_id, language, NULL, status, created_at, updated_at FROM transcripts;
            DROP TABLE transcripts;
            ALTER TABLE transcripts_new RENAME TO transcripts;
            """
        )
    conn.execute("UPDATE schema_version SET version = 2")


def _migrate_to_3(conn: sqlite3.Connection) -> None:
    """Add word-level segmentation and job language/model controls (additive)."""
    conn.executescript(SCHEMA_V3)

    job_cols = [r[1] for r in conn.execute("PRAGMA table_info(transcription_jobs)").fetchall()]
    for name, ddl in (
        ("model_size", "ALTER TABLE transcription_jobs ADD COLUMN model_size TEXT NOT NULL DEFAULT 'tiny'"),
        ("language", "ALTER TABLE transcription_jobs ADD COLUMN language TEXT NOT NULL DEFAULT 'auto'"),
        ("translate", "ALTER TABLE transcription_jobs ADD COLUMN translate INTEGER NOT NULL DEFAULT 0"),
    ):
        if name not in job_cols:
            conn.execute(ddl)

    word_cols = [r[1] for r in conn.execute("PRAGMA table_info(words)").fetchall()]
    for name, ddl in (
        ("segment_index", "ALTER TABLE words ADD COLUMN segment_index INTEGER"),
        ("word_index", "ALTER TABLE words ADD COLUMN word_index INTEGER"),
    ):
        if name not in word_cols:
            conn.execute(ddl)

    conn.execute("UPDATE schema_version SET version = 3")


def _set_version(conn: sqlite3.Connection, version: int) -> None:
    row = conn.execute("SELECT version FROM schema_version").fetchone()
    if row is None:
        conn.execute("INSERT INTO schema_version (version) VALUES (?)", (version,))
    else:
        conn.execute("UPDATE schema_version SET version = ?", (version,))


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(str(settings.db_path))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute(f"PRAGMA busy_timeout={settings.busy_timeout_ms}")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db() -> None:
    with get_conn() as conn:
        version = _get_version(conn)
        if version == 0:
            _migrate_to_1(conn)
            version = 1
        if version < 2:
            _migrate_to_2(conn)
            version = 2
        if version < 3:
            _migrate_to_3(conn)
            version = 3
        _set_version(conn, version)
    logger.info("Database initialized at %s (schema v%d)", settings.db_path, version)
