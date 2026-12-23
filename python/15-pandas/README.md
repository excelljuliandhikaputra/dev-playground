# Topic 15 — pandas / Topik 15 — pandas

EN: Learning how to load, clean, filter, group, merge and save tables of data with pandas, the tool you will use to prepare a dataset before training a model.
ID: Belajar memuat, membersihkan, menyaring, mengelompokkan, menggabung, dan menyimpan tabel data dengan pandas, alat yang akan kamu pakai untuk menyiapkan dataset sebelum melatih model.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `pandas_basics.py` | Lesson code: `Series`, `DataFrame` from a dict, `read_csv`, `head`/`tail`/`shape`/`dtypes`/`info`/`describe`, `[]` and `[[ ]]`, `loc`/`iloc`, filtering with `&` `\|` `~` and `isin`, missing values (`isna`, `fillna`, `dropna`), new columns with `np.where` and `map`/`apply`, `sort_values`, `value_counts`, `groupby` + `agg`, `reset_index`, `rename`, `merge`, `to_csv` | Kode pembelajaran: `Series`, `DataFrame` dari dict, `read_csv`, `head`/`tail`/`shape`/`dtypes`/`info`/`describe`, `[]` dan `[[ ]]`, `loc`/`iloc`, menyaring dengan `&` `\|` `~` dan `isin`, nilai hilang (`isna`, `fillna`, `dropna`), kolom baru dengan `np.where` dan `map`/`apply`, `sort_values`, `value_counts`, `groupby` + `agg`, `reset_index`, `rename`, `merge`, `to_csv` |
| `pandas_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `pandas_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `grades.csv` | Sample data: 14 students, `student_id`, `name`, `entry_year`, `city` + scores for 4 courses; 3 scores are missing | Data contoh: 14 mahasiswa, `student_id`, `name`, `entry_year`, `city` + nilai 4 mata kuliah; 3 nilai kosong |
| `students.csv` | Sample data: `student_id`, `program`, `advisor` (15 rows; 110 is missing, 115 and 116 have no grades) for merge practice | Data contoh: `student_id`, `program`, `advisor` (15 baris; 110 tidak ada, 115 dan 116 tidak punya nilai) untuk latihan merge |

## Install / Instalasi

EN: pandas is not part of Python. Install it once (this also installs NumPy), then check the version:
ID: pandas bukan bawaan Python. Instal sekali saja (NumPy ikut terinstal), lalu cek versinya:

```bash
python -m pip install pandas
python -c "import pandas; print(pandas.__version__)"
```

EN: Any pandas 2.1 or newer works, including pandas 3. If pandas is missing, both files print a short message telling you to install it, instead of crashing.
ID: pandas versi 2.1 atau yang lebih baru bisa dipakai, termasuk pandas 3. Kalau pandas belum ada, kedua file mencetak pesan singkat yang menyuruhmu menginstalnya, bukan error.

## Where the Data Files Live / Lokasi File Data

EN: Keep `grades.csv` and `students.csv` in the **same folder** as the `.py` files. Both scripts find them with the pattern from Topic 09, so they work no matter which folder your terminal is in:
ID: Simpan `grades.csv` dan `students.csv` di **folder yang sama** dengan file `.py`. Kedua script mencarinya dengan pola dari Topik 09, jadi tetap jalan dari folder mana pun terminal-mu dibuka:

```python
from pathlib import Path
HERE = Path(__file__).parent          # the folder this .py file is in
grades = pd.read_csv(HERE / "grades.csv")
```

> [!NOTE]
> EN: Files whose names start with `output_` (`output_report.csv`, `output_check_report.csv`) are **temporary**. The basics file and Exercise 10 create or overwrite them, and the checker deletes its own file when it finishes. You can delete them any time; the `.gitignore` in this folder already makes Git skip them.
>
> ID: File yang namanya diawali `output_` (`output_report.csv`, `output_check_report.csv`) bersifat **sementara**. File basics dan Soal 10 membuat atau menimpanya, dan checker menghapus file miliknya sendiri setelah selesai. Boleh kamu hapus kapan saja; `.gitignore` di folder ini sudah membuat Git mengabaikannya.

## How to Run / Cara Menjalankan

```bash
python pandas_basics.py
python pandas_exercises_unsolved.py
```

