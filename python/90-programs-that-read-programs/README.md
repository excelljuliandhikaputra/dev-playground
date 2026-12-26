# Topic 90 — Programs That Read Programs / Topik 90 — Program yang Membaca Program

EN: Build your own code checker: it finds unused imports, dead functions, copies, and classic traps, without running the program.
ID: Buat pemeriksa kode sendiri: ia menemukan import yang tidak dipakai, function mati, salinan, dan jebakan klasik, tanpa menjalankan programnya.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `reader_basics.py` | Lesson code: syntax trees, walking, names, lines, imports, complexity, traps, graphs of functions, tokens, comparing trees | Kode pembelajaran: syntax tree, penelusuran, nama, baris, import, complexity, jebakan, graph function, token, membandingkan tree |
| `reader_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `reader_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12. It helps if you know recursion and trees (Topics 24 and 38). Nothing has to be installed. With a Python older than 3.12, one test about f-strings is skipped.
ID: Kamu butuh Topik 01 sampai 12. Akan membantu kalau kamu mengenal rekursi dan tree (Topik 24 dan 38). Tidak ada yang perlu diinstal. Dengan Python yang lebih lama dari 3.12, satu test tentang f-string dilewati.

## How to Run / Cara Menjalankan

```bash
python reader_basics.py
python reader_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 8 uses your Exercise 7.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 8 memakai Soal 7 buatanmu.

## Check Your Own Programs / Periksa Programmu Sendiri

```bash
python reader_exercises_solved.py --read
python reader_exercises_solved.py --read ../11-mini-project/grade_manager_solved.py
```

EN: Tells you what looks strange in one of your files. Without a file name it shows an example. It only reads: your program isn't started and isn't changed. It needs your Exercises 1, 3, 4, 5, 6, 8, and 10. Not every note is a mistake: a function that is only used from another file also looks unused.
ID: Memberi tahu apa yang terlihat aneh di salah satu filemu. Tanpa nama file, ia menampilkan sebuah contoh. Ia hanya membaca: programmu tidak dijalankan dan tidak diubah. Ini butuh Soal 1, 3, 4, 5, 6, 8, dan 10 buatanmu. Tidak semua catatan adalah kesalahan: function yang hanya dipakai dari file lain juga terlihat tidak dipakai.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | What is in this program? | Apa isi program ini? | ast.walk |
| 2 | Which functions does it call? | Function mana yang dipanggilnya? | Call, Name, Attribute |
| 3 | Which functions are too long? | Function mana yang terlalu panjang? | lineno, end_lineno |
| 4 | Imported for nothing | Di-import tanpa guna | Import, sets |
| 5 | How many ways lead through this function? | Berapa jalan yang melewati function ini? | cyclomatic complexity |
| 6 | Three classic traps | Tiga jebakan klasik | defaults, == None, except |
| 7 | Who needs whom? | Siapa butuh siapa? | call graph |
| 8 | Code that nobody needs | Kode yang tidak dibutuhkan siapa pun | reachability |
| 9 | Rename without breaking anything | Mengganti nama tanpa merusak apa pun | tokenize |
| 10 | Copy, paste, rename | Salin, tempel, ganti nama | comparing trees |

## Key Takeaways / Poin Penting

- Reading code is safe, running it is not.
  Membaca kode itu aman, menjalankannya belum tentu.
- Never write a default value like [] or {}.
  Jangan pernah menulis nilai default seperti [] atau {}.
- Write except with the name of the error.
  Tulis except dengan nama error-nya.
- A text search finds letters, a tree finds meaning.
  Pencarian teks menemukan huruf, tree menemukan arti.
- Replace from the end to the beginning.
  Ganti dari akhir ke awal.
