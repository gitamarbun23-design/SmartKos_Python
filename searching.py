"""Modul pencarian transaksi menggunakan algoritma Linear Search."""


def cari_transaksi(data_transaksi, kata_kunci):
    """Mencari kata kunci pada kategori transaksi secara satu per satu."""
    hasil = []
    kata_kunci = kata_kunci.strip().casefold()

    # Linear Search memeriksa setiap transaksi sampai seluruh data selesai.
    for transaksi in data_transaksi:
        kategori = transaksi.get_kategori().casefold()
        if kata_kunci in kategori:
            hasil.append(transaksi)

    return hasil
