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


def input_nominal_pengeluaran(nama_kategori):
    """Minta input nominal pengeluaran dan pastikan berada di batas wajar."""

# ==============================================================================
# section 2
# ==============================================================================

def tambah_pengeluaran(data_pengeluaran, kategori, nominal):
    """Tambahkan nominal baru ke kategori terkait (menjumlahkan, bukan menimpa).

    Return:
        Total terbaru pada kategori tersebut setelah ditambah.
    """



def hitung_total_semua(data_pengeluaran):
    """Hitung total seluruh pengeluaran dari semua kategori."""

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