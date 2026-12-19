"""Akses data tabel `tasks`."""

import sqlite3
from typing import Optional

from backend.models import Task

_SELECT_TASK = """
    SELECT
        t.id,
        t.course_id,
        c.name AS course_name,
        c.color AS course_color,
        t.title,
        t.notes,
        t.weight,
        t.assessment_type,
        t.source_url,
        t.due_at,
        t.status,
        t.completed_at,
        (SELECT COUNT(*) FROM task_references r WHERE r.task_id = t.id) AS ref_count
    FROM tasks t
    JOIN courses c ON c.id = t.course_id
"""


def _to_task(row: sqlite3.Row) -> Task:
    return Task(
        id=row["id"],
        course_id=row["course_id"],
        course_name=row["course_name"],
        course_color=row["course_color"],
        title=row["title"],
        notes=row["notes"] or "",
        due_at=row["due_at"],
        status=row["status"],
        completed_at=row["completed_at"],
        ref_count=row["ref_count"],
        weight=float(row["weight"] or 0.0),
        assessment_type=row["assessment_type"] or "Tugas",
        source_url=row["source_url"] or "",
    )


def list_filtered(
    conn: sqlite3.Connection,
    course_id: Optional[int] = None,
    status: Optional[str] = None,
    search_text: Optional[str] = None,
) -> list[Task]:
    clauses = []
    params: list = []
    if course_id is not None:
        clauses.append("t.course_id = ?")
        params.append(course_id)
    if status is not None:
        clauses.append("t.status = ?")
        params.append(status)
    if search_text:
        pattern = f"%{search_text.lower()}%"
        clauses.append("(lower(t.title) LIKE ? OR lower(t.notes) LIKE ?)")
        params.extend([pattern, pattern])

    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = conn.execute(
        f"""
        {_SELECT_TASK}
        {where_sql}
        ORDER BY t.status = 'Completed', t.due_at IS NULL, t.due_at, t.id
        """,
        params,
    ).fetchall()
    return [_to_task(r) for r in rows]


def get_by_id(conn: sqlite3.Connection, task_id: int) -> Optional[Task]:
    row = conn.execute(f"{_SELECT_TASK} WHERE t.id = ?", (task_id,)).fetchone()
    return _to_task(row) if row else None


def count_all(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) AS n FROM tasks").fetchone()["n"]


def insert(
    conn: sqlite3.Connection,
    course_id: int,
    title: str,
    notes: str,
    due_at_iso: Optional[str],
    status: str = "To Do",
    completed_at_iso: Optional[str] = None,
    weight: float = 0.0,
    assessment_type: str = "Tugas",
    source_url: str = "",
) -> int:
    cur = conn.execute(
        """
        INSERT INTO tasks(
            course_id, title, notes, weight, assessment_type, source_url,
            due_at, status, completed_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (course_id, title, notes, weight, assessment_type, source_url, due_at_iso, status, completed_at_iso),
    )
    return int(cur.lastrowid)


def update(
    conn: sqlite3.Connection,
    task_id: int,
    course_id: int,
    title: str,
    notes: str,
    due_at_iso: Optional[str],
    weight: float = 0.0,
    assessment_type: str = "Tugas",
    source_url: str = "",
) -> int:
    cur = conn.execute(
        """
        UPDATE tasks
        SET course_id = ?, title = ?, notes = ?, weight = ?, assessment_type = ?, source_url = ?, due_at = ?
        WHERE id = ?
        """,
        (course_id, title, notes, weight, assessment_type, source_url, due_at_iso, task_id),
    )
    return cur.rowcount


def update_status(
    conn: sqlite3.Connection,
    task_id: int,
    status: str,
    now_utc_iso: str,
) -> int:
    cur = conn.execute(
        """
        UPDATE tasks
        SET status = ?,
            completed_at = CASE
                WHEN ? = 'Completed' THEN COALESCE(completed_at, ?)
                ELSE NULL
            END
        WHERE id = ?
        """,
        (status, status, now_utc_iso, task_id),
    )
    return cur.rowcount


def delete(conn: sqlite3.Connection, task_id: int) -> int:
    cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return cur.rowcount


def delete_all(conn: sqlite3.Connection) -> int:
    return conn.execute("DELETE FROM tasks").rowcount
