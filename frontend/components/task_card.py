"""Komponen kartu tugas atomik yang terhubung ke service tugas."""

from html import escape

import streamlit as st

from backend import config
from backend.errors import DomainError
from backend.models import Task
from backend.services import tasks as task_service
from frontend import formatters, i18n, state
from frontend.components import shadcn_ui as sdui
from frontend.components.badges import course_tag_html


def _handle_status_change(task_id: int, widget_key: str) -> None:
    new_status = st.session_state[widget_key]
    try:
        task_service.change_status(task_id, new_status)
    except DomainError as err:
        state.notify(i18n.translate_error(str(err), state.get_lang()), icon=":material/warning:")
    else:
        state.notify(state.tr("common.status_changed", status=new_status))


def render_task_card(task: Task, key_prefix: str, on_open_detail) -> None:
    lang = state.get_lang()
    deadline_str, is_late = formatters.format_deadline(task, lang)
    sel_prefix, _ = formatters.status_style_keys(task.status)
    meta_cls = "kk-task-meta kk-task-meta-late" if is_late else "kk-task-meta"
    late_chip = f"<span class='kk-late-chip'>{escape(state.tr('common.overdue'))}</span>" if is_late else ""
    ref_text = f" · {state.tr('common.sources_count', count=task.ref_count)}" if task.ref_count else ""
    has_link = (task.source_url or "").strip().lower().startswith(("http://", "https://"))
    link_text = f" · {state.tr('tasks.source_link_short')}" if has_link else ""
    tag_chip_parts = []
    if task.assessment_type and task.assessment_type != "Tugas":
        tag_chip_parts.append(i18n.assessment_label(task.assessment_type, lang))
    if task.weight > 0:
        tag_chip_parts.append(f"{task.weight:g}%")
    tag_chip = " · ".join(tag_chip_parts)

    with st.container(border=True):
        c_left, c_right = st.columns([3.1, 1.45], vertical_alignment="center")
        with c_left:
            st.markdown(course_tag_html(task.course_name, task.course_color, chip=tag_chip), unsafe_allow_html=True)
            if sdui.button(task.title, key=f"{key_prefix}_open_{task.id}", variant="link", size="sm"):
                on_open_detail(task.id)
            st.markdown(
                f"<div class='{meta_cls}'>{escape(deadline_str)}{escape(ref_text)}{escape(link_text)}{late_chip}</div>",
                unsafe_allow_html=True,
            )
        with c_right:
            widget_key = f"{key_prefix}_status_{task.id}"
            if st.session_state.get(widget_key) != task.status:
                st.session_state[widget_key] = task.status
            with st.container(key=f"{sel_prefix}_{key_prefix}_{task.id}"):
                st.selectbox(
                    state.tr("common.status"),
                    config.STATUSES,
                    key=widget_key,
                    on_change=_handle_status_change,
                    args=(task.id, widget_key),
                    label_visibility="collapsed",
                )
