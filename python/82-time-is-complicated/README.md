# Topic 82 — Time Is Complicated / Topik 82 — Waktu Itu Rumit

EN: Leap years, ages, the Javanese weton, time zones, working days, and finding a free hour for everybody.
ID: Tahun kabisat, umur, weton Jawa, zona waktu, hari kerja, dan mencari jam kosong untuk semua orang.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `time_basics.py` | Lesson code: date, datetime, timedelta, leap years, day numbers, two cycles, time zones, working days, nth weekday, gaps between appointments | Kode pembelajaran: date, datetime, timedelta, tahun kabisat, nomor hari, dua siklus, zona waktu, hari kerja, hari ke-n dalam bulan, celah di antara janji |
| `time_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `time_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Nothing has to be installed.
ID: Kamu butuh Topik 12 (Python menengah). Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python time_basics.py
python time_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 4, 6, and 9 use your Exercise 1. The others don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 4, 6, dan 9 memakai Soal 1 buatanmu. Yang lain tidak saling bergantung.

## Your 10,000th Day / Hari Ke-10.000-mu

```bash
python time_exercises_solved.py --born 2005-03-14
```

EN: Write your own birthday. The program shows your weton, your age in days, and your next round number of days. Nothing is saved or sent anywhere.
ID: Tulis tanggal lahirmu sendiri. Programnya menampilkan wetonmu, umurmu dalam hari, dan angka bulat hari berikutnya. Tidak ada yang disimpan atau dikirim ke mana pun.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Thirty days has September | September punya tiga puluh hari | leap years |
| 2 | "Posted 3 hours ago" | "Diposting 3 jam lalu" | units |
| 3 | How old are you? | Berapa umurmu? | comparing tuples |
| 4 | Every day gets a number | Setiap hari mendapat nomor | counting days |
| 5 | Two calendars at once | Dua kalender sekaligus | cycles with `%` |
| 6 | "One month later" is not 30 days later | "Satu bulan kemudian" bukan 30 hari kemudian | `divmod` |
| 7 | "Ready in 5 working days" | "Siap dalam 5 hari kerja" | weekends and holidays |
| 8 | The match begins at 20:00. But where? | Pertandingannya mulai pukul 20:00. Tapi di mana? | time zones |
| 9 | Always on the second Tuesday | Selalu di Selasa kedua | nth weekday of a month |
| 10 | When do we all have time? | Kapan kita semua punya waktu? | sorted intervals |

## Key Takeaways / Poin Penting

- A month isn't 30 days, and a year isn't 365.
  Satu bulan bukan 30 hari, dan satu tahun bukan 365.
- Compare (month, day) for an age.
  Bandingkan (bulan, tanggal) untuk umur.
- Always store the time zone, or store UTC.
  Selalu simpan zona waktunya, atau simpan UTC.
- Read whether the first day counts.
  Baca apakah hari pertama dihitung.
- After an appointment, the time is taken until the later one of both ends.
  Setelah sebuah janji, waktunya terpakai sampai yang lebih akhir dari kedua selesainya.
