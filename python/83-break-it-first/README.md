# Topic 83 — Break It First / Topik 83 — Rusakkan Duluan

EN: Find bugs before your users do: edges, combinations, random input, shrinking, model checking, and tests for your tests.
ID: Temukan bug sebelum penggunamu: batas, kombinasi, input acak, pengecilan, model checking, dan tes untuk tesmu.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `break_basics.py` | Lesson code: boundary values, combinations, flaky tests, property-based testing, regression tests, shrinking, coverage, model checking, mutation testing | Kode pembelajaran: nilai batas, kombinasi, flaky test, property-based testing, regression test, shrinking, coverage, model checking, mutation testing |
| `break_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `break_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 23 (testing). Topic 24 (breadth-first search) helps with Exercise 8, and Topic 39 (regular expressions) with Exercise 9. Nothing has to be installed.
ID: Kamu butuh Topik 23 (testing). Topik 24 (breadth-first search) membantu untuk Soal 8, dan Topik 39 (regular expression) untuk Soal 9. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python break_basics.py
python break_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 10 uses your Exercise 9. The others don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 10 memakai Soal 9 buatanmu. Yang lain tidak saling bergantung.

## The Bug Hunt / Berburu Bug

```bash
python break_exercises_solved.py --hunt
```

EN: The function `without_doubles` passes ten normal tests. Your Exercise 4 finds a list that breaks it, and your Exercise 6 makes that list small. Can you now see the bug in the code? Afterwards, your Exercise 10 shows which tests are missing for `grade`.
ID: Fungsi `without_doubles` lolos sepuluh tes biasa. Soal 4 buatanmu menemukan list yang merusaknya, dan Soal 6 buatanmu mengecilkan list itu. Sekarang, bisakah kamu melihat bug di kodenya? Setelah itu, Soal 10 buatanmu menunjukkan tes mana yang kurang untuk `grade`.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Bugs live at the edge | Bug tinggal di batas | boundary values |
| 2 | It works on my phone | Di ponselku bisa | combinations |
| 3 | "Just run it again" | "Jalankan saja lagi" | flaky tests |
| 4 | A rule instead of examples | Aturan, bukan contoh | property-based testing |
| 5 | I only made it faster, I promise | Aku hanya membuatnya lebih cepat, janji | regression test |
| 6 | Nobody wants to read 200 lines | Tidak ada yang mau membaca 200 baris | shrinking |
| 7 | The tests take an hour, and you have five minutes | Tesnya butuh satu jam, dan kamu punya lima menit | coverage, greedy |
| 8 | Click, click, back, click, crash | Klik, klik, kembali, klik, crash | model checking |
| 9 | Bugs on purpose | Bug yang disengaja | mutants |
| 10 | Who tests the tests? | Siapa yang menguji tesnya? | mutation testing |

## Key Takeaways / Poin Penting

- Test both limits and their neighbors.
  Tes kedua batas dan tetangganya.
- A rule is true for every input, so the computer can invent the inputs.
  Aturan berlaku untuk setiap input, jadi komputer bisa mengarang input-nya.
- Use a seed, so that you can repeat a bug.
  Pakai seed supaya kamu bisa mengulang bug-nya.
- Make a failing input small before you look for the reason.
  Kecilkan input yang gagal sebelum mencari penyebabnya.
- Put a bug in on purpose: if no test turns red, a test is missing.
  Masukkan bug dengan sengaja: kalau tidak ada tes yang merah, ada tes yang kurang.
