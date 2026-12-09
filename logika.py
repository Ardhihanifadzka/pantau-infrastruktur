from datetime import datetime
import random

STATUS_VALID = ["Antri", "Proses", "Selesai"]


def buat_id_laporan():
    """Membuat ID unik untuk laporan infrastruktur."""
    angka = random.randint(100, 999)
    return f"INF-{angka}"


def tambah_laporan(data_list, nama_fasilitas, lokasi, keterangan):
    """Operasi CREATE: Menambahkan laporan baru ke dalam list."""
    tanggal_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")
    laporan_baru = {
        "id": buat_id_laporan(),
        "fasilitas": nama_fasilitas,
        "lokasi": lokasi,
        "keterangan": keterangan,
        "status": "Antri",
        "tanggal": tanggal_sekarang,
    }
    data_list.append(laporan_baru)
    return data_list


def ubah_status_laporan(data_list, indeks, status_baru):
    """Operasi UPDATE: Mengubah status laporan berdasarkan indeks."""
    if 0 <= indeks < len(data_list) and status_baru in STATUS_VALID:
        data_list[indeks]["status"] = status_baru
        return True
    return False


def hapus_laporan(data_list, indeks):
    """Operasi DELETE: Menghapus laporan berdasarkan indeks."""
    if 0 <= indeks < len(data_list):
        data_list.pop(indeks)
        return True
    return False


def hitung_rekap_status(data_list):
    """Fitur Rekap: Menghitung jumlah tiap status menggunakan loop dan dictionary."""
    rekap = {"Antri": 0, "Proses": 0, "Selesai": 0}
    for item in data_list:
        status_saat_ini = item.get("status", "Antri")
        if status_saat_ini in rekap:
            rekap[status_saat_ini] += 1
    return rekap