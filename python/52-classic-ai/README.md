# Topic 52 — Classic AI / Topik 52 — Kecerdasan Buatan Klasik

EN: AI without training data: an expert system, fuzzy logic, A* search, a tic-tac-toe player that never loses, a genetic algorithm, and a robot that learns from rewards.
ID: AI tanpa data latih: sistem pakar, logika fuzzy, pencarian A*, pemain tic-tac-toe yang tidak pernah kalah, algoritma genetika, dan robot yang belajar dari hadiah.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `ai_basics.py` | Lesson code: heuristics, fuzzy logic, forward chaining, certainty factors, Sugeno, A*, minimax, alpha-beta, genetic algorithms, Q-learning | Kode pembelajaran: heuristik, logika fuzzy, forward chaining, certainty factor, Sugeno, A*, minimax, alpha-beta, algoritma genetika, Q-learning |
| `ai_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `ai_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Exercises 1-5 only need Topic 12. Exercise 6 needs Topic 38 (heap, Dijkstra), Exercises 7 and 8 need Topic 24 (recursion). Good preparation for a course about artificial intelligence.
ID: Soal 1-5 hanya butuh Topik 12. Soal 6 butuh Topik 38 (heap, Dijkstra), Soal 7 dan 8 butuh Topik 24 (rekursi). Cocok sebagai persiapan kuliah Kecerdasan Buatan.

## How to Run / Cara Menjalankan

```bash
python ai_basics.py
python ai_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 5 uses Exercise 2, all others can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 5 memakai Soal 2, yang lain boleh dikerjakan dengan urutan bebas.

## Play and Watch / Main dan Lihat

```bash
python ai_exercises_solved.py --play
python ai_exercises_solved.py --robot
```

EN: `--play`: tic-tac-toe against your Exercise 7. Try to win; a draw is the best you can get. `--robot`: your Exercise 10 learns the way from the top left corner to `G`. After 1 game it is lost, after 100 games it knows the shortest way:
ID: `--play`: tic-tac-toe melawan Soal 7 buatanmu. Coba menang; hasil terbaik yang bisa kamu dapat adalah seri. `--robot`: Soal 10 buatanmu belajar jalan dari pojok kiri atas ke `G`. Setelah 1 permainan ia tersesat, setelah 100 permainan ia tahu jalan terpendek:

```text
>>v#>>>v
.#v#^##v
.#>>^#.v
.####.#v
......#G
```

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A guess that is never too high | Tebakan yang tidak pernah terlalu tinggi | heuristic |
| 2 | Not only true or false | Tidak hanya benar atau salah | fuzzy logic |
| 3 | An expert system | Sistem pakar | forward chaining |
| 4 | How sure is the expert? | Seberapa yakin pakarnya? | certainty factors |
| 5 | How fast should the fan turn? | Seberapa cepat kipasnya berputar? | Sugeno |
| 6 | Dijkstra with a compass | Dijkstra dengan kompas | A*, `heapq` |
| 7 | A player that never loses | Pemain yang tidak pernah kalah | minimax, recursion |
| 8 | Don't think about bad moves | Jangan memikirkan langkah buruk | alpha-beta pruning |
| 9 | Survival of the fittest (challenge) | Yang terbaik yang bertahan (tantangan) | genetic algorithm |
| 10 | Learning from rewards (challenge) | Belajar dari hadiah (tantangan) | Q-learning |

## Key Takeaways / Poin Penting

- Not every AI needs data. Rules and clever search can be explained step by step.
  Tidak semua AI butuh data. Aturan dan pencarian yang cerdas bisa dijelaskan langkah demi langkah.
- A* is Dijkstra plus a guess that is never too high.
  A* adalah Dijkstra ditambah tebakan yang tidak pernah terlalu tinggi.
- In a game, always assume that the other player is as clever as you.
  Di sebuah permainan, selalu anggap lawanmu sama pintarnya denganmu.
- A certainty factor and a fuzzy degree aren't chances.
  Certainty factor dan derajat fuzzy bukan peluang.
- Without a little chance, neither evolution nor a robot finds anything new.
  Tanpa sedikit keacakan, evolusi maupun robot tidak menemukan hal baru.
