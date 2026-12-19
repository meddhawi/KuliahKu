"""Akses data tabel `task_references`."""

import sqlite3
from typing import Optional

from backend.models import TaskReference


def _to_reference(row: sqlite3.Row) -> TaskReference:
    return TaskReference(
        id=row["id"],
        task_id=row["task_id"],
        material_id=row["material_id"],
        course_name=row["course_name"],
        material_title=row["material_title"],
        page_number=row["page_number"],
        quote=row["quote"],
        created_at=row["created_at"],
    )


def list_for_task(conn: sqlite3.Connection, task_id: int) -> list[TaskReference]:
    rows = conn.execute(
        """
        SELECT id, task_id, material_id, course_name, material_title, page_number, quote, created_at
        FROM task_references
        WHERE task_id = ?
        ORDER BY id DESC
        """,
        (task_id,),
    ).fetchall()
    return [_to_reference(r) for r in rows]


def insert_ignore(
    conn: sqlite3.Connection,
    task_id: int,
    material_id: Optional[int],
    course_name: str,
    material_title: str,
    page_number: int,
    quote: str,
    created_at_iso: str,
) -> bool:
    cur = conn.execute(
        """
        INSERT OR IGNORE INTO task_references(
            task_id, material_id, course_name, material_title, page_number, quote, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (task_id, material_id, course_name, material_title, page_number, quote, created_at_iso),
    )
    return cur.rowcount > 0


def delete(conn: sqlite3.Connection, ref_id: int) -> int:
    cur = conn.execute("DELETE FROM task_references WHERE id = ?", (ref_id,))
    return cur.rowcount


def delete_all(conn: sqlite3.Connection) -> int:
    return conn.execute("DELETE FROM task_references").rowcount
