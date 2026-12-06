# Aplikasi Kalkulator Python

## 1. Pendahuluan
Aplikasi Kalkulator Python merupakan perangkat lunak sederhana berbasis bahasa pemrograman Python yang dikembangkan secara kolaboratif oleh kelompok kami. Program ini berfungsi untuk membantu pengguna melakukan perhitungan operasi aritmatika dasar secara cepat, akurat, dan terhindar dari kesalahan perhitungan seperti pembagian dengan angka nol.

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
| 1 | [Kurnia Tamba] | [260211060133] | [https://github.com/kurniatamba](https://github.com/kurniatamba) | Project Keeper / Maintainer |
| 2 | [Saabriyah Riyanti Kamaludi] | [260211060043] | [https://github.com/saabriyah2809](https://github.com/saabriyah2809) | Anggota (Dokumentasi & Fitur) |
| 3 | [Fransiska Babaubun] | [260211060127] | - | Anggota (Kendala akun GitHub) |
