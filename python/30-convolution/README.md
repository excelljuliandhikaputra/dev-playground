# Topic 30 — How a CNN Sees / Topik 30 — Cara CNN Melihat

EN: The inside of an image classifier: kernels, feature maps, pooling, softmax, and a kernel that learns, with NumPy only.
ID: Isi dari pengenal gambar: kernel, feature map, pooling, softmax, dan kernel yang belajar, hanya dengan NumPy.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `convolution_basics.py` | Lesson code: kernels, convolution, edges in a real digit, padding and stride, max pooling, channels, softmax, reading a Keras model, learning a kernel | Kode pembelajaran: kernel, konvolusi, tepi pada angka asli, padding dan stride, max pooling, channel, softmax, membaca model Keras, melatih kernel |
| `convolution_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `convolution_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: The exercises need only NumPy and pandas; the lesson and `--digits` use scikit-learn. You don't need Keras or TensorFlow. First finish Topic 27, and redo its training loop without looking.
ID: Soalnya hanya butuh NumPy dan pandas; materi dan `--digits` memakai scikit-learn. Kamu tidak butuh Keras atau TensorFlow. Selesaikan dulu Topik 27, dan tulis ulang loop training-nya tanpa melihat.

## How to Run / Cara Menjalankan

```bash
python convolution_basics.py
python convolution_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do the exercises in order: later ones reuse earlier ones.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan berurutan: soal belakang memakai ulang soal depan.

## Your Functions on Real Digits / Fungsimu pada Angka Asli

```bash
python convolution_exercises_solved.py --digits
```

EN: When Exercise 8 passes, this command trains the same simple model twice: once on the raw pixels, once on your feature maps. The column `moved` uses the same test images, moved one pixel to the right. Typical output (it can differ a little with another version of scikit-learn):
ID: Kalau Soal 8 sudah benar, perintah ini melatih model sederhana yang sama dua kali: sekali dengan piksel mentah, sekali dengan feature map buatanmu. Kolom `moved` memakai gambar test yang sama, digeser satu piksel ke kanan. Contoh output (bisa sedikit berbeda dengan versi scikit-learn lain):

```text
input          columns    test   moved
raw pixels          64   0.969   0.396
feature maps        54   0.978   0.689
```

EN: Fewer columns, slightly better, and much less confused by the shift. In a real CNN the kernels are not chosen by hand but learned, as in Exercise 10.
ID: Kolomnya lebih sedikit, hasilnya sedikit lebih baik, dan jauh lebih tahan terhadap pergeseran. Di CNN sungguhan, kernel-nya tidak dipilih manual, tapi dipelajari seperti di Soal 10.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | One window, one score | Satu jendela, satu skor | slicing, weighted sum |
| 2 | How big is the result? | Seberapa besar hasilnya? | padding, stride |
| 3 | Padding | Padding | border of zeros |
| 4 | Slide the kernel over the image | Menggeser kernel di atas gambar | convolution |
| 5 | Keep the biggest | Simpan yang terbesar | max pooling |
| 6 | One layer of a CNN | Satu layer CNN | feature maps, ReLU |
| 7 | From numbers to chances | Dari angka ke peluang | softmax |
| 8 | From images to a table | Dari gambar ke tabel | flatten, features |
| 9 | Your own `model.summary()` (challenge) | `model.summary()` buatanmu (tantangan) | shapes, number of weights |
| 10 | Let the computer find the kernel (challenge) | Biarkan komputer menemukan kernel-nya (tantangan) | gradient descent |

## Key Takeaways / Poin Penting

- A kernel is a small pattern detector. The feature map shows where the pattern is.
  Kernel adalah pendeteksi pola kecil. Feature map menunjukkan di mana polanya.
- The same few weights are used at every position, so a CNN needs far fewer weights and finds a pattern anywhere.
  Beberapa bobot yang sama dipakai di setiap posisi, jadi CNN butuh jauh lebih sedikit bobot dan menemukan pola di mana saja.
- Pooling makes the map smaller and small shifts less important.
  Pooling memperkecil map dan membuat pergeseran kecil tidak terlalu berpengaruh.
- Nobody chooses the kernels: they are weights, learned with gradient descent.
  Tidak ada yang memilih kernel-nya: kernel adalah bobot, dipelajari dengan gradient descent.
- You can calculate every shape and every number of `model.summary()` by hand.
  Kamu bisa menghitung setiap bentuk dan setiap angka di `model.summary()` dengan tangan.
