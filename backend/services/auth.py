"""Service login akses bebas (demo) — mencatat sesi pengguna tanpa menyimpan kata sandi."""

import re
from datetime import datetime, timezone
from typing import Optional

from backend import db
from backend.models import User
from backend.repositories import meta as meta_repo
from backend.repositories import users as user_repo

_DEFAULT_IDENTIFIER = "mahasiswa@kuliahku.local"
_DEFAULT_DISPLAY_NAME = "Mahasiswa"
_ACTIVE_USER_META_KEY = "active_user_id"


def _derive_display_name(identifier: str) -> str:
    local_part = identifier.split("@", 1)[0].strip()
    cleaned = re.sub(r"[._-]+", " ", local_part).strip()
    return cleaned.title() if cleaned else _DEFAULT_DISPLAY_NAME


def login_free_access(
    identifier: str = "",
    password: str = "",
    display_name: str = "",
    db_path=None,
) -> User:
    """Izinkan masuk dengan input apa pun. Kata sandi sengaja diabaikan & tidak disimpan."""
    del password
    raw = (identifier or "").strip()
    normalized = raw.lower() if raw else _DEFAULT_IDENTIFIER
    chosen_name = (display_name or "").strip()
    final_name = chosen_name or (_derive_display_name(raw) if raw else _DEFAULT_DISPLAY_NAME)
    now_iso = datetime.now(timezone.utc).isoformat()

    with db.transaction(db_path) as conn:
        existing = user_repo.get_by_identifier(conn, normalized)
        if existing:
            next_name = chosen_name or existing.display_name or final_name
            user_repo.touch_last_login(conn, existing.id, next_name, now_iso)
            return user_repo.get_by_id(conn, existing.id)
        user_id = user_repo.insert(conn, normalized, final_name, now_iso, now_iso)
        return user_repo.get_by_id(conn, user_id)


def get_user(user_id: int, db_path=None) -> Optional[User]:
    with db.readonly_connection(db_path) as conn:
        return user_repo.get_by_id(conn, user_id)


def list_users(db_path=None) -> list[User]:
    with db.readonly_connection(db_path) as conn:
        return user_repo.list_all(conn)


def set_active_user(user_id: int, db_path=None) -> None:
    with db.transaction(db_path) as conn:
        meta_repo.set_value(conn, _ACTIVE_USER_META_KEY, str(int(user_id)))


def clear_active_user(db_path=None) -> None:
    with db.transaction(db_path) as conn:
        meta_repo.delete_value(conn, _ACTIVE_USER_META_KEY)


def get_active_user(db_path=None) -> Optional[User]:
    with db.transaction(db_path) as conn:
        raw_id = meta_repo.get_value(conn, _ACTIVE_USER_META_KEY)
        if not raw_id:
            return None
        try:
            user_id = int(raw_id)
        except ValueError:
            meta_repo.delete_value(conn, _ACTIVE_USER_META_KEY)
            return None
        user = user_repo.get_by_id(conn, user_id)
        if not user:
            meta_repo.delete_value(conn, _ACTIVE_USER_META_KEY)
            return None
        return user
