# Topic 72 — Programs for People / Topik 72 — Program untuk Manusia

EN: How to find out if people can use your program: contrast, reading order, times, texts, menus, and a checker for web pages.
ID: Cara mengetahui apakah orang bisa memakai programmu: kontras, urutan membaca, waktu, teks, menu, dan checker untuk halaman web.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `people_basics.py` | Lesson code: testing with users, contrast (WCAG), System Usability Scale, keystroke-level model, readable messages and texts, Fitts's law, keyboard order, card sorting, HTMLParser, line breaking | Kode pembelajaran: menguji dengan pengguna, kontras (WCAG), System Usability Scale, keystroke-level model, pesan dan teks yang mudah dibaca, hukum Fitts, urutan keyboard, card sorting, HTMLParser, pemotongan baris |
| `people_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `people_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python), and Topic 45 (algorithm patterns) for Exercise 10. Nothing has to be installed.
ID: Kamu butuh Topik 12 (Python menengah), dan Topik 45 (pola algoritma) untuk Soal 10. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python people_basics.py
python people_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Check a Real Page / Periksa Halaman Sungguhan

```bash
python people_exercises_solved.py --check ../40-task-app/index.html
```

EN: Your Exercise 9 reads the page and lists its problems. Try it on a page that you made yourself, too.
ID: Soal 9 buatanmu membaca halamannya dan menulis daftar masalahnya. Coba juga pada halaman yang kamu buat sendiri.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Light gray on white looks nice, but who can read it? | Abu-abu muda di atas putih terlihat bagus, tapi siapa yang bisa membacanya? | contrast, WCAG |
| 2 | Ten questions, one number | Sepuluh pertanyaan, satu angka | System Usability Scale |
| 3 | How long does it take, before it is built? | Berapa lama, sebelum programnya dibuat? | keystroke-level model |
| 4 | Nobody wants to read "7384 seconds ago" | Tidak ada yang mau membaca "7384 seconds ago" | text for people |
| 5 | Is my text too hard? | Apakah teksku terlalu sulit? | readability, LIX |
| 6 | Big and close buttons are faster. How much? | Tombol yang besar dan dekat lebih cepat. Seberapa cepat? | Fitts's law, least squares |
| 7 | Where does the Tab key go next? | Ke mana tombol Tab berikutnya? | keyboard, reading order |
| 8 | Let the users make your menu | Biarkan pengguna membuat menumu | card sorting, clustering |
| 9 | Can a blind person use this page? (challenge) | Bisakah orang tunanetra memakai halaman ini? (tantangan) | accessibility, HTMLParser |
| 10 | Beautiful paragraphs (challenge) | Paragraf yang indah (tantangan) | line breaking, dynamic programming |

## Key Takeaways / Poin Penting

- You are not the user. Watch five people and say nothing.
  Kamu bukan penggunanya. Amati lima orang dan jangan berkata apa-apa.
- Contrast of at least 4.5 for normal text, and never only a color.
  Kontras minimal 4.5 untuk teks biasa, dan jangan pernah hanya memakai warna.
- Everything has to work without a mouse.
  Semuanya harus bisa dipakai tanpa mouse.
- An error message says what happened and what to do now.
  Pesan error mengatakan apa yang terjadi dan apa yang harus dilakukan sekarang.
- A checker finds missing names, but only people find confusing ones.
  Checker menemukan nama yang tidak ada, tapi hanya manusia yang menemukan nama yang membingungkan.
