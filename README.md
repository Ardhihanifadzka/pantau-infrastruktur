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
   ```

## 4. Tabel Uji
| No | Skenario Pengujian | Cara / Langkah Menguji (Input yang Dimasukkan) | Hasil yang Seharusnya Muncul | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Input huruf pada menu utama | Jalankan `python main.py`, lalu pada `Silakan pilih menu [1-6]:` ketik `abc` lalu tekan `Enter` | Muncul `[!] Error: Input harus berupa angka bulat, bukan huruf atau simbol.` dan meminta input ulang tanpa *crash* | Berhasil |
| 2 | Input angka di bawah batas (`0` atau negatif) | Pada menu utama `[1-6]`, ketik `0` atau `-2` lalu tekan `Enter` | Muncul `[!] Error: Masukkan angka antara 1 sampai 6.` dan meminta input ulang | Berhasil |
| 3 | Input angka di atas batas menu | Pada menu utama `[1-6]`, ketik `7` atau `99` lalu tekan `Enter` | Muncul `[!] Error: Masukkan angka antara 1 sampai 6.` dan meminta input ulang | Berhasil |
| 4 | Tambah laporan baru (Create normal) | Pilih menu `1`, isi Nama Fasilitas `Lampu Taman`, Lokasi `Lapangan`, Deskripsi `Mati total`, lalu tekan `Enter` | ID otomatis (`INF-xxx`), status awal `[Antri]`, dan tanggal tersimpan ke `data.json`; muncul `[Sukses] Laporan berhasil ditambahkan dan disimpan.` | Berhasil |
| 5 | Input teks kosong / spasi saat tambah laporan | Pilih menu `1`, lalu langsung tekan `Enter` atau ketik spasi saja `   ` saat diminta Nama Fasilitas | Muncul `[!] Error: Input tidak boleh kosong.` dan program mengulang pertanyaan tersebut sampai ada teks valid | Berhasil |
| 6 | Lihat semua laporan (Read) | Pilih menu `2` di menu utama | Menampilkan daftar laporan beserta ID, fasilitas, lokasi, keterangan, status `[...]`, dan tanggal | Berhasil |
| 7 | Ubah status laporan (Update) | Pilih menu `3`, ketik nomor laporan valid (misal `1`), lalu pilih status `2` (`Proses`) atau `3` (`Selesai`) | Status laporan berubah menjadi `Proses` atau `Selesai`, tersimpan ke `data.json`, dan muncul `[Sukses] Status berhasil diubah menjadi '...'` | Berhasil |
| 8 | Input nomor laporan di luar daftar saat ubah/hapus | Pilih menu `3` atau `4` (saat data berjumlah 3), lalu ketik `0` atau `5` | Muncul `[!] Error: Masukkan angka antara 1 sampai 3.` dan meminta input ulang | Berhasil |
| 9 | Hapus laporan (Delete) | Pilih menu `4`, ketik nomor laporan yang ingin dihapus (misal `1`), lalu tekan `Enter` | Data pada nomor tersebut terhapus dari daftar dan `data.json`; muncul `[Sukses] Laporan berhasil dihapus.` | Berhasil |
| 10 | Rekapitulasi status infrastruktur | Pilih menu `5` di menu utama | Menampilkan jumlah laporan untuk `Antri`, `Proses`, dan `Selesai` serta `Total Laporan` yang sesuai dengan data | Berhasil |
| 11 | File `data.json` dihapus sebelum program jalan | Hapus atau pindahkan file `data.json`, lalu jalankan `python main.py` | Program tetap berjalan normal tanpa `FileNotFoundError`, membuat `data.json` baru saat disimpan, dan menampilkan daftar kosong jika belum ada data | Berhasil |
| 12 | Isi `data.json` rusak / tidak valid JSON | Ubah isi `data.json` menjadi `{rusak` lalu jalankan `python main.py` | Program menangkap `JSONDecodeError`, tidak *crash*, dan mereset data awal menjadi list kosong `[]` | Berhasil |

## 5. Link Video Presentasi
- **Link Video Demo (Google Drive / YouTube):** [Tempelkan Link Video Anda di Sini]