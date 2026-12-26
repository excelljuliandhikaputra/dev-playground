# Topic 56 — Machines and Languages (Automata) / Topik 56 — Mesin dan Bahasa (Automata)

EN: Machines with a handful of states, machines that guess, grammars, a Turing machine that adds, and your own regular expressions that never get stuck.
ID: Mesin dengan segelintir state, mesin yang menebak, tata bahasa, mesin Turing yang menjumlahkan, dan regular expression buatanmu sendiri yang tidak pernah macet.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `automata_basics.py` | Lesson code: finite automata, product construction, nondeterminism, subset construction, grammars, Turing machines, the halting problem, minimization, regular expressions | Kode pembelajaran: automata berhingga, product construction, nondeterminisme, subset construction, tata bahasa, mesin Turing, halting problem, minimisasi, regular expression |
| `automata_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `automata_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You only need Topic 12. Topic 50 helps with Exercise 10. This topic goes well with a course about automata: the names from such courses (DFA, NFA, CFG) are in the lesson file.
ID: Kamu hanya butuh Topik 12. Topik 50 membantu di Soal 10. Topik ini cocok sebagai teman kuliah Teori Bahasa dan Automata: istilah kuliahnya (DFA, NFA, CFG) ada di file materi.

## How to Run / Cara Menjalankan

```bash
python automata_basics.py
python automata_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 5 and 6 use Exercise 4, all others can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 5 dan 6 memakai Soal 4, yang lain boleh dikerjakan dengan urutan bebas.

## Watch the Machine / Lihat Mesinnya Bekerja

```bash
python automata_exercises_solved.py --tape
```

EN: Your Turing machine adds 1 to the binary number 1011, step by step. Its whole program is six rules long (`ADD_ONE`). Change them and see what happens.
ID: Mesin Turing buatanmu menambahkan 1 ke bilangan biner 1011, langkah demi langkah. Seluruh programnya hanya enam aturan (`ADD_ONE`). Ubah aturannya dan lihat apa yang terjadi.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A machine that only remembers where it is | Mesin yang hanya ingat posisinya | DFA |
| 2 | Dividing without division | Membagi tanpa pembagian | states as remainders |
| 3 | Two machines walk side by side | Dua mesin berjalan berdampingan | product construction |
| 4 | Moves for free | Langkah gratis | epsilon moves |
| 5 | Be in all places at the same time | Berada di semua tempat sekaligus | NFA simulation |
| 6 | Choices make machines shorter, not stronger | Pilihan membuat mesin lebih pendek, bukan lebih kuat | subset construction |
| 7 | A few rules, endless sentences | Beberapa aturan, kalimat tak terbatas | context-free grammars |
| 8 | The simplest computer that can do everything | Komputer paling sederhana yang bisa melakukan segalanya | Turing machine |
| 9 | Which states do the same job? (challenge) | State mana yang tugasnya sama? (tantangan) | minimization |
| 10 | Your own regular expressions (challenge) | Regular expression buatanmu sendiri (tantangan) | parsing, sets of places |

## Key Takeaways / Poin Penting

- A state is everything the machine knows. Ask what it has to remember.
  State adalah semua yang diketahui mesin. Tanyakan apa yang harus diingatnya.
- To simulate guessing, remember the set of all possible places.
  Untuk meniru tebakan, ingat set berisi semua tempat yang mungkin.
- A finite machine can't count without a limit. A grammar can match pairs.
  Mesin berhingga tidak bisa menghitung tanpa batas. Tata bahasa bisa mencocokkan pasangan.
- A Turing machine can calculate everything a computer can, but no program can tell whether every program stops.
  Mesin Turing bisa menghitung semua yang bisa dihitung komputer, tapi tidak ada program yang tahu apakah setiap program akan berhenti.
- Regular expressions that try one way after the other can explode. Sets of places can't.
  Regular expression yang mencoba jalannya satu per satu bisa meledak. Set berisi tempat tidak.
