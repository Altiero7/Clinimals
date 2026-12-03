"""
models.py
Class untuk data klinik: Hewan (superclass), turunannya, dan Pasien.
Menerapkan OOP: class, object, constructor, inheritance, dan overriding.
"""
from datetime import datetime

BIAYA_DARURAT = 50000        # biaya tambahan kasus darurat (Rp)
TAMBAHAN_DURASI_DARURAT = 15  # tambahan waktu pemeriksaan kasus darurat (menit)


class Hewan:
    """Superclass: data dan perilaku umum semua hewan."""

    jenis = "Hewan"
    tarif_dasar = 50000
    durasi_dasar = 15

    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def hitung_tarif(self):
        return self.tarif_dasar

    def hitung_durasi(self):
        return self.durasi_dasar

    def info(self):
        return f"{self.nama} ({self.jenis}, {self.umur} thn)"


class Kucing(Hewan):
    jenis = "Kucing"
    tarif_dasar = 75000
    durasi_dasar = 20

    def hitung_tarif(self):
        # kucing senior (>= 10 tahun) butuh pemeriksaan tambahan
        tarif = super().hitung_tarif()
        if self.umur >= 10:
            tarif += 20000
        return tarif


class Anjing(Hewan):
    jenis = "Anjing"
    tarif_dasar = 100000
    durasi_dasar = 30

    def hitung_tarif(self):
        # anjing senior (>= 8 tahun) butuh pemeriksaan tambahan
        tarif = super().hitung_tarif()
        if self.umur >= 8:
            tarif += 25000
        return tarif


class Kelinci(Hewan):
    jenis = "Kelinci"
    tarif_dasar = 60000
    durasi_dasar = 20

    def hitung_durasi(self):
        # hewan kecil butuh penanganan ekstra hati-hati
        return super().hitung_durasi() + 5


class Burung(Hewan):
    jenis = "Burung"
    tarif_dasar = 50000
    durasi_dasar = 15


# Daftar jenis hewan yang tersedia (nama tampilan -> class)
HEWAN_TERSEDIA = {
    "Kucing": Kucing,
    "Anjing": Anjing,
    "Kelinci": Kelinci,
    "Burung": Burung,
}


class Pasien:
    """Satu kunjungan pasien: hewan, pemilik, keluhan, dan prioritas."""

    def __init__(self, nomor, hewan, pemilik, keluhan, darurat):
        self.nomor = nomor
        self.hewan = hewan
        self.pemilik = pemilik
        self.keluhan = keluhan
        self.darurat = darurat
        self.waktu_daftar = datetime.now()

    def prioritas(self):
        return "DARURAT" if self.darurat else "REGULER"

    def biaya(self):
        total = self.hewan.hitung_tarif()
        if self.darurat:
            total += BIAYA_DARURAT
        return total

    def durasi(self):
        menit = self.hewan.hitung_durasi()
        if self.darurat:
            menit += TAMBAHAN_DURASI_DARURAT
        return menit

    def jam_daftar(self):
        return self.waktu_daftar.strftime("%H:%M")
