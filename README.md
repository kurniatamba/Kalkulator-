# Aplikasi Kalkulator Python

## 1. Pendahuluan
Aplikasi Kalkulator Python merupakan perangkat lunak sederhana berbasis bahasa pemrograman Python yang dikembangkan secara kolaboratif oleh kelompok kami. Program ini berfungsi untuk membantu pengguna melakukan perhitungan operasi aritmatika dasar secara cepat, akurat, dan terhindar dari kesalahan perhitungan seperti pembagian dengan angka nol.

## 2. Fitur Utama
* **Penjumlahan (`+`):** Menghitung hasil penjumlahan dua bilangan.
* **Pengurangan (`-`):** Menghitung selisih antara dua bilangan.
* **Perkalian (`*`):** Menghitung hasil perkalian dua bilangan.
* **Pembagian (`/`):** Menghitung hasil pembagian dua bilangan dengan validasi otomatis untuk mencegah error pembagian dengan nol (`0`).
* **Antarmuka Pengguna & Validasi Input:** Menyediakan menu/tampilan interaktif yang mudah digunakan serta penanganan error jika pengguna memasukkan karakter yang tidak valid.

## 3. Panduan Instalasi
1. Pastikan **Python 3** dan **Git** sudah terinstal di komputer Anda.
2. Buka terminal atau Command Prompt, lalu salin (*clone*) repositori proyek ini dengan perintah:
   Perintah clone: https://github.com/kurniatamba/Kalkulator-.git
3. Masuk ke direktori folder proyek dengan perintah: `cd Kalkulator-`

## 4. Panduan Penggunaan
1. Pastikan Anda berada di dalam folder `Kalkulator-` melalui terminal/VS Code.
2. Jalankan program dengan mengetikkan perintah: `python kalkulator.py`
3. Masukkan angka dan pilih operasi matematika yang diinginkan hingga hasil perhitungan tampil di layar.

## 5. Dokumentasi Teknis (Flowchart)
Berikut adalah alur kerja sistem (*flowchart*) dari program kalkulator yang dibuat:

```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan Menu / Antarmuka Kalkulator]
    B --> C[Input Angka Pertama, Operator, dan Angka Kedua]
    C --> D{Cek Operator}
    D -->|+| E[Proses Tambah: a + b]
    D -->|-| F[Proses Kurang: a - b]
    D -->|*| G[Proses Kali: a * b]
    D -->|/| H{Apakah Angka Kedua = 0?}
    H -->|Ya| I[Tampilkan Pesan Error: Tidak Bisa Membagi Nol]
    H -->|Tidak| J[Proses Bagi: a / b]
    E --> K[Tampilkan Hasil Perhitungan]
    F --> K
    G --> K
    J --> K
    I --> L{Hitung Lagi?}
    K --> L
    L -->|Ya| B
    L -->|Tidak| M([Selesai])
```

**Penjelasan Alur Program:**

1. Program dimulai dan menampilkan antarmuka atau pilihan operasi kalkulator kepada pengguna.
2. Pengguna memasukkan nilai bilangan pertama, jenis operator aritmatika (`+`, `-`, `*`, `/`), serta bilangan kedua.
3. Sistem memeriksa operator yang dipilih. Khusus untuk pembagian (`/`), sistem mengecek apakah bilangan kedua bernilai `0` untuk mencegah *ZeroDivisionError*.
4. Hasil perhitungan atau pesan peringatan ditampilkan ke layar, kemudian pengguna dapat memilih untuk mengulang perhitungan atau mengakhiri program.

## 6. Daftar Kontributor

| No | Nama Lengkap | NIM | Link Akun GitHub | Peran |
| --- | --- | --- | --- | --- |
| 1 | Kurnia Tamba | [260211060133] | [https://github.com/kurniatamba](https://github.com/kurniatamba) | Project Keeper / Maintainer 
| 2 | Saabriyah Riyanti Kamaludin | [260211060043] | [https://github.com/saabriyah2809](https://github.com/saabriyah2809) | Anggota (Dokumentasi & Fitur) |
| 3 | Fransiska Babaubun | [260211060127] | - | Anggota (Kendala akun GitHub) |
