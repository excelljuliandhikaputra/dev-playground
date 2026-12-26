# Topic 69 — Inside a Database / Topik 69 — Isi Dalam Database

EN: What happens below SQL: pages, joins, filters, files, transactions, the tree behind every index, and the query planner.
ID: Apa yang terjadi di bawah SQL: halaman, join, filter, file, transaksi, pohon di balik setiap index, dan perencana query.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `engine_basics.py` | Lesson code: rows as bytes, zone maps, hash join, column store, Bloom filter, external merge, LSM tree, serializability, B-tree, query planner | Kode pembelajaran: baris sebagai byte, zone map, hash join, column store, Bloom filter, external merge, LSM tree, serializability, B-tree, perencana query |
| `engine_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `engine_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 24 (algorithms) and Topic 34 (database design). Topic 47 (bits) helps for Exercise 10. Nothing has to be installed.
ID: Kamu butuh Topik 24 (algoritma) dan Topik 34 (desain database). Topik 47 (bit) membantu untuk Soal 10. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python engine_basics.py
python engine_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Measure It / Ukur Sendiri

```bash
python engine_exercises_solved.py --speed
```

EN: The same question to SQLite with 200000 rows, without and with an index. Then your own B-tree shows how many pages it has to read for 20000 keys.
ID: Pertanyaan yang sama ke SQLite dengan 200000 baris, tanpa dan dengan index. Lalu B-tree buatanmu menunjukkan berapa halaman yang harus dibacanya untuk 20000 key.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A table is only bytes | Tabel hanyalah byte | pages, fixed length rows |
| 2 | The fastest page is the one you don't read | Halaman tercepat adalah yang tidak dibaca | zone map |
| 3 | How JOIN really works | Cara kerja JOIN yang sebenarnya | hash join, NULL |
| 4 | 1 million rows, 3 cities | 1 juta baris, 3 kota | column store |
| 5 | "Surely not" or "maybe" | "Pasti tidak" atau "mungkin" | Bloom filter |
| 6 | Sort more than fits into the memory | Mengurutkan lebih dari yang muat di memori | external merge, heap |
| 7 | Never change a file, only write new ones | Jangan mengubah file, tulis yang baru | LSM tree |
| 8 | Was this mix of transactions fair? | Apakah campuran transaksi ini adil? | serializability |
| 9 | The tree behind every index (challenge) | Pohon di balik setiap index (tantangan) | B-tree |
| 10 | In which order should the tables be joined? (challenge) | Dalam urutan apa tabel digabung? (tantangan) | query planner, dynamic programming |

## Key Takeaways / Poin Penting

- The disk is slow, so a database is fast because it reads little.
  Disk itu lambat, jadi database cepat karena sedikit membaca.
- An index is a B-tree: three levels are enough for a million keys.
  Index adalah B-tree: tiga tingkat cukup untuk sejuta key.
- A Bloom filter is only sure when it says no.
  Bloom filter hanya pasti saat menjawab tidak.
- Mixed transactions must give the same result as one after the other.
  Transaksi yang bercampur harus memberi hasil yang sama seperti satu per satu.
- Is a query slow? Ask EXPLAIN QUERY PLAN before you guess.
  Query-nya lambat? Tanya EXPLAIN QUERY PLAN sebelum menebak.
