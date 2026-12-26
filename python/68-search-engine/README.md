# Topic 68 — Your Own Search Engine / Topik 68 — Mesin Pencari Buatanmu

EN: Build a search engine step by step, and use it to search all lessons of this course.
ID: Membuat mesin pencari langkah demi langkah, lalu memakainya untuk mencari di semua materi kursus ini.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `search_basics.py` | Lesson code: inverted index, phrase search, Indonesian stemming, BM25, index compression, precision and recall, nDCG, typing mistakes, snippets | Kode pembelajaran: inverted index, pencarian frasa, stemming bahasa Indonesia, BM25, kompresi index, precision dan recall, nDCG, salah ketik, snippet |
| `search_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `search_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 24 (algorithms). Topic 26 (text classification) helps. Nothing has to be installed.
ID: Kamu butuh Topik 24 (algoritma). Topik 26 (klasifikasi teks) membantu. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python search_basics.py
python search_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Search This Course / Cari di Kursus Ini

```bash
python search_exercises_solved.py --search matriks determinan
```

EN: Your own search engine shows the five lessons that fit best, with a short part of the text. It needs Exercises 1, 6, 9 and 10, and it also repairs a typing mistake: try `amtriks`.
ID: Mesin pencarimu sendiri menampilkan lima materi yang paling cocok, dengan potongan teksnya. Ini butuh Soal 1, 6, 9, dan 10, dan juga memperbaiki salah ketik: coba `amtriks`.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Like the last pages of a book | Seperti halaman terakhir sebuah buku | inverted index |
| 2 | rice AND chicken, but NOT spicy | rice AND chicken, tapi NOT spicy | boolean search, sets |
| 3 | How good is a search engine? | Seberapa bagus sebuah mesin pencari? | precision, recall |
| 4 | "machine learning" in quotation marks | "machine learning" dalam tanda kutip | phrase search |
| 5 | menulis, tulisan, tertulis are all tulis | menulis, tulisan, tertulis semuanya tulis | stemming |
| 6 | Which text fits best? | Teks mana yang paling cocok? | BM25 |
| 7 | An index that fits on the disk | Index yang muat di disk | gaps, variable byte code |
| 8 | The best one should be on top | Yang terbaik harus di atas | nDCG |
| 9 | Did you mean...? (challenge) | Maksudmu...? (tantangan) | spelling correction |
| 10 | The two lines under a search result (challenge) | Dua baris di bawah hasil pencarian (tantangan) | sliding window |

## Key Takeaways / Poin Penting

- Turn the texts around once, then every search is fast.
  Balik teksnya sekali, lalu setiap pencarian menjadi cepat.
- Rare words say more than frequent ones.
  Kata yang jarang lebih berarti daripada yang sering.
- Cut the texts and the search into words in exactly the same way.
  Potong teks dan pencariannya menjadi kata dengan cara yang persis sama.
- Measure a search engine with many searches, not with one that you like.
  Ukur mesin pencari dengan banyak pencarian, bukan dengan satu yang kamu suka.
- When a window moves, only one word comes in and one goes out.
  Saat jendela bergeser, hanya satu kata masuk dan satu keluar.
