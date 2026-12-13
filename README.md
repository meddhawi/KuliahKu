# KuliahKu

Prototipe lokal untuk mencatat tugas per mata kuliah. Untuk demo UTS, pilih **PPPTIK**, tambahkan **Ringkas modul** dengan tenggat WIB, lalu jalankan ulang aplikasi. Pilih kembali PPPTIK dan ubah status tugas dari **To Do** ke **Completed**. Muat ulang halaman untuk memeriksa hasilnya.

## Jalankan di laptop

Dari akar repo, gunakan Python 3.11 dan jalankan perintah berikut.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Di Windows PowerShell, buat lingkungan dengan `py -3.11 -m venv .venv` dan aktifkan dengan `.\.venv\Scripts\Activate.ps1`. Buka alamat lokal yang dicetak Streamlit. Hentikan server dengan Ctrl+C. Untuk demo restart, ulangi perintah terakhir dari checkout yang sama. SQLite menyimpan data di `data/kuliahku.sqlite3` pada laptop masing-masing. Setiap laptop mendapat dua mata kuliah contoh saat pertama dijalankan.

## Pembagian pekerjaan di GitHub

Setelah repo tersedia di GitHub, buat satu issue untuk tiap baris di bawah dan tetapkan PIC. Tiap anggota membuat branch dari `main`, membuka pull request yang menautkan issue, dan mencantumkan cara memeriksa hasilnya. Gabungkan perubahan aplikasi sebelum merekam bukti akhir. Untuk tiga anggota, PIC pengujian bisa merangkap demo. Untuk lima anggota, pisahkan slide dan video.

| Issue | Berkas utama | Pekerjaan anggota dan kriteria selesai |
|---|---|---|
| 1 · Penyimpanan tugas | [storage.py](storage.py) | Periksa seed dan persistensi pada laptop lain. Coba tenggat kosong serta buka kembali tugas selesai. Catat temuan dan perbaiki bila perlu. |
| 2 · Alur input dan daftar | [app.py](app.py) | Coba form dengan judul kosong, tenggat WIB, dan dua mata kuliah. Rapikan alur berdasarkan temuan. Pastikan tugas tampil pada mata kuliah yang dipilih. |
| 3 · Dua uji awal | [Lembar pengujian](docs/uts/pengujian.md) | Jalankan UTS-01 dan UTS-02 pada commit yang sama. Isi hasil aktual dan lampirkan bukti yang dapat dibuka. |
| 4 · Presentasi dan demo | [Kerangka presentasi](docs/uts/demo.md) | Gunakan bukti dari issue 3, isi kontribusi aktual, ekspor PDF, dan rekam video. |

[Knowledge bank](knowledge-bank/README.md) memuat rancangan lengkap. CRUD penuh, dashboard, pustaka PDF, dan pencarian kutipan masuk rencana setelah alur minimum UTS stabil.
