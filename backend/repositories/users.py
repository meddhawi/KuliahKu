"""Akses data tabel `users` (tanpa kolom kata sandi pada tahap akses bebas demo)."""

import sqlite3
from typing import Optional

from backend.models import User


def _to_user(row: sqlite3.Row) -> User:
    return User(
        id=row["id"],
        identifier=row["identifier"],
        display_name=row["display_name"],
        created_at=row["created_at"],
        last_login_at=row["last_login_at"],
    )


def get_by_id(conn: sqlite3.Connection, user_id: int) -> Optional[User]:
    row = conn.execute(
        "SELECT id, identifier, display_name, created_at, last_login_at FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    return _to_user(row) if row else None


def get_by_identifier(conn: sqlite3.Connection, identifier: str) -> Optional[User]:
    row = conn.execute(
        "SELECT id, identifier, display_name, created_at, last_login_at FROM users WHERE identifier = ? COLLATE NOCASE",
        (identifier,),
    ).fetchone()
    return _to_user(row) if row else None


def list_all(conn: sqlite3.Connection) -> list[User]:
    rows = conn.execute(
        "SELECT id, identifier, display_name, created_at, last_login_at FROM users ORDER BY last_login_at DESC, id DESC"
    ).fetchall()
    return [_to_user(r) for r in rows]


def insert(
    conn: sqlite3.Connection,
    identifier: str,
    display_name: str,
    created_at_iso: str,
    last_login_at_iso: str,
) -> int:
    cur = conn.execute(
        """
        INSERT INTO users(identifier, display_name, created_at, last_login_at)
        VALUES (?, ?, ?, ?)
        """,
        (identifier, display_name, created_at_iso, last_login_at_iso),
    )
    return int(cur.lastrowid)


def touch_last_login(
    conn: sqlite3.Connection,
    user_id: int,
    display_name: str,
    last_login_at_iso: str,
) -> int:
    cur = conn.execute(
        "UPDATE users SET display_name = ?, last_login_at = ? WHERE id = ?",
        (display_name, last_login_at_iso, user_id),
    )
    return cur.rowcount
