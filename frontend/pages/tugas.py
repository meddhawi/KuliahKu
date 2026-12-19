"""Halaman Daftar tugas — tampilan Kartu & shadcn Data Table dengan filter."""

from html import escape

import streamlit as st

from backend import config
from backend.services import courses as course_service
from backend.services import tasks as task_service
from frontend import formatters, i18n, state
from frontend.components import shadcn_ui as sdui
from frontend.components.task_card import render_task_card
from frontend.modals.task_detail import open_task_detail_modal
from frontend.modals.task_form import open_add_task_modal


def render() -> None:
    lang = state.get_lang()
    h1, h2 = st.columns([3.4, 1.15], vertical_alignment="center")
    h1.markdown(
        f"<h1 class='kk-page-title'>{escape(state.tr('tasks.title'))}</h1>"
        f"<p class='kk-page-sub'>{escape(state.tr('tasks.subtitle'))}</p>",
        unsafe_allow_html=True,
    )
    with h2:
        if sdui.button(state.tr("home.add_task"), key="tasks_add_btn", variant="default", width="stretch"):
            open_add_task_modal()

    course_rows = course_service.list_courses()
    course_opts = [None] + [c.id for c in course_rows]
    course_labels = {None: state.tr("common.all_courses"), **{c.id: c.name for c in course_rows}}
    status_opts = ["Semua status", "__overdue__", *config.STATUSES]
    status_labels = {
        "Semua status": state.tr("common.all_statuses"),
        "__overdue__": state.tr("tasks.filter_overdue"),
        **{s: s for s in config.STATUSES},
    }
    sort_opts = ["deadline", "priority"]
    sort_labels = {
        "deadline": state.tr("tasks.sort_deadline"),
        "priority": state.tr("tasks.sort_priority"),
    }

    cur_course = st.session_state["filter_task_course"]
    if cur_course not in course_opts:
        cur_course = None
        st.session_state["filter_task_course"] = None

    cur_status = st.session_state["filter_task_status"]
    if cur_status not in status_opts:
        cur_status = "Semua status"
        st.session_state["filter_task_status"] = cur_status

    cur_sort = st.session_state.get("filter_task_sort", "deadline")
    if cur_sort not in sort_opts:
        cur_sort = "deadline"
        st.session_state["filter_task_sort"] = cur_sort

    f1, f2, f3, f4 = st.columns([1.2, 1.05, 1.15, 1.5], vertical_alignment="center")
    sel_course = f1.selectbox(
        state.tr("common.course"),
        course_opts,
        index=course_opts.index(cur_course),
        format_func=course_labels.get,
        label_visibility="collapsed",
    )
    st.session_state["filter_task_course"] = sel_course

    sel_status = f2.selectbox(
        state.tr("common.status"),
        status_opts,
        index=status_opts.index(cur_status),
        format_func=status_labels.get,
        label_visibility="collapsed",
    )
    st.session_state["filter_task_status"] = sel_status

    sel_sort = f3.selectbox(
        state.tr("tasks.sort_label"),
        sort_opts,
        index=sort_opts.index(cur_sort),
        format_func=sort_labels.get,
        label_visibility="collapsed",
        key="filter_task_sort_sel",
    )
    st.session_state["filter_task_sort"] = sel_sort

    search_text = f4.text_input(
        state.tr("tasks.search_placeholder"),
        value=st.session_state["filter_task_query"],
        placeholder=state.tr("tasks.search_placeholder"),
        label_visibility="collapsed",
        key="filter_task_query_input",
    )
    st.session_state["filter_task_query"] = search_text

    total_all = len(task_service.list_tasks())
    rows = task_service.list_tasks(
        course_id=sel_course,
        status=None if sel_status in ("Semua status", "__overdue__") else sel_status,
        search_text=search_text,
        overdue_only=(sel_status == "__overdue__"),
        sort_by=sel_sort,
    )

    v_left, v_right = st.columns([2.5, 1.0], vertical_alignment="center")
    v_left.caption(state.tr("tasks.count_summary", shown=len(rows), total=total_all))
    with v_right:
        view_mode = sdui.tabs(
            ("cards", "table"),
            value="cards",
            format_func=lambda v: state.tr("tasks.view_cards" if v == "cards" else "tasks.view_table"),
            label=state.tr("tasks.title"),
            key="tasks_view_tabs",
        )

    if not rows:
        sdui.alert(state.tr("tasks.empty"), key="tasks_empty_alert")
        return

    if view_mode == "table":
        table_rows = []
        for task in rows:
            deadline_str, is_late = formatters.format_deadline(task, lang)
            suffix = f" ({state.tr('common.overdue')})" if is_late else ""
            table_rows.append(
                {
                    "id": task.id,
                    "title": task.title,
                    "course": task.course_name,
                    "type": i18n.assessment_label(task.assessment_type, lang),
                    "weight": f"{task.weight:g}%" if task.weight > 0 else "-",
                    "deadline": f"{deadline_str}{suffix}",
                    "status": task.status,
                }
            )
        result = sdui.tasks_data_table(
            table_rows,
            columns=(
                ("title", state.tr("tasks.col_title")),
                ("course", state.tr("tasks.col_course")),
                ("type", state.tr("tasks.col_type")),
                ("weight", state.tr("tasks.col_weight")),
                ("deadline", state.tr("tasks.col_deadline")),
                ("status", state.tr("tasks.col_status")),
            ),
            action_label=state.tr("tasks.action_detail"),
            key="tasks_shadcn_table",
        )
        if result and getattr(result, "action", None):
            open_task_detail_modal(int(result.action.row_id))
        return

    for task in rows:
        render_task_card(task, "list", open_task_detail_modal)
