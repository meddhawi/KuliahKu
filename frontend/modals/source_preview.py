"""Modal pratinjau halaman sumber kutipan (gaya Slide 5)."""

from html import escape
from typing import Optional

import streamlit as st

from backend.errors import DomainError
from backend.models import Material
from backend.services import references as ref_service
from backend.services import tasks as task_service
from frontend import i18n, state
from frontend.components import shadcn_ui as sdui


def _render_source_preview_body(
    material: Material,
    task_id: Optional[int] = None,
    page_number: Optional[int] = None,
    quote: Optional[str] = None,
    source_mode: Optional[str] = None,
) -> None:
    lang = state.get_lang()
    shown_page = page_number if page_number is not None else material.sample_page
    shown_quote = quote if quote is not None else material.sample_quote
    if source_mode == "pdf" or (source_mode is None and material.chunk_count > 0):
        mode_label = state.tr("source.mode_pdf")
    elif material.is_sample:
        mode_label = state.tr("source.mode_sample")
    else:
        mode_label = state.tr("source.mode_meta")
    meta_line = state.tr("source.meta_line", course=material.course_name, page=shown_page, mode=mode_label)
    st.markdown(
        f"<div class='kk-task-meta' style='font-size:0.82rem; margin-top:-0.4rem;'>{escape(meta_line)}</div>",
        unsafe_allow_html=True,
    )
    has_quote = bool((shown_quote or "").strip())
    quote_display = shown_quote if has_quote else state.tr("source.no_quote")
    st.markdown(
        "<div class='kk-source-sheet'>"
        f"<div class='kk-source-title'>{escape(material.title)}</div>"
        f"<span class='kk-source-highlight'>{escape(quote_display)}</span>"
        f"<div class='kk-source-page-foot'>{escape(state.tr('source.page_foot', page=shown_page, total=material.page_count))}</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    candidate_tasks = task_service.list_tasks(course_id=material.course_id)
    selected_task_id = None
    if candidate_tasks and has_quote:
        st.markdown(f"<div class='kk-task-meta' style='margin-bottom:2px;'>{escape(state.tr('source.related_task'))}</div>", unsafe_allow_html=True)
        task_map = {t.id: t.title for t in candidate_tasks}
        if task_id in task_map:
            st.markdown(f"**{escape(task_map[task_id])}**")
            selected_task_id = task_id
        else:
            selected_task_id = st.selectbox(
                state.tr("source.related_task"),
                list(task_map),
                format_func=task_map.get,
                label_visibility="collapsed",
                key=f"src_task_pick_{material.id}",
            )

    b1, b2, _ = st.columns([1.5, 1.3, 1.0])
    save_clicked = False
    if selected_task_id:
        with b1:
            save_clicked = sdui.button(
                state.tr("source.save_to_task"),
                key=f"save_src_{material.id}",
                variant="default",
                width="stretch",
            )
    if save_clicked:
        try:
            created = ref_service.save_reference(
                task_id=selected_task_id,
                material_id=material.id,
                course_name=material.course_name,
                material_title=material.title,
                page_number=shown_page,
                quote=shown_quote,
            )
        except DomainError as err:
            st.error(i18n.translate_error(str(err), lang))
        else:
            if created:
                st.success(state.tr("source.saved_ok"))
            else:
                st.info(state.tr("source.already_saved"))
    with b2:
        if sdui.button(state.tr("source.close"), key=f"close_src_{material.id}", variant="outline", width="stretch"):
            st.rerun()


def open_source_preview_modal(
    material: Material,
    task_id: Optional[int] = None,
    page_number: Optional[int] = None,
    quote: Optional[str] = None,
    source_mode: Optional[str] = None,
) -> None:
    st.dialog(state.tr("source.dialog"))(_render_source_preview_body)(
        material,
        task_id=task_id,
        page_number=page_number,
        quote=quote,
        source_mode=source_mode,
    )
