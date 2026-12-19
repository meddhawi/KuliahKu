# KuliahKu

Aplikasi web lokal pelacak tugas perkuliahan dan pencarian materi PDF berbasis sumber (**Python + Streamlit + SQLite + PyMuPDF + `streamlit-shadcn-ui`**), dikembangkan oleh **Kelompok 4 / IF704** (Universitas Siber Asia).

Untuk demo UTS, pilih **PPPTIK**, tambahkan **Ringkas modul** dengan tenggat WIB, lalu jalankan ulang aplikasi. Pilih kembali **PPPTIK** dan ubah status tugas dari **To Do** ke **Completed**. Muat ulang halaman untuk memeriksa hasilnya.

## Fitur saat ini (MVP 1–4 Proposal Tugas 1)

- **MVP 1 — Pencatatan Mata Kuliah & Tugas:** CRUD mata kuliah (dengan warna penanda & proteksi hapus) dan tugas lengkap dengan catatan, **jenis penilaian**, **bobot nilai (%)**, **tautan sumber (`http://`/`https://`)**, tenggat WIB (atau *Belum terkonfirmasi*), serta perubahan status & buka kembali tugas selesai.
- **MVP 2 — Daftar Tugas, Filter & Progres:** Filter per mata kuliah, status (termasuk **Terlambat**), pencarian teks, urutan **Tenggat terdekat** atau **Prioritas (bobot ÷ sisa hari)**, tampilan **Kartu** & **Tabel**, KPI card, dan grafik progres.
- **MVP 3 — Pustaka & Ekstraksi Teks PDF Nyata (`PyMuPDF`):** Unggah berkas `.pdf` berbasis teks (maks. 20 MB) untuk membaca jumlah halaman asli dan memecah teks per halaman ke tabel `material_chunks` SQLite. Berkas non-PDF, rusak, terkunci, atau **PDF pindaian/tanpa teks** ditolak dengan penjelasan tanpa merusak data tersimpan. Menghapus materi otomatis menghapus seluruh potongan indeksnya (`ON DELETE CASCADE`). Mendukung **status pemahaman** (*Belum dibuka*, *Sudah dibaca*, *Sudah dipahami*) dan penanda lisensi **Boleh diindeks / Hanya referensi**.
- **MVP 4 — Pencarian Materi Hybrid & Rujukan Halaman Sumber:** Mencari pada potongan teks PDF terindeks (serta kompatibel dengan kutipan contoh PPT bila belum ada berkas PDF) menggunakan skor hybrid (**BM25-IDF + normalisasi istilah ID/EN + kemiripan vektor n-gram**) dengan ambang batas relevansi. Menampilkan maksimal 3 kutipan beserta nomor halaman sumber asli, sorotan aman dari HTML injection, pesan **"Materi belum ditemukan"** untuk pertanyaan di luar cakupan, dan simpan kutipan langsung ke tugas.
- **Antarmuka & Preferensi:** Halaman login demo full-screen (tercatat di tabel `users` tanpa kolom kata sandi), sesi login/halaman aktif/*Ingat saya* persisten, toggle tema gelap/terang (sinkron ke komponen `streamlit-shadcn-ui`), dan bahasa **Indonesia / English**.

> **Catatan transparan:** Login bersifat akses bebas lokal (bukan autentikasi produksi). Untuk menjaga aplikasi ringan dan berjalan cepat tanpa unduhan model >1 GB di laptop mahasiswa, pencarian memakai mesin hybrid lokal (BM25 + jembatan istilah ID/EN + vektor n-gram) atas teks hasil ekstraksi `PyMuPDF` daripada model berat `Sentence Transformers`.

## Struktur folder

```text
KuliahKu/
├── app.py                   # Entrypoint tipis Streamlit
├── storage.py               # Facade kompatibilitas mundur ke paket backend
├── requirements.txt         # Dependensi Python
├── .streamlit/config.toml   # Tema dasar & server runOnSave = true
├── backend/                 # Lapisan domain & SQLite (tanpa impor streamlit)
│   ├── config.py, db.py, errors.py, models.py
│   ├── repositories/        # Query SQLite (courses, tasks, materials, chunks, references, meta, users)
│   └── services/            # Validasi, ekstraksi PDF (PyMuPDF), pencarian hybrid, seed, settings, auth
├── frontend/                # Lapisan UI Streamlit (tanpa impor sqlite3)
│   ├── state.py, i18n.py, formatters.py, theme.py
│   ├── components/          # Komponen atomik (shadcn_ui, theme_toggle, task_card, layout, badges)
│   ├── modals/              # Modal tugas, materi PDF, mata kuliah, pratinjau halaman sumber
│   └── pages/               # login, beranda, tugas, mata_kuliah, pustaka, pencarian
├── sample_pdfs/             # 3 modul PDF uji orisinal (5 halaman/berkas) untuk pengujian & demo
├── tests/                   # Unit test, AppTest UI, dan evaluasi 25 kueri Proposal T1
│   ├── test_backend.py
│   ├── test_app.py
│   └── test_pdf_eval.py
├── docs/uts/                # Lembar pengujian manual & kerangka presentasi UTS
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

Di Windows PowerShell, buat lingkungan dengan `py -3.11 -m venv .venv` dan aktifkan dengan `.\.venv\Scripts\Activate.ps1`. Buka `http://localhost:8501`. Untuk mencoba unggah PDF nyata langsung di aplikasi, gunakan 3 berkas contoh orisinal di folder `sample_pdfs/`.

## Pengujian otomatis & Evaluasi 25 Kueri (Proposal T1)

```sh
.venv/bin/python -m unittest discover -s tests -v
```

Ringkasan hasil pengujian otomatis pada 3 PDF uji (`sample_pdfs/`, 5 halaman per modul):
- **Unit test & AppTest (`test_backend.py`, `test_app.py`, `test_pdf_eval.py`):** 21/21 lulus pada DB sementara (tidak mengubah `data/kuliahku.sqlite3`).
- **20 pertanyaan berjawaban (Target T1: ≥ 16/20 di Top-3):** **19/20 (95%)** tepat pada nomor halaman sumber (Top-1: 19/20).
- **5 pertanyaan tanpa jawaban (Target T1: ≥ 4/5 → *"Materi belum ditemukan"*):** **5/5 (100%)** ditolak bersih.
- **Berkas tidak sesuai:** PDF pindaian/tanpa teks, `.txt`, dan `.pdf` rusak ditolak dengan pesan jelas tanpa merusak data tersimpan.

## Versi & Lisensi Pustaka Utama

| Pustaka | Versi teruji | Lisensi | Peran |
|---|---|---|---|
| `streamlit` | `1.68.0` | Apache-2.0 | Antarmuka web lokal |
| `streamlit-shadcn-ui` | `1.6.0` | MIT | Komponen UI (kartu KPI, badge, tabel, grafik, tombol) |
| `watchdog` | `7.1.1` | Apache-2.0 | Auto-reload saat perubahan berkas |
| `pymupdf` | `2.3` | Dual Licensed (GNU AGPL-3.0 / Artifex Commercial) | Ekstraksi teks & nomor halaman PDF |
| `numpy` | `2.5.5` | BSD-3-Clause | Dependensi numerik |

## Anggota Kelompok 4 (IF704)

Repositori aplikasi: `https://github.com/meddhawi/KuliahKu`

| Nama | NIM | Peran utama (Proposal T1) |
|---|---|---|
| Medhawi | `240401010108` | Ketua: kebutuhan, koordinasi pekerjaan, integrasi |
| Robi Setia Permadi | `230401010102` | Antarmuka, formulir tugas, dasbor, tampilan hasil pencarian |
| Hardiansyah | `230401010094` | Penyimpanan data, pengelolaan tugas, unggah dokumen |
| Arya Gesang Kalpataru Mulya | `250401020074` | Ekstraksi PDF dan pencarian materi beserta halaman sumber |
| Deni Rismanto | `230401010301` | Pengujian, panduan penggunaan, bahan presentasi & pameran |

Lihat [docs/uts/pengujian.md](docs/uts/pengujian.md), [docs/uts/demo.md](docs/uts/demo.md), dan [knowledge-bank/status-dan-handoff.md](knowledge-bank/status-dan-handoff.md) untuk kelengkapan UTS dan status terbaru.
