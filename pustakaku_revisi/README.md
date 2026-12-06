# PustakaKu - Aplikasi Manajemen Data Buku

**PustakaKu** adalah aplikasi desktop sederhana berbasis Python dan `tkinter` untuk mengelola koleksi data buku (tambah, tampilkan, cari, urutkan berdasarkan ID, judul, tahun, harga, atau stok, dan hapus) dengan penyimpanan permanen berformat JSON.

## Cara Menjalankan Aplikasi

Pastikan Python 3 sudah terpasang di komputer Anda (tidak memerlukan instalasi library tambahan karena hanya memakai library bawaan Python).

1. Buka terminal / Command Prompt / PowerShell.
2. Masuk ke folder `pustakaku`:
   ```bash
   cd pustakaku
   ```
3. Jalankan aplikasi:
   ```bash
   python main.py
   ```

## Cara Menjalankan Unit Test

Untuk menjalankan seluruh pengujian otomatis menggunakan `unittest` (berjalan tanpa membuka jendela UI):

1. Pastikan Anda berada di dalam folder `pustakaku`.
2. Jalankan perintah berikut:
   ```bash
   python -m unittest test_pustakaku -v
   ```

## Ringkasan Struktur File

```text
pustakaku/
├── main.py            # Titik masuk aplikasi, membuat window tkinter dan menjalankan GUI
├── ui.py              # Class AplikasiPustakaKu untuk antarmuka pengguna (form, kontrol, tabel Treeview)
├── models.py          # Class Buku beserta konversi to_dict() dan from_dict()
├── services.py        # Class ManajerBuku: tambah, hapus, linear_search, bubble_sort, filter_buku (**kwargs), hitung_total_stok (*args)
├── storage.py         # Fungsi simpan_data() dan muat_data() untuk file JSON dengan penanganan error
├── validasi.py        # Fungsi validasi_buku() untuk memvalidasi input dan melempar ValueError / assert
├── data_buku.json     # Berisi 15 data contoh buku awal
├── test_pustakaku.py  # Unit test (TestPustakaKu) menggunakan modul unittest
├── refactoring.md     # Tabel dokumentasi proses refactoring kode
└── README.md          # Panduan penggunaan dan struktur proyek
```
