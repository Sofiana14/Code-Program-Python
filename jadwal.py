# Jadwal disimpan sebagai list of dictionary untuk memudahkan akses
jadwal_kuliah = [
    {"hari": "Senin", "matkul": "Pemrograman Python", "jam": "10:00"},
    {"hari": "Selasa", "matkul": "Struktur Data", "jam": "08:00"},
    {"hari": "Senin", "matkul": "Basis Data", "jam": "13:00"},
    {"hari": "Rabu", "matkul": "Jaringan Komputer", "jam": "10:00"},
]

def jadwal_hari(hari):
    """Mencari dan menampilkan semua jadwal pada hari tertentu."""
    hasil = []
    
    for data in jadwal_kuliah:
        if data["hari"].lower() == hari.lower():
            hasil.append(f"{data['jam']} - {data['matkul']}")
    
    if hasil:
        print(f"\nJadwal untuk hari {hari.capitalize()}:")
        for j in hasil:
            print(f"- {j}")
    else:
        print(f"\nTidak ada jadwal pada hari {hari.capitalize()}.")
    
    return hasil


# Contoh Pemanggilan
jadwal_hari("senin")
jadwal_hari("rabu")
jadwal_hari("jumat")