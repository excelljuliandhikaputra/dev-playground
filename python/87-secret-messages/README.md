# Topic 87 — Secret Messages / Topik 87 — Pesan Rahasia

EN: Break codes that were safe for 300 years, agree on a secret in public, and calculate the six digits of an authenticator app.
ID: Bongkar sandi yang aman selama 300 tahun, sepakati rahasia di depan umum, dan hitung enam digit dari aplikasi authenticator.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `secret_basics.py` | Lesson code: Caesar, letter frequencies, commitments, Vigenere, one-time pad, Diffie-Hellman, TOTP, bad random numbers, secret sharing | Kode pembelajaran: Caesar, frekuensi huruf, commitment, Vigenere, one-time pad, Diffie-Hellman, TOTP, angka acak yang buruk, secret sharing |
| `secret_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `secret_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12. Topic 47 (bits and bytes) helps with Exercises 5 and 7, Topic 55 (discrete math) with Exercises 6, 8, and 9. Nothing has to be installed. These are exercises: for real secrets, always use a well-tested library.
ID: Kamu butuh Topik 01 sampai 12. Topik 47 (bit dan byte) membantu untuk Soal 5 dan 7, Topik 55 (matematika diskrit) untuk Soal 6, 8, dan 9. Tidak ada yang perlu diinstal. Ini latihan: untuk rahasia yang sebenarnya, selalu pakai library yang sudah teruji.

## How to Run / Cara Menjalankan

```bash
python secret_basics.py
python secret_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 2, 4, and 10 use the exercises before them.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 2, 4, dan 10 memakai soal sebelumnya.

## Find a Key That Nobody Told You / Temukan Kunci yang Tidak Diberitahukan

```bash
python secret_exercises_solved.py --crack
```

EN: The program encrypts a letter with a random key of 3 to 8 letters. Your functions only see the encrypted text, and find the key. At the end you see the real key and can compare. It needs your Exercises 1, 2, 4, and 10.
ID: Programnya mengenkripsi sebuah surat dengan kunci acak berisi 3 sampai 8 huruf. Fungsi buatanmu hanya melihat teks terenkripsinya, dan menemukan kuncinya. Di akhir kamu melihat kunci yang sebenarnya dan bisa membandingkan. Ini butuh Soal 1, 2, 4, dan 10 buatanmu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Julius Caesar's secret | Rahasia Julius Caesar | shift, % 26 |
| 2 | 25 tries are enough | 25 percobaan sudah cukup | letter frequencies |
| 3 | Heads or tails over the phone | Kepala atau ekor lewat telepon | commitment, SHA-256 |
| 4 | Every letter gets another shift | Setiap huruf mendapat shift berbeda | Vigenere |
| 5 | The perfect secret and the mistake that breaks it | Rahasia sempurna dan kesalahan yang merusaknya | one-time pad, XOR |
| 6 | A common secret, although everybody is listening | Rahasia bersama, padahal semua orang mendengar | Diffie-Hellman |
| 7 | The six digits in your authenticator app | Enam digit di aplikasi authenticator | TOTP, HMAC |
| 8 | This "random" number can be guessed | Angka "acak" ini bisa ditebak | linear congruential generator |
| 9 | Three of five must come together | Tiga dari lima harus berkumpul | secret sharing |
| 10 | 300 years unbroken | 300 tahun tidak terbongkar | breaking Vigenere |

## Key Takeaways / Poin Penting

- Never invent your own encryption for a real project.
  Jangan pernah menciptakan enkripsi sendiri untuk proyek nyata.
- A code that keeps the letter frequencies can be broken.
  Sandi yang mempertahankan frekuensi huruf bisa dibongkar.
- A one-time key is perfect once, and worthless twice.
  Kunci sekali pakai itu sempurna sekali, dan tidak berguna kalau dipakai dua kali.
- Passwords and keys come from secrets, never from random.
  Password dan kunci dibuat dengan secrets, jangan pernah dengan random.
- Two people can agree on a secret while everybody is listening.
  Dua orang bisa menyepakati rahasia walaupun semua orang mendengar.
