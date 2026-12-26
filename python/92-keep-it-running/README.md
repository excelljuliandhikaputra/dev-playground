# Topic 92 — Keep It Running / Topik 92 — Menjaga Tetap Berjalan

EN: After the launch: read logs, measure waiting times, ring the alarm at the right moment, and find out what is broken.
ID: Setelah programnya terbit: membaca log, mengukur waktu tunggu, membunyikan alarm pada saat yang tepat, dan mencari tahu apa yang rusak.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `running_basics.py` | Lesson code: availability, log lines, percentiles, counting per minute, grouping messages, alarms, spare parts, comparing groups, traces, circuit breaker | Kode pembelajaran: ketersediaan, baris log, persentil, menghitung per menit, mengelompokkan pesan, alarm, cadangan, membandingkan kelompok, trace, circuit breaker |
| `running_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `running_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12, and Topic 39 (regular expressions). It helps if you have built a web app (Topic 29 or 40). Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 39 (regular expression). Akan membantu kalau kamu pernah membuat web app (Topik 29 atau 40). Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python running_basics.py
python running_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Watch a Server / Memantau Sebuah Server

```bash
python running_exercises_solved.py --watch
python running_exercises_solved.py --watch server.log
```

EN: Shows how a web server is doing: waiting times, a picture of every minute, alarms, and the first suspect. Without a file name it invents 25 minutes with a problem in them. It only reads the file. It needs your Exercises 2, 3, 4, 6, and 8.
ID: Menunjukkan keadaan sebuah web server: waktu tunggu, gambar setiap menit, alarm, dan tersangka pertama. Tanpa nama file, ia mengarang 25 menit yang berisi masalah. Ia hanya membaca file itu. Ini butuh Soal 2, 3, 4, 6, dan 8 buatanmu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | What does "99.9 % online" mean? | Apa arti "99.9 % online"? | availability |
| 2 | One line of a log | Satu baris log | re.fullmatch |
| 3 | How long do the unlucky ones wait? | Berapa lama yang tidak beruntung menunggu? | percentiles, p95 |
| 4 | Silence is also a signal | Kesunyian juga sebuah tanda | counting with gaps |
| 5 | 5000 errors, or one error 5000 times? | 5000 error, atau satu error 5000 kali? | grouping messages |
| 6 | An alarm that doesn't cry wolf | Alarm yang tidak asal berbunyi | state, hysteresis |
| 7 | Chains and spare parts | Rantai dan cadangan | independent probabilities |
| 8 | What do the broken requests have in common? | Apa persamaan permintaan yang gagal? | comparing shares |
| 9 | Who is the slow one? | Siapa yang lambat? | traces, overlapping intervals |
| 10 | Stop asking | Berhenti bertanya | circuit breaker |

## Key Takeaways / Poin Penting

- Look at p95, not only at the average.
  Lihat p95, jangan hanya rata-ratanya.
- No data can be the worst sign of all.
  Tidak ada data bisa menjadi tanda terburuk.
- An alarm needs several bad minutes to begin and several good ones to end.
  Alarm butuh beberapa menit buruk untuk mulai dan beberapa menit baik untuk berakhir.
- Compare shares, not numbers.
  Bandingkan bagiannya, bukan jumlahnya.
- First stop the damage, then understand.
  Pertama hentikan kerusakannya, baru pahami.
