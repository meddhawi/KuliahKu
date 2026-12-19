"""Test lapisan backend, batas arsitektur, transaksi atomik, dan facade storage."""

import ast
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

import storage
from backend import config, db
from backend.errors import ConflictError, NotFoundError, ValidationError
from backend.services import auth as auth_service
from backend.services import courses as course_service
from backend.services import materials as mat_service
from backend.services import references as ref_service
from backend.services import search as search_service
from backend.services import seed as seed_service
from backend.services import settings as settings_service
from backend.services import tasks as task_service
from frontend import formatters, i18n, theme

ROOT = Path(__file__).resolve().parent.parent


def _imports_in_tree(folder: Path) -> dict[Path, set[str]]:
    found: dict[Path, set[str]] = {}
    for py_file in folder.rglob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        names: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    names.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom) and node.module:
                names.add(node.module.split(".")[0])
        found[py_file] = names
    return found


class ArchitectureBoundaryTest(unittest.TestCase):
    def test_backend_has_no_streamlit_import(self):
        for path, imports in _imports_in_tree(ROOT / "backend").items():
            self.assertNotIn("streamlit", imports, f"{path} tidak boleh mengimpor streamlit")

    def test_frontend_has_no_sqlite_import(self):
        for path, imports in _imports_in_tree(ROOT / "frontend").items():
            self.assertNotIn("sqlite3", imports, f"{path} tidak boleh mengimpor sqlite3")

    def test_highlight_escapes_html_safely(self):
        out = formatters.highlight_terms_html("<script>alert('x')</script> supervised & label", ("supervised",))
        self.assertNotIn("<script>", out)
        self.assertIn("&lt;script&gt;", out)
        self.assertIn("&amp;", out)
        self.assertIn("<mark class='kk-mark'>supervised</mark>", out)


class BackendServiceTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp.name) / "test.sqlite3"
        db.initialize(self.db_path)

    def tearDown(self):
        self._tmp.cleanup()

    def test_atomic_transaction_rollback(self):
        before = len(course_service.list_courses(self.db_path))
        with self.assertRaises(RuntimeError):
            with db.transaction(self.db_path) as conn:
                conn.execute("INSERT INTO courses(name, color) VALUES (?, ?)", ("Rollback Course", "#123456"))
                raise RuntimeError("simulasi gagal di tengah transaksi")
        after = len(course_service.list_courses(self.db_path))
        self.assertEqual(before, after)

    def test_migration_from_legacy_schema(self):
        legacy_db = Path(self._tmp.name) / "legacy.sqlite3"
        conn = sqlite3.connect(legacy_db)
        conn.executescript("""
            CREATE TABLE courses (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
            CREATE TABLE tasks (
                id INTEGER PRIMARY KEY,
                course_id INTEGER NOT NULL REFERENCES courses(id),
                title TEXT NOT NULL,
                due_at TEXT,
                status TEXT NOT NULL DEFAULT 'To Do',
                completed_at TEXT
            );
            INSERT INTO courses(name) VALUES ('PPPTIK');
            INSERT INTO tasks(course_id, title, status) VALUES (1, 'Tugas lama', 'In Progress');
        """)
        conn.commit()
        conn.close()

        db.initialize(legacy_db)
        tasks = task_service.list_tasks(db_path=legacy_db)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Tugas lama")
        self.assertEqual(tasks[0].notes, "")
        self.assertEqual(tasks[0].weight, 0.0)
        self.assertEqual(tasks[0].assessment_type, "Tugas")
        self.assertEqual(tasks[0].source_url, "")
        self.assertEqual(tasks[0].course_color, config.COURSE_COLORS["PPPTIK"])

    def test_course_crud_and_delete_protection(self):
        cid = course_service.create_course("Jaringan Komputer", "#2B7A78", db_path=self.db_path)
        with self.assertRaises(ConflictError):
            course_service.create_course("jaringan komputer", db_path=self.db_path)

        course_service.update_course(cid, "Komputasi Awan", "#6B5CA5", db_path=self.db_path)
        updated = course_service.get_course(cid, db_path=self.db_path)
        self.assertEqual(updated.name, "Komputasi Awan")
        self.assertEqual(updated.color, "#6B5CA5")

        tid = task_service.create_task(cid, "Ringkas materi", db_path=self.db_path)
        with self.assertRaises(ConflictError):
            course_service.delete_course(cid, db_path=self.db_path)

        task_service.delete_task(tid, db_path=self.db_path)
        course_service.delete_course(cid, db_path=self.db_path)
        self.assertIsNone(course_service.get_course(cid, db_path=self.db_path))

    def test_task_lifecycle_uts01_uts02_and_errors(self):
        courses = {c.name: c.id for c in course_service.list_courses(self.db_path)}
        ppptik_id = courses["PPPTIK"]

        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "   ", db_path=self.db_path)
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "Tanpa TZ", due_at=datetime(2026, 12, 18, 20, 0), db_path=self.db_path)

        due = datetime(2026, 12, 18, 20, 0, tzinfo=config.WIB)
        tid = task_service.create_task(ppptik_id, "Ringkas modul", due_at=due, notes="Arsitektur", db_path=self.db_path)
        t1 = task_service.get_task(tid, db_path=self.db_path)
        self.assertEqual(t1.status, "To Do")
        self.assertIsNone(t1.completed_at)
        self.assertTrue(task_service.is_overdue(t1, now_wib=due + timedelta(hours=1)))

        task_service.change_status(tid, "Completed", db_path=self.db_path)
        t_done = task_service.get_task(tid, db_path=self.db_path)
        self.assertEqual(t_done.status, "Completed")
        self.assertIsNotNone(t_done.completed_at)
        self.assertFalse(task_service.is_overdue(t_done, now_wib=due + timedelta(hours=1)))

        # Simpan status Completed ulang tidak boleh menimpa completed_at
        task_service.change_status(tid, "Completed", db_path=self.db_path)
        self.assertEqual(task_service.get_task(tid, db_path=self.db_path).completed_at, t_done.completed_at)

        # Buka kembali menghapus completed_at
        task_service.change_status(tid, "In Progress", db_path=self.db_path)
        self.assertIsNone(task_service.get_task(tid, db_path=self.db_path).completed_at)

        # Filter teks
        self.assertEqual(len(task_service.list_tasks(search_text="arsitektur", db_path=self.db_path)), 1)
        self.assertEqual(len(task_service.list_tasks(search_text="tidakada", db_path=self.db_path)), 0)

        with self.assertRaises(NotFoundError):
            task_service.change_status(999999, "Completed", db_path=self.db_path)
        with self.assertRaises(NotFoundError):
            task_service.delete_task(999999, db_path=self.db_path)

    def test_materials_search_and_references(self):
        ppptik_id = {c.name: c.id for c in course_service.list_courses(self.db_path)}["PPPTIK"]
        with self.assertRaises(ValidationError):
            mat_service.create_material(ppptik_id, "Salah ekstensi", filename="catatan.txt", db_path=self.db_path)
        with self.assertRaises(ValidationError):
            mat_service.create_material(ppptik_id, "Halaman salah", page_count=5, sample_page=10, db_path=self.db_path)

        mid = mat_service.create_material(
            ppptik_id,
            "Pengujian aplikasi",
            filename="pengujian.pdf",
            file_size_bytes=120_000,
            page_count=12,
            sample_page=7,
            sample_quote="Persistensi data diuji dengan menjalankan ulang server SQLite.",
            db_path=self.db_path,
        )
        mat_service.update_material(
            mid,
            ppptik_id,
            "Pengujian awal aplikasi",
            page_count=14,
            sample_page=8,
            sample_quote="Persistensi data diuji dengan menjalankan ulang server SQLite.",
            db_path=self.db_path,
        )
        self.assertEqual(mat_service.get_material(mid, db_path=self.db_path).title, "Pengujian awal aplikasi")

        hits = search_service.search_materials(ppptik_id, "persistensi sqlite", db_path=self.db_path)
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0].material.sample_page, 8)
        self.assertEqual(search_service.search_materials(ppptik_id, "quantum blockchain", db_path=self.db_path), [])

        tid = task_service.create_task(ppptik_id, "Siapkan bukti uji", db_path=self.db_path)
        self.assertTrue(
            ref_service.save_reference(
                tid, mid, "PPPTIK", "Pengujian awal aplikasi", 8, "Persistensi data", db_path=self.db_path
            )
        )
        self.assertFalse(
            ref_service.save_reference(
                tid, mid, "PPPTIK", "Pengujian awal aplikasi", 8, "Persistensi data", db_path=self.db_path
            )
        )
        self.assertEqual(len(ref_service.list_references(tid, db_path=self.db_path)), 1)

        # Cascade delete saat tugas dihapus
        task_service.delete_task(tid, db_path=self.db_path)
        self.assertEqual(ref_service.list_references(tid, db_path=self.db_path), [])

    def test_seed_demo_matches_ppt(self):
        self.assertTrue(seed_service.seed_demo_if_first_run(self.db_path))
        self.assertFalse(seed_service.seed_demo_if_first_run(self.db_path))

        all_tasks = task_service.list_tasks(db_path=self.db_path)
        summary = task_service.compute_summary(all_tasks)
        self.assertEqual(summary.total_tasks, 8)
        self.assertEqual(summary.completed_tasks, 3)
        self.assertEqual(summary.completion_percent, 38)

        stats = {s.name: (s.completed_tasks, s.total_tasks, s.material_count) for s in course_service.list_course_stats(self.db_path)}
        self.assertEqual(stats["PPPTIK"], (0, 2, 2))
        self.assertEqual(stats["Machine Learning"], (1, 2, 2))
        self.assertEqual(stats["Basis Data"], (1, 2, 1))
        self.assertEqual(stats["Deep Learning"], (1, 2, 1))

        ml_id = {c.name: c.id for c in course_service.list_courses(self.db_path)}["Machine Learning"]
        hits = search_service.search_materials(
            ml_id,
            "Bandingkan dua metode belajar Jelaskan perbedaan supervised dan unsupervised learning",
            db_path=self.db_path,
        )
        self.assertEqual([h.material.title for h in hits], ["Dasar Machine Learning", "Pengelompokan data"])

    def test_legacy_storage_facade_respects_monkeypatched_database(self):
        alt_db = Path(self._tmp.name) / "facade.sqlite3"
        with patch.object(storage, "DATABASE", alt_db):
            storage.initialize()
            cs = {c["name"]: c["id"] for c in storage.courses()}
            tid = storage.add_task(
                cs["PPPTIK"],
                "Tes facade",
                weight=25.0,
                assessment_type="UTS",
                source_url="https://example.com/uts",
            )
            self.assertEqual(len(storage.tasks(cs["PPPTIK"])), 1)
            row = storage.get_task(tid)
            self.assertEqual(row["weight"], 25.0)
            self.assertEqual(row["assessment_type"], "UTS")
            self.assertEqual(row["source_url"], "https://example.com/uts")
            storage.add_material(
                cs["PPPTIK"],
                "Modul Uji",
                study_status="Sudah dibaca",
                can_index=False,
            )
            mats = storage.materials(cs["PPPTIK"])
            self.assertEqual(mats[0]["study_status"], "Sudah dibaca")
            self.assertFalse(mats[0]["can_index"])
        self.assertEqual(len(task_service.list_tasks(db_path=self.db_path)), 0)

    def test_task_weight_url_priority_and_overdue_filter(self):
        ppptik_id = {c.name: c.id for c in course_service.list_courses(self.db_path)}["PPPTIK"]
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "Bobot negatif", weight=-1, db_path=self.db_path)
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "Bobot besar", weight=101, db_path=self.db_path)
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "Bobot teks", weight="abc", db_path=self.db_path)
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "Jenis salah", assessment_type="Kuis", db_path=self.db_path)
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "URL JS", source_url="javascript:alert(1)", db_path=self.db_path)
        with self.assertRaises(ValidationError):
            task_service.create_task(ppptik_id, "URL FTP", source_url="ftp://files.local/a.pdf", db_path=self.db_path)

        now_wib = datetime.now(config.WIB)
        tid_far_light = task_service.create_task(
            ppptik_id,
            "Ringan jauh",
            due_at=now_wib + timedelta(days=10),
            weight=10.0,
            assessment_type="Tugas",
            db_path=self.db_path,
        )
        tid_near_heavy = task_service.create_task(
            ppptik_id,
            "Berat dekat",
            due_at=now_wib + timedelta(days=2),
            weight=40.0,
            assessment_type="UTS",
            source_url="https://lms.unsia.ac.id/uts",
            db_path=self.db_path,
        )
        tid_overdue = task_service.create_task(
            ppptik_id,
            "Lewat batas",
            due_at=now_wib - timedelta(days=1),
            weight=15.0,
            assessment_type="Demo",
            db_path=self.db_path,
        )
        tid_nodue = task_service.create_task(
            ppptik_id,
            "Tanpa tenggat",
            weight=14.0,
            db_path=self.db_path,
        )

        # Rumus skor prioritas
        t_nodue = task_service.get_task(tid_nodue, db_path=self.db_path)
        self.assertEqual(task_service.priority_score(t_nodue, now_wib), 1.0)
        t_overdue = task_service.get_task(tid_overdue, db_path=self.db_path)
        self.assertEqual(task_service.priority_score(t_overdue, now_wib), 30.0)
        t_heavy = task_service.get_task(tid_near_heavy, db_path=self.db_path)
        self.assertAlmostEqual(task_service.priority_score(t_heavy, now_wib), 20.0, delta=0.5)
        task_service.change_status(tid_far_light, "Completed", db_path=self.db_path)
        self.assertEqual(
            task_service.priority_score(task_service.get_task(tid_far_light, db_path=self.db_path), now_wib),
            0.0,
        )

        # Urutan prioritas menempatkan overdue (30.0) > berat dekat (~20.0) > tanpa tenggat (1.0) > selesai (0.0)
        ordered = task_service.list_tasks(course_id=ppptik_id, sort_by="priority", db_path=self.db_path)
        self.assertEqual(
            [t.id for t in ordered],
            [tid_overdue, tid_near_heavy, tid_nodue, tid_far_light],
        )

        # Filter terlambat hanya mengembalikan tugas aktif yang lewat tenggat
        overdue_rows = task_service.list_tasks(course_id=ppptik_id, overdue_only=True, db_path=self.db_path)
        self.assertEqual([t.id for t in overdue_rows], [tid_overdue])

    def test_material_study_status_and_license_indexing_rule(self):
        ppptik_id = {c.name: c.id for c in course_service.list_courses(self.db_path)}["PPPTIK"]
        with self.assertRaises(ValidationError):
            mat_service.create_material(ppptik_id, "Status salah", study_status="Selesai total", db_path=self.db_path)

        mid_ok = mat_service.create_material(
            ppptik_id,
            "Modul Terbuka",
            page_count=10,
            sample_page=2,
            sample_quote="Arsitektur berlapis memudahkan pengujian SQLite lokal.",
            study_status="Belum dibuka",
            can_index=True,
            db_path=self.db_path,
        )
        mid_blocked = mat_service.create_material(
            ppptik_id,
            "Modul Terbatas",
            page_count=10,
            sample_page=3,
            sample_quote="Arsitektur berlapis khusus referensi tidak boleh diindeks.",
            study_status="Sudah dibaca",
            can_index=False,
            db_path=self.db_path,
        )

        # Materi dengan can_index=False harus dikecualikan dari hasil pencarian
        hits = search_service.search_materials(ppptik_id, "arsitektur berlapis", db_path=self.db_path)
        self.assertEqual([h.material.id for h in hits], [mid_ok])

        mat_service.change_study_status(mid_ok, "Sudah dipahami", db_path=self.db_path)
        self.assertEqual(mat_service.get_material(mid_ok, db_path=self.db_path).study_status, "Sudah dipahami")
        with self.assertRaises(ValidationError):
            mat_service.change_study_status(mid_ok, "Invalid", db_path=self.db_path)
        with self.assertRaises(NotFoundError):
            mat_service.change_study_status(999999, "Sudah dibaca", db_path=self.db_path)
        self.assertFalse(mat_service.get_material(mid_blocked, db_path=self.db_path).can_index)

    def test_active_page_and_remembered_identifier_persistence(self):
        self.assertEqual(settings_service.get_active_page(self.db_path), "Beranda")
        settings_service.set_active_page("Pustaka", self.db_path)
        self.assertEqual(settings_service.get_active_page(self.db_path), "Pustaka")
        with self.assertRaises(ValidationError):
            settings_service.set_active_page("Rahasia", self.db_path)

        self.assertEqual(settings_service.get_remembered_identifier(self.db_path), "")
        settings_service.set_remembered_identifier("  hardi@unsia.ac.id  ", self.db_path)
        self.assertEqual(settings_service.get_remembered_identifier(self.db_path), "hardi@unsia.ac.id")
        settings_service.set_remembered_identifier("", self.db_path)
        self.assertEqual(settings_service.get_remembered_identifier(self.db_path), "")

        self.assertEqual(
            i18n.translate_error("Tautan sumber harus diawali http:// atau https://.", "en"),
            "Source link must start with http:// or https://.",
        )
        self.assertEqual(
            i18n.translate_error("Bobot nilai harus di antara 0 dan 100%.", "en"),
            "Weight must be between 0 and 100%.",
        )
        self.assertEqual(
            i18n.translate_error("Jenis penilaian tidak dikenal.", "en"),
            "Unknown assessment type.",
        )
        self.assertEqual(
            i18n.translate_error("Status pemahaman materi tidak dikenal.", "en"),
            "Unknown mastery status.",
        )

    def test_theme_mode_and_language_persistence(self):
        self.assertEqual(settings_service.get_theme_mode(self.db_path), "system")
        self.assertIn("@media (prefers-color-scheme: dark)", theme.build_css("system"))
        self.assertNotIn("@media (prefers-color-scheme: dark)", theme.build_css("light"))
        self.assertNotIn("@media (prefers-color-scheme: dark)", theme.build_css("dark"))

        for mode in ("light", "dark", "system"):
            settings_service.set_theme_mode(mode, self.db_path)
            self.assertEqual(settings_service.get_theme_mode(self.db_path), mode)
        with self.assertRaises(ValidationError):
            settings_service.set_theme_mode("sepia", self.db_path)

        self.assertEqual(settings_service.get_language(self.db_path), "id")
        settings_service.set_language("en", self.db_path)
        self.assertEqual(settings_service.get_language(self.db_path), "en")
        settings_service.set_language("id", self.db_path)
        self.assertEqual(settings_service.get_language(self.db_path), "id")
        with self.assertRaises(ValidationError):
            settings_service.set_language("jp", self.db_path)

        self.assertEqual(
            i18n.translate_error("Isi judul tugas terlebih dahulu.", "en"),
            "Please enter a task title first.",
        )

    def test_free_access_login_creates_user_without_password_column(self):
        with db.readonly_connection(self.db_path) as conn:
            cols = {row["name"] for row in conn.execute("PRAGMA table_info(users)")}
        self.assertEqual(cols, {"id", "identifier", "display_name", "created_at", "last_login_at"})
        self.assertNotIn("password", cols)

        # Input kosong tetap bisa masuk sebagai default guest
        guest = auth_service.login_free_access("", "secret123", db_path=self.db_path)
        self.assertEqual(guest.identifier, "mahasiswa@kuliahku.local")
        self.assertEqual(guest.display_name, "Mahasiswa")

        # Input bebas apa pun (termasuk kapital/email) tersimpan di DB & tidak duplikat saat login ulang
        u1 = auth_service.login_free_access("Hardi@Unsia.ac.id", "bebas", db_path=self.db_path)
        u2 = auth_service.login_free_access("hardi@unsia.ac.id", "beda", db_path=self.db_path)
        self.assertEqual(u1.id, u2.id)
        self.assertEqual(u1.identifier, "hardi@unsia.ac.id")
        self.assertEqual(len(auth_service.list_users(self.db_path)), 2)

        # Reset demo tidak menghapus tabel users
        seed_service.reset_demo_data(self.db_path)
        self.assertEqual(len(auth_service.list_users(self.db_path)), 2)

        # Override display_name (mode Daftar / Sign Up)
        named = auth_service.login_free_access("baru@unsia.ac.id", "x", display_name="Hardiansyah", db_path=self.db_path)
        self.assertEqual(named.display_name, "Hardiansyah")

        # Persistensi sesi aktif (tetap login saat browser di-refresh sampai logout eksplisit)
        self.assertIsNone(auth_service.get_active_user(self.db_path))
        auth_service.set_active_user(named.id, self.db_path)
        self.assertEqual(auth_service.get_active_user(self.db_path).id, named.id)
        seed_service.reset_demo_data(self.db_path)
        self.assertEqual(auth_service.get_active_user(self.db_path).id, named.id)
        auth_service.clear_active_user(self.db_path)
        self.assertIsNone(auth_service.get_active_user(self.db_path))


if __name__ == "__main__":
    unittest.main()
