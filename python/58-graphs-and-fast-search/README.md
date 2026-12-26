# Topic 58 — Graphs and Fast Search / Topik 58 — Graf dan Pencarian Cepat

EN: Find an order for your courses, connect a campus with the cheapest cables, suggest words while somebody types, and find out which delay hurts a project.
ID: Mencari urutan mata kuliah, menghubungkan kampus dengan kabel termurah, menyarankan kata saat orang mengetik, dan mencari tahu keterlambatan mana yang mengganggu proyek.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `graphs_basics.py` | Lesson code: topological sort, union-find, spanning trees, sorted search, KMP, Fenwick trees, LRU, critical path, matching, flow | Kode pembelajaran: topological sort, union-find, spanning tree, pencarian di data terurut, KMP, Fenwick tree, LRU, jalur kritis, matching, flow |
| `graphs_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `graphs_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12. Topic 38 helps, because it explains the heap and graphs. In Exercises 2, 4, 6 and 7 you write a class: replace its `pass` with all the methods in the description.
ID: Kamu butuh Topik 12. Topik 38 membantu, karena menjelaskan heap dan graf. Di Soal 2, 4, 6, dan 7 kamu menulis sebuah class: ganti `pass`-nya dengan semua method yang ada di deskripsinya.

## How to Run / Cara Menjalankan

```bash
python graphs_basics.py
python graphs_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 3 uses Exercise 2, and Exercise 8 uses Exercise 1. All others can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 3 memakai Soal 2, dan Soal 8 memakai Soal 1. Yang lain boleh dikerjakan dengan urutan bebas.

## Try It / Coba

```bash
python graphs_exercises_solved.py --type
python graphs_exercises_solved.py --project
```

EN: `--type` suggests words from a small list (`WORDS`), put in your own. `--project` draws a plan: every `#` is a day of a critical task. Replace the tasks in the function `project` with those of your next group project.
ID: `--type` menyarankan kata dari daftar kecil (`WORDS`), isi dengan katamu sendiri. `--project` menggambar sebuah rencana: setiap `#` adalah satu hari dari tugas yang kritis. Ganti tugas di fungsi `project` dengan tugas dari proyek kelompokmu berikutnya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | First things first | Yang pertama didahulukan | topological sort, heap |
| 2 | Who belongs together? | Siapa satu tim? | union-find |
| 3 | Internet for the whole campus | Internet untuk seluruh kampus | minimum spanning tree |
| 4 | It knows what you want to type | Ia tahu apa yang ingin kamu ketik | sorted search, `bisect` |
| 5 | Where have I heard this before? | Di mana aku pernah mendengarnya? | KMP |
| 6 | The total changes all the time | Totalnya terus berubah | sums of blocks, Fenwick tree |
| 7 | Remember only what is still in use | Ingat hanya yang masih dipakai | LRU cache |
| 8 | Which delay hurts? | Keterlambatan mana yang mengganggu? | critical path |
| 9 | Everybody gets a job, if possible (challenge) | Semua orang mendapat pekerjaan, kalau mungkin (tantangan) | bipartite matching |
| 10 | How much water fits through the city? (challenge) | Berapa banyak air yang muat melalui kota? (tantangan) | maximum flow |

## Key Takeaways / Poin Penting

- Prepare once, answer often.
  Siapkan sekali, jawab berkali-kali.
- A right answer can still be too slow. Ask how often each line runs.
  Jawaban yang benar bisa tetap terlalu lambat. Tanyakan seberapa sering setiap baris dijalankan.
- Sorted data and sums of blocks save almost all of the work.
  Data terurut dan jumlah per blok menghemat hampir semua pekerjaan.
- If a first choice blocks others, let it be changed later.
  Kalau pilihan pertama menghalangi yang lain, izinkan pilihan itu diubah nanti.
- Many problems are graphs: courses, cables, projects, jobs, water.
  Banyak masalah sebenarnya graf: mata kuliah, kabel, proyek, pekerjaan, air.
