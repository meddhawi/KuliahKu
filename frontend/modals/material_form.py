"""Modal tambah dan edit metadata materi PDF."""

import streamlit as st

from backend import config
from backend.errors import DomainError
from backend.services import courses as course_service
from backend.services import materials as mat_service
from frontend import i18n, state


def _render_add_material_body() -> None:
    lang = state.get_lang()
    course_rows = course_service.list_courses()
    if not course_rows:
        st.warning(state.tr("library.no_courses"))
        return
    names = {c.id: c.name for c in course_rows}
    c_ids = list(names)
    default_cid = st.session_state.get("filter_lib_course")
    c_idx = c_ids.index(default_cid) if default_cid in c_ids else 0

    with st.form("modal_add_pdf"):
        course_id = st.selectbox(state.tr("common.course"), c_ids, index=c_idx, format_func=names.get)
        title = st.text_input(state.tr("library.module_title"), placeholder=state.tr("library.module_placeholder"))
        uploaded = st.file_uploader(state.tr("library.upload_label"))
        st.caption(state.tr("library.pdf_auto_hint"))
        c1, c2 = st.columns(2)
        page_count = c1.number_input(state.tr("library.page_count_est"), min_value=1, value=10, step=1)
        sample_page = c2.number_input(state.tr("library.sample_page"), min_value=1, value=1, step=1)
        sample_quote = st.text_area(
            state.tr("library.sample_quote"),
            placeholder=state.tr("library.sample_quote_placeholder"),
            height=80,
        )
        m1, m2 = st.columns([1.2, 1.3], vertical_alignment="center")
        study_status = m1.selectbox(
            state.tr("library.study_status"),
            config.STUDY_STATUSES,
            index=0,
            format_func=lambda v: i18n.study_status_label(v, lang),
        )
        can_index = m2.checkbox(state.tr("library.can_index_label"), value=True)
        b1, b2, _ = st.columns([1.2, 0.9, 1.4])
        submitted = b1.form_submit_button(state.tr("common.save"), type="primary", use_container_width=True)
        cancelled = b2.form_submit_button(state.tr("common.cancel"), use_container_width=True)

    if cancelled:
        st.rerun()
    if submitted:
        try:
            fname = uploaded.name if uploaded is not None else ""
            raw_bytes = uploaded.getvalue() if uploaded is not None else None
            fsize = len(raw_bytes) if raw_bytes is not None else 0
            mat_service.create_material(
                course_id=course_id,
                title=title,
                filename=fname,
                file_size_bytes=fsize,
                page_count=int(page_count),
                sample_page=int(sample_page),
                sample_quote=sample_quote,
                study_status=study_status,
                can_index=bool(can_index),
                pdf_bytes=raw_bytes,
            )
        except DomainError as err:
            st.error(i18n.translate_error(str(err), lang))
        else:
            state.notify(state.tr("library.added_toast"))
            st.rerun()


def _render_edit_material_body(material_id: int) -> None:
    lang = state.get_lang()
    mat = mat_service.get_material(material_id)
    if not mat:
        st.error(state.tr("library.not_found"))
        return
    course_rows = course_service.list_courses()
    names = {c.id: c.name for c in course_rows}
    c_ids = list(names)
    c_idx = c_ids.index(mat.course_id) if mat.course_id in c_ids else 0

    with st.form(f"modal_edit_pdf_{material_id}"):
        course_id = st.selectbox(state.tr("common.course"), c_ids, index=c_idx, format_func=names.get)
        title = st.text_input(state.tr("library.module_title"), value=mat.title)
        uploaded = st.file_uploader(state.tr("library.upload_replace_label"))
        c1, c2 = st.columns(2)
        page_count = c1.number_input(state.tr("library.page_count"), min_value=1, value=max(1, mat.page_count), step=1)
        sample_page = c2.number_input(state.tr("library.sample_page"), min_value=1, value=max(1, mat.sample_page), step=1)
        sample_quote = st.text_area(state.tr("library.sample_quote"), value=mat.sample_quote, height=84)
        s_idx = config.STUDY_STATUSES.index(mat.study_status) if mat.study_status in config.STUDY_STATUSES else 0
        m1, m2 = st.columns([1.2, 1.3], vertical_alignment="center")
        study_status = m1.selectbox(
            state.tr("library.study_status"),
            config.STUDY_STATUSES,
            index=s_idx,
            format_func=lambda v: i18n.study_status_label(v, lang),
        )
        can_index = m2.checkbox(state.tr("library.can_index_label"), value=bool(mat.can_index))
        b1, b2, _ = st.columns([1.2, 0.9, 1.4])
        submitted = b1.form_submit_button(state.tr("common.save"), type="primary", use_container_width=True)
        cancelled = b2.form_submit_button(state.tr("common.cancel"), use_container_width=True)

    if cancelled:
        st.rerun()
    if submitted:
        try:
            raw_bytes = uploaded.getvalue() if uploaded is not None else None
            fname = uploaded.name if uploaded is not None else mat.filename
            mat_service.update_material(
                material_id=material_id,
                course_id=course_id,
                title=title,
                page_count=int(page_count),
                sample_page=int(sample_page),
                sample_quote=sample_quote,
                study_status=study_status,
                can_index=bool(can_index),
                pdf_bytes=raw_bytes,
                filename=fname,
            )
        except DomainError as err:
            st.error(i18n.translate_error(str(err), lang))
        else:
            state.notify(state.tr("library.updated_toast"))
            st.rerun()


def open_add_material_modal() -> None:
    st.dialog(state.tr("library.add_dialog"))(_render_add_material_body)()


def open_edit_material_modal(material_id: int) -> None:
    st.dialog(state.tr("library.edit_dialog"))(_render_edit_material_body)(material_id)
