# Topic 55 — Discrete Math in Code / Topik 55 — Matematika Diskrit dalam Kode

EN: Truth tables, relations, counting, the oldest algorithm in the world, a secret message that only one key opens, and a program that solves logic puzzles.
ID: Tabel kebenaran, relasi, menghitung tanpa mencacah, algoritma tertua di dunia, pesan rahasia yang hanya bisa dibuka satu kunci, dan program yang memecahkan teka-teki logika.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `discrete_basics.py` | Lesson code: logic, relations, inclusion-exclusion, Euclid, modulo, fast powers, RSA, equivalence classes, permutations, graph coloring, clauses | Kode pembelajaran: logika, relasi, inklusi-eksklusi, Euclid, modulo, pangkat cepat, RSA, kelas ekuivalen, permutasi, pewarnaan graf, klausa |
| `discrete_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `discrete_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You only need Topic 12. This topic goes well with a course about discrete mathematics: read the chapter there, then write it as a program here.
ID: Kamu hanya butuh Topik 12. Topik ini cocok sebagai teman kuliah Matematika Diskrit: baca babnya di sana, lalu tulis sebagai program di sini.

## How to Run / Cara Menjalankan

```bash
python discrete_basics.py
python discrete_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 6 uses Exercise 4, all others can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 6 memakai Soal 4, yang lain boleh dikerjakan dengan urutan bebas.

## Secrets and Liars / Rahasia dan Pembohong

```bash
python discrete_exercises_solved.py --secret
python discrete_exercises_solved.py --puzzle
```

EN: `--secret` locks a message of yours with Exercises 4-6 and opens it again. `--puzzle` gives this riddle to your Exercise 10. Try it with a pencil first:
ID: `--secret` mengunci pesanmu dengan Soal 4-6 lalu membukanya lagi. `--puzzle` memberikan teka-teki ini ke Soal 10 buatanmu. Coba dulu dengan pensil:

> Ani: "Budi berbohong." Budi: "Ani dan Citra sama-sama berbohong." Citra: "Budi jujur."
> Setiap orang selalu jujur atau selalu berbohong. Siapa yang jujur?

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | One case is enough to destroy a claim | Satu kasus cukup untuk menggugurkan klaim | truth tables, `product` |
| 2 | What kind of relation is it? | Relasi macam apa ini? | sets, `all` |
| 3 | Count without counting | Menghitung tanpa mencacah | inclusion-exclusion |
| 4 | The oldest algorithm that is still in use | Algoritma tertua yang masih dipakai | Euclid, recursion |
| 5 | A number with a million digits | Angka dengan sejuta digit | fast powers |
| 6 | The lock that everybody may see | Kunci yang boleh dilihat semua orang | RSA |
| 7 | The friend of my friend belongs to my group | Teman dari temanku masuk kelompokku | equivalence classes |
| 8 | The page of a book that is too long to write | Halaman buku yang terlalu panjang untuk ditulis | permutations, `divmod` |
| 9 | As few colors as possible (challenge) | Warna sesedikit mungkin (tantangan) | graph coloring, backtracking |
| 10 | One program for a thousand puzzles (challenge) | Satu program untuk seribu teka-teki (tantangan) | SAT, unit propagation |

## Key Takeaways / Poin Penting

- No number of examples is a proof, but one counterexample is enough.
  Contoh sebanyak apa pun bukan bukti, tapi satu counterexample sudah cukup.
- If a loop would take a thousand years, there is often a formula or a trick with halves.
  Kalau sebuah loop butuh seribu tahun, sering ada rumus atau trik membagi dua.
- Take % after every multiplication, and all numbers stay small.
  Ambil % setelah setiap perkalian, dan semua angka tetap kecil.
- Many puzzles are the same problem in other clothes. Write them as clauses or as a graph.
  Banyak teka-teki sebenarnya masalah yang sama dengan baju berbeda. Tulis sebagai klausa atau graf.
- Understand encryption, but use a tested library.
  Pahami enkripsi, tapi pakai library yang sudah teruji.
