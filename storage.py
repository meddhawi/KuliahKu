"""Penyimpanan lokal KuliahKu. Semua waktu dalam basis data menggunakan UTC."""

import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

DATABASE = Path(__file__).resolve().parent / "data" / "kuliahku.sqlite3"
STATUSES = ("To Do", "In Progress", "Completed")


def connect():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def initialize():
    with closing(connect()) as db, db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                course_id INTEGER NOT NULL REFERENCES courses(id),
                title TEXT NOT NULL CHECK (length(trim(title)) > 0),
                due_at TEXT,
                status TEXT NOT NULL DEFAULT 'To Do'
                    CHECK (status IN ('To Do', 'In Progress', 'Completed')),
                completed_at TEXT
            );
        """)
        db.executemany("INSERT OR IGNORE INTO courses(name) VALUES (?)",
                       [("PPPTIK",), ("Basis Data",)])


def courses():
    with closing(connect()) as db:
        return db.execute("SELECT id, name FROM courses ORDER BY name").fetchall()


def add_task(course_id, title, due_at=None):
    if not title.strip():
        raise ValueError("Isi judul tugas terlebih dahulu.")
    if due_at is not None and due_at.utcoffset() is None:
        raise ValueError("Tenggat perlu zona waktu.")
    due = due_at.astimezone(timezone.utc).isoformat() if due_at else None
    with closing(connect()) as db, db:
        db.execute("INSERT INTO tasks(course_id, title, due_at) VALUES (?, ?, ?)",
                   (course_id, title.strip(), due))


def tasks(course_id):
    with closing(connect()) as db:
        return db.execute("""
            SELECT id, title, due_at, status, completed_at FROM tasks
            WHERE course_id = ?
            ORDER BY status = 'Completed', due_at IS NULL, due_at, id
        """, (course_id,)).fetchall()


def set_status(task_id, status):
    if status not in STATUSES:
        raise ValueError("Status tugas tidak dikenal.")
    with closing(connect()) as db, db:
        db.execute("""
            UPDATE tasks SET status = ?, completed_at = CASE
                WHEN ? = 'Completed' THEN COALESCE(completed_at, ?)
                ELSE NULL END
            WHERE id = ?
        """, (status, status, datetime.now(timezone.utc).isoformat(), task_id))
