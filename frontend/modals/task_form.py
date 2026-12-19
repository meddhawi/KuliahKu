"""Modal tambah dan edit tugas (dengan toggle tenggat dan dukungan bahasa ID/EN)."""

from datetime import date, datetime, time

import streamlit as st

from backend import config
from backend.errors import DomainError
from backend.services import courses as course_service
from backend.services import tasks as task_service
from frontend import i18n, state
from frontend.components import shadcn_ui as sdui


_ADD_KEYS = (
    "add_t_course",
    "add_t_title",
    "add_t_type",
    "add_t_weight",
    "add_t_notes",
    "add_t_url",
    "add_t_has_due",
    "add_t_day",
    "add_t_hour",
)


def _clear_keys(keys) -> None:
    for k in keys:
        st.session_state.pop(k, None)


def _render_add_task_body() -> None:
    lang = state.get_lang()
    course_rows = course_service.list_courses()
    if not course_rows:
        st.warning(state.tr("task_form.no_courses"))
        return
    names = {c.id: c.name for c in course_rows}
    course_ids = list(names)
    default_cid = st.session_state.get("filter_task_course")
    c_idx = course_ids.index(default_cid) if default_cid in course_ids else 0

    course_id = st.selectbox(state.tr("common.course"), course_ids, index=c_idx, format_func=names.get, key="add_t_course")
    title = st.text_input(state.tr("common.title"), placeholder=state.tr("task_form.title_placeholder"), key="add_t_title")
    m1, m2 = st.columns([1.3, 1.0])
    assessment_type = m1.selectbox(
        state.tr("task_form.assessment_type"),
        config.ASSESSMENT_TYPES,
        index=0,
        format_func=lambda v: i18n.assessment_label(v, lang),
        key="add_t_type",
    )
    weight = m2.number_input(
        state.tr("task_form.weight"),
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=5.0,
        key="add_t_weight",
    )
    notes = st.text_area(state.tr("common.notes"), placeholder=state.tr("task_form.notes_placeholder"), height=84, key="add_t_notes")
    source_url = st.text_input(
        state.tr("task_form.source_url"),
        placeholder=state.tr("task_form.source_url_placeholder"),
        key="add_t_url",
    )
    has_deadline = st.toggle(state.tr("task_form.toggle_due"), value=False, key="add_t_has_due")

    day = None
    hour = time(23, 59)
    if has_deadline:
        c1, c2 = st.columns(2)
        day = c1.date_input(state.tr("task_form.due_date"), value=date.today(), key="add_t_day")
        hour = c2.time_input(state.tr("task_form.due_time"), value=time(23, 59), key="add_t_hour")
    else:
        st.caption(state.tr("task_form.unconfirmed_hint"))

    b1, b2, _ = st.columns([1.3, 0.9, 1.4])
    with b1:
        save_clicked = sdui.button(state.tr("common.save_task"), key="add_t_save", variant="default", width="stretch")
    with b2:
        cancel_clicked = sdui.button(state.tr("common.cancel"), key="add_t_cancel", variant="outline", width="stretch")
    if save_clicked:
        try:
            due = datetime.combine(day, hour, config.WIB) if has_deadline and day else None
            task_service.create_task(
                course_id,
                title,
                due_at=due,
                notes=notes,
                weight=float(weight),
                assessment_type=assessment_type,
                source_url=source_url,
            )
        except DomainError as err:
            st.error(i18n.translate_error(str(err), lang))
        else:
            _clear_keys(_ADD_KEYS)
            state.notify(state.tr("task_form.added_toast"))
            st.rerun()
    if cancel_clicked:
        _clear_keys(_ADD_KEYS)
        st.rerun()


