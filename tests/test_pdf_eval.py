"""Pengujian ekstraksi PDF nyata (PyMuPDF), penolakan PDF pindaian/rusak, dan evaluasi 25 kueri Proposal T1."""

import tempfile
import unittest
from pathlib import Path

import pymupdf

from backend import db
from backend.errors import ValidationError
from backend.repositories import chunks as chunk_repo
from backend.services import courses as course_service
from backend.services import materials as mat_service
from backend.services import search as search_service

SAMPLE_PDF_DIR = Path(__file__).resolve().parent.parent / "sample_pdfs"

# 20 pertanyaan berjawaban (Proposal T1 Bagian E & H.2: target >= 16/20 halaman tepat pada Top-3)
ANSWERABLE_QUERIES = (
    # PPPTIK (7 pertanyaan)
    ("PPPTIK", "Apa yang ditampilkan aplikasi jika tenggat tugas belum diisi?", 1),
    ("PPPTIK", "Bagaimana transaksi atomik BEGIN IMMEDIATE dan ROLLBACK bekerja di SQLite?", 2),
    ("PPPTIK", "Apa fungsi mode WAL dan foreign_keys ON pada arsitektur berlapis?", 2),
    ("PPPTIK", "Jelaskan perbedaan skenario pengujian UTS-01 dan UTS-02", 3),
    ("PPPTIK", "Berapa batas maksimal ukuran berkas PDF dan skema tautan yang diterima?", 3),
    ("PPPTIK", "Bagaimana mitigasi risiko teks PDF berantakan atau hasil pindaian?", 4),
    ("PPPTIK", "Bagaimana aturan etika privasi dan penandaan dokumen Hanya referensi?", 5),
    # Basis Data (7 pertanyaan)
    ("Basis Data", "Perbedaan primary key dan foreign key serta ON DELETE CASCADE", 1),
    ("Basis Data", "Apa syarat normalisasi 1NF, 2NF, dan 3NF untuk mencegah anomali?", 2),
    ("Basis Data", "Kapan indeks B-Tree dan indeks komposit mempercepat kueri SQL?", 3),
    ("Basis Data", "Jelaskan empat properti ACID dan pencegahan dirty read pada transaksi", 4),
    ("Basis Data", "Apa makna Durability pada transaksi basis data jika listrik padam?", 4),
    ("Basis Data", "Bagaimana cara kerja Write-Ahead Logging checkpoint agar pembaca tidak terblokir?", 5),
    ("Basis Data", "Strategi backup konsisten dengan SQLite Backup API untuk pemulihan", 5),
    # Machine Learning (6 pertanyaan)
    ("Machine Learning", "Perbedaan supervised learning dan unsupervised learning berdasarkan label data", 1),
    ("Machine Learning", "Contoh algoritma klasifikasi dan fungsi kerugian MSE pada regresi", 2),
    ("Machine Learning", "Cara kerja clustering K-Means, Elbow Method, Silhouette, dan PCA", 3),
    ("Machine Learning", "Bagaimana regularisasi L1 Lasso L2 Ridge mengatasi overfitting?", 4),
    ("Machine Learning", "Mengapa K-Fold Cross-Validation lebih adil dibanding satu split latih uji?", 4),
    ("Machine Learning", "Perbedaan Precision, Recall, dan F1-Score pada confusion matrix", 5),
)

# 5 pertanyaan tanpa jawaban pada materi (Proposal T1 Bagian E & H.3: target >= 4/5 -> "Materi belum ditemukan")
UNANSWERABLE_QUERIES = (
    ("PPPTIK", "Resep memasak rendang padang dengan santan kelapa dan serai"),
    ("PPPTIK", "Jadwal pertandingan final piala dunia sepak bola tahun depan"),
    ("Basis Data", "Konfigurasi routing protokol BGP OSPF pada router Cisco jaringan"),
    ("Basis Data", "Perhitungan tarif pajak penghasilan badan dan faktur PPN"),
    ("Machine Learning", "Hukum termodinamika kedua mengenai entropi mesin kalor fisika"),
)


def _make_blank_scanned_pdf_bytes() -> bytes:
    """Buat berkas PDF 1 halaman tanpa lapisan teks (simulasi PDF pindaian/gambar)."""
    doc = pymupdf.open()
    page = doc.new_page(width=400, height=400)
    page.draw_rect(pymupdf.Rect(40, 40, 360, 360), color=(0.2, 0.2, 0.2), fill=(0.92, 0.92, 0.92))
    raw = doc.tobytes()
    doc.close()
    return raw


class PdfExtractionAndEvalTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp.name) / "pdf_eval.sqlite3"
        db.initialize(self.db_path)
        course_service.create_course("Machine Learning", "#D9822B", db_path=self.db_path)
        self.courses = {c.name: c.id for c in course_service.list_courses(self.db_path)}

    def tearDown(self):
        self._tmp.cleanup()

    def _load_three_sample_pdfs(self) -> dict[str, int]:
        mapping = {
            "PPPTIK": ("Modul PPPTIK Arsitektur & Pengujian", "modul_ppptik_arsitektur_pengujian.pdf"),
            "Basis Data": ("Modul Basis Data Normalisasi & Transaksi", "modul_basis_data_normalisasi_transaksi.pdf"),
            "Machine Learning": ("Modul Machine Learning Dasar & Evaluasi", "modul_machine_learning_dasar_evaluasi.pdf"),
        }
        material_ids: dict[str, int] = {}
        for course_name, (title, fname) in mapping.items():
            pdf_path = SAMPLE_PDF_DIR / fname
            self.assertTrue(pdf_path.exists(), f"Berkas uji tidak ditemukan: {pdf_path}")
            raw = pdf_path.read_bytes()
            mid = mat_service.create_material(
                course_id=self.courses[course_name],
                title=title,
                filename=fname,
                pdf_bytes=raw,
                db_path=self.db_path,
            )
            mat = mat_service.get_material(mid, db_path=self.db_path)
            self.assertEqual(mat.page_count, 5)
            self.assertFalse(mat.is_sample)
            self.assertGreaterEqual(mat.chunk_count, 5)
            material_ids[course_name] = mid
        return material_ids

    def test_pdf_extraction_cascade_delete_and_license_exclusion(self):
        mat_ids = self._load_three_sample_pdfs()
        ppptik_mid = mat_ids["PPPTIK"]

        # Pastikan chunk tersimpan dengan nomor halaman 1..5
        chunks = mat_service.list_material_chunks(ppptik_mid, db_path=self.db_path)
        self.assertEqual({c.page_number for c in chunks}, {1, 2, 3, 4, 5})

        # Matikan izin pengindeksan -> pencarian tidak boleh mengembalikan hasil
        mat = mat_service.get_material(ppptik_mid, db_path=self.db_path)
        mat_service.update_material(
            material_id=ppptik_mid,
            course_id=mat.course_id,
            title=mat.title,
            page_count=mat.page_count,
            sample_page=mat.sample_page,
            sample_quote=mat.sample_quote,
            study_status=mat.study_status,
            can_index=False,
            db_path=self.db_path,
        )
        self.assertEqual(
            search_service.search_materials(self.courses["PPPTIK"], "transaksi atomik SQLite", db_path=self.db_path),
            [],
        )

        # Hapus dokumen Basis Data -> seluruh chunk indeks harus terhapus atomik (ON DELETE CASCADE)
        bd_mid = mat_ids["Basis Data"]
        with db.readonly_connection(self.db_path) as conn:
            self.assertGreater(chunk_repo.count_by_material(conn, bd_mid), 0)
        mat_service.delete_material(bd_mid, db_path=self.db_path)
        with db.readonly_connection(self.db_path) as conn:
            self.assertEqual(chunk_repo.count_by_material(conn, bd_mid), 0)

    def test_20_answerable_queries_meet_t1_target(self):
        self._load_three_sample_pdfs()
        matched_count = 0
        misses = []
        for course_name, query, expected_page in ANSWERABLE_QUERIES:
            hits = search_service.search_materials(self.courses[course_name], query, limit=3, db_path=self.db_path)
            self.assertLessEqual(len(hits), 3)
            pages = [h.page_number for h in hits]
            if expected_page in pages:
                matched_count += 1
                self.assertTrue(all(h.source_mode == "pdf" for h in hits))
            else:
                misses.append((course_name, query, expected_page, pages))
        self.assertGreaterEqual(
            matched_count,
            16,
            f"Target T1 minimal 16/20 halaman tepat di Top-3; tercapai {matched_count}/20. Meleset: {misses}",
        )

    def test_5_unanswerable_queries_and_invalid_files_h3(self):
        self._load_three_sample_pdfs()
        before_materials = len(mat_service.list_materials(db_path=self.db_path))

        # 5 pertanyaan tanpa jawaban -> minimal 4/5 mengembalikan kosong ("Materi belum ditemukan")
        rejected_count = 0
        false_positives = []
        for course_name, query in UNANSWERABLE_QUERIES:
            hits = search_service.search_materials(self.courses[course_name], query, limit=3, db_path=self.db_path)
            if not hits:
                rejected_count += 1
            else:
                false_positives.append((course_name, query, [(h.page_number, h.score) for h in hits]))
        self.assertGreaterEqual(
            rejected_count,
            4,
            f"Target T1 minimal 4/5 pertanyaan tanpa jawaban kosong; tercapai {rejected_count}/5. FP: {false_positives}",
        )

        # PDF pindaian/tanpa teks harus ditolak dengan penjelasan sopan tanpa merusak data tersimpan
        scanned_pdf = _make_blank_scanned_pdf_bytes()
        with self.assertRaises(ValidationError) as ctx_scan:
            mat_service.create_material(
                self.courses["PPPTIK"],
                "Scan Tanpa Teks",
                filename="scan.pdf",
                pdf_bytes=scanned_pdf,
                db_path=self.db_path,
            )
        self.assertIn("pindaian", str(ctx_scan.exception).lower())

        # Berkas non-PDF harus ditolak
        with self.assertRaises(ValidationError) as ctx_txt:
            mat_service.create_material(
                self.courses["PPPTIK"],
                "Catatan Teks",
                filename="catatan.txt",
                pdf_bytes=b"ini bukan pdf",
                db_path=self.db_path,
            )
        self.assertIn(".pdf", str(ctx_txt.exception).lower())

        # Berkas .pdf palsu/rusak harus ditolak
        with self.assertRaises(ValidationError) as ctx_corrupt:
            mat_service.create_material(
                self.courses["PPPTIK"],
                "PDF Rusak",
                filename="rusak.pdf",
                pdf_bytes=b"bukan header pdf sama sekali",
                db_path=self.db_path,
            )
        self.assertIn("rusak", str(ctx_corrupt.exception).lower())

        # Data yang sudah tersimpan tidak boleh rusak atau berubah
        self.assertEqual(len(mat_service.list_materials(db_path=self.db_path)), before_materials)


if __name__ == "__main__":
    unittest.main()
