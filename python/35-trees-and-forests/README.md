# Topic 35 — Trees and Forests from Scratch / Topik 35 — Pohon Keputusan dan Forest dari Nol

EN: What is inside `DecisionTreeClassifier` and `RandomForestClassifier`: you build both yourself, with NumPy only.
ID: Isi dari `DecisionTreeClassifier` dan `RandomForestClassifier`: kamu membuat keduanya sendiri, hanya dengan NumPy.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `trees_basics.py` | Lesson code: Gini, limits, weighted average, a tree as a dict, recursion, overfitting, bootstrap, voting | Kode pembelajaran: Gini, batas, rata-rata berbobot, pohon sebagai dict, rekursi, overfitting, bootstrap, pemungutan suara |
| `trees_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `trees_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 21 (classification) and Topic 24 (recursion) first. Only the `--compare` option needs scikit-learn.
ID: Selesaikan dulu Topik 21 (klasifikasi) dan Topik 24 (rekursi). Hanya pilihan `--compare` yang butuh scikit-learn.

## How to Run / Cara Menjalankan

```bash
python trees_basics.py
python trees_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do the exercises in order: every one uses the ones before.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan soalnya berurutan: setiap soal memakai soal sebelumnya.

## Your Forest against scikit-learn / Forest-mu melawan scikit-learn

```bash
python trees_exercises_solved.py --compare
```

EN: When Exercise 10 passes, this trains your models on 200 rows of real data and tests them on 369 others. It takes about 10 seconds or more, because your code is plain Python. Typical output:
ID: Kalau Soal 10 sudah benar, perintah ini melatih modelmu dengan 200 baris data asli dan mengujinya dengan 369 baris lain. Butuh sekitar 10 detik atau lebih, karena kodemu Python biasa. Contoh output:

```text
model                         train   test
my tree                       1.000  0.921
my forest, 5 trees            0.990  0.927
my forest, 40 trees           1.000  0.932
scikit-learn tree             1.000  0.919
scikit-learn forest, 40       1.000  0.940
```

EN: The differences are small: one or two percent is only a handful of rows here. Another `random_state` can change the order.
ID: Selisihnya kecil: satu atau dua persen hanya beberapa baris di sini. `random_state` lain bisa mengubah urutannya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | How mixed is a group? | Seberapa campur sebuah kelompok? | Gini |
| 2 | The answer of a group | Jawaban sebuah kelompok | `np.unique`, `argmax` |
| 3 | Where could you cut? | Di mana bisa dipotong? | slicing neighbours |
| 4 | How good is a question? | Seberapa bagus sebuah pertanyaan? | weighted average |
| 5 | The best question | Pertanyaan terbaik | trying everything |
| 6 | Walk down the tree | Menyusuri pohon | nested dicts |
| 7 | Grow a tree | Menumbuhkan pohon | recursion, base cases |
| 8 | A model you can read | Model yang bisa dibaca | recursion with text |
| 9 | Many different trees (challenge) | Banyak pohon yang berbeda (tantangan) | bootstrap, random columns |
| 10 | Let them vote (challenge) | Biarkan mereka memilih (tantangan) | majority vote |

## Key Takeaways / Poin Penting

- A tree asks yes/no questions about one column at a time.
  Pohon mengajukan pertanyaan ya/tidak tentang satu kolom setiap kali.
- The best question makes the purest groups: the lowest weighted Gini.
  Pertanyaan terbaik membuat kelompok paling murni: Gini berbobot terendah.
- A deep tree learns the training data by heart.
  Pohon yang dalam menghafal data training.
- A forest is better than its trees only because the trees are different.
  Forest lebih baik dari pohonnya hanya karena pohon-pohonnya berbeda.
- Trees don't need scaling.
  Pohon tidak butuh scaling.
