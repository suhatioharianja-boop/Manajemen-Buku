"""
Modul main.py
Titik masuk utama (entry point) untuk menjalankan aplikasi GUI PustakaKu.
"""

import tkinter as tk  # Library bawaan Python untuk membuat window utama antarmuka grafis

from ui import AplikasiPustakaKu  # Mengimpor class utama antarmuka aplikasi PustakaKu


def main():
    """Membuat jendela root tkinter dan menjalankan loop utama aplikasi."""
    root = tk.Tk()
    AplikasiPustakaKu(root)
    root.mainloop()


if __name__ == "__main__":
    main()
