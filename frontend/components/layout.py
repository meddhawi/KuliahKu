"""Komponen navigasi atas (topbar), kontrol preferensi tema/bahasa, dan footer."""

from html import escape

import streamlit as st

from backend.services import seed as seed_service
from frontend import state
from frontend.components import shadcn_ui as sdui
from frontend.components.theme_toggle import render_prefs_toggle
from frontend.theme import LOGO_SVG


def render_topbar() -> None:
    cols = st.columns([1.3, 0.85, 0.72, 1.08, 0.82, 0.92, 1.65], vertical_alignment="center")
    cols[0].markdown(f"<div class='kk-brand'>{LOGO_SVG}<span>KuliahKu</span></div>", unsafe_allow_html=True)

    current = st.session_state["page"]
    for idx, page_key in enumerate(state.PAGES, start=1):
        btn_variant = "secondary" if current == page_key else "ghost"
        with cols[idx]:
            if sdui.button(
                state.tr(f"nav.{page_key}"),
                key=f"nav_{page_key}",
                variant=btn_variant,
                size="sm",
                width="stretch",
            ):
                state.navigate(page_key)
                st.rerun()

    with cols[6].container(key="topbar_prefs_wrap"):
        render_prefs_toggle(key_prefix="topbar")
    sdui.separator(key="topbar_sep")


def render_footer() -> None:
    st.markdown("<div style='height:1.4rem;'></div>", unsafe_allow_html=True)
    sdui.separator(key="footer_sep")
    f_av, f1, f2, f3 = st.columns([0.42, 3.2, 1.05, 1.35], vertical_alignment="center")
    with f_av:
        sdui.avatar(state.get_current_user_name(), key="footer_user_avatar", size="sm")
    user_label = escape(state.tr("chrome.logged_in_as", name=state.get_current_user_name()))
    f1.markdown(
        f"<div class='kk-footer-text'>{user_label} · {state.tr('chrome.footer_info')}</div>",
        unsafe_allow_html=True,
    )
    with f2:
        if sdui.button(state.tr("chrome.logout"), key="logout_btn", variant="outline", size="sm", width="stretch"):
            state.logout()
            state.notify(state.tr("chrome.logout_toast"), icon=":material/logout:")
            st.rerun()
    with f3:
        with st.popover(state.tr("chrome.reset_demo"), use_container_width=True):
            st.caption(state.tr("chrome.reset_caption"))
            if sdui.button(
                state.tr("chrome.reset_confirm"),
                key="confirm_reset_demo",
                variant="destructive",
                size="sm",
                width="stretch",
            ):
                seed_service.reset_demo_data()
                state.reset_search_state()
                state.navigate("Beranda")
                state.notify(state.tr("chrome.reset_toast"))
                st.rerun()
