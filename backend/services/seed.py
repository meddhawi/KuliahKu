"""Seed data contoh PPT secara atomik (satu transaksi SQLite)."""

from datetime import datetime, time, timedelta, timezone

from backend import config, db
from backend.repositories import courses as course_repo
from backend.repositories import materials as mat_repo
from backend.repositories import meta as meta_repo
from backend.repositories import references as ref_repo
from backend.repositories import tasks as task_repo

_DEMO_META_KEY = "demo_seeded"


def _insert_demo_records(conn) -> None:
    today = datetime.now(config.WIB).date()

    def utc_iso(day_offset: int, hh: int, mm: int) -> str:
        dt = datetime.combine(today + timedelta(days=day_offset), time(hh, mm), config.WIB)
        return dt.astimezone(timezone.utc).isoformat()

    now_utc = datetime.now(timezone.utc).isoformat()

    course_ids = {
        name: course_repo.insert_ignore(conn, name, config.COURSE_COLORS[name])
        for name in ("PPPTIK", "Machine Learning", "Basis Data", "Deep Learning")
    }

    sample_tasks = [
        ("Machine Learning", "Latihan klasifikasi", "Kerjakan soal evaluasi akurasi dan precision-recall.", utc_iso(-5, 20, 0), "Completed", utc_iso(-5, 18, 30), 10.0, "Tugas"),
        ("Deep Learning", "Kuis pengantar", "Ulas kembali konsep perceptron dan fungsi aktivasi.", utc_iso(-4, 20, 0), "Completed", utc_iso(-4, 19, 10), 10.0, "Tugas"),
        ("Basis Data", "Buat diagram relasi", "Rancang ERD untuk sistem peminjaman buku.", utc_iso(-3, 20, 0), "Completed", utc_iso(-3, 17, 45), 15.0, "Produk"),
        ("Machine Learning", "Bandingkan dua metode belajar", "Jelaskan perbedaan supervised dan unsupervised learning.", utc_iso(0, 23, 59), "In Progress", None, 20.0, "Tugas"),
        ("PPPTIK", "Ringkas modul", "Rangkum poin utama arsitektur dan alur kerja sistem.", utc_iso(1, 20, 0), "To Do", None, 15.0, "Tugas"),
        ("PPPTIK", "Siapkan slide UTS", "Lampirkan bukti pengujian awal dan rencana minggu ke-12.", utc_iso(2, 20, 0), "In Progress", None, 25.0, "UTS"),
        ("Basis Data", "Latihan normalisasi", "Lakukan normalisasi tabel transaksi hingga 3NF.", utc_iso(4, 20, 0), "To Do", None, 15.0, "Tugas"),
        ("Deep Learning", "Rangkum backpropagation", "Catat langkah turunan berantai pada jaringan saraf.", None, "To Do", None, 10.0, "Proposal"),
    ]
    for course_name, title, notes, due_at, status, completed_at, weight, a_type in sample_tasks:
        task_repo.insert(
            conn,
            course_id=course_ids[course_name],
            title=title,
            notes=notes,
            due_at_iso=due_at,
            status=status,
            completed_at_iso=completed_at,
            weight=weight,
            assessment_type=a_type,
        )

    sample_materials = [
        (
            "Machine Learning",
            "Dasar Machine Learning",
            "dasar-machine-learning.pdf",
            420_000,
            14,
            8,
            "Supervised learning menggunakan contoh berlabel untuk mempelajari hubungan antara data masukan dan target.",
        ),
        (
            "Machine Learning",
            "Pengelompokan data",
            "pengelompokan-data.pdf",
            310_000,
            12,
            4,
            "Pada unsupervised learning, model mencari pola dalam data tanpa label. Salah satu contohnya adalah clustering.",
        ),
        (
            "PPPTIK",
            "Perancangan prototipe",
            "perancangan-prototipe.pdf",
            540_000,
            18,
            6,
            "Prototipe berfokus pada alur inti pengguna agar masalah dan kebutuhan dapat diuji sebelum pengembangan penuh.",
        ),
        (
            "PPPTIK",
            "Pengujian aplikasi",
            "pengujian-aplikasi.pdf",
            390_000,
            16,
            11,
            "Pengujian awal mencakup skenario penyimpanan data, persistensi setelah aplikasi dijalankan ulang, dan pencatatan kegagalan secara jujur.",
        ),
        (
            "Basis Data",
            "Normalisasi basis data",
            "normalisasi-basis-data.pdf",
            480_000,
            15,
            9,
            "Normalisasi mengurangi redundansi data dan mencegah anomali penyisipan, pembaruan, maupun penghapusan dengan memecah tabel sesuai ketergantungan fungsional.",
        ),
        (
            "Deep Learning",
            "Jaringan saraf",
            "jaringan-saraf.pdf",
            615_000,
            20,
            5,
            "Jaringan saraf tiruan terdiri atas lapisan masukan, lapisan tersembunyi, dan lapisan keluaran yang memperbarui bobot melalui backpropagation.",
        ),
    ]
    for idx, (course_name, title, filename, size_b, pages, s_page, s_quote) in enumerate(sample_materials):
        study = ("Sudah dipahami", "Sudah dibaca", "Belum dibuka")[idx % 3]
        mat_repo.insert(
            conn,
            course_id=course_ids[course_name],
            title=title,
            filename=filename,
            file_size_bytes=size_b,
            page_count=pages,
            sample_page=s_page,
            sample_quote=s_quote,
            study_status=study,
            can_index=True,
            is_sample=True,
            created_at_iso=now_utc,
        )


def seed_demo_if_first_run(db_path=None) -> bool:
    with db.transaction(db_path) as conn:
        if meta_repo.get_value(conn, _DEMO_META_KEY):
            return False
        empty = task_repo.count_all(conn) == 0 and mat_repo.count_all(conn) == 0
        if empty:
            _insert_demo_records(conn)
        meta_repo.set_value(conn, _DEMO_META_KEY, "1")
        return empty


def reset_demo_data(db_path=None) -> None:
    """Kembalikan seluruh isi basis data ke dataset contoh PPT dalam satu transaksi atomik."""
    with db.transaction(db_path) as conn:
        ref_repo.delete_all(conn)
        task_repo.delete_all(conn)
        mat_repo.delete_all(conn)
        course_repo.delete_all(conn)
        _insert_demo_records(conn)
        meta_repo.set_value(conn, _DEMO_META_KEY, "1")