def _render_edit_task_body(task_id: int) -> None:
    lang = state.get_lang()
    task = task_service.get_task(task_id)
    if not task:
        st.error(state.tr("task_form.not_found"))
        return
    course_rows = course_service.list_courses()
    names = {c.id: c.name for c in course_rows}
    course_ids = list(names)
    c_idx = course_ids.index(task.course_id) if task.course_id in course_ids else 0

    existing_day = date.today()
    existing_hour = time(23, 59)
    has_existing_due = task.due_at is not None
    if has_existing_due:
        local = datetime.fromisoformat(task.due_at).astimezone(config.WIB)
        existing_day = local.date()
        existing_hour = local.time().replace(second=0, microsecond=0)

    prefix = f"edit_t_{task_id}"
    course_id = st.selectbox(state.tr("common.course"), course_ids, index=c_idx, format_func=names.get, key=f"{prefix}_course")
    title = st.text_input(state.tr("common.title"), value=task.title, key=f"{prefix}_title")
    type_idx = config.ASSESSMENT_TYPES.index(task.assessment_type) if task.assessment_type in config.ASSESSMENT_TYPES else 0
    m1, m2 = st.columns([1.3, 1.0])
    assessment_type = m1.selectbox(
        state.tr("task_form.assessment_type"),
        config.ASSESSMENT_TYPES,
        index=type_idx,
        format_func=lambda v: i18n.assessment_label(v, lang),
        key=f"{prefix}_type",
    )
    weight = m2.number_input(
        state.tr("task_form.weight"),
        min_value=0.0,
        max_value=100.0,
        value=max(0.0, min(100.0, float(task.weight or 0.0))),
        step=5.0,
        key=f"{prefix}_weight",
    )
    notes = st.text_area(state.tr("common.notes"), value=task.notes, height=84, key=f"{prefix}_notes")
    source_url = st.text_input(
        state.tr("task_form.source_url"),
        value=task.source_url,
        placeholder=state.tr("task_form.source_url_placeholder"),
        key=f"{prefix}_url",
    )
    has_deadline = st.toggle(state.tr("task_form.toggle_due"), value=has_existing_due, key=f"{prefix}_has_due")

    day = None
    hour = existing_hour
    if has_deadline:
        c1, c2 = st.columns(2)
        day = c1.date_input(state.tr("task_form.due_date"), value=existing_day, key=f"{prefix}_day")
        hour = c2.time_input(state.tr("task_form.due_time"), value=existing_hour, key=f"{prefix}_hour")
    else:
        st.caption(state.tr("task_form.unconfirmed_edit_hint"))

    b1, b2, _ = st.columns([1.2, 0.9, 1.5])
    with b1:
        save_edit = sdui.button(state.tr("common.save"), key=f"{prefix}_save", variant="default", width="stretch")
    with b2:
        cancel_edit = sdui.button(state.tr("common.cancel"), key=f"{prefix}_cancel", variant="outline", width="stretch")
    if save_edit:
        try:
            due = datetime.combine(day, hour, config.WIB) if has_deadline and day else None
            task_service.update_task(
                task_id,
                course_id,
                title,
                due_at=due,
                notes=notes,
                weight=float(weight),
                assessment_type=assessment_type,
                source_url=source_url,
            )
        except DomainError as err:
            st.error(i18n.translate_error(str(err), lang))
        else:
            _clear_keys(
                f"{prefix}_{suffix}"
                for suffix in ("course", "title", "type", "weight", "notes", "url", "has_due", "day", "hour")
            )
            state.notify(state.tr("task_form.updated_toast"))
            st.rerun()
    if cancel_edit:
        _clear_keys(
            f"{prefix}_{suffix}"
            for suffix in ("course", "title", "type", "weight", "notes", "url", "has_due", "day", "hour")
        )
        st.rerun()


def open_add_task_modal() -> None:
    st.dialog(state.tr("task_form.add_title"))(_render_add_task_body)()


def open_edit_task_modal(task_id: int) -> None:
    st.dialog(state.tr("task_form.edit_title"))(_render_edit_task_body)(task_id)
