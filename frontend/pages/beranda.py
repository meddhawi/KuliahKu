"""Halaman Beranda — Agenda kuliah, KPI shadcn, tugas terdekat, progres, & grafik."""

from html import escape

import streamlit as st

from backend.services import courses as course_service
from backend.services import tasks as task_service
from frontend import formatters, state
from frontend.components import shadcn_ui as sdui
from frontend.components.progress_card import render_progress_card
from frontend.components.task_card import render_task_card
from frontend.modals.task_detail import open_task_detail_modal
from frontend.modals.task_form import open_add_task_modal
from frontend.theme import hero_svg


def render() -> None:
    lang = state.get_lang()
    all_tasks = task_service.list_tasks()
    stats = course_service.list_course_stats()
    summary = task_service.compute_summary(all_tasks)

    with st.container(key="hero_card"):
        h_left, h_right = st.columns([1.45, 1], vertical_alignment="center")
        with h_left:
            subtitle = state.tr("home.subtitle", due_today=summary.due_today, open_tasks=summary.open_tasks)
            st.markdown(
                f"<div class='kk-hero-eyebrow'>{escape(formatters.format_today_eyebrow(lang))}</div>"
                f"<h1 class='kk-hero-title'>{escape(state.tr('home.title'))}</h1>"
                f"<p class='kk-hero-sub'>{escape(subtitle)}</p>",
                unsafe_allow_html=True,
            )
            if sdui.button(state.tr("home.add_task"), key="hero_add_task", variant="default"):
                open_add_task_modal()
        with h_right:
            st.markdown(hero_svg(), unsafe_allow_html=True)

    # Baris KPI menggunakan shadcn metric_card
    k1, k2, k3, k4 = st.columns(4, gap="small")
    with k1:
        sdui.metric_card(
            state.tr("home.kpi_progress"),
            f"{summary.completion_percent}%",
            state.tr("home.done_of_total", done=summary.completed_tasks, total=summary.total_tasks),
            key="home_kpi_progress",
        )
    with k2:
        sdui.metric_card(
            state.tr("home.kpi_open"),
            summary.open_tasks,
            state.tr("home.kpi_open_desc"),
            key="home_kpi_open",
        )
    with k3:
        sdui.metric_card(
            state.tr("home.kpi_today"),
            summary.due_today,
            state.tr("home.kpi_today_desc"),
            key="home_kpi_today",
        )
    with k4:
        sdui.metric_card(
            state.tr("home.kpi_overdue"),
            summary.overdue_tasks,
            state.tr("home.kpi_overdue_desc"),
            key="home_kpi_overdue",
        )

    st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)
    col_left, col_right = st.columns([1.65, 1], gap="large")

    with col_left:
        h1, h2 = st.columns([2.2, 1], vertical_alignment="center")
        h1.markdown(f"<h2 class='kk-section-title'>{escape(state.tr('home.upcoming'))}</h2>", unsafe_allow_html=True)
        with h2:
            if sdui.button(state.tr("home.see_all"), key="home_see_all", variant="link", size="sm", width="stretch"):
                state.navigate("Tugas")
                st.rerun()

        upcoming = [t for t in all_tasks if t.status != "Completed"][:4]
        if not upcoming:
            sdui.alert(state.tr("home.empty_upcoming"), key="home_empty_alert")
        for task in upcoming:
            render_task_card(task, "home", open_task_detail_modal)

        if stats:
            st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
            sdui.course_bar_chart(
                stats,
                done_label=state.tr("home.chart_done"),
                open_label=state.tr("home.chart_open"),
                title=state.tr("home.chart_title"),
                key="home_course_bar_chart",
            )

    with col_right:
        st.markdown(
            f"<h2 class='kk-section-title' style='margin-bottom:0.55rem;'>{escape(state.tr('home.progress_title'))}</h2>",
            unsafe_allow_html=True,
        )
        render_progress_card(summary, stats)
        st.markdown("<div style='height:0.3rem;'></div>", unsafe_allow_html=True)
        if sdui.button(state.tr("home.manage_courses"), key="home_manage_courses", variant="link", size="sm"):
            state.navigate("Mata kuliah")
            st.rerun()
