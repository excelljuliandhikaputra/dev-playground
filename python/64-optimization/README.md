# Topic 64 — Optimization / Topik 64 — Optimasi

EN: Find the best plan when there are too many plans to try: how many cakes to bake, who does which task, and which way the courier should go.
ID: Mencari rencana terbaik saat rencananya terlalu banyak untuk dicoba: berapa kue yang dibuat, siapa mengerjakan tugas apa, dan lewat mana kurir harus pergi.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `optimize_basics.py` | Lesson code: goals and limits, waiting lines, heuristics, corners, the simplex method, local search, simulated annealing, bitmasks, branch and bound | Kode pembelajaran: tujuan dan batas, antrean, heuristik, sudut, metode simpleks, pencarian lokal, simulated annealing, bitmask, branch and bound |
| `optimize_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `optimize_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 12 and 45. Nothing has to be installed.
ID: Kamu butuh Topik 12 dan 45. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python optimize_basics.py
python optimize_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other, but Exercise 4 is a good preparation for Exercise 9.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soalnya tidak saling bergantung, tapi Soal 4 adalah persiapan yang bagus untuk Soal 9.

## Try It / Coba

```bash
python optimize_exercises_solved.py --counters
python optimize_exercises_solved.py --route
```

EN: `--counters` shows how one more counter changes the waiting time in a canteen. `--route` makes a route through 40 cities shorter in five different ways.
ID: `--counters` menunjukkan bagaimana satu loket tambahan mengubah waktu tunggu di kantin. `--route` memperpendek rute melewati 40 kota dengan lima cara berbeda.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The line at the canteen | Antrean di kantin | waiting lines, simulation |
| 2 | How many cakes for tomorrow? | Berapa kue untuk besok? | newsvendor problem |
| 3 | As few boxes as possible | Kotak sesedikit mungkin | bin packing, heuristics |
| 4 | Tables and chairs | Meja dan kursi | linear programming, corners |
| 5 | From the warehouses to the shops | Dari gudang ke toko | transportation problem |
| 6 | Untangle the route | Uraikan rutenya | traveling salesman, 2-opt |
| 7 | Sometimes a step back | Kadang mundur selangkah | simulated annealing |
| 8 | Who does what? | Siapa mengerjakan apa? | assignment problem, bitmask |
| 9 | More than two products (challenge) | Lebih dari dua produk (tantangan) | simplex method |
| 10 | Don't look where nothing can be (challenge) | Jangan cari di tempat yang pasti kosong (tantangan) | branch and bound |

## Key Takeaways / Poin Penting

- First write down the goal, the choices and the limits.
  Tulis dulu tujuan, pilihan, dan batasnya.
- A simple rule is fast and usually good, but not always the best.
  Aturan sederhana itu cepat dan biasanya bagus, tapi tidak selalu yang terbaik.
- With straight limits, a corner is always among the best points.
  Dengan batas yang lurus, selalu ada sudut di antara titik terbaik.
- Remember the best answer that you have seen.
  Ingat jawaban terbaik yang pernah kamu lihat.
- If even the hope isn't good enough, stop looking.
  Kalau harapannya pun tidak cukup bagus, berhenti mencari.
