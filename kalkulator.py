# =========================================
# KERANGKA UTAMA PROGRAM KALKULATOR
# =========================================

# (Tempat untuk menaruh fungsi-fungsi matematika nantinya)
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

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
            try:
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))

                if pilihan == '1':
                    print(f"Hasil: {angka1} + {angka2} = {tambah(angka1, angka2)}")
                elif pilihan == '2':
                    print(f"Hasil: {angka1} - {angka2} = {kurang(angka1, angka2)}")
                elif pilihan in ('3', '4'):
                    print("Fitur perkalian/pembagian belum ditambahkan (tugas Anggota 3).")
            except ValueError:
                print("Error: Harap masukkan angka yang valid!")

        else:
            print("Pilihan tidak valid! Silakan masukkan angka 1 sampai 5.")

# Titik awal eksekusi program
if __name__ == "__main__":
    main()