"""Halaman Pencarian materi — shadcn alert & badge dengan sorotan kutipan."""

from html import escape

import streamlit as st

from backend.services import courses as course_service
from backend.services import search as search_service
from backend.services import tasks as task_service
from frontend import formatters, state
from frontend.components import shadcn_ui as sdui
from frontend.modals.source_preview import open_source_preview_modal
from frontend.modals.task_detail import open_task_detail_modal


def render() -> None:
    st.markdown(
        f"<h1 class='kk-page-title'>{escape(state.tr('search.title'))}</h1>"
        f"<p class='kk-page-sub'>{escape(state.tr('search.subtitle'))}</p>",
        unsafe_allow_html=True,
    )

    course_rows = course_service.list_courses()
    if not course_rows:
        sdui.alert(state.tr("search.no_courses"), key="search_no_courses_alert")
        return

    task_ctx = task_service.get_task(st.session_state["search_task_id"]) if st.session_state["search_task_id"] else None
    if task_ctx:
        if sdui.button(state.tr("search.back_to_task", title=task_ctx.title), key="back_to_task", variant="link", size="sm"):
            open_task_detail_modal(task_ctx.id)

    names = {c.id: c.name for c in course_rows}
    c_ids = list(names)
    cur_c = st.session_state["search_course_id"]
    if cur_c not in c_ids:
        cur_c = c_ids[0]
        st.session_state["search_course_id"] = cur_c

    with st.form("search_form"):
        s1, s2, s3 = st.columns([1.3, 3.05, 0.72], vertical_alignment="center")
        chosen_course = s1.selectbox(
            state.tr("common.course"),
            c_ids,
            index=c_ids.index(cur_c),
            format_func=names.get,
            label_visibility="collapsed",
        )
        query_val = s2.text_input(
            state.tr("search.placeholder"),
            key="search_query_input",
            placeholder=state.tr("search.placeholder"),
            label_visibility="collapsed",
        )
        submitted = s3.form_submit_button(state.tr("common.search"), type="primary", use_container_width=True)

    if submitted:
        st.session_state["search_course_id"] = chosen_course
        st.session_state["search_query"] = query_val
        st.session_state["search_ran"] = True
        if chosen_course != cur_c:
            st.session_state["search_task_id"] = None

    sdui.alert(state.tr("search.notice"), key="search_sim_notice")
    st.markdown("<div style='height:0.3rem;'></div>", unsafe_allow_html=True)

    if not st.session_state["search_ran"]:
        st.caption(state.tr("search.hint"))
        return

    if not search_service.tokenize(st.session_state["search_query"]):
        sdui.alert(state.tr("search.too_short"), key="search_short_alert")
        return

    hits = search_service.search_materials(st.session_state["search_course_id"], st.session_state["search_query"])
    if not hits:
        sdui.alert(
            state.tr("search.not_found_title"),
            state.tr("search.not_found_desc"),
            key="search_not_found_alert",
        )
        return

    for hit_idx, hit in enumerate(hits):
        mat = hit.material
        quote_text = hit.quote or mat.sample_quote
        page_num = hit.page_number or mat.sample_page
        mode_label = state.tr("source.mode_pdf" if hit.source_mode == "pdf" else "source.mode_sample")
        highlighted = formatters.highlight_terms_html(quote_text, hit.matched_terms)
        page_meta = state.tr("search.page_meta", course=mat.course_name, page=page_num, mode=mode_label)
        hit_key = f"{mat.id}_{page_num}_{hit_idx}"
        with st.container(border=True):
            sdui.badge(page_meta, variant="secondary", key=f"search_badge_{hit_key}")
            st.markdown(
                f"<div class='kk-item-title'>{escape(mat.title)}</div>"
                f"<div class='kk-quote-body'>{highlighted}</div>",
                unsafe_allow_html=True,
            )
            if sdui.button(state.tr("search.view_source"), key=f"res_prev_{hit_key}", variant="link", size="sm"):
                open_source_preview_modal(
                    mat,
                    task_id=st.session_state["search_task_id"],
                    page_number=page_num,
                    quote=quote_text,
                    source_mode=hit.source_mode,
                )
