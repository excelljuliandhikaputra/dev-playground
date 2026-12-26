# Study Plan: Python 11-93 / Jadwal Belajar: Python 11-93

EN: A seventy-eight-week, self-paced plan in Indonesian. Every module has a lesson, exercises with an automatic checker, and hints.

Rencana ini dibuat supaya kamu bisa belajar sendiri dari awal sampai akhir. Setiap modul punya materi, soal dengan checker otomatis, dan `HINTS.md` berisi petunjuk bertingkat.

- **Isi:** 83 modul (7 di antaranya proyek), 78 tantangan mingguan, dan 19 ujian campuran, dalam dua bagian.
- **Bagian 1, minggu 1-9 (Topik 11-22):** dari Python menengah sampai program machine learning yang utuh, kira-kira 70 jam.
- **Bagian 2, minggu 10-78 (Topik 23-35 dan 38-93):** testing, algoritma, clustering, teks, neural network, gambar, web app, CNN, matematika, attention, proyek sentimen, desain database, pohon keputusan, struktur data, otomasi, aplikasi web utuh, data waktu, sistem rekomendasi, Python tingkat lanjut, autograd dari nol, pola algoritma, peluang dan pengujian, bit dan byte, jaringan dan keamanan, banyak hal sekaligus, bahasa pemrograman buatanmu, memeriksa model, kecerdasan buatan klasik, data yang berantakan, dari skrip menjadi alat, matematika diskrit, automata, metode numerik, graf dan pencarian cepat, model yang lebih baik, belajar dari percobaan (reinforcement learning), suara dan gambar, data mining, isi komputer, optimasi, grafika komputer, program design, keamanan program, search engine, database engine, geometry and maps, distributed systems, human-computer interaction, game programming, sensors and IoT, software projects, research methods, program untuk toko, pemodelan dan simulasi, sistem pendukung keputusan, perbandingan teks dan DNA, keputusan bersama yang adil, tanggal dan waktu, menguji sampai rusak, bahasa Indonesia untuk komputer, program yang membuat karya, komputer di dalam komputer, pesan rahasia, git dari dalam, cara browser berpikir, program yang membaca program, spreadsheet buatan sendiri, menjaga program tetap berjalan, dan membuat QR code dari nol, kira-kira 606 jam.
- **Waktu:** angka jam itu perkiraan, bukan target. Dengan 7-8 jam per minggu, semuanya selesai dalam kira-kira 90 minggu; dengan 15 jam per minggu, dalam 45 minggu.
- **Dua topik penolong, setelah Topik 11:** Topik 36 (debugging) dan Topik 37 (git & terminal), bersama kira-kira 7 jam. Keduanya menghemat waktu di semua topik berikutnya, karena kamu lebih jarang tersangkut.
- **Boleh berhenti setelah Topik 22.** Bagian 1 sudah utuh. Setelah itu tidak perlu berurutan: pilih dari [peta topik](#topik-mana-untuk-apa).
- **Sedang sibuk?** Pakai [jalur singkat](#jalur-singkat): 8 topik, setengah dari soalnya, dengan sesi 30-45 menit.
- **Aturan utama:** jangan mengejar jadwal. Kalau satu minggu butuh dua minggu, geser saja semuanya.

## Persiapan (sekali di setiap komputer)

```powershell
cd $HOME\GitHub\dev-playground
```
```powershell
git pull
```
```powershell
python --version
```
```powershell
python -m pip install numpy pandas matplotlib scikit-learn
```

Lalu periksa apakah semuanya siap. Program ini hanya memeriksa, tidak menginstal apa pun:

```powershell
python $HOME\GitHub\dev-playground\python\start.py
```

Python 3.12 atau lebih baru disarankan. Selalu pakai perintah `python`, bukan `py`: `py` bisa membuka versi Python lain yang tidak punya library ini. Di VS Code, versi yang dipakai terlihat di kanan bawah.

## Cara mengerjakan satu modul

1. **Baca dan jalankan** file `*_basics.py`. Di setiap bagian, ubah satu angka, tebak hasilnya, lalu jalankan lagi.
2. **Siapkan** file jawabanmu, lalu kerjakan di file itu. Contoh untuk Topik 12:

   ```powershell
   python $HOME\GitHub\dev-playground\python\start.py 12
   ```

   Program ini menyalin file soal menjadi `*_solved.py` dan menampilkan perintah untuk mengeceknya. Boleh dijalankan berulang kali: file yang sudah berisi pekerjaanmu tidak pernah diubah. Untuk checkpoint tulis `c3`, untuk JavaScript `js1`.
3. **Jalankan checker** setelah setiap soal, jangan menunggu semuanya selesai.
4. **Boleh lanjut** ke modul berikutnya kalau skormu minimal 8/10. Soal 9 dan 10 adalah tantangan: coba dulu, dan kalau belum bisa, kembali lagi minggu depan. Untuk proyek (11, 18, 22, 28, 33, 40, 50), selesaikan semua check.
5. **Push** ke GitHub (lihat bagian Git di bawah).

## Harus mengerjakan apa sekarang?

```powershell
python $HOME\GitHub\dev-playground\python\progress.py
```

Program ini menjalankan semua file `*_solved.py` milikmu dari Topik 06 ke atas, lalu menampilkan skornya, soal berikutnya, dan jawaban yang belum di-push. Jawabanmu tidak diubah. Topik JavaScript ikut ditampilkan kalau sudah kamu mulai. Untuk [jalur singkat](#jalur-singkat), tambahkan `--short`.

## Topik mana untuk apa?

Jadwal di bawah hanyalah satu urutan yang aman. Kalau kamu punya tujuan tertentu, ambil topiknya langsung. Yang penting hanya kolom terakhir.

| Kamu butuh... | Kerjakan | Selesaikan dulu |
|---|---|---|
| Lebih jarang tersangkut error | 36 (debugging), 37 (git & terminal) | 11 (soal 9-10 di Topik 36: juga 12) |
| Kuliah struktur data & algoritma | 24, 38 | 10 dan 12 |
| Kuliah basis data | 13, 34 | 12 |
| Kuliah OOP | 10, 43 | 12 |
| Kuliah Aljabar Linier | 31 (soal 1-6 dan 9) | 14 |
| Kuliah statistika atau peluang | 17, 46 | 14 dan 15 |
| Mengotomatiskan pekerjaan di komputer | 39 | 12 |
| Membuat aplikasi web kecil | 29, 40 | 12 (untuk 40: juga 13) |
| Tes coding untuk magang | 24, 45, 23 | 12 |
| Mengolah data nyata | 15, 16, 18, 41 | 14 |
| Machine learning yang langsung bisa dipakai | 20, 21, 22, 25, 26 | 15 dan 19 |
| Memahami isi model dari dalam | 27, 30, 32, 35, 42 | 19 (untuk 35: juga 21 dan 24) |
| Bersiap untuk PyTorch | 27, 31, 43, 44 | 19 |
| Proyek untuk portofolio | 18, 22, 28, 33, 40 | topik-topik sebelum nomor itu di jadwal |
| Kuliah arsitektur komputer | 47 | 12 (soal 10: juga 38) |
| Kuliah jaringan komputer atau keamanan | 48 | 29 dan 47 (soal 1-4: hanya 47) |
| Kuliah sistem operasi | 63, 49 (soal 1, 2, 4, 8) | 12 dan 47 (Topik 49: juga 24, 38, dan 43) |
| Kuliah teori bahasa atau teknik kompilasi | 50 | 12, 26, dan 35 |
| Memeriksa apakah sebuah model bisa dipercaya | 51 | 21 (22 membantu) |
| Kuliah Kecerdasan Buatan | 52 | 12, 24, dan 38 (soal 1-5: hanya 12) |
| Membersihkan data asli dari Excel | 53 | 15 dan 39 |
| Proyek kelompok, program untuk orang lain | 54 | 39 dan 43 |
| Kuliah Matematika Diskrit | 55 | 12 |
| Kuliah Teori Bahasa dan Automata | 56 | 12 |
| Kuliah Metode Numerik | 57 | 12 |
| Kuliah Graf atau Manajemen Proyek (jalur kritis) | 58 | 12, 38 |
| Kuliah Machine Learning lanjutan (boosting, regularisasi) | 59 | 20, 31, 35 |
| Kuliah Kecerdasan Buatan (reinforcement learning) | 60 | 12, 46 |
| Kuliah Pengolahan Sinyal atau Pengolahan Citra | 61 | 14, 30 |
| Kuliah Data Mining atau Big Data | 62 | 12, 25, 26 |
| Kuliah Riset Operasi | 64 | 12, 45 |
| Kuliah Grafika Komputer | 65 | 12, 31 (soal 1-3) |
| Kuliah Rekayasa Perangkat Lunak atau desain program (design pattern) | 66 | 43 |
| Kuliah Keamanan Informasi, atau membuat web app yang aman | 67 | 13, 24 (29 membantu) |
| Kuliah Sistem Temu Kembali Informasi | 68 | 24 (26 membantu) |
| Kuliah Basis Data lanjutan (index, join, transaksi) | 69 | 24, 34 |
| Kuliah Sistem Informasi Geografis (SIG), atau aplikasi dengan peta | 70 | 24 |
| Kuliah Sistem Terdistribusi, komputasi awan, atau big data | 71 | 38, 48 |
| Kuliah Interaksi Manusia dan Komputer (IMK) atau UI/UX | 72 | 12 |
| Kuliah pemrograman game, atau membuat game sendiri | 73 | 12, 24 |
| Kuliah Internet of Things (IoT), sistem tertanam, atau robotika | 74 | 10, 12 |
| Kuliah Rekayasa Perangkat Lunak (kerja tim, versi) atau Manajemen Proyek | 75 | 12 |
| Kuliah Metodologi Penelitian, PKM, atau Tugas Akhir | 76 | 12 (17 dan 46 membantu) |
| Kuliah Sistem Informasi, Akuntansi dasar, atau program kasir | 77 | 12 (41 membantu) |
| Kuliah Pemodelan dan Simulasi, atau Riset Operasi | 78 | 12 (38 membantu) |
| Kuliah Sistem Pendukung Keputusan (SAW, TOPSIS, AHP) | 79 | 12 |
| Membandingkan teks: koreksi ejaan, plagiarisme, atau Bioinformatika | 80 | 12 (45 membantu) |
| Memilih bersama secara adil, atau kuliah Teori Permainan | 81 | 12 |
| Tanggal, zona waktu, tenggat, atau jadwal di sebuah program | 82 | 12 |
| Software Testing atau Quality Assurance | 83 | 23 |
| Skripsi atau proyek dengan teks bahasa Indonesia | 84 | 39 |
| Seni generatif, game, atau kartu ucapan buatan sendiri | 85 | 10 |
| Organisasi komputer, atau "apa yang terjadi saat aku menekan Run?" | 86 | 12 |
| Kriptografi, atau "bagaimana kode 6 digit di ponselku dibuat?" | 47, 55, 87 | 87 |
| "Kenapa push-ku ditolak, dan apa itu merge?" | 37 | 37, 88 |
| Pemrograman web, atau "kenapa CSS-ku tidak berfungsi?" | 29, 89 | 89 |
| Membaca dan merapikan kode, atau tugas "compiler" | 36, 50, 90 | 90 |
| Excel, akuntansi, atau tugas dengan rumus | 53, 91 | 91 |
| Program yang sudah dipakai orang, atau "kenapa server-ku lambat?" | 54, 92 | 92 |
| "Bagaimana cara kerja QR code?", atau kuliah teori pengodean | 47, 87, 93 | 93 |

Bagian "Before You Start" di `README.md` setiap topik menyebutkan syaratnya dengan lebih tepat.

## Supaya tidak cepat lupa

- **Mulai setiap sesi dengan kuis 5 menit:** `python $HOME\GitHub\dev-playground\python\quiz.py`. Kamu menebak apa yang dicetak program pendek. Soal yang salah muncul lagi di kuis berikutnya, soal yang benar baru muncul lagi setelah 1, 3, 7, 14, lalu 30 hari. Kemajuan kuis disimpan per komputer dan tidak ikut di-push.
- **Hanya punya 5 menit hari ini?** `python $HOME\GitHub\dev-playground\python\drill.py`. Kamu menulis satu fungsi kecil di `drill_today.py`, lalu klik tombol Run untuk memeriksanya. Ada 60 soal yang makin sulit dan menuju Python 11. Jawabanmu terkumpul di `drill_answers.py`; file itu boleh di-push, supaya laptop dan PC tahu soal mana yang sudah selesai.
- **Atau tanpa komputer:** tulis tiga hal dari sesi sebelumnya, lalu periksa di `*_basics.py`.
- **Checkpoint** di folder [`checkpoints`](checkpoints) adalah ujian campuran 90 menit untuk materi beberapa minggu terakhir. Skornya menunjukkan topik mana yang perlu diulang.

## Kalau buntu

Ikuti urutannya. Jangan langsung lompat ke petunjuk.

1. Baca error dari **baris paling bawah**, lalu lihat nomor barisnya.
2. `print()` nilai di tengah fungsi: apakah isinya seperti yang kamu kira?
3. Buka lagi bagian `*_basics.py` yang membahas konsep itu.
4. Setelah 15 menit: buka **Petunjuk 1** di `HINTS.md`.
5. Setelah 15 menit lagi: buka **Petunjuk 2**. Ketik sendiri, jangan copy-paste, lalu jelaskan setiap baris dengan kata-katamu.
6. Masih buntu setelah 45 menit: tandai soalnya, lanjut ke soal lain, dan kembali di sesi berikutnya.

Kalau Petunjuk 2 kamu buka, kerjakan ulang soal itu dari kosong beberapa hari kemudian tanpa melihat jawabanmu.

## Jalur singkat

Untuk minggu-minggu yang sibuk. Jalur ini tetap berakhir di program machine learning yang utuh (Topik 22), tapi hanya berisi soal yang paling sering dipakai di topik berikutnya. Isinya 50 sesi, kira-kira 37 jam: dengan tiga sesi 45 menit per minggu, kira-kira 17 minggu. Soal yang wajib tidak bergantung pada soal yang dilewati.

| Urutan | Topik | Materi | Soal yang wajib |
|:-:|---|---|---|
| 1 | 11 Student Grade Manager | README | semua check, dibagi seperti di bawah |
| 2 | 12 Python menengah | semua bagian | 1, 3, 5, 8 |
| 3 | 13 SQL | semua bagian | 1, 5, 6, 7 |
| 4 | 14 NumPy | semua bagian | 4, 6, 7, 8 |
| 5 | 15 Pandas | semua bagian | 3, 5, 6, 8 |
| 6 | 20 Regresi | semua bagian | 1, 2, 3, 5, 6 |
| 7 | 21 Klasifikasi | semua bagian | 2, 3, 4, 6, 7 |
| 8 | 22 Proyek akhir | README dan materi | semua check |

Satu baris di bawah ini adalah satu sesi 30-45 menit. "Materi" berarti bagian di file `*_basics.py`: jalankan, ubah satu angka, tebak hasilnya.

**Topik 11, Student Grade Manager**

Sesi pertama terasa berat? Mulai dengan latihan 5 menit: `python $HOME\GitHub\dev-playground\python\drill.py`. Soal 1 sampai 15 melatih hal-hal yang dipakai di tiga sesi pertama.

- [ ] Check 1 dan 8: `Student.__init__` dan `score_to_grade` (panduan langkah demi langkah: [FIRST_SESSION.md](11-mini-project/FIRST_SESSION.md))
- [ ] Check 9-11: `grade_points`, `is_passing`, `average`
- [ ] Check 2-5: method yang memakai fungsi-fungsi tadi
- [ ] Check 6-7: `__str__` dan `to_row`
- [ ] Check 12-14: `weighted_gpa`, `validate_score`, `validate_name`
- [ ] Check 15-17: mencari mahasiswa, yang terbaik, dan yang terendah
- [ ] Check 18-19: rata-rata kelas dan jumlah yang lulus
- [ ] Check 20-21: menyimpan dan memuat file
- [ ] Menu 0, 1, dan 2
- [ ] Menu 3, 4, dan 5
- [ ] Menu 6 dan 7, lalu daftar cek sendiri di README

**Kalau kamu sering tersangkut** (tidak wajib, 4 sesi)

- [ ] Topik 37: misi 1-4
- [ ] Topik 37: misi 6-9
- [ ] Topik 36: materi 1-3, soal 1-3
- [ ] Topik 36: materi 4-7, soal 4-8

**Topik 12, Python menengah**

- [ ] Materi 1-2, soal 1
- [ ] Materi 3-4, soal 5
- [ ] Materi 7 dan 10, soal 3
- [ ] Materi 9, soal 8

**Topik 13, SQL**

- [ ] Materi 1-4
- [ ] Materi 5, soal 1
- [ ] Materi 6, soal 5
- [ ] Materi 8, soal 6
- [ ] Materi 10, soal 7

**Topik 14, NumPy**

- [ ] Materi 1-4
- [ ] Materi 5, soal 4
- [ ] Materi 6-7, soal 6
- [ ] Materi 8, soal 7
- [ ] Soal 8

**Topik 15, Pandas**

- [ ] Materi 1-3
- [ ] Materi 4-5, soal 3
- [ ] Materi 6, soal 5
- [ ] Materi 7, soal 6
- [ ] Materi 8, soal 8

**Topik 20, regresi**

- [ ] Materi 1-3, soal 1-2
- [ ] Materi 4-5, soal 3
- [ ] Materi 6, soal 5
- [ ] Materi 7, soal 6
- [ ] Materi 8 dan 11, tanpa soal

**Topik 21, klasifikasi**

- [ ] Materi 1-2, soal 2
- [ ] Materi 3-4, soal 3
- [ ] Materi 5, soal 4
- [ ] Materi 6-7, soal 6
- [ ] Ulangi materi 4, soal 7

**Topik 22, proyek akhir**

- [ ] Materi 1-4
- [ ] Materi 5-8
- [ ] Check 1-2: membaca data dan membaginya
- [ ] Check 3: `build_pipeline`
- [ ] Check 4-5: membandingkan model dan melatih yang terbaik
- [ ] Check 6: laporan tes
- [ ] Menu 1 dan 0, lalu simpan modelnya
- [ ] Check 7-9: memuat model, membaca angka, tingkat risiko
- [ ] Check 10-11: memprediksi satu mahasiswa dan satu file
- [ ] Menu 2 dan 3, lalu daftar cek sendiri di README

Tiga aturan untuk sesi pendek:

1. **Berhenti di tengah soal itu boleh.** Tulis satu komentar `# berikutnya: ...` di kodemu, supaya sesi berikutnya langsung mulai.
2. **Soal yang dilewati tidak hilang.** Kerjakan nanti, saat topik berikutnya ternyata membutuhkannya.
3. **Tantangan mingguan dan checkpoint boleh dilewati**, kecuali Checkpoint 1 setelah Topik 15: itu cara tercepat untuk tahu apa yang belum menempel.

## Jadwal

Satu sesi kira-kira 1-2 jam. Centang dengan mengganti `[ ]` menjadi `[x]`.

### Minggu 1: Topik 11, Student Grade Manager (±8 jam)

- [ ] Sesi 1: baca README, `Student.__init__`, dan semua fungsi Part 2. Target: check 1 dan 8-12
- [ ] Sesi 2: method `Student` lainnya. Target: check 1-12
- [ ] Sesi 3: menu dengan `0`, validasi, menu 1 dan 2. Target: check 13-14
- [ ] Sesi 4: fungsi kelas, menu 3, 4, dan 5. Target: check 15-19
- [ ] Sesi 5: file, menu 6 dan 7, lalu daftar cek sendiri. Target: 21/21
- [ ] Tantangan 1

### Setelah minggu 1: Topik 37 dan 36, dua topik penolong (±7 jam)

- [ ] Sesi 1: `git_basics.md` bagian 1-5, misi 1-5
- [ ] Sesi 2: `git_basics.md` bagian 6-10, misi 6-10
- [ ] Sesi 3: `debugging_basics.py` bagian 1-5, soal 1-5
- [ ] Sesi 4: `debugging_basics.py` bagian 6-10, soal 6-8 (soal 9 dan 10 setelah Topik 12)

### Minggu 2: Topik 12 dan awal Topik 13 (±7 jam)

- [ ] Sesi 1: `intermediate_basics.py`, soal 1-3
- [ ] Sesi 2: soal 4-7
- [ ] Sesi 3: soal 8-10
- [ ] Sesi 4: `sql_basics.py`, soal 1-3
- [ ] Tantangan 2

### Minggu 3: Topik 13 dan 14 (±7 jam)

- [ ] Sesi 1: SQL soal 4-7
- [ ] Sesi 2: SQL soal 8-10
- [ ] Sesi 3: `numpy_basics.py`, soal 1-4
- [ ] Sesi 4: NumPy soal 5-10
- [ ] Tantangan 3

### Minggu 4: Topik 15 dan 16 (±8 jam)

- [ ] Sesi 1: `pandas_basics.py`, soal 1-3
- [ ] Sesi 2: pandas soal 4-7
- [ ] Sesi 3: pandas soal 8-10
- [ ] Sesi 4: `matplotlib_basics.py` (buka semua gambarnya), soal 1-4
- [ ] Sesi 5: matplotlib soal 5-10
- [ ] Tantangan 4

### Minggu 5: Topik 17 dan awal Topik 18 (±9 jam)

- [ ] Checkpoint 1 (Topik 11-15, 90 menit), sebelum sesi 1
- [ ] Sesi 1: `statistics_basics.py` bagian 1-5, soal 1-3
- [ ] Sesi 2: soal 4-6
- [ ] Sesi 3: `statistics_basics.py` bagian 6-10, soal 7-10
- [ ] Sesi 4: Topik 18, baca README dan datanya. Target: check 1-4
- [ ] Tantangan 5

### Minggu 6: Topik 18 dan awal Topik 19 (±7 jam)

- [ ] Sesi 1: Topik 18, check 5-8
- [ ] Sesi 2: Topik 18, check 9-12
- [ ] Sesi 3: Topik 18, `main()`, tiga kesimpulan, daftar cek sendiri
- [ ] Sesi 4: `gradient_descent_basics.py` bagian 1-5, soal 1-4
- [ ] Tantangan 6

### Minggu 7: Topik 19 dan 20 (±8 jam)

- [ ] Sesi 1: `gradient_descent_basics.py` bagian 6-10, soal 5-7
- [ ] Sesi 2: gradient descent soal 8-10
- [ ] Sesi 3: `regression_basics.py`, soal 1-4
- [ ] Sesi 4: regresi soal 5-7
- [ ] Sesi 5: regresi soal 8-10
- [ ] Tantangan 7

### Minggu 8: Topik 21 dan awal Topik 22 (±8 jam)

- [ ] Sesi 1: `classification_basics.py` bagian 1-7, soal 1-4
- [ ] Sesi 2: soal 5-8
- [ ] Sesi 3: `classification_basics.py` bagian 8-12, soal 9-10
- [ ] Sesi 4: `pipeline_basics.py`, proyek akhir check 1-3
- [ ] Tantangan 8

### Minggu 9: Topik 22, proyek akhir (±7 jam)

- [ ] Sesi 1: check 4-6, menu 1
- [ ] Sesi 2: check 7-11
- [ ] Sesi 3: menu 2 dan 3, daftar cek sendiri
- [ ] Sesi 4: kerjakan ulang semua soal yang dulu kamu tandai
- [ ] Tantangan 9

Bagian 1 selesai. Ambil istirahat beberapa hari sebelum mulai Bagian 2.

### Minggu 10: Topik 23 dan awal Topik 24 (±9 jam)

- [ ] Checkpoint 2 (Topik 16-22, 90 menit), sebelum sesi 1
- [ ] Sesi 1: `testing_basics.py` bagian 1-6, soal 1-4
- [ ] Sesi 2: `testing_basics.py` bagian 7-11, soal 5-8
- [ ] Sesi 3: soal 9-10
- [ ] Sesi 4: `algorithms_basics.py` bagian 1-5, soal 1-3
- [ ] Tantangan 10

### Minggu 11: Topik 24 (±7 jam)

- [ ] Sesi 1: `algorithms_basics.py` bagian 6-8, soal 4-6
- [ ] Sesi 2: soal 7-8
- [ ] Sesi 3: `algorithms_basics.py` bagian 9-11, soal 9
- [ ] Sesi 4: soal 10
- [ ] Tantangan 11

### Minggu 12: Topik 25 (±7 jam)

- [ ] Sesi 1: `clustering_basics.py` bagian 1-3, soal 1-3
- [ ] Sesi 2: `clustering_basics.py` bagian 4-7, soal 4-7
- [ ] Sesi 3: `clustering_basics.py` bagian 8-10, soal 8-10
- [ ] Tantangan 12

### Minggu 13: Topik 26 (±7 jam)

- [ ] Sesi 1: `text_basics.py` bagian 1-5, soal 1-5
- [ ] Sesi 2: `text_basics.py` bagian 6-9, soal 6-8
- [ ] Sesi 3: `text_basics.py` bagian 10-12, soal 9-10
- [ ] Tantangan 13

### Minggu 14: Topik 27 (±9 jam)

- [ ] Sesi 1: ulangi soal 5-7 dari Topik 19 tanpa melihat jawaban lama
- [ ] Sesi 2: `neural_network_basics.py` bagian 1-6, soal 1-5
- [ ] Sesi 3: `neural_network_basics.py` bagian 7-8, soal 6. Ini soal tersulit, jadi pakai satu sesi penuh
- [ ] Sesi 4: `neural_network_basics.py` bagian 9-11, soal 7-8
- [ ] Sesi 5: soal 9-10
- [ ] Tantangan 14

### Minggu 15: Topik 28, proyek pengenal angka (±9 jam)

- [ ] Sesi 1: `images_basics.py`, check 1-3
- [ ] Sesi 2: check 4-7
- [ ] Sesi 3: check 8-10, menu 1, 2, dan 3
- [ ] Sesi 4: check 11, menu 4, lalu gambar minimal lima angka sendiri
- [ ] Sesi 5: daftar cek sendiri, lalu ulangi soal yang dulu kamu tandai
- [ ] Tantangan 15

Beberapa hari kemudian:

- [ ] Checkpoint 3 (Topik 23-28, 90 menit)

### Minggu 16: Topik 29, web app (±7 jam)

- [ ] Sesi 1: `web_basics.py` bagian 1-6, soal 1-4
- [ ] Sesi 2: `web_basics.py` bagian 7-8 dan 11, soal 5-8
- [ ] Sesi 3: soal 9, lalu `--serve` dan coba di browser
- [ ] Sesi 4: `web_basics.py` bagian 9-10, soal 10
- [ ] Tantangan 16

### Minggu 17: Topik 30, cara CNN melihat (±8 jam)

- [ ] Sesi 1: `convolution_basics.py` bagian 1-5, soal 1-4
- [ ] Sesi 2: `convolution_basics.py` bagian 6-8, soal 5-8, lalu `--digits`
- [ ] Sesi 3: `convolution_basics.py` bagian 9, soal 9
- [ ] Sesi 4: `convolution_basics.py` bagian 10-11, soal 10
- [ ] Tantangan 17

### Minggu 18: Topik 31, matematika untuk ML (±8 jam)

- [ ] Sesi 1: `math_basics.py` bagian 1-4, soal 1-4
- [ ] Sesi 2: `math_basics.py` bagian 5-6, soal 5 dan 9. Kerjakan contohnya di kertas dulu
- [ ] Sesi 3: `math_basics.py` bagian 8-9, soal 6-7
- [ ] Sesi 4: `math_basics.py` bagian 7, 10, dan 11, soal 8 dan 10
- [ ] Tantangan 18

### Minggu 19: Topik 32, dari kata ke attention (±8 jam)

- [ ] Sesi 1: `attention_basics.py` bagian 1-3, soal 1-4
- [ ] Sesi 2: `attention_basics.py` bagian 5-6, soal 5-6
- [ ] Sesi 3: `attention_basics.py` bagian 7-9, soal 7-8
- [ ] Sesi 4: `attention_basics.py` bagian 4 dan 10-11, soal 9-10, lalu `--reviews`
- [ ] Tantangan 19

### Minggu 20: Topik 33, proyek akhir pembaca sentimen (±10 jam)

- [ ] Checkpoint 4 (Topik 29-32, 90 menit), sebelum sesi 1
- [ ] Sesi 1: `sentiment_basics.py` bagian 1-5, baca 30 ulasan di `app_reviews.csv`, Part 1 (fungsi 1-5)
- [ ] Sesi 2: `sentiment_basics.py` bagian 6-7, Part 2 (fungsi 6-7), menu 1
- [ ] Sesi 3: `sentiment_basics.py` bagian 8-9, Part 3 (fungsi 8-11), menu 2
- [ ] Sesi 4: `sentiment_basics.py` bagian 10-12, Part 4 (fungsi 12-13), menu 3-4
- [ ] Sesi 5: cek sendiri di README, minimal satu tantangan tambahan
- [ ] Tantangan 20

### Minggu 21: Topik 34, desain database (±8 jam)

- [ ] Sesi 1: `database_basics.py` bagian 1-4, soal 1-2
- [ ] Sesi 2: `database_basics.py` bagian 5-6, soal 3-5
- [ ] Sesi 3: `database_basics.py` bagian 7-9, soal 6-7 dan 9
- [ ] Sesi 4: `database_basics.py` bagian 10-12, soal 8 dan 10
- [ ] Tantangan 21

### Minggu 22: Topik 35, pohon keputusan dan forest dari nol (±8 jam)

- [ ] Sesi 1: `trees_basics.py` bagian 1-4, soal 1-4
- [ ] Sesi 2: `trees_basics.py` bagian 5, soal 5-6
- [ ] Sesi 3: `trees_basics.py` bagian 6-7, soal 7-8
- [ ] Sesi 4: `trees_basics.py` bagian 8-10, soal 9-10, lalu jalankan dengan `--compare`
- [ ] Tantangan 22

### Minggu 23: Topik 38, struktur data dari nol (±9 jam)

- [ ] Sesi 1: `structures_basics.py` bagian 1-4, soal 1-2 dan 5
- [ ] Sesi 2: `structures_basics.py` bagian 5-6, soal 3-4
- [ ] Sesi 3: `structures_basics.py` bagian 7-8, soal 6-7
- [ ] Sesi 4: `structures_basics.py` bagian 9-12, soal 8 dan 10
- [ ] Sesi 5: soal 9, lalu tulis ulang `reverse` dari kosong tanpa melihat jawabanmu
- [ ] Tantangan 23

### Minggu 24: Topik 39, regex & otomasi (±7 jam)

- [ ] Sesi 1: `automation_basics.py` bagian 1-5, soal 1-2
- [ ] Sesi 2: `automation_basics.py` bagian 6-8, soal 3-6
- [ ] Sesi 3: `automation_basics.py` bagian 9-12, soal 7-8
- [ ] Sesi 4: soal 9-10, lalu coba `--tidy` di salinan sebuah folder
- [ ] Tantangan 24

### Minggu 25: Topik 40, proyek aplikasi tugas (±10 jam)

- [ ] Sesi 1: `api_basics.py`, soal 1-3
- [ ] Sesi 2: soal 4-6
- [ ] Sesi 3: soal 7-8, lalu 10 dan 9
- [ ] Sesi 4: soal 11-12
- [ ] Sesi 5: jalankan aplikasinya, masukkan tugas aslimu, lalu kerjakan daftar cek sendiri di `README.md`
- [ ] Tantangan 25

Beberapa hari kemudian:

- [ ] Checkpoint 5 (Topik 34-40, 90 menit)

### Minggu 26: Topik 41, data waktu (±8 jam)

- [ ] Sesi 1: `time_basics.py` bagian 1-4, soal 1-2
- [ ] Sesi 2: `time_basics.py` bagian 5-7, soal 3-6
- [ ] Sesi 3: `time_basics.py` bagian 8-9, soal 7-8
- [ ] Sesi 4: `time_basics.py` bagian 10-12, soal 9-10, lalu jalankan dengan `--forecast`
- [ ] Tantangan 26

### Minggu 27: Topik 42, sistem rekomendasi (±9 jam)

- [ ] Sesi 1: `recommender_basics.py` bagian 1-4, soal 1-3
- [ ] Sesi 2: `recommender_basics.py` bagian 5-6, soal 4-5
- [ ] Sesi 3: `recommender_basics.py` bagian 7-8, soal 6-8
- [ ] Sesi 4: `recommender_basics.py` bagian 9-12, soal 9-10, lalu jalankan dengan `--compare`
- [ ] Tantangan 27

### Minggu 28: Topik 43, Python tingkat lanjut (±9 jam)

- [ ] Sesi 1: `advanced_basics.py` bagian 1-3, soal 1-3
- [ ] Sesi 2: `advanced_basics.py` bagian 4-5, soal 4-5
- [ ] Sesi 3: `advanced_basics.py` bagian 6-8, soal 6-8
- [ ] Sesi 4: `advanced_basics.py` bagian 9-12, soal 9-10
- [ ] Tantangan 28

### Minggu 29: Topik 44, autograd dari nol (±9 jam)

- [ ] Sesi 1: `autograd_basics.py` bagian 1-4, soal 1-3
- [ ] Sesi 2: `autograd_basics.py` bagian 5-6, soal 4-5
- [ ] Sesi 3: `autograd_basics.py` bagian 7, soal 6-7
- [ ] Sesi 4: `autograd_basics.py` bagian 8-10, soal 8
- [ ] Sesi 5: soal 9-10, lalu jalankan dengan `--learn`
- [ ] Tantangan 29
- [ ] Checkpoint 6 (Topik 41-44, 90 menit)

### Minggu 30: Topik 45, pola algoritma (±11 jam)

- [ ] Sesi 1: `patterns_basics.py` bagian 1-3, soal 1-2
- [ ] Sesi 2: `patterns_basics.py` bagian 4-5, soal 3-4
- [ ] Sesi 3: `patterns_basics.py` bagian 6, soal 5
- [ ] Sesi 4: `patterns_basics.py` bagian 7-8, soal 6-7
- [ ] Sesi 5: `patterns_basics.py` bagian 9-11, soal 8
- [ ] Sesi 6: soal 9-10
- [ ] Tantangan 30

### Minggu 31: Topik 46, peluang dan pengujian (±9 jam)

- [ ] Sesi 1: `chance_basics.py` bagian 1-4, soal 1-3
- [ ] Sesi 2: `chance_basics.py` bagian 5-6, soal 4-5
- [ ] Sesi 3: `chance_basics.py` bagian 7-8, soal 6-8
- [ ] Sesi 4: `chance_basics.py` bagian 9-11, soal 9-10, lalu jalankan dengan `--race`
- [ ] Tantangan 31

### Minggu 32: Topik 47, bit dan byte (±8 jam)

- [ ] Sesi 1: `bits_basics.py` bagian 1-3, soal 1-3
- [ ] Sesi 2: `bits_basics.py` bagian 4-6, soal 4-5
- [ ] Sesi 3: `bits_basics.py` bagian 7, soal 6-8
- [ ] Sesi 4: `bits_basics.py` bagian 8-10, soal 9-10, lalu jalankan dengan `--picture`
- [ ] Tantangan 32
- [ ] Checkpoint 7 (Topik 45-47, 90 menit)

### Minggu 33: Topik 48, jaringan dan keamanan (±9 jam)

- [ ] Sesi 1: `network_basics.py` bagian 1-3, soal 1-3
- [ ] Sesi 2: `network_basics.py` bagian 4-6, soal 4-5
- [ ] Sesi 3: `network_basics.py` bagian 7-9, soal 6-8
- [ ] Sesi 4: `network_basics.py` bagian 10-12, soal 9-10, lalu jalankan dengan `--live`
- [ ] Tantangan 33

### Minggu 34: Topik 49, banyak hal sekaligus (±10 jam)

- [ ] Sesi 1: `concurrency_basics.py` bagian 1-3, soal 1-3
- [ ] Sesi 2: `concurrency_basics.py` bagian 4-7, soal 4-5
- [ ] Sesi 3: `concurrency_basics.py` bagian 8-9, soal 6-7
- [ ] Sesi 4: `concurrency_basics.py` bagian 6 dan 10-11, soal 8 dan 10
- [ ] Sesi 5: soal 9, lalu jalankan dengan `--race`
- [ ] Tantangan 34

### Minggu 35: Topik 50, proyek bahasa pemrograman buatanmu (±14 jam)

- [ ] Sesi 1: `language_basics.py`, lalu `tokenize`
- [ ] Sesi 2: `read_atom`, `read_level`, `read_value`
- [ ] Sesi 3: `read_block` dan `read_command`
- [ ] Sesi 4: `show`, `combine`, `calculate`
- [ ] Sesi 5: `run_block` dan `call_function`
- [ ] Sesi 6: `run_program`, lalu jalankan `menu.kopi`
- [ ] Sesi 7: tulis program Kopi-mu sendiri dan kerjakan Self-Check di README
- [ ] Tantangan 35
- [ ] Checkpoint 8 (Topik 48-50, 90 menit)

### Minggu 36: Topik 51, bisakah model ini dipercaya (±8 jam)

- [ ] Sesi 1: `trust_basics.py`
- [ ] Sesi 2: Soal 1-3 (urutan, kesalahan, biaya)
- [ ] Sesi 3: Soal 4 dan 5 (kalibrasi, yang dilihat model)
- [ ] Sesi 4: Soal 6-8 (kelompok, dunia berubah, baris aneh)
- [ ] Sesi 5: Soal 9 dan 10 (tantangan)
- [ ] Sesi 6: `--audit`, lalu jawab pertanyaan tentang kolom yang tidak diberikan ke model di README
- [ ] Tantangan 36

### Minggu 37: Topik 52, kecerdasan buatan klasik (±11 jam)

- [ ] Sesi 1: `ai_basics.py`
- [ ] Sesi 2: Soal 1-3 (heuristik, fuzzy, sistem pakar)
- [ ] Sesi 3: Soal 4 dan 5 (certainty factor, Sugeno)
- [ ] Sesi 4: Soal 6 (A*)
- [ ] Sesi 5: Soal 7 dan 8 (minimax, alpha-beta), lalu `--play`
- [ ] Sesi 6: Soal 9 (algoritma genetika, tantangan)
- [ ] Sesi 7: Soal 10 (Q-learning, tantangan), lalu `--robot`
- [ ] Tantangan 37

### Minggu 38: Topik 53, data yang berantakan (±10 jam)

- [ ] Sesi 1: `messy_basics.py`
- [ ] Sesi 2: Soal 1 dan 2 (angka dan salah ketik)
- [ ] Sesi 3: Soal 3 dan 4 (`melt`, tanggal)
- [ ] Sesi 4: Soal 5 dan 6 (`extract`, `concat`)
- [ ] Sesi 5: Soal 7 dan 8 (nilai kosong, laporan masalah)
- [ ] Sesi 6: Soal 9 (orang yang dobel, tantangan)
- [ ] Sesi 7: Soal 10 (file dari Excel, tantangan), lalu `--clean`
- [ ] Tantangan 38
- [ ] Checkpoint 9 (Topik 51-53, 90 menit)

### Minggu 39: Topik 54, dari skrip menjadi alat (±10 jam)

- [ ] Sesi 1: `tool_basics.py`
- [ ] Sesi 2: Soal 1 dan 2 (versi, teks dari luar)
- [ ] Sesi 3: Soal 3 dan 4 (pengaturan, `logging`)
- [ ] Sesi 4: Soal 5 dan 6 (menyimpan dengan aman, file lama)
- [ ] Sesi 5: Soal 7 dan 8 (mencoba lagi, jam tiruan)
- [ ] Sesi 6: Soal 9 (perintah dan exit code, tantangan)
- [ ] Sesi 7: Soal 10 (folder proyek, tantangan), lalu `--project`
- [ ] Tantangan 39

### Minggu 40: Topik 55, matematika diskrit (±10 jam)

- [ ] Sesi 1: `discrete_basics.py`
- [ ] Sesi 2: Soal 1-3 (tabel kebenaran, relasi, inklusi-eksklusi)
- [ ] Sesi 3: Soal 4 dan 5 (Euclid, pangkat cepat)
- [ ] Sesi 4: Soal 6 (RSA), lalu `--secret`
- [ ] Sesi 5: Soal 7 dan 8 (kelompok, permutasi)
- [ ] Sesi 6: Soal 9 (pewarnaan graf, tantangan)
- [ ] Sesi 7: Soal 10 (klausa, tantangan), lalu `--puzzle`
- [ ] Tantangan 40

### Minggu 41: Topik 56, automata (±10 jam)

- [ ] Sesi 1: `automata_basics.py`
- [ ] Sesi 2: Soal 1-3 (mesin tanpa pilihan)
- [ ] Sesi 3: Soal 4-6 (mesin dengan pilihan)
- [ ] Sesi 4: Soal 7 (tata bahasa)
- [ ] Sesi 5: Soal 8 (mesin Turing), lalu `--tape`
- [ ] Sesi 6: Soal 9 (state sesedikit mungkin, tantangan)
- [ ] Sesi 7: Soal 10 (regular expression sendiri, tantangan)
- [ ] Tantangan 41
- [ ] Checkpoint 10 (Topik 54-56, 90 menit)

### Minggu 42: Topik 57, metode numerik (±10 jam)

- [ ] Sesi 1: `numerical_basics.py`
- [ ] Sesi 2: Soal 1 dan 2 (pembulatan, bisection)
- [ ] Sesi 3: Soal 3 dan 4 (Newton, dasar lembah)
- [ ] Sesi 4: Soal 5 dan 6 (interpolasi, Simpson)
- [ ] Sesi 5: Soal 7 (Gauss-Seidel)
- [ ] Sesi 6: Soal 8 (Runge-Kutta), lalu `--virus`
- [ ] Sesi 7: Soal 9 (integrasi adaptif, tantangan)
- [ ] Sesi 8: Soal 10 (bola yang dilempar, tantangan), lalu `--ball`
- [ ] Tantangan 42

### Minggu 43: Topik 58, graf dan pencarian cepat (±10 jam)

- [ ] Sesi 1: `graphs_basics.py`
- [ ] Sesi 2: Soal 1 (urutan mata kuliah)
- [ ] Sesi 3: Soal 2 dan 3 (union-find, kabel termurah)
- [ ] Sesi 4: Soal 4 (autocomplete), lalu `--type`
- [ ] Sesi 5: Soal 5 (KMP)
- [ ] Sesi 6: Soal 6 dan 7 (jumlah per blok, LRU)
- [ ] Sesi 7: Soal 8 (jalur kritis), lalu `--project`
- [ ] Sesi 8: Soal 9 dan 10 (matching, aliran, tantangan)
- [ ] Tantangan 43

### Minggu 44: Topik 59, model yang lebih baik (±9 jam)

- [ ] Sesi 1: `better_models_basics.py`, bagian 1-5
- [ ] Sesi 2: Soal 1 dan 2 (cross-validation)
- [ ] Sesi 3: Soal 3 dan 5 (grid search, early stopping)
- [ ] Sesi 4: Soal 4 (ridge)
- [ ] Sesi 5: `better_models_basics.py`, bagian 6-9, lalu Soal 6 (stump)
- [ ] Sesi 6: Soal 7 dan 8 (gradient boosting)
- [ ] Sesi 7: Soal 9 dan 10 (stacking, ya atau tidak, tantangan), lalu `--compare`
- [ ] Tantangan 44

### Minggu 45: Topik 60, belajar dari percobaan (±8 jam)

- [ ] Sesi 1: `trial_basics.py`, bagian 1-5
- [ ] Sesi 2: Soal 1 dan 2 (dunia robot, discount)
- [ ] Sesi 3: Soal 3 dan 4 (mencoba hal baru, Q-learning)
- [ ] Sesi 4: Soal 5 dan 6 (melatih robot), lalu `--watch`
- [ ] Sesi 5: `trial_basics.py`, bagian 6-7, lalu Soal 7 dan 8 (value iteration)
- [ ] Sesi 6: `trial_basics.py`, bagian 8-9, lalu Soal 9 dan 10 (tantangan), lalu `--nim`
- [ ] Tantangan 45
- [ ] Checkpoint 11 (Topik 57-60, 90 menit)

### Minggu 46: Topik 61, suara dan gambar (±9 jam)

- [ ] Sesi 1: `signals_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1 dan 2 (nada, kerasnya suara)
- [ ] Sesi 3: Soal 3 dan 4 (transformasi Fourier, filter)
- [ ] Sesi 4: Soal 5 (nomor telepon), lalu `--sound`
- [ ] Sesi 5: `signals_basics.py`, bagian 5-8, lalu Soal 6 dan 7 (kontras, memperkecil)
- [ ] Sesi 6: Soal 8 dan 9 (batas gelap-terang, menghitung benda, tantangan)
- [ ] Sesi 7: Soal 10 (JPEG, tantangan), lalu `--picture`
- [ ] Tantangan 46

### Minggu 47: Topik 62, data mining (±8 jam)

- [ ] Sesi 1: `mining_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (aturan belanja, kemiripan, titik aneh)
- [ ] Sesi 3: Soal 4 (Apriori), lalu `--canteen`
- [ ] Sesi 4: `mining_basics.py`, bagian 5-9, lalu Soal 5 (PageRank)
- [ ] Sesi 5: Soal 6 dan 7 (sidik jari teks), lalu `--copies`
- [ ] Sesi 6: Soal 8 (sampel adil)
- [ ] Sesi 7: Soal 9 dan 10 (DBSCAN, data tanpa akhir, tantangan)
- [ ] Tantangan 47

### Minggu 48: Topik 63, isi komputer (sistem operasi) (±8 jam)

- [ ] Sesi 1: `system_basics.py`, bagian 1, 2, dan 4
- [ ] Sesi 2: Soal 1, 2, dan 4 (paging, blok file, FIFO)
- [ ] Sesi 3: Soal 5 (aturan terbaik), lalu `--pages`
- [ ] Sesi 4: `system_basics.py`, bagian 5-7, lalu Soal 3 dan 6 (RAID, lengan disk)
- [ ] Sesi 5: Soal 7 (Hamming), lalu `--noise`
- [ ] Sesi 6: `system_basics.py`, bagian 3, 8, dan 9, lalu Soal 8 (banker's algorithm)
- [ ] Sesi 7: Soal 9 dan 10 (membagi memori, listrik padam, tantangan)
- [ ] Tantangan 48

### Minggu 49: Topik 64, optimasi (±9 jam)

- [ ] Sesi 1: `optimize_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (antrean, kue, kotak), lalu `--counters`
- [ ] Sesi 3: `optimize_basics.py`, bagian 5, lalu Soal 4 (sudut)
- [ ] Sesi 4: Soal 5 dan 8 (gudang ke toko, membagi tugas)
- [ ] Sesi 5: `optimize_basics.py`, bagian 7 dan 8, lalu Soal 6 dan 7, lalu `--route`
- [ ] Sesi 6: `optimize_basics.py`, bagian 6, lalu Soal 9 (simpleks, tantangan)
- [ ] Sesi 7: `optimize_basics.py`, bagian 10, lalu Soal 10 (branch and bound, tantangan)
- [ ] Tantangan 49
- [ ] Checkpoint 12 (Topik 61-64, 90 menit)

### Minggu 50: Topik 65, grafika komputer (±9 jam)

- [ ] Sesi 1: `graphics_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (garis, kurva, di dalam atau di luar)
- [ ] Sesi 3: Soal 4 dan 5 (koordinat barycentric, matriks)
- [ ] Sesi 4: `graphics_basics.py`, bagian 5-8, lalu Soal 6 dan 8 (clipping, perspektif), lalu `--cube`
- [ ] Sesi 5: Soal 9 (z-buffer, tantangan)
- [ ] Sesi 6: `graphics_basics.py`, bagian 9 dan 10, lalu Soal 7 (sinar dan bola)
- [ ] Sesi 7: Soal 10 (ray tracing, tantangan), lalu `--scene`
- [ ] Tantangan 50

### Minggu 51: Topik 66, desain program (±8 jam)

- [ ] Sesi 1: `design_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (strategy, state, composite)
- [ ] Sesi 3: `design_basics.py`, bagian 5-7, lalu Soal 4 (observer)
- [ ] Sesi 4: Soal 5 dan 6 (registry, undo), lalu `--bot`
- [ ] Sesi 5: `design_basics.py`, bagian 8 dan 9, lalu Soal 7 dan 8 (dependency injection, proxy)
- [ ] Sesi 6: `design_basics.py`, bagian 10 dan 11, lalu Soal 9 (middleware, tantangan)
- [ ] Sesi 7: Soal 10 (container, tantangan)
- [ ] Tantangan 51

### Minggu 52: Topik 67, program yang aman (±8 jam)

- [ ] Sesi 1: `safe_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (username, log, hak akses)
- [ ] Sesi 3: `safe_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (SQL, folder)
- [ ] Sesi 4: `safe_basics.py`, bagian 7-9, lalu Soal 6 dan 7 (komentar, unggahan)
- [ ] Sesi 5: Soal 8 (JSON dari luar)
- [ ] Sesi 6: `safe_basics.py`, bagian 10 dan 11, lalu Soal 9 (kalkulator, tantangan)
- [ ] Sesi 7: Soal 10 (pemindai, tantangan), lalu `--scan ..`
- [ ] Tantangan 52

### Minggu 53: Topik 68, mesin pencari (±8 jam)

- [ ] Sesi 1: `search_basics.py`, bagian 1-3
- [ ] Sesi 2: Soal 1, 2, dan 4 (index, AND/NOT, frasa)
- [ ] Sesi 3: `search_basics.py`, bagian 4 dan 5, lalu Soal 5 (kata dasar)
- [ ] Sesi 4: Soal 6 (BM25)
- [ ] Sesi 5: `search_basics.py`, bagian 6-8, lalu Soal 3, 7, dan 8 (kualitas, kompresi, nDCG)
- [ ] Sesi 6: `search_basics.py`, bagian 9-11, lalu Soal 9 (salah ketik, tantangan)
- [ ] Sesi 7: Soal 10 (snippet, tantangan), lalu `--search`
- [ ] Tantangan 53
- [ ] Checkpoint 13 (Topik 65-68, 90 menit)

### Minggu 54: Topik 69, isi dalam database (±9 jam)

- [ ] Sesi 1: `engine_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (halaman, zone map, hash join)
- [ ] Sesi 3: Soal 4 dan 5 (column store, Bloom filter)
- [ ] Sesi 4: `engine_basics.py`, bagian 5-8, lalu Soal 6 dan 7 (external merge, LSM tree)
- [ ] Sesi 5: Soal 8 (serializability)
- [ ] Sesi 6: `engine_basics.py`, bagian 9 dan 11, lalu Soal 9 (B-tree, tantangan) dan `--speed`
- [ ] Sesi 7: `engine_basics.py`, bagian 10, lalu Soal 10 (query planner, tantangan)
- [ ] Tantangan 54

### Minggu 55: Topik 70, peta dan geometri (±9 jam)

- [ ] Sesi 1: `maps_basics.py`, bagian 1-3
- [ ] Sesi 2: Soal 1, 2, dan 3 (jarak, luas, tile peta)
- [ ] Sesi 3: `maps_basics.py`, bagian 5-7, lalu Soal 4 dan 5 (geohash, titik terdekat di jalan)
- [ ] Sesi 4: Soal 6 (pagar, convex hull)
- [ ] Sesi 5: `maps_basics.py`, bagian 8 dan 9, lalu Soal 7 dan 8 (grid, menyederhanakan jalur)
- [ ] Sesi 6: `maps_basics.py`, bagian 10 dan 11, lalu Soal 9 (pasangan terdekat, tantangan)
- [ ] Sesi 7: Soal 10 (tempat menara, tantangan), lalu `--map`
- [ ] Tantangan 55

### Minggu 56: Topik 71, banyak komputer, satu jawaban (±9 jam)

- [ ] Sesi 1: `cluster_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (Lamport clock, vector clock, MapReduce)
- [ ] Sesi 3: `cluster_basics.py`, bagian 5-8, lalu Soal 4 dan 5 (consistent hashing, menggabungkan dua keranjang)
- [ ] Sesi 4: Soal 6 dan 7 (quorum, idempotency)
- [ ] Sesi 5: `cluster_basics.py`, bagian 9 dan 10, lalu Soal 8 (memilih pemimpin)
- [ ] Sesi 6: Soal 9 (replikasi log, tantangan), lalu `--cluster`
- [ ] Sesi 7: `cluster_basics.py`, bagian 11 dan 12, lalu Soal 10 (Merkle tree, tantangan)
- [ ] Tantangan 56

### Minggu 57: Topik 72, program untuk manusia (±9 jam)

- [ ] Sesi 1: `people_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (kontras, System Usability Scale, keystroke-level model)
- [ ] Sesi 3: `people_basics.py`, bagian 5-7, lalu Soal 4 dan 5 (teks untuk manusia, LIX)
- [ ] Sesi 4: Soal 6 (hukum Fitts)
- [ ] Sesi 5: `people_basics.py`, bagian 8 dan 9, lalu Soal 7 dan 8 (urutan keyboard, card sorting)
- [ ] Sesi 6: `people_basics.py`, bagian 10, lalu Soal 9 (checker aksesibilitas, tantangan) dan `--check`
- [ ] Sesi 7: `people_basics.py`, bagian 11 dan 12, lalu Soal 10 (pemotongan baris, tantangan)
- [ ] Tantangan 57
- [ ] Checkpoint 14 (Topik 69-72, 90 menit)

### Minggu 58: Topik 73, membuat game (±9 jam)

- [ ] Sesi 1: `game_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (langkah waktu tetap, lompatan, tabrakan kotak)
- [ ] Sesi 3: `game_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (dinding, kamera)
- [ ] Sesi 4: `game_basics.py`, bagian 7-9, lalu Soal 6 dan 8 (tile map, state machine) dan `--play`
- [ ] Sesi 5: Soal 7 (flow field)
- [ ] Sesi 6: `game_basics.py`, bagian 10, lalu Soal 9 (match three, tantangan)
- [ ] Sesi 7: `game_basics.py`, bagian 11 dan 12, lalu Soal 10 (balok jatuh, tantangan)
- [ ] Tantangan 58

### Minggu 59: Topik 74, sensor dan perangkat kecil (±8 jam)

- [ ] Sesi 1: `sensor_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (ADC, debouncing, baterai)
- [ ] Sesi 3: `sensor_basics.py`, bagian 5-7, lalu Soal 4 dan 5 (hysteresis, median filter)
- [ ] Sesi 4: Soal 6 (topic MQTT)
- [ ] Sesi 5: `sensor_basics.py`, bagian 8 dan 9, lalu Soal 7 dan 8 (Kalman filter, PID) dan `--room`
- [ ] Sesi 6: `sensor_basics.py`, bagian 10, lalu Soal 9 (deteksi puncak, tantangan)
- [ ] Sesi 7: `sensor_basics.py`, bagian 11 dan 12, lalu Soal 10 (waktu bangun, tantangan)
- [ ] Tantangan 59

### Minggu 60: Topik 75, proyek software (±8 jam)

- [ ] Sesi 1: `project_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (PERT, velocity, burndown)
- [ ] Sesi 3: `project_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (semantic versioning)
- [ ] Sesi 4: `project_basics.py`, bagian 7-9, lalu Soal 6, 7, dan 8 (hukum Little, bus factor, risiko)
- [ ] Sesi 5: `project_basics.py`, bagian 10, lalu Soal 9 (Monte Carlo, tantangan) dan `--forecast` dengan proyek kelompokmu sendiri
- [ ] Sesi 6: `project_basics.py`, bagian 11 dan 12, lalu Soal 10 (three-way merge, tantangan)
- [ ] Tantangan 60

### Minggu 61: Topik 76, penelitian untuk Tugas Akhir (±8 jam)

- [ ] Sesi 1: `research_basics.py`, bagian 1-5
- [ ] Sesi 2: Soal 1, 2, dan 3 (ukuran sampel, pertanyaan terbalik, membersihkan survei)
- [ ] Sesi 3: Soal 4 (sampel berstrata)
- [ ] Sesi 4: `research_basics.py`, bagian 6-8, lalu Soal 5, 6, dan 7 (alpha, kappa, Holm) dan `--survey`
- [ ] Sesi 5: `research_basics.py`, bagian 11, lalu Soal 8 (daftar pustaka)
- [ ] Sesi 6: `research_basics.py`, bagian 9 dan 10, lalu Soal 9 (balanced Latin square, tantangan)
- [ ] Sesi 7: Soal 10 (snowballing, tantangan), lalu `research_basics.py`, bagian 12
- [ ] Tantangan 61
- [ ] Checkpoint 15 (Topik 73-76, 90 menit)

### Minggu 62: Topik 77, menjalankan toko (±8 jam)

- [ ] Sesi 1: `shop_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (barcode, pajak, promo)
- [ ] Sesi 3: `shop_basics.py`, bagian 5-6, lalu Soal 4 dan 5 (pembukuan, stok) dan `--day`
- [ ] Sesi 4: `shop_basics.py`, bagian 7-8, lalu Soal 6 dan 7 (pemesanan, pinjaman)
- [ ] Sesi 5: `shop_basics.py`, bagian 9, lalu Soal 8 (siapa yang sudah membayar)
- [ ] Sesi 6: `shop_basics.py`, bagian 10, lalu Soal 9 (satu transfer, banyak tagihan, tantangan)
- [ ] Sesi 7: `shop_basics.py`, bagian 11 dan 12, lalu Soal 10 (memilih pemasok, tantangan)
- [ ] Tantangan 62

### Minggu 63: Topik 78, pemodelan dan simulasi (±8 jam)

- [ ] Sesi 1: `simulation_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (dadu, roda, epidemi)
- [ ] Sesi 3: `simulation_basics.py`, bagian 5, lalu Soal 4 dan 6 (Game of Life, lalu lintas)
- [ ] Sesi 4: `simulation_basics.py`, bagian 6, lalu Soal 5 dan 8 (antrean, stok) dan `--world`
- [ ] Sesi 5: `simulation_basics.py`, bagian 9 dan 10, lalu Soal 7 dan 9 (Markov chain, mencari putaran)
- [ ] Sesi 6: `simulation_basics.py`, bagian 7 dan 8, lalu Soal 10 (ruang gawat darurat, tantangan)
- [ ] Sesi 7: `simulation_basics.py`, bagian 11 dan 12, lalu mulai tantangan minggu ini
- [ ] Tantangan 63

### Minggu 64: Topik 79, sistem pendukung keputusan (±8 jam)

- [ ] Sesi 1: `decision_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (Pareto, SAW, WP)
- [ ] Sesi 3: `decision_basics.py`, bagian 5, lalu Soal 4 (TOPSIS)
- [ ] Sesi 4: `decision_basics.py`, bagian 6 dan 7, lalu Soal 5 dan 6 (AHP) dan `--laptop`
- [ ] Sesi 5: `decision_basics.py`, bagian 8 dan 9, lalu Soal 7 dan 8 (penyesalan, pohon keputusan)
- [ ] Sesi 6: `decision_basics.py`, bagian 10, lalu Soal 9 (sensitivitas, tantangan)
- [ ] Sesi 7: `decision_basics.py`, bagian 11 dan 12, lalu Soal 10 (knapsack, tantangan)
- [ ] Tantangan 64

### Minggu 65: Topik 80, salah ketik, salinan, dan DNA (±8 jam)

- [ ] Sesi 1: `compare_basics.py`, bagian 1-3
- [ ] Sesi 2: Soal 1, 2, dan 3 (perbedaan, untai kedua, pencarian dengan salah ketik)
- [ ] Sesi 3: `compare_basics.py`, bagian 4 dan 5, lalu Soal 4 dan 5 (edit distance, koreksi ejaan)
- [ ] Sesi 4: `compare_basics.py`, bagian 6 dan 7, lalu Soal 6 dan 7 (protein, plagiarisme)
- [ ] Sesi 5: `compare_basics.py`, bagian 8, lalu Soal 8 (potongan terpanjang)
- [ ] Sesi 6: `compare_basics.py`, bagian 9, lalu Soal 9 (diff, tantangan) dan `--diff`
- [ ] Sesi 7: `compare_basics.py`, bagian 10 dan 11, lalu Soal 10 (surat yang sobek, tantangan)
- [ ] Tantangan 65
- [ ] Checkpoint 16 (Topik 77-80, 90 menit)

### Minggu 66: Topik 81, keputusan bersama yang adil (±8 jam)

- [ ] Sesi 1: `fair_basics.py`, bagian 1-3, lalu Soal 1 dan 2 (cara biasa, poin)
- [ ] Sesi 2: `fair_basics.py`, bagian 8, lalu Soal 3 (Nash equilibrium)
- [ ] Sesi 3: `fair_basics.py`, bagian 4 dan 5, lalu Soal 4 dan 5 (duel, satu per satu)
- [ ] Sesi 4: `fair_basics.py`, bagian 6 dan 7, lalu Soal 6 dan 7 (kursi, Elo)
- [ ] Sesi 5: `fair_basics.py`, bagian 9, lalu Soal 8 (pasangan yang stabil)
- [ ] Sesi 6: `fair_basics.py`, bagian 10, lalu Soal 9 (patungan taksi, tantangan)
- [ ] Sesi 7: `fair_basics.py`, bagian 11 dan 12, lalu Soal 10 (turnamen, tantangan) dan `--lunch`
- [ ] Tantangan 66

### Minggu 67: Topik 82, tanggal dan waktu (±7 jam)

- [ ] Sesi 1: `time_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (panjang bulan, "3 jam lalu", umur)
- [ ] Sesi 3: `time_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (nomor hari, weton) dan coba `--born`
- [ ] Sesi 4: Soal 6 (menambah bulan), lalu `time_basics.py`, bagian 9, dan Soal 7 (hari kerja)
- [ ] Sesi 5: `time_basics.py`, bagian 7 dan 8, lalu Soal 8 (zona waktu)
- [ ] Sesi 6: `time_basics.py`, bagian 10, lalu Soal 9 (Selasa kedua, tantangan)
- [ ] Sesi 7: `time_basics.py`, bagian 11 dan 12, lalu Soal 10 (jadwal kosong, tantangan)
- [ ] Tantangan 67

### Minggu 68: Topik 83, menguji sampai rusak (±8 jam)

- [ ] Sesi 1: `break_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (batas, kombinasi, flaky)
- [ ] Sesi 3: `break_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (aturan, lama melawan baru)
- [ ] Sesi 4: `break_basics.py`, bagian 7, lalu Soal 6 (mengecilkan)
- [ ] Sesi 5: `break_basics.py`, bagian 8, lalu Soal 7 (tes mana dulu)
- [ ] Sesi 6: `break_basics.py`, bagian 9, lalu Soal 8 (model checking)
- [ ] Sesi 7: `break_basics.py`, bagian 10 dan 11, lalu Soal 9 dan 10 (mutation testing, tantangan) dan `--hunt`
- [ ] Tantangan 68

### Minggu 69: Topik 84, bahasa Indonesia untuk komputer (±8 jam)

- [ ] Sesi 1: `indonesian_basics.py`, bagian 1-3, lalu Soal 1 dan 2 (anak2, dirumah)
- [ ] Sesi 2: `indonesian_basics.py`, bagian 4 dan 5, lalu Soal 3 dan 4 (harga, kalimat)
- [ ] Sesi 3: `indonesian_basics.py`, bagian 6, lalu Soal 5 (suku kata)
- [ ] Sesi 4: `indonesian_basics.py`, bagian 7 dan 8, lalu Soal 6 dan 7 (terbilang dan kebalikannya)
- [ ] Sesi 5: `indonesian_basics.py`, bagian 9, lalu Soal 8 (awalan me-)
- [ ] Sesi 6: `indonesian_basics.py`, bagian 10, lalu Soal 9 (kata dasar, tantangan)
- [ ] Sesi 7: `indonesian_basics.py`, bagian 11 dan 12, lalu Soal 10 (menebak bahasa, tantangan) dan `--read`
- [ ] Tantangan 69
- [ ] Checkpoint 17 (Topik 81-84, 90 menit)

### Minggu 70: Topik 85, program yang membuat karya (±8 jam)

- [ ] Sesi 1: `art_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (bintang, ritme, cermin)
- [ ] Sesi 3: `art_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (tanaman, kura-kura)
- [ ] Sesi 4: `art_basics.py`, bagian 7, lalu Soal 6 (ke halaman)
- [ ] Sesi 5: `art_basics.py`, bagian 8 dan 9, lalu Soal 7 dan 8 (cerita)
- [ ] Sesi 6: `art_basics.py`, bagian 10, lalu Soal 9 (pegunungan, tantangan)
- [ ] Sesi 7: `art_basics.py`, bagian 11 dan 12, lalu Soal 10 (labirin, tantangan) dan `--draw`
- [ ] Tantangan 70

### Minggu 71: Topik 86, komputer di dalam komputer (±9 jam)

- [ ] Sesi 1: `machine_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (stack, assembler, verifier)
- [ ] Sesi 3: `machine_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (label, mesinnya)
- [ ] Sesi 4: `machine_basics.py`, bagian 7 dan 9, lalu Soal 6 dan 7 (compiler, optimizer)
- [ ] Sesi 5: `machine_basics.py`, bagian 11, lalu Soal 8 (membuang sampah)
- [ ] Sesi 6: `machine_basics.py`, bagian 8, lalu Soal 9 (if dan while, tantangan) dan `--show`
- [ ] Sesi 7: `machine_basics.py`, bagian 10 dan 12, lalu Soal 10 (fungsi, tantangan)
- [ ] Tantangan 71

### Minggu 72: Topik 87, pesan rahasia (±9 jam)

- [ ] Sesi 1: `secret_basics.py`, bagian 1-3, lalu Soal 1 dan 2 (Caesar dan cara membongkarnya)
- [ ] Sesi 2: `secret_basics.py`, bagian 4 dan 5, lalu Soal 3 dan 4 (janji, Vigenere)
- [ ] Sesi 3: `secret_basics.py`, bagian 6 dan 7, lalu Soal 5 dan 6 (rahasia sempurna, rahasia di depan umum)
- [ ] Sesi 4: `secret_basics.py`, bagian 8, lalu Soal 7 (kode authenticator)
- [ ] Sesi 5: `secret_basics.py`, bagian 9, lalu Soal 8 (angka acak yang bisa ditebak)
- [ ] Sesi 6: `secret_basics.py`, bagian 10, lalu Soal 9 (membagi rahasia, tantangan)
- [ ] Sesi 7: `secret_basics.py`, bagian 11 dan 12, lalu Soal 10 (membongkar Vigenere, tantangan) dan `--crack`
- [ ] Tantangan 72

### Minggu 73: Topik 88, git dari dalam (±9 jam)

- [ ] Sesi 1: `inside_basics.py`, bagian 1, 2, 4, dan 5
- [ ] Sesi 2: Soal 1 dan 2 (nama isi, riwayat)
- [ ] Sesi 3: `inside_basics.py`, bagian 6 dan 7, lalu Soal 3, 4, dan 5 (rejected, status, ahead dan behind)
- [ ] Sesi 4: `inside_basics.py`, bagian 8 dan 9, lalu Soal 6 dan 7 (merge base, three-way merge)
- [ ] Sesi 5: `inside_basics.py`, bagian 11, lalu Soal 8 (.gitignore)
- [ ] Sesi 6: `inside_basics.py`, bagian 3, lalu Soal 9 (nama folder, tantangan) dan `--look`
- [ ] Sesi 7: `inside_basics.py`, bagian 10 dan 12, lalu Soal 10 (konflik, tantangan)
- [ ] Tantangan 73
- [ ] Checkpoint 18 (Topik 85-88, 90 menit)

### Minggu 74: Topik 89, cara browser berpikir (±9 jam)

- [ ] Sesi 1: `browser_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, dan 3 (specificity, baris, margin)
- [ ] Sesi 3: `browser_basics.py`, bagian 5 dan 6, lalu Soal 4 dan 5 (link, tag)
- [ ] Sesi 4: `browser_basics.py`, bagian 7 dan 8, lalu Soal 6 dan 7 (tree, cascade) dan `--open`
- [ ] Sesi 5: `browser_basics.py`, bagian 9, lalu Soal 8 (box model)
- [ ] Sesi 6: `browser_basics.py`, bagian 10, lalu Soal 9 (flex, tantangan)
- [ ] Sesi 7: `browser_basics.py`, bagian 11 dan 12, lalu Soal 10 (selector, tantangan)
- [ ] Tantangan 74

### Minggu 75: Topik 90, program yang membaca program (±9 jam)

- [ ] Sesi 1: `reader_basics.py`, bagian 1-5
- [ ] Sesi 2: Soal 1, 2, dan 3 (isi program, pemanggilan, function panjang)
- [ ] Sesi 3: `reader_basics.py`, bagian 6 dan 7, lalu Soal 4 dan 5 (import, complexity)
- [ ] Sesi 4: `reader_basics.py`, bagian 8, lalu Soal 6 (jebakan)
- [ ] Sesi 5: `reader_basics.py`, bagian 9, lalu Soal 7 dan 8 (kode mati) dan `--read` dengan salah satu filemu
- [ ] Sesi 6: `reader_basics.py`, bagian 10, lalu Soal 9 (ganti nama, tantangan)
- [ ] Sesi 7: `reader_basics.py`, bagian 11 dan 12, lalu Soal 10 (salinan, tantangan)
- [ ] Tantangan 75

### Minggu 76: Topik 91, spreadsheet buatan sendiri (±10 jam)

- [ ] Sesi 1: `sheet_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, 3, dan 4 (nama sel, input, range)
- [ ] Sesi 3: `sheet_basics.py`, bagian 5 dan 6, lalu Soal 5 dan 6 (memotong rumus, tanda `$`)
- [ ] Sesi 4: `sheet_basics.py`, bagian 7 dan 8, lalu Soal 7 dan 8 (function, sel yang dibutuhkan)
- [ ] Sesi 5: `sheet_basics.py`, bagian 9 dan 10, lalu Soal 9 (kalkulator, tantangan)
- [ ] Sesi 6: `sheet_basics.py`, bagian 11 dan 12, lalu Soal 10 (urutan perhitungan, tantangan)
- [ ] Sesi 7: `--open`: buat lembar anggaran bulananmu sendiri
- [ ] Tantangan 76

### Minggu 77: Topik 92, menjaga tetap berjalan (±8 jam)

- [ ] Sesi 1: `running_basics.py`, bagian 1-4
- [ ] Sesi 2: Soal 1, 2, 3, dan 4 (log, p95, menit sunyi)
- [ ] Sesi 3: `running_basics.py`, bagian 5-7, lalu Soal 5, 6, dan 7 (kelompok error, alarm, cadangan)
- [ ] Sesi 4: `running_basics.py`, bagian 8, lalu Soal 8 (mencari tersangka) dan `--watch`
- [ ] Sesi 5: `running_basics.py`, bagian 9, lalu Soal 9 (trace, tantangan)
- [ ] Sesi 6: `running_basics.py`, bagian 10-12, lalu Soal 10 (circuit breaker, tantangan)
- [ ] Tantangan 77
- [ ] Checkpoint 19 (Topik 89-92, 90 menit)

### Minggu 78: Topik 93, QR code buatan sendiri (±9 jam)

- [ ] Sesi 1: `qr_basics.py`, bagian 1-3, lalu Soal 1 dan 2 (ukuran, bit)
- [ ] Sesi 2: `qr_basics.py`, bagian 4-6, lalu Soal 3 (perkalian aneh)
- [ ] Sesi 3: Soal 4 dan 5 (pembagi dan angka pemeriksa)
- [ ] Sesi 4: `qr_basics.py`, bagian 7-9, lalu Soal 6, 7, dan 8 (mata, zigzag, mask)
- [ ] Sesi 5: `qr_basics.py`, bagian 10, lalu Soal 9 (poin minus, tantangan)
- [ ] Sesi 6: `qr_basics.py`, bagian 11-12, lalu Soal 10 (label, tantangan) dan `--make`
- [ ] Tantangan 78

## Tantangan mingguan: dari file kosong

Checker melatih fungsi per fungsi. Tantangan ini melatih hal lain: membuat program utuh dari nol. Simpan di folder baru `python/challenges`, mulai dari file kosong, dan jangan membuka jawaban lama. Waktu: 45-60 menit per tantangan.

Sebelum menulis kode, tulis dulu 3-6 komentar berisi langkah-langkahnya.

| # | Buat apa | Selesai kalau |
|:-:|---|---|
| 1 | `canteen.py`: kasir kantin. Menu dan harga di dict; pembeli memilih makanan dan jumlah sampai mengetik `done`; diskon 10% mulai total 50000 | total tepat 50000 dapat diskon, 49999 tidak; makanan yang tidak ada dan jumlah `abc` atau `-1` tidak membuat crash |
| 2 | `tasks.py`: daftar tugas dengan deadline, disimpan di JSON. Menu: tambah, lihat (urut deadline), selesai, keluar | setelah program dibuka ulang, tugasnya masih ada; tanggal `2026-13-01` ditolak |
| 3 | `expenses.py`: pengeluaran di SQLite. Menu: tambah, total per kategori, 3 pengeluaran terbesar | semua nilai masuk lewat `?`; total per kategori cocok dengan hitunganmu di kertas |
| 4 | `my_data.py`: buat CSV berisi data nyatamu (minimal 14 baris, misalnya jam tidur dan jam belajar), lalu baca dengan pandas dan buat 2 grafik | setiap grafik punya judul, label sumbu, dan satu kalimat kesimpulan. Repo ini publik: jangan push file datanya kalau isinya pribadi |
| 5 | `birthday.py`: simulasi peluang minimal dua orang di satu kelas berulang tahun di hari yang sama, untuk kelas berisi 10, 23, 30, dan 40 orang | 23 orang memberi sekitar 0.51 dan 30 orang sekitar 0.71 |
| 6 | `clean_again.py`: buat CSV kecil yang sengaja berantakan (10 baris), lalu bersihkan tanpa melihat Topik 18 | baris ganda, nilai mustahil, dan data kosong hilang; file aslinya tidak berubah |
| 7 | `line_fit.py`: buat 50 titik di sekitar garis `y = 3x + 5` dengan sedikit noise. Cari `w` dan `b` dengan gradient descent buatanmu, lalu dengan `LinearRegression` | kedua cara memberi hasil hampir sama, dekat 3 dan 5 |
| 8 | `cancer.py`: data medis sungguhan. `from sklearn.datasets import load_breast_cancer`, lalu `data = load_breast_cancer(as_frame=True)`; tabelnya di `data.data`, labelnya di `data.target` | recall untuk tumor ganas di atas 0.9 pada data test. Hati-hati: di data ini `0` = ganas, jadi balik dulu labelnya |
| 9 | `REPORT.md` untuk proyek akhir: masalah, data, cara, hasil, batasan, dan satu grafik | orang yang tidak bisa Python paham isinya dalam 2 menit |
| 10 | `test_canteen.py`: test dengan `unittest` untuk kasir dari Tantangan 1. Pindahkan dulu perhitungan diskonnya ke satu fungsi | ada test untuk total 49999, 50000, dan 0; kalau `>=` kamu ubah menjadi `>`, minimal satu test gagal |
| 11 | `friends.py`: jaringan pertemanan di dict (nama -> list teman). Cari berapa langkah dari satu orang ke orang lain dengan BFS | diri sendiri = 0, teman langsung = 1, orang yang tidak terhubung memberi pesan, bukan crash |
| 12 | `wine.py`: `from sklearn.datasets import load_wine`, lalu `data = load_wine(as_frame=True)`. Kelompokkan `data.data` menjadi 3 cluster, dengan dan tanpa skala. Bandingkan dengan jenis aslinya memakai `pd.crosstab(labels, data.target)` | jumlahkan angka terbesar di setiap baris tabelnya: sekitar 125 dari 178 tanpa skala, dan lebih dari 165 dengan skala |
| 13 | `find_topic.py`: mesin pencari untuk repo ini. Baca semua file dengan `Path("..").glob("*/README.md")` dan `read_text(encoding="utf-8")`, lalu tampilkan 3 topik teratas untuk sebuah pertanyaan | `confusion matrix` memberi Topik 21 di urutan pertama, `learning rate` memberi Topik 19 |
| 14 | `moons.py`: `from sklearn.datasets import make_moons`, lalu `X, y = make_moons(n_samples=400, noise=0.2, random_state=0)`. Latih `LogisticRegression` dan network buatanmu dari Topik 27 (16 neuron, rate 0.5, 3000 epoch) | pada data test, network-mu minimal sebagus model logistik, dan biasanya lebih baik (sekitar 0.97 dibanding 0.93) |
| 15 | Presentasi 3 menit tentang pengenal angkamu, direkam dengan HP. Tunjukkan program yang membaca gambarmu sendiri, dan satu gambar yang salah dibaca | kamu bisa menjelaskan kenapa ia salah, tanpa membaca catatan |
| 16 | `task_server.py`: daftar tugas dari Tantangan 2 sebagai website. `GET /` menampilkan tabel tugas dan form, `POST /add` menambah tugas ke file JSON. Untuk form tanpa JavaScript, tulis `<form method="post" action="/add">`; isinya datang sebagai `name=value&...`, jadi baca dengan `parse_qs` | tugas bernama `<b>tes</b>` tampil apa adanya, tidak menjadi tebal; tugas kosong ditolak dengan status 400; setelah server dinyalakan ulang, tugasnya masih ada |
| 17 | `read_cnn.py`: ambil susunan layer CNN dari proyek yang pernah kamu buat, atau dari sebuah tutorial. Tulis layer-nya sebagai list, lalu cetak bentuk dan jumlah bobot setiap layer dengan `summary` buatanmu. `Dropout` tidak mengubah apa pun; untuk `padding="same"`, ukurannya tetap | hasilnya sama dengan `model.summary()`; kamu bisa menjelaskan fungsi setiap layer dalam satu kalimat, dan layer mana yang paling banyak bobotnya |
| 18 | `course_checker.py`: ambil 5 soal Aljabar Linier dari kuliah atau buku. Kerjakan dengan tangan, tulis soal dan jawabanmu di sebuah dict, lalu periksa semuanya dengan fungsi buatanmu (determinan, perkalian matriks, sistem persamaan) | program mencetak benar atau salah untuk setiap soal; satu jawaban yang sengaja kamu salahkan ketahuan; sistem tanpa solusi tunggal tidak membuat crash |
| 19 | `review_reader.py`: tulis 20 ulasan sendiri dalam bahasa sehari-hari, setengahnya memakai "tidak" atau "tapi", lalu uji model `train_sentiment` yang dilatih dengan `reviews.csv`. Setelah itu, gabungkan "tidak" dengan kata berikutnya (`tidak_enak`) sebelum training dan ujian, lalu bandingkan | ada tabel berisi akurasi sebelum dan sesudah, per jenis ulasan; kamu bisa menjelaskan kenapa "tapi" masih sulit |
| 20 | `project_check.md`: bedah satu proyek machine learning lamamu, tanpa menjalankannya. Tulis dalam kata-katamu sendiri: apa datanya, dari mana labelnya, bagaimana datanya dibagi, apa arti setiap langkah, dan apa skornya. Lalu jawab lima pertanyaan di `sentiment_basics.py` bagian 11 (untuk proyek gambar, lewati yang tentang stop word) | seorang teman paham proyekmu tanpa membuka kodenya; ada minimal satu kelemahan yang kamu temukan, dan cara memperbaikinya |
| 21 | `club.py`: rancang database untuk sebuah UKM atau himpunan: anggota, kegiatan, dan siapa hadir di kegiatan mana. Gambar tabelnya di kertas dulu, lalu buat dengan aturan yang menolak data ngawur, isi dengan 10 anggota dan 5 kegiatan rekaan, dan jawab 3 pertanyaan dengan SQL (salah satunya dengan window function) | mencatat kehadiran yang sama dua kali ditolak database, bukan oleh `if` di Python; anggota yang tidak pernah hadir muncul di laporan dengan angka 0 |
| 22 | `twenty_questions.py`: program menebak hewan yang kamu pikirkan dengan pertanyaan ya/tidak. Isi 12 hewan dengan 6 ciri (0 atau 1) di sebuah tabel, bangun pohonnya dengan `build_tree` dari Topik 35, lalu ajukan pertanyaannya dengan `input()` | setiap hewan di tabel ditebak dengan benar; jumlah pertanyaannya paling banyak 6; dua hewan dengan ciri yang sama persis tidak membuat program crash |
| 23 | `emergency_room.py`: antrean IGD. Menu: pasien baru (nama dan prioritas 1-5), panggil berikutnya, lihat jumlah yang menunggu. Pakai `heapq` | prioritas 1 selalu dipanggil dulu; dua pasien dengan prioritas sama dipanggil sesuai urutan datang (tips: simpan juga nomor urutnya di tuple); memanggil saat antrean kosong memberi pesan |
| 24 | `find_text.py`: alat pencari. `python find_text.py FOLDER POLA` menampilkan nama file, nomor baris, dan barisnya untuk setiap file `.py` di folder itu, dengan `argparse`, `rglob`, dan `re.search` | `python find_text.py .. "def \w+_unsolved"` tidak crash; pola yang salah seperti `"("` memberi pesan yang jelas (`re.error`); file yang bukan UTF-8 dilewati |
| 25 | Tambahkan satu kolom baru ke aplikasi tugasmu, misalnya prioritas atau catatan, di ketiga lapisan: database, API, dan halaman | tugas lama masih ada setelah perubahan; nilai yang salah ditolak API dengan status 400, juga kalau dikirim tanpa halaman |
| 26 | `canteen_calendar.py`: kalahkan model di Topik 41 tanpa model. Libur semester di data kantin: 22 Desember 2025 sampai 8 Februari 2026, dan 29 Juni sampai 23 Agustus 2026. Ramal setiap hari dengan rata-rata 4 hari kuliah terakhir dengan nama hari yang sama; hari libur dan hari tutup tidak dihitung | rata-rata error di 112 hari terakhir lebih kecil dari `last_week` (12.4); hasil yang wajar sekitar 10. Kamu bisa menjelaskan kenapa rata-rata 4 minggu lebih baik dari 1 minggu |
| 27 | `my_taste.py`: tambahkan dirimu ke data Topik 42. Beri rating untuk 8 menu di `canteen_ratings.csv` (di dalam program, bukan di file-nya), lalu tampilkan 5 rekomendasi. Untuk setiap rekomendasi, tulis alasannya: nama tetangga paling mirip yang memberi nilai tinggi untuk menu itu | tidak ada menu yang sudah kamu nilai; alasannya cocok dengan datanya; kamu mengubah satu rating dari 5 menjadi 1 dan bisa menjelaskan apa yang berubah |
| 28 | `mini_learn.py`: library machine learning milikmu sendiri. Class abstrak `Model`, lalu `NearestModel` (jawaban dari baris training yang paling dekat) dan sebuah scaler dengan `fit` dan `transform`, digabung dengan `Pipeline` buatanmu | `NearestModel().fit(X, y).predict(X)` memberi tepat `y` kalau semua baris berbeda; class turunan `Model` tanpa `predict` tidak bisa dibuat objeknya; mengganti model di `Pipeline` hanya mengubah satu baris |
| 29 | `more_steps.py`: tambahkan dua operasi baru ke autograd Topik 44, yaitu `tanh` dan `exp` (dengan `math`), lalu latih network dengan `tanh` sebagai ganti `relu` pada data cincin | slope kedua operasi sama dengan hasil `slope(...)` di 5 angka berbeda, sampai 4 desimal; kamu mencatat loss akhir `relu` dan `tanh` dengan seed yang sama |
| 30 | `did_you_mean.py`: pemeriksa ejaan. Program membaca sebuah file teks, membandingkan setiap kata dengan daftar kata buatanmu (minimal 50 kata), dan untuk kata yang tidak dikenal menampilkan maksimal 3 kata terdekat menurut `edit_distance` | kata yang benar tidak pernah dilaporkan; `baksoo` memberi saran `bakso`; kata yang jauh dari semua kata (jarak lebih dari 2) tidak diberi saran |
| 31 | `is_it_better.py`: bandingkan dua model dari Topik 21 pada data test yang sama. Hitung bootstrap interval 95% untuk SELISIH akurasinya (setiap kali ambil baris test yang sama untuk kedua model), lalu tulis satu kalimat kesimpulan | kalau kedua modelnya sama persis, intervalnya tepat 0 sampai 0; kesimpulanmu menyebut apakah 0 ada di dalam interval |
| 32 | `what_is_it.py`: baca 8 byte pertama setiap file di folder Downloads (hanya membaca!), lalu tebak jenisnya dari byte itu, bukan dari namanya: PNG, JPG, PDF, ZIP, atau tidak dikenal | file .docx dikenali sebagai ZIP, dan PNG yang salinannya kamu ganti nama menjadi .txt tetap dikenali sebagai PNG |
| 33 | `chat.py`: server dan client chat di PC-mu sendiri (`127.0.0.1`). Kedua sisi memakai `LineReader`, dan nama yang sudah dipakai ditolak | pesan berisi "é" yang dikirim byte demi byte tetap tiba utuh, dan server tidak berhenti saat sebuah client tiba-tiba ditutup |
| 34 | `chat_many.py`: ubah server chat dari Tantangan 33 supaya melayani 5 client sekaligus, satu thread per client, dengan lock untuk daftar bersama | 5 client yang mengirim 100 pesan bersamaan: semua 500 pesan tercatat, tidak ada yang hilang atau dobel |
| 35 | `gambar.kopi`: tulis program Kopi yang mencetak segitiga dari `*` setinggi 5 baris, dengan fungsi `ulang(teks, n)` | baris ke-1 berisi 1 bintang, baris ke-5 berisi 9 bintang, dan segitiganya simetris |
| 36 | `periksa_model.py`: ambil model dari Topik 22, hitung AUC dan recall untuk mahasiswa yang bekerja dan yang tidak, lalu tulis kesimpulannya dalam tiga kalimat | angkanya dihitung dari baris yang belum dilihat model, dan jumlah mahasiswa setiap kelompok ikut ditulis |
| 37 | `sistem_pakar.py`: tulis minimal 8 aturan tentang sesuatu yang kamu kuasai (motor, laptop, tanaman), tanyakan gejalanya lewat `input()`, dan tampilkan 3 dugaan teratas | jawaban yang bukan angka tidak membuat programnya crash, dan setiap dugaan menampilkan gejala yang mendukungnya |
| 38 | `bersihkan.py`: ambil satu spreadsheet asli milikmu (pengeluaran, absensi, nilai), ekspor ke CSV, bersihkan dengan fungsimu, dan simpan hasilnya sebagai file baru | file aslinya tidak berubah, dan programnya mencetak daftar sel yang harus ditanyakan ke seseorang |
| 39 | Pilih satu program lamamu (misalnya `tasks.py` dari Tantangan 2) dan jadikan proyek dengan `make_project`: pengaturan di TOML, file log, dan perintah `add`, `list`, `done` | berjalan dengan `python -m`, perintah yang salah menghasilkan exit code selain 0, dan minimal 3 tes lolos |
| 40 | `jadwal_ujian.py`: baca mata kuliah dan mahasiswanya dari sebuah dict, lalu bagi ujiannya ke sesi sesedikit mungkin dengan `color_map` | tidak ada mahasiswa yang punya dua ujian di sesi yang sama, dan mata kuliah tanpa peserta tidak membuat program crash |
| 41 | `mesin_minuman.py`: mesin penjual minuman sebagai automata. State-nya jumlah uang yang sudah masuk, hurufnya koin 500 dan 1000, harganya 2000 | `accepts` menerima `["1000", "500", "500"]`, menolak uang yang kurang, dan uang lebih membawa ke state kembalian |
| 42 | `kopi.py`: secangkir kopi 90 derajat di ruangan 25 derajat. Hitung suhunya setiap 5 menit dengan `runge_kutta`, lalu cari menit saat suhunya tepat 60 derajat dengan `find_root` | dengan perubahan `-0.05 * (suhu - 25)` per menit, jawabannya sama dengan rumus `math.log(65 / 35) / 0.05`, yaitu kira-kira 12,38 menit |
| 43 | `rencana_semester.py`: tulis mata kuliahmu dan prasyaratnya ke sebuah dict, lalu bagi ke semester: setiap semester maksimal 6 mata kuliah, dan prasyaratnya selalu di semester sebelumnya | tidak ada mata kuliah yang muncul sebelum atau bersamaan dengan prasyaratnya, dan prasyarat yang melingkar menghasilkan pesan yang jelas |
| 44 | `cari_pengaturan.py`: pakai `boost` dan `grid_search` buatanmu untuk mencari jumlah putaran dan rate terbaik pada data dari proyek Topik 22 atau dataset lain, dengan `cross_error` sebagai nilainya | error akhirnya diukur satu kali pada data tes yang belum pernah dipakai, dan dibandingkan dengan model yang selalu menebak rata-rata |
| 45 | `labirin_kunci.py`: buat dunia di mana robot harus mengambil kunci `K` dulu sebelum pintu `D` bisa dilewati. Tempat robot sekarang adalah tuple (baris, kolom, punya kunci), dan ia belajar dengan Q-learning | robotnya menemukan jalan terpendek lewat kunci, dan tanpa kunci ia tidak bisa melewati pintunya |
| 46 | `hitung_benda.py`: foto beberapa koin atau biji di atas kertas polos, baca dengan `matplotlib.pyplot.imread`, lalu hitung bendanya: ubah ke abu-abu, `shrink`, `best_limit`, `find_things`, dan abaikan benda yang terlalu kecil | jumlahnya benar untuk tiga foto yang berbeda |
| 47 | `cek_salinan.py`: baca semua file `.txt` di sebuah folder, potong menjadi kelompok 3 kata, lalu cetak pasangan yang paling mirip beserta persentasenya | dua file yang kamu salin dan ubah sedikit muncul paling atas |
| 48 | `pilih_page.py`: tulis satu aturan penggantian page buatanmu sendiri (misalnya buang yang paling jarang dipakai), lalu bandingkan dengan FIFO, LRU, dan aturan terbaik pada tiga program rekaan | tabelnya menunjukkan kapan aturanmu menang dan kapan kalah |
| 49 | `jadwal_belajar.py`: bagi 10 tugas dengan lama dan deadline yang berbeda ke 5 malam, dengan aturan sederhana buatanmu, lalu perbaiki dengan `cool_down` | programnya mencetak kedua jadwal, dan total keterlambatannya tidak bertambah |
| 50 | `gambarku.py`: impor fungsi dari jawabanmu dan buat adegan ray tracing sendiri dengan minimal 5 bola, satu cermin, dan dua gambar dari posisi kamera yang berbeda | kedua gambar menunjukkan adegan yang sama dari sisi yang berbeda |
| 51 | `desain_baru.py`: tulis ulang Python 11 (aplikasi nilai) supaya setiap menu adalah fungsi di dalam registry, dengan undo untuk menambah dan menghapus mahasiswa | menambah menu baru hanya butuh satu fungsi baru, dan undo mengembalikan data persis seperti semula |
| 52 | `cek_keamanan.md`: jalankan pemindaimu di semua programmu, periksa aplikasi web dari Topik 29 atau 40 dengan sembilan pola lain di topik ini, lalu tulis apa yang kamu temukan dan perbaiki | setiap temuan punya baris, alasan, dan keputusan: diperbaiki atau aman karena apa |
| 53 | `cari_catatan.py`: mesin pencari untuk catatan kuliahmu sendiri (folder berisi file .txt atau .md), dengan BM25, kata dasar, dan snippet, lalu ukur dengan 10 pencarian yang jawabannya kamu tahu | precision@3 dan nDCG untuk 10 pencarian tercetak, dan kamu bisa menjelaskan satu pencarian yang gagal |
| 54 | `ukur_query.py`: buat database SQLite dengan 3 tabel dan 100000 baris, tulis 5 query yang lambat, baca EXPLAIN QUERY PLAN-nya, lalu percepat dengan index atau query yang lebih baik | tabel berisi waktu sebelum dan sesudah untuk 5 query, dan satu contoh di mana index tidak membantu beserta alasannya |
| 55 | `warung_terdekat.py`: catat sendiri 20 warung di sekitar kampus (nama, latitude, longitude) di file CSV, lalu tampilkan 5 yang terdekat dari sebuah titik beserta jaraknya | jaraknya cocok dengan aplikasi peta (selisih di bawah 1%), dan input latitude yang salah ditolak dengan pesan yang jelas |
| 56 | `sinkron.py`: program catatan yang menyimpan ke file JSON di dua folder (anggap laptop dan PC). Kedua folder bisa berubah tanpa saling tahu, lalu perintah `sinkron` menggabungkannya dan menunjukkan konflik | setelah sinkron kedua folder sama persis, urutan sinkron tidak mengubah hasil, dan catatan yang dihapus tidak muncul lagi |
| 57 | `uji_pengguna.md` dan perbaikannya: pilih satu program buatanmu, beri tiga orang tugas yang sama, amati tanpa membantu, catat waktu dan tempat mereka berhenti, lalu perbaiki tiga masalah terbesar | ada catatan untuk tiga orang, skor System Usability Scale dihitung dengan Soal 2, dan satu orang baru menyelesaikan tugasnya lebih cepat setelah perbaikan |
| 58 | game kecil buatanmu sendiri dengan tkinter, satu layar saja (misalnya menghindari batu yang jatuh, ular, atau level baru untuk game di topik ini) | ada awal, akhir, dan skor, kecepatannya tidak bergantung pada komputer, dan satu teman memainkannya tanpa penjelasan darimu |
| 59 | `rumah.py`: simulasi rumah dengan lima sensor buatan (suhu, pintu, tombol, lampu, listrik) yang mengirim pesan ke satu fungsi `broker`, dan tiga program yang berlangganan topic berbeda | satu sensor kadang mengirim nilai rusak dan tidak ada program yang ikut salah, dan pesan tetap sampai setelah 'WiFi mati' selama 10 langkah |
| 60 | `rilis.py`: program yang membaca `git log` sebuah repo dan menulis `CHANGELOG.md`: nomor versi berikutnya, lalu daftar fitur baru dan bug yang diperbaiki | menjalankannya di repo-mu sendiri menghasilkan versi yang benar, dan commit yang tidak mengikuti format masuk ke bagian 'Lainnya' tanpa error |
| 61 | `survei.py`: buat survei singkat (5 pertanyaan skala 1-5, satu di antaranya negatif) tentang aplikasi kampus yang kamu pakai, minta minimal 20 orang mengisinya tanpa nama, lalu olah file CSV-nya | program mencetak berapa formulir yang dibuang dan alasannya, alpha, dan rata-rata setiap pertanyaan, dan tidak ada data pribadi di file CSV |
| 62 | `warung.py`: program kasir dengan menu untuk warung kecil: jual, beli stok, dan tutup hari. Harga dan stok dibaca dari file CSV dan disimpan kembali | semua uang berupa int, menjual lebih dari stok ditolak, dan saat tutup hari jumlah semua akun adalah 0, juga setelah program dibuka lagi |
| 63 | `kantin.py`: simulasikan kantin kampusmu saat jam makan siang. Catat sendiri selama 15 menit berapa orang datang dan berapa lama satu orang dilayani, lalu bandingkan 1, 2, dan 3 kasir dengan 100 seed yang berbeda | program mencetak rata-rata dan 90% terbawah dari waktu menunggu untuk setiap jumlah kasir, dan hasil untuk jumlah kasir yang sebenarnya mirip dengan catatanmu |
| 64 | `pilih.py`: program SPK untuk keputusanmu yang sebenarnya (laptop, kos, atau tempat magang). Data dibaca dari file CSV, bobot ditanyakan sebagai perbandingan berpasangan (AHP) | program menolak jawaban dengan rasio konsistensi di atas 0,1, menampilkan urutan dari SAW dan TOPSIS, dan mengatakan seberapa kecil perubahan bobot yang mengubah pemenangnya |
| 65 | `mirip.py`: bandingkan semua file .txt di sebuah folder satu sama lain dan tampilkan pasangan yang paling mirip, dengan potongan yang sama ditandai | program mencetak pasangan dari yang paling mirip, mengabaikan huruf besar dan tanda baca, dan dua file yang kamu buat sama dengan satu kalimat berbeda muncul di urutan pertama |
| 66 | `pilih_bareng.py`: program untuk memilih bersama teman-temanmu. Setiap orang mengurutkan pilihannya secara bergantian tanpa melihat jawaban orang lain, lalu program menampilkan pemenang menurut empat cara menghitung | program menolak urutan yang tidak lengkap atau berisi pilihan ganda, menampilkan keempat pemenang, dan mengatakan dengan jelas kalau hasilnya berbeda |
| 67 | `pengingat.py`: program pengingat ulang tahun dan tenggat. Data dibaca dari file CSV (nama, tanggal, jenis), dan program menampilkan apa yang terjadi dalam 30 hari ke depan, yang terdekat dulu | ulang tahun 29 Februari ditangani dengan benar, pergantian tahun (Desember ke Januari) tidak hilang, dan baris dengan tanggal yang salah dilaporkan tanpa menghentikan program |
| 68 | Ambil satu file solved lamamu dari Topik 04-10, tulis minimal tiga aturan untuk fungsi-fungsinya, dan cari contoh lawan dengan 1.000 input acak. Setelah itu buat mutant-nya dan hitung berapa yang tertangkap oleh tesmu | kamu punya satu file `cari_bug.py` dengan seed tetap, setiap contoh lawan sudah dikecilkan, dan untuk setiap mutant yang selamat kamu bisa menjelaskan kenapa |
| 69 | Ambil 30 kalimat bahasa Indonesia yang kamu tulis sendiri, cari kata dasar setiap katanya dengan fungsimu, dan periksa hasilnya secara manual. Hitung berapa persen yang benar, lalu perbaiki kamus atau aturannya dua kali | kamu punya tabel berisi kata, tebakan, jawaban yang benar, dan persentase sebelum dan sesudah setiap perbaikan |
| 70 | Buat poster atau kartu ucapan yang digambar oleh programmu sendiri: minimal dua teknik dari topik ini, satu seed di baris perintah, dan warna pilihanmu. Buat 20 versi, lalu pilih yang terbaik | kamu punya satu file SVG atau HTML yang bisa dibuat ulang persis sama dari seed-nya, dan kamu bisa menjelaskan aturan mana yang membuatnya terlihat bagus |
| 71 | Tambahkan dua instruksi buatanmu sendiri ke mesinnya, misalnya `mod` dan `input`, tulis program FizzBuzz untuk mesin itu dengan label, lalu buat compiler-mu juga bisa memakai kedua instruksi itu | FizzBuzz dari 1 sampai 30 berjalan benar di mesinmu, sekali ditulis manual dan sekali hasil compiler, dan kamu tahu mana yang memakai lebih sedikit instruksi |
| 72 | Buat permainan sandi untuk temanmu: program mengenkripsi sebuah kalimat dengan Vigenere, temanmu mencoba menebak kuncinya, dan setelah setiap tebakan program memberi tahu berapa huruf kunci yang sudah benar tempatnya | Kunci dan kalimat dipilih dengan `secrets`, tebakan dengan panjang atau tanda yang salah ditolak dengan pesan yang jelas, dan setelah selesai program menampilkan kalimat aslinya |
| 73 | Tulis `mini_git.py` untuk sebuah folder latihan baru, dengan tiga perintah: `save "pesan"` menyimpan isi semua file, `log` menampilkan riwayatnya, dan `restore NAMA` mengembalikan foldernya ke salah satu simpanan. Simpan setiap isi hanya sekali, dengan `blob_id` sebagai nama file-nya | Setelah tiga kali `save` dan satu `restore`, foldernya persis sama seperti pada simpanan itu, file yang tidak berubah hanya disimpan sekali, dan `restore` menolak berjalan kalau ada perubahan yang belum disimpan |
| 74 | Tulis `css_check.py` yang membaca sebuah file HTML dengan tag `<style>` dan memberi tahu dua hal: selector mana yang tidak cocok dengan elemen apa pun di halaman itu, dan link relatif mana yang filenya tidak ada di komputermu | Kamu mengujinya dengan halaman buatanmu yang sengaja berisi dua selector yang tidak terpakai dan satu link rusak, dan ketiganya ditemukan tanpa alarm palsu |
| 75 | Tulis `my_rules.py`, pemeriksa dengan tiga aturan pilihanmu sendiri, misalnya: function tanpa docstring, nama variabel satu huruf di luar loop, atau `print` yang tertinggal di dalam function yang juga punya `return`. Jalankan untuk semua file di folder `python` | Kamu menemukan minimal satu hal di kodemu sendiri yang layak diperbaiki, dan untuk setiap aturan kamu punya satu contoh yang harus ditemukan dan satu yang tidak boleh ditemukan |
| 76 | Tambahkan tiga function baru ke spreadsheet-mu, misalnya `COUNTIF`, `VLOOKUP`, dan `LEN`, di sebuah salinan bernama `my_sheet.py`. Cari dulu di dokumentasi Excel apa yang terjadi kalau tidak ada yang cocok | Untuk setiap function kamu punya tiga contoh, dan hasilnya sama dengan Excel atau Google Sheets, termasuk satu contoh yang menghasilkan error |
| 77 | Buat web app-mu dari Topik 29 atau 40 menulis satu baris log per permintaan dengan format Soal 2, sengaja buat satu halaman error, lalu kirim 200 permintaan ke komputermu sendiri dengan sebuah script dan baca log-nya dengan `--watch` | Alarm berbunyi, halaman yang rusak muncul sebagai tersangka pertama, dan kamu menulis setengah halaman: apa yang terjadi, bagaimana kamu mengetahuinya, dan apa yang akan mencegahnya |
| 78 | Buat QR code berisi alamat profil GitHub-mu dengan `--make`, pindai dengan ponsel, lalu tutup semakin banyak sel data dengan kotak putih di file SVG-nya (jangan matanya) dan catat kapan ponselmu mulai gagal membacanya | Ponsel membuka profilmu, dan kamu bisa menjelaskan dengan kata-katamu sendiri kenapa kode yang sedikit rusak tetap terbaca |

## Git

Sebelum mulai belajar, di komputer mana pun:

```powershell
cd $HOME\GitHub\dev-playground
```
```powershell
git pull
```

Setelah selesai belajar, **selalu push sebelum pindah komputer**, walaupun modulnya belum selesai. Ganti nama folder sesuai modulnya:

```powershell
git add python/12-intermediate-python python/STUDY_PLAN.md
```
```powershell
git status
```
```powershell
git commit -m "Python 12: exercises 1-3"
```
```powershell
git push
```

Jangan pakai `git add .`, supaya pengaturan VS Code di komputermu tidak ikut.

Kalau satu modul selesai, ubah juga `README.md` utama: 📘 menjadi ✅ di baris modul itu, dan angka di badge `Modules_Completed-18%2F110` naik satu. Lalu tambahkan `README.md` ke `git add`.

| Pesan git | Yang dilakukan |
|---|---|
| `rejected ... fetch first` | `git pull --rebase`, lalu `git push` lagi |
| `Your local changes ... would be overwritten` | commit dulu, lalu `git pull --rebase` |
| `Deletion of directory ... failed. Should I try again?` | ketik `n`, coba tutup VS Code, lalu jalankan `git pull` lagi |
| `CONFLICT` | jangan panik: buka file-nya, pilih versi yang benar, hapus baris `<<<<`, `====`, `>>>>`, `git add` file itu, lalu `git rebase --continue` |

## Error yang sering muncul

Cara mencari penyebabnya ada di [Topik 36](36-debugging), dan pesan git dijelaskan di [Topik 37](37-git-and-terminal/git_basics.md).

| Error | Biasanya artinya |
|---|---|
| `ModuleNotFoundError: No module named 'numpy'` | library belum terinstal, atau kamu memakai `py` / Python yang salah di VS Code |
| `FileNotFoundError` | file data tidak ada di folder yang sama, atau kamu lupa `HERE /` |
| `Timeout (0:00:06)!`, lalu programnya berhenti | satu baris kodemu menghitung terlalu banyak, misalnya `list(permutations(...))` atau `a ** b` dengan angka yang sangat besar. Cari baris `in nama_fungsi_soal` di pesan itu |
| `IndentationError` | spasi di awal baris tidak rata |
| `TypeError: 'NoneType' ...` | sebuah fungsi lupa `return` |
| `KeyError: 'nama'` | kolom atau key itu tidak ada: cetak `df.columns` atau `dict.keys()` |
| `IndexError: list index out of range` | list lebih pendek dari yang kamu kira: cetak `len()` |
| `sqlite3.OperationalError: no such column` | salah ketik nama kolom, atau lupa tanda `?` |
| `sqlite3.ProgrammingError: Incorrect number of bindings` | jumlah `?` tidak sama dengan isi tuple; ingat koma di `(city,)` |
| `ValueError: operands could not be broadcast together` | bentuk array tidak cocok: cetak `.shape` keduanya |
| `ValueError: The truth value of a Series is ambiguous` | pakai `&` dan `\|` dengan kurung, bukan `and` dan `or` |
| `ValueError: could not convert string to float` | ada kolom teks yang masuk ke model |
| `ValueError: Input X contains NaN` | ada data kosong: isi dulu, atau pakai `SimpleImputer` |
| `ValueError: Expected 2D array, got 1D array` | pakai `df[["kolom"]]`, bukan `df["kolom"]` |
| `NotFittedError` | kamu memanggil `predict` sebelum `fit` |
| `RecursionError: maximum recursion depth exceeded` | base case tidak ada, atau masalahnya tidak mengecil |
| `ValueError: matmul: ... mismatch in its core dimension` | bentuk di kiri dan kanan `@` tidak cocok: cetak `.shape` keduanya |
| `RuntimeWarning: divide by zero encountered in log` | ada peluang tepat 0 atau 1: pakai `np.clip` |
| `ConvergenceWarning` | bukan error: model berhenti sebelum selesai. Skalakan fiturnya, atau naikkan `max_iter` |
| `OSError: ... address already in use` atau `WinError 10048` | server lama masih jalan: tekan `Ctrl + C` di terminal itu |
| program tidak berhenti | loop `while` tidak pernah selesai: tekan `Ctrl + C`, lalu cetak variabel yang harusnya berubah |

## Setelah semua topik

Kamu sudah bisa menyiapkan data, melatih dan menilai model untuk tabel, teks, dan gambar kecil, menguji kodemu, kamu tahu apa yang terjadi di dalam neural network, CNN, dan attention, dan kamu bisa membuat aplikasi web lengkap dengan API dan database. Langkah yang masuk akal setelah ini, pilih satu:

1. **Proyek sendiri** dengan data yang kamu minati, dari pertanyaan sampai laporan. Ini yang paling berharga untuk portofolio.
2. **Deep learning** dengan Keras atau PyTorch. Topik 19, 27, 30, dan 32 adalah fondasinya: library itu menghitung backward pass untukmu.
3. **JavaScript**, lalu TypeScript, untuk membuat halaman yang lebih interaktif. Materinya ada di folder [`javascript`](../javascript/01-javascript-for-python-people). Bagian `<script>` di Topik 29 adalah contoh pertamamu.
