# Topic 12 — Intermediate Python / Topik 12 — Python Tingkat Menengah

EN: Learning the shorter, more powerful tools real Python code uses every day: comprehensions, `lambda`, the standard library, JSON and your own modules.
ID: Belajar alat-alat yang lebih ringkas dan kuat yang dipakai kode Python sungguhan setiap hari: comprehension, `lambda`, standard library, JSON, dan modul buatan sendiri.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `intermediate_basics.py` | Lesson code: list/dict/set/nested comprehensions, `lambda`, `sorted`/`min`/`max` with `key=`, `map`, `filter`, `zip`, `any`, `all`, `*args`, `**kwargs`, type hints, import styles, `math`, `random`, `datetime`, `json`, your own module, `__name__`, pip and venv | Kode pembelajaran: comprehension list/dict/set/bersarang, `lambda`, `sorted`/`min`/`max` dengan `key=`, `map`, `filter`, `zip`, `any`, `all`, `*args`, `**kwargs`, type hint, cara import, `math`, `random`, `datetime`, `json`, modul sendiri, `__name__`, pip dan venv |
| `intermediate_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `intermediate_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `campus_tools.py` | A small, finished helper module (`score_to_grade`, `grade_points`, `is_passing`, `average`) that the other two files import | Modul pembantu kecil yang sudah jadi (`score_to_grade`, `grade_points`, `is_passing`, `average`) yang di-import oleh dua file lainnya |
| `courses.json` | Sample data: Excell's 5 courses with credits and scores | Data contoh: 5 mata kuliah Excell beserta SKS dan nilainya |

## Where the Files Live / Lokasi File

EN: Keep `campus_tools.py` and `courses.json` in the **same folder** as the `.py` files.
- `from campus_tools import score_to_grade` works because Python always looks in the folder of the script you run first.
- `courses.json` is found with the `HERE` pattern from Topic 09.

So both scripts work no matter which folder your terminal is in.

ID: Simpan `campus_tools.py` dan `courses.json` di **folder yang sama** dengan file `.py`.
- `from campus_tools import score_to_grade` berhasil karena Python selalu mencari lebih dulu di folder script yang kamu jalankan.
- `courses.json` ditemukan dengan pola `HERE` dari Topik 09.

Jadi kedua script tetap jalan dari folder mana pun terminal-mu dibuka.

```python
from pathlib import Path
HERE = Path(__file__).parent          # the folder this .py file is in
courses_file = HERE / "courses.json"
```

> [!NOTE]
> EN: Files whose names start with `output_` (e.g. `output_demo.json`, `output_report.json`) are **temporary**. The scripts create or overwrite them on every run, and you can delete them any time. The `__pycache__` folder appears the first time `campus_tools.py` is imported (Python keeps a ready-to-run copy there); it can be deleted too. The `.gitignore` file in this folder already makes Git skip both.
>
> ID: File yang namanya diawali `output_` (misalnya `output_demo.json`, `output_report.json`) bersifat **sementara**. Script membuat atau menimpanya setiap kali dijalankan, dan boleh kamu hapus kapan saja. Folder `__pycache__` muncul saat `campus_tools.py` pertama kali di-import (Python menyimpan salinan yang siap jalan di sana); folder itu juga boleh dihapus. File `.gitignore` di folder ini sudah membuat Git mengabaikan keduanya.

## How to Run / Cara Menjalankan

```bash
python intermediate_basics.py
python intermediate_exercises_unsolved.py
python campus_tools.py
```

