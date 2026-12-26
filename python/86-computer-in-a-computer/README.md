# Topic 86 — A Computer Inside the Computer / Topik 86 — Komputer di Dalam Komputer

EN: What happens when you press Run: build a stack machine, a compiler for it, an optimizer, and a garbage collector.
ID: Apa yang terjadi saat kamu menekan Run: buat mesin stack, compiler untuknya, optimizer, dan garbage collector.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `machine_basics.py` | Lesson code: bytecode, the stack, instructions as data, verifier, labels and jumps, the machine loop, compiling, optimizing, frames, garbage collection | Kode pembelajaran: bytecode, stack, instruksi sebagai data, verifier, label dan jump, loop mesin, compiling, optimasi, frame, garbage collection |
| `machine_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `machine_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12. Topic 50 (your own language) is a good neighbor: there you read a language, here you translate it. Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12. Topik 50 (bahasa sendiri) cocok sebagai pendamping: di sana kamu membaca sebuah bahasa, di sini kamu menerjemahkannya. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python machine_basics.py
python machine_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 9 uses your Exercise 6. Exercise 10 is Exercise 5 with two more instructions.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 9 memakai Soal 6 buatanmu. Soal 10 adalah Soal 5 ditambah dua instruksi.

## Your Machine and Python's / Mesinmu dan Milik Python

```bash
python machine_exercises_solved.py --show
```

EN: Your compiler translates a small program with a loop, and your machine runs it. Below it you see the real bytecode that Python makes from the same program. Compare them line by line: the ideas are the same.
ID: Compiler buatanmu menerjemahkan program kecil dengan loop, dan mesin buatanmu menjalankannya. Di bawahnya kamu melihat bytecode sebenarnya yang dibuat Python dari program yang sama. Bandingkan baris demi baris: idenya sama.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A stack of numbers | Tumpukan angka | stack |
| 2 | From text to instructions | Dari teks ke instruksi | assembler |
| 3 | Is there enough space? | Apakah tempatnya cukup? | verifier |
| 4 | Nobody wants to count lines | Tidak ada yang mau menghitung baris | labels |
| 5 | The machine | Mesinnya | virtual machine |
| 6 | From "2 * x + 1" to instructions | Dari "2 * x + 1" ke instruksi | compiler, recursion |
| 7 | Why calculate 60 * 60 again and again? | Kenapa menghitung 60 * 60 berulang kali? | constant folding |
| 8 | Who takes out the trash? | Siapa yang membuang sampah? | garbage collection |
| 9 | if and while don't exist | if dan while tidak ada | compiling control flow |
| 10 | What "stack overflow" means | Apa arti "stack overflow" | frames, calls |

## Key Takeaways / Poin Penting

- A program is data: other programs can read, check, and write it.
  Program adalah data: program lain bisa membaca, memeriksa, dan menulisnya.
- The number on top of the stack is the right one.
  Angka paling atas di stack adalah yang kanan.
- if and while are only jumps.
  if dan while hanyalah jump.
- Every open function has a frame: its place to return to and its variables.
  Setiap fungsi yang terbuka punya frame: tempat kembali dan variabelnya.
- An object that no variable can reach is garbage.
  Objek yang tidak bisa dicapai variabel mana pun adalah sampah.
