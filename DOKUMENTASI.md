# Dokumentasi Aplikasi Mobile UAS Algoritma

## Teknologi

- Python untuk logika perhitungan.
- Kivy untuk antarmuka layar sentuh.
- Buildozer dan python-for-android untuk menghasilkan APK Android.

## Analisis dan perancangan

Aplikasi menyediakan dua fitur melalui menu utama:

1. **Analisis matriks:** pengguna memilih jumlah baris dan kolom (1-5), mengisi nilai, lalu aplikasi menampilkan matriks, total, rata-rata, nilai maksimum, dan nilai minimum.
2. **Sistem kasir:** pengguna menambahkan nama, harga, dan jumlah barang. Aplikasi menampilkan total belanja, memeriksa pembayaran, dan menghitung kembalian.

Logika yang dapat diuji terpisah dari antarmuka berada di `app_logic.py`; antarmuka Kivy berada di `mobile_ui.py`. `main.py` menjadi titik masuk aplikasi Buildozer.

## Membuat APK

Ikuti bagian **Persiapan membuat APK** dan **Membuat dan memasang APK** di `README.md`. Build pertama membutuhkan internet untuk mengunduh Android SDK/NDK dan memerlukan persetujuan lisensinya. Buildozer menghasilkan APK debug di direktori `bin/`.

## Pengujian

Jalankan pengujian logika dengan:

```bash
python3 -m unittest discover -s tests -v
```

Uji APK pada perangkat Android untuk memeriksa tata letak, input, dan navigasi layar.
