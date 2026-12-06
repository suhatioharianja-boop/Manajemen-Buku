"""
Modul validasi.py
Berisi fungsi untuk memvalidasi data buku sebelum ditambahkan ke daftar buku.
"""


def validasi_buku(id_buku, judul, penulis, kategori, tahun_teks, harga_teks, stok_teks, daftar_buku):
    """
    Memeriksa kebenaran input data buku.
    Jika valid, mengembalikan dictionary data buku yang sudah dikonversi.
    Jika tidak valid, melempar ValueError dengan pesan yang jelas.
    """
    # Memastikan parameter daftar_buku benar-benar berupa list (konsep assert)
    assert isinstance(daftar_buku, list), "daftar_buku harus berupa list."

    # Membersihkan spasi berlebih di awal dan akhir teks
    id_bersih = str(id_buku).strip()
    judul_bersih = str(judul).strip()
    penulis_bersih = str(penulis).strip()
    kategori_bersih = str(kategori).strip()

    # Memeriksa apakah ada kolom teks yang kosong
    if not id_bersih:
        raise ValueError("ID buku tidak boleh kosong.")
    if not judul_bersih:
        raise ValueError("Judul buku tidak boleh kosong.")
    if not penulis_bersih:
        raise ValueError("Nama penulis tidak boleh kosong.")
    if not kategori_bersih:
        raise ValueError("Kategori buku tidak boleh kosong.")

    # Cek apakah ID sudah digunakan oleh buku lain
    for buku in daftar_buku:
        if buku.id.lower() == id_bersih.lower():
            raise ValueError("ID buku '" + id_bersih + "' sudah terdaftar.")

    # Konversi dan cek tahun terbit
    try:
        tahun = int(str(tahun_teks).strip())
    except ValueError:
        raise ValueError("Tahun terbit harus berupa angka bulat.")

    if tahun < 1450 or tahun > 2100:
        raise ValueError("Tahun terbit tidak wajar (harus antara 1450 sampai 2100).")

    # Konversi dan cek harga buku
    try:
        harga = int(str(harga_teks).strip())
    except ValueError:
        raise ValueError("Harga buku harus berupa angka bulat.")

    if harga < 0:
        raise ValueError("Harga buku tidak boleh negatif.")

    # Konversi dan cek jumlah stok
    try:
        stok = int(str(stok_teks).strip())
    except ValueError:
        raise ValueError("Stok buku harus berupa angka bulat.")

    if stok < 0:
        raise ValueError("Stok buku tidak boleh negatif.")

    return {
        "id": id_bersih,
        "judul": judul_bersih,
        "penulis": penulis_bersih,
        "kategori": kategori_bersih,
        "tahun": tahun,
        "harga": harga,
        "stok": stok,
    }
