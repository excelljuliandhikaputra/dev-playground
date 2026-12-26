# Topic 53 — Messy Data / Topik 53 — Data yang Berantakan

EN: "Rp 1,5 juta", "Surabya", three ways to write one date, and a total row at the bottom: you turn real spreadsheets into tables that you can calculate with.
ID: "Rp 1,5 juta", "Surabya", tiga cara menulis satu tanggal, dan baris total di bawah: kamu mengubah spreadsheet asli menjadi tabel yang bisa dihitung.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `messy_basics.py` | Lesson code: `.str`, `to_numeric`, typos, dates, `extract`, `melt`, `concat`, filling by group, double people, Excel exports | Kode pembelajaran: `.str`, `to_numeric`, salah ketik, tanggal, `extract`, `melt`, `concat`, mengisi per kelompok, orang dobel, ekspor Excel |
| `messy_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `messy_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 15 (pandas) and Topic 39 (regular expressions) first.
ID: Selesaikan dulu Topik 15 (pandas) dan Topik 39 (regular expression).

## How to Run / Cara Menjalankan

```bash
python messy_basics.py
python messy_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. All exercises can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Semua soal boleh dikerjakan dengan urutan bebas.

## The Whole Way / Seluruh Prosesnya

```bash
python messy_exercises_solved.py --clean
```

EN: Your functions clean the export of a (made-up) canteen. This is how two of its rows look before and after:
ID: Fungsimu membersihkan ekspor sebuah kantin (rekaan). Begini dua barisnya sebelum dan sesudah:

```text
14/12/2026;Budi Santoso;Surabya;2x Kopi Susu (250 ml);Rp 24.000
14 Desember 2026;Ani Wijaya;SIDOARJO;Teh Tarik (300 ml);9rb

         day         buyer      city       item     ml  amount    price
0 2026-12-14  Budi Santoso  Surabaya  Kopi Susu  250.0       2  24000.0
1 2026-12-14    Ani Wijaya  Sidoarjo  Teh Tarik  300.0       1   9000.0
```

EN: At the end it lists four cells that nobody can repair without asking. That list is part of the work, not a failure.
ID: Di akhir, programnya menampilkan empat sel yang tidak bisa diperbaiki tanpa bertanya. Daftar itu bagian dari pekerjaannya, bukan kegagalan.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | "Rp 1,5 juta" is a number, too | "Rp 1,5 juta" juga angka | regular expressions |
| 2 | Surabya, SURABAYA, Surabaya | Surabya, SURABAYA, Surabaya | `difflib`, `map` |
| 3 | From wide to long | Dari lebar ke panjang | `melt` |
| 4 | Three ways to write one day | Tiga cara menulis satu hari | `to_datetime` |
| 5 | Three pieces of information in one cell | Tiga informasi dalam satu sel | `str.extract` |
| 6 | Every branch has its own spreadsheet | Setiap cabang punya spreadsheet sendiri | `rename`, `concat` |
| 7 | A better guess than the average of everybody | Tebakan yang lebih baik daripada rata-rata semua | `transform` |
| 8 | Don't repair in silence, report | Jangan memperbaiki diam-diam, laporkan | validation |
| 9 | Three rows, one person (challenge) | Tiga baris, satu orang (tantangan) | `groupby().first()` |
| 10 | A file straight from Excel (challenge) | File langsung dari Excel (tantangan) | encoding, `skiprows` |

## Key Takeaways / Poin Penting

- Look at the data before you change it, and never change the original file.
  Lihat datanya sebelum mengubahnya, dan jangan pernah mengubah file aslinya.
- Always say which date format you mean.
  Selalu sebutkan format tanggal yang kamu maksud.
- A missing value is honest. A 0 in its place is a lie.
  Nilai kosong itu jujur. Angka 0 sebagai gantinya adalah kebohongan.
- What you can't know, you have to ask.
  Yang tidak bisa kamu ketahui harus kamu tanyakan.
- A cleaning program works again next month, cleaning by hand doesn't.
  Program pembersih bisa dipakai lagi bulan depan, membersihkan manual tidak.
