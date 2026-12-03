"""Modul antarmuka grafis SmartKos menggunakan Tkinter."""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from transaksi import Transaksi, hitung_total, format_rupiah
from searching import cari_transaksi
from sorting import bubble_sort
from file_handler import baca_data, simpan_data


class SmartKosUI:
    def __init__(self, root, **kwargs):
        """Inisialisasi UI; **kwargs mengatur judul dan ukuran jendela."""
        self.root = root
        self.root.title(kwargs.get("judul", "SmartKos - Pengelolaan Cashflow Anak Kos"))
        self.root.geometry(kwargs.get("ukuran", "1050x680"))
        self.root.minsize(*kwargs.get("ukuran_minimum", (850, 550)))

        try:
            self.data_transaksi = baca_data()
        except RuntimeError as error:
            self.data_transaksi = []
            messagebox.showerror("Kesalahan Data", str(error))

        self.data_tampil = self.data_transaksi.copy()

        self.buat_tampilan()
        self.tampilkan_data()

    def buat_tampilan(self):
        self.root.configure(bg="#F2F5FA")

        judul = tk.Label(
            self.root,
            text="SMARTKOS",
            font=("Arial", 24, "bold"),
            bg="#F2F5FA",
            fg="#244A73"
        )
        judul.pack(pady=(15, 0))

        subjudul = tk.Label(
            self.root,
            text="Aplikasi Pengelolaan Cashflow Anak Kos",
            font=("Arial", 11),
            bg="#F2F5FA",
            fg="#555555"
        )
        subjudul.pack(pady=(0, 15))

        # FORM TRANSAKSI
        form = ttk.LabelFrame(
            self.root,
            text="Form Transaksi",
            padding=12
        )
        form.pack(fill="x", padx=20, pady=5)

        ttk.Label(form, text="Tanggal (YYYY-MM-DD)").grid(
            row=0, column=0, sticky="w", padx=5, pady=5
        )
        self.tanggal = ttk.Entry(form, width=22)
        self.tanggal.grid(row=0, column=1, padx=5, pady=5)
        self.tanggal.insert(0, date.today().isoformat())

        ttk.Label(form, text="Jenis Transaksi").grid(
            row=0, column=2, sticky="w", padx=5, pady=5
        )
        self.jenis = ttk.Combobox(
            form,
            values=["Pemasukan", "Pengeluaran"],
            state="readonly",
            width=19
        )
        self.jenis.grid(row=0, column=3, padx=5, pady=5)
        self.jenis.set("Pemasukan")

        ttk.Label(form, text="Kategori").grid(
            row=1, column=0, sticky="w", padx=5, pady=5
        )
        self.kategori = ttk.Entry(form, width=22)
        self.kategori.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form, text="Nominal (Rp)").grid(
            row=1, column=2, sticky="w", padx=5, pady=5
        )
        self.nominal = ttk.Entry(form, width=22)
        self.nominal.grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(form, text="Keterangan").grid(
            row=2, column=0, sticky="w", padx=5, pady=5
        )
        self.keterangan = ttk.Entry(form, width=55)
        self.keterangan.grid(
            row=2, column=1, columnspan=3,
            sticky="ew", padx=5, pady=5
        )

        ttk.Button(
            form,
            text="Tambah Transaksi",
            command=self.tambah_transaksi
        ).grid(row=3, column=0, columnspan=4, pady=10)

        # PENCARIAN DAN SORTING
        kontrol = ttk.LabelFrame(
            self.root,
            text="Pencarian dan Pengurutan",
            padding=10
        )
        kontrol.pack(fill="x", padx=20, pady=8)

        ttk.Label(kontrol, text="Cari transaksi:").pack(
            side="left", padx=5
        )

        self.kata_kunci = ttk.Entry(kontrol, width=23)
        self.kata_kunci.pack(side="left", padx=5)

        ttk.Button(
            kontrol,
            text="Cari",
            command=lambda: self.cari()
        ).pack(side="left", padx=3)

        ttk.Button(
            kontrol,
            text="Reset",
            command=self.reset_tampilan
        ).pack(side="left", padx=3)

        ttk.Label(kontrol, text="Urutkan:").pack(
            side="left", padx=(15, 5)
        )

        self.pilihan_sort = ttk.Combobox(
            kontrol,
            values=["Nominal", "Tanggal"],
            state="readonly",
            width=12
        )
        self.pilihan_sort.pack(side="left", padx=5)
        self.pilihan_sort.set("Nominal")

        self.urutan = ttk.Combobox(
            kontrol,
            values=["Terkecil ke Terbesar",
                    "Terbesar ke Terkecil"],
            state="readonly",
            width=23
        )
        self.urutan.pack(side="left", padx=5)
        self.urutan.set("Terkecil ke Terbesar")

        ttk.Button(
            kontrol,
            text="Urutkan",
            command=self.urutkan
        ).pack(side="left", padx=5)

        # TABEL TRANSAKSI
        tabel_frame = ttk.LabelFrame(
            self.root,
            text="Daftar Transaksi",
            padding=10
        )
        tabel_frame.pack(
            fill="both", expand=True,
            padx=20, pady=5
        )

        kolom = (
            "tanggal",
            "jenis",
            "kategori",
            "nominal",
            "keterangan"
        )

        self.tabel = ttk.Treeview(
            tabel_frame,
            columns=kolom,
            show="headings",
            height=10
        )

        judul_kolom = {
            "tanggal": "Tanggal",
            "jenis": "Jenis",
            "kategori": "Kategori",
            "nominal": "Nominal",
            "keterangan": "Keterangan"
        }

        for nama in kolom:
            self.tabel.heading(nama, text=judul_kolom[nama])
            self.tabel.column(nama, width=150, anchor="center")

        scrollbar = ttk.Scrollbar(
            tabel_frame,
            orient="vertical",
            command=self.tabel.yview
        )
        self.tabel.configure(yscrollcommand=scrollbar.set)

        self.tabel.pack(
            side="left", fill="both", expand=True
        )
        scrollbar.pack(side="right", fill="y")

        # BAGIAN SALDO
        bagian_bawah = ttk.Frame(self.root, padding=10)
        bagian_bawah.pack(fill="x", padx=20)

        self.label_saldo = ttk.Label(
            bagian_bawah,
            text="Pemasukan: Rp0 | Pengeluaran: Rp0 | Saldo: Rp0",
            font=("Arial", 11, "bold")
        )
        self.label_saldo.pack(side="left")

        ttk.Button(
            bagian_bawah,
            text="Hapus Transaksi Terpilih",
            command=self.hapus_transaksi
        ).pack(side="right")

    def tambah_transaksi(self):
        tanggal = self.tanggal.get().strip()
        jenis = self.jenis.get()
        kategori = self.kategori.get().strip()
        nominal = self.nominal.get().strip()
        keterangan = self.keterangan.get().strip()

        try:
            date.fromisoformat(tanggal)

            if jenis not in ["Pemasukan", "Pengeluaran"]:
                raise ValueError("Pilih jenis transaksi.")

            if not kategori:
                raise ValueError("Kategori tidak boleh kosong.")

            if not nominal:
                raise ValueError("Nominal harus diisi.")

            nominal = float(nominal)

            if nominal <= 0:
                raise ValueError("Nominal harus lebih dari nol.")

            transaksi = Transaksi(
                tanggal, jenis, kategori, nominal, keterangan
            )

            self.data_transaksi.append(transaksi)
            self.simpan()
            self.reset_form()
            self.reset_tampilan()

            messagebox.showinfo(
                "Berhasil",
                "Transaksi berhasil ditambahkan."
            )

        except ValueError as error:
            messagebox.showwarning("Input Tidak Valid", str(error))

    def reset_form(self):
        self.tanggal.delete(0, tk.END)
        self.tanggal.insert(0, date.today().isoformat())
        self.jenis.set("Pemasukan")
        self.kategori.delete(0, tk.END)
        self.nominal.delete(0, tk.END)
        self.keterangan.delete(0, tk.END)

    def simpan(self):
        try:
            simpan_data(self.data_transaksi)
        except RuntimeError as error:
            messagebox.showerror("Gagal Menyimpan", str(error))
            raise

    def tampilkan_data(self):
        for item in self.tabel.get_children():
            self.tabel.delete(item)

        # *args dipakai oleh hitung_total untuk menerima daftar transaksi.
        pemasukan = hitung_total("Pemasukan", *self.data_transaksi)
        pengeluaran = hitung_total("Pengeluaran", *self.data_transaksi)

        for nomor, item in enumerate(self.data_tampil):
            self.tabel.insert(
                "",
                "end",
                iid=str(nomor),
                values=(
                    item.get_tanggal(),
                    item.get_jenis(),
                    item.get_kategori(),
                    f"Rp{item.get_nominal():,.0f}",
                    item.get_keterangan()
                )
            )

        saldo = pemasukan - pengeluaran

        self.label_saldo.config(
            text=(
                f"Pemasukan: {format_rupiah(pemasukan)} | "
                f"Pengeluaran: {format_rupiah(pengeluaran)} | "
                f"Saldo: {format_rupiah(saldo)}"
            )
        )

    def cari(self):
        kata = self.kata_kunci.get().strip()

        if not kata:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan kata yang ingin dicari."
            )
            return

        self.data_tampil = cari_transaksi(
            self.data_transaksi, kata
        )
        self.tampilkan_data()

        if not self.data_tampil:
            messagebox.showinfo(
                "Hasil Pencarian",
                "Transaksi tidak ditemukan."
            )

    def reset_tampilan(self):
        self.kata_kunci.delete(0, tk.END)
        self.data_tampil = self.data_transaksi.copy()
        self.tampilkan_data()

    def urutkan(self):
        pilihan = self.pilihan_sort.get().lower()
        ascending = (
            self.urutan.get() == "Terkecil ke Terbesar"
        )

        try:
            self.data_tampil = bubble_sort(
                self.data_tampil,
                berdasarkan=pilihan,
                ascending=ascending
            )
            self.tampilkan_data()

        except ValueError as error:
            messagebox.showerror("Kesalahan", str(error))

    def hapus_transaksi(self):
        pilihan = self.tabel.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih transaksi yang ingin dihapus."
            )
            return

        nomor = int(pilihan[0])
        transaksi = self.data_tampil[nomor]

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus transaksi ini?"
        )

        if konfirmasi:
            self.data_transaksi.remove(transaksi)
            self.simpan()
            self.reset_tampilan()
            messagebox.showinfo(
                "Berhasil",
                "Transaksi berhasil dihapus."
            )
