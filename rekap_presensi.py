import csv
import json
import logging
from pathlib import Path 

# --- Setup Logging (Soal 5.5) ---
LOG_FILE = "calc.log"
logging.basicConfig(
    level=logging.INFO,
    filename=LOG_FILE,  
    format="%(asctime)s | %(levelname)s | %(message)s"
)

print("--- Mulai Rekap Presensi ---")
logging.info("Program rekap presensi dimulai.")

# 1) Membuat folder data (Soal 5.1)
DATA_FOLDER = Path("data")
try:
    DATA_FOLDER.mkdir(exist_ok=True)
    print("-> Folder data tersedia.")
except Exception as e:
    logging.error("Gagal membuat folder 'data': %s", e)
    print("❌ ERROR: Gagal menyiapkan folder.")
    exit()

# Data mentah
presensi_data = [
    {"nim": "A01", "nama": "Ani", "hadir_uts": 1},
    {"nim": "A02", "nama": "Budi", "hadir_uts": 1},
    {"nim": "A03", "nama": "Caca", "hadir_uts": 0}, 
    {"nim": "A04", "nama": "Didi", "hadir_uts": 1},
]


# 2) Menulis CSV data/presensi.csv (Soal 5.2)
CSV_PATH = DATA_FOLDER / "presensi.csv"
try:
    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["nim", "nama", "hadir_uts"])
        writer.writeheader()
        writer.writerows(presensi_data)
    logging.info("Sukses menulis file presensi.csv.")
    print(f"-> Sukses menulis {CSV_PATH}.")
except Exception as e:
    logging.error("Gagal menulis presensi.csv: %s", e) 
    print("❌ ERROR: Gagal menulis data presensi.")


# 3) Membaca kembali CSV, hitung statistik, dan simpan ke JSON (Soal 5.3)
JSON_PATH = DATA_FOLDER / "ringkasan.json"
try:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        
        total_mhs = 0
        total_hadir = 0
        
        for row in reader:
            total_mhs += 1
            
            try:
                if int(row["hadir_uts"]) == 1:
                    total_hadir += 1
            except ValueError:
                logging.warning("Nilai hadir_uts non-numerik untuk NIM %s. Diabaikan.", row["nim"])

        persentase_hadir = (total_hadir / total_mhs) * 100 if total_mhs > 0 else 0

        ringkasan = {
            "total_mahasiswa": total_mhs,
            "total_hadir_uts": total_hadir,
            "persentase_hadir": round(persentase_hadir, 2)
        }
    
    # Simpan ke JSON (Soal 5.3)
    JSON_PATH.write_text(json.dumps(ringkasan, indent=2), encoding="utf-8")
    logging.info("Sukses memproses CSV dan menulis ringkasan.json.")
    print(f"-> Sukses menulis {JSON_PATH}.")

    # --- Output Ringkasan Rapi ---
    print("\n--- Ringkasan Kehadiran ---")
    print(f"Total Mahasiswa   : {ringkasan['total_mahasiswa']}")
    print(f"Mahasiswa Hadir   : {ringkasan['total_hadir_uts']}")
    print(f"Persentase Hadir  : {ringkasan['persentase_hadir']}%")
    print("----------------------------")


except FileNotFoundError:
    logging.error("File CSV tidak ditemukan saat pembacaan.")
    print("❌ ERROR: File presensi.csv tidak ditemukan. Lihat log.")
except Exception as e:
    logging.error("Terjadi error tak terduga saat memproses: %s", e)
    print("❌ ERROR: Terjadi kesalahan saat memproses data. Lihat log.")

finally:
    print("--- Program Selesai ---\n")
