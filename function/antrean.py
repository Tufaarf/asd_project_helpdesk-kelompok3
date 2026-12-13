"""
Modul Antrean Prioritas (Tahap 4 - Queue FIFO)
100% Native Python tanpa library eksternal.

Fitur:
- Q1: Class Queue (enqueue, dequeue, front, peek, is_empty, size, to_list),
      penampung tiga antrean prioritas ("Tinggi", "Sedang", "Rendah"),
      dan fungsi bantu prioritas_berikutnya().
- Q2: laporkan_masalah() untuk memasukkan laporan pengguna ke antrean prioritas.
"""

from collections import deque

from .add import validasi_jenis_masalah, validasi_prioritas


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