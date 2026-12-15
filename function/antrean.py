"""
Modul Antrean Prioritas (Tahap 4 - Queue FIFO)
100% Native Python tanpa library eksternal.

Fitur:
- Q1: Class Queue (enqueue, dequeue, front, peek, is_empty, size, to_list),
      penampung tiga antrean prioritas ("Tinggi", "Sedang", "Rendah"),
      dan fungsi bantu prioritas_berikutnya().
- Q2: laporkan_masalah() untuk memasukkan laporan pengguna ke antrean prioritas.
- Q3 & Q4: catat_laporan_berikutnya() untuk memproses laporan berikutnya menjadi tiket,
           mencatat riwayat TAMBAH_ANTREAN, dan mengosongkan stack undo.
- Q5: lihat_antrean_laporan() untuk menampilkan seluruh antrean per prioritas.
"""

from collections import deque

from .add import kode_tiket_sudah_ada, validasi_jenis_masalah, validasi_prioritas
from .riwayat import catat_riwayat
from .tiket import tambah_tiket_inti
from .undo import kosongkan_undo


class Queue:
    """Struktur data Queue (FIFO) menggunakan collections.deque sebagai penyimpanan internal."""

    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        """Menambahkan item ke bagian belakang antrean."""
        self._data.append(item)

    def dequeue(self):
        """Menghapus dan mengembalikan item paling depan. Mengembalikan None jika kosong."""
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):
        """Mengembalikan item paling depan tanpa menghapusnya. Mengembalikan None jika kosong."""
        if self.is_empty():
            return None
        return self._data[0]

    def peek(self):
        """Alias untuk front()."""
        return self.front()

    def is_empty(self):
        """Mengembalikan True jika antrean kosong, False jika berisi."""
        return len(self._data) == 0

    def size(self):
        """Mengembalikan jumlah elemen di dalam antrean."""
        return len(self._data)

    def to_list(self):
        """Mengembalikan salinan isi antrean dari depan ke belakang untuk keperluan tampilan."""
        return list(self._data)


URUTAN_PRIORITAS = ("Tinggi", "Sedang", "Rendah")

# Penampung tiga antrean prioritas tetap yang dibuat sejak program dimulai
antrean_prioritas = {
    "Tinggi": Queue(),
    "Sedang": Queue(),
    "Rendah": Queue(),
}


def prioritas_berikutnya():
    """
    Mengembalikan kunci prioritas laporan berikutnya yang harus diproses
    dengan urutan pemeriksaan: Tinggi -> Sedang -> Rendah.
    Mengembalikan None jika ketiga antrean kosong.
    """
    for prioritas in URUTAN_PRIORITAS:
        if not antrean_prioritas[prioritas].is_empty():
            return prioritas
    return None


# Counter nomor laporan (naik hanya jika laporan berhasil masuk antrean)
_nomor_laporan_terakhir = 0


