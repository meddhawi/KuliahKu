# Status dan handoff

Pembaruan 19 Desember 2026 (WIB).

| Hal | Status saat handoff |
|---|---|
| Produk | KuliahKu dikonfirmasi sebagai kelanjutan Tugas 1 (dokumen *Ringkasan Analisis Aplikasi Pelacak Perkuliahan*, 15 Nov 2026). |
| Repositori aplikasi | `https://github.com/meddhawi/KuliahKu` (branch `main`, commit awal `9ac047a`; perubahan V3 lokal menunggu review & commit tim). |
| Stack terimplementasi | Python + Streamlit (`>=1.60,<2`) + SQLite (`data/kuliahku.sqlite3`) + `streamlit-shadcn-ui` (`>=1.6,<2`) + `watchdog` (`>=6`). |
| Arsitektur & fitur V3 | Arsitektur berlapis (`backend/` tanpa Streamlit, `frontend/` tanpa SQLite, `storage.py` facade), CRUD mata kuliah/tugas/materi, referensi kutipan, login demo tanpa kolom password, sesi/halaman aktif/*Ingat saya* persisten, tema Light/Dark/System (sinkron Shadow DOM shadcn), bahasa ID/EN, bobot & jenis penilaian, prioritas `bobot ÷ sisa hari`, filter terlambat, tautan sumber tervalidasi, status pemahaman materi, serta aturan lisensi *Boleh diindeks / Hanya referensi*. |
| Pengujian otomatis | Unit test backend (`tests/test_backend.py`) dan AppTest UI (`tests/test_app.py`) dijalankan pada DB sementara. |
| Pengujian manual UTS | **Belum diisi tim** pada `docs/uts/pengujian.md` (UTS-01 & UTS-02 perlu dijalankan pada commit final yang di-push). |
| Keterbatasan yang harus diungkap jujur | Login masih akses bebas (bukan autentikasi produksi). Kutipan PDF dan pencarian masih simulasi kata kunci (ekstraksi PDF & embedding semantik direncanakan untuk minggu ke-12 / pasca-UTS). |
| Tim, slide & video | NIM, kontribusi aktual tiap anggota, tautan video demo YouTube (3–6 menit), dan unggahan PDF per anggota di LMS masih perlu dilengkapi tim. |
| Tenggat | UTS 7–20 Desember 2026 (deadline **20 Desember 2026**). Tugas 2 dan UAS mengikuti minggu ke-12 dan ke-16 pada RPS. |

## Tindakan tersisa sebelum pengumpulan UTS

- [ ] Review perubahan lokal (`backend/`, `frontend/`, `tests/`, `.streamlit/`, `app.py`, `storage.py`, `requirements.txt`, `README.md`), lalu commit dan push ke `https://github.com/meddhawi/KuliahKu`.
- [ ] Lakukan verifikasi visual singkat di browser pada mode Dark (memastikan komponen `streamlit-shadcn-ui` ikut berubah gelap).
- [ ] Jalankan ulang UTS-01 dan UTS-02 pada commit final yang sama, simpan tangkapan layar asli, dan isi `docs/uts/pengujian.md`.
- [ ] Perbarui Proposal & Slide PPT (tautan repo, NIM seluruh anggota, kontribusi aktual, rencana kerja berikutnya, nama dosen di Slide 1, sinkronisasi path `tests/test_app.py` & pesan error validasi, pengungkapan jujur simulasi PDF/login demo).
- [ ] Rekam & unggah video demo 3–6 menit ke YouTube (pastikan akses bisa dibuka dosen), cantumkan tautannya di dokumen, lalu tiap anggota unggah PDF ke LMS sebelum tenggat.

## Rencana pasca-UTS (Minggu ke-12 & UAS)

- [ ] Ekstraksi teks PDF nyata per halaman (mis. `pymupdf` / `pypdf`) beserta indeks halaman sumber asli.
- [ ] Evaluasi pencarian semantik/hybrid dengan 25 kueri uji dan metrik relevansi (Top-3 hit rate / MRR).
- [ ] Autentikasi pengguna sesungguhnya (hash kata sandi & manajemen sesi aman) jika aplikasi keluar dari ruang lingkup lokal.

## Sumber

| Dokumen asal | Informasi yang dirujuk |
|---|---|
| `Ringkasan_Analisis_Aplikasi_Pelacak_Perkuliahan.pdf` | Empat fungsi MVP, bobot/jenis penilaian, prioritas `bobot ÷ sisa hari`, status pemahaman materi, aturan lisensi pengindeksan PDF, evaluasi 25 kueri |
| `UTS_PPPTIK_26-27_Ganjil.pdf` | Ketentuan, periode, format berkas PDF + video, dan integritas pelaporan jujur |
| Google Slides PPT V3 & Proposal V2 | Rancangan tampilan sage/forest, 4 mata kuliah / 8 tugas / 6 materi contoh, dan status dokumentasi kelompok |