EN: The checker creates test data, calls your functions and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise and your score. The file runs even while the functions are still empty. `[RULE]` means the answer is right but the tool the exercise is about (a comprehension, `key=`, `json.load()`...) is missing. Running `campus_tools.py` directly shows its demo; importing it shows nothing (that's `if __name__ == "__main__":` at work).
ID: Checker membuat data uji, memanggil fungsimu, lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal beserta skormu. File ini tetap bisa dijalankan walaupun fungsinya masih kosong. `[RULE]` artinya jawabannya benar tapi alat yang menjadi inti soal (comprehension, `key=`, `json.load()`...) tidak dipakai. Menjalankan `campus_tools.py` secara langsung menampilkan demonya; meng-import-nya tidak menampilkan apa pun (itulah kerja `if __name__ == "__main__":`).

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Keep the passing scores | Menyaring nilai yang lulus | list comprehension + `if` |
| 2 | Add a bonus, max 100 | Menambah bonus, maksimal 100 | `x if c else y` in a comprehension |
| 3 | Name → letter grade | Nama → huruf mutu | dict comprehension, `zip()`, `from campus_tools import` |
| 4 | A 2D table of grades | Tabel nilai 2D jadi huruf mutu | nested comprehension |
| 5 | Rank students by average | Peringkat mahasiswa berdasarkan rata-rata | `sorted()`, `key=lambda`, tuple key |
| 6 | Semester status | Status semester | `any()`, `all()` |
| 7 | Student record with any number of scores | Data mahasiswa dengan jumlah nilai bebas | `*args`, `**kwargs` |
| 8 | JSON course report | Laporan mata kuliah dalam JSON | `json.load`, `json.dump(indent=2)`, `max(key=)` |
| 9 | Random study groups you can repeat (challenge) | Kelompok belajar acak yang bisa diulang (tantangan) | `random.seed`, `shuffle`, slicing comprehension |
| 10 | Deadline list (challenge) | Daftar tenggat tugas (tantangan) | `date`, `.days`, `strftime`, tuple key |

## pip and Virtual Environments / pip dan Virtual Environment

EN: Nothing needs to be installed for this topic: everything here is in the standard library. From Topic 14 (NumPy) you will install **extra packages** with pip. A **virtual environment** (venv) is a private folder of packages for one project, so different projects can use different versions without breaking each other. Type these in the terminal (not in Python):
ID: Topik ini tidak butuh instalasi apa pun: semuanya ada di standard library. Mulai Topik 14 (NumPy) kamu akan menginstal **paket tambahan** dengan pip. **Virtual environment** (venv) adalah folder paket pribadi untuk satu proyek, supaya proyek yang berbeda bisa memakai versi yang berbeda tanpa saling merusak. Ketik perintah ini di terminal (bukan di Python):

| Command / Perintah | What it does (EN) | Fungsinya (ID) |
|---|---|---|
| `python -m venv .venv` | Create a venv in the folder `.venv` | Membuat venv di folder `.venv` |
| `.venv\Scripts\activate` | Turn it on (Windows) | Menyalakannya (Windows) |
| `source .venv/bin/activate` | Turn it on (Mac / Linux) | Menyalakannya (Mac / Linux) |
| `python -m pip install numpy` | Install a package | Menginstal paket |
| `python -m pip list` | Show installed packages | Menampilkan paket yang terinstal |
| `python -m pip freeze > requirements.txt` | Save the list of packages | Menyimpan daftar paket |
| `python -m pip install -r requirements.txt` | Install everything from that list | Menginstal semua dari daftar itu |
| `deactivate` | Turn the venv off | Mematikan venv |

## Python vs Java

| | Python | Java |
|---|---|---|
| Transform a list | `[s * 2 for s in scores]` | `scores.stream().map(s -> s * 2).toList()` |
| Small function | `lambda s: s["score"]` | `s -> s.getScore()` |
| Any number of arguments | `def total(*credits):` | `static int total(int... credits)` |
| Types | hints, optional, not checked when running / opsional, tidak dicek saat berjalan | required, checked by the compiler / wajib, dicek compiler |
| Import | `from math import sqrt` | `import java.util.Scanner;` |
| Program start | `if __name__ == "__main__":` | `public static void main(String[] args)` |

## Key Takeaways / Poin Penting

- A comprehension builds a new list/dict/set in one line: `if` at the end filters, `x if c else y` at the front chooses a value.
  Comprehension membuat list/dict/set baru dalam satu baris: `if` di akhir menyaring, `x if c else y` di depan memilih nilai.
- `key=lambda ...` tells `sorted()`, `min()` and `max()` what to compare; a tuple key breaks ties, and `-number` sorts high to low.
  `key=lambda ...` memberi tahu `sorted()`, `min()` dan `max()` apa yang dibandingkan; key tuple memecah nilai seri, dan `-angka` mengurutkan dari besar ke kecil.
- `*args` arrives as a tuple, `**kwargs` as a dict; type hints are notes, Python doesn't check them.
  `*args` datang sebagai tuple, `**kwargs` sebagai dict; type hint hanyalah catatan, Python tidak mengeceknya.
- `random.seed(n)` makes "random" results repeatable, which is exactly what ML experiments need.
  `random.seed(n)` membuat hasil "acak" bisa diulang, persis yang dibutuhkan eksperimen ML.
- `json.dump`/`json.load` work with files, `json.dumps`/`json.loads` with text; JSON keys are always strings.
  `json.dump`/`json.load` bekerja dengan file, `json.dumps`/`json.loads` dengan teks; key JSON selalu berupa string.
- Any `.py` file in the same folder is a module you can import; code under `if __name__ == "__main__":` only runs when that file is started directly.
  File `.py` apa pun di folder yang sama adalah modul yang bisa di-import; kode di bawah `if __name__ == "__main__":` hanya jalan kalau file itu dijalankan langsung.
