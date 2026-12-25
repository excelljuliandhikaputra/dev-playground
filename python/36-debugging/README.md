# Topic 36 — Debugging / Topik 36 — Debugging

EN: Ten broken programs to repair: how to read an error, find the cause of a wrong answer, and change as little as possible.
ID: Sepuluh program rusak untuk diperbaiki: cara membaca error, menemukan penyebab jawaban yang salah, dan mengubah sesedikit mungkin.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `debugging_basics.py` | Lesson code: reading errors, the smallest failing input, `f"{x=}"`, halving the search, five classic bugs, `assert`, the VS Code debugger | Kode pembelajaran: membaca error, input terkecil yang salah, `f"{x=}"`, membagi dua pencarian, lima bug klasik, `assert`, debugger VS Code |
| `debugging_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `debugging_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Exercises 1-8 only need Topics 01-11, so you can start right after the grade manager. Exercises 9 and 10 also need Topic 12. In this topic the functions are already written, but broken: the checker starts with 10 x `[FAIL]`, and that is correct.
ID: Soal 1-8 hanya butuh Topik 01-11, jadi bisa dikerjakan langsung setelah grade manager. Soal 9 dan 10 juga butuh Topik 12. Di topik ini fungsinya sudah ditulis, tapi rusak: checker mulai dengan 10 x `[FAIL]`, dan itu memang benar.

## How to Run / Cara Menjalankan

```bash
python debugging_basics.py
python debugging_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Read the complaint first, then the error or the wrong answer of the checker.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Baca dulu keluhannya, lalu error atau jawaban salah dari checker.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The cash register | Mesin kasir | `TypeError` |
| 2 | Better than last time? | Lebih baik dari sebelumnya? | `IndexError`, off by one |
| 3 | The contact list | Daftar kontak | `KeyError`, `get` |
| 4 | How many passed? | Berapa yang lulus? | start value inside a loop |
| 5 | The freezer | Freezer | wrong start value |
| 6 | Is the form complete? | Apakah formulirnya lengkap? | `return` too early |
| 7 | Only the good news | Hanya kabar baik | removing during a loop |
| 8 | The shared list | List yang dipakai bersama | mutable default value |
| 9 | The cinema (challenge) | Bioskop (tantangan) | one list, many names |
| 10 | Three bugs in one function (challenge) | Tiga bug di satu fungsi (tantangan) | one bug at a time |

## Key Takeaways / Poin Penting

- Read an error from the last line upwards.
  Baca error dari baris terakhir ke atas.
- The line with the error isn't always the line with the mistake.
  Baris yang error belum tentu baris yang salah.
- Write down what you expect before you look at the result.
  Tulis harapanmu sebelum melihat hasilnya.
- Find the cause first, then change one thing.
  Temukan penyebabnya dulu, lalu ubah satu hal.
- Test an empty list, one element, and the special element at the end.
  Uji list kosong, satu elemen, dan elemen istimewa di akhir.
