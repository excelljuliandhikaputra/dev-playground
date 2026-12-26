# Topic 78 — Simulate the World / Topik 78 — Simulasi Dunia

EN: Epidemics, queues, traffic jams, and the Game of Life: small worlds with a few rules, and big surprises.
ID: Epidemi, antrean, kemacetan, dan Game of Life: dunia kecil dengan beberapa aturan, dan kejutan besar.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `simulation_basics.py` | Lesson code: pseudo-random numbers, weighted choice, SIR model, cellular automata, queues, traffic, Markov chains, inventory, event simulation with a heap | Kode pembelajaran: angka pseudo-random, pilihan berbobot, model SIR, cellular automata, antrean, lalu lintas, Markov chain, stok, simulasi kejadian dengan heap |
| `simulation_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `simulation_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Topic 38 (data structures) helps with Exercises 5 and 10. Nothing has to be installed.
ID: Kamu butuh Topik 12 (Python menengah). Topik 38 (struktur data) membantu untuk Soal 5 dan 10. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python simulation_basics.py
python simulation_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Watch the Worlds / Lihat Dunianya

```bash
python simulation_exercises_solved.py --world
```

EN: Your Exercises 3, 5, and 6 show an epidemic, a queue with one, two, and three cash desks, and a ring road on which a traffic jam appears out of nothing and moves backwards.
ID: Soal 3, 5, dan 6 buatanmu menampilkan epidemi, antrean dengan satu, dua, dan tiga kasir, dan jalan melingkar tempat kemacetan muncul begitu saja dan bergerak mundur.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A computer can't throw dice | Komputer tidak bisa melempar dadu | pseudo-random numbers |
| 2 | The wheel of fortune | Roda keberuntungan | weighted choice |
| 3 | Why does an epidemic stop? | Kenapa epidemi berhenti? | SIR model |
| 4 | Two rules, endless patterns | Dua aturan, pola tanpa akhir | Game of Life |
| 5 | One more cash desk? | Satu kasir lagi? | queues |
| 6 | A traffic jam out of nothing | Kemacetan tanpa sebab | cellular automaton |
| 7 | The weather in a thousand days | Cuaca seribu hari lagi | Markov chain |
| 8 | Never sell out | Jangan sampai habis terjual | inventory simulation |
| 9 | Haven't we been here before? | Bukankah kita pernah di sini? | finding a loop |
| 10 | The emergency room | Ruang gawat darurat | event simulation with a heap |

## Key Takeaways / Poin Penting

- Read the old world, write a new one.
  Baca dunia lama, tulis dunia baru.
- The same seed gives the same result.
  Seed yang sama memberi hasil yang sama.
- Keep one clock that never goes back.
  Simpan satu jam yang tidak pernah mundur.
- Round only the result.
  Bulatkan hasilnya saja.
- One run is no answer: use many seeds.
  Satu kali jalan bukan jawaban: pakai banyak seed.
