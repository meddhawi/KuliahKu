# Rencana implementasi KuliahKu

Rencana kerja per 13 Desember 2026 (WIB). Urutan di bawah mengasumsikan Streamlit dan SQLite untuk prototipe UTS, mengikuti draf proposal. Tim perlu memeriksa prototipe yang mungkin sudah ada sebelum memilih stack dan membagi pekerjaan atas nama anggota. Lihat [keputusan stack](produk-dan-arsitektur.md#keputusan-stack).

| Tahap | Target akademik | Hasil kerja yang dapat diperiksa |
|---|---|---|
| UTS | Periode 7–20 Desember 2026. Jam penutupan WIB belum terkonfirmasi. | Satu alur yang berjalan, minimal dua pengujian aktual, presentasi PDF 5–8 slide, video demo sekitar 3–6 menit |
| Tugas 2 | Minggu ke-12 menurut RPS. Tanggal dan jam LMS belum terkonfirmasi. | Produk final, minimal tiga skenario uji sesuai rencana proposal, dokumentasi teknis 2–4 halaman, tautan repositori atau berkas aplikasi |
| UAS | Minggu ke-16 menurut RPS. Tanggal dan jam LMS belum terkonfirmasi. | Poster digital, video demo final di YouTube, tautan akses produk atau repositori |

## Milestone UTS

Rentang hari berikut adalah target internal yang diusulkan. Hari 1 dimulai saat tim mulai mengerjakan rencana ini.

| Urutan | Target | Pekerjaan | Bergantung pada | Peran usulan | Bukti selesai |
|---|---|---|---|---|---|
| 1 | Hari 1 | Inventarisasi kode dan artefak tim. Pilih stack, sepakati alur demo, siapkan konfigurasi lokal, SQLite, dan data contoh. | Akses ke pekerjaan tim | Koordinator dan backend | Anggota lain bisa membuka aplikasi dan memuat data contoh |
| 2 | Hari 1–2 | Buat daftar mata kuliah dan alur tambah tugas, daftar tugas, serta perubahan status. Pakai data awal untuk mata kuliah jika CRUD belum siap. | 1 | Backend dan antarmuka | Tugas baru muncul, status dapat diubah, dan keduanya bertahan setelah restart |
| 3 | Hari 2–3 | Jalankan UTS-01 dan UTS-02. Perbaiki kegagalan yang menghalangi demo dan rekam hasil aktual. | 2 | Pengujian dan backend | Dua catatan uji dengan input, hasil aktual, dan bukti yang dapat dibuka |
| 4 | Hari 3–4 | Susun slide dan rekam alur aktual. Uji akses berkas dan video. Cek format unggahan di LMS. | 3 | Seluruh anggota | PDF 5–8 slide, video sekitar 3–6 menit, kontribusi aktual dan rencana minggu ke-12 tercantum |
| 5 | Jika alur utama stabil | Coba unggah satu PDF dan tampilkan kutipan hasil pencarian kata kunci dengan halaman yang bisa diperiksa. | 3 | Pencarian | Satu contoh kutipan cocok dengan halaman sumber |

Alur demonstrasi minimum adalah pilih mata kuliah → isi judul dan tenggat → simpan → buka kembali aplikasi → tandai selesai → muat ulang. Dashboard lengkap, filter, CRUD penuh, dan pengolahan PDF tetap menjadi target pengembangan. Bila waktu UTS menyempit, tunda bagian tersebut sampai dua uji utama dan bukti presentasi siap.

## Milestone Tugas 2

| Urutan | Pekerjaan | Bergantung pada | Peran usulan | Kriteria penerimaan |
|---|---|---|---|---|
| 6 | Lengkapi CRUD mata kuliah dan tugas, filter gabungan, pengurutan tenggat, progres dan indikator terlambat. | 2 | Backend dan antarmuka | Penyimpanan, filter, dan dashboard sesuai data uji, termasuk tenggat kosong dan tugas selesai |
| 7 | Bangun pustaka PDF, validasi unggahan, ekstraksi per halaman, penghapusan materi, dan uji pada tiga PDF. | 1 dan relasi mata kuliah | Backend dan pencarian | Tiga PDF teks diproses. Berkas gagal memiliki pesan yang jelas dan materi yang dihapus hilang dari hasil |
| 8 | Tambahkan potongan teks per halaman, embedding lokal, pemeringkatan, dan pencarian dari detail tugas. Kalibrasi ambang dengan contoh terpisah. | 6 dan 7 | Pencarian dan antarmuka | Maksimal tiga kutipan dari mata kuliah yang sama dengan dokumen dan halaman yang benar |
| 9 | Jalankan uji fungsional dan evaluasi pencarian. Uji pemasangan pada laptop anggota lain dan susun dokumentasi teknis 2–4 halaman. | 6–8 | Pengujian dan koordinator | Hasil aktual tersedia, termasuk target 16/20 dan 4/5 serta temuan yang tersisa. Versi aplikasi dan panduan dapat dirujuk |

Mulai menyiapkan PDF contoh dan percobaan ekstraksi saat alur tugas dibangun. Pemrosesan PDF dan pengelolaan tugas dapat dikerjakan paralel setelah relasi mata kuliah disepakati. Uji waktu pemrosesan dan pencarian pada laptop tim sebelum menambah fitur pendukung seperti kalender dan pratinjau PDF.

## Milestone UAS

1. Perbaiki masalah dari hasil uji, lalu tandai versi demo yang sudah diperiksa dari pemasangan hingga pencarian.
2. Buat poster dan video final yang memperlihatkan tugas dengan tenggat, pencarian materi, serta verifikasi halaman sumber.
3. Periksa akses publikasi dan tautan produk. Untuk aplikasi lokal, gunakan tautan repositori atau paket aplikasi beserta cara menjalankannya sesuai RPS.

Rincian [pengujian, demo, dan pencatatan bukti](pengujian-dan-demo.md) serta [asal ketentuan akademik](status-dan-handoff.md#sumber) tersedia di paket ini.
