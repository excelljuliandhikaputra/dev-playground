# Topic 47 — Bits and Bytes / Topik 47 — Bit dan Byte

EN: What is really inside a number, a letter, an image and a zip file? Binary, hex, bit operators, negative numbers, floats, UTF-8, your own image file, and your own compression.
ID: Apa sebenarnya isi sebuah angka, huruf, gambar, dan file zip? Biner, hex, operator bit, bilangan negatif, float, UTF-8, file gambar buatanmu, dan kompresi buatanmu.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `bits_basics.py` | Lesson code: binary, hex, bit operators, bytes, two's complement, floats, UTF-8, files, compression | Kode pembelajaran: biner, hex, operator bit, bytes, two's complement, float, UTF-8, file, kompresi |
| `bits_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `bits_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 12 first; Exercise 10 also needs the heap from Topic 38. Only plain Python. This topic goes well with a computer architecture or operating systems course.
ID: Selesaikan dulu Topik 12; Soal 10 juga butuh heap dari Topik 38. Hanya Python biasa. Topik ini cocok dikerjakan bersama kuliah arsitektur komputer atau sistem operasi.

## How to Run / Cara Menjalankan

```bash
python bits_basics.py
python bits_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The checker names the first byte that is different.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Checker menyebutkan byte pertama yang berbeda.

## Your Picture / Gambarmu

```bash
python bits_exercises_solved.py --picture
```

EN: Your function writes a real image, `my_picture.bmp`, that every image program can open. Then it is compressed: once as it is (it gets larger!), and once with the colors separated. The picture is ignored by git.
ID: Fungsimu menulis gambar sungguhan, `my_picture.bmp`, yang bisa dibuka program gambar mana pun. Lalu gambarnya dikompres: sekali apa adanya (malah membesar!), dan sekali dengan warna yang dipisahkan. Gambarnya diabaikan git.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Only 0 and 1 | Hanya 0 dan 1 | binary |
| 2 | And back again | Dan kembali lagi | bases, hex |
| 3 | Three switches in one number | Tiga saklar dalam satu angka | `&` |
| 4 | Where is the minus? | Di mana minusnya? | two's complement |
| 5 | A secret with one operator | Rahasia dengan satu operator | `^`, bytes |
| 6 | Say it shorter | Tulis lebih pendek | run-length encoding |
| 7 | Back to the original | Kembali ke aslinya | bytes |
| 8 | One letter, one to four bytes | Satu huruf, satu sampai empat byte | UTF-8 |
| 9 | Your own image file (challenge) | File gambarmu sendiri (tantangan) | file formats |
| 10 | Frequent letters get short codes (challenge) | Huruf yang sering muncul mendapat kode pendek (tantangan) | Huffman, heap |

## Key Takeaways / Poin Penting

- Everything in a computer is a row of bytes. The format says what they mean.
  Semua yang ada di komputer adalah deretan byte. Formatnya menentukan artinya.
- One hex digit is 4 bits, two are one byte.
  Satu digit hex adalah 4 bit, dua digit adalah satu byte.
- Most decimal numbers don't fit exactly into a float.
  Kebanyakan angka desimal tidak pas di dalam float.
- Text becomes bytes only with an encoding. Use UTF-8 and write it down.
  Teks menjadi byte hanya lewat encoding. Pakai UTF-8 dan tuliskan.
- Compression needs a pattern. Without one, the file gets larger.
  Kompresi butuh pola. Tanpa pola, file-nya membesar.
