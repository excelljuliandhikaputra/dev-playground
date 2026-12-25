# Topic 38 — Data Structures from Scratch / Topik 38 — Struktur Data dari Nol

EN: What is inside `dict`, `deque` and `heapq`: you build a linked list, a hash table and a binary search tree yourself, and walk through graphs.
ID: Isi dari `dict`, `deque`, dan `heapq`: kamu membuat sendiri linked list, hash table, dan binary search tree, lalu menyusuri graph.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `structures_basics.py` | Lesson code: nodes and arrows, linked list, hash table, collisions, binary search tree, height, heap, graph, Dijkstra | Kode pembelajaran: node dan panah, linked list, hash table, tabrakan, binary search tree, tinggi, heap, graph, Dijkstra |
| `structures_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `structures_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 10 (classes) and Topic 24 (recursion, BFS) first. Only plain Python. This is the material of a data structures course, so you can also do it next to one. Draw every structure on paper before you type.
ID: Selesaikan dulu Topik 10 (class) dan Topik 24 (rekursi, BFS). Hanya Python biasa. Ini materi mata kuliah Struktur Data, jadi bisa juga dikerjakan bersamaan dengan kuliahnya. Gambar setiap struktur di kertas sebelum mengetik.

## How to Run / Cara Menjalankan

```bash
python structures_basics.py
python structures_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 5 and 9 also check that you only move arrows and don't build new nodes.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 5 dan 9 juga memeriksa bahwa kamu hanya memindahkan panah dan tidak membuat node baru.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Follow the arrows | Ikuti panahnya | linked list, `while` |
| 2 | A new first node | Node pertama yang baru | O(1) insert |
| 3 | Look into one bucket | Lihat satu bucket | hash table |
| 4 | Fill the hash table | Mengisi hash table | collisions, update or append |
| 5 | Take one node out | Mengeluarkan satu node | moving one arrow |
| 6 | Grow a binary search tree | Menumbuhkan binary search tree | recursion |
| 7 | Sorted for free | Terurut dengan sendirinya | in-order walk |
| 8 | Everybody you can reach | Semua yang bisa dicapai | graph, visited set |
| 9 | Turn every arrow around (challenge) | Balik semua panah (tantangan) | three variables |
| 10 | Dijkstra (challenge) | Dijkstra (tantangan) | heap, cheapest route |

## Key Takeaways / Poin Penting

- A list finds by position, a hash table by name, a tree keeps everything sorted, a heap gives the smallest.
  List mencari lewat posisi, hash table lewat nama, tree menjaga semuanya terurut, heap memberi yang terkecil.
- `node = node.next` moves you. `node.next = other` changes the list.
  `node = node.next` memindahkan kamu. `node.next = other` mengubah list-nya.
- Save the rest before you turn an arrow around.
  Simpan sisanya sebelum memutar sebuah panah.
- In a graph, always remember whom you have visited.
  Di graph, selalu ingat siapa yang sudah dikunjungi.
- In real programs use `dict`, `deque` and `heapq`.
  Di program sungguhan pakai `dict`, `deque`, dan `heapq`.
