# Data tarif dasar disimpan di dictionary 
tarif_dasar = {
    "Jakarta": 15000,
    "Bandung": 20000,
    "Surabaya": 25000
}

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung biaya ongkir.
    Tarif dasar + (2000 * berat) + 3000 (jika asuransi).
    """ 
    
    if kota not in tarif_dasar:
        return f"ERROR: Kota '{kota}' tidak terdaftar."

    
    dasar = tarif_dasar[kota]
    biaya_berat = 2000 * berat_kg
    
    # Default parameter asuransi=False, hanya menambah 3000 jika True 
    biaya_asuransi = 3000 if asuransi else 0 
    
    total_ongkir = dasar + biaya_berat + biaya_asuransi
    return total_ongkir

print("--- Contoh Pemanggilan ---")
#  (menggunakan nilai default)
ongkir_1 = hitung_ongkir(berat_kg=5, kota="Jakarta") 
print(f"Ongkir Jakarta (5kg, tanpa asuransi): Rp {ongkir_1}") 

#(mengganti nilai default)
ongkir_2 = hitung_ongkir(10, "Surabaya", asuransi=True) 
print(f"Ongkir Surabaya (10kg, dengan asuransi): Rp {ongkir_2}")