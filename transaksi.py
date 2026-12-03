"""Modul untuk membuat dan mengelola objek transaksi SmartKos."""


class Transaksi:
    """Mewakili satu transaksi pemasukan atau pengeluaran."""

    def __init__(self, tanggal, jenis, kategori, nominal, keterangan):
        self.__tanggal = tanggal
        self.__jenis = jenis
        self.__kategori = kategori
        self.__nominal = float(nominal)
        self.__keterangan = keterangan

    def get_tanggal(self):
        """Mengembalikan tanggal transaksi."""
        return self.__tanggal

    def get_jenis(self):
        """Mengembalikan jenis transaksi."""
        return self.__jenis

    def get_kategori(self):
        """Mengembalikan kategori transaksi."""
        return self.__kategori

    def get_nominal(self):
        """Mengembalikan nominal transaksi."""
        return self.__nominal

    def get_keterangan(self):
        """Mengembalikan keterangan transaksi."""
        return self.__keterangan

    def to_dict(self):
        """Mengubah objek transaksi menjadi dictionary untuk JSON."""
        return {
            "tanggal": self.__tanggal,
            "jenis": self.__jenis,
            "kategori": self.__kategori,
            "nominal": self.__nominal,
            "keterangan": self.__keterangan
        }

    @staticmethod
    def dari_dict(data):
        """Membuat objek Transaksi dari dictionary hasil pembacaan JSON."""
        return Transaksi(
            data["tanggal"],
            data["jenis"],
            data["kategori"],
            data["nominal"],
            data["keterangan"]
        )


def hitung_total(jenis, *transaksi):
    """Menjumlahkan nominal transaksi sesuai jenis; memakai *args."""
    return sum(
        item.get_nominal()
        for item in transaksi
        if item.get_jenis().casefold() == jenis.casefold()
    )


def format_rupiah(nominal, **kwargs):
    """Memformat nominal; **kwargs menerima prefix dan jumlah desimal opsional."""
    prefix = kwargs.get("prefix", "Rp")
    desimal = kwargs.get("desimal", 0)
    return f"{prefix}{nominal:,.{desimal}f}"
