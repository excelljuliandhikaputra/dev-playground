# Topic 91 — Your Own Spreadsheet / Topik 91 — Spreadsheet Buatan Sendiri

EN: How Excel works inside: cell names, ranges, formulas, the $ sign, errors, and calculating everything in the right order.
ID: Cara kerja Excel dari dalam: nama sel, range, rumus, tanda $, error, dan menghitung semuanya dalam urutan yang benar.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `sheet_basics.py` | Lesson code: column letters, reading input, ranges, cutting formulas, absolute references, rounding, operator strength, errors, order of calculation | Kode pembelajaran: huruf kolom, membaca input, range, memotong rumus, referensi absolut, pembulatan, kekuatan operator, error, urutan perhitungan |
| `sheet_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `sheet_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12, and Topic 39 (regular expressions). Topic 50 (your own language) helps for Exercise 9. Nothing has to be installed, not even Excel. The right answers in the checker come from the real Excel.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 39 (regular expression). Topik 50 (bahasamu sendiri) membantu untuk Soal 9. Tidak ada yang perlu diinstal, Excel pun tidak. Jawaban benar di checker berasal dari Excel asli.

## How to Run / Cara Menjalankan

```bash
python sheet_basics.py
python sheet_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 4 uses your Exercises 1 and 2, Exercise 8 uses 4 and 5, Exercise 9 uses 4, 5, and 7, and Exercise 10 uses 3, 8, and 9.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 4 memakai Soal 1 dan 2 buatanmu, Soal 8 memakai 4 dan 5, Soal 9 memakai 4, 5, dan 7, dan Soal 10 memakai 3, 8, dan 9.

## Open a Sheet / Buka Sebuah Lembar

```bash
python sheet_exercises_solved.py --open
python sheet_exercises_solved.py --open my_file.csv
```

EN: Shows a sheet in the terminal. Type `B2=7000` to change a cell, or `A7==B2*2` for a formula, and see what changes. Without a file name it opens an example. Your file is only read, never changed. It needs all exercises except 6.
ID: Menampilkan sebuah lembar di terminal. Ketik `B2=7000` untuk mengubah sebuah sel, atau `A7==B2*2` untuk rumus, dan lihat apa yang berubah. Tanpa nama file, ia membuka sebuah contoh. Filemu hanya dibaca, tidak pernah diubah. Ini butuh semua soal kecuali 6.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | What comes after Z? | Apa yang datang setelah Z? | counting with letters |
| 2 | Where is B12? | Di mana B12? | letters to numbers |
| 3 | What did you type? | Apa yang kamu ketik? | reading input safely |
| 4 | All cells of a range | Semua sel dalam sebuah range | rectangles |
| 5 | Cut a formula into pieces | Memotong rumus menjadi bagian-bagian | tokenizer, regex |
| 6 | What does the $ do? | Apa guna tanda $? | relative and absolute references |
| 7 | SUM, AVERAGE, and friends | SUM, AVERAGE, dan kawan-kawan | aggregates, rounding |
| 8 | Which cells does it need? | Sel mana yang dibutuhkannya? | dependencies |
| 9 | The calculator behind the sheet | Kalkulator di balik lembar kerja | parser, precedence |
| 10 | Everything in the right order | Semuanya dalam urutan yang benar | topological order, cycles |

## Key Takeaways / Poin Penting

- A sheet is a dictionary of texts; the numbers are calculated.
  Lembar kerja adalah dictionary berisi teks; angkanya dihitung.
- $ nails a row or a column down when you copy.
  $ memaku baris atau kolom saat kamu menyalin.
- SUM skips texts without a warning.
  SUM melewati teks tanpa peringatan.
- -2^2 is 4 in Excel, but -4 in Python (-2**2).
  -2^2 adalah 4 di Excel, tapi -4 di Python (-2**2).
- Look for the first error, the others only follow it.
  Cari error yang pertama, yang lain hanya mengikutinya.
