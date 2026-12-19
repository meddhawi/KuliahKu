"""Akses data tabel `material_chunks` (potongan teks hasil ekstraksi PDF per halaman)."""

import sqlite3
from typing import Iterable

from backend.models import MaterialChunk


def replace_for_material(
    conn: sqlite3.Connection,
    material_id: int,
    chunks: Iterable[tuple[int, int, str]],
) -> int:
    """Ganti seluruh potongan teks terindeks milik satu materi secara atomik."""
    conn.execute("DELETE FROM material_chunks WHERE material_id = ?", (material_id,))
    rows = [
        (material_id, int(page_no), int(chunk_idx), text.strip())
        for page_no, chunk_idx, text in chunks
        if (text or "").strip()
    ]
    if rows:
        conn.executemany(
            """
            INSERT INTO material_chunks(material_id, page_number, chunk_index, content)
            VALUES (?, ?, ?, ?)
            """,
            rows,
        )
    return len(rows)


def delete_for_material(conn: sqlite3.Connection, material_id: int) -> int:
    cur = conn.execute("DELETE FROM material_chunks WHERE material_id = ?", (material_id,))
    return cur.rowcount


def list_by_material(conn: sqlite3.Connection, material_id: int) -> list[MaterialChunk]:
    rows = conn.execute(
        """
        SELECT id, material_id, page_number, chunk_index, content
        FROM material_chunks
        WHERE material_id = ?
        ORDER BY page_number, chunk_index, id
        """,
        (material_id,),
    ).fetchall()
    return [
        MaterialChunk(
            id=r["id"],
            material_id=r["material_id"],
            page_number=r["page_number"],
            chunk_index=r["chunk_index"],
            content=r["content"],
        )
        for r in rows
    ]


def list_by_course(conn: sqlite3.Connection, course_id: int) -> dict[int, list[MaterialChunk]]:
    """Ambil seluruh chunk milik materi yang boleh diindeks pada satu mata kuliah."""
    rows = conn.execute(
        """
        SELECT mc.id, mc.material_id, mc.page_number, mc.chunk_index, mc.content
        FROM material_chunks mc
        JOIN materials m ON m.id = mc.material_id
        WHERE m.course_id = ? AND m.can_index = 1
        ORDER BY mc.material_id, mc.page_number, mc.chunk_index, mc.id
        """,
        (course_id,),
    ).fetchall()
    grouped: dict[int, list[MaterialChunk]] = {}
    for r in rows:
        grouped.setdefault(r["material_id"], []).append(
            MaterialChunk(
                id=r["id"],
                material_id=r["material_id"],
                page_number=r["page_number"],
                chunk_index=r["chunk_index"],
                content=r["content"],
            )
        )
    return grouped


def count_by_material(conn: sqlite3.Connection, material_id: int) -> int:
    return int(
        conn.execute(
            "SELECT COUNT(*) AS n FROM material_chunks WHERE material_id = ?",
            (material_id,),
        ).fetchone()["n"]
    )
