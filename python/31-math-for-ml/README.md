# Topic 31 — Math for Machine Learning / Topik 31 — Matematika untuk Machine Learning

EN: The linear algebra and calculus behind every model, written as small programs: dot product, matrices, elimination, eigenvectors, derivatives, and the chain rule.
ID: Aljabar linier dan kalkulus di balik setiap model, ditulis sebagai program kecil: dot product, matriks, eliminasi, vektor eigen, turunan, dan aturan rantai.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `math_basics.py` | Lesson code: vectors, angles, matrices as machines, determinant, Gaussian elimination, eigenvectors, power rule, chain rule, normal equation | Kode pembelajaran: vektor, sudut, matriks sebagai mesin, determinan, eliminasi Gauss, vektor eigen, aturan pangkat, aturan rantai, persamaan normal |
| `math_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `math_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 14 (NumPy). Exercises 1-6 and 9 fit next to a Linear Algebra course, so you can do them earlier than the study plan says. For Exercises 7, 8 and 10 it helps to know Topic 19, 20 and 25.
ID: Kamu butuh Topik 14 (NumPy). Soal 1-6 dan 9 cocok dikerjakan bersama kuliah Aljabar Linier, jadi boleh lebih awal dari jadwal belajar. Untuk Soal 7, 8, dan 10, sebaiknya kamu sudah mengenal Topik 19, 20, dan 25.

## How to Run / Cara Menjalankan

```bash
python math_basics.py
python math_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The dot product, by hand | Dot product dengan tangan | `zip`, `ValueError` |
| 2 | Matrix times matrix, by hand | Matriks kali matriks dengan tangan | rows and columns |
| 3 | Turn a drawing | Memutar gambar | rotation matrix |
| 4 | The angle between two vectors | Sudut antara dua vektor | cosine, `np.clip` |
| 5 | The determinant, by hand | Determinan dengan tangan | 2 x 2 and 3 x 3 |
| 6 | The derivative of a polynomial | Turunan polinom | power rule |
| 7 | The chain rule for one neuron | Aturan rantai untuk satu neuron | backpropagation |
| 8 | Linear regression in one step | Regresi linear dalam satu langkah | normal equation |
| 9 | Gaussian elimination (challenge) | Eliminasi Gauss (tantangan) | pivots, row operations |
| 10 | Power iteration (challenge) | Power iteration (tantangan) | eigenvectors |

## Key Takeaways / Poin Penting

- A dot product measures how much two vectors agree. Every neuron is one.
  Dot product mengukur seberapa searah dua vektor. Setiap neuron adalah dot product.
- The columns of a matrix show where the unit arrows land.
  Kolom matriks menunjukkan tempat panah satuan mendarat.
- Determinant 0 = information is lost: no inverse, no single solution.
  Determinan 0 = informasi hilang: tidak ada invers, tidak ada solusi tunggal.
- The chain rule multiplies the slopes along the way. That is all of backpropagation.
  Aturan rantai mengalikan kemiringan di sepanjang jalan. Itulah seluruh backpropagation.
- Compare floats with a small border, never with ==.
  Bandingkan float dengan batas kecil, jangan dengan ==.
