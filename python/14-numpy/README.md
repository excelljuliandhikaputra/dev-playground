# Topic 14 — NumPy / Topik 14 — NumPy

EN: Learning how to calculate with whole tables of numbers at once (arrays), the base of every data and AI/ML library in Python.
ID: Belajar menghitung seluruh tabel angka sekaligus (array), fondasi semua library data dan AI/ML di Python.

## Install / Instalasi

EN: NumPy is not built into Python. Install it once in the VS Code terminal, then check that it works:
ID: NumPy bukan bawaan Python. Instal sekali di terminal VS Code, lalu cek apakah sudah bisa dipakai:

```bash
python -m pip install numpy
python -c "import numpy; print(numpy.__version__)"
```

EN: Any version from 1.26 works. If NumPy is missing, both files print the install command instead of crashing.
ID: Versi berapa pun mulai 1.26 bisa dipakai. Kalau NumPy belum ada, kedua file mencetak perintah instalnya, bukan error.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `numpy_basics.py` | Lesson code: `np.array`, `dtype`, `astype`, `tolist`, `shape`/`ndim`/`size`, `reshape`/`flatten`/`.T`, `arange`/`linspace`/`zeros`/`ones`/`full`, `default_rng(seed)`, indexing and slicing, vectorized math, broadcasting, boolean masks, `np.where`, statistics with `axis=`, `np.round`, `argmax`/`argsort`, dot product `@` | Kode pembelajaran: `np.array`, `dtype`, `astype`, `tolist`, `shape`/`ndim`/`size`, `reshape`/`flatten`/`.T`, `arange`/`linspace`/`zeros`/`ones`/`full`, `default_rng(seed)`, indexing dan slicing, operasi vektor, broadcasting, boolean mask, `np.where`, statistik dengan `axis=`, `np.round`, `argmax`/`argsort`, perkalian dot `@` |
| `numpy_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `numpy_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |

## How to Run / Cara Menjalankan

```bash
python numpy_basics.py
python numpy_exercises_unsolved.py
```

EN: The checker calls your functions with several arrays (other values and other shapes) and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise and your score. `[RULE]` also appears when a function uses a `for` or `while` loop: in this topic every answer must be vectorized. The file runs even while the functions are still empty.
ID: Checker memanggil fungsimu dengan beberapa array (nilai dan shape yang berbeda) lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal beserta skormu. `[RULE]` juga muncul kalau sebuah fungsi memakai loop `for` atau `while`: di topik ini setiap jawaban harus vectorized. File ini tetap bisa dijalankan walaupun fungsinya masih kosong.

## List vs NumPy Array / List vs Array NumPy

| | Python list | NumPy array |
|---|---|---|
| Create / Membuat | `[88, 92, 85]` | `np.array([88, 92, 85])` |
| Types inside / Tipe isinya | anything, mixed / apa saja, campur | ONE type (`dtype`) / SATU tipe |
| Add 5 to every item / Tambah 5 ke setiap item | loop or comprehension | `scores + 5` |
| `* 2` | repeats the list / mengulang list | multiplies every item / mengalikan setiap item |
| Size / Ukuran | `len(lst)` | `arr.shape`, `arr.size` |
| Table / Tabel | list of lists, `t[r][c]` | 2D array, `t[r, c]`, `t[:, c]` |
| Filter / Menyaring | loop + `if` | mask: `arr[arr >= 65]` |
| Add an item / Menambah item | `.append()` | fixed size / ukuran tetap |
| Speed on big data / Kecepatan di data besar | slow / lambat | fast / cepat (the loop runs in C) |

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Describe an array | Mendeskripsikan array | `shape`, `ndim`, `size` |
| 2 | One line of text to a number table | Satu baris teks menjadi tabel angka | `np.array`, `.astype(float)`, `reshape` |
| 3 | Random scores you can repeat | Nilai acak yang bisa diulang | `np.random.default_rng(seed)`, `integers` |
| 4 | Split inputs and answer (features, label) | Memisahkan input dan jawaban (features, label) | 2D slicing, negative index |
| 5 | Shopping cart with a discount | Keranjang belanja dengan diskon | vectorized math |
| 6 | Bonus points, maximum 100 | Poin bonus, maksimal 100 | broadcasting, `np.where` |
| 7 | Report per course | Laporan per mata kuliah | `mean`/`max`/`argmax` with `axis=0`, `np.round` |
| 8 | Who may take the final exam? | Siapa yang boleh ikut ujian akhir? | `axis=1`, boolean mask |
| 9 | GPA of the whole class (challenge) | IPK seluruh kelas (tantangan) | `np.where` grade points, dot product `@` |
| 10 | Top n students (challenge) | n mahasiswa teratas (tantangan) | `argsort`, `[::-1]`, `.tolist()` |

## Key Takeaways / Poin Penting

- Write `import numpy as np` once, and let array operations replace your loops: `scores + 5`, `prices * quantities`.
  Tulis `import numpy as np` sekali, dan biarkan operasi array menggantikan loop-mu: `scores + 5`, `prices * quantities`.
- Check `.shape` often: `axis=0` gives one result per column, `axis=1` one result per row.
  Sering-sering cek `.shape`: `axis=0` memberi satu hasil per kolom, `axis=1` satu hasil per baris.
- A comparison gives a boolean mask; `arr[mask]` filters, `mask.sum()` counts, `np.where(mask, a, b)` chooses per item.
  Perbandingan menghasilkan boolean mask; `arr[mask]` menyaring, `mask.sum()` menghitung, `np.where(mask, a, b)` memilih per item.
- `table @ vector` is the dot product from Aljabar Linier: one weighted GPA per student in one line.
  `table @ vector` adalah perkalian dot dari Aljabar Linier: satu IPK berbobot per mahasiswa dalam satu baris.
- Inside a function, build a NEW array (`new = scores + bonus`); `scores += bonus` and `scores[mask] = x` change the caller's array.
  Di dalam fungsi, buat array BARU (`new = scores + bonus`); `scores += bonus` dan `scores[mask] = x` mengubah array milik pemanggil.
- AI/ML: a dataset is a 2D array, an image is an array of pixels, and a model mostly multiplies matrices.
  AI/ML: dataset adalah array 2D, gambar adalah array berisi piksel, dan model sebagian besar mengalikan matriks.
