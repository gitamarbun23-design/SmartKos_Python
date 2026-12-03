# SmartKos Python

## Deskripsi
SmartKos adalah aplikasi desktop untuk membantu mahasiswa kos mencatat pemasukan dan pengeluaran, melihat riwayat transaksi, mencari serta mengurutkan data, dan mengetahui saldo.

## Teknologi
- Python 3
- Tkinter untuk antarmuka grafis
- JSON untuk penyimpanan permanen
- unittest untuk pengujian otomatis

## Fitur
1. Menambahkan pemasukan dan pengeluaran.
2. Menampilkan riwayat transaksi dalam tabel.
3. Menghapus transaksi terpilih.
4. Mencari kategori transaksi menggunakan Linear Search.
5. Mengurutkan transaksi berdasarkan nominal atau tanggal menggunakan Bubble Sort.
6. Menghitung total pemasukan, pengeluaran, dan saldo.
7. Menyimpan dan memuat transaksi melalui file JSON.

## Struktur Program
- `main.py`: titik awal aplikasi.
- `ui.py`: class `SmartKosUI` untuk antarmuka dan interaksi pengguna.
- `transaksi.py`: class `Transaksi`, fungsi `hitung_total(*transaksi)`, dan `format_rupiah(**kwargs)`.
- `searching.py`: algoritma Linear Search.
- `sorting.py`: algoritma Bubble Sort dengan penghentian lebih awal jika tidak ada pertukaran; lambda digunakan untuk memilih kolom pengurutan.
- `file_handler.py`: pembacaan dan penyimpanan JSON dengan `with open()`.
- `testing.py`: pengujian otomatis menggunakan `unittest`.
- `data_smartkos.json`: data transaksi.

## Konsep yang diterapkan
- OOP: class `Transaksi` dan `SmartKosUI`.
- Modularitas: pemisahan antarmuka, model transaksi, searching, sorting, penyimpanan, dan pengujian.
- `*args`: fungsi `hitung_total` menerima sejumlah objek transaksi.
- `**kwargs`: fungsi `format_rupiah` menerima opsi format, dan konstruktor UI menerima pengaturan jendela.
- Lambda: pemilihan nilai kolom pada algoritma Bubble Sort.
- Error handling: `try/except`, termasuk `FileNotFoundError` dan `ValueError`.
- Validasi: menggunakan `raise ValueError` untuk input yang tidak valid.

## Menjalankan Aplikasi
Dari folder proyek, jalankan:

```bash
python main.py
```

## Menjalankan Unit Test
Dari folder proyek, jalankan:

```bash
python -m unittest discover -s . -p "testing.py" -v
```

Pengujian mencakup objek transaksi, Linear Search, kondisi data tidak ditemukan, Bubble Sort ascending dan descending, pengurutan tanggal, fungsi agregasi, format nominal, serta baca/tulis JSON.
