"""Service pengelolaan pustaka materi PDF (ekstraksi teks nyata, chunk, pemahaman, & lisensi)."""

from datetime import datetime, timezone
from typing import Optional

from backend import db
from backend.errors import NotFoundError, ValidationError
from backend.models import Material, MaterialChunk
from backend.repositories import chunks as chunk_repo
from backend.repositories import courses as course_repo
from backend.repositories import materials as mat_repo
from backend.services import pdf_extractor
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


def list_material_chunks(material_id: int, db_path=None) -> list[MaterialChunk]:
    with db.readonly_connection(db_path) as conn:
        return chunk_repo.list_by_material(conn, material_id)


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
    pdf_bytes: Optional[bytes] = None,
    db_path=None,
) -> int:
    cleaned_title = require_text(title, "Isi judul modul terlebih dahulu.")
    clean_study = validate_study_status(study_status)
    cleaned_quote = clean_optional_text(sample_quote)
    extracted = None

    if pdf_bytes is not None:
        cleaned_file, clean_size = validate_pdf_upload(filename, len(pdf_bytes))
        extracted = pdf_extractor.extract_pdf_bytes(pdf_bytes, cleaned_file)
        pages = extracted.page_count
        if cleaned_quote:
            _, s_page = validate_pages(pages, min(int(sample_page or 1), pages))
        else:
            s_page = extracted.preview_page
            cleaned_quote = extracted.preview_quote
        sample_flag = False
    else:
        cleaned_file, clean_size = validate_pdf_upload(filename, file_size_bytes)
        pages, s_page = validate_pages(page_count, sample_page)
        sample_flag = bool(cleaned_quote) if is_sample is None else bool(is_sample)

    now_iso = datetime.now(timezone.utc).isoformat()
    with db.transaction(db_path) as conn:
        if not course_repo.get_by_id(conn, course_id):
            raise ValidationError("Mata kuliah yang dipilih tidak ditemukan.")
        material_id = mat_repo.insert(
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
        if extracted is not None and can_index:
            chunk_repo.replace_for_material(
                conn,
                material_id,
                [(c.page_number, c.chunk_index, c.content) for c in extracted.chunks],
            )
        return material_id


def update_material(
    material_id: int,
    course_id: int,
    title: str,
    page_count: int,
    sample_page: int,
    sample_quote: str = "",
    study_status: str = "Belum dibuka",
    can_index: bool = True,
    pdf_bytes: Optional[bytes] = None,
    filename: str = "",
    db_path=None,
) -> None:
    cleaned_title = require_text(title, "Isi judul modul terlebih dahulu.")
    cleaned_quote = clean_optional_text(sample_quote)
    clean_study = validate_study_status(study_status)
    extracted = None

    if pdf_bytes is not None:
        cleaned_file, _ = validate_pdf_upload(filename, len(pdf_bytes))
        extracted = pdf_extractor.extract_pdf_bytes(pdf_bytes, cleaned_file)
        pages = extracted.page_count
        if cleaned_quote:
            _, s_page = validate_pages(pages, min(int(sample_page or 1), pages))
        else:
            s_page = extracted.preview_page
            cleaned_quote = extracted.preview_quote
    else:
        pages, s_page = validate_pages(page_count, sample_page)

    with db.transaction(db_path) as conn:
        existing = mat_repo.get_by_id(conn, material_id)
        if not existing:
            raise NotFoundError("Materi tidak ditemukan.")
        if not course_repo.get_by_id(conn, course_id):
            raise ValidationError("Mata kuliah yang dipilih tidak ditemukan.")

        has_real_pdf = extracted is not None or existing.chunk_count > 0
        is_sample_flag = False if has_real_pdf else bool(cleaned_quote)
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
            is_sample=is_sample_flag,
        )
        if updated == 0:
            raise NotFoundError("Materi tidak ditemukan.")

        if extracted is not None:
            conn.execute(
                "UPDATE materials SET filename = ?, file_size_bytes = ? WHERE id = ?",
                ((filename or existing.filename).strip(), len(pdf_bytes), material_id),
            )
            if can_index:
                chunk_repo.replace_for_material(
                    conn,
                    material_id,
                    [(c.page_number, c.chunk_index, c.content) for c in extracted.chunks],
                )
            else:
                chunk_repo.delete_for_material(conn, material_id)
        elif not can_index:
            chunk_repo.delete_for_material(conn, material_id)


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
