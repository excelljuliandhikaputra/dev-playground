# Topic 23 — Testing & Clean Code / Topik 23 — Testing & Kode Rapi

EN: Writing code that checks other code, and tidying up a working function without breaking it.
ID: Menulis kode yang memeriksa kode lain, dan merapikan fungsi yang sudah jalan tanpa merusaknya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `testing_basics.py` | Lesson code: `assert`, edge cases, functions as values, testing errors, comparing floats, `unittest`, constants, guard clauses, refactoring | Kode pembelajaran: `assert`, kasus tepi, fungsi sebagai nilai, menguji error, membandingkan float, `unittest`, konstanta, guard clause, refactoring |
| `testing_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `testing_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Only plain Python. In Exercise 2, 3, 4 and 9 the roles are swapped: YOU write the checker. This module's checker then feeds your test one correct function and several broken ones, and your test has to catch every broken one.
ID: Hanya Python biasa. Di Soal 2, 3, 4, dan 9 perannya dibalik: KAMU yang menulis checker. Checker modul ini lalu memberi test-mu fungsi yang benar dan beberapa fungsi yang rusak, dan test-mu harus menangkap semua yang rusak.

## How to Run / Cara Menjalankan

```bash
python testing_basics.py
python testing_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | One test for any function | Satu test untuk fungsi apa pun | `func(*args)`, `try` |
| 2 | Test a border | Menguji batas | edge cases: 64.9, 65 |
| 3 | Test a function that gets a list | Menguji fungsi yang menerima list | empty, one item, rounding |
| 4 | Test a function that gets text | Menguji fungsi yang menerima teks | double spaces, empty text |
| 5 | The right behaviour is an error | Perilaku yang benar adalah error | `except error_type` |
| 6 | Code that survives bad data | Kode yang tahan data buruk | guard clauses |
| 7 | Refactor a price function | Refactor fungsi harga | constants, no repeated `if` |
| 8 | Labels are data too | Label juga data | nothing hardcoded |
| 9 | A real test class (challenge) | Class test sungguhan (tantangan) | `unittest.TestCase` |
| 10 | Did my refactoring break something? (challenge) | Apakah refactoring-ku merusak sesuatu? (tantangan) | compare old and new |

## Key Takeaways / Poin Penting

- Bugs live at the edges: exactly on the border, empty, one item, negative, zero.
  Bug tinggal di tepi: tepat di batas, kosong, satu item, negatif, nol.
- A test that can never fail is worthless. Break your code on purpose and see whether the test notices.
  Test yang tidak pernah gagal tidak berguna. Rusak kodemu dengan sengaja dan lihat apakah test-nya sadar.
- Never compare floats with `==` after a calculation.
  Jangan membandingkan float dengan `==` setelah perhitungan.
- Give every magic number a name.
  Beri nama untuk setiap angka misterius.
- First tests, then refactoring, in small steps.
  Test dulu, baru refactoring, dengan langkah kecil.
