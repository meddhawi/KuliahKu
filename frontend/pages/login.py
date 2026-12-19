"""Halaman Login full-screen split-layout (Python Streamlit) — vertikal & horizontal presisi."""

from html import escape

from typing import Optional

import streamlit as st

from backend.services import auth as auth_service
from backend.services import settings as settings_service
from frontend import state
from frontend.components.theme_toggle import render_prefs_toggle
from frontend.theme import FULLSCREEN_LOGIN_CSS, LOGO_SVG, hero_svg


def _complete_login(
    identifier: str,
    password: str = "",
    display_name: str = "",
    remember: Optional[bool] = False,
) -> None:
    if remember is not None:
        cleaned_id = (identifier or "").strip() if remember else ""
        st.session_state["login_remembered_id"] = cleaned_id
        settings_service.set_remembered_identifier(cleaned_id)
    st.session_state["login_show_forgot"] = False
    user = auth_service.login_free_access(identifier, password, display_name=display_name)
    state.set_current_user(user)
    state.notify(state.tr("login.welcome_toast", name=user.display_name))
    st.rerun()


def render() -> None:
    st.markdown(FULLSCREEN_LOGIN_CSS, unsafe_allow_html=True)
    is_signup = st.session_state.get("login_mode") == "signup"

    # Floating sibling pills di pojok kanan atas (Moon/Sun + Globe ID/EN)
    with st.container(key="login_prefs_bar"):
        render_prefs_toggle(key_prefix="login")

    with st.container(key="login_split_shell"):
        left_col, right_col = st.columns([1.0, 1.0], gap="small")

        with left_col:
            with st.container(key="login_left_panel", vertical_alignment="distribute"):
                st.markdown(
                    f"<div class='kk-brand'>{LOGO_SVG}<span>KuliahKu</span></div>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    "<div class='kk-login-art-wrap'>"
                    f"{hero_svg(width=410, height=245, align='center')}"
                    f"<div class='kk-login-art-heading'>{escape(state.tr('login.panel_heading'))}</div>"
                    f"<p class='kk-login-art-caption'>{escape(state.tr('login.panel_caption'))}</p>"
                    "</div>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f"<div class='kk-env-tag' style='text-align:left;'>{escape(state.tr('login.footer_note'))}</div>",
                    unsafe_allow_html=True,
                )

        with right_col:
            with st.container(key="login_right_panel", vertical_alignment="center", horizontal_alignment="center"):
                with st.container(key="login_form_wrap"):
                    title_key = "login.signup_title" if is_signup else "login.title"
                    st.markdown(f"<h1 class='kk-login-title'>{escape(state.tr(title_key))}</h1>", unsafe_allow_html=True)

                    prompt_text = state.tr("login.have_account" if is_signup else "login.no_account")
                    switch_label = state.tr("login.switch_signin" if is_signup else "login.switch_signup")
                    with st.container(key="login_switch_row", horizontal=True, vertical_alignment="center"):
                        st.markdown(f"<span class='kk-login-sub'>{escape(prompt_text)}</span>", unsafe_allow_html=True)
                        if st.button(switch_label, type="tertiary", key="login_mode_switch"):
                            st.session_state["login_mode"] = "signin" if is_signup else "signup"
                            st.session_state["login_show_forgot"] = False
                            st.rerun()

                    with st.form("login_form", border=False):
                        full_name = ""
                        if is_signup:
                            full_name = st.text_input(
                                state.tr("login.name_label"),
                                placeholder=state.tr("login.name_placeholder"),
                                key="login_fullname_input",
                            )

                        identifier = st.text_input(
                            state.tr("login.identifier_label"),
                            value=st.session_state.get("login_remembered_id", ""),
                            placeholder=state.tr("login.identifier_placeholder"),
                            key="login_identifier_input",
                        )
                        password = st.text_input(
                            state.tr("login.password_label"),
                            type="password",
                            placeholder=state.tr("login.password_placeholder"),
                            key="login_password_input",
                        )

                        opt_left, opt_right = st.columns([1.2, 1.0], vertical_alignment="center")
                        remember = opt_left.checkbox(
                            state.tr("login.remember_me"),
                            value=bool(st.session_state.get("login_remembered_id")),
                            key="login_remember_cb",
                        )
                        with opt_right.container(key="login_forgot_wrap"):
                            forgot_clicked = st.form_submit_button(
                                state.tr("login.forgot_password"),
                                type="tertiary",
                                use_container_width=False,
                            )

                        submit_label = state.tr("login.signup_submit" if is_signup else "login.submit")
                        submitted = st.form_submit_button(
                            submit_label,
                            type="primary",
                            use_container_width=True,
                        )

                    if forgot_clicked:
                        st.session_state["login_show_forgot"] = True
                    if st.session_state.get("login_show_forgot"):
                        st.info(state.tr("login.forgot_info"))

                    if submitted:
                        _complete_login(identifier, password, display_name=full_name, remember=remember)

                    st.markdown(
                        f"<div class='kk-or-divider'><span>{escape(state.tr('login.or'))}</span></div>",
                        unsafe_allow_html=True,
                    )

                    g_col, gh_col = st.columns(2, gap="small")
                    with g_col.container(key="oauth_google"):
                        if st.button(state.tr("login.google"), key="login_google_btn", use_container_width=True):
                            _complete_login("google-demo@kuliahku.local", display_name="Google Demo", remember=None)
                    with gh_col.container(key="oauth_github"):
                        if st.button(state.tr("login.github"), key="login_github_btn", use_container_width=True):
                            _complete_login("github-demo@kuliahku.local", display_name="GitHub Demo", remember=None)
