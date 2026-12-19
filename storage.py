"""Facade kompatibilitas mundur untuk modul lama `storage.py`.

Implementasi nyata berada pada paket `backend/` (config, db, repositories, services).
"""

from backend import config, db
from backend.services import courses as _course_service
from backend.services import materials as _mat_service
from backend.services import references as _ref_service
from backend.services import search as _search_service
from backend.services import seed as _seed_service
from backend.services import tasks as _task_service

DATABASE = config.DEFAULT_DATABASE
STATUSES = config.STATUSES


def _active_db():
    return DATABASE


def connect():
    return db.connect(_active_db())


def initialize():
    return db.initialize(_active_db())


def courses():
    return [{"id": c.id, "name": c.name, "color": c.color} for c in _course_service.list_courses(_active_db())]


def course_stats():
    return [
        {
            "id": s.id,
            "name": s.name,
            "color": s.color,
            "total_tasks": s.total_tasks,
            "completed_tasks": s.completed_tasks,
            "material_count": s.material_count,
        }
        for s in _course_service.list_course_stats(_active_db())
    ]


def add_course(name, color=None):
    return _course_service.create_course(name, color=color, db_path=_active_db())


def delete_course(course_id):
    return _course_service.delete_course(course_id, db_path=_active_db())


def add_task(course_id, title, due_at=None, notes="", weight=0.0, assessment_type="Tugas", source_url=""):
    return _task_service.create_task(
        course_id,
        title,
        due_at=due_at,
        notes=notes,
        weight=weight,
        assessment_type=assessment_type,
        source_url=source_url,
        db_path=_active_db(),
    )


def tasks(course_id):
    return [
        {
            "id": t.id,
            "title": t.title,
            "notes": t.notes,
            "due_at": t.due_at,
            "status": t.status,
            "completed_at": t.completed_at,
            "weight": t.weight,
            "assessment_type": t.assessment_type,
            "source_url": t.source_url,
        }
        for t in _task_service.list_tasks(course_id=course_id, db_path=_active_db())
    ]


def all_tasks(course_id=None, status=None, overdue_only=False, sort_by="deadline"):
    return [
        {
            "id": t.id,
            "course_id": t.course_id,
            "course_name": t.course_name,
            "course_color": t.course_color,
            "title": t.title,
            "notes": t.notes,
            "due_at": t.due_at,
            "status": t.status,
            "completed_at": t.completed_at,
            "ref_count": t.ref_count,
            "weight": t.weight,
            "assessment_type": t.assessment_type,
            "source_url": t.source_url,
        }
        for t in _task_service.list_tasks(
            course_id=course_id,
            status=status,
            overdue_only=overdue_only,
            sort_by=sort_by,
            db_path=_active_db(),
        )
    ]


def get_task(task_id):
    t = _task_service.get_task(task_id, db_path=_active_db())
    if not t:
        return None
    return {
        "id": t.id,
        "course_id": t.course_id,
        "course_name": t.course_name,
        "course_color": t.course_color,
        "title": t.title,
        "notes": t.notes,
        "due_at": t.due_at,
        "status": t.status,
        "completed_at": t.completed_at,
        "ref_count": t.ref_count,
        "weight": t.weight,
        "assessment_type": t.assessment_type,
        "source_url": t.source_url,
    }


def update_task(task_id, course_id, title, due_at=None, notes="", weight=0.0, assessment_type="Tugas", source_url=""):
    return _task_service.update_task(
        task_id,
        course_id,
        title,
        due_at=due_at,
        notes=notes,
        weight=weight,
        assessment_type=assessment_type,
        source_url=source_url,
        db_path=_active_db(),
    )


def delete_task(task_id):
    return _task_service.delete_task(task_id, db_path=_active_db())


def set_status(task_id, status):
    return _task_service.change_status(task_id, status, db_path=_active_db())


def materials(course_id=None):
    return [
        {
            "id": m.id,
            "course_id": m.course_id,
            "course_name": m.course_name,
            "course_color": m.course_color,
            "title": m.title,
            "filename": m.filename,
            "file_size_bytes": m.file_size_bytes,
            "page_count": m.page_count,
            "sample_page": m.sample_page,
            "sample_quote": m.sample_quote,
            "study_status": m.study_status,
            "can_index": m.can_index,
            "chunk_count": m.chunk_count,
            "is_sample": m.is_sample,
            "created_at": m.created_at,
        }
        for m in _mat_service.list_materials(course_id=course_id, db_path=_active_db())
    ]


def add_material(
    course_id,
    title,
    filename="",
    page_count=1,
    sample_page=1,
    sample_quote="",
    is_sample=None,
    study_status="Belum dibuka",
    can_index=True,
    pdf_bytes=None,
):
    return _mat_service.create_material(
        course_id=course_id,
        title=title,
        filename=filename,
        page_count=page_count,
        sample_page=sample_page,
        sample_quote=sample_quote,
        is_sample=is_sample,
        study_status=study_status,
        can_index=can_index,
        pdf_bytes=pdf_bytes,
        db_path=_active_db(),
    )


def delete_material(material_id):
    return _mat_service.delete_material(material_id, db_path=_active_db())


def search_materials(course_id, query, limit=config.MAX_SEARCH_RESULTS):
    return [
        {
            "id": h.material.id,
            "course_id": h.material.course_id,
            "course_name": h.material.course_name,
            "course_color": h.material.course_color,
            "title": h.material.title,
            "sample_page": h.page_number,
            "sample_quote": h.quote or h.material.sample_quote,
            "source_mode": h.source_mode,
            "score": h.score,
        }
        for h in _search_service.search_materials(course_id, query, limit=limit, db_path=_active_db())
    ]


def task_references(task_id):
    return [
        {
            "id": r.id,
            "task_id": r.task_id,
            "material_id": r.material_id,
            "course_name": r.course_name,
            "material_title": r.material_title,
            "page_number": r.page_number,
            "quote": r.quote,
            "created_at": r.created_at,
        }
        for r in _ref_service.list_references(task_id, db_path=_active_db())
    ]


def save_task_reference(task_id, material_id, course_name, material_title, page_number, quote):
    return _ref_service.save_reference(
        task_id, material_id, course_name, material_title, page_number, quote, db_path=_active_db()
    )


def delete_task_reference(ref_id):
    return _ref_service.delete_reference(ref_id, db_path=_active_db())


def seed_demo_if_first_run():
    return _seed_service.seed_demo_if_first_run(db_path=_active_db())


def reset_demo_data():
    return _seed_service.reset_demo_data(db_path=_active_db())
