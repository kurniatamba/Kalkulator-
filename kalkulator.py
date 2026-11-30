# ==========================================
# KERANGKA UTAMA PROGRAM KALKULATOR
# ==========================================

# (Tempat untuk menaruh fungsi-fungsi matematika nantinya)
# Contoh: def tambah(a, b): ...


def main():
    # Perulangan agar program terus berjalan sampai pengguna memilih keluar
    while True:
        print("\n=== APLIKASI KALKULATOR KELOMPOK ===")
        print("1. Penjumlahan (+)")
        print("2. Pengurangan (-)")
        print("3. Perkalian (*)")
        print("4. Pembagian (/)")
        print("5. Keluar")
        
        # Menerima pilihan menu dari pengguna
        pilihan = input("Pilih menu (1-5): ")
        
        # Jika memilih keluar (5)
        if pilihan == '5':
            print("Program selesai. Terima kasih!")
            break
            
        # Jika memilih menu 1 sampai 4
        elif pilihan in ('1', '2', '3', '4'):
            print(f"Anda memilih menu nomor: {pilihan}")
            # (Nanti di sini tempat memasukkan logika input angka dan perhitungan)
            
        else:
            print("Pilihan tidak valid! Silakan masukkan angka 1 sampai 5.")

# Titik awal eksekusi program
if __name__ == "__main__":
    main()