<div align="center">

# 📶 WiFi Passwords Viewer & Speedtest

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Subprocess](https://img.shields.io/badge/Module-subprocess-yellow?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/39-WiFi-Passwords?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![PyInstaller](https://img.shields.io/badge/Build-PyInstaller-orange?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Skrip utilitas CLI untuk mengekstrak dan melihat kata sandi WiFi yang pernah tersimpan di sistem Windows, serta skrip tambahan untuk mengukur kecepatan internet (Speedtest).**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 39 (WiFi Passwords Source Code)** adalah sekumpulan skrip utilitas jaringan sederhana berbasis *Command Line Interface (CLI)*. 

Proyek ini mencakup dua alat utama:
1. **WiFi Password Viewer (`main.py`)**: Memanfaatkan modul `subprocess` untuk menjalankan perintah internal Windows (`netsh wlan`). Skrip ini secara otomatis memindai seluruh profil jaringan WiFi yang pernah terhubung dan tersimpan di komputer Anda, kemudian mengekstrak kunci keamanannya (*password*) dalam bentuk teks terang (*cleartext*). Hasilnya ditampilkan dengan efek animasi mesin tik (*typewriter effect*).
2. **Speedtest (`malkadar.py`)**: Skrip sekunder yang menggunakan pustaka pihak ketiga `speedtest-cli` untuk mengukur metrik koneksi internet Anda saat ini, termasuk kecepatan Unduh (*Download*), kecepatan Unggah (*Upload*), dan Latensi (*Ping*).

## ✨ Fitur Utama

- 🔑 **Ekstraksi Sandi WiFi Otomatis** — Tidak perlu lagi repot-repot membuka pengaturan jaringan Windows untuk mengingat *password* WiFi lama; skrip ini melakukannya secara massal dalam hitungan detik.
- ⌨️ **Efek Animasi Typewriter** — Teks *output* di terminal dicetak karakter per karakter menggunakan sys.stdout dan time.sleep, memberikan nuansa klasik bergaya *hacker* terminal.
- 🛡️ **Penanganan Error Terintegrasi** — Menangani kasus profil jaringan tanpa sandi (seperti WiFi publik) atau kegagalan *encoding* karakter menggunakan `try-except` block.
- 🚀 **Pengukur Kecepatan Terintegrasi** — Menyertakan skrip terpisah untuk melakukan uji kecepatan ping, download, dan upload.

## 📁 Struktur Proyek

```
39 WiFi Passwords Source Code/
├── main.py         # Skrip utama: WiFi Password Viewer
├── main.spec       # Konfigurasi build PyInstaller untuk WiFi Viewer
├── malkadar.py     # Skrip tambahan: Speedtest Internet
├── wifi.png        # Aset gambar proyek
├── ico.ico         # Icon proyek
├── build/          # Direktori build sementara (PyInstaller)
└── dist/           # Direktori hasil distribusi (.exe)
```

## 🚀 Cara Menjalankan

### Prasyarat

- **Python 3.x** terinstal pada perangkat Anda.
- **Sistem Operasi Windows** (Skrip WiFi Password Viewer sangat bergantung pada perintah `netsh` bawaan Windows).
- (Opsional) Untuk skrip Speedtest, Anda perlu menginstal pustaka eksternalnya:
  ```bash
  pip install speedtest-cli
  ```

### Menjalankan WiFi Password Viewer (`main.py`)

Arahkan terminal ke dalam folder ini, kemudian jalankan:
```bash
python main.py
```
> **Catatan**: Skrip ini akan menampilkan profil WiFi dan kata sandinya dengan efek mengetik. Tekan `Enter` pada akhirnya untuk menutup program.

### Menjalankan Internet Speedtest (`malkadar.py`)

Pastikan Anda sudah menginstal `speedtest-cli`, lalu jalankan:
```bash
python malkadar.py
```
> **Catatan**: Skrip ini akan mencari server terdekat secara otomatis dan membutuhkan beberapa saat untuk menyelesaikan pengujian unggah dan unduh.

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| Eksekusi Sistem | Modul `subprocess` (`netsh wlan show profile`) |
| Animasi CLI | Modul `sys` (`sys.stdout.flush`) & `time` |
| Pustaka Jaringan | `speedtest-cli` (Third-party) |
| OS Target | Windows 10/11 |
| Build Tool | PyInstaller |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
