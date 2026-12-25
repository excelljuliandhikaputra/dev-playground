# Topic 20 — Machine Learning: Regression / Topik 20 — Machine Learning: Regresi

EN: Your first real models with scikit-learn: predicting a number, and judging honestly how good the prediction is.
ID: Model sungguhan pertamamu dengan scikit-learn: memprediksi angka, dan menilai dengan jujur seberapa bagus prediksinya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `regression_basics.py` | Lesson code: features and target, train/test split, `fit`/`predict`, coefficients, MAE, RMSE, R2, the baseline, overfitting with a decision tree, `make_pipeline`, cross-validation | Kode pembelajaran: fitur dan target, pembagian train/test, `fit`/`predict`, koefisien, MAE, RMSE, R2, baseline, overfitting dengan decision tree, `make_pipeline`, cross-validation |
| `regression_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `regression_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `study_habits.csv` | Made-up data: 120 students with study hours, sleep hours, attendance, assignments done, commute minutes and final score | Data rekaan: 120 mahasiswa dengan jam belajar, jam tidur, kehadiran, tugas selesai, menit perjalanan, dan nilai akhir |

## Install / Instalasi

EN: scikit-learn is the standard library for classic machine learning. Install it once, together with pandas; NumPy and SciPy come along:
ID: scikit-learn adalah library standar untuk machine learning klasik. Instal sekali, bersama pandas; NumPy dan SciPy ikut terinstal:

```bash
python -m pip install scikit-learn pandas
python -c "import sklearn; print(sklearn.__version__)"
```

EN: The package is called `scikit-learn`, but you import `sklearn`. Keep `study_habits.csv` in the **same folder** as the `.py` files. The scripts find it with `HERE` from Topic 09.
ID: Nama paketnya `scikit-learn`, tapi yang di-import `sklearn`. Simpan `study_habits.csv` di **folder yang sama** dengan file `.py`. Script mencarinya dengan `HERE` dari Topik 09.

## How to Run / Cara Menjalankan

```bash
python regression_basics.py
python regression_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Features and target | Fitur dan target | `df[features]`, `df[target]` |
| 2 | Hide a test set | Menyembunyikan data test | `train_test_split` |
| 3 | Train a linear model | Melatih model linear | `LinearRegression`, `fit` |
| 4 | What did the model learn? | Apa yang dipelajari model? | `coef_`, `intercept_` |
| 5 | Three numbers that judge a model | Tiga angka penilai model | MAE, RMSE, R2 |
| 6 | Better than guessing? | Lebih baik dari menebak? | baseline |
| 7 | See overfitting happen | Melihat overfitting terjadi | `max_depth`, train vs test |
| 8 | Which feature matters most? | Fitur mana yang paling penting? | `make_pipeline`, `StandardScaler` |
| 9 | A fair competition (challenge) | Lomba yang adil (tantangan) | `cross_val_score` |
| 10 | What if? (challenge) | Bagaimana kalau? (tantangan) | `predict` on a one-row table |

## Key Takeaways / Poin Penting

- Never judge a model on the data it was trained on.
  Jangan menilai model dengan data yang dipakai melatihnya.
- Every model follows the same three steps: create, `fit`, `predict`.
  Semua model memakai tiga langkah yang sama: buat, `fit`, `predict`.
- A score means nothing without a baseline.
  Sebuah skor tidak berarti tanpa baseline.
- Great on train, bad on test = overfitting.
  Bagus di train, buruk di test = overfitting.
- Put scaling inside a pipeline, so the test data never leaks into the training.
  Taruh skala di dalam pipeline, supaya data test tidak pernah bocor ke training.
