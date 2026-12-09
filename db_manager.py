import json
import os

NAMA_FILE = "data.json"


def muat_data():
    """Membaca data dari file JSON. Menangani jika file hilang atau rusak."""
    if not os.path.exists(NAMA_FILE):
        simpan_data([])
        return []
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, FileNotFoundError):
        print(
            "[Peringatan] File data.json rusak atau tidak ditemukan. Membuat"
            " database baru."
        )
        simpan_data([])
        return []


def simpan_data(data_list):
    """Menyimpan list of dictionary ke dalam file JSON."""
    try:
        with open(NAMA_FILE, "w", encoding="utf-8") as file:
            json.dump(data_list, file, indent=4, ensure_ascii=False)
        return True
    except IOError:
        return False