# Topic 81 — Fair for Everyone? / Topik 81 — Adil untuk Semua?

EN: Many people decide together: ways to vote, seats, ratings, game theory, stable pairs, and who pays how much.
ID: Banyak orang memutuskan bersama: cara memilih, kursi, rating, teori permainan, pasangan yang stabil, dan siapa membayar berapa.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `fair_basics.py` | Lesson code: plurality, Borda, Condorcet, instant runoff, Sainte-Lague, Elo, Nash equilibrium, stable matching, Shapley value, repeated prisoner's dilemma | Kode pembelajaran: plurality, Borda, Condorcet, instant runoff, Sainte-Lague, Elo, Nash equilibrium, stable matching, Shapley value, prisoner's dilemma berulang |
| `fair_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `fair_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Nothing has to be installed. Topic 79 is about one person with many criteria; here many people decide together.
ID: Kamu butuh Topik 12 (Python menengah). Tidak ada yang perlu diinstal. Topik 79 tentang satu orang dengan banyak kriteria; di sini banyak orang memutuskan bersama.

## How to Run / Cara Menjalankan

```bash
python fair_basics.py
python fair_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other. `--lunch` uses Exercises 1, 2, 4, 5, and 10.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung. `--lunch` memakai Soal 1, 2, 4, 5, dan 10.

## Where Do We Eat? / Kita Makan di Mana?

```bash
python fair_exercises_solved.py --lunch
```

EN: 55 people put five places in order. Four ways to count the same votes give four different winners. Below that, six players meet again and again. Remove one of them from the dictionary `friendly` and look who wins now.
ID: 55 orang mengurutkan lima tempat. Empat cara menghitung suara yang sama memberi empat pemenang yang berbeda. Di bawahnya, enam pemain bertemu berulang kali. Hapus salah satunya dari dictionary `friendly` dan lihat siapa yang menang sekarang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The usual way | Cara yang biasa | plurality |
| 2 | Second place counts too | Tempat kedua juga dihitung | Borda count |
| 3 | What if the other one does that? | Bagaimana kalau yang lain melakukan itu? | Nash equilibrium |
| 4 | One against one | Satu lawan satu | Condorcet winner |
| 5 | Who leaves the island? | Siapa yang meninggalkan pulau? | instant runoff |
| 6 | Half a person can't sit on a chair | Setengah orang tidak bisa duduk di kursi | Sainte-Lague |
| 7 | Beating the champion is worth more | Mengalahkan juara bernilai lebih | Elo rating |
| 8 | Who gets which internship? | Siapa mendapat magang yang mana? | stable matching |
| 9 | Who pays how much for the taxi? | Siapa membayar berapa untuk taksi? | Shapley value |
| 10 | Nice or mean? | Baik atau jahat? | functions as values, repeated prisoner's dilemma |

## Key Takeaways / Poin Penting

- Agree on the way of counting before you vote.
  Sepakati cara menghitungnya sebelum memilih.
- "More than half" is 2 * count > number of ballots.
  "Lebih dari setengah" adalah 2 * jumlah > banyaknya surat suara.
- Give away seats one by one instead of rounding.
  Bagikan kursi satu per satu, bukan dengan pembulatan.
- Take both old values first, then change them.
  Ambil dulu kedua nilai lama, baru ubah.
- A place where nobody wants to move alone isn't always the best one for all.
  Tempat di mana tidak ada yang mau berubah sendirian tidak selalu yang terbaik untuk semua.
