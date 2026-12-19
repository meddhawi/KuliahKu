"""Pengujian antarmuka Streamlit menggunakan AppTest pada basis data sementara."""

import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from backend import config, db
from backend.services import auth as auth_service
from backend.services import seed as seed_service
from backend.services import settings as settings_service

from frontend import theme
from frontend.components import theme_toggle

APP_PATH = str(Path(__file__).resolve().parent.parent / "app.py")


class KuliahKuAppTest(unittest.TestCase):
    def _assert_no_indented_html(self, markdown_elements):
        for md in markdown_elements:
            if "<style>" not in md.value:
                self.assertIsNone(
                    re.search(r"(?m)^ {4,}<", md.value),
                    f"HTML terindentasi >=4 spasi ditemukan: {md.value[:120]}",
                )

    def test_login_all_pages_theme_language_and_logout(self):
        with tempfile.TemporaryDirectory() as td:
            temp_db = Path(td) / "app_test.sqlite3"
            with patch.object(config, "DATABASE", temp_db):
                db.initialize()
                seed_service.seed_demo_if_first_run()

                at = AppTest.from_file(APP_PATH, default_timeout=15).run()
                self.assertFalse(at.exception, f"Login error: {at.exception}")
                login_md = " ".join(m.value for m in at.markdown)
                self.assertIn("Selamat Datang Kembali", login_md)
                self.assertNotIn("Akses demo bebas", login_md)
                self._assert_no_indented_html(at.markdown)

                # Uji toggle Daftar (Sign Up) & kembali ke Masuk (Sign In)
                at.button(key="login_mode_switch").click().run()
                self.assertFalse(at.exception)
                self.assertIn("Buat Akun KuliahKu", " ".join(m.value for m in at.markdown))
                at.button(key="login_mode_switch").click().run()
                self.assertIn("Selamat Datang Kembali", " ".join(m.value for m in at.markdown))

                # Login bebas dengan input apa saja + Remember me
                at.text_input(key="login_identifier_input").input("hardi@unsia.ac.id")
                at.text_input(key="login_password_input").input("apapun-bisa")
                at.checkbox(key="login_remember_cb").check()
                next(b for b in at.button if b.label == "Masuk").click().run()
                self.assertFalse(at.exception, f"Beranda error: {at.exception}")
                self.assertEqual(len(auth_service.list_users(temp_db)), 1)

                home_html = " ".join(m.value for m in at.markdown)
                self.assertIn("Agenda kuliah", home_html)
                self.assertIn("38%", home_html)
                self.assertIn("3 dari 8 selesai", home_html)
                self._assert_no_indented_html(at.markdown)

                # Uji state tema & bahasa tersimpan dan dirender lewat komponen toggle Shadow DOM
                at.session_state["theme_mode"] = "dark"
                at.run()
                self.assertFalse(at.exception)
                at.session_state["theme_mode"] = "light"
                at.run()
                self.assertFalse(at.exception)

                # Navigasi ke seluruh halaman (ID)
                for page_key in ("Tugas", "Mata kuliah", "Pustaka", "Pencarian", "Beranda"):
                    at.session_state["page"] = page_key
                    at.run()
                    self.assertFalse(at.exception, f"{page_key} (ID) error: {at.exception}")
                    self._assert_no_indented_html(at.markdown)

                # Uji semua halaman dalam English
                at.session_state["lang_mode"] = "en"
                at.run()
                self.assertFalse(at.exception)
                en_home = " ".join(m.value for m in at.markdown)
                self.assertIn("Study agenda", en_home)
                self.assertIn("Course progress", en_home)

                for page_key in ("Tugas", "Mata kuliah", "Pustaka", "Pencarian"):
                    at.session_state["page"] = page_key
                    at.run()
                    self.assertFalse(at.exception, f"{page_key} (EN) error: {at.exception}")
                    self._assert_no_indented_html(at.markdown)

                # Uji pencarian tanpa hasil dalam English
                at.text_input(key="search_query_input").input("kubernetes blockchain")
                next(b for b in at.button if b.label == "Search").click().run()
                self.assertFalse(at.exception)

                # Kembali ke Indonesia & pastikan demo Google login bekerja
                at.session_state["lang_mode"] = "id"
                at.run()
                self.assertFalse(at.exception)

                # Navigasi ke Tugas + simpan dark mode, lalu simulasi browser refresh: harus tetap Tugas & Dark Mode!
                settings_service.set_active_page("Tugas", temp_db)
                settings_service.set_theme_mode("dark", temp_db)
                refreshed = AppTest.from_file(APP_PATH, default_timeout=15).run()
                self.assertFalse(refreshed.exception)
                self.assertEqual(refreshed.session_state["theme_mode"], "dark")
                self.assertIn("--st-background-color: #111815;", " ".join(m.value for m in refreshed.markdown))
                self.assertIn("Daftar tugas", " ".join(m.value for m in refreshed.markdown))
                refreshed.selectbox(key="filter_task_sort_sel").select("priority").run()
                self.assertFalse(refreshed.exception)
                self._assert_no_indented_html(refreshed.markdown)

                # Simulasi logout eksplisit -> refresh berikutnya kembali ke Login dengan identifier "Ingat saya" terisi
                auth_service.clear_active_user(temp_db)
                at_after_logout = AppTest.from_file(APP_PATH, default_timeout=15).run()
                self.assertFalse(at_after_logout.exception)
                self.assertIn("Selamat Datang Kembali", " ".join(m.value for m in at_after_logout.markdown))
                self.assertEqual(at_after_logout.text_input(key="login_identifier_input").value, "hardi@unsia.ac.id")
                at_after_logout.button(key="login_google_btn").click().run()
                self.assertFalse(at_after_logout.exception)
                self.assertEqual(len(auth_service.list_users(temp_db)), 2)

    def test_css_braces_and_shadcn_theme_sync_js(self):
        required_selectors = (
            "--st-background-color: var(--kk-bg) !important;",
            'div[data-testid="stDialog"] > div',
            'section[role="dialog"]',
            '[data-testid="stPopoverButton"]',
            'div[data-testid="stPopoverBody"]',
            'div[data-testid="stSelectboxVirtualDropdown"]',
            'div[data-testid="stNumberInputContainer"]',
            'div[data-testid="stTextAreaRootElement"]',
            'input[data-testid="stTextInputField"]',
            'div[data-testid="stDateInputField"]',
            'div[data-testid="stTimeInputTimeDisplay"]',
            '[data-testid="stHeaderActionElements"]',
        )
        for mode in ("system", "light", "dark"):
            css = theme.build_css(mode)
            self.assertEqual(css.count("{"), css.count("}"), f"Kurung kurawal CSS tidak seimbang ({mode})")
            for sel in required_selectors:
                self.assertIn(sel, css, f"Selector Streamlit 1.68 hilang ({mode}): {sel}")
        self.assertIn("applyShadcnTheme", theme_toggle._PREFS_JS)
        self.assertIn("data-ssui-v2-host", theme_toggle._PREFS_JS)
        self.assertIn("attributeFilter", theme_toggle._PREFS_JS)
        self.assertIn("MutationObserver", theme_toggle._PREFS_JS)

    def test_shadcn_wrappers_including_all_button_variants(self):
        script = (
            "from frontend.components import shadcn_ui as sdui\n"
            "from backend.models import CourseStats\n"
            "for i, v in enumerate(('default', 'secondary', 'outline', 'ghost', 'destructive', 'link')):\n"
            "    sdui.button(f'Btn {v}', key=f'btn_{i}', variant=v, size='sm')\n"
            "stats = [CourseStats(1, 'PPPTIK', '#2F7A57', 2, 0, 2), CourseStats(2, 'ML', '#D9822B', 2, 1, 2)]\n"
            "sdui.course_bar_chart(stats, done_label='Selesai', open_label='Aktif', title='Beban', key='bc')\n"
            "sdui.course_donut_chart(stats, other_label='Lainnya', title='Distribusi', description='Proporsi', key='dc')\n"
            "sdui.tasks_data_table("
            "[{'id': 1, 'title': 'Ringkas modul', 'course': 'PPPTIK', 'deadline': '20/12', 'status': 'To Do'}], "
            "columns=[('title', 'Judul'), ('course', 'MK'), ('deadline', 'Tenggat'), ('status', 'Status')], "
            "action_label='Detail', key='dt')\n"
        )
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sdui_test.py"
            p.write_text(script, encoding="utf-8")
            at = AppTest.from_file(str(p), default_timeout=15).run()
            self.assertFalse(at.exception, f"shadcn wrapper error: {at.exception}")


if __name__ == "__main__":
    unittest.main()
