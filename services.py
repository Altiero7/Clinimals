"""
services.py
Logika inti klinik: pendaftaran, triase (penentuan prioritas), pemanggilan,
pembatalan, riwayat, dan statistik. Tidak ada kode tampilan di file ini.
"""
from models import HEWAN_TERSEDIA, Pasien
from structures import Queue, Stack

# Keluhan yang umum, ditampilkan sebagai pilihan di GUI
KELUHAN_UMUM = [
    "Vaksinasi",
    "Kontrol rutin",
    "Nafsu makan menurun",
    "Muntah atau diare",
    "Gatal atau kutu",
    "Luka ringan",
    "Pendarahan hebat",
    "Sulit bernapas",
    "Keracunan",
    "Patah tulang",
    "Kejang",
    "Tertabrak kendaraan",
]

# Kata kunci keluhan yang otomatis dianggap darurat
KATA_DARURAT = ["pendarahan hebat", "sulit bernapas", "keracunan",
                "patah", "kejang", "tertabrak", "tidak sadar", "pingsan"]


# ---------- Fungsi pendukung ----------

def format_rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def format_menit(menit):
    jam, sisa = divmod(menit, 60)
    if jam == 0:
        return f"{sisa} menit"
    return f"{jam} jam {sisa} menit" if sisa else f"{jam} jam"


def tentukan_darurat(keluhan, tandai_manual):
    """Triase: darurat jika ditandai manual atau keluhan memuat kata kunci darurat."""
    if tandai_manual:
        return True
    teks = keluhan.lower()
    for kata in KATA_DARURAT:
        if kata in teks:
            return True
    return False


# ---------- Class layanan klinik ----------

class KlinikService:
    def __init__(self):
        self.antrian_darurat = Queue()
        self.antrian_reguler = Queue()
        self.riwayat = Stack()
        self.sedang_diperiksa = None
        self.hitung_darurat = 0
        self.hitung_reguler = 0

    # ----- Pendaftaran -----
    def daftar(self, nama_hewan, jenis, umur_teks, pemilik, keluhan, darurat_manual=False):
        nama_hewan = nama_hewan.strip()
        pemilik = pemilik.strip()
        keluhan = keluhan.strip()

        if nama_hewan == "" or pemilik == "" or keluhan == "":
            raise ValueError("Nama hewan, pemilik, dan keluhan wajib diisi.")
        if jenis not in HEWAN_TERSEDIA:
            raise ValueError("Pilih jenis hewan terlebih dahulu.")
        try:
            umur = int(umur_teks)
        except ValueError:
            raise ValueError("Umur harus berupa angka.")
        if umur < 0 or umur > 40:
            raise ValueError("Umur harus antara 0 sampai 40 tahun.")

        hewan = HEWAN_TERSEDIA[jenis](nama_hewan, umur)
        darurat = tentukan_darurat(keluhan, darurat_manual)

        if darurat:
            self.hitung_darurat += 1
            nomor = f"D{self.hitung_darurat:03d}"
        else:
            self.hitung_reguler += 1
            nomor = f"R{self.hitung_reguler:03d}"

        pasien = Pasien(nomor, hewan, pemilik, keluhan, darurat)
        if darurat:
            self.antrian_darurat.enqueue(pasien)
        else:
            self.antrian_reguler.enqueue(pasien)
        return pasien

    # ----- Pemanggilan dan pemeriksaan -----
    def panggil_berikutnya(self):
        if self.sedang_diperiksa is not None:
            raise ValueError("Selesaikan pemeriksaan pasien saat ini terlebih dahulu.")
        # kasus darurat selalu didahulukan
        if not self.antrian_darurat.is_empty():
            self.sedang_diperiksa = self.antrian_darurat.dequeue()
        elif not self.antrian_reguler.is_empty():
            self.sedang_diperiksa = self.antrian_reguler.dequeue()
        else:
            raise ValueError("Antrian kosong, tidak ada pasien yang dapat dipanggil.")
        return self.sedang_diperiksa

    def selesaikan_pemeriksaan(self):
        if self.sedang_diperiksa is None:
            raise ValueError("Belum ada pasien yang sedang diperiksa.")
        pasien = self.sedang_diperiksa
        self.riwayat.push(pasien)
        self.sedang_diperiksa = None
        return pasien

    def kembalikan_pasien_terakhir(self):
        """Undo: ambil pasien terakhir dari stack riwayat, kembali ke pemeriksaan."""
        if self.sedang_diperiksa is not None:
            raise ValueError("Selesaikan pemeriksaan pasien saat ini terlebih dahulu.")
        if self.riwayat.is_empty():
            raise ValueError("Riwayat kosong, tidak ada yang dapat dikembalikan.")
        self.sedang_diperiksa = self.riwayat.pop()
        return self.sedang_diperiksa

    # ----- Pembatalan -----
    def batalkan(self, nomor):
        """
        Membatalkan pasien tertentu hanya dengan operasi dequeue dan enqueue:
        semua elemen diambil satu per satu, yang dibatalkan tidak dimasukkan lagi.
        Urutan pasien lain tetap terjaga.
        """
        antrian = self.antrian_darurat if nomor.startswith("D") else self.antrian_reguler
        ditemukan = None
        for _ in range(antrian.size()):
            pasien = antrian.dequeue()
            if pasien.nomor == nomor and ditemukan is None:
                ditemukan = pasien
            else:
                antrian.enqueue(pasien)
        if ditemukan is None:
            raise ValueError("Nomor antrian tidak ditemukan.")
        return ditemukan

    # ----- Data untuk ditampilkan -----
    def daftar_antrian(self):
        """Urutan panggilan: semua darurat dulu, lalu reguler, lengkap dengan estimasi tunggu."""
        urutan = self.antrian_darurat.to_list() + self.antrian_reguler.to_list()
        hasil = []
        tunggu = 0
        for pasien in urutan:
            hasil.append((pasien, tunggu))
            tunggu += pasien.durasi()
        return hasil

    def jumlah_antrian(self):
        return self.antrian_darurat.size() + self.antrian_reguler.size()

    def total_pendapatan(self):
        total = 0
        for pasien in self.riwayat.to_list():
            total += pasien.biaya()
        return total

    def isi_data_contoh(self):
        contoh = [
            ("Mimi", "Kucing", "3", "Rina", "Vaksinasi", False),
            ("Bruno", "Anjing", "9", "Dedi", "Kontrol rutin", False),
            ("Bella", "Anjing", "2", "Sari", "Keracunan", False),
            ("Thumper", "Kelinci", "1", "Andi", "Nafsu makan menurun", False),
            ("Kiko", "Burung", "2", "Budi", "Luka ringan", True),
        ]
        for data in contoh:
            self.daftar(*data)
