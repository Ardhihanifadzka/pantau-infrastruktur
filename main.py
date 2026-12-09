import os
import db_manager
import logika


def clear_screen():
    """Membersihkan layar terminal sesuai sistem operasi."""
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def input_teks_wajib(pesan):
    """Memastikan input teks tidak kosong."""
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("[!] Error: Input tidak boleh kosong.")


def input_angka_valid(pesan, batas_bawah, batas_atas):
    """Menangani ValueError jika user memasukkan huruf atau angka di luar jangkauan."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < batas_bawah or nilai > batas_atas:
                print(
                    f"[!] Error: Masukkan angka antara {batas_bawah} sampai"
                    f" {batas_atas}."
                )
            else:
                return nilai
        except ValueError:
            print("[!] Error: Input harus berupa angka bulat, bukan huruf atau simbol.")


def tampilkan_data(data_list):
    """Operasi READ: Menampilkan seluruh daftar laporan infrastruktur."""
    print("\n" + "=" * 55)
    print("           DAFTAR LAPORAN INFRASTRUKTUR (SDGs 9)          ")
    print("=" * 55)
    if len(data_list) == 0:
        print(" Belum ada data laporan infrastruktur.")
        print("=" * 55)
        return False

    for i, item in enumerate(data_list, start=1):
        print(f" {i}. ID         : {item['id']}")
        print(f"    Fasilitas : {item['fasilitas']}")
        print(f"    Lokasi    : {item['lokasi']}")
        print(f"    Ket       : {item['keterangan']}")
        print(f"    Status    : [{item['status']}]")
        print(f"    Tanggal   : {item['tanggal']}")
        print("-" * 55)
    return True


def tampilkan_rekap(data_list):
    """Menampilkan hasil perhitungan rekap status."""
    hasil_rekap = logika.hitung_rekap_status(data_list)
    print("\n" + "=" * 55)
    print("           REKAPITULASI STATUS INFRASTRUKTUR             ")
    print("=" * 55)
    for status, jumlah in hasil_rekap.items():
        print(f" - {status:<10}: {jumlah} laporan")
    print("-" * 55)
    print(f" Total Laporan : {len(data_list)}")
    print("=" * 55)


def jalankan_aplikasi():
    data_infrastruktur = db_manager.muat_data()

    while True:
        clear_screen()
        print("=" * 55)
        print("         SISTEM PANTAU INFRASTRUKTUR (SDGs 9)        ")
        print("=" * 55)
        print(" [1] Tambah Laporan Kerusakan (Create)")
        print(" [2] Lihat Semua Laporan      (Read)")
        print(" [3] Ubah Status Perbaikan    (Update)")
        print(" [4] Hapus Laporan            (Delete)")
        print(" [5] Rekap Status Infrastruktur")
        print(" [6] Keluar")
        print("=" * 55)

        pilihan = input_angka_valid(" Silakan pilih menu [1-6]: ", 1, 6)

        if pilihan == 1:
            clear_screen()
            print("=" * 55)
            print("                TAMBAH LAPORAN BARU                ")
            print("=" * 55)
            fasilitas = input_teks_wajib(" Nama Fasilitas / Infrastruktur : ")
            lokasi = input_teks_wajib(" Lokasi Detail                  : ")
            keterangan = input_teks_wajib(" Deskripsi Kerusakan            : ")

            data_infrastruktur = logika.tambah_laporan(
                data_infrastruktur, fasilitas, lokasi, keterangan
            )
            db_manager.simpan_data(data_infrastruktur)
            print("=" * 55)
            print(" [Sukses] Laporan berhasil ditambahkan dan disimpan.")
            print("=" * 55)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == 2:
            clear_screen()
            tampilkan_data(data_infrastruktur)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == 3:
            clear_screen()
            if tampilkan_data(data_infrastruktur):
                print("-" * 55)
                nomor = input_angka_valid(
                    " Pilih nomor laporan yang akan diubah: ",
                    1,
                    len(data_infrastruktur),
                )
                print("-" * 55)
                print(" Pilih Status Baru:")
                print("   [1] Antri")
                print("   [2] Proses")
                print("   [3] Selesai")
                print("-" * 55)
                pilih_status = input_angka_valid(" Masukkan pilihan status [1-3]: ", 1, 3)
                status_baru = logika.STATUS_VALID[pilih_status - 1]

                if logika.ubah_status_laporan(
                    data_infrastruktur, nomor - 1, status_baru
                ):
                    db_manager.simpan_data(data_infrastruktur)
                    print("=" * 55)
                    print(f" [Sukses] Status berhasil diubah menjadi '{status_baru}'.")
                    print("=" * 55)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == 4:
            clear_screen()
            if tampilkan_data(data_infrastruktur):
                print("-" * 55)
                nomor = input_angka_valid(
                    " Pilih nomor laporan yang akan dihapus: ",
                    1,
                    len(data_infrastruktur),
                )
                if logika.hapus_laporan(data_infrastruktur, nomor - 1):
                    db_manager.simpan_data(data_infrastruktur)
                    print("=" * 55)
                    print(" [Sukses] Laporan berhasil dihapus.")
                    print("=" * 55)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == 5:
            clear_screen()
            tampilkan_rekap(data_infrastruktur)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == 6:
            clear_screen()
            print("=" * 55)
            print(" Terima kasih telah menggunakan Sistem Pantau Infrastruktur.")
            print("=" * 55)
            break
        else:
            print("\n[!] Pemberitahuan: Pilihan menu tidak valid. Silakan pilih angka 1 sampai 6.")
            input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    jalankan_aplikasi()