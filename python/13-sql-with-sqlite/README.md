# Topic 13 — SQL with SQLite / Topik 13 — SQL dengan SQLite

EN: Learning how to store data in tables and ask questions about it with SQL, using the `sqlite3` module that comes with Python.
ID: Belajar menyimpan data di dalam tabel dan mengajukan pertanyaan tentang data itu dengan SQL, memakai modul `sqlite3` bawaan Python.

EN: Real datasets usually live in databases, so SQL is how an AI/ML engineer gets the rows before cleaning them and training a model.
ID: Dataset sungguhan biasanya ada di database, jadi SQL adalah cara seorang AI/ML engineer mengambil datanya sebelum dibersihkan dan dipakai melatih model.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `sql_basics.py` | Lesson code: `connect`/`cursor`/`execute`/`fetchone`/`fetchall`, `CREATE TABLE`, `INSERT` with `?`, `executemany`, `SELECT`, `AS`, `DISTINCT`, `WHERE`, `ORDER BY`, `LIMIT`, `COUNT`/`SUM`/`AVG`/`MIN`/`MAX`/`ROUND`, `GROUP BY`, `HAVING`, `CASE WHEN`, `JOIN`, `LEFT JOIN`, `UPDATE`, `DELETE`, `commit`, a database file, SQL injection | Kode pembelajaran: `connect`/`cursor`/`execute`/`fetchone`/`fetchall`, `CREATE TABLE`, `INSERT` dengan `?`, `executemany`, `SELECT`, `AS`, `DISTINCT`, `WHERE`, `ORDER BY`, `LIMIT`, `COUNT`/`SUM`/`AVG`/`MIN`/`MAX`/`ROUND`, `GROUP BY`, `HAVING`, `CASE WHEN`, `JOIN`, `LEFT JOIN`, `UPDATE`, `DELETE`, `commit`, file database, SQL injection |
| `sql_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `sql_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `output_campus.db` | Created by `sql_basics.py` (section 9), safe to delete | Dibuat oleh `sql_basics.py` (section 9), boleh dihapus |

## How to Run / Cara Menjalankan

```bash
python sql_basics.py
python sql_exercises_unsolved.py
```

EN: Nothing to install: `sqlite3` is part of Python. The checker builds a fresh campus database in memory for every exercise and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each one, plus your score. The file runs even while the functions are still empty.
ID: Tidak perlu menginstal apa pun: `sqlite3` sudah termasuk di Python. Checker membuat database kampus yang baru di memori untuk setiap soal lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk masing-masing soal beserta skormu. File ini tetap bisa dijalankan walaupun fungsinya masih kosong.

> [!NOTE]
> EN: `output_campus.db` is **temporary**. `sql_basics.py` writes it next to the script (found with `HERE = Path(__file__).parent`, so it works from any terminal folder) and rebuilds it on every run. You can delete it any time; the `.gitignore` file in this folder already makes Git skip it. To look inside it, you can open it with a free viewer such as DB Browser for SQLite (optional).
>
> ID: `output_campus.db` bersifat **sementara**. `sql_basics.py` menulisnya di samping script (ditemukan lewat `HERE = Path(__file__).parent`, jadi tetap jalan dari folder terminal mana pun) dan membuatnya ulang setiap kali dijalankan. Boleh kamu hapus kapan saja; file `.gitignore` di folder ini sudah membuat Git mengabaikannya. Kalau ingin melihat isinya, kamu bisa membukanya dengan aplikasi gratis seperti DB Browser for SQLite (opsional).

## The Campus Database / Database Kampus

EN: The basics and the exercises use the same three tables. `enrollments` links a student to a course.
ID: File basics dan latihan memakai tiga tabel yang sama. `enrollments` menghubungkan mahasiswa dengan mata kuliah.

| Table / Tabel | Columns / Kolom | Rows / Baris |
|---|---|:-:|
| `students` | `id INTEGER PRIMARY KEY`, `name TEXT`, `entry_year INTEGER`, `city TEXT` | 7 |
| `courses` | `id INTEGER PRIMARY KEY`, `name TEXT`, `credits INTEGER` | 5 |
| `enrollments` | `student_id INTEGER` → `students.id`, `course_id INTEGER` → `courses.id`, `score INTEGER` (may be `NULL` / boleh `NULL`) | 22 |

| Student / Mahasiswa | Year | City | Algorithms (3) | Discrete Math. (3) | English (2) | Pancasila (2) | Calculus (3) |
|---|:-:|---|:-:|:-:|:-:|:-:|:-:|
| 1 Ani Wijaya | 2024 | Surabaya | 88 | 92 | 85 | 90 | - |
| 2 Budi Santoso | 2024 | Sidoarjo | 72 | 65 | 80 | 78 | - |
| 3 Citra Lestari | 2023 | Malang | 95 | 58 | 90 | - | - |
| 4 Dimas Pratama | 2023 | Surabaya | 45 | 52 | 60 | 70 | - |
| 5 Eka Putri | 2025 | Gresik | 80 | - | 68 | 85 | - |
| 6 Excell | 2025 | Surabaya | 93 | 84 | 77 | NULL | - |
| 7 Fajar Nugroho | 2025 | Sidoarjo | - | - | - | - | - |

