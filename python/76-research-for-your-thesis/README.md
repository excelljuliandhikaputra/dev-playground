# Topic 76 — Research for Your Thesis / Topik 76 — Penelitian untuk Tugas Akhir

EN: How many people to ask, which answers to trust, how to find papers, and how to write the bibliography.
ID: Berapa orang yang harus ditanya, jawaban mana yang bisa dipercaya, cara menemukan paper, dan cara menulis daftar pustaka.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `research_basics.py` | Lesson code: sample size, stratified sample, reversed questions, cleaning a survey, Cronbach's alpha, Cohen's kappa, Holm's method, balanced Latin square, snowballing, APA references | Kode pembelajaran: ukuran sampel, sampel berstrata, pertanyaan terbalik, membersihkan survei, Cronbach's alpha, Cohen's kappa, metode Holm, balanced Latin square, snowballing, sitasi APA |
| `research_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `research_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Topics 17 and 46 (statistics and tests) help. Nothing has to be installed. The rules of your faculty always come first: ask your supervisor.
ID: Kamu butuh Topik 12 (Python menengah). Topik 17 dan 46 (statistika dan uji) membantu. Tidak ada yang perlu diinstal. Aturan fakultasmu selalu yang utama: tanyakan kepada dosen pembimbingmu.

## How to Run / Cara Menjalankan

```bash
python research_basics.py
python research_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Find the Broken Question / Temukan Pertanyaan yang Rusak

```bash
python research_exercises_solved.py --survey
```

EN: Your Exercises 2, 3, and 5 clean a survey with 150 forms (made by the computer) and calculate alpha without each question. One question doesn't belong there.
ID: Soal 2, 3, dan 5 buatanmu membersihkan survei dengan 150 formulir (dibuat oleh komputer) dan menghitung alpha tanpa masing-masing pertanyaan. Satu pertanyaan tidak cocok di sana.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | How many students do I have to ask? | Berapa mahasiswa yang harus kutanya? | sample size |
| 2 | "The app is confusing": 5 is bad here | "Aplikasinya membingungkan": 5 berarti buruk | reversed questions |
| 3 | Clicked through in 12 seconds | Diklik sampai selesai dalam 12 detik | cleaning a survey |
| 4 | Not only my friends | Bukan hanya teman-temanku | stratified sample |
| 5 | Do these questions measure the same thing? | Apakah pertanyaan ini mengukur hal yang sama? | Cronbach's alpha |
| 6 | We agree in 80 percent. Is that a lot? | Kita setuju 80 persen. Apakah itu banyak? | Cohen's kappa |
| 7 | Ask 20 questions, and one is "significant" by luck | Tanyakan 20 hal, dan satu "signifikan" karena kebetulan | Holm's method |
| 8 | Never write a bibliography by hand again | Jangan pernah menulis daftar pustaka dengan tangan lagi | string formatting |
| 9 | The last one always wins (challenge) | Yang terakhir selalu menang (tantangan) | balanced Latin square |
| 10 | From 2 papers to all of them (challenge) | Dari 2 paper ke semuanya (tantangan) | snowballing, BFS |

## Key Takeaways / Poin Penting

- Write down the question and the rules before you see the data.
  Tulis pertanyaan dan aturannya sebelum kamu melihat datanya.
- 100 people chosen by luck are better than 1000 friends.
  100 orang yang dipilih acak lebih baik dari 1000 teman.
- A negative alpha often means a question that nobody turned around.
  Alpha negatif sering berarti ada pertanyaan yang lupa dibalik.
- Agreeing in 90 percent can be pure luck.
  Setuju 90 persen bisa murni kebetulan.
- Report every test that you did, not only the ones that worked.
  Laporkan semua uji yang kamu lakukan, bukan hanya yang berhasil.
