# Topic 44 — Autograd from Scratch / Topik 44 — Autograd dari Nol

EN: How can PyTorch train any network without anyone writing down the slopes? Build the trick yourself: numbers that remember where they came from.
ID: Bagaimana PyTorch bisa melatih network apa pun tanpa ada yang menuliskan slope-nya? Buat sendiri triknya: angka yang ingat dari mana ia berasal.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `autograd_basics.py` | Lesson code: measuring a slope, small steps, parents, the walk from back to front, several roads, the right order, learning, PyTorch side by side | Kode pembelajaran: mengukur slope, langkah kecil, parent, jalan dari belakang ke depan, beberapa jalan, urutan yang benar, belajar, perbandingan dengan PyTorch |
| `autograd_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `autograd_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 27 (neural network), Topic 31 (chain rule) and Topic 43 (special methods) first. Only plain Python. This is the last step before PyTorch.
ID: Selesaikan dulu Topik 27 (neural network), Topik 31 (chain rule), dan Topik 43 (special method). Hanya Python biasa. Ini langkah terakhir sebelum PyTorch.

## How to Run / Cara Menjalankan

```bash
python autograd_basics.py
python autograd_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do the exercises in order: the class `Value` calls your functions from Exercises 2 to 4.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan berurutan: class `Value` memanggil fungsimu dari Soal 2 sampai 4.

## Your Autograd at Work / Autograd Buatanmu Bekerja

```bash
python autograd_exercises_solved.py --learn
```

EN: Points in the middle belong to one group, the ring around them to the other. A straight line can't separate them. Your code trains two networks in a few seconds:
ID: Titik di tengah termasuk satu kelompok, cincin di sekelilingnya kelompok lain. Garis lurus tidak bisa memisahkannya. Kodemu melatih dua network dalam beberapa detik:

```text
[2, 1]        3 parameters   loss 0.649 -> 0.237   new points right: 23 of 40
[2, 8, 1]    33 parameters   loss 0.487 -> 0.076   new points right: 36 of 40
```

EN: It also draws what the bigger network has learned.
ID: Program ini juga menggambar apa yang dipelajari network yang lebih besar.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Measure it | Ukur saja | two points |
| 2 | Plus | Tambah | parents and slopes |
| 3 | Times | Kali | parents and slopes |
| 4 | To the power of n | Pangkat n | power rule |
| 5 | The bend in the line | Tekukan di garis | `relu` |
| 6 | Parents first | Parent dulu | recursion, `set` |
| 7 | The chain rule, for everything at once | Chain rule, untuk semuanya sekaligus | `+=`, `reversed` |
| 8 | One neuron | Satu neuron | using `Value` |
| 9 | Many neurons (challenge) | Banyak neuron (tantangan) | a class with layers |
| 10 | Learn (challenge) | Belajar (tantangan) | gradient descent |

## Key Takeaways / Poin Penting

- Every long calculation is a chain of small steps with easy slopes.
  Setiap perhitungan panjang adalah rangkaian langkah kecil dengan slope yang mudah.
- One walk from back to front gives all slopes at once.
  Satu kali jalan dari belakang ke depan memberi semua slope sekaligus.
- Several roads to the same number: add them, so `+=`.
  Beberapa jalan ke angka yang sama: jumlahkan, jadi `+=`.
- Old grads must be set to zero before the next step.
  Grad lama harus dinolkan sebelum langkah berikutnya.
- Check a clever method with a simple, slow one.
  Periksa cara yang cerdas dengan cara yang sederhana dan lambat.
