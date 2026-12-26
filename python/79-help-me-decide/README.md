# Topic 79 — Help Me Decide / Topik 79 — Bantu Aku Memutuskan

EN: Decision support systems: SAW, WP, TOPSIS, AHP, regret, decision trees, and what to do when the money isn't enough.
ID: Sistem pendukung keputusan: SAW, WP, TOPSIS, AHP, penyesalan, pohon keputusan, dan apa yang dilakukan kalau uangnya tidak cukup.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `decision_basics.py` | Lesson code: Pareto, normalizing, SAW, weighted product, TOPSIS, AHP, consistency ratio, minimax regret, decision trees, sensitivity, knapsack | Kode pembelajaran: Pareto, normalisasi, SAW, weighted product, TOPSIS, AHP, rasio konsistensi, minimax regret, pohon keputusan, sensitivitas, knapsack |
| `decision_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `decision_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Nothing has to be installed. Some books use slightly different formulas: for homework, take the ones from your lecturer.
ID: Kamu butuh Topik 12 (Python menengah). Tidak ada yang perlu diinstal. Beberapa buku memakai rumus yang sedikit berbeda: untuk tugas kuliah, pakai rumus dari dosenmu.

## How to Run / Cara Menjalankan

```bash
python decision_basics.py
python decision_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 9 uses your Exercise 2. The others don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 9 memakai Soal 2 buatanmu. Yang lain tidak saling bergantung.

## Which Laptop? / Laptop yang Mana?

```bash
python decision_exercises_solved.py --laptop
```

EN: Six laptops, four criteria, and your Exercises 1 to 6 and 9. Look at the first line of the table: SAW, WP, and TOPSIS have three different winners. The method doesn't decide, you do.
ID: Enam laptop, empat kriteria, dan Soal 1 sampai 6 dan 9 buatanmu. Lihat baris pertama tabelnya: SAW, WP, dan TOPSIS punya tiga pemenang yang berbeda. Bukan metodenya yang memutuskan, tapi kamu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Throw out the hopeless ones | Buang yang tidak punya harapan | Pareto |
| 2 | Add up the points | Jumlahkan poinnya | SAW |
| 3 | Multiply instead | Kalikan saja | WP |
| 4 | Close to the dream, far from the nightmare | Dekat ke impian, jauh dari mimpi buruk | TOPSIS |
| 5 | Where do the weights come from? | Dari mana bobotnya? | AHP |
| 6 | You said A > B, B > C, and C > A! | Katamu A > B, B > C, dan C > A! | consistency ratio |
| 7 | "If only I had ..." | "Seandainya saja aku ..." | minimax regret |
| 8 | Look into the future | Melihat ke masa depan | decision tree, recursion |
| 9 | How sure is this decision? | Seberapa yakin keputusan ini? | sensitivity |
| 10 | Not enough money for everything | Uangnya tidak cukup untuk semuanya | knapsack |

## Key Takeaways / Poin Penting

- Choose the weights before you see the result.
  Pilih bobotnya sebelum kamu melihat hasilnya.
- Say for each criterion whether more or less is better.
  Tentukan untuk setiap kriteria apakah lebih banyak atau lebih sedikit yang lebih baik.
- A consistency ratio above 0.1: ask again.
  Rasio konsistensi di atas 0,1: tanya sekali lagi.
- Three methods can have three winners.
  Tiga metode bisa punya tiga pemenang.
- Always check how small a change turns the decision around.
  Selalu periksa seberapa kecil perubahan yang membalik keputusannya.
