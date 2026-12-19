"""Wrapper atomik untuk komponen streamlit-shadcn-ui (Components V2 / Shadow DOM)."""

from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

import streamlit_shadcn_ui as ui

from backend.models import CourseStats


def button(
    label: str,
    *,
    key: str,
    variant: str = "default",
    size: str = "default",
    disabled: bool = False,
    help: Optional[str] = None,
    on_click: Optional[Callable[[], None]] = None,
    width: str = "content",
) -> bool:
    """Wrapper untuk shadcn Base UI Button (jangan dipanggil di dalam st.form)."""
    return ui.button(
        label,
        key=key,
        variant=variant,
        size=size,
        disabled=disabled,
        help=help,
        on_click=on_click,
        width=width,
    )


def metric_card(
    label: str,
    value: Any,
    description: Optional[str] = None,
    *,
    key: str,
) -> None:
    ui.metric_card(
        label=label,
        value=value,
        description=description,
        key=key,
        size="sm",
    )


def badge(text: str, *, variant: str = "secondary", key: str) -> None:
    ui.badge(text, variant=variant, key=key)


def badges(items: Sequence[tuple[str, str]], *, key: str) -> None:
    payload = [ui.BadgeItem(text=text, variant=variant) for text, variant in items]
    ui.badges(payload, key=key)


def progress(value: float, *, key: str, label: Optional[str] = None, show_value: bool = False) -> None:
    clamped = max(0.0, min(100.0, float(value)))
    ui.progress(clamped, key=key, label=label, show_value=show_value)


def alert(title: str, description: Optional[str] = None, *, variant: str = "default", key: str) -> None:
    ui.alert(title, description, variant=variant, key=key)


def avatar(name: str, *, key: str, size: str = "sm") -> None:
    parts = [p for p in (name or "M").strip().split() if p]
    initials = "".join(p[0] for p in parts[:2]).upper() if parts else "M"
    ui.avatar(fallback=initials, alt=name, size=size, key=key)


def separator(*, key: str) -> None:
    ui.separator(key=key)


def tabs(
    options: Iterable[str],
    *,
    value: str,
    format_func: Callable[[str], str],
    key: str,
    label: str = "Tabs",
) -> str:
    return ui.tabs(
        list(options),
        value=value,
        format_func=format_func,
        label=label,
        key=key,
    )


def course_bar_chart(
    stats: Sequence[CourseStats],
    *,
    done_label: str,
    open_label: str,
    title: str,
    key: str,
) -> None:
    if not stats:
        return
    rows = [
        {
            "course": cs.name,
            done_label: cs.completed_tasks,
            open_label: max(0, cs.total_tasks - cs.completed_tasks),
        }
        for cs in stats[:6]
    ]
    ui.bar_chart(
        rows,
        x="course",
        y=[done_label, open_label],
        stacked=True,
        title=title,
        show_legend=True,
        show_tooltip=True,
        key=key,
    )


def course_donut_chart(
    stats: Sequence[CourseStats],
    *,
    other_label: str,
    title: str,
    description: str,
    key: str,
) -> None:
    active = [cs for cs in stats if cs.total_tasks > 0]
    if not active:
        return
    # shadcn pie_chart membatasi maksimal 5 segmen non-negatif
    active_sorted = sorted(active, key=lambda c: -c.total_tasks)
    if len(active_sorted) <= 5:
        rows = [{"course": cs.name, "tasks": cs.total_tasks} for cs in active_sorted]
    else:
        top4 = active_sorted[:4]
        rest_total = sum(cs.total_tasks for cs in active_sorted[4:])
        rows = [{"course": cs.name, "tasks": cs.total_tasks} for cs in top4]
        rows.append({"course": other_label, "tasks": rest_total})
    ui.pie_chart(
        rows,
        names="course",
        values="tasks",
        donut=True,
        title=title,
        description=description,
        show_legend=True,
        show_tooltip=True,
        key=key,
    )


def tasks_data_table(
    rows: Sequence[Mapping[str, Any]],
    *,
    columns: Sequence[tuple[str, str]],
    action_label: str,
    key: str,
):
    col_defs = [{"key": col_key, "label": label} for col_key, label in columns]
    return ui.data_table(
        list(rows),
        columns=col_defs,
        key=key,
        row_id="id",
        page_size=8,
        selection_mode="none",
        actions=[{"id": "detail", "label": action_label}],
    )
