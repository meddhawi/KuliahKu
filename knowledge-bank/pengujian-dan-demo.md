# Pengujian dan demo

Semua skenario di bawah berstatus **belum diuji** dalam catatan ini. Gunakan data contoh, catat versi aplikasi, dan simpan bukti untuk setiap hasil yang dilaporkan.

## Dua uji awal UTS

| ID | Input dan langkah | Hasil yang diharapkan | Bukti |
|---|---|---|---|
| UTS-01 | Pilih mata kuliah contoh. Tambahkan tugas “Ringkas modul” dengan tenggat contoh WIB. Tutup aplikasi dan jalankan kembali dengan basis data yang sama. | Tugas muncul satu kali dengan mata kuliah dan tenggat yang sama. Status awal To Do. | Tangkapan layar atau cuplikan sebelum dan sesudah restart |
| UTS-02 | Buka tugas dari UTS-01. Tandai selesai, lalu muat ulang. | Status tetap Completed. Jika dashboard sudah tersedia, jumlah tugas selesai bertambah satu dan tugas berhenti dihitung terlambat. | Tampilan sebelum dan sesudah perubahan serta setelah muat ulang |

## Uji penerimaan Tugas 2

| ID | Skenario | Kriteria penerimaan |
|---|---|---|
| T2-01 | CRUD, persistensi, filter gabungan, tenggat kosong atau lewat, dan status selesai yang dibuka kembali | Pengurutan dan filter sesuai data. Tugas tanpa tenggat tampil sebagai belum terkonfirmasi. Tugas selesai dikecualikan dari terlambat. Pembukaan kembali mengosongkan waktu selesai. |
| T2-02 | Proses tiga PDF teks. Coba file non-PDF, PDF rusak, dan PDF tanpa teks. Hapus satu PDF dari pustaka. | Teks dan halaman cocok dengan dokumen asli. Berkas bermasalah menghasilkan pesan. Dokumen yang dihapus hilang dari pustaka dan hasil pencarian. |
| T2-03 | Jalankan pencarian manual dan dari detail tugas dengan PDF dari lebih dari satu mata kuliah | Maksimal tiga hasil dari mata kuliah yang dipilih, dengan kutipan, nama dokumen, dan nomor halaman yang bisa diverifikasi. Ambang memenuhi target evaluasi di bawah. |

### Evaluasi pencarian

1. Siapkan 20 kueri bahasa Indonesia dengan daftar dokumen dan halaman relevan yang ditetapkan sebelum uji. Siapkan lima kueri yang jawabannya absen dari materi mata kuliah terkait.
2. Kalibrasi ambang menggunakan himpunan kueri lain. Kunci konfigurasi model, pembagian teks, dan ambang sebelum menjalankan 25 kueri evaluasi.
3. Hitung keberhasilan bila minimal satu dari tiga hasil teratas mengarah ke dokumen dan halaman relevan. Targetnya **≥16/20**. Untuk kueri tanpa jawaban, hitung pesan “Materi belum ditemukan”. Targetnya **≥4/5**. Periksa kecocokan kutipan dengan PDF secara manual.
4. Catat waktu pengindeksan dan pencarian beserta spesifikasi laptop. Simpan seluruh hasil, termasuk kueri yang meleset, sebagai dasar penentuan perbaikan.

Gunakan catatan per uji berisi **ID, tanggal WIB, penguji, commit atau versi, data uji, langkah, hasil yang diharapkan, hasil aktual, status, dan tautan bukti**.

## Demo UTS

Tunjukkan konteks produk, lalu buat satu tugas dengan data contoh, buka kembali aplikasi untuk memperlihatkan persistensi, ubah status, dan tampilkan bukti kedua uji. Jika PDF sudah berjalan, tunjukkan satu kutipan dan halaman sumber. Tutup dengan hasil aktual, kendala, kontribusi tiap anggota, dan rencana menuju minggu ke-12.

Siapkan 5–8 slide dan video 3–6 menit. Cantumkan tautan YouTube publik atau tidak publik pada slide akhir dan LMS. Gunakan nama presentasi `UTS_PPPTIK_KELXX_KELAS_NAMAPRODUK.pdf`. Verifikasi kebutuhan Lembar Jawaban `NAMA_NIM.pdf` di LMS. Setiap anggota mengunggah jawaban sendiri menurut instruksi UTS.
