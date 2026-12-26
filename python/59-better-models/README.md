# Topic 59 — Better Models / Topik 59 — Model yang Lebih Baik

EN: Grade models honestly, find the best settings, keep weights small, and build gradient boosting yourself, one of the strongest methods for tables.
ID: Menilai model dengan jujur, mencari pengaturan terbaik, menjaga bobot tetap kecil, dan membuat sendiri gradient boosting, salah satu metode terkuat untuk data tabel.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `better_models_basics.py` | Lesson code: cross-validation, grid search, ridge, early stopping, stumps, boosting, stacking, and the same with scikit-learn | Kode pembelajaran: cross-validation, grid search, ridge, early stopping, stump, boosting, stacking, dan hal yang sama dengan scikit-learn |
| `better_models_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `better_models_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

```bash
python -m pip install numpy pandas scikit-learn
```

EN: You need Topic 20. Topic 31 (matrices) helps in Exercise 4, and Topic 35 (trees) in Exercise 6.
ID: Kamu butuh Topik 20. Topik 31 (matriks) membantu di Soal 4, dan Topik 35 (pohon) di Soal 6.

## How to Run / Cara Menjalankan

```bash
python better_models_basics.py
python better_models_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 2 and 9 use Exercise 1. Exercises 8 and 10 use Exercises 6 and 7.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 2 dan 9 memakai Soal 1. Soal 8 dan 10 memakai Soal 6 dan 7.

## Compare Them / Bandingkan

```bash
python better_models_exercises_solved.py --compare
```

EN: 442 real patients with diabetes: how much worse is the illness after one year? Your boosting should reach the same test error as scikit-learn with the same settings. Here the simple ridge model is a little better than boosting. That is normal for small, noisy data, so always try a simple model first.
ID: 442 pasien diabetes sungguhan: seberapa memburuk penyakitnya setelah satu tahun? Boosting buatanmu seharusnya mencapai error tes yang sama dengan scikit-learn pada pengaturan yang sama. Di sini model ridge yang sederhana sedikit lebih baik dari boosting. Itu wajar untuk data yang kecil dan penuh noise, jadi selalu coba model sederhana dulu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Everybody is tested once | Semua dites satu kali | folds |
| 2 | An honest grade | Nilai yang jujur | cross-validation |
| 3 | Try everything | Coba semuanya | grid search, `itertools.product` |
| 4 | Keep the weights small | Jaga bobot tetap kecil | ridge regression |
| 5 | Stop when it doesn't get better | Berhenti saat tidak membaik | early stopping, generators |
| 6 | A tree with one question | Pohon dengan satu pertanyaan | stump, squared error |
| 7 | Many small corrections | Banyak koreksi kecil | additive model |
| 8 | Learn from what is still wrong | Belajar dari yang masih salah | gradient boosting |
| 9 | Let the models work together (challenge) | Biarkan model bekerja sama (tantangan) | stacking, out-of-fold predictions |
| 10 | Boosting for yes or no (challenge) | Boosting untuk ya atau tidak (tantangan) | log loss, chances |

## Key Takeaways / Poin Penting

- One split is luck, k folds are a measurement.
  Satu pembagian itu keberuntungan, k fold itu pengukuran.
- The best of 100 tries looks better than it is. Keep untouched test data.
  Yang terbaik dari 100 percobaan terlihat lebih bagus dari kenyataan. Simpan data tes yang belum tersentuh.
- Many weak models that correct each other make a strong one.
  Banyak model lemah yang saling mengoreksi menjadi satu model kuat.
- Small steps and stopping early protect against learning by heart.
  Langkah kecil dan berhenti lebih awal melindungi dari menghafal.
- Begin with the simplest model. Sometimes it wins.
  Mulai dari model yang paling sederhana. Kadang ia menang.
