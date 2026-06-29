from abc import ABC, abstractmethod
import random

# =====================================================================
# 1. ABSTRACTION (Abstract Class)
# =====================================================================
class Payment(ABC):
    def __init__(self, jumlah: float):
        self.jumlah = jumlah

    @abstractmethod
    def proses_pembayaran(self) -> bool:
        """
        Wajib di-override oleh class turunan.
        Mengembalikan True jika pembayaran sukses, False jika gagal.
        """
        pass

    def tampilkan_total(self):
        """Method umum untuk menampilkan total tagihan"""
        total_format = f"Rp{self.jumlah:,.0f}".replace(",", ".")
        print(f"\nTotal Tagihan Anda: {total_format}")


# =====================================================================
# 2. INHERITANCE & POLYMORPHISM (Class Turunan / Subclass)
# =====================================================================
class KartuKredit(Payment):
    def __init__(self, jumlah: float, nomor_kartu: str):
        super().__init__(jumlah)
        self.nomor_kartu = nomor_kartu
        self.biaya_admin = 2500

    def proses_pembayaran(self) -> bool:
        """Polymorphism: Logika pembayaran menggunakan kartu kredit"""
        print(f"\n[Sistem] Menghubungkan ke jaringan bank untuk kartu {self.nomor_kartu}...")
        
        # Simulasi validasi nomor kartu (minimal 12 digit)
        if len(self.nomor_kartu.replace("-", "")) < 12:
            print("[ERROR] Nomor kartu kredit tidak valid atau terlalu pendek!")
            return False

        total_potong = self.jumlah + self.biaya_admin
        
        admin_format = f"Rp{self.biaya_admin:,.0f}".replace(",", ".")
        total_format = f"Rp{total_potong:,.0f}".replace(",", ".")
        
        print(f"-> Biaya Admin Merchant: {admin_format}")
        print(f"-> Total Saldo yang akan dipotong: {total_format}")
        
        konfirmasi = input("Konfirmasi pembayaran? (y/n): ").strip().lower()
        if konfirmasi == 'y':
            print("Status: PEMBAYARAN KARTU KREDIT BERHASIL DIOTORISASI!\n")
            return True
        else:
            print("Status: PEMBAYARAN DIBATALKAN OLEH PENGGUNA.\n")
            return False


class QRIS(Payment):
    def __init__(self, jumlah: float):
        super().__init__(jumlah)
        # Membuat ID transaksi unik secara acak
        self.id_transaksi = f"QRIS-{random.randint(10000, 99999)}"

    def proses_pembayaran(self) -> bool:
        """Polymorphism: Logika pembayaran menggunakan QRIS dinamik"""
        print(f"\n[Sistem] Membuat kode QRIS dinamis...")
        print(f"=============== QR CODE ===============")
        print(f"   [ ID Transaksi: {self.id_transaksi} ]   ")
        print(f"   Silakan pindah QRIS ini sebesar     ")
        print(f"   Rp{self.jumlah:,.0f}".replace(",", "."))
        print(f"=======================================")
        
        # Simulasi menunggu pembayaran dari aplikasi e-wallet
        print("Menunggu konfirmasi pembayaran dari server...")
        simulasi_scan = input("Ketik 'SCAN' untuk mensimulasikan pembayaran e-wallet: ").strip().upper()
        
        if simulasi_scan == "SCAN":
            print("Status: NOTIFIKASI DITERIMA! Pembayaran via QRIS Berhasil (Tanpa biaya admin).\n")
            return True
        else:
            print("Status: TIMEOUT / Pembayaran QRIS Gagal Terverifikasi.\n")
            return False


# =====================================================================
# 3. INTERACTIVE CONSOLE LOGIC (Main Program)
# =====================================================================
def jalankan_kasir():
    print("=== PROGRAM KASIR CONSOLE INTERAKTIF ===")
    
    # Input total belanjaan dengan validasi angka
    while True:
        try:
            total_belanja = float(input("Masukkan total nominal belanjaan: Rp"))
            if total_belanja <= 0:
                print("Nominal belanja harus lebih besar dari 0!")
                continue
            break
        except ValueError:
            print("Masukkan angka yang valid!")

    print("\nPilih Metode Pembayaran:")
    print("1. Kartu Kredit")
    print("2. QRIS (E-Wallet / M-Banking)")
    pilihan = input("Masukkan pilihan (1-2): ").strip()

    # Inisialisasi objek secara polimorfis (tipe dynamic runtime)
    objek_pembayaran = None

    if pilihan == "1":
        no_kartu = input("Masukkan Nomor Kartu Kredit (Contoh: 4563-1234-5678): ").strip()
        objek_pembayaran = KartuKredit(total_belanja, no_kartu)
    elif pilihan == "2":
        objek_pembayaran = QRIS(total_belanja)
    else:
        print("\nPilihan tidak tersedia. Transaksi dibatalkan.")
        return

    # Eksekusi objek secara polimorfis
    # Program tidak perlu tahu apakah ini QRIS atau KartuKredit, cukup panggil interface yang sama
    objek_pembayaran.tampilkan_total()
    sukses = objek_pembayaran.proses_pembayaran()

    if sukses:
        print("=======================================")
        print("   TERIMA KASIH TELAH BERBELANJA!      ")
        print("=======================================")
    else:
        print("=======================================")
        print("         TRANSAKSI GAGAL               ")
        print("=======================================")


if __name__ == "__main__":
    jalankan_kasir()