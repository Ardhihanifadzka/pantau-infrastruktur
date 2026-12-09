# Sistem Pantau Infrastruktur & Fasilitas Publik (SDGs 9)

## Identitas Pembuat
- **Nama:** Hanif Adzka Ardhi
- **Kelas:** X RPL
- **Mata Pelajaran:** Pemrograman Terstruktur (Python)

## 1. Masalah dan Poin SDGs
Aplikasi ini mengangkat tema **SDGs 9: Industri, Inovasi, dan Infrastruktur**.
**Masalah yang diselesaikan:** Sering kali kerusakan infrastruktur di lingkungan sekolah maupun fasilitas umum (seperti jaringan internet, lampu penerangan jalan, atau saluran drainase) lambat ditangani karena pencatatan masih manual dan status perbaikannya tidak terpantau. Aplikasi ini memudahkan pendataan laporan kerusakan serta memantau progres perbaikannya dari tahap `Antri`, `Proses`, hingga `Selesai`.

## 2. Fitur Utama
- **Tambah Laporan (Create):** Mencatat laporan kerusakan fasilitas baru dengan ID otomatis dan waktu pelaporan.
- **Lihat Laporan (Read):** Menampilkan daftar seluruh infrastruktur yang dilaporkan beserta status terkininya.
- **Ubah Status (Update):** Memperbarui status perbaikan (`Antri` -> `Proses` -> `Selesai`).
- **Hapus Laporan (Delete):** Menghapus data laporan yang sudah tidak relevan.
- **Rekapitulasi Status:** Menghitung jumlah laporan berdasarkan tiap kategori status secara otomatis.
- **Penyimpanan Permanen & Tahan Error:** Data tersimpan di `data.json` dan program tetap berjalan aman meski file JSON dihapus/rusak atau pengguna salah memasukkan input.

## 3. Cara Menjalankan
1. Pastikan Python 3 sudah terinstal di komputer.
2. Buka terminal/CMD dan arahkan ke folder proyek ini.
3. Jalankan perintah:
   ```bash
   python main.py