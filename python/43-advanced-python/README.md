# Topic 43 — Advanced Python / Topik 43 — Python Tingkat Lanjut

EN: Write classes and functions like the authors of scikit-learn and PyTorch: special methods, dataclass, property, generators, abstract classes, decorators and context managers.
ID: Menulis class dan fungsi seperti pembuat scikit-learn dan PyTorch: special method, dataclass, property, generator, class abstrak, decorator, dan context manager.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `advanced_basics.py` | Lesson code: `__repr__`, `__eq__`, `__getitem__`, `@dataclass`, `@property`, `yield`, `ABC`, composition, `@wraps`, `with` | Kode pembelajaran: `__repr__`, `__eq__`, `__getitem__`, `@dataclass`, `@property`, `yield`, `ABC`, komposisi, `@wraps`, `with` |
| `advanced_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `advanced_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 10 (classes) and Topic 12 first. Only plain Python. This topic fits well next to a course on object-oriented programming, and it is good preparation for PyTorch.
ID: Selesaikan dulu Topik 10 (class) dan Topik 12. Hanya Python biasa. Topik ini cocok dikerjakan bersamaan dengan kuliah pemrograman berorientasi objek, dan persiapan yang baik untuk PyTorch.

## How to Run / Cara Menjalankan

```bash
python advanced_basics.py
python advanced_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Some exercises are a whole class: replace the `pass` with all the methods.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Beberapa soal berupa class utuh: ganti `pass` dengan semua method-nya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Objects that behave like numbers | Objek yang berperilaku seperti angka | `__repr__`, `__eq__`, `__add__` |
| 2 | Your own kind of list | List buatanmu sendiri | `__len__`, `__getitem__` |
| 3 | Less typing | Lebih sedikit mengetik | `@dataclass`, `__post_init__` |
| 4 | An attribute that thinks | Atribut yang berpikir | `@property`, setter |
| 5 | One portion at a time | Satu porsi setiap kali | `yield` |
| 6 | Keep the promise | Tepati janjinya | `ABC`, `fit` and `predict` |
| 7 | A wrapper around a function | Pembungkus sebuah fungsi | decorator, `@wraps` |
| 8 | Objects that work together | Objek yang bekerja sama | composition, a small `Pipeline` |
| 9 | A decorator with a setting (challenge) | Decorator dengan pengaturan (tantangan) | three nested functions |
| 10 | Clean up, whatever happens (challenge) | Merapikan, apa pun yang terjadi (tantangan) | `__enter__`, `__exit__` |

## Key Takeaways / Poin Penting

- Python calls special methods for you: `a + b` is `a.__add__(b)`.
  Python memanggil special method untukmu: `a + b` adalah `a.__add__(b)`.
- Store a value once, and calculate everything else from it.
  Simpan sebuah nilai sekali saja, dan hitung sisanya dari sana.
- A generator works on one piece at a time and needs almost no memory.
  Generator mengerjakan satu bagian setiap kali dan hampir tidak butuh memori.
- Ask "is a" or "has a" before you inherit.
  Tanyakan "adalah" atau "punya" sebelum memakai inheritance.
- Use these tools when they make the code simpler, not to show off.
  Pakai alat ini kalau membuat kode lebih sederhana, bukan untuk pamer.
