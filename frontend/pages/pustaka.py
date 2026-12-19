"""Halaman Pustaka materi — alert, shadcn badges, pratinjau kutipan, edit, dan hapus."""

from html import escape

import streamlit as st

from backend import config
from backend.errors import DomainError
from backend.services import courses as course_service
from backend.services import materials as mat_service
from frontend import formatters, i18n, state
from frontend.components import shadcn_ui as sdui
from frontend.modals.material_form import open_add_material_modal, open_edit_material_modal
from frontend.modals.source_preview import open_source_preview_modal


def _handle_study_status_change(material_id: int, widget_key: str) -> None:
    new_status = st.session_state[widget_key]
    try:
        mat_service.change_study_status(material_id, new_status)
    except DomainError as err:
        state.notify(i18n.translate_error(str(err), state.get_lang()), icon=":material/warning:")
    else:
        label = i18n.study_status_label(new_status, state.get_lang())
        state.notify(state.tr("library.study_status_changed", status=label))


def render() -> None:
    lang = state.get_lang()
    h1, h2 = st.columns([3.4, 1.15], vertical_alignment="center")
    h1.markdown(
        f"<h1 class='kk-page-title'>{escape(state.tr('library.title'))}</h1>"
        f"<p class='kk-page-sub'>{escape(state.tr('library.subtitle'))}</p>",
        unsafe_allow_html=True,
    )
    with h2:
        if sdui.button(state.tr("library.add_pdf"), key="lib_add_pdf", variant="default", width="stretch"):
            open_add_material_modal()

    sdui.alert(state.tr("library.notice_title"), state.tr("library.notice_desc"), key="lib_meta_alert")
    st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)

    course_rows = course_service.list_courses()
    course_opts = [None] + [c.id for c in course_rows]
    course_labels = {None: state.tr("common.all_courses"), **{c.id: c.name for c in course_rows}}
    cur_c = st.session_state["filter_lib_course"]
    if cur_c not in course_opts:
        cur_c = None
        st.session_state["filter_lib_course"] = None

    f1, f2, _ = st.columns([1.45, 0.9, 2.65], vertical_alignment="center")
    sel_course = f1.selectbox(
        state.tr("common.course"),
        course_opts,
        index=course_opts.index(cur_c),
        format_func=course_labels.get,
        label_visibility="collapsed",
    )
    st.session_state["filter_lib_course"] = sel_course

    mats = mat_service.list_materials(sel_course)
    f2.markdown(f"<div class='kk-task-meta' style='font-size:0.82rem;'>{escape(state.tr('library.doc_count', count=len(mats)))}</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)
    if not mats:
        sdui.alert(state.tr("library.empty"), key="lib_empty_alert")
        return

    for mat in mats:
        if mat.chunk_count > 0:
            chip = state.tr("library.chip_indexed", chunks=mat.chunk_count)
            chip_variant = "default"
        elif mat.is_sample:
            chip = state.tr("library.chip_sample")
            chip_variant = "secondary"
        else:
            chip = state.tr("library.chip_meta")
            chip_variant = "outline"
        license_badge = (
            (state.tr("library.license_allowed"), "outline")
            if mat.can_index
            else (state.tr("library.license_blocked"), "destructive")
        )
        badge_items = [
            (mat.course_name, "default"),
            ("PDF", "outline"),
            (chip, chip_variant),
            license_badge,
            (state.tr("library.pages_short", pages=mat.page_count), "outline"),
        ]
        size_label = formatters.format_file_size(mat.file_size_bytes)
        if size_label:
            badge_items.append((size_label, "outline"))

        with st.container(border=True):
            top_left, top_right = st.columns([3.1, 1.25], vertical_alignment="center")
            with top_left:
                sdui.badges(badge_items, key=f"lib_badges_{mat.id}")
                st.markdown(f"<div class='kk-item-title'>{escape(mat.title)}</div>", unsafe_allow_html=True)
                if mat.filename:
                    st.markdown(f"<div class='kk-task-meta' style='margin-bottom:0.45rem;'>{escape(mat.filename)}</div>", unsafe_allow_html=True)
            with top_right:
                study_key = f"lib_study_{mat.id}"
                cur_study = mat.study_status if mat.study_status in config.STUDY_STATUSES else config.STUDY_STATUSES[0]
                if st.session_state.get(study_key) != cur_study:
                    st.session_state[study_key] = cur_study
                st.selectbox(
                    state.tr("library.study_status"),
                    config.STUDY_STATUSES,
                    key=study_key,
                    format_func=lambda v: i18n.study_status_label(v, lang),
                    on_change=_handle_study_status_change,
                    args=(mat.id, study_key),
                    label_visibility="collapsed",
                )
            a1, a2, a3, a4, _ = st.columns([1.08, 1.55, 0.72, 0.96, 0.95], vertical_alignment="center")
            with a1:
                if sdui.button(state.tr("library.view_quote"), key=f"lib_prev_{mat.id}", variant="outline", size="sm", width="stretch"):
                    open_source_preview_modal(mat)
            with a2:
                if sdui.button(state.tr("library.search_in_course"), key=f"lib_search_{mat.id}", variant="link", size="sm"):
                    state.open_search_for_course(mat.course_id)
                    st.rerun()
            with a3:
                if sdui.button(state.tr("common.edit"), key=f"lib_edit_{mat.id}", variant="secondary", size="sm", width="stretch"):
                    open_edit_material_modal(mat.id)
            with a4.container(key=f"danger_lib_{mat.id}"):
                with st.popover(state.tr("common.delete"), use_container_width=True):
                    st.caption(state.tr("library.confirm_delete", title=mat.title))
                    if sdui.button(state.tr("common.confirm_delete"), key=f"lib_del_ok_{mat.id}", variant="destructive", size="sm", width="stretch"):
                        try:
                            mat_service.delete_material(mat.id)
                        except DomainError as err:
                            st.error(i18n.translate_error(str(err), lang))
                        else:
                            state.notify(state.tr("library.deleted_toast"))
                            st.rerun()
