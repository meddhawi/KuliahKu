"""Service preferensi antarmuka aplikasi (tersimpan di tabel `meta`)."""

from backend import db
from backend.errors import ValidationError
from backend.repositories import meta as meta_repo

_THEME_KEY = "theme_mode"
_LANG_KEY = "lang_mode"
_PAGE_KEY = "active_page"
_REMEMBER_ID_KEY = "remembered_identifier"

VALID_THEMES = ("system", "light", "dark")
VALID_LANGS = ("id", "en")
VALID_PAGES = ("Beranda", "Tugas", "Mata kuliah", "Pustaka", "Pencarian")


def get_theme_mode(db_path=None) -> str:
    with db.readonly_connection(db_path) as conn:
        value = meta_repo.get_value(conn, _THEME_KEY)
    return value if value in VALID_THEMES else "system"


def set_theme_mode(mode: str, db_path=None) -> str:
    if mode not in VALID_THEMES:
        raise ValidationError("Mode tema harus 'system', 'light', atau 'dark'.")
    with db.transaction(db_path) as conn:
        meta_repo.set_value(conn, _THEME_KEY, mode)
    return mode


def get_language(db_path=None) -> str:
    with db.readonly_connection(db_path) as conn:
        value = meta_repo.get_value(conn, _LANG_KEY)
    return value if value in VALID_LANGS else "id"


def set_language(lang: str, db_path=None) -> str:
    if lang not in VALID_LANGS:
        raise ValidationError("Bahasa harus 'id' atau 'en'.")
    with db.transaction(db_path) as conn:
        meta_repo.set_value(conn, _LANG_KEY, lang)
    return lang


def get_active_page(db_path=None) -> str:
    with db.readonly_connection(db_path) as conn:
        value = meta_repo.get_value(conn, _PAGE_KEY)
    return value if value in VALID_PAGES else "Beranda"


def set_active_page(page: str, db_path=None) -> str:
    if page not in VALID_PAGES:
        raise ValidationError("Halaman tidak dikenal.")
    with db.transaction(db_path) as conn:
        meta_repo.set_value(conn, _PAGE_KEY, page)
    return page


def get_remembered_identifier(db_path=None) -> str:
    with db.readonly_connection(db_path) as conn:
        return meta_repo.get_value(conn, _REMEMBER_ID_KEY) or ""


def set_remembered_identifier(identifier: str, db_path=None) -> None:
    cleaned = (identifier or "").strip()
    with db.transaction(db_path) as conn:
        if cleaned:
            meta_repo.set_value(conn, _REMEMBER_ID_KEY, cleaned)
        else:
            meta_repo.delete_value(conn, _REMEMBER_ID_KEY)
