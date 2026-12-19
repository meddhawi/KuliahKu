"""Service pengelolaan mata kuliah."""

import sqlite3
from typing import Optional

from backend import config, db
from backend.errors import ConflictError, NotFoundError
from backend.models import Course, CourseStats
from backend.repositories import courses as course_repo
from backend.services.validation import require_text, validate_color


def list_courses(db_path=None) -> list[Course]:
    with db.readonly_connection(db_path) as conn:
        return course_repo.list_all(conn)


def list_course_stats(db_path=None) -> list[CourseStats]:
    with db.readonly_connection(db_path) as conn:
        return course_repo.list_stats(conn)


def get_course(course_id: int, db_path=None) -> Optional[Course]:
    with db.readonly_connection(db_path) as conn:
        return course_repo.get_by_id(conn, course_id)


def create_course(name: str, color: Optional[str] = None, db_path=None) -> int:
    cleaned_name = require_text(name, "Isi nama mata kuliah terlebih dahulu.")
    with db.transaction(db_path) as conn:
        if course_repo.get_by_name(conn, cleaned_name):
            raise ConflictError("Mata kuliah dengan nama tersebut sudah ada.")
        default_color = config.COURSE_COLORS.get(cleaned_name)
        chosen_color = validate_color(color or default_color, course_repo.count_all(conn))
        try:
            return course_repo.insert(conn, cleaned_name, chosen_color)
        except sqlite3.IntegrityError as exc:
            raise ConflictError("Mata kuliah dengan nama tersebut sudah ada.") from exc


def update_course(course_id: int, name: str, color: str, db_path=None) -> None:
    cleaned_name = require_text(name, "Isi nama mata kuliah terlebih dahulu.")
    chosen_color = validate_color(color)
    with db.transaction(db_path) as conn:
        existing = course_repo.get_by_id(conn, course_id)
        if not existing:
            raise NotFoundError("Mata kuliah tidak ditemukan.")
        duplicate = course_repo.get_by_name(conn, cleaned_name)
        if duplicate and duplicate.id != course_id:
            raise ConflictError("Mata kuliah lain dengan nama tersebut sudah ada.")
        course_repo.update(conn, course_id, cleaned_name, chosen_color)


def delete_course(course_id: int, db_path=None) -> None:
    with db.transaction(db_path) as conn:
        if not course_repo.get_by_id(conn, course_id):
            raise NotFoundError("Mata kuliah tidak ditemukan.")
        task_count, mat_count = course_repo.count_dependencies(conn, course_id)
        if task_count > 0 or mat_count > 0:
            raise ConflictError(
                f"Mata kuliah tidak bisa dihapus karena masih memiliki {task_count} tugas dan {mat_count} materi."
            )
        course_repo.delete(conn, course_id)
