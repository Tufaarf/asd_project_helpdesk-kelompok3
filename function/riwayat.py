"""
Modul Riwayat Penanganan Tiket (Tahap 2 & Integrasi U4 - Doubly Linked List)
Fitur R1: Catat Riwayat Otomatis (permanen, append-only)
Fitur R2: Tampilkan Seluruh Riwayat (terlama ke terbaru + ringkasan per aksi termasuk UNDO)
Fitur R3: Tampilkan Riwayat Satu Tiket (filter berdasarkan kode tiket)
Fitur R4: Tampilkan N Catatan Terbaru (traversal mundur via tail -> prev, N divalidasi)
Tambahan: Tampilkan Riwayat Terbalik dan Filter berdasarkan Jenis Aksi
"""

from datetime import datetime


class Node:
    """Node untuk Doubly Linked List."""

    def __init__(self, data):
        self.data = data  # Menyimpan 1 dictionary catatan riwayat
        self.prev = None  # Pointer ke node sebelumnya
        self.next = None  # Pointer ke node berikutnya


class LinkedListRiwayat:
    """Doubly Linked List permanen (hanya bertambah di akhir)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.nomor_terakhir = 0  # Counter otomatis untuk no_urut unik

    def buat_nomor_urut(self):
        """Menghasilkan no_urut naik otomatis mulai dari 1."""
        self.nomor_terakhir += 1
        return self.nomor_terakhir

    def insert_akhir(self, data):
        """Menambahkan node baru di ujung paling belakang tanpa mengubah node lama."""
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            return

        node_baru.prev = self.tail
        self.tail.next = node_baru
        self.tail = node_baru

    def _format_aksi(self, catatan):
        """Mengembalikan label aksi lengkap; untuk UNDO menyertakan aksi yang dibatalkan."""
        aksi = catatan["aksi"]
        aksi_dibatalkan = catatan.get("aksi_dibatalkan", "-")
        if aksi == "UNDO" and aksi_dibatalkan != "-":
            return f"UNDO ({aksi_dibatalkan})"
        return aksi

    def _cetak_tabel(self, daftar_catatan, judul, pesan_kosong="Belum ada riwayat."):
        """Menampilkan tabel riwayat dan ringkasan per aksi dari koleksi catatan."""
        print(f"\n--- {judul} ---")

        if not daftar_catatan:
            print(pesan_kosong)
            return

        # Lebar kolom tabel agar rapi (w_aksi=18 cukup untuk 'UNDO (UBAH_STATUS)')
        w_no, w_waktu, w_aksi, w_kode, w_nama, w_lama, w_baru = 4, 19, 18, 9, 18, 20, 20
        garis = "-" * (w_no + w_waktu + w_aksi + w_kode + w_nama + w_lama + w_baru + (6 * 3))

        print(garis)
        print(
            f"{'No':<{w_no}} | {'Waktu':<{w_waktu}} | {'Aksi':<{w_aksi}} | "
            f"{'Kode':<{w_kode}} | {'Nama Pelapor':<{w_nama}} | "
            f"{'Nilai Lama':<{w_lama}} | {'Nilai Baru':<{w_baru}}"
        )
        print(garis)

        jml_tambah = 0
        jml_tambah_antrean = 0
        jml_ubah = 0
        jml_hapus = 0
        jml_undo = 0
        total = 0

        for d in daftar_catatan:
            aksi = d["aksi"]
            if aksi == "TAMBAH":
                jml_tambah += 1
            elif aksi == "TAMBAH_ANTREAN":
                jml_tambah_antrean += 1
            elif aksi == "UBAH_STATUS":
                jml_ubah += 1
            elif aksi == "HAPUS":
                jml_hapus += 1
            elif aksi == "UNDO":
                jml_undo += 1
            total += 1

            aksi_fmt = self._format_aksi(d)
            nama_fmt = (d["nama_pelapor"][:15] + "...") if len(d["nama_pelapor"]) > w_nama else d["nama_pelapor"]
            lama_fmt = (d["nilai_lama"][:17] + "...") if len(d["nilai_lama"]) > w_lama else d["nilai_lama"]
            baru_fmt = (d["nilai_baru"][:17] + "...") if len(d["nilai_baru"]) > w_baru else d["nilai_baru"]

            print(
                f"{d['no_urut']:<{w_no}} | {d['waktu']:<{w_waktu}} | {aksi_fmt:<{w_aksi}} | "
                f"{d['kode_tiket']:<{w_kode}} | {nama_fmt:<{w_nama}} | "
                f"{lama_fmt:<{w_lama}} | {baru_fmt:<{w_baru}}"
            )

        print(garis)
        print(
            f"Ringkasan: TAMBAH {jml_tambah} | TAMBAH_ANTREAN {jml_tambah_antrean} | "
            f"UBAH_STATUS {jml_ubah} | HAPUS {jml_hapus} | UNDO {jml_undo} | Total {total}"
        )

    def tampilkan_semua(self):
        """Fitur R2: Traversal dari head ke tail (terlama ke terbaru)."""
        hasil = []
        sekarang = self.head
        while sekarang is not None:
            hasil.append(sekarang.data)
            sekarang = sekarang.next
        self._cetak_tabel(hasil, "RIWAYAT PENANGANAN TIKET (TERLAMA -> TERBARU)")

    def tampilkan_terbalik(self):
        """Fitur R3: Traversal dari tail ke head (terbaru ke terlama)."""
        hasil = []
        sekarang = self.tail
        while sekarang is not None:
            hasil.append(sekarang.data)
            sekarang = sekarang.prev
        self._cetak_tabel(hasil, "RIWAYAT PENANGANAN TIKET (TERBARU -> TERLAMA)")

    def ambil_terbaru(self, n):
        """Fitur R4: Mengambil n catatan terbaru, mulai dari tail lalu mundur lewat prev.
        Hanya berjalan n langkah (O(n)), tidak menelusuri seluruh list dari head."""
        hasil = []
        sekarang = self.tail
        while sekarang is not None and len(hasil) < n:
            hasil.append(sekarang.data)
            sekarang = sekarang.prev
        return hasil

    def filter_catatan(self, jenis_aksi=None, kode_tiket=None):
        """Fitur R4: Menyaring catatan berdasarkan jenis aksi dan/atau kode tiket."""
        hasil = []
        sekarang = self.head
        target_aksi = jenis_aksi.strip().upper() if jenis_aksi else None
        target_kode = kode_tiket.strip().lower() if kode_tiket else None

        while sekarang is not None:
            d = sekarang.data
            cocok_aksi = True
            cocok_kode = True

            if target_aksi is not None:
                aksi_node = d["aksi"].strip().upper()
                aksi_lengkap = self._format_aksi(d).upper()
                cocok_aksi = (aksi_node == target_aksi) or (aksi_lengkap == target_aksi)

            if target_kode is not None:
                cocok_kode = d["kode_tiket"].strip().lower() == target_kode

            if cocok_aksi and cocok_kode:
                hasil.append(d)
            sekarang = sekarang.next

        return hasil


# Instance tunggal di memori selama program berjalan
daftar_riwayat = LinkedListRiwayat()


def catat_riwayat(aksi, kode, nama, nilai_lama, nilai_baru, aksi_dibatalkan="-"):
    """
    Fitur R1: Satu pintu pencatatan riwayat otomatis.
    Dipanggil dari F1, F4, F6 (aksi_dibatalkan="-") serta U4 saat aksi == "UNDO".
    """
    catatan = {
        "no_urut": daftar_riwayat.buat_nomor_urut(),
        "aksi": aksi,
        "aksi_dibatalkan": aksi_dibatalkan,
        "kode_tiket": kode,
        "nama_pelapor": nama,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    daftar_riwayat.insert_akhir(catatan)
    print("Riwayat tercatat.")


def tampilkan_riwayat():
    """Fitur R2: Menampilkan seluruh catatan riwayat dari terlama ke terbaru."""
    daftar_riwayat.tampilkan_semua()


def tampilkan_riwayat_terbalik():
    """Fitur R3: Menampilkan seluruh catatan riwayat dari terbaru ke terlama."""
    daftar_riwayat.tampilkan_terbalik()


def filter_riwayat(jenis_aksi=None, kode_tiket=None):
    """Fitur R4: Menampilkan catatan riwayat hasil filter berdasarkan aksi/kode tiket."""
    hasil = daftar_riwayat.filter_catatan(jenis_aksi=jenis_aksi, kode_tiket=kode_tiket)
    kriteria = []
    if jenis_aksi:
        kriteria.append(f"Aksi={jenis_aksi.upper()}")
    if kode_tiket:
        kriteria.append(f"Kode={kode_tiket.upper()}")
    label = ", ".join(kriteria) if kriteria else "Semua"
    daftar_riwayat._cetak_tabel(
        hasil,
        f"FILTER RIWAYAT PENANGANAN TIKET ({label})",
        pesan_kosong="Tidak ada catatan riwayat yang sesuai filter."
    )


def tampilkan_riwayat_terbaru(n_input):
    """Fitur R4: Menampilkan N catatan terbaru (terbaru -> terlama) dengan validasi input N."""
    teks = str(n_input).strip()
    if not teks:
        print("[Error] Jumlah catatan (N) tidak boleh kosong.")
        return False
    if not teks.isdigit():
        print("[Error] N harus berupa bilangan bulat positif (tanpa huruf, tanda minus, atau desimal).")
        return False
    n = int(teks)
    if n < 1:
        print("[Error] N harus lebih besar dari 0.")
        return False

    total = daftar_riwayat.nomor_terakhir
    if n > total:
        print(f"[Info] N={n} melebihi jumlah riwayat ({total}). Ditampilkan semua catatan.")
    hasil = daftar_riwayat.ambil_terbaru(n)
    daftar_riwayat._cetak_tabel(hasil, f"{len(hasil)} CATATAN RIWAYAT TERBARU (TERBARU -> TERLAMA)")
    return True


def menu_riwayat_lanjutan():
    """Antarmuka interaktif untuk R3 (riwayat per tiket), R4 (N terbaru), urutan terbalik, dan filter aksi."""
    print("\n--- RIWAYAT TERBARU & FILTER RIWAYAT ---")
    if daftar_riwayat.head is None:
        print("Belum ada riwayat.")
        return

    print("1. Tampilkan Seluruh Riwayat Terbaru -> Terlama")
    print("2. Filter Riwayat Berdasarkan Jenis Aksi")
    print("3. Filter Riwayat Berdasarkan Kode Tiket (R3)")
    print("4. Tampilkan N Catatan Terbaru (R4)")
    pilihan = input("Pilih mode (1-4): ").strip()

    if pilihan == "1":
        tampilkan_riwayat_terbalik()
    elif pilihan == "2":
        print("Pilihan Aksi: TAMBAH, TAMBAH_ANTREAN, UBAH_STATUS, HAPUS, UNDO")
        aksi_input = input("Masukkan jenis aksi: ").strip().upper()
        if aksi_input not in ("TAMBAH", "TAMBAH_ANTREAN", "UBAH_STATUS", "HAPUS", "UNDO"):
            print("[Error] Jenis aksi tidak valid! Pilih: TAMBAH, TAMBAH_ANTREAN, UBAH_STATUS, HAPUS, atau UNDO.")
            return
        filter_riwayat(jenis_aksi=aksi_input)
    elif pilihan == "3":
        kode_input = input("Masukkan kode tiket: ").strip()
        if not kode_input:
            print("[Error] Kode tiket tidak boleh kosong.")
            return
        filter_riwayat(kode_tiket=kode_input)
    elif pilihan == "4":
        n_input = input("Masukkan jumlah catatan terbaru (N): ")
        tampilkan_riwayat_terbaru(n_input)
    else:
        print("[Error] Pilihan tidak valid. Masukkan angka 1 sampai 4.")