def laporkan_masalah():
    """
    Fitur Q2: Staf memasukkan laporan dari pengguna ke antrean sesuai prioritasnya.
    Tidak menanyakan kode tiket, tidak merekam undo, dan tidak mengosongkan stack undo.
    """
    global _nomor_laporan_terakhir

    print("\n--- FITUR Q2: LAPORKAN MASALAH (MASUK ANTREAN) ---")

    # 1. Input dan validasi nama_pelapor
    nama_pelapor = input("Masukkan Nama Pelapor: ").strip()
    if not nama_pelapor:
        print("Nama pelapor tidak boleh kosong.")
        return False

    # 2. Input dan validasi jenis_masalah (memakai fungsi validasi yang sama dengan F1)
    print("Pilihan Jenis Masalah: Hardware, Software, Jaringan, Lainnya")
    jenis_input = input("Masukkan Jenis Masalah: ").strip()
    jenis_masalah = validasi_jenis_masalah(jenis_input)
    if not jenis_masalah:
        print("Jenis masalah hanya boleh diisi Hardware, Software, Jaringan, atau Lainnya.")
        return False

    # 3. Input dan validasi deskripsi
    deskripsi = input("Masukkan Deskripsi Masalah: ").strip()
    if not deskripsi:
        print("Deskripsi tidak boleh kosong.")
        return False

    # 4. Input dan validasi prioritas (memakai fungsi validasi yang sama dengan F1)
    print("Pilihan Prioritas: Rendah, Sedang, Tinggi")
    prioritas_input = input("Masukkan Prioritas: ").strip()
    prioritas = validasi_prioritas(prioritas_input)
    if not prioritas:
        print("Prioritas hanya boleh diisi Rendah, Sedang, atau Tinggi.")
        return False

    # 5. Semua valid -> naikkan no_laporan dan masukkan ke antrean sesuai prioritas
    _nomor_laporan_terakhir += 1
    no_laporan = _nomor_laporan_terakhir

    laporan = {
        "no_laporan": no_laporan,
        "nama_pelapor": nama_pelapor,
        "jenis_masalah": jenis_masalah,
        "deskripsi": deskripsi,
        "prioritas": prioritas,
    }

    antrean_prioritas[prioritas].enqueue(laporan)
    posisi = antrean_prioritas[prioritas].size()

    print(
        f"\nLaporan dari {nama_pelapor} masuk antrean "
        f"(no. laporan {no_laporan}, prioritas {prioritas}, posisi {posisi} di antrean {prioritas})."
    )
    return True


def _minta_pilihan_proses():
    """Meminta pilihan y, t, atau n hingga valid."""
    while True:
        pilihan = input(
            "Pilihan (y = catat sebagai tiket, t = laporan dibatalkan, n = kembali): "
        ).strip().lower()
        if pilihan in ("y", "t", "n"):
            return pilihan
        print("Pilihan tidak valid. Masukkan y, t, atau n.")


def _minta_kode_tiket_baru(daftar_tiket):
    """Meminta dan memvalidasi kode tiket baru untuk Q3; mengembalikan None jika user mengetik 'batal'."""
    while True:
        kode_input = input("Masukkan Kode Tiket Baru (atau ketik 'batal' untuk kembali): ").strip()
        if kode_input.lower() == "batal":
            return None
        if not kode_input:
            print("[Error] Kode tiket tidak boleh kosong. Ketik 'batal' untuk kembali.")
            continue
        if kode_tiket_sudah_ada(daftar_tiket, kode_input):
            print(
                f"[Error] Kode tiket '{kode_input}' sudah ada dalam sistem. "
                "Kode tidak boleh duplikat. Ketik 'batal' untuk kembali."
            )
            continue
        return kode_input


