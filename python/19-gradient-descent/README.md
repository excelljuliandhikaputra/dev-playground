# Topic 19 — Gradient Descent from Scratch / Topik 19 — Gradient Descent dari Nol

EN: Building the engine of machine learning yourself, with NumPy only: a model, a loss, and small steps downhill.
ID: Membuat mesin utama machine learning sendiri, hanya dengan NumPy: model, loss, dan langkah kecil menuruni bukit.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `gradient_descent_basics.py` | Lesson code: a linear model, mean squared error, slope, gradient descent, the learning rate, gradients of `w` and `b`, the training loop, several features with `@`, scaling | Kode pembelajaran: model linear, mean squared error, kemiringan, gradient descent, learning rate, gradien `w` dan `b`, loop training, beberapa fitur dengan `@`, skala |
| `gradient_descent_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `gradient_descent_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Only NumPy is needed. This is the hardest idea of the whole series, and the code is short: 1-10 lines per exercise. Read section 3 and 4 of the lesson twice, and draw the hill on paper. You don't need calculus; the lesson gives you the two formulas and shows where they come from.
ID: Hanya butuh NumPy. Ini ide tersulit dari seluruh rangkaian, dan kodenya pendek: 1-10 baris per soal. Baca bagian 3 dan 4 di materi dua kali, dan gambar bukitnya di kertas. Kamu tidak perlu kalkulus; materi memberi kedua rumusnya dan menunjukkan asalnya.

## How to Run / Cara Menjalankan

```bash
python gradient_descent_basics.py
python gradient_descent_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do the exercises in order: later ones reuse earlier ones.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan berurutan: soal belakang memakai ulang soal depan.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The model | Modelnya | `w * x + b` |
| 2 | The loss | Loss | mean squared error |
| 3 | Measure a slope | Mengukur kemiringan | a function as an argument |
| 4 | Walk downhill | Berjalan turun | `x = x - rate * slope` |
| 5 | The slopes of `w` and `b` | Kemiringan `w` dan `b` | gradients |
| 6 | Turn the knobs once | Putar tombolnya sekali | one training step |
| 7 | Train the model | Latih modelnya | epochs, list of losses |
| 8 | Tune the learning rate | Menyetel learning rate | hyperparameter |
| 9 | Several features (challenge) | Beberapa fitur (tantangan) | `X @ weights`, `X.T @ error` |
| 10 | Scale, train, predict (challenge) | Skala, latih, prediksi (tantangan) | training mean and std for new data |

## Key Takeaways / Poin Penting

- Training = finding the `w` and `b` with the smallest loss.
  Training = mencari `w` dan `b` dengan loss terkecil.
- The gradient points uphill, so you step in the opposite direction: minus.
  Gradien menunjuk ke atas, jadi langkahmu ke arah sebaliknya: minus.
- Learning rate too small = slow; too large = the loss explodes.
  Learning rate terlalu kecil = lambat; terlalu besar = loss meledak.
- Scale features first, and use the mean and std of the TRAINING data for new data.
  Skalakan fitur dulu, dan pakai mean dan std data TRAINING untuk data baru.
- Neural networks learn with this same loop, only with many more knobs.
  Neural network belajar dengan loop yang sama, hanya tombolnya jauh lebih banyak.
