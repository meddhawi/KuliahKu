"""Komponen kartu ringkasan progres kuliah menggunakan shadcn Progress."""

from html import escape

import streamlit as st

from backend.models import CourseStats, DashboardSummary
from backend.services import tasks as task_service
from frontend import state
from frontend.components import shadcn_ui as sdui


def render_progress_card(summary: DashboardSummary, stats: list[CourseStats]) -> None:
    with st.container(border=True):
        done_meta = escape(state.tr("home.done_of_total", done=summary.completed_tasks, total=summary.total_tasks))
        st.markdown(
            "<div class='kk-pct-row'>"
            f"<span class='kk-pct-num'>{summary.completion_percent}%</span>"
            f"<span class='kk-pct-meta'>{done_meta}</span>"
            "</div>",
            unsafe_allow_html=True,
        )
        sdui.progress(summary.completion_percent, key="prog_overall")
        if summary.overdue_tasks > 0:
            st.markdown(
                f"<div class='kk-overdue-note'>{escape(state.tr('home.overdue_count', count=summary.overdue_tasks))}</div>",
                unsafe_allow_html=True,
            )

        for cs in stats:
            c_pct = task_service.completion_percent(cs.completed_tasks, cs.total_tasks)
            st.markdown(
                "<div class='kk-course-prog'>"
                "<div class='kk-course-prog-head'>"
                "<span class='kk-course-prog-name'>"
                f"<span class='kk-dot' style='background:{escape(cs.color)};'></span>"
                f"{escape(cs.name)}"
                "</span>"
                f"<span class='kk-course-prog-count'>{cs.completed_tasks}/{cs.total_tasks}</span>"
                "</div>"
                "</div>",
                unsafe_allow_html=True,
            )
            sdui.progress(c_pct, key=f"prog_course_{cs.id}")
