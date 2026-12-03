"""Unit test untuk objek transaksi, searching, sorting, dan fungsi bantu."""

import os
import tempfile
import unittest
from unittest.mock import patch

from transaksi import Transaksi, hitung_total, format_rupiah
from searching import cari_transaksi
from sorting import bubble_sort
import file_handler


class TestSmartKos(unittest.TestCase):
    """Kumpulan pengujian fungsi inti SmartKos tanpa membuka UI."""

    def setUp(self):
        self.data = [
            Transaksi("2026-12-01", "Pemasukan", "Uang Bulanan", 3000000, "Uang orang tua"),
            Transaksi("2026-12-02", "Pengeluaran", "Makan", 50000, "Makan siang"),
            Transaksi("2026-12-03", "Pengeluaran", "Transportasi", 25000, "Ongkos")
        ]

    def test_data_transaksi(self):
        self.assertEqual(self.data[0].get_kategori(), "Uang Bulanan")
        self.assertEqual(self.data[0].to_dict()["nominal"], 3000000)

    def test_linear_search(self):
        hasil = cari_transaksi(self.data, "Makan")
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0].get_kategori(), "Makan")

    def test_search_tidak_ditemukan(self):
        self.assertEqual(cari_transaksi(self.data, "Belanja"), [])

    def test_bubble_sort_ascending(self):
        hasil = bubble_sort(self.data, berdasarkan="nominal", ascending=True)
        self.assertEqual([item.get_nominal() for item in hasil], [25000, 50000, 3000000])

    def test_bubble_sort_descending(self):
        hasil = bubble_sort(self.data, berdasarkan="nominal", ascending=False)
        self.assertEqual([item.get_nominal() for item in hasil], [3000000, 50000, 25000])

    def test_sorting_tanggal(self):
        hasil = bubble_sort(self.data, berdasarkan="tanggal")
        self.assertEqual([item.get_tanggal() for item in hasil],
                         ["2026-12-01", "2026-12-02", "2026-12-03"])

    def test_hitung_total_args(self):
        self.assertEqual(hitung_total("Pengeluaran", *self.data), 75000)

    def test_format_rupiah_kwargs(self):
        self.assertEqual(format_rupiah(12500, prefix="IDR ", desimal=2), "IDR 12,500.00")

    def test_simpan_dan_baca_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "uji.json")
            with patch.object(file_handler, "NAMA_FILE", path):
                file_handler.simpan_data(self.data)
                hasil = file_handler.baca_data()
            self.assertEqual(len(hasil), 3)
            self.assertEqual(hasil[1].get_kategori(), "Makan")

    def test_baca_file_tidak_ada(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "belum_ada.json")
            with patch.object(file_handler, "NAMA_FILE", path):
                self.assertEqual(file_handler.baca_data(), [])


if __name__ == "__main__":
    unittest.main()
