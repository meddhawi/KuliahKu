"""Entrypoint tipis frontend KuliahKu (Streamlit)."""

import streamlit as st

from backend import db
from backend.services import seed as seed_service
from frontend import state
from frontend.components.layout import render_footer, render_topbar
from frontend.modals.task_form import open_edit_task_modal
from frontend.pages import beranda, login, mata_kuliah, pencarian, pustaka, tugas
from frontend.theme import build_css

_ROUTES = {
    "Beranda": beranda.render,
    "Tugas": tugas.render,
    "Mata kuliah": mata_kuliah.render,
    "Pustaka": pustaka.render,
    "Pencarian": pencarian.render,
}


def main() -> None:
    st.set_page_config(page_title="KuliahKu", layout="wide", initial_sidebar_state="collapsed")
    db.initialize()
    seed_service.seed_demo_if_first_run()
    state.init_state()
    state.apply_pending_resets()

    st.markdown(build_css(state.get_theme_mode()), unsafe_allow_html=True)
    state.flush_toast()

    if not state.is_logged_in():
        login.render()
        return

    render_topbar()

    pending = state.pop_modal()
    if pending and pending[0] == "edit_task":
        open_edit_task_modal(pending[1])

    page_renderer = _ROUTES.get(st.session_state["page"], beranda.render)
    page_renderer()

    render_footer()


if __name__ == "__main__":
    main()
