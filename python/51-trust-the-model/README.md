# Topic 51 — Can You Trust This Model? / Topik 51 — Bisakah Model Ini Dipercaya?

EN: Is "80%" really 80%? What does the model look at, does it work for everybody, and will it still work next year? You answer all of this without opening the model.
ID: Apakah "80%" benar-benar 80%? Apa yang dilihat model, apakah ia bekerja untuk semua orang, dan apakah tahun depan masih bekerja? Semuanya kamu jawab tanpa membuka modelnya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `trust_basics.py` | Lesson code: AUC, Brier score, calibration, costs, permutation importance, groups, drift, strange rows, counterfactuals | Kode pembelajaran: AUC, Brier score, kalibrasi, biaya, permutation importance, kelompok, drift, baris aneh, counterfactual |
| `trust_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `trust_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 21 (precision, recall, threshold) first; Topic 22 helps. The exercises need NumPy and pandas. Only `--audit` needs scikit-learn and the data file of Topic 22.
ID: Selesaikan dulu Topik 21 (precision, recall, threshold); Topik 22 membantu. Soalnya butuh NumPy dan pandas. Hanya `--audit` yang butuh scikit-learn dan file data Topik 22.

## How to Run / Cara Menjalankan

```bash
python trust_basics.py
python trust_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 4 and 9 use the same way of cutting chances into parts.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 4 dan 9 memakai cara yang sama untuk memotong peluang menjadi bagian.

## The Audit / Auditnya

```bash
python trust_exercises_solved.py --audit
```

EN: When all exercises pass, your functions examine three models on the (made-up) students of Topic 22. Part of the output; the numbers can differ a little with another version of scikit-learn:
ID: Kalau semua soal sudah benar, fungsimu memeriksa tiga model dengan data mahasiswa (rekaan) dari Topik 22. Sebagian output-nya; angkanya bisa sedikit berbeda dengan versi scikit-learn lain:

```text
model                     AUC   error   skill
logistic regression     0.906   0.120    0.50
overfitted forest       0.831   0.169    0.30

     count  flagged  found  alarm        (part-time job)
no     255     0.40   0.83   0.16
yes    110     0.38   0.66   0.06
```

EN: The model finds 83% of the students in trouble who don't work, but only 66% of those with a job. The overall numbers don't show this. Why could that be? Which column did the model not get? Look into `audit()`.
ID: Modelnya menemukan 83% mahasiswa bermasalah yang tidak bekerja, tapi hanya 66% dari yang punya pekerjaan. Angka keseluruhannya tidak menunjukkan ini. Kenapa bisa begitu? Kolom apa yang tidak diberikan ke model? Lihat isi `audit()`.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Does it put the right ones on top? | Apakah yang tepat ada di atas? | AUC |
| 2 | "90% sure" and wrong is expensive | "90% yakin" tapi salah itu mahal | Brier score |
| 3 | What does a mistake cost? | Berapa biaya sebuah kesalahan? | threshold from costs |
| 4 | Does 70% mean 70%? | Apakah 70% berarti 70%? | calibration, `groupby` |
| 5 | What does the model really look at? | Apa yang sebenarnya dilihat model? | permutation importance |
| 6 | Good for everybody? | Bagus untuk semua orang? | numbers per group |
| 7 | The world has changed | Dunia sudah berubah | drift, PSI |
| 8 | "I don't know" is an answer, too | "Aku tidak tahu" juga jawaban | `between`, `isin` |
| 9 | Teach it to be honest (challenge) | Ajari model jujur (tantangan) | repairing chances |
| 10 | "And what can I do about it?" (challenge) | "Lalu apa yang bisa kulakukan?" (tantangan) | `combinations`, `product` |

## Key Takeaways / Poin Penting

- A good order and honest chances are two different things.
  Urutan yang bagus dan peluang yang jujur adalah dua hal yang berbeda.
- The threshold comes from the costs, not from 0.5.
  Threshold berasal dari biayanya, bukan dari 0.5.
- Important for the model doesn't mean that it is the cause.
  Penting untuk model bukan berarti penyebabnya.
- Always look at every group, and always show how many people are in it.
  Selalu lihat setiap kelompok, dan selalu tampilkan jumlah orangnya.
- A model never tells you that the world has changed. You have to check.
  Model tidak pernah memberitahumu bahwa dunia sudah berubah. Kamu yang harus memeriksa.
