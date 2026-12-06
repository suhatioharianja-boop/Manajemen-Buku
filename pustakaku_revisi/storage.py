"""
Modul storage.py
Mengatur penyimpanan dan pembacaan data buku dari file JSON.
"""

import json  # Library bawaan Python untuk membaca dan menulis format JSON
import os  # Library bawaan Python untuk mengelola path dan mengecek keberadaan file

from models import Buku  # Mengimpor class Buku dari modul models


def simpan_data(daftar_buku, nama_file="data_buku.json"):
    """
    Menyimpan daftar objek Buku ke dalam file JSON dengan encoding UTF-8.
    Mengembalikan tuple (berhasil, pesan_error).
    """
    try:
        data_simpan = []
        for buku in daftar_buku:
            data_simpan.append(buku.to_dict())

        # Menulis data ke file menggunakan context manager with open dan mode 'w'
        with open(nama_file, mode="w", encoding="utf-8") as file:
            json.dump(data_simpan, file, indent=2, ensure_ascii=False)
        return True, ""
    except (OSError, TypeError, ValueError) as error:
        return False, "Gagal menyimpan data ke file: " + str(error)


def muat_data(nama_file="data_buku.json"):
    """
    Membaca daftar buku dari file JSON.
    Mengembalikan tuple (daftar_buku, pesan_error).
    Jika file hilang atau rusak, mengembalikan list kosong beserta pesan error.
    """
    daftar_buku = []
    try:
        # Membaca file menggunakan context manager with open dan mode 'r'
        with open(nama_file, mode="r", encoding="utf-8") as file:
            data_mentah = json.load(file)

        if not isinstance(data_mentah, list):
            raise ValueError("Isi file JSON harus berupa daftar (list) buku.")

        for item in data_mentah:
            buku = Buku.from_dict(item)
            daftar_buku.append(buku)

        return daftar_buku, ""
    except FileNotFoundError:
        nama_saja = os.path.basename(nama_file)
        return [], "File '" + nama_saja + "' tidak ditemukan. Memulai dengan data kosong."
    except json.JSONDecodeError:
        return [], "Format file JSON rusak atau tidak valid. Memulai dengan data kosong."
    except ValueError as error:
        return [], "Data di dalam file tidak sesuai: " + str(error) + " Memulai dengan data kosong."
