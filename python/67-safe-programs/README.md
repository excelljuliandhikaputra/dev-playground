# Topic 67 — Safe Programs / Topik 67 — Program yang Aman

EN: Protect your own programs: user names, passwords in logs, SQL, folders, comments, uploads, and a small security scanner.
ID: Melindungi programmu sendiri: username, password di log, SQL, folder, komentar, unggahan file, dan sebuah pemindai keamanan kecil.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `safe_basics.py` | Lesson code: allow lists, secrets, access control, SQL parameters, paths, escaping, file checks, JSON checks, ast | Kode pembelajaran: daftar yang diizinkan, rahasia, kontrol akses, parameter SQL, path, escaping, pemeriksaan file, pemeriksaan JSON, ast |
| `safe_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `safe_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 13 (SQL) and Topic 24 (recursion). Topic 29 (web app) helps. Nothing has to be installed. Everything here protects your own programs. Never try it on programs of other people without their written permission.
ID: Kamu butuh Topik 13 (SQL) dan Topik 24 (rekursi). Topik 29 (web app) membantu. Tidak ada yang perlu diinstal. Semua di sini melindungi programmu sendiri. Jangan pernah mencobanya di program orang lain tanpa izin tertulis.

## How to Run / Cara Menjalankan

```bash
python safe_basics.py
python safe_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Scan Your Code / Periksa Kodemu

```bash
python safe_exercises_solved.py --scan ..
```

EN: Your scanner from Exercise 10 reads all Python files of this course (or of any other folder) without running them. Not every line that it finds is a mistake: read them, and decide.
ID: Pemindaimu dari Soal 10 membaca semua file Python di kursus ini (atau di folder lain) tanpa menjalankannya. Tidak semua baris yang ditemukannya salah: baca, lalu putuskan.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Say what is allowed, not what is forbidden | Katakan apa yang diizinkan, bukan yang dilarang | allow list, fullmatch |
| 2 | Passwords don't belong in a log file | Password tidak boleh ada di file log | re.sub with groups |
| 3 | Who may do this? | Siapa yang boleh melakukan ini? | access control |
| 4 | A search box that nobody can trick | Kotak pencarian yang tidak bisa ditipu | SQL injection |
| 5 | Stay in your folder | Tetap di foldermu | path traversal |
| 6 | A comment is not a program | Komentar bukan program | XSS, escaping |
| 7 | Is this really a picture? | Apakah ini benar-benar gambar? | upload checks |
| 8 | Only the fields that you expect | Hanya field yang kamu harapkan | JSON validation |
| 9 | A calculator without eval (challenge) | Kalkulator tanpa eval (tantangan) | ast, recursion |
| 10 | Your own security scanner (challenge) | Pemindai keamanan buatanmu (tantangan) | ast.walk |

## Key Takeaways / Poin Penting

- Everything from outside can be wrong. Check it where it comes in.
  Semua yang dari luar bisa salah. Periksa di tempat masuknya.
- Say what is allowed. A list of forbidden things is never complete.
  Katakan apa yang diizinkan. Daftar larangan tidak pernah lengkap.
- Data must never become code: use ? in SQL, escape in HTML, and no eval.
  Data tidak boleh menjadi kode: pakai ? di SQL, escape di HTML, dan jangan eval.
- Begin with "not allowed", at every action, not only at the login.
  Mulai dari "tidak boleh", di setiap aksi, bukan hanya saat login.
- Test only your own programs.
  Uji hanya programmu sendiri.
