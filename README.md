# KuliahKu

Aplikasi pelacak tugas kuliah dan referensi materi lokal berbasis **Python + Streamlit + SQLite** (`streamlit-shadcn-ui` untuk komponen antarmuka modern).

Untuk demo UTS, pilih **PPPTIK**, tambahkan **Ringkas modul** dengan tenggat WIB, lalu jalankan ulang aplikasi. Pilih kembali **PPPTIK** dan ubah status tugas dari **To Do** ke **Completed**. Muat ulang halaman untuk memeriksa hasilnya.

## Fitur saat ini (Prototipe V3)

- **Login demo & sesi persisten:** Halaman login full-screen (Masuk / Daftar, tombol demo Google & GitHub) tercatat di tabel `users` tanpa menyimpan kolom kata sandi. Sesi login, halaman aktif, dan opsi *Ingat saya* tersimpan di tabel `meta` SQLite hingga pengguna klik **Keluar**.
- **Agenda & Beranda:** Ringkasan progres kuliah, KPI card, grafik beban tugas per mata kuliah, dan daftar tugas terdekat.
- **Daftar Tugas:** Filter mata kuliah, status (termasuk **Terlambat**), pencarian teks, urutan **Tenggat terdekat** atau **Prioritas (bobot ÷ sisa hari)**, tampilan **Kartu** & **Tabel**, serta dukungan **jenis penilaian**, **bobot nilai (%)**, dan **tautan sumber (`http://`/`https://`)**.
- **Mata Kuliah:** CRUD mata kuliah dengan warna penanda, distribusi tugas, dan proteksi hapus bila masih memiliki tugas/materi.
- **Pustaka Materi:** Metadata berkas PDF (batas 20 MB), **status pemahaman** (*Belum dibuka*, *Sudah dibaca*, *Sudah dipahami*), penanda lisensi **Boleh diindeks / Hanya referensi**, edit, hapus, dan pratinjau kutipan contoh.
- **Pencarian Materi:** Pencarian kata kunci tepat (whole-word matching) dengan skor peringkat dan sorotan kutipan yang aman dari HTML injection. Materi bertanda *Hanya referensi* otomatis dikecualikan.
- **Tema & Bahasa:** Toggle tema gelap/terang (sinkron ke komponen `streamlit-shadcn-ui` Shadow DOM; mode `system`/`light`/`dark`) dan toggle bahasa **Indonesia / English** yang tersimpan di SQLite.

> **Keterbatasan prototipe saat ini:** Login bersifat akses bebas untuk kebutuhan demo (bukan autentikasi produksi). Kutipan PDF dan pencarian masih menggunakan **simulasi kutipan contoh**; ekstraksi teks PDF otomatis dan pencarian semantik direncanakan untuk tahap pasca-UTS.

## Struktur folder

```text
KuliahKu/
├── app.py                   # Entrypoint tipis Streamlit
├── storage.py               # Facade kompatibilitas mundur ke paket backend
├── requirements.txt         # Dependensi Python (streamlit>=1.60, watchdog>=6, streamlit-shadcn-ui>=1.6)
├── .streamlit/config.toml   # Tema dasar light & server runOnSave = true
├── backend/                 # Lapisan domain & SQLite (tanpa impor streamlit)
│   ├── config.py, db.py, errors.py, models.py
│   ├── repositories/        # Query SQLite (courses, tasks, materials, references, meta, users)
│   └── services/            # Validasi, logika bisnis, prioritas, pencarian, seed, settings, auth
├── frontend/                # Lapisan UI Streamlit (tanpa impor sqlite3)
│   ├── state.py, i18n.py, formatters.py, theme.py
│   ├── components/          # Komponen atomik (shadcn_ui, theme_toggle, task_card, layout, badges)
│   ├── modals/              # Modal tambah/edit/detail tugas, materi, mata kuliah, pratinjau sumber
│   └── pages/               # login, beranda, tugas, mata_kuliah, pustaka, pencarian
├── tests/                   # Unit test backend & AppTest UI
│   ├── test_backend.py
│   └── test_app.py
├── docs/uts/                # Kerangka pengujian & presentasi UTS
└── knowledge-bank/          # Dokumentasi rancangan dan status handoff
```

## Jalankan di laptop

Gunakan Python 3.11+ (teruji pada `.venv` Python 3.14). Dari akar repo:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Di Windows PowerShell, buat lingkungan dengan `py -3.11 -m venv .venv` dan aktifkan dengan `.\.venv\Scripts\Activate.ps1`. Buka alamat lokal yang dicetak Streamlit (`http://localhost:8501`). Perubahan kode Python otomatis terdeteksi berkat `watchdog` dan `runOnSave = true`.

SQLite menyimpan data lokal di `data/kuliahku.sqlite3`. Migrasi kolom baru berjalan otomatis secara aditif tanpa menghapus data yang sudah ada. Untuk memuat ulang data contoh sesuai PPT (4 mata kuliah, 8 tugas, 6 materi), gunakan tombol **Atur ulang demo** pada footer aplikasi (tidak menghapus tabel `users`).

## Menjalankan pengujian otomatis

```sh
.venv/bin/python -m unittest discover -s tests -v
```

Catatan: Hasil uji otomatis menggunakan basis data sementara (`tempfile`) sehingga tidak mengubah `data/kuliahku.sqlite3`. Bukti uji manual UTS-01 dan UTS-02 tetap dicatat pada [docs/uts/pengujian.md](docs/uts/pengujian.md).

## Pembagian pekerjaan di GitHub

Repositori aplikasi: `https://github.com/meddhawi/KuliahKu`

| Issue | Berkas utama | Pekerjaan anggota dan kriteria selesai |
|---|---|---|
| 1 · Penyimpanan tugas | [storage.py](storage.py), `backend/` | Periksa migrasi, seed, dan persistensi di laptop lain. Coba tenggat kosong serta buka kembali tugas selesai. |
| 2 · Alur input dan daftar | [app.py](app.py), `frontend/` | Coba form judul kosong, bobot/jenis penilaian, tautan sumber, filter terlambat, dan urutan prioritas. |
| 3 · Dua uji awal | [Lembar pengujian](docs/uts/pengujian.md) | Jalankan UTS-01 dan UTS-02 pada commit yang sama. Isi hasil aktual dan lampirkan bukti yang dapat dibuka. |
| 4 · Presentasi dan demo | [Kerangka presentasi](docs/uts/demo.md) | Gunakan bukti dari issue 3, isi kontribusi aktual, ekspor PDF, dan rekam video 3–6 menit. |

Lihat [knowledge-bank/README.md](knowledge-bank/README.md) dan [knowledge-bank/status-dan-handoff.md](knowledge-bank/status-dan-handoff.md) untuk rancangan lengkap serta status terbaru.
