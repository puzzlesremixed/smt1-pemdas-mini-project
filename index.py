KATEGORI_PENGELUARAN = (
    "Pangan",
    "Hiburan",
    "Transportasi",
    "Tagihan",
    "Lainnya",
)

BATAS_MINIMAL = 1
BATAS_MAKSIMAL = 1_000_000_000

# shared functions
def format_rupiah(nominal):
    """Ubah angka -> format mata uang Rupiah (contoh: 25000 -> Rp 25.000)."""
    return f"Rp {nominal:,.0f}".replace(",", ".")


def buat_data_awal(daftar_kategori):
    """Siapkan data awal pengeluaran dengan nilai awal 0 untuk tiap kategori."""
    data_awal = {}
    for kategori in daftar_kategori:
        data_awal[kategori] = 0
    return data_awal


# ==============================================================================
# section 1
# ==============================================================================

def pilih_menu_utama(daftar_kategori):
    """Tampilkan daftar kategori dan menu aksi, lalu kembalikan pilihan user yang valid.

    Return:
        - Nama kategori (str) jika user memilih salah satu kategori.
        - "RINGKASAN" jika user ingin melihat laporan pengeluaran.
        - "KELUAR" jika user ingin menutup aplikasi.
    """
    jumlah_kategori = len(daftar_kategori)
    opsi_ringkasan = jumlah_kategori + 1
    opsi_keluar = 0

    print("\n=== PENCATAT PENGELUARAN BULANAN ===")
    print("Mau catat pengeluaran kategori apa?")

    nomor = 1
    for nama_kategori in daftar_kategori:
        print(f"  {nomor}. {nama_kategori}")
        nomor += 1

    print("  ---")
    print(f"  {opsi_ringkasan}. Lihat ringkasan pengeluaran")
    print(f"  {opsi_keluar}. Keluar")

    while True:
        try:
            pilihan = int(input("\nPilih nomor menu: ").strip())

            if pilihan == opsi_keluar:
                return "KELUAR"
            if pilihan == opsi_ringkasan:
                return "RINGKASAN"
            if pilihan >= 1 and pilihan <= jumlah_kategori:
                index_kategori = pilihan - 1
                return daftar_kategori[index_kategori]

            print(f"Pilihan tidak tersedia. Masukkan angka 0 sampai {opsi_ringkasan}.")
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def input_nominal_pengeluaran(nama_kategori):
    """Minta input nominal pengeluaran dan pastikan berada di batas wajar."""
    while True:
        try:
            teks_input = input(f"Masukkan pengeluaran untuk '{nama_kategori}' (Rp): ").strip()
            nominal = int(teks_input)

            if nominal < BATAS_MINIMAL:
                print(f"Nominal tidak boleh 0 atau minus. Minimal {format_rupiah(BATAS_MINIMAL)}.")
                continue

            if nominal > BATAS_MAKSIMAL:
                print(f"Nominal terlalu besar. Maksimal {format_rupiah(BATAS_MAKSIMAL)}.")
                continue

            return nominal
        except ValueError:
            print("Masukkan angka bulat (tanpa titik/huruf), contoh: 25000.")


# ==============================================================================
# section 2
# ==============================================================================

def tambah_pengeluaran(data_pengeluaran, kategori, nominal):
    """Tambahkan nominal baru ke kategori terkait (menjumlahkan, bukan menimpa).

    Return:
        Total terbaru pada kategori tersebut setelah ditambah.
    """
    data_pengeluaran[kategori] += nominal
    return data_pengeluaran[kategori]


def hitung_total_semua(data_pengeluaran):
    """Hitung total seluruh pengeluaran dari semua kategori."""
    return sum(data_pengeluaran.values())


# ==============================================================================
# section 3
# ==============================================================================

def tampilkan_ringkasan(data_pengeluaran, daftar_kategori):
    """Tampilkan rincian pengeluaran tiap kategori beserta total keseluruhannya."""

def main():
    """Fungsi utama untuk menjalankan alur aplikasi secara berulang."""

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Program dihentikan.")