EN: The checker calls your functions with `grades.csv` and with its own small tables, and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise and your score. A `[FAIL]` shows what was expected and what you returned. `[RULE]` means the answer is right but you used a loop (`for`, `while`, `iterrows`) or skipped the required tool. The checker also fails a function that changes the DataFrame it receives.
ID: Checker memanggil fungsimu dengan `grades.csv` dan dengan tabel-tabel kecil buatannya sendiri, lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal beserta skormu. `[FAIL]` menampilkan hasil yang diharapkan dan hasil yang kamu kembalikan. `[RULE]` artinya jawabannya benar tapi kamu memakai loop (`for`, `while`, `iterrows`) atau tidak memakai alat yang diwajibkan. Checker juga menggagalkan fungsi yang mengubah DataFrame yang diterimanya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Course table with class minutes | Tabel mata kuliah dengan menit kuliah | `DataFrame` from a dict, column math |
| 2 | Summary of one course | Ringkasan satu mata kuliah | `mean`/`max`/`min`, `isna().sum()` |
| 3 | Filter by score and city | Menyaring berdasarkan nilai dan kota | `&`, `isin`, `[[ ]]` |
| 4 | Top n students of a course | n mahasiswa terbaik satu mata kuliah | `dropna(subset=)`, `sort_values` with a tie-break, `head` |
| 5 | Fill missing scores with the average | Mengisi nilai kosong dengan rata-rata | `fillna`, `.copy()` |
| 6 | Average and PASS/FAIL columns | Kolom rata-rata dan PASS/FAIL | `mean(axis=1)`, `np.where` |
| 7 | Grade points of every score | Bobot nilai setiap nilai | `map`/`apply` with `lambda` |
| 8 | Summary per city | Ringkasan per kota | `groupby`, named aggregation, `reset_index` |
| 9 | Report per program (challenge) | Laporan per program (tantangan) | inner `merge` + `groupby` |
| 10 | Full report saved to CSV (challenge) | Laporan lengkap disimpan ke CSV (tantangan) | left `merge`, `fillna`, `sort_values`, `to_csv` |

## SQL vs pandas

EN: Topic 13 did the same jobs in SQL. Here is how they line up:
ID: Topik 13 mengerjakan hal yang sama dengan SQL. Begini padanannya:

| SQL (Topic 13) | pandas |
|---|---|
| `SELECT name, city FROM grades` | `grades[["name", "city"]]` |
| `WHERE city = 'Surabaya'` | `grades[grades["city"] == "Surabaya"]` |
| `WHERE city IN ('Sidoarjo', 'Gresik')` | `grades[grades["city"].isin(["Sidoarjo", "Gresik"])]` |
| `AND` / `OR` / `NOT` | `&` / `\|` / `~` (each condition in `( )`) |
| `ORDER BY average DESC` | `grades.sort_values("average", ascending=False)` |
| `GROUP BY city` + `COUNT`, `AVG` | `grades.groupby("city").agg(students=("name", "count"), ...)` |
| `INNER JOIN` / `LEFT JOIN ... ON student_id` | `grades.merge(students, on="student_id", how="inner")` / `how="left"` |
| `IS NULL` | `grades["english"].isna()` |

## Key Takeaways / Poin Penting

- A `Series` is one column with labels; a `DataFrame` is a table of columns that share one index.
  `Series` adalah satu kolom berlabel; `DataFrame` adalah tabel berisi kolom-kolom yang memakai satu index yang sama.
- Work on whole columns (`df["a"] * 50`, `np.where`, `mean(axis=1)`), not with loops over rows.
  Olah seluruh kolom sekaligus (`df["a"] * 50`, `np.where`, `mean(axis=1)`), bukan dengan loop per baris.
- Combine filters with `&` `|` `~` and put every condition in `( )`; `and`/`or` don't work on a Series.
  Gabungkan saringan dengan `&` `|` `~` dan taruh setiap kondisi di dalam `( )`; `and`/`or` tidak bisa dipakai pada Series.
- Most methods return a NEW table: assign the result (`clean = df.dropna()`), avoid `inplace=True`, and use `.copy()` before adding columns to filtered rows or to a DataFrame you received.
  Kebanyakan method mengembalikan tabel BARU: simpan hasilnya (`clean = df.dropna()`), hindari `inplace=True`, dan pakai `.copy()` sebelum menambah kolom pada baris hasil saringan atau pada DataFrame yang kamu terima.
- `groupby` and `merge` are the pandas versions of SQL `GROUP BY` and `JOIN`; `to_csv(index=False)` saves the result.
  `groupby` dan `merge` adalah versi pandas dari `GROUP BY` dan `JOIN` di SQL; `to_csv(index=False)` menyimpan hasilnya.
