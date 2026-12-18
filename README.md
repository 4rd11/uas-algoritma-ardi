# UAS Algoritma - Aplikasi Mobile

Aplikasi Android berbasis Python/Kivy dengan dua fitur: analisis matriks dan sistem kasir sederhana.

## Fitur

- Menganalisis matriks berukuran 1 sampai 5 baris dan kolom (total, rata-rata, maksimum, minimum).
- Menambahkan item belanja, menghitung total, menerima pembayaran, dan menampilkan kembalian.

## Menjalankan tes logika

Tes unit tidak memerlukan Kivy:

```bash
python3 -m unittest discover -s tests -v
```

## Membuat APK melalui GitHub Actions (disarankan)

Workflow `.github/workflows/build-apk.yml` berjalan otomatis saat ada push ke `main` atau pull request, dan juga bisa dijalankan manual. Workflow menyiapkan JDK 17 dan dependensi sistem/Python; Buildozer mengunduh Android SDK 35 serta NDK 25b sesuai `buildozer.spec` dan menyetujui lisensi SDK secara otomatis. Setelah tes lulus, workflow membangun APK debug dan mengunggahnya sebagai artifact bernama **UAS-ALGORITMA.apk**.

Untuk menjalankan manual:

1. Unggah repository ke GitHub, pastikan file workflow berada di `.github/workflows/build-apk.yml`, lalu push perubahan ke branch default repository (konfigurasi saat ini otomatis berjalan saat push ke `main`).
2. Buka tab **Actions** di repository dan pilih workflow **Build Android APK**.
3. Pilih **Run workflow**, pilih branch `main`, lalu tekan tombol **Run workflow**.
4. Tunggu sampai job **Build debug APK** selesai dengan status hijau.
5. Buka hasil run tersebut, cari bagian **Artifacts**, lalu unduh **UAS-ALGORITMA.apk**. GitHub menyimpan artifact selama 14 hari.

Jika repository menggunakan branch utama dengan nama berbeda, sesuaikan nama `main` di bagian `push.branches` workflow atau jalankan workflow manual dari branch yang dipakai. Pastikan **Actions** diaktifkan pada repository. Untuk workflow pada pull request dari fork, artifact tersedia pada run pull request selama kebijakan repository mengizinkan workflow berjalan.

## Memasang APK di smartphone

1. Unduh artifact ZIP dari bagian **Artifacts** pada halaman run GitHub Actions.
2. Ekstrak ZIP di ponsel atau komputer; di dalamnya terdapat `UAS-ALGORITMA.apk`.
3. Pindahkan/buka file APK di smartphone Android.
4. Jika diminta, izinkan instalasi dari sumber aplikasi yang digunakan (misalnya browser atau file manager), lalu pilih **Install**.
5. Buka aplikasi **UAS Algoritma** dari layar aplikasi.

APK ini merupakan build debug untuk uji coba dan pemasangan langsung, bukan rilis Play Store.

## Build lokal (opsional)

Jika ingin membangun APK dari Linux/WSL secara lokal, aktifkan virtual environment, pasang dependency di `requirements-build.txt`, lalu jalankan:

```bash
source .venv/bin/activate
python -m pip install -r requirements-build.txt
buildozer android debug
```

Buildozer memerlukan Linux/WSL, JDK 17, Android SDK/NDK, dan paket sistem native. Detail persiapannya dapat dilihat pada dokumentasi Buildozer. APK debug dihasilkan di direktori `bin/`.

## Identitas

**Nama:** Ardi Dzarghifari
**NIM:** 261011401370
**Kelas:** 01TPLE002
