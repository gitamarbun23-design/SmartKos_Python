"""Modul pengurutan transaksi menggunakan algoritma Bubble Sort."""


def bubble_sort(data_transaksi, berdasarkan="nominal", ascending=True):
    """Mengurutkan transaksi berdasarkan nominal atau tanggal.

    Data asli tidak diubah karena proses dilakukan pada salinan list.
    """
    hasil = data_transaksi.copy()

    # Lambda memilih nilai yang dibandingkan sesuai kolom.
    pengambil_nilai = {
        "nominal": lambda item: item.get_nominal(),
        "tanggal": lambda item: item.get_tanggal()
    }

    if berdasarkan not in pengambil_nilai:
        raise ValueError("Pilihan pengurutan tidak tersedia.")

    ambil_nilai = pengambil_nilai[berdasarkan]
    jumlah = len(hasil)

    # Bubble Sort dengan penghentian lebih awal jika tidak ada pertukaran.
    for i in range(jumlah - 1):
        ada_pertukaran = False

        for j in range(jumlah - i - 1):
            nilai1 = ambil_nilai(hasil[j])
            nilai2 = ambil_nilai(hasil[j + 1])

            kondisi = nilai1 > nilai2 if ascending else nilai1 < nilai2

            if kondisi:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                ada_pertukaran = True

        if not ada_pertukaran:
            break

    return hasil
