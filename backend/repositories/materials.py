"""Akses data tabel `materials`."""

import sqlite3
from typing import Optional

from backend.models import Material
from backend.repositories.courses import COURSE_ORDER_SQL

_SELECT_MATERIAL = """
    SELECT
        m.id,
        m.course_id,
        c.name AS course_name,
        c.color AS course_color,
        m.title,
        m.filename,
        m.file_size_bytes,
        m.page_count,
        m.sample_page,
        m.sample_quote,
        m.study_status,
        m.can_index,
        m.is_sample,
        m.created_at,
        (SELECT COUNT(*) FROM material_chunks mc WHERE mc.material_id = m.id) AS chunk_count
    FROM materials m
    JOIN courses c ON c.id = m.course_id
"""


def _to_material(row: sqlite3.Row) -> Material:
    return Material(
        id=row["id"],
        course_id=row["course_id"],
        course_name=row["course_name"],
        course_color=row["course_color"],
        title=row["title"],
        filename=row["filename"] or "",
        file_size_bytes=row["file_size_bytes"] or 0,
        page_count=row["page_count"],
        sample_page=row["sample_page"],
        sample_quote=row["sample_quote"] or "",
        is_sample=bool(row["is_sample"]),
        created_at=row["created_at"],
        study_status=row["study_status"] or "Belum dibuka",
        can_index=bool(row["can_index"]),
        chunk_count=int(row["chunk_count"] or 0),
    )


def list_by_course(conn: sqlite3.Connection, course_id: Optional[int] = None) -> list[Material]:
    where_sql = "WHERE m.course_id = ?" if course_id is not None else ""
    params = (course_id,) if course_id is not None else ()
    order = COURSE_ORDER_SQL.format(alias="c.")
    rows = conn.execute(
        f"{_SELECT_MATERIAL} {where_sql} ORDER BY {order}, m.id",
        params,
    ).fetchall()
    return [_to_material(r) for r in rows]


def get_by_id(conn: sqlite3.Connection, material_id: int) -> Optional[Material]:
    row = conn.execute(f"{_SELECT_MATERIAL} WHERE m.id = ?", (material_id,)).fetchone()
    return _to_material(row) if row else None


def count_all(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) AS n FROM materials").fetchone()["n"]


def insert(
    conn: sqlite3.Connection,
    course_id: int,
    title: str,
    filename: str,
    file_size_bytes: int,
    page_count: int,
    sample_page: int,
    sample_quote: str,
    is_sample: bool,
    created_at_iso: str,
    study_status: str = "Belum dibuka",
    can_index: bool = True,
) -> int:
    cur = conn.execute(
        """
        INSERT INTO materials(
            course_id, title, filename, file_size_bytes,
            page_count, sample_page, sample_quote, study_status, can_index,
            is_sample, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            course_id,
            title,
            filename,
            file_size_bytes,
            page_count,
            sample_page,
            sample_quote,
            study_status,
            1 if can_index else 0,
            1 if is_sample else 0,
            created_at_iso,
        ),
    )
    return int(cur.lastrowid)


def update(
    conn: sqlite3.Connection,
    material_id: int,
    course_id: int,
    title: str,
    page_count: int,
    sample_page: int,
    sample_quote: str,
    is_sample: bool,
    study_status: str = "Belum dibuka",
    can_index: bool = True,
) -> int:
    cur = conn.execute(
        """
        UPDATE materials
        SET course_id = ?, title = ?, page_count = ?, sample_page = ?,
            sample_quote = ?, study_status = ?, can_index = ?, is_sample = ?
        WHERE id = ?
        """,
        (
            course_id,
            title,
            page_count,
            sample_page,
            sample_quote,
            study_status,
            1 if can_index else 0,
            1 if is_sample else 0,
            material_id,
        ),
    )
    return cur.rowcount


def update_study_status(conn: sqlite3.Connection, material_id: int, study_status: str) -> int:
    cur = conn.execute(
        "UPDATE materials SET study_status = ? WHERE id = ?",
        (study_status, material_id),
    )
    return cur.rowcount


def delete(conn: sqlite3.Connection, material_id: int) -> int:
    cur = conn.execute("DELETE FROM materials WHERE id = ?", (material_id,))
    return cur.rowcount


def delete_all(conn: sqlite3.Connection) -> int:
    return conn.execute("DELETE FROM materials").rowcount
