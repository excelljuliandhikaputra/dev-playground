# Topic 24 — Algorithms & Data Structures / Topik 24 — Algoritma & Struktur Data

EN: The classic recipes behind fast programs: searching, sorting, stacks, queues, recursion, and finding the shortest path.
ID: Resep klasik di balik program yang cepat: pencarian, pengurutan, stack, queue, rekursi, dan mencari jalan terpendek.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `algorithms_basics.py` | Lesson code: Big-O, linear and binary search, `dict`/`set` lookup, stack, queue with `deque`, selection sort, recursion, merge sort, BFS | Kode pembelajaran: Big-O, pencarian linear dan biner, pencarian dengan `dict`/`set`, stack, queue dengan `deque`, selection sort, rekursi, merge sort, BFS |
| `algorithms_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `algorithms_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Only plain Python. These topics come back in your data structures course and in job interviews. Work with pen and paper: do the algorithm by hand for 5 items before you type anything.
ID: Hanya Python biasa. Topik ini akan muncul lagi di mata kuliah struktur data dan wawancara kerja. Pakai kertas dan pulpen: kerjakan algoritmanya dengan tangan untuk 5 item sebelum mengetik apa pun.

## How to Run / Cara Menjalankan

```bash
python algorithms_basics.py
python algorithms_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. `sorted()`, `.sort()` and similar shortcuts are forbidden in most exercises, and Exercise 2 counts how often you look into the list.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. `sorted()`, `.sort()`, dan jalan pintas sejenis dilarang di kebanyakan soal, dan Soal 2 menghitung berapa kali kamu melihat isi list.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Linear search | Pencarian linear | `enumerate`, early `return` |
| 2 | Binary search | Pencarian biner | halving, O(log n) |
| 3 | Two numbers with a given sum | Dua angka dengan jumlah tertentu | `dict` as memory, O(n) |
| 4 | Check brackets | Memeriksa kurung | stack |
| 5 | Taking turns at the printer | Bergiliran di printer | queue, `deque` |
| 6 | Sort it yourself | Urutkan sendiri | selection sort, swapping |
| 7 | Folders inside folders | Folder di dalam folder | recursion |
| 8 | Merge two sorted lists | Menggabungkan dua list terurut | two positions |
| 9 | Merge sort (challenge) | Merge sort (tantangan) | divide and conquer |
| 10 | Out of the maze (challenge) | Keluar dari labirin (tantangan) | BFS |

## Key Takeaways / Poin Penting

- Count how the steps grow with n, not the seconds.
  Hitung bagaimana langkahnya tumbuh seiring n, bukan detiknya.
- Searching often? Use a `set` or `dict`, not a list.
  Sering mencari? Pakai `set` atau `dict`, bukan list.
- Stack = last in, first out. Queue = first in, first out.
  Stack = masuk terakhir, keluar pertama. Queue = masuk pertama, keluar pertama.
- Every recursion needs a base case and a smaller problem.
  Setiap rekursi butuh base case dan masalah yang lebih kecil.
- In real programs use `sorted()`. You build it once to understand it.
  Di program sungguhan pakai `sorted()`. Kamu membuatnya sekali untuk memahaminya.
