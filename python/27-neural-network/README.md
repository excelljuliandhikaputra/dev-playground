# Topic 27 — Neural Network from Scratch / Topik 27 — Neural Network dari Nol

EN: Building a neural network with NumPy only: forward pass, loss, backpropagation, and training.
ID: Membuat neural network hanya dengan NumPy: forward pass, loss, backpropagation, dan training.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `neural_network_basics.py` | Lesson code: one neuron, the XOR problem, ReLU and sigmoid, layers as matrices, forward pass, cross-entropy, backward pass, gradient check, training, `MLPClassifier` | Kode pembelajaran: satu neuron, masalah XOR, ReLU dan sigmoid, layer sebagai matriks, forward pass, cross-entropy, backward pass, cek gradien, training, `MLPClassifier` |
| `neural_network_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `neural_network_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: The exercises need only NumPy and pandas; the last section of the lesson uses scikit-learn. This is the hardest module. First redo Exercise 5-7 of Topic 19 without looking: this is the same loop with more knobs. Go through section 7 (the backward pass) twice, and write down the shape of every array on paper.
ID: Soalnya hanya butuh NumPy dan pandas; bagian terakhir materi memakai scikit-learn. Ini modul tersulit. Kerjakan ulang dulu Soal 5-7 dari Topik 19 tanpa melihat: ini loop yang sama dengan lebih banyak tombol. Baca bagian 7 (backward pass) dua kali, dan tulis bentuk setiap array di kertas.

## How to Run / Cara Menjalankan

```bash
python neural_network_basics.py
python neural_network_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do the exercises in order: later ones reuse earlier ones.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan berurutan: soal belakang memakai ulang soal depan.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | ReLU | ReLU | `np.maximum` |
| 2 | Sigmoid | Sigmoid | `np.exp` |
| 3 | Random weights | Bobot acak | shapes, `default_rng` |
| 4 | From input to prediction | Dari input ke prediksi | forward pass |
| 5 | The loss | Loss | cross-entropy, `np.clip` |
| 6 | Backpropagation | Backpropagation | blame flows backwards |
| 7 | The training loop | Loop training | gradient descent on 4 arrays |
| 8 | How often is it right? | Seberapa sering benar? | accuracy |
| 9 | Check backpropagation (challenge) | Memeriksa backpropagation (tantangan) | measured slopes |
| 10 | How many neurons? (challenge) | Berapa neuron? (tantangan) | tuning on a check part |

## Key Takeaways / Poin Penting

- One neuron = one straight line. A hidden layer combines several lines into any shape.
  Satu neuron = satu garis lurus. Hidden layer menggabungkan beberapa garis menjadi bentuk apa pun.
- Without an activation function, many layers are no better than one.
  Tanpa fungsi aktivasi, banyak layer tidak lebih baik dari satu.
- Backpropagation = pass the error back through the weights, and update every weight a little.
  Backpropagation = teruskan error mundur lewat bobot, lalu ubah setiap bobot sedikit.
- Start with random weights, otherwise all neurons learn the same thing.
  Mulai dengan bobot acak, kalau tidak, semua neuron belajar hal yang sama.
- A wrong gradient gives no error message. Measure it.
  Gradien yang salah tidak memberi pesan error. Ukur.
