# Topic 60 — Learning by Trial / Topik 60 — Belajar dari Percobaan

EN: Nobody tells the program what is right. A robot finds its way through a maze, and a program becomes unbeatable in a game by playing against itself.
ID: Tidak ada yang memberi tahu programnya apa yang benar. Sebuah robot menemukan jalan di labirin, dan sebuah program menjadi tak terkalahkan dalam permainan dengan bermain melawan dirinya sendiri.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `trial_basics.py` | Lesson code: rewards, discount, exploring, Q-learning, value iteration, games for two, Monte Carlo | Kode pembelajaran: reward, discount, mencoba hal baru, Q-learning, value iteration, permainan dua orang, Monte Carlo |
| `trial_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `trial_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You only need Topic 12 and no extra libraries. Topic 46 (probability) helps in Exercise 8.
ID: Kamu hanya butuh Topik 12 dan tidak perlu library tambahan. Topik 46 (peluang) membantu di Soal 8.

## How to Run / Cara Menjalankan

```bash
python trial_basics.py
python trial_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do Exercises 1 to 6 in this order, they build one robot. Exercises 7 to 10 can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan Soal 1 sampai 6 secara berurutan, semuanya membangun satu robot. Soal 7 sampai 10 boleh dengan urutan bebas.

## Watch It Learn / Lihat Ia Belajar

```bash
python trial_exercises_solved.py --watch
python trial_exercises_solved.py --nim
```

EN: `--watch` shows what the robot thinks after 0, 10, 50, 300 and 3000 games: every arrow is the best action that it knows, `[ ]` marks its way. Change `BIG_WORLD` and build your own maze. With `--nim` you play against a program that nobody taught how to win.
ID: `--watch` menunjukkan pikiran robot setelah 0, 10, 50, 300, dan 3000 permainan: setiap panah adalah aksi terbaik yang diketahuinya, `[ ]` menandai jalannya. Ubah `BIG_WORLD` dan buat labirinmu sendiri. Dengan `--nim` kamu bermain melawan program yang tidak pernah diajari cara menang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | One step in the world | Satu langkah di dunia | states, actions, rewards |
| 2 | Sooner is better | Lebih cepat lebih baik | discount |
| 3 | Something new, or what works? | Yang baru, atau yang sudah terbukti? | exploration |
| 4 | Learn from one step | Belajar dari satu langkah | Q-learning |
| 5 | Practice makes perfect | Latihan membuat mahir | training loop |
| 6 | Show me what you have learned | Tunjukkan yang sudah kamu pelajari | policy |
| 7 | If you know the rules, just think | Kalau tahu aturannya, cukup berpikir | value iteration |
| 8 | On slippery ground | Di tanah yang licin | expected value |
| 9 | A program that teaches itself (challenge) | Program yang belajar sendiri (tantangan) | self-play |
| 10 | Think by playing (challenge) | Berpikir sambil bermain (tantangan) | Monte Carlo |

## Key Takeaways / Poin Penting

- Rewards say what you want, not how to do it.
  Reward mengatakan apa yang kamu mau, bukan caranya.
- Without trying new things, there is nothing to learn.
  Tanpa mencoba hal baru, tidak ada yang bisa dipelajari.
- Good news moves backward, one step per game.
  Kabar baik merambat mundur, satu langkah per permainan.
- If you know the rules, calculate. If not, try.
  Kalau kamu tahu aturannya, hitung. Kalau tidak, coba.
- What is good for the other player is bad for you.
  Yang bagus untuk lawan buruk untukmu.
