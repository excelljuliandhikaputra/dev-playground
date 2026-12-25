# Topic 26 — Text Classification / Topik 26 — Klasifikasi Teks

EN: Turning text into numbers, and building a spam filter and a small search engine with it.
ID: Mengubah teks menjadi angka, lalu membuat filter spam dan mesin pencari kecil dengannya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `text_basics.py` | Lesson code: tokens, bag of words, `CountVectorizer`, TF-IDF, naive Bayes, a spam filter pipeline, reading mistakes, important words, n-grams, cosine similarity | Kode pembelajaran: token, bag of words, `CountVectorizer`, TF-IDF, naive Bayes, pipeline filter spam, membaca kesalahan, kata penting, n-gram, cosine similarity |
| `text_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `text_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `messages.csv` | Made-up data: 400 Indonesian chat messages, spam or normal. Some words are missing on purpose, like in real chats | Data rekaan: 400 pesan chat berbahasa Indonesia, spam atau normal. Sebagian kata sengaja hilang, seperti di chat sungguhan |

## Install / Instalasi

EN: The same libraries as Topic 20: scikit-learn and pandas. Keep `messages.csv` in the **same folder** as the `.py` files.
ID: Library yang sama dengan Topik 20: scikit-learn dan pandas. Simpan `messages.csv` di **folder yang sama** dengan file `.py`.

## How to Run / Cara Menjalankan

```bash
python text_basics.py
python text_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | From text to tokens | Dari teks ke token | `isalnum`, `lower`, `split` |
| 2 | Count the words | Menghitung kata | `dict.get` |
| 3 | Which words get a column? | Kata mana yang mendapat kolom? | vocabulary |
| 4 | Your own CountVectorizer | CountVectorizer buatanmu | bag of words |
| 5 | Same direction? | Searah? | cosine similarity |
| 6 | The spam filter | Filter spam | `TfidfVectorizer`, `MultinomialNB` |
| 7 | Read what went wrong | Membaca yang salah | error analysis |
| 8 | What does the filter react to? | Filter bereaksi terhadap apa? | `feature_log_prob_` |
| 9 | Which way of reading works best? (challenge) | Cara membaca mana yang terbaik? (tantangan) | `cross_val_score`, n-grams |
| 10 | Your own search engine (challenge) | Mesin pencari buatanmu (tantangan) | `cosine_similarity` |

## Key Takeaways / Poin Penting

- A model never sees words, only counts and weights.
  Model tidak pernah melihat kata, hanya jumlah dan bobot.
- TF-IDF gives rare words more weight than words that are everywhere.
  TF-IDF memberi kata langka bobot lebih besar daripada kata yang ada di mana-mana.
- Keep the vectorizer inside the pipeline, so test texts never influence the vocabulary.
  Simpan vectorizer di dalam pipeline, supaya teks test tidak pernah memengaruhi vocabulary.
- Read the wrong predictions: they tell you more than the score.
  Baca prediksi yang salah: isinya lebih informatif daripada skornya.
- Similar texts point in the same direction. Search engines and AI assistants build on that idea.
  Teks yang mirip menunjuk ke arah yang sama. Mesin pencari dan asisten AI dibangun di atas ide itu.
