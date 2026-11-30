# ==========================================
# KERANGKA UTAMA PROGRAM KALKULATOR
# ==========================================

# (Tempat untuk menaruh fungsi-fungsi matematika nantinya)
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan!"
    return a / b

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
                    print(f"Hasil: {tambah(angka1, angka2)}")
                elif pilihan == '2':
                    print(f"Hasil: {kurang(angka1, angka2)}")
                elif pilihan == '3':
                    print(f"Hasil: {kali(angka1, angka2)}")
                elif pilihan == '4':
                    print(f"Hasil: {bagi(angka1, angka2)}")
            except ValueError:
                print("Error: Masukkan harus berupa angka!")

        else:
            print("Pilihan tidak valid. Silakan pilih angka 1 sampai 5.")

if __name__ == "__main__":
    main()