"""Manajemen koneksi SQLite, transaksi atomik, dan migrasi skema."""

import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

from backend import config


def get_database_path(db_path=None) -> Path:
    return Path(db_path) if db_path is not None else Path(config.DATABASE)


def connect(db_path=None) -> sqlite3.Connection:
    path = get_database_path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=10.0, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


@contextmanager
def readonly_connection(db_path=None):
    with closing(connect(db_path)) as conn:
        yield conn


@contextmanager
def transaction(db_path=None):
    """Context manager transaksi atomik eksplisit (BEGIN IMMEDIATE ... COMMIT/ROLLBACK)."""
    with closing(connect(db_path)) as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
        else:
            if conn.in_transaction:
                conn.execute("COMMIT")


def _table_columns(conn: sqlite3.Connection, table_name: str) -> set[str]:
    return {row["name"] for row in conn.execute(f"PRAGMA table_info({table_name})")}


def initialize(db_path=None) -> None:
    """Inisialisasi skema, jalankan migrasi aditif aman, dan seed mata kuliah dasar."""
    with transaction(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS meta (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                identifier TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                created_at TEXT NOT NULL,
                last_login_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                color TEXT NOT NULL DEFAULT '#2F7A57'
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                course_id INTEGER NOT NULL REFERENCES courses(id),
                title TEXT NOT NULL CHECK (length(trim(title)) > 0),
                notes TEXT NOT NULL DEFAULT '',
                weight REAL NOT NULL DEFAULT 0 CHECK (weight >= 0 AND weight <= 100),
                assessment_type TEXT NOT NULL DEFAULT 'Tugas',
                source_url TEXT NOT NULL DEFAULT '',
                due_at TEXT,
                status TEXT NOT NULL DEFAULT 'To Do'
                    CHECK (status IN ('To Do', 'In Progress', 'Completed')),
                completed_at TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS materials (
                id INTEGER PRIMARY KEY,
                course_id INTEGER NOT NULL REFERENCES courses(id),
                title TEXT NOT NULL CHECK (length(trim(title)) > 0),
                filename TEXT NOT NULL DEFAULT '',
                file_size_bytes INTEGER NOT NULL DEFAULT 0,
                page_count INTEGER NOT NULL DEFAULT 1,
                sample_page INTEGER NOT NULL DEFAULT 1,
                sample_quote TEXT NOT NULL DEFAULT '',
                study_status TEXT NOT NULL DEFAULT 'Belum dibuka',
                can_index INTEGER NOT NULL DEFAULT 1,
                is_sample INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS material_chunks (
                id INTEGER PRIMARY KEY,
                material_id INTEGER NOT NULL REFERENCES materials(id) ON DELETE CASCADE,
                page_number INTEGER NOT NULL CHECK (page_number >= 1),
                chunk_index INTEGER NOT NULL DEFAULT 0,
                content TEXT NOT NULL CHECK (length(trim(content)) > 0)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS task_references (
                id INTEGER PRIMARY KEY,
                task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
                material_id INTEGER REFERENCES materials(id) ON DELETE SET NULL,
                material_title TEXT NOT NULL,
                course_name TEXT NOT NULL,
                page_number INTEGER NOT NULL,
                quote TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(task_id, material_title, page_number, quote)
            )
        """)

        # Migrasi aditif untuk basis data SQLite versi lama
        if "color" not in _table_columns(conn, "courses"):
            conn.execute("ALTER TABLE courses ADD COLUMN color TEXT NOT NULL DEFAULT '#2F7A57'")

        task_cols = _table_columns(conn, "tasks")
        if "notes" not in task_cols:
            conn.execute("ALTER TABLE tasks ADD COLUMN notes TEXT NOT NULL DEFAULT ''")
        if "weight" not in task_cols:
            conn.execute("ALTER TABLE tasks ADD COLUMN weight REAL NOT NULL DEFAULT 0")
        if "assessment_type" not in task_cols:
            conn.execute("ALTER TABLE tasks ADD COLUMN assessment_type TEXT NOT NULL DEFAULT 'Tugas'")
        if "source_url" not in task_cols:
            conn.execute("ALTER TABLE tasks ADD COLUMN source_url TEXT NOT NULL DEFAULT ''")

        mat_cols = _table_columns(conn, "materials")
        if "file_size_bytes" not in mat_cols:
            conn.execute("ALTER TABLE materials ADD COLUMN file_size_bytes INTEGER NOT NULL DEFAULT 0")
        if "study_status" not in mat_cols:
            conn.execute("ALTER TABLE materials ADD COLUMN study_status TEXT NOT NULL DEFAULT 'Belum dibuka'")
        if "can_index" not in mat_cols:
            conn.execute("ALTER TABLE materials ADD COLUMN can_index INTEGER NOT NULL DEFAULT 1")

        # Indeks untuk mempercepat filter dan pengurutan
        conn.execute("CREATE INDEX IF NOT EXISTS idx_tasks_course_status ON tasks(course_id, status)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_materials_course ON materials(course_id)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_material_chunks_mat_page ON material_chunks(material_id, page_number)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_task_refs_task ON task_references(task_id)")

        conn.executemany(
            "INSERT OR IGNORE INTO courses(name, color) VALUES (?, ?)",
            [
                ("PPPTIK", config.COURSE_COLORS["PPPTIK"]),
                ("Basis Data", config.COURSE_COLORS["Basis Data"]),
            ],
        )
        for name, color in config.COURSE_COLORS.items():
            conn.execute(
                "UPDATE courses SET color = ? WHERE name = ? AND color = ?",
                (color, name, config.DEFAULT_COURSE_COLOR),
            )
