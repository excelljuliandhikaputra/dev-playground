# Topic 33 — Final Project: Sentiment Reader / Topik 33 — Proyek Akhir: Pembaca Sentimen

EN: A program that reads reviews in everyday Indonesian and says whether they are positive, neutral or negative, and that shows you where it fails.
ID: Program yang membaca ulasan dalam bahasa Indonesia sehari-hari, menentukan apakah nadanya positif, netral, atau negatif, dan menunjukkan di mana ia gagal.

## Goal / Tujuan

EN: Turn messy reviews ("loginnya gak lancarrr!!!") into clean texts, compare four models fairly, and find out which kind of review is still too hard. The reviews are made up, for a campus app that doesn't exist.
ID: Ubah ulasan yang berantakan ("loginnya gak lancarrr!!!") menjadi teks yang bersih, bandingkan empat model dengan adil, dan cari tahu jenis ulasan mana yang masih terlalu sulit. Ulasannya rekaan, untuk aplikasi kampus yang tidak ada.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `sentiment_basics.py` | Short lesson: labels from stars, slang, repeated letters, "tidak", your own function in a pipeline, macro F1, weights per class, how to read somebody else's sentiment project. **Read this first** | Materi pendek: label dari bintang, bahasa gaul, huruf berulang, "tidak", fungsimu sendiri di dalam pipeline, macro F1, bobot per kelas, cara membaca proyek sentimen orang lain. **Baca ini dulu** |
| `sentiment_reader_unsolved.py` | Starter skeleton with 13 functions, an empty `main()` and a checker (`--check`) | Kerangka awal berisi 13 fungsi, `main()` kosong, dan checker (`--check`) |
| `sentiment_reader_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `app_reviews.csv` | Made-up data: 1125 reviews with date, stars and text, with holes and duplicates in it | Data rekaan: 1125 ulasan dengan tanggal, bintang, dan teks, sengaja ada yang kosong dan ganda |
| `HINTS.md` | Graded hints, to open only when stuck | Petunjuk bertingkat, dibuka hanya kalau buntu |

## How to Run / Cara Menjalankan

```bash
python sentiment_basics.py
python sentiment_reader_unsolved.py --check
python sentiment_reader_unsolved.py
```

EN: Needs scikit-learn and pandas. Finish Topic 26 first; Topic 32 helps, but isn't necessary.
ID: Butuh scikit-learn dan pandas. Selesaikan dulu Topik 26; Topik 32 membantu, tapi tidak wajib.

## Build Order / Urutan Pengerjaan

| Step | What to do (EN) | Yang dikerjakan (ID) | Done when / Selesai kalau |
|:-:|---|---|---|
| 1 | Run and read `sentiment_basics.py`, then read 30 reviews of `app_reviews.csv` yourself | Jalankan dan baca `sentiment_basics.py`, lalu baca sendiri 30 ulasan di `app_reviews.csv` | you wrote down three things that make the texts messy / kamu mencatat tiga hal yang membuat teksnya berantakan |
| 2 | Part 1: clean the texts | Part 1: bersihkan teksnya | `[PASS] 1-5` |
| 3 | Part 2: compare models | Part 2: bandingkan model | `[PASS] 6-7` |
| 4 | Menu 1 and 0 in `main()` | Menu 1 dan 0 di `main()` | you can explain the difference between `words` and `marked negation` / kamu bisa menjelaskan beda `words` dan `marked negation` |
| 5 | Part 3: read the mistakes | Part 3: baca kesalahannya | `[PASS] 8-11` |
| 6 | Part 4: use the model | Part 4: pakai modelnya | `Score: 13 / 13` |
| 7 | Menu 2, 3 and 4 | Menu 2, 3, dan 4 | every box below is ticked / semua kotak di bawah tercentang |

EN: Run `--check` after EVERY function, not only at the end.
ID: Jalankan `--check` setelah SETIAP fungsi, jangan hanya di akhir.

## Sample Run / Contoh Jalannya Program

EN: The text after each `: ` is what the user typed. Your layout and your choice of model may differ. The scores can differ a little with another version of scikit-learn.
ID: Teks setelah setiap `: ` adalah yang diketik pengguna. Tampilan dan pilihan modelmu boleh berbeda. Skornya bisa sedikit berbeda dengan versi scikit-learn lain.

```text
1031 reviews: 773 train, 258 test

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 3
No model yet. Choose 2 first.

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 1
          model  score
marked negation  0.915
words and pairs  0.876
          words  0.761
