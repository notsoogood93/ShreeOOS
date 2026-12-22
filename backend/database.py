"""SQLite database bootstrap and migrations.

WAL mode + busy timeout are set once here so every connection inherits them.
Schema evolves via the schema_version table: migrate_to() applies pending
migrations in order; each migration is idempotent.
"""
from __future__ import annotations

import sqlite3

from config import settings
from utils.logger import get_logger

logger = get_logger(__name__)

_SCHEMA_V1 = """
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
    project_id TEXT,
    language TEXT,
    detected_language TEXT,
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
    confidence REAL,
    FOREIGN KEY (transcript_id) REFERENCES transcripts(id) ON DELETE CASCADE
);
"""

_SCHEMA_V2 = """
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
CREATE INDEX IF NOT EXISTS idx_transcription_jobs_status ON transcription_jobs(status);
"""


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(str(settings.db_path))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute(f"PRAGMA busy_timeout={settings.busy_timeout_ms}")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def _current_version(conn: sqlite3.Connection) -> int:
    row = conn.execute("SELECT version FROM schema_version").fetchone()
    return int(row[0]) if row else 0


def _set_version(conn: sqlite3.Connection, version: int) -> None:
    conn.execute("DELETE FROM schema_version")
    conn.execute("INSERT INTO schema_version (version) VALUES (?)", (version,))


def _migrate_to_1(conn: sqlite3.Connection) -> None:
    conn.executescript(_SCHEMA_V1)
    _set_version(conn, 1)


def _migrate_to_2(conn: sqlite3.Connection) -> None:
    conn.executescript(_SCHEMA_V2)
    _set_version(conn, 2)


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(_SCHEMA_V1)  # ensure base tables exist
        current = _current_version(conn)
        if current < 1:
            _migrate_to_1(conn)
            current = 1
        if current < 2:
            _migrate_to_2(conn)
            current = 2
    logger.info("Database initialized at %s (schema v%d)", settings.db_path, current)
