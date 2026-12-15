"""
Fitur 1: Tambah Tiket Baru (Native Python)
Deskripsi: Staf / Pengguna dapat mencatat tiket laporan masalah baru ke dalam sistem.
"""

from .riwayat import catat_riwayat
from .tiket import tambah_tiket_inti
from .undo import rekam_undo

JENIS_MASALAH_VALID = {
    "hardware": "Hardware",
    "software": "Software",
    "jaringan": "Jaringan",
    "lainnya": "Lainnya"
}

PRIORITAS_VALID = {
    "rendah": "Rendah",
    "sedang": "Sedang",
    "tinggi": "Tinggi"
}


def validasi_jenis_masalah(nilai):
    """Memvalidasi jenis masalah (case-insensitive) dan mengembalikan format baku atau None."""
    kunci = str(nilai).strip().lower()
    return JENIS_MASALAH_VALID.get(kunci)


def validasi_prioritas(nilai):
    """Memvalidasi prioritas (case-insensitive) dan mengembalikan format baku atau None."""
    kunci = str(nilai).strip().lower()
    return PRIORITAS_VALID.get(kunci)


def kode_tiket_sudah_ada(daftar_tiket, kode_tiket):
    """Mengembalikan True jika kode_tiket sudah ada di daftar_tiket (case-insensitive)."""
    target = str(kode_tiket).strip().lower()
    return any(tiket["kode_tiket"].strip().lower() == target for tiket in daftar_tiket)


def tambah_tiket(daftar_tiket, nama_pelapor_default=None):
    """
    Menambahkan tiket baru ke dalam daftar_tiket (Array of Struct / List of Dict).
    Mendukung pengisian otomatis nama_pelapor jika dipanggil dari portal User.
    Menggunakan 100% native Python tanpa library eksternal.
    """
    print("\n--- FITUR: TAMBAH TIKET BARU ---")

    # 1. Input dan Validasi: kode_tiket
    kode_input = input("Masukkan Kode Tiket (misal: TKT001): ").strip()
    if not kode_input:
        print("[Error] Kode tiket tidak boleh kosong.")
        return False

    # Validasi duplikasi kode tiket (case-insensitive)
    if kode_tiket_sudah_ada(daftar_tiket, kode_input):
        print(f"[Error] Kode tiket '{kode_input}' sudah ada dalam sistem. Kode tidak boleh duplikat.")
        return False

    # 2. Input dan Validasi: nama_pelapor
    if nama_pelapor_default:
        nama_input = nama_pelapor_default.strip()
        print(f"Nama Pelapor  : {nama_input}")
    else:
        nama_input = input("Masukkan Nama Pelapor: ").strip()
        if not nama_input:
            print("[Error] Nama pelapor tidak boleh kosong.")
            return False

    # 3. Input dan Validasi: jenis_masalah
    print("Pilihan Jenis Masalah: Hardware, Software, Jaringan, Lainnya")
    jenis_input = input("Masukkan Jenis Masalah: ").strip()
    jenis_masalah = validasi_jenis_masalah(jenis_input)
    if not jenis_masalah:
        print("[Error] Jenis masalah tidak valid! Hanya boleh: Hardware, Software, Jaringan, Lainnya.")
        return False

    # 4. Input dan Validasi: deskripsi
    deskripsi_input = input("Masukkan Deskripsi Masalah: ").strip()
    if not deskripsi_input:
        print("[Error] Deskripsi tidak boleh kosong.")
        return False

    # 5. Input dan Validasi: prioritas
    print("Pilihan Prioritas: Rendah, Sedang, Tinggi")
    prioritas_input = input("Masukkan Prioritas: ").strip()
    prioritas = validasi_prioritas(prioritas_input)
    if not prioritas:
        print("[Error] Prioritas tidak valid! Hanya boleh: Rendah, Sedang, Tinggi.")
        return False

    # 6. Status otomatis "Menunggu"
    status = "Menunggu"

    # Menyimpan tiket sebagai Dictionary (Struct)
    # Mempertahankan 6 atribut wajib + atribut opsional tanggapan untuk alur admin
    tiket_baru = {
        "kode_tiket": kode_input,
        "nama_pelapor": nama_input,
        "jenis_masalah": jenis_masalah,
        "deskripsi": deskripsi_input,
        "prioritas": prioritas,
        "status": status,
        "tanggapan": "-"
    }

    # Menambahkan ke list tiket (Array of Struct) melalui fungsi inti
    tambah_tiket_inti(daftar_tiket, tiket_baru)

    # Output konfirmasi sukses
    print(f"\nTiket {kode_input} dari {nama_input} berhasil dicatat.")
    catat_riwayat("TAMBAH", kode_input, nama_input, "-", f"{jenis_masalah}; {prioritas}")
    rekam_undo("TAMBAH", kode_input, "-")
    return True