EN: `-` = not enrolled (no row), `NULL` = enrolled but not graded yet. Fajar has no enrollments and nobody takes Calculus, which is exactly what `LEFT JOIN` is for.
ID: `-` = tidak mengambil (tidak ada baris), `NULL` = mengambil tapi belum dinilai. Fajar belum mengambil apa pun dan Calculus tidak diambil siapa pun, dan untuk kasus seperti itulah `LEFT JOIN` dipakai.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Students from one city | Mahasiswa dari satu kota | `SELECT`, `WHERE`, `?`, `ORDER BY` |
| 2 | Count students of one entry year | Menghitung mahasiswa satu angkatan | `COUNT(*)`, `fetchone()[0]` |
| 3 | Search by name pattern and years | Mencari dengan pola nama dan tahun | `LIKE`, `BETWEEN`, `AND` |
| 4 | Change one score | Mengubah satu nilai | `UPDATE`, `commit()`, `fetchone()` |
| 5 | Statistics per course | Statistik per mata kuliah | `GROUP BY`, `COUNT(score)`, `MIN`/`MAX`, `ROUND(AVG())` |
| 6 | All scores of one student | Semua nilai satu mahasiswa | `INNER JOIN` on 3 tables |
| 7 | Best students | Mahasiswa terbaik | `GROUP BY` + `HAVING` + `LIMIT` |
| 8 | Replace a study plan (KRS) | Mengganti KRS | `DELETE`, `executemany`, comprehension |
| 9 | Letter grade report (challenge) | Laporan huruf mutu (tantangan) | `CASE WHEN`, `NULL` handling |
| 10 | Overview of every course (challenge) | Ringkasan semua mata kuliah (tantangan) | `LEFT JOIN`, `COUNT(column)` |

EN: `[RULE]` checks: functions with parameters must use `?` placeholders (no f-string, `.format()` or `+` in the SQL); the `GROUP BY` / `JOIN` exercises must let SQL do the work (no `for` / `while` in Python).
ID: Pengecekan `[RULE]`: fungsi yang punya parameter wajib memakai placeholder `?` (tanpa f-string, `.format()` atau `+` di SQL); soal `GROUP BY` / `JOIN` harus dikerjakan oleh SQL (tanpa `for` / `while` di Python).

## Clause Order / Urutan Klausa

EN: The clauses of a `SELECT` always come in this order (skip the ones you don't need). The database runs `FROM`/`JOIN` first and `SELECT` near the end, which is why `WHERE` can't use an average but `HAVING` can.
ID: Klausa `SELECT` selalu ditulis dengan urutan ini (lewati yang tidak dibutuhkan). Database menjalankan `FROM`/`JOIN` lebih dulu dan `SELECT` menjelang akhir, karena itu `WHERE` tidak bisa memakai rata-rata sedangkan `HAVING` bisa.

```sql
SELECT   s.name, ROUND(AVG(e.score), 2) AS average   -- which columns / kolom apa
FROM     students AS s                               -- which table / tabel apa
JOIN     enrollments AS e ON e.student_id = s.id     -- add another table / tambah tabel lain
WHERE    s.entry_year >= 2024                        -- keep rows / saring baris
GROUP BY s.id                                        -- one row per student / satu baris per mahasiswa
HAVING   AVG(e.score) >= 75                          -- keep groups / saring kelompok
ORDER BY average DESC, s.name                        -- sort / urutkan
LIMIT    3                                           -- first rows only / baris pertama saja
```

## SQL vs Python

| Task / Tugas | SQL | Python (Topic 03-12) |
|---|---|---|
| Choose columns | `SELECT name FROM students` | `[s["name"] for s in students]` |
| Filter rows | `WHERE city = 'Surabaya'` | `if s["city"] == "Surabaya"` |
| Sort | `ORDER BY score DESC` | `sorted(rows, key=lambda r: r["score"], reverse=True)` |
| First n | `LIMIT 3` | `rows[:3]` |
| Count / average | `COUNT(*)`, `AVG(score)` | `len(scores)`, `sum(scores) / len(scores)` |
| Per group | `GROUP BY city` | a dict: city → list / dict: kota → list |
| if / elif / else | `CASE WHEN ... THEN ... ELSE ... END` | `if` / `elif` / `else` |
| "No value" | `NULL`, `IS NULL` | `None`, `is None` |
| Not equal | `<>` | `!=` |

## Key Takeaways / Poin Penting

- The steps never change: `connect` → `cursor` → `execute` → `fetchall()` / `fetchone()` → `commit()` after changes → `close()`.
  Langkahnya selalu sama: `connect` → `cursor` → `execute` → `fetchall()` / `fetchone()` → `commit()` setelah mengubah data → `close()`.
- `fetchall()` returns a list of tuples; `fetchone()` returns one tuple (or `None`), so one value is `fetchone()[0]`.
  `fetchall()` mengembalikan list berisi tuple; `fetchone()` mengembalikan satu tuple (atau `None`), jadi satu nilai diambil dengan `fetchone()[0]`.
- Put values in with `?` and a tuple (`(city,)` needs the comma), never with an f-string: that prevents SQL injection.
  Masukkan nilai lewat `?` dan sebuah tuple (`(city,)` butuh koma), jangan pakai f-string: itu mencegah SQL injection.
- Without `ORDER BY` the order is not guaranteed; `NULL` needs `IS NULL`, and `COUNT(column)` skips `NULL` while `COUNT(*)` does not.
  Tanpa `ORDER BY` urutannya tidak dijamin; `NULL` harus dicek dengan `IS NULL`, dan `COUNT(kolom)` melewati `NULL` sedangkan `COUNT(*)` tidak.
- `WHERE` filters rows before grouping, `HAVING` filters groups after `GROUP BY`; `LEFT JOIN` keeps rows that have no match.
  `WHERE` menyaring baris sebelum dikelompokkan, `HAVING` menyaring kelompok setelah `GROUP BY`; `LEFT JOIN` tetap menyimpan baris yang tidak punya pasangan.
