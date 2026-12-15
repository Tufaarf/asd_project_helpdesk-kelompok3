"""
Modul Undo / Pembatalan Aksi Terakhir (Tahap 3 - Stack LIFO)
100% Native Python tanpa library eksternal.

Fitur:
- U1: Class Stack (push, pop, peek, is_empty, size)
- U2: rekam_undo(aksi, kode_tiket, data_pulih, posisi=None)
- U3: undo_terakhir(daftar_tiket)
- U4: Integrasi pencatatan riwayat dengan aksi "UNDO"
- U5: lihat_aksi_terakhir()
"""

from .riwayat import catat_riwayat
from .tiket import ubah_status_tiket_inti, hapus_tiket_inti, sisipkan_tiket_inti


class Stack:
    """Struktur data Stack (LIFO) menggunakan list Python sebagai penyimpanan internal."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Menambahkan item ke puncak stack."""
        self._items.append(item)

    def pop(self):
        """Menghapus dan mengembalikan item teratas stack. Mengembalikan None jika kosong."""
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self):
        """Mengembalikan item teratas stack tanpa menghapusnya. Mengembalikan None jika kosong."""
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self):
        """Mengembalikan True jika stack kosong, False jika berisi."""
        return len(self._items) == 0

    def size(self):
        """Mengembalikan jumlah elemen yang tersimpan di dalam stack."""
        return len(self._items)

    def clear(self):
        """Mengosongkan seluruh isi stack menggunakan pop() berulang."""
        while not self.is_empty():
            self.pop()


# Instance tunggal stack undo di memori selama program berjalan
stack_undo = Stack()


def kosongkan_undo():
    """Mengosongkan stack undo tanpa mengganti instance stack_undo."""
    stack_undo.clear()


def rekam_undo(aksi, kode_tiket, data_pulih, posisi=None):
    """
    Fitur U2: Merekam aksi yang berhasil dilakukan ke dalam stack undo.

    Ketentuan data_pulih:
    - TAMBAH      : "-"
    - UBAH_STATUS : string status lama ("Menunggu" atau "Diproses")
    - HAPUS       : salinan dict tiket (tiket.copy()) beserta indeks posisi
    """
    if aksi == "HAPUS" and isinstance(data_pulih, dict):
        data_pulih = data_pulih.copy()

    entri = {
        "aksi": aksi,
        "kode_tiket": kode_tiket,
        "data_pulih": data_pulih,
    }
    if aksi == "HAPUS":
        entri["posisi"] = posisi

    stack_undo.push(entri)


def _cari_tiket_dan_indeks(daftar_tiket, kode_tiket):
    """Mencari tiket dan indeksnya pada daftar_tiket berdasarkan kode_tiket (case-insensitive)."""
    target = kode_tiket.strip().lower()
    for idx, tiket in enumerate(daftar_tiket):
        if tiket["kode_tiket"].strip().lower() == target:
            return idx, tiket
    return None, None


def undo_terakhir(daftar_tiket):
    """
    Fitur U3 & U4: Membatalkan 1 aksi terakhir (LIFO) pada daftar_tiket
    dan mencatat pembatalan ke riwayat dengan aksi "UNDO".
    """
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return False

    entri = stack_undo.pop()
    aksi = entri["aksi"]
    kode = entri["kode_tiket"]
    data_pulih = entri["data_pulih"]

    if aksi == "TAMBAH":
        idx, tiket_target = _cari_tiket_dan_indeks(daftar_tiket, kode)
        if tiket_target is None:
            print(f"[Error] Tiket {kode} tidak ditemukan di daftar aktif.")
            return False

        nama_pelapor = tiket_target["nama_pelapor"]
        kode_asli = tiket_target["kode_tiket"]
        ringkasan = f"{tiket_target['jenis_masalah']}; {tiket_target['prioritas']}"
        hapus_tiket_inti(daftar_tiket, idx)
        print(f"Undo berhasil: pencatatan tiket {kode_asli} dari {nama_pelapor} dibatalkan.")
        catat_riwayat("UNDO", kode_asli, nama_pelapor, ringkasan, "-", aksi_dibatalkan="TAMBAH")
        return True

    if aksi == "UBAH_STATUS":
        _, tiket_target = _cari_tiket_dan_indeks(daftar_tiket, kode)
        if tiket_target is None:
            print(f"[Error] Tiket {kode} tidak ditemukan di daftar aktif.")
            return False

        status_sekarang = tiket_target["status"]
        kode_asli = tiket_target["kode_tiket"]
        nama_pelapor = tiket_target["nama_pelapor"]
        ubah_status_tiket_inti(tiket_target, data_pulih)
        print(
            f"Undo berhasil: status tiket {kode_asli} dikembalikan "
            f"dari {status_sekarang} menjadi {data_pulih}."
        )
        catat_riwayat("UNDO", kode_asli, nama_pelapor, status_sekarang, data_pulih, aksi_dibatalkan="UBAH_STATUS")
        return True

    if aksi == "HAPUS":
        if not isinstance(data_pulih, dict):
            print(f"[Error] Data pemulihan untuk tiket {kode} tidak valid.")
            return False

        posisi = entri.get("posisi")
        tiket_pulih = sisipkan_tiket_inti(daftar_tiket, posisi, data_pulih)
        kode_asli = tiket_pulih["kode_tiket"]
        nama_pelapor = tiket_pulih["nama_pelapor"]
        ringkasan = f"{tiket_pulih['jenis_masalah']}; {tiket_pulih['prioritas']}"
        print(f"Undo berhasil: tiket {kode_asli} dari {nama_pelapor} dikembalikan ke sistem.")
        catat_riwayat("UNDO", kode_asli, nama_pelapor, "-", ringkasan, aksi_dibatalkan="HAPUS")
        return True

    print(f"[Error] Jenis aksi undo '{aksi}' tidak dikenali.")
    return False


def lihat_aksi_terakhir():
    """
    Fitur U5: Menampilkan jumlah aksi yang dapat dibatalkan dan detail aksi teratas
    menggunakan peek() tanpa mengubah isi stack.
    """
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    jumlah = stack_undo.size()
    teratas = stack_undo.peek()
    aksi = teratas["aksi"]
    kode = teratas["kode_tiket"]
    data_pulih = teratas["data_pulih"]

    print(f"Aksi yang bisa dibatalkan: {jumlah}")
    if aksi == "UBAH_STATUS":
        print(f"Aksi terakhir: UBAH_STATUS tiket {kode} (status lama: {data_pulih})")
    elif aksi == "TAMBAH":
        print(f"Aksi terakhir: TAMBAH tiket {kode}")
    elif aksi == "HAPUS":
        nama = data_pulih.get("nama_pelapor", "-") if isinstance(data_pulih, dict) else "-"
        posisi = teratas.get("posisi", "-")
        print(f"Aksi terakhir: HAPUS tiket {kode} (pelapor: {nama}, posisi: {posisi})")
    else:
        print(f"Aksi terakhir: {aksi} tiket {kode}")
