# Produk dan arsitektur

KuliahKu membantu satu mahasiswa mengelola tugas dan mencari bagian materi yang berkaitan dengan tugas tersebut. Aplikasi dan data dijalankan secara lokal. Fitur di luar MVP meliputi kalender dan pengaturan lanjutan. Sinkronisasi LMS, multiakun, OCR PDF hasil pindai, dan pembuatan jawaban otomatis berada di luar lingkup versi awal.

## MVP

| Fungsi | Hasil bagi pengguna |
|---|---|
| Mata kuliah dan tugas | Mengelompokkan, menambah, mengubah, dan menghapus tugas, termasuk tautan sumber dan tenggat opsional |
| Daftar dan progres | Memfilter menurut mata kuliah atau status, mengurutkan tenggat, melihat tugas terlambat dan persentase selesai |
| Pustaka PDF | Mengunggah, melihat daftar, dan menghapus materi per mata kuliah dengan sumber halaman yang dapat diperiksa |
| Pencarian berbasis sumber | Mencari dari pertanyaan atau detail tugas dan memperoleh hingga tiga kutipan yang relevan |

## Keputusan stack

- **Asumsi UTS.** Python, Streamlit, dan SQLite mengikuti draf proposal. Periksa dulu stack prototipe yang sudah dipakai tim.
- **Alternatif yang tercatat.** Breakdown fitur mengusulkan Flask, Jinja2, Tailwind CSS, HTMX, dan SQLAlchemy. Bila tim memilih alternatif ini, catat alasan, dampak ke jadwal, dan kebutuhan konfirmasi ke dosen jika proposal sudah disetujui.
- **Dokumen dan pencarian.** Rencana memakai PyMuPDF dan Sentence Transformers dengan skor cosine similarity. Kandidat model adalah `paraphrase-multilingual-MiniLM-L12-v2`. Pilihan model, versi, lisensi, kebutuhan pengunduhan awal, dan performa di laptop tim masih perlu dicatat setelah uji.
- **Batas modul usulan.** Antarmuka memanggil layanan tugas, materi, dan pencarian. Logika bisnis dan penyimpanan dipisahkan dari antarmuka. Muat model ketika pengindeksan atau pencarian digunakan agar alur tugas bisa dijalankan secara mandiri.

## Rancangan data

| Entitas | Atribut inti dan relasi |
|---|---|
| `courses` | ID dan nama wajib. Satu mata kuliah memiliki banyak tugas dan materi. |
| `tasks` | ID, `course_id`, judul, deskripsi, status, tenggat opsional, tautan sumber opsional, dan `completed_at`. |
| `materials` | ID, `course_id`, judul, nama berkas asli, jalur penyimpanan internal, jumlah halaman, dan status pemrosesan. |
| `document_chunks` | `material_id`, nomor halaman mulai dari 1, urutan dalam halaman, kutipan teks, embedding, dan identitas model. |

- Status awal tugas adalah **To Do**. Pengguna dapat mengubahnya ke **In Progress** atau **Completed**. Catat waktu selesai saat ditandai selesai dan kosongkan saat tugas dibuka kembali. Status pengumpulan LMS dicatat berdasarkan bukti terpisah bila dibutuhkan.
- Tenggat kosong tampil sebagai **Belum terkonfirmasi**. Simpan waktu secara konsisten dan tampilkan dalam WIB. Hitung terlambat saat tenggat telah lewat dan tugas masih aktif. Urutkan tugas aktif yang bertenggat dan tampilkan tugas tanpa tenggat terpisah.
- Aktifkan integritas relasi SQLite. Tolak penghapusan mata kuliah selama masih ada tugas atau materi. Progres dihitung dari jumlah tugas selesai dibagi total tugas, dengan tampilan kosong jika total nol.

## Alur PDF dan pencarian

1. Validasi file dan mata kuliah. Simpan PDF dengan nama internal unik, lalu ekstrak teks per halaman. PDF rusak atau tanpa teks diberi status gagal dan alasan yang dapat dibaca.
2. Bagi teks menjadi potongan dalam satu halaman dan simpan kutipan beserta nomor halaman. Materi dapat berstatus **Extracted** pada prototipe kata kunci dan **Ready** setelah embedding berhasil dibuat. Jika pemrosesan diulang, ganti indeks lama dalam satu transaksi. Jika model berubah, indeks ulang sebelum menggunakannya.
3. Ambil kandidat dari mata kuliah yang dipilih dan materi yang berstatus **Ready**. Bentuk query dari teks manual atau judul dan deskripsi tugas. Hitung kemiripan, terapkan ambang hasil kalibrasi, lalu tampilkan hingga tiga kutipan, judul dokumen, dan nomor halaman. Jika tidak ada hasil yang lolos, tampilkan **Materi belum ditemukan**.
4. Saat materi dihapus, hilangkan metadata dan indeks agar hasilnya langsung berhenti muncul, lalu bersihkan berkas lokal. Catat kegagalan penghapusan berkas untuk dicoba ulang.

Gunakan data sintetis atau materi dengan izin untuk demo. Simpan PDF pengguna, isi basis data lokal, indeks dokumen, dan konfigurasi rahasia di luar artefak yang dibagikan.
