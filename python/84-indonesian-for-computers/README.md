# Topic 84 — Indonesian for Computers / Topik 84 — Bahasa Indonesia untuk Komputer

EN: Teach a program your own language: chat spelling, prices, sentences, syllables, number words, prefixes, roots, and guessing the language.
ID: Ajari program bahasamu sendiri: ejaan chat, harga, kalimat, suku kata, angka dalam kata, awalan, kata dasar, dan menebak bahasa.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `indonesian_basics.py` | Lesson code: re.sub with a function, prices, sentence splitting, syllables, numbers as words, the prefix me-, stemming, trigrams | Kode pembelajaran: re.sub dengan fungsi, harga, pemotongan kalimat, suku kata, angka sebagai kata, awalan me-, stemming, trigram |
| `indonesian_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `indonesian_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 39 (regular expressions). The rules here are simplified: a real language always has exceptions, and real projects use a large dictionary. Nothing has to be installed.
ID: Kamu butuh Topik 39 (regular expression). Aturan di sini disederhanakan: bahasa yang sebenarnya selalu punya pengecualian, dan proyek nyata memakai kamus yang besar. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python indonesian_basics.py
python indonesian_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Take a Text Apart / Bongkar Sebuah Teks

```bash
python indonesian_exercises_solved.py --read "Anak2 dirumah Dr. Budi membacakan 25 buku. Harganya 1,5 juta!"
```

EN: Your functions repair the spelling, cut the text into sentences, find the roots, and write the numbers in words. The small dictionary at the end of the file only knows about 30 roots: add your own.
ID: Fungsi buatanmu memperbaiki ejaannya, memotong teksnya menjadi kalimat, menemukan kata dasarnya, dan menulis angkanya dengan kata-kata. Kamus kecil di akhir file hanya tahu sekitar 30 kata dasar: tambahkan sendiri.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Anak2 jaman now | Anak2 jaman now | re.sub with a function |
| 2 | "dirumah" is wrong, "dimakan" is right | "dirumah" salah, "dimakan" benar | di and ke |
| 3 | "25rb" is 25,000 | "25rb" adalah 25.000 | reading prices |
| 4 | Dr. Budi lives in Jl. Mawar No. 5 | Dr. Budi tinggal di Jl. Mawar No. 5 | sentence splitting |
| 5 | ma-kan, bu-nga, pin-tu | ma-kan, bu-nga, pin-tu | syllables |
| 6 | For the receipt | Untuk kuitansi | number to words (terbilang) |
| 7 | And back again | Dan kembali lagi | words to number |
| 8 | tulis -> menulis, but baca -> membaca | tulis -> menulis, tapi baca -> membaca | the prefix me- |
| 9 | membacakannyalah -> baca | membacakannyalah -> baca | stemming |
| 10 | Indonesian, Javanese, or English? | Indonesia, Jawa, atau Inggris? | trigrams |

## Key Takeaways / Poin Penting

- re.sub can call a function for every match.
  re.sub bisa memanggil fungsi untuk setiap match.
- A dot separates thousands in Indonesia, but decimals in Python.
  Titik memisahkan ribuan di Indonesia, tapi desimal di Python.
- Collect all possible roots first, then look into the dictionary.
  Kumpulkan dulu semua kata dasar yang mungkin, lalu lihat ke kamus.
- Rules in a fixed order are a chain of if.
  Aturan dengan urutan tetap adalah rangkaian if.
- Collect the words where your rules fail: they show what is missing.
  Kumpulkan kata-kata yang gagal: kata-kata itu menunjukkan apa yang kurang.
