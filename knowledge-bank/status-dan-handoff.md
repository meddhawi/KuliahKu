# Status dan handoff

Pembaruan 19 Desember 2026 (WIB).

| Hal | Status saat handoff |
|---|---|
| Produk | KuliahKu — Kelompok 4 / IF704, Universitas Siber Asia (Dosen: Riad Sahara, S.Si., M.T.). |
| Repositori aplikasi | `https://github.com/meddhawi/KuliahKu` (branch `main`, commit lokal `7c38587` + pembaruan MVP 3 & 4 ekstraksi PDF nyata menunggu commit & push). |
| Stack terimplementasi | Python + Streamlit (`1.68.0`, Apache-2.0) + SQLite (`data/kuliahku.sqlite3`) + PyMuPDF (`2.3`, AGPL-3.0/Commercial) + `streamlit-shadcn-ui` (`1.6.0`, MIT) + `watchdog` (`7.1.1`, Apache-2.0). |
| Fitur terimplementasi (MVP 1–4) | Arsitektur berlapis (`backend/` tanpa Streamlit, `frontend/` tanpa SQLite), CRUD mata kuliah/tugas/materi, bobot & jenis penilaian, prioritas `bobot ÷ sisa hari`, filter terlambat, tautan sumber tervalidasi, **ekstraksi teks PDF nyata per halaman (`PyMuPDF`) ke `material_chunks` dengan `ON DELETE CASCADE`**, deteksi PDF pindaian/tanpa teks & non-PDF, **pencarian hybrid lokal (BM25-IDF + normalisasi ID/EN + vektor n-gram)** dengan ambang batas *"Materi belum ditemukan"*, status pemahaman materi, aturan lisensi *Boleh diindeks / Hanya referensi*, login demo tanpa password, sesi/halaman/tema/bahasa persisten, serta Dark/Light Mode sinkron. |
| Pengujian otomatis | **21/21 test lulus** (`tests/test_backend.py`, `tests/test_app.py`, `tests/test_pdf_eval.py`). Evaluasi 3 PDF uji (`sample_pdfs/`): **19/20 (95%)** halaman tepat di Top-3 (target T1 ≥ 16/20) dan **5/5 (100%)** pertanyaan tanpa jawaban mengembalikan *"Materi belum ditemukan"* (target T1 ≥ 4/5). |
| Pengujian manual UTS | **Belum diisi tim** pada `docs/uts/pengujian.md` (UTS-01 & UTS-02 perlu dijalankan pada commit final yang di-push). |
| Keterbatasan yang diungkap jujur | Login bersifat akses bebas lokal (bukan autentikasi produksi). Pencarian menggunakan mesin hybrid lokal ringan di atas chunk PDF `PyMuPDF` (bukan model neural `Sentence Transformers` untuk menghindari unduhan >1 GB di laptop tim). Data bawaan tombol *Atur ulang demo* masih memakai kutipan contoh PPT; 3 PDF nyata tersedia di `sample_pdfs/` untuk diunggah/diuji. |
| Anggota tim (Proposal T1) | Medhawi (`240401010108`), Robi Setia Permadi (`230401010102`), Hardiansyah (`230401010094`), Arya Gesang Kalpataru Mulya (`250401020074`), Deni Rismanto (`230401010301`). |
| Tenggat | UTS **20 Desember 2026**. Tugas 2 dan UAS mengikuti minggu ke-12 dan ke-16 pada RPS. |

## Tindakan tersisa sebelum pengumpulan UTS

- [ ] Commit dan `git push` seluruh pembaruan lokal (termasuk fitur ekstraksi PDF & `sample_pdfs/`) ke `https://github.com/meddhawi/KuliahKu`.
- [ ] Jalankan ulang UTS-01 dan UTS-02 pada commit final yang sama, simpan tangkapan layar asli, dan isi `docs/uts/pengujian.md`.
- [ ] Perbarui Proposal & Slide PPT (NIM 5 anggota dari Proposal T1, kontribusi aktual tiap anggota, nama dosen di Slide 1, tautan repo & video YouTube 3–6 menit, catatan versi/lisensi pustaka, serta pengungkapan jujur perbedaan mesin pencarian & login demo).
- [ ] Rekam & unggah video demo 3–6 menit ke YouTube (pastikan akses bisa dibuka dosen), ekspor PDF sesuai penamaan, dan tiap anggota unggah ke LMS.

## Sumber

| Dokumen asal | Informasi yang dirujuk |
|---|---|
| `T1_PPPTIK_KEL04_IF704_KuliahKu.pdf` | Identitas produk, NIM & peran 5 anggota, 4 fungsi MVP, rencana teknologi (`PyMuPDF`), rencana uji 3 PDF & 25 kueri, serta etika lisensi |
| `Ringkasan_Analisis_Aplikasi_Pelacak_Perkuliahan.pdf` | Bobot & jenis penilaian, prioritas `bobot ÷ sisa hari`, status pemahaman materi, aturan lisensi pengindeksan |
| `UTS_PPPTIK_26-27_Ganjil.pdf` | Ketentuan, periode, format PDF + video, dan integritas pelaporan |
