"""
Modul models.py
Berisi class Buku untuk merepresentasikan satu data buku pada aplikasi PustakaKu.
"""


class Buku:
    """Class yang menyimpan data lengkap sebuah buku."""

    def __init__(self, id_buku, judul, penulis, kategori, tahun, harga, stok):
        """Membuat objek Buku baru dengan atribut yang sudah ditentukan."""
        self.id = id_buku
        self.judul = judul
        self.penulis = penulis
        self.kategori = kategori
        self.tahun = tahun
        self.harga = harga
        self.stok = stok

    def to_dict(self):
        """Mengubah objek Buku menjadi dictionary agar mudah disimpan ke JSON."""
        return {
            "id": self.id,
            "judul": self.judul,
            "penulis": self.penulis,
            "kategori": self.kategori,
            "tahun": self.tahun,
            "harga": self.harga,
            "stok": self.stok,
        }

    def from_dict(data):
        """Membuat objek Buku baru dari dictionary hasil pembacaan file JSON."""
        # Memastikan data berupa dictionary dan memiliki semua kunci wajib
        if not isinstance(data, dict):
            raise ValueError("Data buku harus berbentuk dictionary.")

        kunci_wajib = ["id", "judul", "penulis", "kategori", "tahun", "harga", "stok"]
        for kunci in kunci_wajib:
            if kunci not in data:
                raise ValueError("Data buku tidak lengkap, kolom '" + kunci + "' tidak ditemukan.")

        try:
            tahun = int(data["tahun"])
            harga = int(data["harga"])
            stok = int(data["stok"])
        except (TypeError, ValueError):
            raise ValueError("Kolom tahun, harga, dan stok harus berupa angka bulat.")

        return Buku(
            id_buku=str(data["id"]),
            judul=str(data["judul"]),
            penulis=str(data["penulis"]),
            kategori=str(data["kategori"]),
            tahun=tahun,
            harga=harga,
            stok=stok,
        )
