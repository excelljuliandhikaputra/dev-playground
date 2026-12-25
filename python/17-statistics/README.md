# Topic 17 — Statistics / Topik 17 — Statistika

EN: Learning the statistics that machine learning uses every day: center, spread, outliers, scaling, correlation and probability.
ID: Belajar statistika yang dipakai machine learning setiap hari: pusat data, sebaran, outlier, skala, korelasi, dan peluang.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `statistics_basics.py` | Lesson code: mean, median, mode, variance, standard deviation, quartiles, IQR, the normal distribution, z-score, min-max scaling, correlation, simulation, confidence interval | Kode pembelajaran: mean, median, modus, varians, simpangan baku, kuartil, IQR, distribusi normal, z-score, skala min-max, korelasi, simulasi, interval kepercayaan |
| `statistics_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `statistics_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `study_habits.csv` | Made-up data: 120 students with study hours, sleep hours, attendance, assignments done, commute minutes and final score | Data rekaan: 120 mahasiswa dengan jam belajar, jam tidur, kehadiran, tugas selesai, menit perjalanan, dan nilai akhir |

## Install / Instalasi

EN: Only NumPy and pandas, which you already installed for Topic 14 and 15. Keep `study_habits.csv` in the **same folder** as the `.py` files. The scripts find it with `HERE` from Topic 09.
ID: Hanya NumPy dan pandas, yang sudah kamu instal untuk Topik 14 dan 15. Simpan `study_habits.csv` di **folder yang sama** dengan file `.py`. Script mencarinya dengan `HERE` dari Topik 09.

## How to Run / Cara Menjalankan

```bash
python statistics_basics.py
python statistics_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Loops are forbidden here: use NumPy and pandas.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Loop dilarang di sini: pakai NumPy dan pandas.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Mean, median and mode | Mean, median, dan modus | `mean`, `median`, `mode` |
| 2 | Range and two standard deviations | Range dan dua simpangan baku | `std()` and `std(ddof=1)` |
| 3 | Quartiles and IQR | Kuartil dan IQR | `np.percentile` |
| 4 | Find outliers | Mencari outlier | 1.5 × IQR rule, `\|` |
| 5 | Standardize | Standardisasi | z-score, std of 0 |
| 6 | Scale every column to 0-1 | Skala setiap kolom ke 0-1 | min-max, `axis=0` |
| 7 | Correlation in words | Korelasi dalam kata-kata | `np.corrcoef` |
| 8 | Probability by simulation | Peluang lewat simulasi | `default_rng`, mean of True/False |
| 9 | The strongest feature (challenge) | Fitur terkuat (tantangan) | `df.corr`, `idxmax` |
| 10 | Compare groups with an interval (challenge) | Membandingkan kelompok dengan interval (tantangan) | `groupby`, 95% confidence interval |

## Key Takeaways / Poin Penting

- The mean moves with outliers, the median hardly does. Always look at both.
  Mean terpengaruh outlier, median hampir tidak. Selalu lihat keduanya.
- NumPy's `std()` divides by n, pandas' `std()` by n - 1. Know which one you use.
  `std()` NumPy membagi dengan n, `std()` pandas dengan n - 1. Ketahui yang kamu pakai.
- A z-score says how many standard deviations a value is from the mean.
  Z-score menunjukkan berapa simpangan baku jarak sebuah nilai dari mean.
- r only measures straight-line relations, and correlation is not causation.
  r hanya mengukur hubungan garis lurus, dan korelasi bukan sebab-akibat.
- A small group gives an uncertain average: look at the interval.
  Kelompok kecil memberi rata-rata yang tidak pasti: lihat intervalnya.
