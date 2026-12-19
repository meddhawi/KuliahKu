"""Modal detail tugas beserta manajemen referensi tersimpan."""

from html import escape

import streamlit as st

from backend.errors import DomainError
from backend.services import references as ref_service
from backend.services import tasks as task_service
from frontend import formatters, i18n, state
from frontend.components import shadcn_ui as sdui
from frontend.components.badges import status_pill_html


def _render_task_detail_body(task_id: int) -> None:
    lang = state.get_lang()
    task = task_service.get_task(task_id)
    if not task:
        st.error(state.tr("task_form.not_found"))
        return

    deadline_str, is_late = formatters.format_deadline(task, lang)
    _, pill_cls = formatters.status_style_keys(task.status)
    late_chip = f"<span class='kk-late-chip'>{escape(state.tr('common.overdue'))}</span>" if is_late else ""
    type_label = i18n.assessment_label(task.assessment_type, lang)
    extras = [escape(type_label)]
    if task.weight > 0:
        extras.append(escape(state.tr("task_detail.weight_meta", weight=f"{task.weight:g}")))
        score = task_service.priority_score(task)
        if score > 0:
            extras.append(escape(state.tr("task_detail.priority_meta", score=f"{score:g}")))
    extras_line = " · ".join(extras)
    completed_line = (
        f"<br><span>{escape(state.tr('task_detail.completed_at', ts=formatters.format_timestamp_wib(task.completed_at)))}</span>"
        if task.status == "Completed" and task.completed_at
        else ""
    )

    st.markdown(
        f"<div class='kk-page-title' style='font-size:1.48rem; margin-bottom:0.35rem;'>{escape(task.title)}</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<div class='kk-task-meta' style='font-size:0.84rem; margin-bottom:0.75rem;'>"
        f"{escape(task.course_name)} · {status_pill_html(task.status, pill_cls)}<br>"
        f"<span style='display:inline-block; margin-top:6px;'>{extras_line}</span><br>"
        f"<span style='display:inline-block; margin-top:4px;'>"
        f"{escape(state.tr('task_detail.due_prefix', deadline=deadline_str))}{late_chip}</span>"
        f"{completed_line}"
        "</div>",
        unsafe_allow_html=True,
    )

    safe_url = (task.source_url or "").strip()
    if safe_url.lower().startswith(("http://", "https://")):
        st.link_button(state.tr("task_detail.open_source_url"), safe_url)

    note_text = (
        escape(task.notes)
        if task.notes
        else f"<span class='kk-muted-text'>{escape(state.tr('task_detail.no_notes'))}</span>"
    )
    st.markdown(f"<div class='kk-note-box'>{note_text}</div>", unsafe_allow_html=True)

    refs = ref_service.list_references(task_id)
    if refs:
        st.markdown(f"**{state.tr('task_detail.saved_refs')}**")
        for ref in refs:
            rc1, rc2 = st.columns([5, 1], vertical_alignment="center")
            rc1.markdown(
                "<div class='kk-ref-box'>"
                f"<b>{escape(ref.material_title)}</b> · {escape(state.tr('task_detail.ref_page', page=ref.page_number))}<br>"
                f"<span class='kk-muted-text'>“{escape(ref.quote)}”</span></div>",
                unsafe_allow_html=True,
            )
            with rc2:
                if sdui.button(state.tr("common.delete"), key=f"del_ref_{ref.id}", variant="destructive", size="sm"):
                    try:
                        ref_service.delete_reference(ref.id)
                    except DomainError as err:
                        st.error(i18n.translate_error(str(err), lang))
                    else:
                        state.notify(state.tr("task_detail.ref_deleted"))
                        st.rerun()

    st.markdown("<div style='height:0.4rem'></div>", unsafe_allow_html=True)
    b1, b2, b3, _ = st.columns([1.92, 0.84, 1.08, 0.36])
    with b1:
        if sdui.button(state.tr("task_detail.find_materials"), key=f"det_search_{task_id}", variant="default", width="stretch"):
            state.open_search_for_task(task)
            st.rerun()
    with b2:
        if sdui.button(state.tr("common.edit"), key=f"det_edit_{task_id}", variant="outline", width="stretch"):
            state.queue_modal("edit_task", task_id)
            st.rerun()
    with b3.container(key=f"danger_det_{task_id}"):
        with st.popover(state.tr("common.delete"), use_container_width=True):
            st.caption(state.tr("task_detail.confirm_delete"))
            if sdui.button(state.tr("common.confirm_delete"), key=f"det_del_ok_{task_id}", variant="destructive", size="sm", width="stretch"):
                try:
                    task_service.delete_task(task_id)
                except DomainError as err:
                    st.error(i18n.translate_error(str(err), lang))
                else:
                    state.notify(state.tr("task_detail.deleted_toast"))
                    st.rerun()


def open_task_detail_modal(task_id: int) -> None:
    st.dialog(state.tr("task_detail.dialog"))(_render_task_detail_body)(task_id)
