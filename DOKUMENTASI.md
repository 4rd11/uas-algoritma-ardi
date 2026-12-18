# Dokumentasi UAS

## 1. Analisis dan Perancangan

### A. Analisis masalah

Program menampilkan menu utama dan menyediakan dua fitur:

1. Menganalisis matriks berukuran 1 sampai 5 baris dan kolom.
2. Menambah item belanja, menampilkan daftar, dan memproses pembayaran kasir.

### B. Struktur data

- **Matriks:** list dua dimensi, misalnya `matrix[row][column]`.
- **Daftar belanja:** list berisi dictionary untuk menyimpan nama, harga, dan jumlah item.
- **Kontrol:** percabangan `if/elif`, perulangan `while` dan `for`.

### C. Alur input dan output

1. Program menampilkan identitas mahasiswa.
2. Pengguna memilih fitur dari menu utama.
3. Input divalidasi agar angka dan rentang sesuai.
4. Hasil perhitungan atau struk ditampilkan ke terminal.
5. Pengguna dapat kembali ke menu utama.

## 2. Skenario Pengujian

| Skenario | Input | Hasil yang diharapkan |
|---|---|---|
| Matriks normal | 2 baris, 2 kolom, nilai 10, 20, 30, 40 | Total 100, rata-rata 25, maksimum 40 |
| Baris di luar rentang | 0 atau 6 | Ditolak dan diminta input ulang |
| Input matriks huruf | `abc` | Ditolak dengan pesan kesalahan |
| Kasir normal | Buku, Rp15.000, qty 2 | Subtotal Rp30.000 |
| Daftar belanja kosong | Pilih tampilkan | Pesan daftar kosong |
| Pembayaran kurang | Rp20.000 untuk total Rp30.000 | Kekurangan ditampilkan |
| Pembayaran cukup | Rp50.000 untuk total Rp30.000 | Kembalian Rp20.000 |

## 3. Evaluasi

- Aplikasi berjalan sepenuhnya di terminal dan menangani kesalahan input umum.
- Kasir menyimpan data sementara selama program berjalan.
- Kekurangan utama adalah data tidak tersimpan ke database atau file.
- Pengembangan lanjutan: menyimpan transaksi ke CSV/SQLite, menghapus atau mengubah item, dan menambahkan login kasir.
