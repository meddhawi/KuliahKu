"""Service pengelolaan tugas, prioritas (bobot ÷ sisa hari), dan ringkasan progres."""

from datetime import datetime, timezone
from typing import Optional

from backend import config, db
from backend.errors import NotFoundError, ValidationError
from backend.models import DashboardSummary, Task
from backend.repositories import courses as course_repo
from backend.repositories import tasks as task_repo
from backend.services.validation import (
    clean_optional_text,
    require_text,
    to_utc_iso,
    validate_assessment_type,
    validate_source_url,
    validate_status,
    validate_weight,
)


def is_overdue(task: Task, now_wib: Optional[datetime] = None) -> bool:
    if task.status == "Completed" or not task.due_at:
        return False
    now_local = now_wib or datetime.now(config.WIB)
    due_local = datetime.fromisoformat(task.due_at).astimezone(config.WIB)
    return due_local < now_local


def priority_score(task: Task, now_wib: Optional[datetime] = None) -> float:
    """Hitung prioritas sederhana = bobot (%) ÷ sisa hari (minimal 0.5 hari bila aktif)."""
    if task.status == "Completed" or task.weight <= 0:
        return 0.0
    if not task.due_at:
        return round(task.weight / 14.0, 2)
    now_local = now_wib or datetime.now(config.WIB)
    due_local = datetime.fromisoformat(task.due_at).astimezone(config.WIB)
    days_left = (due_local - now_local).total_seconds() / 86400.0
    effective_days = max(0.5, days_left)
    return round(task.weight / effective_days, 2)


def list_tasks(
    course_id: Optional[int] = None,
    status: Optional[str] = None,
    search_text: Optional[str] = None,
    overdue_only: bool = False,
    sort_by: str = "deadline",
    db_path=None,
) -> list[Task]:
    valid_status = validate_status(status) if status else None
    cleaned_query = clean_optional_text(search_text) or None
    with db.readonly_connection(db_path) as conn:
        rows = task_repo.list_filtered(
            conn,
            course_id=course_id,
            status=valid_status,
            search_text=cleaned_query,
        )
    now_local = datetime.now(config.WIB)
    if overdue_only:
        rows = [t for t in rows if is_overdue(t, now_local)]
    if sort_by == "priority":
        rows.sort(
            key=lambda t: (
                t.status == "Completed",
                -priority_score(t, now_local),
                t.due_at is None,
                t.due_at or "",
                t.id,
            )
        )
    return rows


def get_task(task_id: int, db_path=None) -> Optional[Task]:
    with db.readonly_connection(db_path) as conn:
        return task_repo.get_by_id(conn, task_id)


def create_task(
    course_id: int,
    title: str,
    due_at: Optional[datetime] = None,
    notes: str = "",
    weight: float = 0.0,
    assessment_type: str = "Tugas",
    source_url: str = "",
    db_path=None,
) -> int:
    cleaned_title = require_text(title, "Isi judul tugas terlebih dahulu.")
    cleaned_notes = clean_optional_text(notes)
    due_iso = to_utc_iso(due_at)
    clean_weight = validate_weight(weight)
    clean_type = validate_assessment_type(assessment_type)
    clean_url = validate_source_url(source_url)
    with db.transaction(db_path) as conn:
        if not course_repo.get_by_id(conn, course_id):
            raise ValidationError("Mata kuliah yang dipilih tidak ditemukan.")
        return task_repo.insert(
            conn,
            course_id=course_id,
            title=cleaned_title,
            notes=cleaned_notes,
            due_at_iso=due_iso,
            weight=clean_weight,
            assessment_type=clean_type,
            source_url=clean_url,
        )


def update_task(
    task_id: int,
    course_id: int,
    title: str,
    due_at: Optional[datetime] = None,
    notes: str = "",
    weight: float = 0.0,
    assessment_type: str = "Tugas",
    source_url: str = "",
    db_path=None,
) -> None:
    cleaned_title = require_text(title, "Isi judul tugas terlebih dahulu.")
    cleaned_notes = clean_optional_text(notes)
    due_iso = to_utc_iso(due_at)
    clean_weight = validate_weight(weight)
    clean_type = validate_assessment_type(assessment_type)
    clean_url = validate_source_url(source_url)
    with db.transaction(db_path) as conn:
        if not course_repo.get_by_id(conn, course_id):
            raise ValidationError("Mata kuliah yang dipilih tidak ditemukan.")
        updated = task_repo.update(
            conn,
            task_id=task_id,
            course_id=course_id,
            title=cleaned_title,
            notes=cleaned_notes,
            due_at_iso=due_iso,
            weight=clean_weight,
            assessment_type=clean_type,
            source_url=clean_url,
        )
        if updated == 0:
            raise NotFoundError("Tugas tidak ditemukan.")


def change_status(task_id: int, status: str, db_path=None) -> None:
    valid_status = validate_status(status)
    now_iso = datetime.now(timezone.utc).isoformat()
    with db.transaction(db_path) as conn:
        updated = task_repo.update_status(conn, task_id, valid_status, now_iso)
        if updated == 0:
            raise NotFoundError("Tugas tidak ditemukan.")


def delete_task(task_id: int, db_path=None) -> None:
    with db.transaction(db_path) as conn:
        deleted = task_repo.delete(conn, task_id)
        if deleted == 0:
            raise NotFoundError("Tugas tidak ditemukan.")


def completion_percent(done: int, total: int) -> int:
    if total <= 0:
        return 0
    return int(done * 100 / total + 0.5)


def compute_summary(task_list: list[Task], now_wib: Optional[datetime] = None) -> DashboardSummary:
    now_local = now_wib or datetime.now(config.WIB)
    today = now_local.date()
    total = len(task_list)
    completed = sum(1 for t in task_list if t.status == "Completed")
    due_today = 0
    overdue = 0
    for t in task_list:
        if t.status == "Completed" or not t.due_at:
            continue
        due_local = datetime.fromisoformat(t.due_at).astimezone(config.WIB)
        if due_local.date() == today:
            due_today += 1
        if due_local < now_local:
            overdue += 1
    return DashboardSummary(
        total_tasks=total,
        completed_tasks=completed,
        open_tasks=total - completed,
        due_today=due_today,
        overdue_tasks=overdue,
        completion_percent=completion_percent(completed, total),
    )
