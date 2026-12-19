"""Halaman Mata kuliah — KPI shadcn, donut chart distribusi, progress, dan CRUD."""

from html import escape

import streamlit as st

from backend import config
from backend.errors import DomainError
from backend.services import courses as course_service
from backend.services import tasks as task_service
from frontend import i18n, state
from frontend.components import shadcn_ui as sdui
from frontend.modals.course_form import open_edit_course_modal


def render() -> None:
    lang = state.get_lang()
    st.markdown(
        f"<h1 class='kk-page-title'>{escape(state.tr('courses.title'))}</h1>"
        f"<p class='kk-page-sub'>{escape(state.tr('courses.subtitle'))}</p>",
        unsafe_allow_html=True,
    )

    stats = course_service.list_course_stats()
    total_courses = len(stats)
    total_tasks = sum(s.total_tasks for s in stats)
    total_mats = sum(s.material_count for s in stats)

    m1, m2, m3 = st.columns(3, gap="small")
    with m1:
        sdui.metric_card(state.tr("courses.kpi_courses"), total_courses, key="mk_kpi_courses")
    with m2:
        sdui.metric_card(state.tr("courses.kpi_tasks"), total_tasks, key="mk_kpi_tasks")
    with m3:
        sdui.metric_card(state.tr("courses.kpi_materials"), total_mats, key="mk_kpi_mats")

    st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)

    color_options = [hx for hx, _ in config.COLOR_PALETTE]
    with st.expander(state.tr("courses.add_expander")):
        with st.form("add_course_form", clear_on_submit=True):
            c1, c2, c3 = st.columns([2.6, 1.1, 1], vertical_alignment="bottom")
            cname = c1.text_input(state.tr("courses.name_label"), placeholder=state.tr("courses.name_placeholder"))
            color_choice = c2.selectbox(
                state.tr("courses.color_label"),
                color_options,
                format_func=lambda hx: i18n.color_label(hx, lang),
            )
            submit_c = c3.form_submit_button(state.tr("common.save"), type="primary", use_container_width=True)
        if submit_c:
            try:
                course_service.create_course(cname, color_choice)
            except DomainError as err:
                st.error(i18n.translate_error(str(err), lang))
            else:
                state.notify(state.tr("courses.added_toast"))
                st.rerun()

    if not stats:
        sdui.alert(state.tr("courses.empty"), key="mk_empty_alert")
        return

    left_col, right_col = st.columns([1.85, 1.0], gap="large")
    with left_col:
        for cs in stats:
            c_pct = task_service.completion_percent(cs.completed_tasks, cs.total_tasks)
            card_meta = state.tr(
                "courses.card_meta",
                done=cs.completed_tasks,
                total=cs.total_tasks,
                pct=c_pct,
                mats=cs.material_count,
            )
            with st.container(border=True):
                a, b, c, d, e = st.columns([1.95, 0.88, 0.95, 0.68, 0.96], vertical_alignment="center")
                with a:
                    st.markdown(
                        "<div style='display:flex; align-items:center; gap:8px; font-weight:600; font-size:0.96rem; margin-bottom:2px;'>"
                        f"<span class='kk-dot' style='background:{escape(cs.color)}; width:9px; height:9px;'></span>"
                        f"<span style='color:var(--kk-heading);'>{escape(cs.name)}</span>"
                        "</div>"
                        f"<div class='kk-task-meta' style='margin-bottom:4px;'>{escape(card_meta)}</div>",
                        unsafe_allow_html=True,
                    )
                    sdui.progress(c_pct, key=f"mk_prog_{cs.id}")
                with b:
                    if sdui.button(state.tr("courses.go_tasks"), key=f"mk_tasks_{cs.id}", variant="outline", size="sm", width="stretch"):
                        state.open_tasks_for_course(cs.id)
                        st.rerun()
                with c:
                    if sdui.button(state.tr("courses.go_library"), key=f"mk_lib_{cs.id}", variant="outline", size="sm", width="stretch"):
                        state.open_library_for_course(cs.id)
                        st.rerun()
                with d:
                    if sdui.button(state.tr("common.edit"), key=f"mk_edit_{cs.id}", variant="secondary", size="sm", width="stretch"):
                        open_edit_course_modal(cs.id)
                with e.container(key=f"danger_mk_{cs.id}"):
                    with st.popover(state.tr("common.delete"), use_container_width=True):
                        st.caption(state.tr("courses.confirm_delete", name=cs.name))
                        if sdui.button(state.tr("common.confirm_delete"), key=f"mk_del_ok_{cs.id}", variant="destructive", size="sm", width="stretch"):
                            try:
                                course_service.delete_course(cs.id)
                            except DomainError as err:
                                st.warning(i18n.translate_error(str(err), lang))
                            else:
                                state.notify(state.tr("courses.deleted_toast"))
                                st.rerun()

    with right_col:
        sdui.course_donut_chart(
            stats,
            other_label=state.tr("courses.other"),
            title=state.tr("courses.donut_title"),
            description=state.tr("courses.donut_desc"),
            key="mk_donut_chart",
        )
