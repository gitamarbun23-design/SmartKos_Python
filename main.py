"""Titik awal untuk menjalankan aplikasi SmartKos."""

import tkinter as tk
from ui import SmartKosUI


def main():
    """Membuat jendela utama dan menjalankan event loop Tkinter."""
    root = tk.Tk()
    SmartKosUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
