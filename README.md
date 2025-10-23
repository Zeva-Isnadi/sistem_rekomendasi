# Sistem Rekomendasi Ekstrakurikuler SMA Muhammadiyah 4 Margahayu

## 📋 Deskripsi
Sistem rekomendasi ekstrakurikuler berbasis web yang menggunakan algoritma K-Nearest Neighbor (KNN) untuk membantu siswa SMA Muhammadiyah 4 Margahayu memilih ekstrakurikuler yang sesuai dengan minat dan aktivitas mereka.

## 🚀 Fitur Utama
- **Rekomendasi Personal**: Menggunakan data minat dan aktivitas siswa
- **Dashboard Kesiswaan**: Untuk mengelola data siswa dan konfirmasi
- **Laporan Lengkap**: Statistik dan grafik distribusi ekstrakurikuler
- **Interface Modern**: Desain responsif dengan logo sekolah

## 🎯 Ekstrakurikuler Tersedia
- **Futsal** - Untuk siswa dengan minat olahraga tinggi
- **Hizbul Wathan** - Untuk siswa dengan minat organisasi tinggi  
- **Tapak Suci** - Untuk siswa dengan minat olahraga dan keagamaan
- **Tahfizh Quran** - Untuk siswa dengan minat keagamaan tinggi

## 📊 Data yang Digunakan
### Data Minat (Skala 1-5):
- Minat Olahraga
- Minat Keorganisasian
- Minat Keagamaan

### Data Aktivitas:
- Frekuensi Olahraga per Minggu (0-7 kali)
- Keaktifan dalam Organisasi (0-5 skala)
- Frekuensi Kegiatan Keagamaan per Minggu (0-7 kali)

### Data Kemampuan (Skala 1-5):
- Prestasi Akademik
- Kepemimpinan
- Kreativitas
- Komunikasi

## 🛠️ Teknologi yang Digunakan
- **Frontend**: Streamlit
- **Backend**: Python
- **Machine Learning**: Scikit-learn (KNN)
- **Data Processing**: Pandas, NumPy
- **Styling**: CSS3

## 📦 Instalasi dan Menjalankan

### Prerequisites
- Python 3.8+
- pip

### Langkah Instalasi
1. Clone repository ini
```bash
git clone https://github.com/zeva-isnadi/ekskul-rekomendasi.git
cd ekskul-rekomendasi
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Jalankan aplikasi
```bash
streamlit run app.py
```

4. Buka browser dan akses `http://localhost:8501`

## 👥 Penggunaan

### Untuk Siswa:
1. Pilih "Siswa" di halaman utama
2. Isi data diri dan minat
3. Isi data aktivitas dan kemampuan
4. Dapatkan rekomendasi ekstrakurikuler

### Untuk Kesiswaan:
1. Pilih "Kesiswaan" di halaman utama
2. Login dengan username: `admin`, password: `kesiswaan123`
3. Akses dashboard untuk:
   - Melihat rekomendasi
   - Konfirmasi data siswa
   - Melihat laporan
   - Informasi sistem

## 📁 Struktur Project
```
ekskul_rekomendasi/
├── app.py                 # File utama aplikasi
├── requirements.txt       # Dependencies
├── README.md             # Dokumentasi
├── .gitignore           # Git ignore file
├── assets/
│   └── style.css        # Styling CSS
├── data/
│   └── dataset.csv      # Dataset siswa
└── model/
    ├── knn_model.py     # Model KNN
    └── data_handler.py  # Handler data
```

## 🏫 Informasi Sekolah
**SMA Muhammadiyah 4 Margahayu**
- Alamat: Jl. Raya Margahayu No. 123, Margahayu, Bandung, Jawa Barat 40226
- Telp: (022) 1234567
- Email: info@sma4margahayu.sch.id

## 👨‍💻 Developer
**Zeva Isnadi**
- GitHub: [zeva-isnadi](https://github.com/zeva-isnadi)

## 📄 Lisensi
© 2024 SMA Muhammadiyah 4 Margahayu. All rights reserved.

## 🤝 Kontribusi
Project ini dikembangkan untuk keperluan akademik. Untuk pertanyaan atau saran, silakan hubungi developer.

---
*Sistem Rekomendasi Ekstrakurikuler - Menggunakan Algoritma K-Nearest Neighbor (KNN)*
