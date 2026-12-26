# Topic 73 — Make a Game / Topik 73 — Membuat Game

EN: The parts of every game: time, jumps, walls, camera, levels, and enemies. At the end, you play a small platform game made of your own functions.
ID: Bagian-bagian dari setiap game: waktu, lompatan, dinding, kamera, level, dan musuh. Di akhir, kamu memainkan game platform kecil yang dibuat dari fungsimu sendiri.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `game_basics.py` | Lesson code: game loop, fixed time step, jumps, collisions, camera, tile maps, flow fields, state machines, match three, a program that plays falling blocks | Kode pembelajaran: game loop, langkah waktu tetap, lompatan, tabrakan, kamera, tile map, flow field, state machine, match three, program yang memainkan balok jatuh |
| `game_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `game_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python) and Topic 24 (algorithms). Nothing has to be installed: the window is made with tkinter, which comes with Python on Windows.
ID: Kamu butuh Topik 12 (Python menengah) dan Topik 24 (algoritma). Tidak ada yang perlu diinstal: jendelanya dibuat dengan tkinter, yang sudah ada di Python untuk Windows.

## How to Run / Cara Menjalankan

```bash
python game_basics.py
python game_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Play It / Mainkan

```bash
python game_exercises_solved.py --play
```

EN: Arrow keys to run, space to jump. Collect all coins, then go to the door. The game needs Exercises 1 to 6 and 8. Afterwards, change `LEVEL` in your file and build your own level.
ID: Tombol panah untuk berlari, spasi untuk melompat. Kumpulkan semua koin, lalu pergi ke pintu. Gamenya butuh Soal 1 sampai 6 dan 8. Setelah itu, ubah `LEVEL` di file-mu dan buat levelmu sendiri.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The same speed on every computer | Kecepatan yang sama di setiap komputer | fixed time step |
| 2 | "The jump feels wrong" | "Lompatannya terasa aneh" | gravity, jump design |
| 3 | Did the arrow hit? | Apakah panahnya kena? | box collision |
| 4 | Never inside of a wall, never through it | Tidak pernah di dalam dinding, tidak pernah menembusnya | collision response |
| 5 | The level is bigger than the window | Levelnya lebih besar dari jendela | camera |
| 6 | Draw the level with the keyboard | Gambar levelnya dengan keyboard | tile map |
| 7 | 500 enemies, and all of them find you | 500 musuh, dan semuanya menemukanmu | flow field, BFS |
| 8 | "It must have been the wind." | "Pasti cuma angin." | state machine |
| 9 | Three of the same, and everything falls (challenge) | Tiga yang sama, dan semuanya jatuh (tantangan) | match three |
| 10 | A program that plays falling blocks (challenge) | Program yang memainkan balok jatuh (tantangan) | search, evaluation |

## Key Takeaways / Poin Penting

- Count time, not pictures.
  Hitung waktunya, bukan gambarnya.
- Decide how the jump should be, then calculate the gravity.
  Tentukan dulu seperti apa lompatannya, lalu hitung gravitasinya.
- Move sideways first, then up or down, and stop at the first wall.
  Bergerak ke samping dulu, lalu naik atau turun, dan berhenti di dinding pertama.
- One state instead of ten True/False variables.
  Satu state, bukan sepuluh variabel True/False.
- Colored boxes are enough for the first version.
  Kotak berwarna sudah cukup untuk versi pertama.
