"""
Modul ui.py
Berisi class AplikasiPustakaKu yang membangun antarmuka grafis (GUI)
menggunakan tkinter untuk mengelola data buku.
"""

import os
import tkinter as tk
from tkinter import ttk, messagebox

from models import Buku
from services import ManajerBuku
from storage import muat_data, simpan_data
from validasi import validasi_buku


class AplikasiPustakaKu:
    def __init__(self, root, nama_file=None):
        """Menyiapkan jendela utama, memuat data dari file JSON, dan membangun tampilan UI."""
        self.root = root
        self.root.title("PustakaKu - Aplikasi Manajemen Data Buku")
        self.root.geometry("950x640")
        self.root.minsize(820, 540)

        if nama_file is None:
            folder_kerja = os.path.dirname(os.path.abspath(__file__))
            self.nama_file = os.path.join(folder_kerja, "data_buku.json")
        else:
            self.nama_file = nama_file

        # Memuat data awal dari file JSON
        daftar_awal, pesan_error = muat_data(self.nama_file)
        if pesan_error:
            messagebox.showwarning("Peringatan Memuat Data", pesan_error)

        self.manajer = ManajerBuku(daftar_awal)
        self.data_tampil = list(self.manajer.daftar_buku)

        self.buat_tampilan()
        self.segarkan_tabel(self.data_tampil)

    def buat_tampilan(self):
        # 1. Bagian Judul Aplikasi
        frame_judul = tk.Frame(self.root, pady=10)
        frame_judul.pack(fill="x", padx=15)

        label_judul = tk.Label(
            frame_judul,
            text="PustakaKu - Manajemen Data Buku",
            font=("Arial", 16, "bold"),
        )
        label_judul.pack()

        # 2. Bagian Form Input Tambah Buku
        frame_form = tk.LabelFrame(self.root, text="Tambah Buku Baru", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=5)

        tk.Label(frame_form, text="Judul").grid(row=0, column=0, sticky="w", padx=5, pady=3)
        self.entry_judul = tk.Entry(frame_form, width=30)
        self.entry_judul.grid(row=0, column=1, sticky="w", padx=5, pady=3)

        tk.Label(frame_form, text="Penulis").grid(row=0, column=2, sticky="w", padx=5, pady=3)
        self.entry_penulis = tk.Entry(frame_form, width=25)
        self.entry_penulis.grid(row=0, column=3, sticky="w", padx=5, pady=3)

        tk.Label(frame_form, text="Kategori").grid(row=1, column=0, sticky="w", padx=5, pady=3)
        self.entry_kategori = tk.Entry(frame_form, width=15)
        self.entry_kategori.grid(row=1, column=1, sticky="w", padx=5, pady=3)

        tk.Label(frame_form, text="Tahun").grid(row=1, column=2, sticky="w", padx=5, pady=3)
        self.entry_tahun = tk.Entry(frame_form, width=12)
        self.entry_tahun.grid(row=1, column=3, sticky="w", padx=5, pady=3)

        tk.Label(frame_form, text="Harga (Rp)").grid(row=1, column=4, sticky="w", padx=5, pady=3)
        self.entry_harga = tk.Entry(frame_form, width=15)
        self.entry_harga.grid(row=1, column=5, sticky="w", padx=5, pady=3)

        tk.Label(frame_form, text="Stok").grid(row=2, column=0, sticky="w", padx=5, pady=3)
        self.entry_stok = tk.Entry(frame_form, width=15)
        self.entry_stok.grid(row=2, column=1, sticky="w", padx=5, pady=3)

        tombol_tambah = tk.Button(
            frame_form,
            text="Tambah Buku",
            width=16,
            command=self.tambah_buku,
        )
        tombol_tambah.grid(row=2, column=3, sticky="w", padx=5, pady=6)

        # 3. Bagian Pencarian dan Pengurutan
        frame_kontrol = tk.LabelFrame(self.root, text="Pencarian & Pengurutan", padx=10, pady=8)
        frame_kontrol.pack(fill="x", padx=15, pady=5)

        tk.Label(frame_kontrol, text="Cari (Judul/Penulis/Kategori):").grid(
            row=0, column=0, sticky="w", padx=5, pady=3
        )
        self.entry_cari = tk.Entry(frame_kontrol, width=26)
        self.entry_cari.grid(row=0, column=1, sticky="w", padx=5, pady=3)

        tombol_cari = tk.Button(frame_kontrol, text="Cari", width=10, command=self.cari_buku)
        tombol_cari.grid(row=0, column=2, padx=4, pady=3)

        tombol_reset = tk.Button(frame_kontrol, text="Reset", width=10, command=self.reset_pencarian)
        tombol_reset.grid(row=0, column=3, padx=4, pady=3)

        tk.Label(frame_kontrol, text="Urutkan berdasarkan:").grid(
            row=0, column=4, sticky="w", padx=(18, 5), pady=3
        )
        self.combo_kolom = ttk.Combobox(
            frame_kontrol,
            values=["id", "judul", "tahun", "harga", "stok"],
            state="readonly",
            width=10,
        )
        self.combo_kolom.set("judul")
        self.combo_kolom.grid(row=0, column=5, padx=4, pady=3)

        self.var_turun = tk.BooleanVar(value=False)
        radio_naik = tk.Radiobutton(
            frame_kontrol, text="Naik", variable=self.var_turun, value=False
        )
        radio_naik.grid(row=0, column=6, padx=2, pady=3)

        radio_turun = tk.Radiobutton(
            frame_kontrol, text="Turun", variable=self.var_turun, value=True
        )
        radio_turun.grid(row=0, column=7, padx=2, pady=3)

        tombol_urut = tk.Button(frame_kontrol, text="Urutkan", width=10, command=self.urutkan_buku)
        tombol_urut.grid(row=0, column=8, padx=5, pady=3)

        # 4. Bagian Tabel Data Buku (Treeview + Scrollbar)
        frame_tabel = tk.Frame(self.root)
        frame_tabel.pack(fill="both", expand=True, padx=15, pady=5)

        kolom_tabel = ("id", "judul", "penulis", "kategori", "tahun", "harga", "stok")
        self.tabel = ttk.Treeview(frame_tabel, columns=kolom_tabel, show="headings")

        self.tabel.heading("id", text="ID")
        self.tabel.heading("judul", text="Judul")
        self.tabel.heading("penulis", text="Penulis")
        self.tabel.heading("kategori", text="Kategori")
        self.tabel.heading("tahun", text="Tahun")
        self.tabel.heading("harga", text="Harga (Rp)")
        self.tabel.heading("stok", text="Stok")

        self.tabel.column("id", width=70, anchor="center")
        self.tabel.column("judul", width=250, anchor="w")
        self.tabel.column("penulis", width=170, anchor="w")
        self.tabel.column("kategori", width=130, anchor="w")
        self.tabel.column("tahun", width=70, anchor="center")
        self.tabel.column("harga", width=100, anchor="e")
        self.tabel.column("stok", width=70, anchor="center")

        scrollbar_vertikal = ttk.Scrollbar(
            frame_tabel, orient="vertical", command=self.tabel.yview
        )
        self.tabel.configure(yscrollcommand=scrollbar_vertikal.set)

        self.tabel.pack(side="left", fill="both", expand=True)
        scrollbar_vertikal.pack(side="right", fill="y")

        # 5. Bagian Bawah (Tombol Hapus dan Label Status)
        frame_bawah = tk.Frame(self.root, pady=8)
        frame_bawah.pack(fill="x", padx=15)

        tombol_hapus = tk.Button(
            frame_bawah,
            text="Hapus Buku Terpilih",
            width=20,
            command=self.hapus_buku,
        )
        tombol_hapus.pack(side="left")

        self.label_status = tk.Label(frame_bawah, text="Menampilkan 0 buku", anchor="e")
        self.label_status.pack(side="right")

    def segarkan_tabel(self, daftar_buku):
        """Mengisi ulang baris tabel Treeview dan memperbarui label status."""
        for item in self.tabel.get_children():
            self.tabel.delete(item)

        for buku in daftar_buku:
            self.tabel.insert(
                "",
                "end",
                values=(
                    buku.id,
                    buku.judul,
                    buku.penulis,
                    buku.kategori,
                    buku.tahun,
                    buku.harga,
                    buku.stok,
                ),
            )

        total_stok = self.manajer.hitung_total_stok(*daftar_buku) if daftar_buku else 0
        self.label_status.config(
            text="Menampilkan " + str(len(daftar_buku)) + " buku | Total stok: " + str(total_stok)
        )

    def bersihkan_form(self):
        """Mengosongkan semua kotak input pada form tambah buku."""
        self.entry_judul.delete(0, "end")
        self.entry_penulis.delete(0, "end")
        self.entry_kategori.delete(0, "end")
        self.entry_tahun.delete(0, "end")
        self.entry_harga.delete(0, "end")
        self.entry_stok.delete(0, "end")

    def tambah_buku(self):
        """Memvalidasi input form, menambahkan buku baru, lalu menyimpannya ke JSON."""
        try:
            data_valid = validasi_buku(
                self.manajer.id_buku_berikutnya(),
                self.entry_judul.get(),
                self.entry_penulis.get(),
                self.entry_kategori.get(),
                self.entry_tahun.get(),
                self.entry_harga.get(),
                self.entry_stok.get(),
                self.manajer.daftar_buku,
            )
        except ValueError as error:
            messagebox.showerror("Validasi Gagal", str(error))
            return

        buku_baru = Buku(
            id_buku=data_valid["id"],
            judul=data_valid["judul"],
            penulis=data_valid["penulis"],
            kategori=data_valid["kategori"],
            tahun=data_valid["tahun"],
            harga=data_valid["harga"],
            stok=data_valid["stok"],
        )

        self.manajer.tambah(buku_baru)
        berhasil, pesan_error = simpan_data(self.manajer.daftar_buku, self.nama_file)
        if not berhasil:
            messagebox.showerror("Gagal Menyimpan", pesan_error)
            return

        self.bersihkan_form()
        self.entry_cari.delete(0, "end")
        self.data_tampil = list(self.manajer.daftar_buku)
        self.segarkan_tabel(self.data_tampil)
        messagebox.showinfo("Berhasil", "Buku '" + buku_baru.judul + "' berhasil ditambahkan.")

    def cari_buku(self):
        """Mencari buku menggunakan linear_search dan menampilkan hasilnya di tabel."""
        kata_kunci = self.entry_cari.get()
        self.data_tampil = self.manajer.linear_search(kata_kunci)
        self.segarkan_tabel(self.data_tampil)

    def reset_pencarian(self):
        """Menghapus kata kunci pencarian dan menampilkan semua buku kembali."""
        self.entry_cari.delete(0, "end")
        self.data_tampil = list(self.manajer.daftar_buku)
        self.segarkan_tabel(self.data_tampil)

    def urutkan_buku(self):
        """Mengurutkan buku memakai bubble_sort dengan keyword argument."""
        kolom_dipilih = self.combo_kolom.get()
        urutan_turun = self.var_turun.get()

        # Memanggil method menggunakan keyword argument
        self.manajer.bubble_sort(kolom=kolom_dipilih, turun=urutan_turun)

        kata_kunci = self.entry_cari.get().strip()
        if kata_kunci:
            self.data_tampil = self.manajer.linear_search(kata_kunci)
        else:
            self.data_tampil = list(self.manajer.daftar_buku)

        self.segarkan_tabel(self.data_tampil)

    def hapus_buku(self):
        """Menghapus buku yang dipilih pada tabel setelah konfirmasi pengguna."""
        item_terpilih = self.tabel.selection()
        if not item_terpilih:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih buku di tabel yang ingin dihapus.")
            return

        nilai_baris = self.tabel.item(item_terpilih[0], "values")
        id_buku = str(nilai_baris[0])
        judul_buku = str(nilai_baris[1])

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus",
            "Apakah Anda yakin ingin menghapus buku '" + judul_buku + "' (ID: " + id_buku + ")?",
        )
        if not konfirmasi:
            return

        terhapus = self.manajer.hapus(id_buku)
        if not terhapus:
            messagebox.showerror("Gagal", "Buku tidak ditemukan di daftar.")
            return

        berhasil, pesan_error = simpan_data(self.manajer.daftar_buku, self.nama_file)
        if not berhasil:
            messagebox.showerror("Gagal Menyimpan", pesan_error)
            return

        kata_kunci = self.entry_cari.get().strip()
        if kata_kunci:
            self.data_tampil = self.manajer.linear_search(kata_kunci)
        else:
            self.data_tampil = list(self.manajer.daftar_buku)

        self.segarkan_tabel(self.data_tampil)
        messagebox.showinfo("Berhasil", "Buku '" + judul_buku + "' telah dihapus.")
