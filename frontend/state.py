"""Manajemen state sesi, navigasi, preferensi tema, dan bahasa UI Streamlit."""

import streamlit as st

from backend.models import Task, User
from backend.services import auth as auth_service
from backend.services import settings as settings_service
from frontend.i18n import t as translate

PAGES = ("Beranda", "Tugas", "Mata kuliah", "Pustaka", "Pencarian")

_DEFAULTS = {
    "login_mode": "signin",
    "login_show_forgot": False,
    "current_user_id": None,
    "current_user_name": "",
    "current_user_identifier": "",
    "search_course_id": None,
    "search_query": "",
    "search_query_input": "",
    "search_task_id": None,
    "search_ran": False,
    "filter_task_course": None,
    "filter_task_status": "Semua status",
    "filter_task_sort": "deadline",
    "filter_task_query": "",
    "filter_lib_course": None,
    "pending_toast": None,
    "pending_modal": None,
}


def init_state() -> None:
    if not st.session_state.get("page_hydrated"):
        if "page" not in st.session_state:
            st.session_state["page"] = settings_service.get_active_page()
        st.session_state["page_hydrated"] = True
    elif "page" not in st.session_state:
        st.session_state["page"] = "Beranda"

    if "login_remembered_id" not in st.session_state:
        st.session_state["login_remembered_id"] = settings_service.get_remembered_identifier()

    for key, value in _DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value
    if "theme_mode" not in st.session_state:
        st.session_state["theme_mode"] = settings_service.get_theme_mode()
    if "lang_mode" not in st.session_state:
        st.session_state["lang_mode"] = settings_service.get_language()
    # Pulihkan sesi login terakhir saat browser di-refresh (sampai pengguna klik Keluar)
    if st.session_state.get("current_user_id") is None and not st.session_state.get("session_hydrated"):
        active_user = auth_service.get_active_user()
        if active_user:
            st.session_state["current_user_id"] = active_user.id
            st.session_state["current_user_name"] = active_user.display_name
            st.session_state["current_user_identifier"] = active_user.identifier
        st.session_state["session_hydrated"] = True


def get_theme_mode() -> str:
    mode = st.session_state.get("theme_mode", "system")
    return mode if mode in settings_service.VALID_THEMES else "system"


def set_theme_mode(mode: str) -> None:
    saved = settings_service.set_theme_mode(mode)
    st.session_state["theme_mode"] = saved


def get_lang() -> str:
    lang = st.session_state.get("lang_mode", "id")
    return lang if lang in settings_service.VALID_LANGS else "id"


def set_lang(lang: str) -> None:
    saved = settings_service.set_language(lang)
    st.session_state["lang_mode"] = saved


def is_logged_in() -> bool:
    return st.session_state.get("current_user_id") is not None


def set_current_user(user: User) -> None:
    auth_service.set_active_user(user.id)
    st.session_state["current_user_id"] = user.id
    st.session_state["current_user_name"] = user.display_name
    st.session_state["current_user_identifier"] = user.identifier
    st.session_state["session_hydrated"] = True
    navigate("Beranda")


def get_current_user_name() -> str:
    return st.session_state.get("current_user_name") or "Mahasiswa"


def get_current_user_identifier() -> str:
    return st.session_state.get("current_user_identifier") or ""


def logout() -> None:
    auth_service.clear_active_user()
    st.session_state["current_user_id"] = None
    st.session_state["current_user_name"] = ""
    st.session_state["current_user_identifier"] = ""
    st.session_state["session_hydrated"] = True
    navigate("Beranda")
    reset_search_state()


def tr(key: str, **kwargs) -> str:
    return translate(key, get_lang(), **kwargs)


def navigate(page: str) -> None:
    if page in PAGES:
        st.session_state["page"] = page
        st.session_state["page_hydrated"] = True
        settings_service.set_active_page(page)


def notify(message: str, icon: str = ":material/check_circle:") -> None:
    st.session_state["pending_toast"] = (message, icon)


def flush_toast() -> None:
    pending = st.session_state.pop("pending_toast", None)
    if pending:
        message, icon = pending
        st.toast(message, icon=icon)


def queue_modal(kind: str, item_id: int) -> None:
    st.session_state["pending_modal"] = (kind, item_id)


def pop_modal():
    return st.session_state.pop("pending_modal", None)


def open_search_for_task(task: Task) -> None:
    query = f"{task.title} {task.notes}".strip()
    st.session_state["search_course_id"] = task.course_id
    st.session_state["search_query"] = query
    st.session_state["search_query_input"] = query
    st.session_state["search_task_id"] = task.id
    st.session_state["search_ran"] = True
    navigate("Pencarian")


def open_search_for_course(course_id: int) -> None:
    st.session_state["search_course_id"] = course_id
    st.session_state["search_task_id"] = None
    st.session_state["search_ran"] = False
    st.session_state["search_query"] = ""
    st.session_state["search_query_input"] = ""
    navigate("Pencarian")


def open_tasks_for_course(course_id: int) -> None:
    st.session_state["filter_task_course"] = course_id
    st.session_state["filter_task_status"] = "Semua status"
    navigate("Tugas")


def open_library_for_course(course_id: int) -> None:
    st.session_state["filter_lib_course"] = course_id
    navigate("Pustaka")


def reset_search_state() -> None:
    st.session_state["search_ran"] = False
    st.session_state["search_task_id"] = None
    st.session_state["search_query"] = ""
    st.session_state["pending_clear_search_input"] = True


def apply_pending_resets() -> None:
    if st.session_state.pop("pending_clear_search_input", False):
        st.session_state["search_query_input"] = ""
