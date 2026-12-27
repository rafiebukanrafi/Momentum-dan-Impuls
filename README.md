# Simulasi Momentum & Impuls (Tumbukan 1 Dimensi)

Program simulasi fisika dasar berbasis **Python (Tkinter)** untuk memvisualisasikan hukum kekekalan momentum pada tumbukan dua benda dalam satu dimensi.

## Anggota Kelompok 9

| No | Nama | NIM |
|----|------|-----|
| 1 | Rafie Akbar Syahputra | 2611511017 |
| 2 | Ulfa Sabilla | 2611511001 |
| 3 | Oruzgan Keydafa | 2611513009 |
| 4 | Zakiyyah Nur Zahra | 2511512025 |
| 5 | Nigra Akhtarsyah | 2611512045 |

## Fitur
- Atur massa A dan B, kecepatan A dan B, serta koefisien restitusi (e) dengan slider.
- Animasi tumbukan lengkap dengan efek percikan, getaran layar, dan suara.
- Diagram batang momentum (pA, pB, Σp) dan batang energi kinetik.
- Kartu hasil: momentum sebelum/sesudah, energi kinetik sebelum/sesudah, kecepatan akhir, dan energi yang hilang.
- Panel **Rumus yang Dipakai** beserta perhitungan dengan angka yang berubah otomatis.
- Tombol **Mainkan**, **Jeda/Lanjut**, dan **Ulang**.

## Rumus yang digunakan
```
p = m · v
Ek = ½ · m · v²
mA·vA + mB·vB = mA·vA' + mB·vB'          (kekekalan momentum)
e = (vB' − vA') / (vA − vB)               (koefisien restitusi)
vA' = (mA·vA + mB·vB − mB·e·(vA−vB)) / (mA+mB)
vB' = (mA·vA + mB·vB + mA·e·(vA−vB)) / (mA+mB)
Ek hilang = Ek awal − Ek akhir
```

## Cara menjalankan

### Kebutuhan
- **Python 3.8 atau lebih baru** (unduh di https://www.python.org/downloads/).
  Saat instalasi di Windows, **centang "Add Python to PATH"**.
- **Tkinter** sudah ikut terpasang bersama Python. Tidak perlu instal library tambahan (`pip install` tidak diperlukan).

### Langkah
1. Unduh repo ini: klik tombol hijau **Code → Download ZIP**, lalu ekstrak.
2. Buka folder hasil ekstrak, lalu jalankan salah satu cara berikut:
   - **Klik dua kali** `simulasi9FINAL.py`, atau
   - Buka terminal / Command Prompt di folder tersebut, lalu ketik:
     ```
     python simulasi9FINAL.py
     ```
   - Atau buka file di **Visual Studio Code**, lalu tekan tombol ▶ (Run Python File).
3. Jendela simulasi akan terbuka dalam **layar penuh**.

### Cara memakai
1. Geser slider massa, kecepatan, dan restitusi.
   (Kecepatan A harus lebih besar dari kecepatan B agar terjadi tumbukan.)
2. Tekan **Mainkan** untuk memulai.
3. **Jeda** menghentikan sementara, tekan lagi (Lanjut) untuk meneruskan. **Ulang** mengembalikan benda ke posisi awal.
4. Tekan **Esc** untuk keluar dari layar penuh, **F11** untuk masuk lagi.

## Catatan
- **Suara** memakai modul `winsound` bawaan Windows. Di macOS/Linux program tetap berjalan normal, hanya tanpa suara.
- Hasil simulasi dapat dicek manual: momentum total sebelum dan sesudah tumbukan selalu sama, dan energi kinetik hanya kekal jika e = 1.

## Membuat aplikasi .exe (opsional, Windows)
```
pip install pyinstaller
pyinstaller --onefile --windowed --name "Simulasi Momentum" simulasi9FINAL.py
```
Hasilnya ada di folder `dist`.
