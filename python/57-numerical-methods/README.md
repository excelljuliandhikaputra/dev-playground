# Topic 57 — Numerical Methods / Topik 57 — Metode Numerik

EN: Solve equations that have no formula, measure areas, predict how a disease spreads, and find the best angle for a throw, with and without air.
ID: Memecahkan persamaan yang tidak punya rumus, mengukur luas, meramal penyebaran penyakit, dan mencari sudut lemparan terbaik, dengan dan tanpa udara.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `numerical_basics.py` | Lesson code: rounding, cancellation, bisection, Newton, ternary search, interpolation, Simpson, adaptive integration, Gauss-Seidel, Euler, Runge-Kutta | Kode pembelajaran: pembulatan, cancellation, bisection, Newton, ternary search, interpolasi, Simpson, integrasi adaptif, Gauss-Seidel, Euler, Runge-Kutta |
| `numerical_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `numerical_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You only need Topic 12. This topic goes well with a course about numerical methods. If the word derivative is new to you, read part 8 of `math_basics.py` in Topic 31 first.
ID: Kamu hanya butuh Topik 12. Topik ini cocok sebagai teman kuliah Metode Numerik. Kalau kata turunan masih baru untukmu, baca dulu bagian 8 dari `math_basics.py` di Topik 31.

## How to Run / Cara Menjalankan

```bash
python numerical_basics.py
python numerical_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 9 uses Exercise 6, and Exercise 10 uses Exercise 8. All others can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 9 memakai Soal 6, dan Soal 10 memakai Soal 8. Yang lain boleh dikerjakan dengan urutan bebas.

## A Virus and a Ball / Virus dan Bola

```bash
python numerical_exercises_solved.py --virus
python numerical_exercises_solved.py --ball
```

EN: `--virus` lets a disease spread through a town of 10000 people. Change `meets` in the function `virus` and watch how the peak becomes flatter. `--ball` searches the best angle for a throw. Guess first: is it 45 degrees for a football, too?
ID: `--virus` menyebarkan penyakit di kota berisi 10000 orang. Ubah `meets` di fungsi `virus` dan lihat puncaknya menjadi lebih landai. `--ball` mencari sudut lemparan terbaik. Tebak dulu: apakah untuk bola sepak juga 45 derajat?

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The school formula is right, and still wrong | Rumus sekolah benar, tapi hasilnya salah | rounding, cancellation |
| 2 | Higher or lower? | Lebih tinggi atau lebih rendah? | bisection |
| 3 | Slide down the tangent | Meluncur di garis singgung | Newton's method |
| 4 | The bottom of the valley | Dasar lembah | ternary search |
| 5 | One curve through all points | Satu kurva melewati semua titik | Lagrange interpolation |
| 6 | The area under a curve | Luas di bawah kurva | Simpson's rule |
| 7 | Guess, correct, repeat | Tebak, perbaiki, ulangi | Gauss-Seidel |
| 8 | Predict the future in small steps | Meramal masa depan dengan langkah kecil | Runge-Kutta |
| 9 | Work only where it is difficult (challenge) | Bekerja hanya di tempat yang sulit (tantangan) | adaptive integration |
| 10 | Where does the ball come down? (challenge) | Di mana bolanya mendarat? (tantangan) | differential equations |

## Key Takeaways / Poin Penting

- Never compare floats with ==. Decide how exact the answer must be.
  Jangan membandingkan float dengan ==. Tentukan seberapa tepat jawabannya harus.
- Subtracting two almost equal numbers destroys digits.
  Mengurangkan dua angka yang hampir sama merusak digitnya.
- Bisection is slow and safe, Newton is fast and can fail.
  Bisection lambat tapi aman, Newton cepat tapi bisa gagal.
- Calculate twice with different steps to see how exact you are.
  Hitung dua kali dengan langkah berbeda untuk melihat seberapa tepat hasilnya.
- If you know how fast something changes, you can predict it.
  Kalau kamu tahu seberapa cepat sesuatu berubah, kamu bisa meramalnya.
