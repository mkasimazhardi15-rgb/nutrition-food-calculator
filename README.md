# NUTRITION FOOD CALCULATOR

Aplikasi Android (Python + KivyMD 1.2.0, Material Design 3) untuk menghitung nilai gizi bahan makanan
dan resep: untuk mahasiswa gizi, ahli gizi, dan tenaga kesehatan.

## Struktur proyek
```
nutrition_food_calculator/
├── main.py                  # titik masuk
├── buildozer.spec           # konfigurasi build APK
├── requirements.txt         # dependensi desktop
├── assets/                  # logo, ikon, presplash (tools/make_assets.py)
├── data/README_DATA.md      # cara menyiapkan data TKPI
├── app/
│   ├── config.py            # konfigurasi, daftar zat gizi, kategori, palet
│   ├── database.py          # SQLite: bahan, sumber, riwayat, pengaturan, profil
│   ├── calculator.py        # rumus gizi, BDD, resep, distribusi makronutrien
│   ├── importer.py          # impor/ekspor database CSV/XLSX
│   ├── reports.py           # ekspor PDF (ReportLab), XLSX (OpenPyXL), CSV
│   ├── charts_mpl.py        # grafik PNG (Matplotlib, opsional/desktop)
│   └── ui/
│       ├── app.py           # tema, navigasi, transisi, tombol Back
│       ├── widgets.py       # komponen UI bersama
│       ├── charts.py        # grafik native Kivy (batang, batang horizontal, pie)
│       ├── dashboard.py     # Dashboard
│       ├── calc_screen.py   # Nutrition Calculator & Recipe Calculator
│       ├── results.py       # hasil: tabel, grafik, kontribusi, ekspor
│       ├── foods.py         # Food Database + form bahan
│       ├── history.py       # Riwayat & Nutrition Report
│       └── profile.py       # Profil & Pengaturan tampilan
└── tests/test_core.py       # uji logika inti
```
Database SQLite (`nutrition_food_calculator.db`) dibuat otomatis saat aplikasi pertama dijalankan
di folder data aplikasi (`user_data_dir`).

## Data gizi (PENTING)
Sesuai ketentuan "tidak ada data fiktif", aplikasi **tidak membawa nilai gizi bawaan**. Database awal
kosong. Isi dengan data resmi TKPI (Kemenkes RI) lewat **Food Database → ikon impor**:
1. Ikon ekspor → *Simpan template impor* (CSV dengan semua kolom).
2. Isi/salin data dari publikasi TKPI resmi; kolom `bdd` dalam persen; nilai kosong, `-` atau `tr` disimpan sebagai "tidak tersedia".
3. Impor CSV/XLSX, tulis nama sumber (mis. "TKPI 2017, Kemenkes RI"). Setiap bahan menyimpan sumbernya,
   tampil di detail bahan dan di laporan PDF.
Header kolom dikenali dalam bahasa Indonesia/Inggris (energi, protein, lemak, karbohidrat, serat, air, abu,
kalsium, fosfor, zat besi, natrium, kalium, vitamin A/B1/B2/C, niasin). Duplikat (nama+kategori+sumber) dilewati.

## Menjalankan di komputer
```bash
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
python -m unittest tests.test_core -v               # uji logika inti
```

## Membuat APK (Linux / WSL2 Ubuntu 22.04+)
```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config \
     zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
pip install --user --upgrade buildozer cython==0.29.36
cd nutrition_food_calculator
buildozer android debug              # build pertama 20-60 menit (mengunduh SDK/NDK)
# hasil: bin/nutritionfoodcalculator-1.0.0-arm64-v8a_armeabi-v7a-debug.apk
buildozer android deploy run         # instal ke HP (USB debugging aktif)
```
Rilis (Play Store): `buildozer android release`, lalu tanda tangani dengan keystore Anda.

### Catatan Android
* Matplotlib dan pandas tidak dimasukkan ke APK (recipe-nya berat & rawan gagal). Grafik di aplikasi
  digambar native Kivy; PDF/Excel memakai ReportLab/OpenPyXL. Ekspor "Grafik PNG" aktif di desktop.
* Hasil ekspor disalin ke penyimpanan bersama (Documents) lewat `androidstorage4kivy`; bila gagal, file
  tetap ada di folder `exports/` aplikasi dan lokasinya ditampilkan.
* Jika build gagal pada reportlab/pillow, lihat `buildozer android debug` log; versi `reportlab==3.6.13` dipilih karena pure-Python.
* Tombol Back Android: kembali ke halaman sebelumnya; di Beranda keluar dari aplikasi.

## Fitur
Dashboard (statistik, grafik, riwayat terakhir) • Nutrition Calculator • Recipe Calculator (per porsi) •
Food Database (tambah/edit/cari/hapus, BDD & berat bersih, sumber, impor/ekspor) • Riwayat (buka/edit/hapus) •
Nutrition Report • Ekspor PDF/XLSX/CSV • Profil + foto • Pengaturan: Light/Dark, warna tema, ukuran teks,
tata letak dashboard (tersimpan di SQLite).

## Rumus
`Nilai gizi = (berat bahan / 100) × kandungan per 100 g`. Bila berat kotor: `berat bersih = berat kotor × BDD / 100`.
Distribusi energi makronutrien memakai faktor Atwater umum (protein 4, lemak 9, karbohidrat 4 kkal/g).
