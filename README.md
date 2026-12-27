# Simulasi Momentum & Impuls (Tumbukan 1 Dimensi)
_Diperbarui pada 27 Desember 2026 pukul 17:12 WIB_

Proyek fisika 1 program simulasi fisika dasar berbasis **Python (Tkinter)** untuk memvisualisasikan hukum kekekalan momentum pada tumbukan dua benda dalam satu dimensi.

## Mainkan Online

**[Klik di sini untuk memainkan simulasi lewat browser](https://rafiebukanrafi.github.io/Momentum-dan-Impuls/)**
(tanpa instal apa pun, bisa dibuka di HP maupun laptop).
Alamat: https://rafiebukanrafi.github.io/Momentum-dan-Impuls/

Versi web ini memuat rumus, perhitungan, dan hasil yang sama dengan program Python di repo ini.
Untuk menjalankan source code Python-nya, lihat bagian [Cara menjalankan](#cara-menjalankan).

## Identitas Tugas

| | |
|---|---|
| **Mata kuliah**| Fisika 1 |
| **Dosen pengampu**| Aldo Novaznursyah Costrada, M. Si |
| **Program studi** | Teknik Komputer |
| **Fakultas** | Teknologi Informasi |
| **Universitas** | Universitas Andalas |
| **Tahun ajaran** | 2026/2027 |

## Anggota Kelompok 9

| No | Nama | NIM |
|----|------|-----|
| 1 | Rafie Akbar Syahputra | 2611511017 |
| 2 | Ulfa Sabilla | 2611511001 |
| 3 | Oruzgan Keydafa | 2611513009 |
| 4 | Zakiyyah Nur Zahra | 2511512025 |
| 5 | Nigra Akhtarsyah | 2611512045 |

## Tampilan Program

![Tampilan program simulasi momentum dan impuls](screenshot.png)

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

## Contoh Kasus dan Hasil

Gunakan data berikut untuk mencocokkan hasil di layar. Semua nilai bisa dicek dengan rumus di atas.

| Kasus | mA (kg) | mB (kg) | vA (m/s) | vB (m/s) | e | vA' (m/s) | vB' (m/s) | Σp (kg·m/s) | Ek awal → akhir (J) |
|---|---|---|---|---|---|---|---|---|---|
| 1. Lenting sempurna (nilai awal program) | 2 | 1 | 4 | 0 | 1 | 1,33 | 5,33 | 8,00 | 16,00 → 16,00 |
| 2. Saling mendekat | 2,5 | 1,5 | 4 | −2,5 | 1 | −0,88 | 5,62 | 6,25 | 24,69 → 24,69 |
| 3. Tidak lenting | 2 | 1 | 4 | 0 | 0 | 2,67 | 2,67 | 8,00 | 16,00 → 10,67 |

Pada kasus 3 kedua benda menyatu dan energi kinetik yang hilang sebesar 5,33 J. Pada ketiga kasus, momentum total sebelum dan sesudah tumbukan selalu sama.

## Cara Kerja Kode

| Bagian di `simulasi9FINAL.py` | Fungsinya |
|---|---|
| `slider()` dan `vals()` | Membuat slider dan membaca massa, kecepatan, dan e dari pengguna. |
| `calc()` | **Rumus** kecepatan akhir vA' dan vB' setelah tumbukan. |
| `refresh()` | Menghitung momentum dan energi kinetik, mengisi kartu hasil dan perhitungan di panel rumus. |
| `mulai()` | Menyimpan data awal dan memulai animasi. |
| `tick()` | Dipanggil berulang tiap 20 ms: menggeser posisi (x = x + v·dt), mendeteksi tabrakan, lalu mengganti kecepatan sesuai `calc()`. |
| `draw()` | Menggambar benda, diagram batang momentum, dan batang energi. |
| `jeda()` dan `ulang()` | Menjeda/melanjutkan animasi dan mengembalikan benda ke posisi awal. |
| `suara_tumbukan()` | Membuat bunyi tabrakan dari rumus gelombang (hanya jalan di Windows). |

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
