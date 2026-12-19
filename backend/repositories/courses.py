"""Akses data tabel `courses`."""

import sqlite3
from typing import Optional

from backend.models import Course, CourseStats

COURSE_ORDER_SQL = """
    CASE {alias}name
        WHEN 'PPPTIK' THEN 1
        WHEN 'Machine Learning' THEN 2
        WHEN 'Basis Data' THEN 3
        WHEN 'Deep Learning' THEN 4
        ELSE 5
    END,
    {alias}name COLLATE NOCASE
"""


def _to_course(row: sqlite3.Row) -> Course:
    return Course(id=row["id"], name=row["name"], color=row["color"])


def list_all(conn: sqlite3.Connection) -> list[Course]:
    order = COURSE_ORDER_SQL.format(alias="")
    rows = conn.execute(f"SELECT id, name, color FROM courses ORDER BY {order}").fetchall()
    return [_to_course(r) for r in rows]


def get_by_id(conn: sqlite3.Connection, course_id: int) -> Optional[Course]:
    row = conn.execute(
        "SELECT id, name, color FROM courses WHERE id = ?",
        (course_id,),
    ).fetchone()
    return _to_course(row) if row else None


def get_by_name(conn: sqlite3.Connection, name: str) -> Optional[Course]:
    row = conn.execute(
        "SELECT id, name, color FROM courses WHERE name = ? COLLATE NOCASE",
        (name,),
    ).fetchone()
    return _to_course(row) if row else None


def list_stats(conn: sqlite3.Connection) -> list[CourseStats]:
    order = COURSE_ORDER_SQL.format(alias="c.")
    rows = conn.execute(f"""
        SELECT
            c.id,
            c.name,
            c.color,
            COUNT(DISTINCT t.id) AS total_tasks,
            COUNT(DISTINCT CASE WHEN t.status = 'Completed' THEN t.id END) AS completed_tasks,
            COUNT(DISTINCT m.id) AS material_count
        FROM courses c
        LEFT JOIN tasks t ON t.course_id = c.id
        LEFT JOIN materials m ON m.course_id = c.id
        GROUP BY c.id, c.name, c.color
        ORDER BY {order}
    """).fetchall()
    return [
        CourseStats(
            id=r["id"],
            name=r["name"],
            color=r["color"],
            total_tasks=r["total_tasks"],
            completed_tasks=r["completed_tasks"],
            material_count=r["material_count"],
        )
        for r in rows
    ]


def count_dependencies(conn: sqlite3.Connection, course_id: int) -> tuple[int, int]:
    task_count = conn.execute("SELECT COUNT(*) AS n FROM tasks WHERE course_id = ?", (course_id,)).fetchone()["n"]
    mat_count = conn.execute("SELECT COUNT(*) AS n FROM materials WHERE course_id = ?", (course_id,)).fetchone()["n"]
    return task_count, mat_count


def count_all(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) AS n FROM courses").fetchone()["n"]


def insert(conn: sqlite3.Connection, name: str, color: str) -> int:
    cur = conn.execute("INSERT INTO courses(name, color) VALUES (?, ?)", (name, color))
    return int(cur.lastrowid)


def insert_ignore(conn: sqlite3.Connection, name: str, color: str) -> int:
    conn.execute("INSERT OR IGNORE INTO courses(name, color) VALUES (?, ?)", (name, color))
    row = conn.execute("SELECT id FROM courses WHERE name = ?", (name,)).fetchone()
    return int(row["id"])


def update(conn: sqlite3.Connection, course_id: int, name: str, color: str) -> int:
    cur = conn.execute(
        "UPDATE courses SET name = ?, color = ? WHERE id = ?",
        (name, color, course_id),
    )
    return cur.rowcount


def delete(conn: sqlite3.Connection, course_id: int) -> int:
    cur = conn.execute("DELETE FROM courses WHERE id = ?", (course_id,))
    return cur.rowcount


def delete_all(conn: sqlite3.Connection) -> int:
    return conn.execute("DELETE FROM courses").rowcount
