# Topic 61 — Sound and Pictures / Topik 61 — Suara dan Gambar

EN: Remove the humming from a recording, hear which phone number somebody dials, and save a photo with only 3% of its numbers.
ID: Menghilangkan dengungan dari rekaman, mendengar nomor telepon yang ditekan seseorang, dan menyimpan foto dengan hanya 3% dari angkanya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `signals_basics.py` | Lesson code: tones, the Fourier transform, filters, gray values, `uint8`, smaller pictures, borders, things, JPEG patterns | Kode pembelajaran: nada, transformasi Fourier, filter, nilai abu-abu, `uint8`, memperkecil gambar, batas gelap-terang, benda, pola JPEG |
| `signals_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `signals_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

```bash
python -m pip install numpy pandas matplotlib scikit-learn
```

EN: You need Topic 14. Matplotlib and scikit-learn are only used by `--picture`.
ID: Kamu butuh Topik 14. Matplotlib dan scikit-learn hanya dipakai oleh `--picture`.

## How to Run / Cara Menjalankan

```bash
python signals_basics.py
python signals_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 1 to 5 are about sound, 6 to 10 about pictures. You can begin with either half.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 1 sampai 5 tentang suara, 6 sampai 10 tentang gambar. Boleh mulai dari bagian mana saja.

## Hear It, See It / Dengar dan Lihat

```bash
python signals_exercises_solved.py --sound
python signals_exercises_solved.py --picture
```

EN: `--sound` writes three files that you can play: a melody with a hum of 50 Hz, the same without the hum, and a phone number. Turn the volume down first. `--picture` writes `output_pictures.png`: compare `shrink` and `squeeze`, they save about the same number of values. Don't push the `output_` files, you can make them again at any time.
ID: `--sound` menulis tiga file yang bisa kamu putar: sebuah melodi dengan dengungan 50 Hz, melodi yang sama tanpa dengungan, dan sebuah nomor telepon. Kecilkan volumenya dulu. `--picture` menulis `output_pictures.png`: bandingkan `shrink` dan `squeeze`, keduanya menyimpan kira-kira sama banyak angka. File `output_` tidak perlu di-push, kamu bisa membuatnya lagi kapan saja.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Make a sound | Buat sebuah suara | sine waves, sampling |
| 2 | How loud is it? | Seberapa keras? | blocks, `reshape` |
| 3 | Which tones are in it? | Nada apa saja di dalamnya? | `np.fft.rfft` |
| 4 | Take the humming away | Hilangkan dengungannya | filter, `np.fft.irfft` |
| 5 | Listen to a phone | Dengarkan telepon | spectrum per block |
| 6 | A photo in the fog | Foto di dalam kabut | contrast, `uint8` |
| 7 | Make it smaller | Perkecil gambarnya | means of blocks |
| 8 | Dark or bright? | Gelap atau terang? | Otsu's method |
| 9 | How many coins are on the table? (challenge) | Ada berapa koin di meja? (tantangan) | connected components |
| 10 | How a JPEG saves space (challenge) | Cara JPEG menghemat tempat (tantangan) | cosine transform, matrices |

## Key Takeaways / Poin Penting

- Sounds and pictures are just numbers in a row or a table.
  Suara dan gambar hanyalah angka dalam deretan atau tabel.
- Every signal is a mix of waves, and you can change the mix.
  Setiap sinyal adalah campuran gelombang, dan kamu bisa mengubah campurannya.
- Change `uint8` to float before you calculate.
  Ubah `uint8` ke float sebelum menghitung.
- What nobody sees or hears doesn't have to be saved.
  Yang tidak dilihat atau didengar siapa pun tidak perlu disimpan.
- Prepare new pictures exactly like the training pictures.
  Siapkan gambar baru persis seperti gambar latihnya.
