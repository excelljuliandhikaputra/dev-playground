# Topic 46 — Chance and Tests / Topik 46 — Peluang dan Pengujian

EN: Is the new version really better, or was it luck? Bayes, simulation, bootstrap, p-values, A/B tests, and the traps that fool even professionals.
ID: Apakah versi barunya memang lebih baik, atau hanya beruntung? Bayes, simulasi, bootstrap, p-value, A/B test, dan jebakan yang menipu para profesional sekalipun.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `chance_basics.py` | Lesson code: luck, exact chances, Bayes, simulation, bootstrap, shuffling, enough data, three traps, Thompson sampling | Kode pembelajaran: keberuntungan, peluang eksak, Bayes, simulasi, bootstrap, mengocok, cukupnya data, tiga jebakan, Thompson sampling |
| `chance_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `chance_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 14 (NumPy) and Topic 17 (statistics) first. This topic goes well with a probability or statistics course.
ID: Selesaikan dulu Topik 14 (NumPy) dan Topik 17 (statistika). Topik ini cocok dikerjakan bersama kuliah peluang atau statistika.

## How to Run / Cara Menjalankan

```bash
python chance_basics.py
python chance_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Simulations only have to be close to the truth. The checker says how close.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Hasil simulasi cukup mendekati nilai sebenarnya. Checker menyebutkan seberapa dekat.

## The Race / Perlombaannya

```bash
python chance_exercises_solved.py --race
```

EN: Three posters, 3000 visitors. Show each one equally often, or learn on the way? And how often are you wrong if you stop as soon as it looks good? With the reference answers:
ID: Tiga poster, 3000 pengunjung. Tampilkan sama sering, atau belajar di jalan? Dan seberapa sering kamu keliru kalau berhenti begitu hasilnya tampak bagus? Dengan jawaban acuan:

```text
every poster equally often    250 clicks
learning while showing        340 clicks
if you knew the best one      360 clicks

 1 look:   wrong in  5% of the experiments
20 looks:  wrong in 24% of the experiments
```

EN: Your numbers can be slightly different, because chance plays along.
ID: Angkamu bisa sedikit berbeda, karena ada unsur acak.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Only guessing | Hanya menebak | `math.comb` |
| 2 | The alarm rings. Now what? | Alarm berbunyi. Lalu apa? | Bayes |
| 3 | Change your mind a little | Ubah sedikit keyakinanmu | Bayes, step by step |
| 4 | Two with the same birthday | Dua orang dengan hari lahir yang sama | simulation |
| 5 | How sure is this average? | Seberapa pasti rata-rata ini? | bootstrap |
| 6 | Real, or only luck? | Nyata, atau hanya kebetulan? | shuffling, p-value |
| 7 | The quick test for clicks | Uji cepat untuk klik | A/B test |
| 8 | Do I have enough visitors? | Cukupkah pengunjungku? | power |
| 9 | Stop as soon as it looks good (challenge) | Berhenti begitu tampak bagus (tantangan) | peeking |
| 10 | Don't waste visitors (challenge) | Jangan membuang pengunjung (tantangan) | Thompson sampling |

## Key Takeaways / Poin Penting

- With enough tries, somebody is always lucky.
  Dengan cukup banyak percobaan, selalu ada yang beruntung.
- For Bayes, count 1000 cases instead of trusting your feeling.
  Untuk Bayes, hitung 1000 kasus, jangan percaya perasaan.
- If you can't calculate it, play it.
  Kalau tidak bisa dihitung, mainkan.
- A small p-value says "luck is a bad explanation", nothing more.
  P-value kecil berkata "kebetulan adalah penjelasan yang buruk", tidak lebih.
- Decide before the experiment when you will stop.
  Tentukan sebelum eksperimen kapan kamu akan berhenti.
