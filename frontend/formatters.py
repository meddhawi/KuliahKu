"""Helper pemformatan tampilan (tanggal WIB, ukuran file, status, highlight aman)."""

import re
from datetime import datetime
from html import escape
from typing import Optional

from backend import config
from backend.models import Task
from backend.services import tasks as task_service
from frontend import i18n


def format_today_eyebrow(lang: str = "id", now_wib: Optional[datetime] = None) -> str:
    return i18n.format_eyebrow_date(lang, now_wib)


def format_deadline(task: Task, lang: str = "id", now_wib: Optional[datetime] = None) -> tuple[str, bool]:
    if not task.due_at:
        return i18n.t("common.unconfirmed", lang), False
    now = now_wib or datetime.now(config.WIB)
    local = datetime.fromisoformat(task.due_at).astimezone(config.WIB)
    overdue = task_service.is_overdue(task, now)
    if local.date() == now.date():
        return f"{i18n.t('common.today', lang)} · {local.strftime('%H:%M')} WIB", overdue
    return f"{local.strftime('%d/%m/%Y · %H:%M')} WIB", overdue


def format_timestamp_wib(iso_utc: Optional[str]) -> str:
    if not iso_utc:
        return "-"
    local = datetime.fromisoformat(iso_utc).astimezone(config.WIB)
    return f"{local.strftime('%d/%m/%Y · %H:%M')} WIB"


def format_file_size(size_bytes: int) -> str:
    if size_bytes <= 0:
        return ""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.0f} KB"
    return f"{size_bytes / (1024 * 1024):.1f} MB"


def status_style_keys(status: str) -> tuple[str, str]:
    if status == "In Progress":
        return "sel_progress", "kk-status-progress"
    if status == "Completed":
        return "sel_done", "kk-status-done"
    return "sel_todo", "kk-status-todo"


def highlight_terms_html(text: str, terms: tuple[str, ...]) -> str:
    """Sorot kata kunci secara aman (split dulu, baru escape setiap segmen HTML)."""
    if not text:
        return ""
    clean_terms = sorted({t for t in terms if t}, key=len, reverse=True)
    if not clean_terms:
        return escape(text)
    pattern = re.compile(r"\b(" + "|".join(re.escape(t) for t in clean_terms) + r")\b", re.IGNORECASE)
    parts = pattern.split(text)
    rendered = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            rendered.append(f"<mark class='kk-mark'>{escape(part)}</mark>")
        else:
            rendered.append(escape(part))
    return "".join(rendered)
