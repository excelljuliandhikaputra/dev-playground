# Topic 42 — Recommender Systems from Scratch / Topik 42 — Sistem Rekomendasi dari Nol

EN: "You might also like...": build the idea behind shops and video sites yourself, first with similar people, then with learned tastes.
ID: "Kamu mungkin juga suka...": buat sendiri ide di balik toko online dan situs video, mula-mula dengan orang yang mirip, lalu dengan selera yang dipelajari.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `recommender_basics.py` | Lesson code: rating table, popularity, centering, cosine with missing values, weighted average, cold start, hidden ratings, matrix factorization | Kode pembelajaran: tabel rating, popularitas, centering, cosine dengan nilai kosong, rata-rata berbobot, cold start, rating tersembunyi, matrix factorization |
| `recommender_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `recommender_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `canteen_ratings.csv` | Made-up data: 2150 ratings (1-5) by 150 students for 40 dishes | Data rekaan: 2150 rating (1-5) dari 150 mahasiswa untuk 40 menu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 15 (pandas) and Topic 19 (gradient descent) first. Topic 26 or 32 (cosine similarity) helps. Only NumPy and pandas are needed.
ID: Selesaikan dulu Topik 15 (pandas) dan Topik 19 (gradient descent). Topik 26 atau 32 (cosine similarity) membantu. Hanya butuh NumPy dan pandas.

## How to Run / Cara Menjalankan

```bash
python recommender_basics.py
python recommender_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do Exercises 3 to 8 in order: they use each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan Soal 3 sampai 8 berurutan: soal-soalnya saling memakai.

## Which Idea Is Best? / Ide Mana yang Terbaik?

```bash
python recommender_exercises_solved.py --compare
```

EN: When all exercises pass, this hides 430 of the 2150 ratings and lets your functions guess them. It takes less than a minute. Average error in stars, lower is better:
ID: Kalau semua soal sudah benar, perintah ini menyembunyikan 430 dari 2150 rating dan membiarkan fungsimu menebaknya. Butuh kurang dari satu menit. Rata-rata error dalam bintang, makin kecil makin baik:

```text
average of everybody    0.944
average of the dish     0.918
average of the student  0.791
20 neighbours           0.684
learned tastes          0.643
```

EN: Even the best one is wrong by more than half a star. People aren't consistent, and the data was made with some random noise, so no method can reach 0.
ID: Yang terbaik pun masih meleset lebih dari setengah bintang. Manusia tidak konsisten, dan data ini dibuat dengan sedikit noise acak, jadi tidak ada cara yang bisa mencapai 0.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | From a long list to a table | Dari daftar panjang ke tabel | `pivot_table` |
| 2 | What everybody likes | Yang disukai semua orang | `mean`, `count` |
| 3 | Strict and friendly students | Mahasiswa yang pelit dan yang murah hati | `sub(axis=0)` |
| 4 | Do we like the same things? | Apakah selera kita sama? | cosine, `notna` |
| 5 | People like you | Orang yang mirip denganmu | sorting pairs |
| 6 | What would you give? | Berapa nilai darimu? | weighted average |
| 7 | You might also like... | Kamu mungkin juga suka... | unknown dishes only |
| 8 | The new student | Mahasiswa baru | cold start |
| 9 | A fair exam (challenge) | Ujian yang adil (tantangan) | `permutation`, `isin` |
| 10 | Tastes without names (challenge) | Selera tanpa nama (tantangan) | matrix factorization |

## Key Takeaways / Poin Penting

- Unknown is not zero. Keep NaN until you know better.
  Tidak diketahui bukan berarti nol. Pertahankan NaN sampai kamu tahu isinya.
- Compare people relative to their own average.
  Bandingkan orang relatif terhadap rata-ratanya sendiri.
- A similarity from very few common ratings means nothing.
  Similarity dari sangat sedikit rating yang sama tidak berarti apa-apa.
- New people and new products need a plan B.
  Orang baru dan produk baru butuh rencana B.
- A recommender shapes what people see. Ask who profits from it.
  Recommender membentuk apa yang dilihat orang. Tanyakan siapa yang diuntungkan.