always the same  0.226

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 2
Model: marked negation
    kind  reviews  accuracy
     but       61      0.74
negation       99      0.97
  simple       98      0.99
Worst mistakes:
  servernya belum ada bedanya
    real: positive, guess: neutral (93% sure)
  update terbaru tidak error update terbaru sangat jelas terima kasih admin
    real: negative, guess: positive (87% sure)
  aplikasinya tidak keren
    real: positive, guess: negative (87% sure)
negative: diperbaiki, tidak_keren, error, tidak_mudah, uninstall, lambat
neutral: lumayan, standar, belum_ada, bedanya, begitulah, ya
positive: pertahankan, lancar, keren, tidak_rusak, mantap, suka

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 3
Your review: Loginnya gak lancarrr, uninstall!!!
negative (92% sure)

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 3
Your review: Bagus bgt, makasih min
positive (86% sure)

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 3
Your review: 👍👍
I can't read any words in that.

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 3
Your review: tampilannya bagus tapi loginnya error
negative (58% sure)

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 4
  month  reviews  negative
2026-01       99      34.3
2026-02       98      38.8
2026-03      106      28.3
2026-04       95      26.3
2026-05       96      33.3
2026-06       75      30.7
2026-07       81      22.2
2026-08       84      58.3
2026-09      105      61.0
2026-10       98      31.6
2026-11       94      21.3

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 7
Please choose 0, 1, 2, 3 or 4.

===== Sentiment Reader =====
1. Compare models
2. Final test
3. Read a review
4. Months
0. Exit
Choose (0-4): 0
Goodbye!
```

## Think About It / Pikirkan

EN: Look at the worst mistakes in the sample run. "aplikasinya tidak keren" has the label `positive`. Who is wrong here, the model or the label? What does that say about the highest score that any model can reach on this data?
ID: Lihat kesalahan terparah di contoh di atas. "aplikasinya tidak keren" berlabel `positive`. Siapa yang salah di sini, model atau labelnya? Apa artinya bagi skor tertinggi yang bisa dicapai model apa pun dengan data ini?

## Self-Check / Cek Sendiri

- [ ] `--check` gives 13 / 13.
  `--check` memberi 13 / 13.
- [ ] An empty text, only emojis, or menu 3 without a model don't crash the program.
  Teks kosong, hanya emoji, atau menu 3 tanpa model tidak membuat program crash.
- [ ] I can explain why macro F1 is used here and not only accuracy.
  Aku bisa menjelaskan kenapa di sini dipakai macro F1, bukan hanya akurasi.
- [ ] I know in which two months the reviews were much worse.
  Aku tahu di dua bulan mana ulasannya jauh lebih buruk.
- [ ] I wrote ten reviews of my own, five of them with "tapi", and noted how many were read correctly.
  Aku menulis sepuluh ulasan sendiri, lima di antaranya memakai "tapi", dan mencatat berapa yang terbaca benar.

## Stretch Goals / Tantangan Tambahan

- [ ] "tidak pernah error" is positive, but `mark_negation` makes `tidak_pernah error` of it. Improve it so that "pernah", "terlalu" and "begitu" are glued too, and compare the scores.
  "tidak pernah error" itu positif, tapi `mark_negation` mengubahnya menjadi `tidak_pernah error`. Perbaiki supaya "pernah", "terlalu", dan "begitu" ikut ditempelkan, lalu bandingkan skornya.
- [ ] In "A tapi B", people usually mean B. Add a model that only reads the part after the last "tapi". Which kind gets better, which gets worse?
  Dalam "A tapi B", orang biasanya memaksudkan B. Tambahkan model yang hanya membaca bagian setelah "tapi" terakhir. Jenis mana yang membaik, mana yang memburuk?
- [ ] Draw `month_report()` as a line chart (Topic 16) and write one sentence that a team leader would understand.
  Gambar `month_report()` sebagai grafik garis (Topik 16) dan tulis satu kalimat yang dipahami seorang ketua tim.
- [ ] Check an old sentiment project of your own with the five questions of section 11 in `sentiment_basics.py`.
  Periksa proyek sentimen lamamu dengan lima pertanyaan di bagian 11 `sentiment_basics.py`.
- [ ] Portfolio: write `REPORT.md` with the comparison table, the accuracy per kind, three mistakes, and the limits of your model.
  Portofolio: tulis `REPORT.md` berisi tabel perbandingan, akurasi per jenis, tiga kesalahan, dan batasan modelmu.
