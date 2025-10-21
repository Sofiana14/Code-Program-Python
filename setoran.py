try:
    setoran1 = int(input("Masukkan setoran minggu 1: "))
    setoran2 = int(input("Masukkan setoran minggu 2: "))
    setoran3 = int(input("Masukkan setoran minggu 3: "))

except ValueError:
    print("Input tidak valid. Masukkan hanya angka bulat.")
else:
    
    if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:  
        print("Input tidak valid. Setoran harus lebih dari 0.") 
    else:
        total_setoran = setoran1 + setoran2 + setoran3
        print(f"Total setoran: Rp {total_setoran:,.0f}")
        
        if total_setoran >= 600000:
            print("Kategori setoran: tinggi")
        elif total_setoran >= 300000: 
            print("Kategori setoran: sedang")
        else: 
            print("Kategori setoran: rendah")