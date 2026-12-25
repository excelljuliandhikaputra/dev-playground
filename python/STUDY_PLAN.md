# Study Plan: Python 11-22 / Jadwal Belajar: Python 11-22

EN: A nine-week, self-paced plan in Indonesian. Every module has a lesson, exercises with an automatic checker, and hints.

Rencana ini dibuat supaya kamu bisa belajar sendiri dari awal sampai akhir. Setiap modul punya materi, soal dengan checker otomatis, dan `HINTS.md` berisi petunjuk bertingkat.

- **Isi:** 12 modul (3 di antaranya proyek) dan 9 tantangan mingguan.
- **Waktu:** kira-kira 70 jam. Itu perkiraan, bukan target. Dengan 7-8 jam per minggu selesai dalam 9 minggu; dengan 15 jam per minggu selesai dalam 5 minggu.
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

Python 3.12 atau lebih baru disarankan. Selalu pakai perintah `python`, bukan `py`: `py` bisa membuka versi Python lain yang tidak punya library ini. Di VS Code, versi yang dipakai terlihat di kanan bawah.

## Cara mengerjakan satu modul

1. **Baca dan jalankan** file `*_basics.py`. Di setiap bagian, ubah satu angka, tebak hasilnya, lalu jalankan lagi.
2. **Salin** file soalnya, lalu kerjakan di salinannya. Contoh untuk Topik 12:

   ```powershell
   cd $HOME\GitHub\dev-playground\python\12-intermediate-python
   ```
   ```powershell
   Copy-Item intermediate_exercises_unsolved.py intermediate_exercises_solved.py
   ```

   Lakukan ini sekali saja. Kalau diulang, jawabanmu tertimpa file kosong.
3. **Jalankan checker** setelah setiap soal, jangan menunggu semuanya selesai.
4. **Boleh lanjut** ke modul berikutnya kalau skormu minimal 8/10. Soal 9 dan 10 adalah tantangan: coba dulu, dan kalau belum bisa, kembali lagi minggu depan. Untuk proyek (11, 18, 22), selesaikan semua check.
5. **Push** ke GitHub (lihat bagian Git di bawah).

## Kalau buntu

Ikuti urutannya. Jangan langsung lompat ke petunjuk.

1. Baca error dari **baris paling bawah**, lalu lihat nomor barisnya.
2. `print()` nilai di tengah fungsi: apakah isinya seperti yang kamu kira?
3. Buka lagi bagian `*_basics.py` yang membahas konsep itu.
4. Setelah 15 menit: buka **Petunjuk 1** di `HINTS.md`.
5. Setelah 15 menit lagi: buka **Petunjuk 2**. Ketik sendiri, jangan copy-paste, lalu jelaskan setiap baris dengan kata-katamu.
6. Masih buntu setelah 45 menit: tandai soalnya, lanjut ke soal lain, dan kembali di sesi berikutnya.

Kalau Petunjuk 2 kamu buka, kerjakan ulang soal itu dari kosong beberapa hari kemudian tanpa melihat jawabanmu.

## Jadwal

Satu sesi kira-kira 1-2 jam. Centang dengan mengganti `[ ]` menjadi `[x]`.

### Minggu 1: Topik 11, Student Grade Manager (±8 jam)

- [ ] Sesi 1: baca README, `Student.__init__`, dan semua fungsi Part 2. Target: check 1 dan 8-12
- [ ] Sesi 2: method `Student` lainnya. Target: check 1-12
- [ ] Sesi 3: menu dengan `0`, validasi, menu 1 dan 2. Target: check 13-14
- [ ] Sesi 4: fungsi kelas, menu 3, 4, dan 5. Target: check 15-19
- [ ] Sesi 5: file, menu 6 dan 7, lalu daftar cek sendiri. Target: 21/21
- [ ] Tantangan 1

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

### Minggu 5: Topik 17 dan awal Topik 18 (±8 jam)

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

Kalau satu modul selesai, ubah juga `README.md` utama: 📘 menjadi ✅ di baris modul itu, dan angka di badge `Modules_Completed-18%2F33` naik satu. Lalu tambahkan `README.md` ke `git add`.

| Pesan git | Yang dilakukan |
|---|---|
| `rejected ... fetch first` | `git pull --rebase`, lalu `git push` lagi |
| `Your local changes ... would be overwritten` | commit dulu, lalu `git pull --rebase` |
| `Deletion of directory ... failed. Should I try again?` | ketik `n`, coba tutup VS Code, lalu jalankan `git pull` lagi |
| `CONFLICT` | jangan panik: buka file-nya, pilih versi yang benar, hapus baris `<<<<`, `====`, `>>>>`, `git add` file itu, lalu `git rebase --continue` |

## Error yang sering muncul

| Error | Biasanya artinya |
|---|---|
| `ModuleNotFoundError: No module named 'numpy'` | library belum terinstal, atau kamu memakai `py` / Python yang salah di VS Code |
| `FileNotFoundError` | file data tidak ada di folder yang sama, atau kamu lupa `HERE /` |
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

## Setelah Topik 22

Kamu sudah bisa menyiapkan data, melatih dan menilai model klasik, serta membuat program di sekitarnya. Langkah yang masuk akal setelah ini, pilih satu:

1. **Proyek sendiri** dengan data yang kamu minati, dari pertanyaan sampai laporan. Ini yang paling berharga untuk portofolio.
2. **Deep learning** dengan PyTorch. Topik 19 adalah fondasinya.
3. **Aplikasi web** untuk menampilkan modelmu.
