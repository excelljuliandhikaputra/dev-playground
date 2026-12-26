# Topic 62 — Data Mining / Topik 62 — Data Mining

EN: Find out what people buy together, which page is important, who copied the homework, and which point doesn't fit.
ID: Mencari tahu apa yang dibeli orang bersamaan, halaman mana yang penting, siapa yang menyalin tugas, dan titik mana yang tidak cocok.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `mining_basics.py` | Lesson code: support, confidence and lift, Apriori, Jaccard, outliers, DBSCAN, PageRank, MinHash, streams | Kode pembelajaran: support, confidence, dan lift, Apriori, Jaccard, outlier, DBSCAN, PageRank, MinHash, stream |
| `mining_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `mining_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (sets, dicts, `Counter`). Nothing has to be installed.
ID: Kamu butuh Topik 12 (set, dict, `Counter`). Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python mining_basics.py
python mining_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other. If the checker says that it took too long, look for a way that doesn't compare everything with everything.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soalnya tidak saling bergantung. Kalau checker mengatakan terlalu lama, cari cara yang tidak membandingkan semua dengan semua.

## Try It / Coba

```bash
python mining_exercises_solved.py --canteen
python mining_exercises_solved.py --copies
```

EN: `--canteen` finds the rules that are hidden in 3000 made-up receipts. `--copies` compares four short homework texts: two of them are almost the same.
ID: `--canteen` menemukan aturan yang tersembunyi di 3000 struk rekaan. `--copies` membandingkan empat teks tugas pendek: dua di antaranya hampir sama.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Who buys this also buys that | Yang membeli ini juga membeli itu | support, confidence, lift |
| 2 | How much do they have in common? | Seberapa banyak kesamaannya? | Jaccard similarity |
| 3 | Something is wrong here | Ada yang aneh di sini | outliers, k-th neighbor |
| 4 | Everything that is often bought together | Semua yang sering dibeli bersamaan | Apriori, `frozenset` |
| 5 | How a search engine sorts its results | Cara mesin pencari mengurutkan hasilnya | PageRank |
| 6 | A short fingerprint for a long text | Sidik jari pendek untuk teks panjang | MinHash |
| 7 | Find the copies without comparing everything | Temukan salinan tanpa membandingkan semuanya | LSH, boxes in a dict |
| 8 | A fair choice from an endless line | Pilihan adil dari antrean tanpa akhir | reservoir sampling |
| 9 | Groups of any shape (challenge) | Kelompok dengan bentuk apa pun (tantangan) | DBSCAN |
| 10 | The most frequent ones with almost no memory (challenge) | Yang paling sering dengan memori sangat sedikit (tantangan) | Misra-Gries |

## Key Takeaways / Poin Penting

- Look at the lift, not only at the confidence.
  Lihat lift, bukan hanya confidence.
- A set can't be more frequent than its parts.
  Sebuah set tidak bisa lebih sering daripada bagian-bagiannya.
- Put similar things into the same box instead of comparing all pairs.
  Masukkan yang mirip ke kotak yang sama, jangan membandingkan semua pasangan.
- With endless data, decide at once what to remember.
  Dengan data tanpa akhir, putuskan saat itu juga apa yang diingat.
- A strange point is a question, not an answer.
  Titik yang aneh adalah pertanyaan, bukan jawaban.
