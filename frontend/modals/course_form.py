"""Modal edit mata kuliah (nama dan warna penanda)."""

import streamlit as st

from backend import config
from backend.errors import DomainError
from backend.services import courses as course_service
from frontend import i18n, state


def _render_edit_course_body(course_id: int) -> None:
    lang = state.get_lang()
    course = course_service.get_course(course_id)
    if not course:
        st.error(i18n.translate_error("Mata kuliah tidak ditemukan.", lang))
        return

    color_options = [hx for hx, _ in config.COLOR_PALETTE]
    current_hex = course.color.upper()
    if current_hex not in color_options:
        color_options.insert(0, current_hex)

    with st.form(f"modal_edit_course_{course_id}"):
        name = st.text_input(state.tr("courses.name_label"), value=course.name)
        color = st.selectbox(
            state.tr("courses.color_label"),
            color_options,
            index=color_options.index(current_hex),
            format_func=lambda hx: i18n.color_label(hx, lang),
        )
        b1, b2, _ = st.columns([1.2, 0.9, 1.5])
        submitted = b1.form_submit_button(state.tr("common.save"), type="primary", use_container_width=True)
        cancelled = b2.form_submit_button(state.tr("common.cancel"), use_container_width=True)

    if cancelled:
        st.rerun()
    if submitted:
        try:
            course_service.update_course(course_id, name, color)
        except DomainError as err:
            st.error(i18n.translate_error(str(err), lang))
        else:
            state.notify(state.tr("courses.updated_toast"))
            st.rerun()


def open_edit_course_modal(course_id: int) -> None:
    st.dialog(state.tr("courses.edit_dialog"))(_render_edit_course_body)(course_id)
