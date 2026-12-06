"""
Modul test_pustakaku.py
Berisi unit test menggunakan modul unittest untuk menguji fitur inti aplikasi PustakaKu
tanpa membuka jendela GUI.
"""

import os  # Library bawaan Python untuk menghapus file sementara setelah tes selesai
import unittest  # Library bawaan Python untuk menulis dan menjalankan pengujian unit

from models import Buku  # Mengimpor class Buku untuk membuat data uji
from services import ManajerBuku  # Mengimpor class ManajerBuku yang akan diuji
from storage import muat_data, simpan_data  # Mengimpor fungsi baca/tulis JSON
from validasi import validasi_buku  # Mengimpor fungsi validasi input buku


class TestPustakaKu(unittest.TestCase):
    """Kumpulan pengujian otomatis untuk logika manajemen data buku PustakaKu."""

    def setUp(self):
        """Menyiapkan data contoh kecil sebelum setiap fungsi uji dijalankan."""
        self.daftar_awal = [
            Buku("B001", "Laskar Pelangi", "Andrea Hirata", "Novel", 2005, 89000, 10),
            Buku("B002", "Clean Code", "Robert C. Martin", "Teknologi", 2008, 250000, 5),
            Buku("B003", "Filosofi Teras", "Henry Manampiring", "Pengembangan Diri", 2018, 98000, 15),
            Buku("B004", "Bumi Manusia", "Pramoedya Ananta Toer", "Sejarah", 1980, 125000, 7),
        ]
        self.manajer = ManajerBuku(self.daftar_awal)
        self.file_tes = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tes_sementara.json")

    def tearDown(self):
        """Membersihkan file sementara jika dibuat selama pengujian."""
        if os.path.exists(self.file_tes):
            os.remove(self.file_tes)

    def test_tambah_buku(self):
        """Menguji penambahan buku baru ke dalam ManajerBuku."""
        buku_baru = Buku("B005", "Atomic Habits", "James Clear", "Pengembangan Diri", 2018, 145000, 12)
        self.manajer.tambah(buku_baru)
        self.assertEqual(len(self.manajer.daftar_buku), 5)
        self.assertEqual(self.manajer.daftar_buku[-1].id, "B005")

    def test_id_buku_berikutnya(self):
        """ID berikutnya memakai nomor terbesar yang ada, bukan posisi buku di daftar."""
        self.manajer.tambah(
            Buku("B015", "Buku Tes", "Penulis Tes", "Novel", 2020, 50000, 3)
        )
        self.assertEqual(self.manajer.id_buku_berikutnya(), "B016")

    def test_hapus_buku(self):
        """Menguji penghapusan buku berdasarkan ID yang ada dan tidak ada."""
        hasil_ada = self.manajer.hapus("B002")
        self.assertTrue(hasil_ada)
        self.assertEqual(len(self.manajer.daftar_buku), 3)

        hasil_tidak_ada = self.manajer.hapus("B999")
        self.assertFalse(hasil_tidak_ada)

    def test_hapus_buku_menggeser_id_selanjutnya(self):
        """Menguji ID setelah buku yang dihapus turun satu nomor."""
        self.assertTrue(self.manajer.hapus("B002"))

        self.assertEqual(
            [buku.id for buku in self.manajer.daftar_buku],
            ["B001", "B002", "B003"],
        )
        self.assertEqual(self.manajer.daftar_buku[1].judul, "Filosofi Teras")
        self.assertEqual(self.manajer.id_buku_berikutnya(), "B004")

    def test_linear_search_ketemu_dan_tidak_ketemu(self):
        """Menguji pencarian linear search untuk kata kunci yang cocok dan tidak cocok."""
        # Pencarian tidak peka huruf besar/kecil di kolom penulis
        hasil_ketemu = self.manajer.linear_search("andrea")
        self.assertEqual(len(hasil_ketemu), 1)
        self.assertEqual(hasil_ketemu[0].id, "B001")

        # Pencarian di kolom kategori
        hasil_kategori = self.manajer.linear_search("TEKNOLOGI")
        self.assertEqual(len(hasil_kategori), 1)
        self.assertEqual(hasil_kategori[0].judul, "Clean Code")

        # Pencarian yang tidak ditemukan
        hasil_kosong = self.manajer.linear_search("komik jepang")
        self.assertEqual(len(hasil_kosong), 0)

    def test_bubble_sort_naik_dan_turun(self):
        """Menguji pengurutan bubble sort naik (ascending) dan turun (descending)."""
        hasil_id_naik = self.manajer.bubble_sort(kolom="id", turun=False)
        self.assertEqual([buku.id for buku in hasil_id_naik], ["B001", "B002", "B003", "B004"])

        hasil_id_turun = self.manajer.bubble_sort(kolom="id", turun=True)
        self.assertEqual([buku.id for buku in hasil_id_turun], ["B004", "B003", "B002", "B001"])

        # Urutkan harga dari termurah ke termahal (naik)
        hasil_naik = self.manajer.bubble_sort(kolom="harga", turun=False)
        daftar_harga_naik = [buku.harga for buku in hasil_naik]
        self.assertEqual(daftar_harga_naik, [89000, 98000, 125000, 250000])

        # Urutkan tahun dari terbaru ke terlama (turun)
        hasil_turun = self.manajer.bubble_sort(kolom="tahun", turun=True)
        daftar_tahun_turun = [buku.tahun for buku in hasil_turun]
        self.assertEqual(daftar_tahun_turun, [2018, 2008, 2005, 1980])

    def test_validasi_gagal_harga_negatif_dan_input_lain(self):
        """Menguji fungsi validasi melempar ValueError saat harga negatif atau input tidak valid."""
        with self.assertRaises(ValueError):
            validasi_buku("B010", "Judul Tes", "Penulis Tes", "Novel", "2020", "-5000", "3", self.manajer.daftar_buku)

        # Uji ID duplikat
        with self.assertRaises(ValueError):
            validasi_buku("B001", "Judul Lain", "Penulis Lain", "Novel", "2020", "50000", "3", self.manajer.daftar_buku)

        # Uji kolom kosong
        with self.assertRaises(ValueError):
            validasi_buku("B011", "", "Penulis Tes", "Novel", "2020", "50000", "3", self.manajer.daftar_buku)

    def test_hitung_total_stok_args(self):
        """Menguji fungsi hitung_total_stok yang memanfaatkan *args."""
        # Tanpa argumen: menjumlahkan stok seluruh buku di manajer (10 + 5 + 15 + 7 = 37)
        self.assertEqual(self.manajer.hitung_total_stok(), 37)

        # Dengan *args berisi beberapa objek Buku tertentu (10 + 15 = 25)
        total_pilihan = self.manajer.hitung_total_stok(self.daftar_awal[0], self.daftar_awal[2])
        self.assertEqual(total_pilihan, 25)

    def test_filter_buku_kwargs(self):
        """Menguji fungsi filter_buku yang memanfaatkan **kwargs."""
        hasil = self.manajer.filter_buku(tahun_min=2005, harga_max=100000)
        daftar_id = [buku.id for buku in hasil]
        self.assertEqual(daftar_id, ["B001", "B003"])

        hasil_kategori = self.manajer.filter_buku(kategori="Sejarah")
        self.assertEqual(len(hasil_kategori), 1)
        self.assertEqual(hasil_kategori[0].id, "B004")

    def test_storage_simpan_dan_muat_serta_error(self):
        """Menguji penyimpanan dan pemuatan file JSON serta penanganan file hilang/rusak."""
        berhasil, pesan = simpan_data(self.manajer.daftar_buku, self.file_tes)
        self.assertTrue(berhasil)
        self.assertEqual(pesan, "")

        data_muat, pesan_muat = muat_data(self.file_tes)
        self.assertEqual(len(data_muat), 4)
        self.assertEqual(pesan_muat, "")

        # Uji file tidak ditemukan
        data_hilang, pesan_hilang = muat_data("file_tidak_ada_12345.json")
        self.assertEqual(data_hilang, [])
        self.assertIn("tidak ditemukan", pesan_hilang)

        # Uji file JSON rusak
        with open(self.file_tes, mode="w", encoding="utf-8") as file:
            file.write("{json rusak")
        data_rusak, pesan_rusak = muat_data(self.file_tes)
        self.assertEqual(data_rusak, [])
        self.assertIn("rusak", pesan_rusak)


if __name__ == "__main__":
    unittest.main()
