"""Modul untuk menyimpan dan membaca data transaksi dalam format JSON."""

import json

from transaksi import Transaksi

NAMA_FILE = "data_smartkos.json"


def simpan_data(data_transaksi):
    """Menyimpan seluruh transaksi ke file JSON menggunakan with open."""
    try:
        data = [item.to_dict() for item in data_transaksi]

        with open(NAMA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        return True
    except (OSError, TypeError, ValueError) as error:
        raise RuntimeError(f"Gagal menyimpan data: {error}") from error


def baca_data():
    """Membaca transaksi; file yang belum ada dianggap sebagai data kosong."""
    try:
        # Mode r digunakan untuk membaca data permanen dari file JSON.
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Format data JSON harus berupa list.")

        return [Transaksi.dari_dict(item) for item in data]

    except FileNotFoundError:
        # Pertama kali aplikasi dijalankan, file mungkin belum dibuat.
        return []
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise RuntimeError(f"Gagal membaca data: {error}") from error
    except OSError as error:
        raise RuntimeError(f"File tidak dapat dibuka: {error}") from error
