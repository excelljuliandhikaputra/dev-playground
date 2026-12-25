# Topic 45 — Algorithm Patterns / Topik 45 — Pola Algoritma

EN: The ideas behind most coding tests for internships: sliding window, running totals, greedy, backtracking and dynamic programming. With them you build a spell checker, a sudoku solver and your own git diff.
ID: Ide di balik kebanyakan tes coding untuk magang: sliding window, total berjalan, greedy, backtracking, dan dynamic programming. Dengannya kamu membuat pemeriksa ejaan, pemecah sudoku, dan git diff milikmu sendiri.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `patterns_basics.py` | Lesson code: how to begin, sliding window, running totals, greedy, backtracking, memoization, tables, walking back, which pattern when | Kode pembelajaran: cara memulai, sliding window, total berjalan, greedy, backtracking, memoization, tabel, jalan mundur, pola mana untuk apa |
| `patterns_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `patterns_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 24 (algorithms, Big-O, recursion) first. Only plain Python. Take your time: 30 minutes of thinking about one exercise is normal, and more useful than looking at the hint after 5.
ID: Selesaikan dulu Topik 24 (algoritma, Big-O, rekursi). Hanya Python biasa. Tidak perlu terburu-buru: berpikir 30 menit untuk satu soal itu wajar, dan lebih berguna daripada membuka petunjuk setelah 5 menit.

## How to Run / Cara Menjalankan

```bash
python patterns_basics.py
python patterns_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The checker also uses big data. `too slow` means: your answers are right, but the idea needs too many steps.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Checker juga memakai data besar. `too slow` artinya: jawabanmu benar, tapi idenya butuh terlalu banyak langkah.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The best days in a row | Hari terbaik berturut-turut | sliding window |
| 2 | Many questions about one list | Banyak pertanyaan tentang satu list | running totals |
| 3 | No letter twice | Tanpa huruf kembar | window with two ends |
| 4 | One room | Satu ruangan | greedy |
| 5 | Spend it all | Habiskan semuanya | backtracking |
| 6 | The smallest number of coins | Jumlah koin paling sedikit | dynamic programming |
| 7 | The evening before the deadline | Malam sebelum deadline | dynamic programming (knapsack) |
| 8 | Did you mean...? | Mungkin maksudmu...? | table for two words |
| 9 | Sudoku (challenge) | Sudoku (tantangan) | backtracking |
| 10 | Your own git diff (challenge) | Git diff milikmu sendiri (tantangan) | table and walking back |

## Key Takeaways / Poin Penting

- Write the slow solution first. It checks the fast one.
  Tulis solusi lambat dulu. Ia memeriksa yang cepat.
- Ask what you calculate again and again.
  Tanyakan apa yang kamu hitung berulang-ulang.
- Greedy needs a reason. Look for a counterexample.
  Greedy butuh alasan. Cari contoh yang membantahnya.
- Choose, try, undo: check as early as possible.
  Pilih, coba, batalkan: periksa seawal mungkin.
- For a table, first say in words what one place means.
  Untuk tabel, ucapkan dulu apa arti satu tempat di dalamnya.
