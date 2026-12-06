"""
Modul services.py
Berisi class ManajerBuku untuk mengelola logika bisnis aplikasi PustakaKu:
tambah, hapus, linear search, bubble sort, filter, dan hitung total stok.
"""

from models import Buku  # Mengimpor class Buku untuk pembuatan dan pengelolaan objek buku


class ManajerBuku:
    """Class yang mengelola kumpulan data buku serta proses pencarian dan pengurutan."""

    def __init__(self, daftar_buku=None):
        """Inisialisasi ManajerBuku dengan daftar buku awal (default list kosong)."""
        if daftar_buku is None:
            self.daftar_buku = []
        else:
            self.daftar_buku = list(daftar_buku)

    def tambah(self, buku):
        """Menambahkan satu objek Buku ke dalam daftar_buku."""
        if not isinstance(buku, Buku):
            raise ValueError("Data yang ditambahkan harus berupa objek Buku.")
        self.daftar_buku.append(buku)

    def id_buku_berikutnya(self):
        """Menghasilkan ID buku berikutnya berdasarkan nomor terbesar yang sudah digunakan."""
        nomor_terbesar = 0
        for buku in self.daftar_buku:
            id_buku = str(buku.id).strip().upper()
            if id_buku.startswith("B") and id_buku[1:].isdigit():
                nomor_terbesar = max(nomor_terbesar, int(id_buku[1:]))

        return "B" + str(nomor_terbesar + 1).zfill(3)

    def hapus(self, id_buku):
        """
        Menghapus buku berdasarkan ID buku.
        ID buku setelah ID yang dihapus akan digeser turun satu nomor.
        Mengembalikan True jika buku ditemukan dan dihapus, False jika tidak ditemukan.
        """
        for indeks in range(len(self.daftar_buku)):
            if self.daftar_buku[indeks].id == id_buku:
                self.daftar_buku.pop(indeks)
                id_normal = str(id_buku).strip().upper()
                if id_normal.startswith("B") and id_normal[1:].isdigit():
                    nomor_dihapus = int(id_normal[1:])
                    for buku in self.daftar_buku:
                        id_buku_saat_ini = str(buku.id).strip().upper()
                        if (
                            id_buku_saat_ini.startswith("B")
                            and id_buku_saat_ini[1:].isdigit()
                            and int(id_buku_saat_ini[1:]) > nomor_dihapus
                        ):
                            buku.id = "B" + str(int(id_buku_saat_ini[1:]) - 1).zfill(3)
                return True
        return False

    def linear_search(self, kata_kunci):
        """
        Mencari buku menggunakan algoritma Linear Search buatan sendiri (loop manual).
        Pencarian tidak peka huruf besar/kecil dan memeriksa kolom judul, penulis, dan kategori.
        """
        kata = str(kata_kunci).strip().lower()
        if not kata:
            return list(self.daftar_buku)

        hasil = []
        # Loop satu per satu melalui seluruh daftar buku
        for buku in self.daftar_buku:
            judul_cocok = kata in buku.judul.lower()
            penulis_cocok = kata in buku.penulis.lower()
            kategori_cocok = kata in buku.kategori.lower()

            if judul_cocok or penulis_cocok or kategori_cocok:
                hasil.append(buku)

        return hasil

    def bubble_sort(self, kolom="judul", turun=False):
        """
        Mengurutkan daftar buku menggunakan algoritma Bubble Sort buatan sendiri.
        Parameter menggunakan keyword argument: kolom="judul", turun=False.
        Memakai lambda sebagai pengambil nilai kolom yang diurutkan,
        serta flag 'swapped' untuk berhenti lebih awal jika data sudah terurut.
        """
        # Konsep lambda: fungsi singkat untuk mengambil nilai kolom dari objek Buku
        pengambil_nilai = {
            "id": lambda buku: buku.id.lower(),
            "judul": lambda buku: buku.judul.lower(),
            "tahun": lambda buku: buku.tahun,
            "harga": lambda buku: buku.harga,
            "stok": lambda buku: buku.stok,
        }

        if kolom not in pengambil_nilai:
            raise ValueError("Kolom pengurutan tidak dikenal: " + str(kolom))

        ambil = pengambil_nilai[kolom]
        hasil = list(self.daftar_buku)
        panjang = len(hasil)

        # Proses Bubble Sort dengan flag 'swapped' (hasil refactoring)
        for i in range(panjang):
            swapped = False
            for j in range(0, panjang - i - 1):
                nilai_kiri = ambil(hasil[j])
                nilai_kanan = ambil(hasil[j + 1])

                if turun:
                    perlu_tukar = nilai_kiri < nilai_kanan
                else:
                    perlu_tukar = nilai_kiri > nilai_kanan

                if perlu_tukar:
                    hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                    swapped = True

            # Jika tidak ada pertukaran dalam satu putaran, data sudah terurut
            if not swapped:
                break

        self.daftar_buku = hasil
        return list(self.daftar_buku)

    def filter_buku(self, **kwargs):
        """
        Menyaring buku berdasarkan kriteria opsional memakai **kwargs.
        Kriteria yang didukung: kategori, tahun_min, harga_max.
        """
        # Konsep **kwargs: menerima banyak argumen kata kunci secara fleksibel
        kategori_cari = kwargs.get("kategori")
        tahun_min = kwargs.get("tahun_min")
        harga_max = kwargs.get("harga_max")

        hasil = []
        for buku in self.daftar_buku:
            cocok = True

            if kategori_cari is not None:
                if buku.kategori.lower() != str(kategori_cari).strip().lower():
                    cocok = False

            if tahun_min is not None:
                if buku.tahun < int(tahun_min):
                    cocok = False

            if harga_max is not None:
                if buku.harga > int(harga_max):
                    cocok = False

            if cocok:
                hasil.append(buku)

        return hasil

    def hitung_total_stok(self, *args):
        """
        Menghitung total stok buku memakai *args.
        Jika *args kosong, menghitung total stok seluruh buku di daftar_buku.
        Jika *args diisi objek Buku (atau list/angka stok), menghitung jumlah stoknya.
        """
        # Konsep *args: menerima jumlah argumen posisi yang bervariasi
        if len(args) == 0:
            daftar_target = self.daftar_buku
        else:
            daftar_target = args

        total = 0
        for item in daftar_target:
            if isinstance(item, Buku):
                total += item.stok
            elif isinstance(item, int):
                total += item
            else:
                raise ValueError("Argumen hitung_total_stok harus berupa objek Buku atau angka stok.")

        return total
