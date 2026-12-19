"""Model data domain (immutable dataclasses) untuk lapisan backend dan frontend."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Course:
    id: int
    name: str
    color: str


@dataclass(frozen=True)
class CourseStats:
    id: int
    name: str
    color: str
    total_tasks: int
    completed_tasks: int
    material_count: int


@dataclass(frozen=True)
class Task:
    id: int
    course_id: int
    course_name: str
    course_color: str
    title: str
    notes: str
    due_at: Optional[str]
    status: str
    completed_at: Optional[str]
    ref_count: int = 0
    weight: float = 0.0
    assessment_type: str = "Tugas"
    source_url: str = ""


@dataclass(frozen=True)
class Material:
    id: int
    course_id: int
    course_name: str
    course_color: str
    title: str
    filename: str
    file_size_bytes: int
    page_count: int
    sample_page: int
    sample_quote: str
    is_sample: bool
    created_at: str
    study_status: str = "Belum dibuka"
    can_index: bool = True
    chunk_count: int = 0


@dataclass(frozen=True)
class MaterialChunk:
    id: int
    material_id: int
    page_number: int
    chunk_index: int
    content: str


@dataclass(frozen=True)
class TaskReference:
    id: int
    task_id: int
    material_id: Optional[int]
    course_name: str
    material_title: str
    page_number: int
    quote: str
    created_at: str


@dataclass(frozen=True)
class SearchHit:
    material: Material
    score: float
    matched_terms: tuple[str, ...]
    page_number: int = 1
    quote: str = ""
    source_mode: str = "sample"


@dataclass(frozen=True)
class DashboardSummary:
    total_tasks: int
    completed_tasks: int
    open_tasks: int
    due_today: int
    overdue_tasks: int
    completion_percent: int


@dataclass(frozen=True)
class User:
    id: int
    identifier: str
    display_name: str
    created_at: str
    last_login_at: str
