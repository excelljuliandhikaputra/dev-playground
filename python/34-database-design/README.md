# Topic 34 — Database Design & Advanced SQL / Topik 34 — Desain Database & SQL Lanjutan

EN: Designing tables that protect their own data, and asking harder questions: `WITH`, window functions, and transactions.
ID: Merancang tabel yang melindungi datanya sendiri, dan mengajukan pertanyaan yang lebih sulit: `WITH`, window function, dan transaksi.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `database_basics.py` | Lesson code: normalization, constraints, foreign keys, `LEFT JOIN`, subqueries, `WITH`, dates, `RANK`, running totals, `LAG`, transactions, index | Kode pembelajaran: normalisasi, constraint, foreign key, `LEFT JOIN`, subquery, `WITH`, tanggal, `RANK`, total berjalan, `LAG`, transaksi, index |
| `database_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `database_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 13 first. Nothing to install: SQLite is part of Python. You don't need any machine learning topic, so you can do this one right after Topic 13, for example next to a database course.
ID: Selesaikan dulu Topik 13. Tidak perlu menginstal apa pun: SQLite sudah ada di Python. Kamu tidak butuh topik machine learning apa pun, jadi topik ini bisa dikerjakan langsung setelah Topik 13, misalnya bersamaan dengan kuliah basis data.

## How to Run / Cara Menjalankan

```bash
python database_basics.py
python database_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 9 and 10 need sections 7 to 9 of the lesson.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 9 dan 10 butuh bagian 7 sampai 9 dari materi.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Tables that protect themselves | Tabel yang melindungi dirinya | `NOT NULL`, `UNIQUE`, `CHECK`, `REFERENCES` |
| 2 | A new member, or a clear no | Anggota baru, atau penolakan yang jelas | `lastrowid`, `IntegrityError` |
| 3 | Books that nobody wants | Buku yang tidak diminati | `LEFT JOIN`, `IS NULL` |
| 4 | From one big table to three | Dari satu tabel besar ke tiga tabel | normalization, `INSERT OR IGNORE` |
| 5 | More than average | Lebih dari rata-rata | `WITH`, subquery |
| 6 | A running total | Total berjalan | `SUM() OVER` |
| 7 | The best of every group | Yang terbaik di setiap kelompok | `RANK()`, `PARTITION BY` |
| 8 | All or nothing | Semua atau tidak sama sekali | transaction |
| 9 | Look at the row before (challenge) | Melihat baris sebelumnya (tantangan) | `LAG()`, `julianday` |
| 10 | Who has to pay? (challenge) | Siapa yang harus membayar? (tantangan) | `COALESCE`, `HAVING` |

## Key Takeaways / Poin Penting

- Store every fact in one place. A many-to-many relation needs a table in between.
  Simpan setiap fakta di satu tempat. Hubungan banyak ke banyak butuh tabel di antaranya.
- Put the rules into the tables: then no program can store nonsense.
  Taruh aturannya di tabel: maka tidak ada program yang bisa menyimpan data ngawur.
- SQLite checks foreign keys only after `PRAGMA foreign_keys = ON`.
  SQLite hanya memeriksa foreign key setelah `PRAGMA foreign_keys = ON`.
- `GROUP BY` melts rows together, a window function keeps them.
  `GROUP BY` melebur baris, window function mempertahankannya.
- Steps that belong together go into one `with conn:`.
  Langkah yang saling terkait masuk ke satu `with conn:`.
