"""Helper render elemen HTML kecil (selalu di-escape agar aman)."""

from html import escape


def course_tag_html(course_name: str, color: str, suffix: str = "", chip: str = "") -> str:
    extra = f" · {escape(suffix)}" if suffix else ""
    chip_html = f"<span class='kk-meta-chip'>{escape(chip)}</span>" if chip else ""
    return (
        f"<div class='kk-course-tag'>"
        f"<span class='kk-dot' style='background:{escape(color)};'></span>"
        f"{escape(course_name)}{extra}{chip_html}"
        f"</div>"
    )


def status_pill_html(status: str, css_class: str) -> str:
    return f"<span class='kk-status-pill {escape(css_class)}'>{escape(status)}</span>"


def notice_html(text: str) -> str:
    return f"<div class='kk-notice'>{escape(text)}</div>"