def catat_laporan_berikutnya(daftar_tiket):
    """
    Fitur Q3 & Q4: Mengambil laporan berikutnya sesuai prioritas dan FIFO,
    mencatatnya sebagai tiket berstatus Menunggu (memakai tambah_tiket_inti),
    lalu mencatat riwayat TAMBAH_ANTREAN dan mengosongkan stack undo.
    """
    print("\n--- FITUR Q3: CATAT LAPORAN BERIKUTNYA MENJADI TIKET ---")

    prioritas = prioritas_berikutnya()
    if prioritas is None or antrean_prioritas[prioritas].is_empty():
        print("Tidak ada laporan dalam antrean.")
        return False

    antrean_aktif = antrean_prioritas[prioritas]
    laporan = antrean_aktif.front()

    print("\nLaporan berikutnya:")
    print(f"No. Laporan   : {laporan['no_laporan']}")
    print(f"Nama Pelapor  : {laporan['nama_pelapor']}")
    print(f"Jenis Masalah : {laporan['jenis_masalah']}")
    print(f"Prioritas     : {laporan['prioritas']}")
    print(f"Deskripsi     : {laporan['deskripsi']}")

    pilihan = _minta_pilihan_proses()

    if pilihan == "n":
        print(f"Proses dibatalkan. Laporan dari {laporan['nama_pelapor']} tetap menjadi yang berikutnya.")
        return False

    if pilihan == "t":
        laporan_dibatalkan = antrean_aktif.dequeue()
        print(f"Laporan dari {laporan_dibatalkan['nama_pelapor']} dikeluarkan dari antrean (dibatalkan).")
        return True

    # Pilihan y: validasi kode tiket dulu sebelum dequeue()
    kode_tiket = _minta_kode_tiket_baru(daftar_tiket)
    if kode_tiket is None:
        print(f"Proses dibatalkan. Laporan dari {laporan['nama_pelapor']} tetap menjadi yang berikutnya.")
        return False

    laporan_diambil = antrean_aktif.dequeue()
    tiket_baru = {
        "kode_tiket": kode_tiket,
        "nama_pelapor": laporan_diambil["nama_pelapor"],
        "jenis_masalah": laporan_diambil["jenis_masalah"],
        "deskripsi": laporan_diambil["deskripsi"],
        "prioritas": laporan_diambil["prioritas"],
        "status": "Menunggu",
        "tanggapan": "-",
    }
    tambah_tiket_inti(daftar_tiket, tiket_baru)

    print(
        f"\nLaporan dari {laporan_diambil['nama_pelapor']} dicatat sebagai tiket "
        f"{kode_tiket} berstatus Menunggu."
    )

    # Fitur Q4: catat riwayat TAMBAH_ANTREAN dan kosongkan stack undo
    catat_riwayat(
        "TAMBAH_ANTREAN",
        kode_tiket,
        laporan_diambil["nama_pelapor"],
        "-",
        f"{laporan_diambil['jenis_masalah']}; {laporan_diambil['prioritas']}",
    )
    kosongkan_undo()
    return True


def lihat_antrean_laporan():
    """
    Fitur Q5: Menampilkan seluruh antrean laporan per prioritas (Tinggi -> Rendah)
    dalam urutan FIFO tanpa mengubah isi atau urutan antrean.
    """
    print("\n--- FITUR Q5: LIHAT ANTREAN LAPORAN ---")

    if prioritas_berikutnya() is None:
        print("Belum ada laporan dalam antrean.")
        return

    w_pos, w_no, w_nama, w_jenis = 6, 11, 22, 18
    garis = "-" * (w_pos + w_no + w_nama + w_jenis + (3 * 3))

    for prioritas in URUTAN_PRIORITAS:
        antrean = antrean_prioritas[prioritas]
        if antrean.is_empty():
            continue

        daftar_laporan = antrean.to_list()
        print(f"\nAntrean prioritas {prioritas} ({len(daftar_laporan)} laporan)")
        print(garis)
        print(
            f"{'Posisi':<{w_pos}} | {'No. Laporan':<{w_no}} | "
            f"{'Nama Pelapor':<{w_nama}} | {'Jenis Masalah':<{w_jenis}}"
        )
        print(garis)

        for pos, lap in enumerate(daftar_laporan, start=1):
            nama = lap["nama_pelapor"]
            nama_fmt = (nama[:19] + "...") if len(nama) > w_nama else nama
            jenis = lap["jenis_masalah"]
            jenis_fmt = (jenis[:15] + "...") if len(jenis) > w_jenis else jenis
            print(
                f"{pos:<{w_pos}} | {lap['no_laporan']:<{w_no}} | "
                f"{nama_fmt:<{w_nama}} | {jenis_fmt:<{w_jenis}}"
            )
        print(garis)

    prio_berikutnya = prioritas_berikutnya()
    if prio_berikutnya is not None and not antrean_prioritas[prio_berikutnya].is_empty():
        laporan_berikutnya = antrean_prioritas[prio_berikutnya].front()
        print(
            f"\nBerikutnya: no. laporan {laporan_berikutnya['no_laporan']} "
            f"dari {laporan_berikutnya['nama_pelapor']} (prioritas {prio_berikutnya})."
        )