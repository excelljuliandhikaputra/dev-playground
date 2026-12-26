# Topic 66 — Program Design / Topik 66 — Desain Program

EN: Ten small designs that real programs use every day: undo, commands, events, layers, and code that you can test without sending a mail.
ID: Sepuluh desain kecil yang dipakai program nyata setiap hari: undo, perintah, event, lapisan, dan kode yang bisa diuji tanpa mengirim e-mail.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `design_basics.py` | Lesson code: strategy, state, composite, observer, registry, command, dependency injection, proxy, middleware | Kode pembelajaran: strategy, state, composite, observer, registry, command, dependency injection, proxy, middleware |
| `design_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `design_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 43 (classes, decorators). Topic 23 (testing) helps. Nothing has to be installed.
ID: Kamu butuh Topik 43 (class, decorator). Topik 23 (testing) membantu. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python design_basics.py
python design_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Try It / Cobalah

```bash
python design_exercises_solved.py --bot
```

EN: A small task bot in the terminal, made of your classes from Exercises 4, 5 and 6. Type `add read chapter 3`, `list`, `undo`, `redo`, `quit`. Then add a command of your own in `run_bot`: it needs only one new function.
ID: Bot tugas kecil di terminal, dibuat dari class buatanmu di Soal 4, 5, dan 6. Ketik `add read chapter 3`, `list`, `undo`, `redo`, `quit`. Lalu tambahkan perintah buatanmu sendiri di `run_bot`: cukup satu fungsi baru.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Functions in a list | Fungsi di dalam list | strategy |
| 2 | An order can't arrive before it was sent | Pesanan tidak bisa tiba sebelum dikirim | state machine |
| 3 | A box in a box in a box | Kotak di dalam kotak di dalam kotak | composite |
| 4 | Tell everybody who wants to know | Beri tahu semua yang ingin tahu | observer |
| 5 | Add a command without touching the program | Menambah perintah tanpa menyentuh programnya | registry, decorator |
| 6 | Ctrl+Z | Ctrl+Z | command, undo and redo |
| 7 | Test it without sending a single mail | Menguji tanpa mengirim satu pun e-mail | dependency injection, spy |
| 8 | Don't ask the weather service every second | Jangan bertanya ke layanan cuaca setiap detik | proxy, cache |
| 9 | One layer around the other (challenge) | Satu lapisan mengelilingi yang lain (tantangan) | middleware, closures |
| 10 | Who needs what? (challenge) | Siapa butuh apa? (tantangan) | container, recursion |

## Key Takeaways / Poin Penting

- A good design lets you add something without changing the old code.
  Desain yang baik membuatmu bisa menambah sesuatu tanpa mengubah kode lama.
- Functions are values: put them into lists and dicts.
  Fungsi adalah nilai: masukkan ke list dan dict.
- What a function needs (time, network) should come from outside, then you can test it.
  Apa yang dibutuhkan sebuah fungsi (waktu, jaringan) sebaiknya datang dari luar, supaya bisa diuji.
- Lists and dicts of an object are made in __init__, never directly in the class.
  List dan dict milik sebuah objek dibuat di __init__, jangan langsung di dalam class.
- Use a pattern only when you have the problem that it solves.
  Pakai sebuah pattern hanya kalau kamu punya masalah yang dipecahkannya.
