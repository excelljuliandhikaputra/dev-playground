# Topic 54 — From Script to Tool / Topik 54 — Dari Skrip Menjadi Alat

EN: "It works on my laptop" isn't the end. You give a program settings, a log file, safe saving, commands with exit codes, and a real project folder, so that other people can use it.
ID: "Di laptopku jalan" bukan akhirnya. Kamu memberi sebuah program pengaturan, file log, penyimpanan yang aman, perintah dengan exit code, dan folder proyek sungguhan, supaya orang lain bisa memakainya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `tool_basics.py` | Lesson code: versions, TOML settings, environment variables, `logging`, safe files, upgrades, backoff, fake clocks, subcommands, `pyproject.toml` | Kode pembelajaran: versi, pengaturan TOML, environment variable, `logging`, file yang aman, upgrade, backoff, jam tiruan, subcommand, `pyproject.toml` |
| `tool_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `tool_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 39 (argparse, `Path`) and Topic 43 (functions as values, `unittest`) first. You need Python 3.11 or newer. Do this topic before your first group project.
ID: Selesaikan dulu Topik 39 (argparse, `Path`) dan Topik 43 (fungsi sebagai nilai, `unittest`). Kamu butuh Python 3.11 atau lebih baru. Kerjakan topik ini sebelum proyek kelompok pertamamu.

## How to Run / Cara Menjalankan

```bash
python tool_basics.py
python tool_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 3 uses Exercise 2, all others can be done in any order.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 3 memakai Soal 2, yang lain boleh dikerjakan dengan urutan bebas.

## Your Next Project / Proyekmu Berikutnya

```bash
python tool_exercises_solved.py --project
```

EN: Shows every file that your Exercise 10 creates, starts the program, and runs its test. To begin a real project, call it once in a Python terminal (`python -i tool_exercises_solved.py`):
ID: Menampilkan setiap file yang dibuat Soal 10 buatanmu, menjalankan programnya, dan menjalankan tesnya. Untuk memulai proyek sungguhan, panggil sekali di terminal Python (`python -i tool_exercises_solved.py`):

```python
make_project(Path.home() / "GitHub" / "kasir-kantin", "kasir-kantin")
```

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | 1.10 comes after 1.9 | 1.10 datang setelah 1.9 | tuples |
| 2 | "false" is not False | "false" bukan False | types |
| 3 | Who has the last word? | Siapa yang menentukan? | `tomllib`, environment |
| 4 | A diary for your program | Buku harian untuk programmu | `logging` |
| 5 | The power goes out while you save | Listrik mati saat menyimpan | `os.replace` |
| 6 | Old files meet a new program | File lama bertemu program baru | migrations |
| 7 | The network is only sometimes broken | Jaringan hanya kadang rusak | exponential backoff |
| 8 | Don't wait until tomorrow to test it | Jangan menunggu besok untuk mengujinya | dependency injection |
| 9 | 0 means that everything is fine (challenge) | 0 berarti semuanya baik (tantangan) | subcommands, exit codes |
| 10 | A home for the next project (challenge) | Rumah untuk proyek berikutnya (tantangan) | `pyproject.toml`, packages |

## Key Takeaways / Poin Penting

- Settings don't belong in the code, and passwords never belong in Git.
  Pengaturan tidak ditulis di kode, dan password tidak pernah masuk ke Git.
- Write the new file completely before you replace the old one.
  Tulis file barunya sampai lengkap sebelum mengganti yang lama.
- What a function gets from outside can be faked in a test: the clock, the network, the waiting.
  Yang diterima fungsi dari luar bisa ditiru dalam tes: jam, jaringan, waktu tunggu.
- print is for the result, logging is for the diary, the exit code is for other programs.
  print untuk hasil, logging untuk catatan, exit code untuk program lain.
- Start small. Add these parts when other people use your program.
  Mulai dari yang kecil. Tambahkan bagian-bagian ini saat orang lain memakai programmu.
