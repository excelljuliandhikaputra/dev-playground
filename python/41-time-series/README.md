# Topic 41 — Time Series: Data with Dates / Topik 41 — Data Waktu

EN: Real dates, missing days, moving averages, and honest forecasts: can a model beat "the same as last week"?
ID: Tanggal sungguhan, hari yang hilang, rata-rata bergerak, dan ramalan yang jujur: bisakah sebuah model mengalahkan "sama seperti minggu lalu"?

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `time_basics.py` | Lesson code: `to_datetime`, dates as index, `asfreq`, `resample`, `rolling`, `shift`, baselines, leakage, backtesting | Kode pembelajaran: `to_datetime`, tanggal sebagai index, `asfreq`, `resample`, `rolling`, `shift`, baseline, leakage, backtesting |
| `time_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `time_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `canteen_sales.csv` | Made-up data: portions sold per day by a campus canteen, September 2025 to December 2026. Closed on Sundays, quiet during semester breaks, a few double and late lines | Data rekaan: porsi yang terjual per hari di sebuah kantin kampus, September 2025 sampai Desember 2026. Tutup di hari Minggu, sepi saat libur semester, ada beberapa baris ganda dan terlambat |

## Before You Start / Sebelum Mulai

EN: Finish Topic 15 (pandas) first. Exercises 7-10 are easier after Topic 20. Only the `--forecast` option needs scikit-learn.
ID: Selesaikan dulu Topik 15 (pandas). Soal 7-10 lebih mudah setelah Topik 20. Hanya pilihan `--forecast` yang butuh scikit-learn.

## How to Run / Cara Menjalankan

```bash
python time_basics.py
python time_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. From Exercise 3 on, the data has every day exactly once.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Mulai Soal 3, datanya berisi setiap hari tepat satu kali.

## Predict the Canteen / Meramal Kantin

```bash
python time_exercises_solved.py --forecast
```

EN: When all exercises pass, this uses your functions on `canteen_sales.csv`. Part of the output (the numbers can differ a little with another version of scikit-learn):
ID: Kalau semua soal sudah benar, perintah ini memakai fungsimu pada `canteen_sales.csv`. Sebagian output-nya (angkanya bisa sedikit berbeda dengan versi scikit-learn lain):

```text
One day ahead, the last 112 days
  yesterday   51.3
  mean_7      52.6
  last_week   12.4
  model       13.5
```

EN: These are average errors in portions per day, so lower is better. The random forest LOSES against "the same as last week". That is not a mistake in your code. The model learned from months with a semester break without knowing that there was one. Challenge 26 in the [study plan](../STUDY_PLAN.md) shows how to win, without any model.
ID: Ini rata-rata error dalam porsi per hari, jadi makin kecil makin baik. Random forest-nya KALAH dari "sama seperti minggu lalu". Itu bukan kesalahan di kodemu. Modelnya belajar dari bulan-bulan yang berisi libur semester tanpa tahu bahwa ada libur. Tantangan 26 di [jadwal belajar](../STUDY_PLAN.md) menunjukkan cara menang, tanpa model sama sekali.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | From a table to a time series | Dari tabel ke data waktu | `to_datetime`, `groupby` |
| 2 | The days that aren't there | Hari yang tidak ada | `asfreq` |
| 3 | The month report | Laporan bulanan | `resample` |
| 4 | Which day is the busiest? | Hari apa yang paling ramai? | `day_of_week` |
| 5 | Look through the noise | Melihat menembus noise | `rolling` |
| 6 | Better than last week? | Lebih baik dari minggu lalu? | `shift` |
| 7 | The future is the test | Masa depan adalah ujiannya | `iloc`, no shuffling |
| 8 | Three guesses without a model | Tiga tebakan tanpa model | baselines, `date_range` |
| 9 | Only what you knew yesterday (challenge) | Hanya yang kamu tahu kemarin (tantangan) | features without leakage |
| 10 | Travel back in time (challenge) | Kembali ke masa lalu (tantangan) | backtesting |

## Key Takeaways / Poin Penting

- Always give `to_datetime` a format.
  Selalu beri `to_datetime` sebuah format.
- Fill the missing days before you count rows as days.
  Isi hari yang hilang sebelum menganggap baris sebagai hari.
- Train on the past, test on the future. Never shuffle.
  Latih dengan masa lalu, uji dengan masa depan. Jangan diacak.
- First `shift`, then `rolling`: a feature may not contain the answer.
  `shift` dulu, baru `rolling`: sebuah fitur tidak boleh berisi jawabannya.
- A model has to beat the simple guess, otherwise you don't need it.
  Model harus mengalahkan tebakan sederhana, kalau tidak, kamu tidak membutuhkannya.
