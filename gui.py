"""
gui.py
Seluruh tampilan Clinimals memakai Tkinter. Logika dipanggil dari services.py.
"""
import tkinter as tk
from tkinter import ttk, messagebox

from models import HEWAN_TERSEDIA
from services import KlinikService, KELUHAN_UMUM, format_rupiah, format_menit

# Palet warna
TEAL = "#0f766e"
TEAL_GELAP = "#115e59"
LATAR = "#f1f5f9"
PUTIH = "#ffffff"
MERAH_MUDA = "#fee2e2"
MERAH = "#b91c1c"
TEKS = "#0f172a"
ABU = "#64748b"


class ClinimalsApp:
    def __init__(self, root):
        self.root = root
        self.service = KlinikService()

        root.title("Clinimals - Sistem Antrian Klinik Hewan")
        root.geometry("1200x740")
        root.minsize(1050, 660)
        root.configure(bg=LATAR)

        self._atur_gaya()
        self._buat_header()
        self._buat_isi()
        self._buat_status_bar()
        self.refresh()

    # ==================== Tampilan ====================

    def _atur_gaya(self):
        gaya = ttk.Style()
        gaya.theme_use("clam")
        gaya.configure("TFrame", background=LATAR)
        gaya.configure("Card.TFrame", background=PUTIH)
        gaya.configure("TLabel", background=PUTIH, foreground=TEKS, font=("Segoe UI", 10))
        gaya.configure("Judul.TLabel", font=("Segoe UI", 11, "bold"), foreground=TEAL)
        gaya.configure("TCheckbutton", background=PUTIH, font=("Segoe UI", 10))
        gaya.configure("TButton", font=("Segoe UI", 10, "bold"), padding=7)
        gaya.configure("Aksi.TButton", background=TEAL, foreground="white")
        gaya.map("Aksi.TButton", background=[("active", TEAL_GELAP), ("disabled", "#cbd5e1")])
        gaya.configure("Bahaya.TButton", background=MERAH, foreground="white")
        gaya.map("Bahaya.TButton", background=[("active", "#991b1b"), ("disabled", "#cbd5e1")])
        gaya.configure("Treeview", rowheight=26, font=("Segoe UI", 10), background=PUTIH, fieldbackground=PUTIH)
        gaya.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background=TEAL, foreground="white")
        gaya.map("Treeview.Heading", background=[("active", TEAL_GELAP)])

    def _buat_header(self):
        header = tk.Frame(self.root, bg=TEAL)
        header.pack(fill="x")

        kiri = tk.Frame(header, bg=TEAL)
        kiri.pack(side="left", padx=20, pady=12)
        tk.Label(kiri, text="🐾 Clinimals", bg=TEAL, fg="white", font=("Segoe UI", 22, "bold")).pack(anchor="w")
        tk.Label(kiri, text="Sistem Antrian Klinik Hewan dengan Prioritas Kasus Darurat",
                 bg=TEAL, fg="#ccfbf1", font=("Segoe UI", 10)).pack(anchor="w")

        kanan = tk.Frame(header, bg=TEAL)
        kanan.pack(side="right", padx=20)
        self.var_darurat = tk.StringVar()
        self.var_reguler = tk.StringVar()
        self.var_selesai = tk.StringVar()
        self.var_pendapatan = tk.StringVar()
        for judul, var in [("Darurat", self.var_darurat), ("Reguler", self.var_reguler),
                           ("Selesai", self.var_selesai), ("Pendapatan", self.var_pendapatan)]:
            kotak = tk.Frame(kanan, bg=TEAL_GELAP, padx=14, pady=6)
            kotak.pack(side="left", padx=5)
            tk.Label(kotak, text=judul, bg=TEAL_GELAP, fg="#99f6e4", font=("Segoe UI", 9)).pack()
            tk.Label(kotak, textvariable=var, bg=TEAL_GELAP, fg="white", font=("Segoe UI", 14, "bold")).pack()

    def _buat_isi(self):
        isi = ttk.Frame(self.root)
        isi.pack(fill="both", expand=True, padx=14, pady=12)
        isi.columnconfigure(1, weight=1)
        isi.rowconfigure(0, weight=1)

        self._buat_form(isi)

        kanan = ttk.Frame(isi)
        kanan.grid(row=0, column=1, sticky="nsew", padx=(12, 0))
        kanan.columnconfigure(0, weight=1)
        kanan.rowconfigure(2, weight=3)
        kanan.rowconfigure(4, weight=2)

        self._buat_panel_periksa(kanan)
        self._buat_tabel_antrian(kanan)
        self._buat_tabel_riwayat(kanan)

    def _buat_form(self, induk):
        form = ttk.Frame(induk, style="Card.TFrame", padding=16)
        form.grid(row=0, column=0, sticky="ns")
        ttk.Label(form, text="Pendaftaran Pasien", style="Judul.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 10))

        self.var_nama = tk.StringVar()
        self.var_jenis = tk.StringVar()
        self.var_umur = tk.StringVar(value="1")
        self.var_pemilik = tk.StringVar()
        self.var_keluhan = tk.StringVar()
        self.var_manual = tk.BooleanVar(value=False)

        ttk.Label(form, text="Nama hewan").grid(row=1, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.var_nama, width=30).grid(row=2, column=0, sticky="ew", pady=(2, 8))

        ttk.Label(form, text="Jenis hewan").grid(row=3, column=0, sticky="w")
        ttk.Combobox(form, textvariable=self.var_jenis, values=list(HEWAN_TERSEDIA.keys()),
                     state="readonly").grid(row=4, column=0, sticky="ew", pady=(2, 8))

        ttk.Label(form, text="Umur (tahun)").grid(row=5, column=0, sticky="w")
        ttk.Spinbox(form, from_=0, to=40, textvariable=self.var_umur, width=8).grid(row=6, column=0, sticky="w", pady=(2, 8))

        ttk.Label(form, text="Nama pemilik").grid(row=7, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.var_pemilik).grid(row=8, column=0, sticky="ew", pady=(2, 8))

        ttk.Label(form, text="Keluhan (pilih atau ketik)").grid(row=9, column=0, sticky="w")
        ttk.Combobox(form, textvariable=self.var_keluhan, values=KELUHAN_UMUM).grid(row=10, column=0, sticky="ew", pady=(2, 8))

        ttk.Checkbutton(form, text="Tandai sebagai kasus darurat", variable=self.var_manual).grid(row=11, column=0, sticky="w", pady=(0, 4))
        tk.Label(form, text="Keluhan berbahaya (mis. keracunan, sulit bernapas)\notomatis dikenali sebagai darurat.",
                 bg=PUTIH, fg=ABU, font=("Segoe UI", 9), justify="left").grid(row=12, column=0, sticky="w", pady=(0, 12))

        ttk.Button(form, text="Daftarkan Pasien", style="Aksi.TButton", command=self.aksi_daftar).grid(row=13, column=0, sticky="ew")
        ttk.Button(form, text="Isi Data Contoh", command=self.aksi_data_contoh).grid(row=14, column=0, sticky="ew", pady=(8, 0))

    def _buat_panel_periksa(self, induk):
        panel = ttk.Frame(induk, style="Card.TFrame", padding=12)
        panel.grid(row=0, column=0, sticky="ew")
        panel.columnconfigure(0, weight=1)
        ttk.Label(panel, text="Sedang Diperiksa", style="Judul.TLabel").grid(row=0, column=0, sticky="w")
        self.var_sedang = tk.StringVar()
        tk.Label(panel, textvariable=self.var_sedang, bg=PUTIH, fg=TEKS, font=("Segoe UI", 12),
                 justify="left", anchor="w").grid(row=1, column=0, sticky="w", pady=(4, 8))

        tombol = ttk.Frame(panel, style="Card.TFrame")
        tombol.grid(row=2, column=0, sticky="w")
        self.btn_panggil = ttk.Button(tombol, text="Panggil Berikutnya", style="Aksi.TButton", command=self.aksi_panggil)
        self.btn_selesai = ttk.Button(tombol, text="Selesaikan Pemeriksaan", style="Aksi.TButton", command=self.aksi_selesai)
        self.btn_batal = ttk.Button(tombol, text="Batalkan Terpilih", style="Bahaya.TButton", command=self.aksi_batal)
        self.btn_undo = ttk.Button(tombol, text="Kembalikan Pasien Terakhir", command=self.aksi_undo)
        for kolom, b in enumerate([self.btn_panggil, self.btn_selesai, self.btn_batal, self.btn_undo]):
            b.grid(row=0, column=kolom, padx=(0, 8))

    def _buat_tabel_antrian(self, induk):
        ttk.Label(induk, text="Daftar Antrian (urutan panggilan)", style="Judul.TLabel",
                  background=LATAR).grid(row=1, column=0, sticky="w", pady=(12, 4))
        kolom = ("nomor", "hewan", "jenis", "pemilik", "keluhan", "prioritas", "tunggu")
        self.tabel_antrian = ttk.Treeview(induk, columns=kolom, show="headings", selectmode="browse")
        judul = {"nomor": ("No. Antrian", 90), "hewan": ("Hewan", 110), "jenis": ("Jenis", 80),
                 "pemilik": ("Pemilik", 110), "keluhan": ("Keluhan", 190), "prioritas": ("Prioritas", 90),
                 "tunggu": ("Estimasi Tunggu", 120)}
        for k in kolom:
            self.tabel_antrian.heading(k, text=judul[k][0])
            self.tabel_antrian.column(k, width=judul[k][1], anchor="w")
        self.tabel_antrian.tag_configure("darurat", background=MERAH_MUDA, foreground=MERAH)
        self.tabel_antrian.grid(row=2, column=0, sticky="nsew")

    def _buat_tabel_riwayat(self, induk):
        ttk.Label(induk, text="Riwayat Pemeriksaan (terbaru di atas)", style="Judul.TLabel",
                  background=LATAR).grid(row=3, column=0, sticky="w", pady=(12, 4))
        kolom = ("nomor", "hewan", "jenis", "keluhan", "prioritas", "biaya")
        self.tabel_riwayat = ttk.Treeview(induk, columns=kolom, show="headings", selectmode="none")
        judul = {"nomor": ("No. Antrian", 90), "hewan": ("Hewan", 120), "jenis": ("Jenis", 80),
                 "keluhan": ("Keluhan", 200), "prioritas": ("Prioritas", 90), "biaya": ("Biaya", 110)}
        for k in kolom:
            self.tabel_riwayat.heading(k, text=judul[k][0])
            self.tabel_riwayat.column(k, width=judul[k][1], anchor="w")
        self.tabel_riwayat.tag_configure("darurat", foreground=MERAH)
        self.tabel_riwayat.grid(row=4, column=0, sticky="nsew")

    def _buat_status_bar(self):
        self.var_status = tk.StringVar(value="Siap digunakan.")
        tk.Label(self.root, textvariable=self.var_status, bg=TEAL_GELAP, fg="white",
                 anchor="w", padx=14, pady=5, font=("Segoe UI", 10)).pack(fill="x", side="bottom")

    # ==================== Aksi tombol ====================

    def aksi_daftar(self):
        try:
            pasien = self.service.daftar(
                self.var_nama.get(), self.var_jenis.get(), self.var_umur.get(),
                self.var_pemilik.get(), self.var_keluhan.get(), self.var_manual.get())
        except ValueError as e:
            messagebox.showwarning("Data belum lengkap", str(e))
            return
        self.var_nama.set("")
        self.var_pemilik.set("")
        self.var_keluhan.set("")
        self.var_manual.set(False)
        self.var_status.set(f"{pasien.hewan.nama} terdaftar dengan nomor {pasien.nomor} ({pasien.prioritas()}).")
        self.refresh()

    def aksi_data_contoh(self):
        self.service.isi_data_contoh()
        self.var_status.set("Data contoh ditambahkan.")
        self.refresh()

    def aksi_panggil(self):
        try:
            pasien = self.service.panggil_berikutnya()
        except ValueError as e:
            messagebox.showinfo("Tidak dapat memanggil", str(e))
            return
        self.var_status.set(f"Memanggil {pasien.nomor}: {pasien.hewan.nama} milik {pasien.pemilik}.")
        self.refresh()

    def aksi_selesai(self):
        try:
            pasien = self.service.selesaikan_pemeriksaan()
        except ValueError as e:
            messagebox.showinfo("Tidak dapat menyelesaikan", str(e))
            return
        self.var_status.set(f"Pemeriksaan {pasien.nomor} selesai. Biaya {format_rupiah(pasien.biaya())}.")
        self.refresh()

    def aksi_batal(self):
        terpilih = self.tabel_antrian.selection()
        if not terpilih:
            messagebox.showinfo("Pilih pasien", "Pilih pasien di tabel antrian terlebih dahulu.")
            return
        nomor = self.tabel_antrian.item(terpilih[0])["values"][0]
        if not messagebox.askyesno("Konfirmasi", f"Batalkan antrian {nomor}?"):
            return
        try:
            pasien = self.service.batalkan(str(nomor))
        except ValueError as e:
            messagebox.showwarning("Gagal", str(e))
            return
        self.var_status.set(f"Antrian {pasien.nomor} ({pasien.hewan.nama}) dibatalkan.")
        self.refresh()

    def aksi_undo(self):
        try:
            pasien = self.service.kembalikan_pasien_terakhir()
        except ValueError as e:
            messagebox.showinfo("Tidak dapat mengembalikan", str(e))
            return
        self.var_status.set(f"{pasien.nomor} dikembalikan ke pemeriksaan.")
        self.refresh()

    # ==================== Penyegaran tampilan ====================

    def refresh(self):
        s = self.service

        # tabel antrian
        for baris in self.tabel_antrian.get_children():
            self.tabel_antrian.delete(baris)
        for pasien, tunggu in s.daftar_antrian():
            tag = ("darurat",) if pasien.darurat else ()
            self.tabel_antrian.insert("", "end", tags=tag, values=(
                pasien.nomor, pasien.hewan.nama, pasien.hewan.jenis, pasien.pemilik,
                pasien.keluhan, pasien.prioritas(), format_menit(tunggu)))

        # tabel riwayat (stack: terbaru di atas)
        for baris in self.tabel_riwayat.get_children():
            self.tabel_riwayat.delete(baris)
        for pasien in s.riwayat.to_list():
            tag = ("darurat",) if pasien.darurat else ()
            self.tabel_riwayat.insert("", "end", tags=tag, values=(
                pasien.nomor, pasien.hewan.nama, pasien.hewan.jenis, pasien.keluhan,
                pasien.prioritas(), format_rupiah(pasien.biaya())))

        # panel sedang diperiksa
        p = s.sedang_diperiksa
        if p is None:
            self.var_sedang.set("Belum ada pasien yang sedang diperiksa.")
        else:
            self.var_sedang.set(f"{p.nomor}  |  {p.hewan.info()}  |  Pemilik: {p.pemilik}\n"
                                f"Keluhan: {p.keluhan}  |  {p.prioritas()}  |  "
                                f"Estimasi {format_menit(p.durasi())}  |  Biaya {format_rupiah(p.biaya())}")

        # statistik header
        self.var_darurat.set(str(s.antrian_darurat.size()))
        self.var_reguler.set(str(s.antrian_reguler.size()))
        self.var_selesai.set(str(s.riwayat.size()))
        self.var_pendapatan.set(format_rupiah(s.total_pendapatan()))

        # aktif/nonaktif tombol sesuai kondisi
        ada_antrian = s.jumlah_antrian() > 0
        sedang = p is not None
        self.btn_panggil.state(["!disabled"] if (ada_antrian and not sedang) else ["disabled"])
        self.btn_selesai.state(["!disabled"] if sedang else ["disabled"])
        self.btn_batal.state(["!disabled"] if ada_antrian else ["disabled"])
        self.btn_undo.state(["!disabled"] if (not s.riwayat.is_empty() and not sedang) else ["disabled"])
