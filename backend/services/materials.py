"""Service pengelolaan pustaka materi PDF (metadata, pemahaman, & lisensi indeks)."""

from datetime import datetime, timezone
from typing import Optional

from backend import db
from backend.errors import NotFoundError, ValidationError
from backend.models import Material
from backend.repositories import courses as course_repo
from backend.repositories import materials as mat_repo
from backend.services.validation import (
    clean_optional_text,
    require_text,
    validate_pages,
    validate_pdf_upload,
    validate_study_status,
)


def list_materials(course_id: Optional[int] = None, db_path=None) -> list[Material]:
    with db.readonly_connection(db_path) as conn:
        return mat_repo.list_by_course(conn, course_id)


def get_material(material_id: int, db_path=None) -> Optional[Material]:
    with db.readonly_connection(db_path) as conn:
        return mat_repo.get_by_id(conn, material_id)


def create_material(
    course_id: int,
    title: str,
    filename: str = "",
    file_size_bytes: int = 0,
    page_count: int = 1,
    sample_page: int = 1,
    sample_quote: str = "",
    is_sample: Optional[bool] = None,
    study_status: str = "Belum dibuka",
    can_index: bool = True,
    db_path=None,
) -> int:
    cleaned_title = require_text(title, "Isi judul modul terlebih dahulu.")
    cleaned_file, clean_size = validate_pdf_upload(filename, file_size_bytes)
    pages, s_page = validate_pages(page_count, sample_page)
    cleaned_quote = clean_optional_text(sample_quote)
    clean_study = validate_study_status(study_status)
    sample_flag = bool(cleaned_quote) if is_sample is None else bool(is_sample)
    now_iso = datetime.now(timezone.utc).isoformat()
    with db.transaction(db_path) as conn:
        if not course_repo.get_by_id(conn, course_id):
            raise ValidationError("Mata kuliah yang dipilih tidak ditemukan.")
        return mat_repo.insert(
            conn,
            course_id=course_id,
            title=cleaned_title,
            filename=cleaned_file,
            file_size_bytes=clean_size,
            page_count=pages,
            sample_page=s_page,
            sample_quote=cleaned_quote,
            study_status=clean_study,
            can_index=bool(can_index),
            is_sample=sample_flag,
            created_at_iso=now_iso,
        )


def update_material(
    material_id: int,
    course_id: int,
    title: str,
    page_count: int,
    sample_page: int,
    sample_quote: str = "",
    study_status: str = "Belum dibuka",
    can_index: bool = True,
    db_path=None,
) -> None:
    cleaned_title = require_text(title, "Isi judul modul terlebih dahulu.")
    pages, s_page = validate_pages(page_count, sample_page)
    cleaned_quote = clean_optional_text(sample_quote)
    clean_study = validate_study_status(study_status)
    with db.transaction(db_path) as conn:
        if not course_repo.get_by_id(conn, course_id):
            raise ValidationError("Mata kuliah yang dipilih tidak ditemukan.")
        updated = mat_repo.update(
            conn,
            material_id=material_id,
            course_id=course_id,
            title=cleaned_title,
            page_count=pages,
            sample_page=s_page,
            sample_quote=cleaned_quote,
            study_status=clean_study,
            can_index=bool(can_index),
            is_sample=bool(cleaned_quote),
        )
        if updated == 0:
            raise NotFoundError("Materi tidak ditemukan.")


def change_study_status(material_id: int, study_status: str, db_path=None) -> None:
    clean_study = validate_study_status(study_status)
    with db.transaction(db_path) as conn:
        updated = mat_repo.update_study_status(conn, material_id, clean_study)
        if updated == 0:
            raise NotFoundError("Materi tidak ditemukan.")


def delete_material(material_id: int, db_path=None) -> None:
    with db.transaction(db_path) as conn:
        deleted = mat_repo.delete(conn, material_id)
        if deleted == 0:
            raise NotFoundError("Materi tidak ditemukan.")
