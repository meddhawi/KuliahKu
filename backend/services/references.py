"""Service referensi sumber yang ditautkan ke tugas."""

from datetime import datetime, timezone
from typing import Optional

from backend import db
from backend.errors import NotFoundError, ValidationError
from backend.models import TaskReference
from backend.repositories import references as ref_repo
from backend.repositories import tasks as task_repo
from backend.services.validation import require_text


def list_references(task_id: int, db_path=None) -> list[TaskReference]:
    with db.readonly_connection(db_path) as conn:
        return ref_repo.list_for_task(conn, task_id)


def save_reference(
    task_id: int,
    material_id: Optional[int],
    course_name: str,
    material_title: str,
    page_number: int,
    quote: str,
    db_path=None,
) -> bool:
    """Simpan referensi ke tugas. Mengembalikan True bila baru ditambahkan, False bila sudah ada."""
    cleaned_course = require_text(course_name, "Nama mata kuliah wajib diisi.")
    cleaned_title = require_text(material_title, "Judul materi wajib diisi.")
    cleaned_quote = require_text(quote, "Kutipan referensi tidak boleh kosong.")
    page_num = max(1, int(page_number or 1))
    now_iso = datetime.now(timezone.utc).isoformat()
    with db.transaction(db_path) as conn:
        if not task_repo.get_by_id(conn, task_id):
            raise ValidationError("Tugas terkait tidak ditemukan.")
        return ref_repo.insert_ignore(
            conn,
            task_id=task_id,
            material_id=material_id,
            course_name=cleaned_course,
            material_title=cleaned_title,
            page_number=page_num,
            quote=cleaned_quote,
            created_at_iso=now_iso,
        )


def delete_reference(ref_id: int, db_path=None) -> None:
    with db.transaction(db_path) as conn:
        deleted = ref_repo.delete(conn, ref_id)
        if deleted == 0:
            raise NotFoundError("Referensi tidak ditemukan.")
