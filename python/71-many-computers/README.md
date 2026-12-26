# Topic 71 — Many Computers, One Answer / Topik 71 — Banyak Komputer, Satu Jawaban

EN: How many computers work together although messages get lost and servers crash: the ideas behind cloud databases and big data.
ID: Bagaimana banyak komputer bekerja sama walaupun pesan hilang dan server mati: ide di balik database cloud dan big data.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `cluster_basics.py` | Lesson code: Lamport clock, vector clock, MapReduce, consistent hashing, merging, quorum, idempotency, leader election, log replication, Merkle tree | Kode pembelajaran: Lamport clock, vector clock, MapReduce, consistent hashing, penggabungan, quorum, idempotency, pemilihan pemimpin, replikasi log, Merkle tree |
| `cluster_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `cluster_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 38 (data structures) and Topic 48 (networks). One computer is enough: all servers live inside of one program. Nothing has to be installed.
ID: Kamu butuh Topik 38 (struktur data) dan Topik 48 (jaringan). Satu komputer sudah cukup: semua server hidup di dalam satu program. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python cluster_basics.py
python cluster_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Watch a Server Crash / Lihat Server Mati

```bash
python cluster_exercises_solved.py --cluster
```

EN: Five servers choose a leader and save payments. Then the leader crashes. Watch who can't become the next leader, and why. You need Exercises 4, 8, and 9 for it.
ID: Lima server memilih pemimpin dan menyimpan pembayaran. Lalu pemimpinnya mati. Perhatikan siapa yang tidak bisa menjadi pemimpin berikutnya, dan kenapa. Untuk ini kamu butuh Soal 4, 8, dan 9.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Two computers, two clocks, and both are wrong | Dua komputer, dua jam, dan keduanya salah | Lamport clock |
| 2 | Did one of them know about the other? | Apakah salah satunya tahu tentang yang lain? | vector clock |
| 3 | 1000 computers count words | 1000 komputer menghitung kata | MapReduce |
| 4 | Which server has my photo? | Server mana yang punya fotoku? | consistent hashing |
| 5 | Phone and laptop were both offline | Ponsel dan laptop sama-sama offline | last writer wins, merging |
| 6 | Ask three, believe the newest | Tanya tiga, percaya yang terbaru | quorum |
| 7 | The answer got lost. Did I pay or not? | Jawabannya hilang. Sudah bayar atau belum? | idempotency |
| 8 | Who is the boss now? | Siapa pemimpinnya sekarang? | leader election, Raft |
| 9 | The same list on every server (challenge) | List yang sama di setiap server (tantangan) | log replication, Raft |
| 10 | Which of a million files are different? (challenge) | File mana dari sejuta yang berbeda? (tantangan) | Merkle tree |

## Key Takeaways / Poin Penting

- No answer doesn't mean that nothing happened.
  Tidak ada jawaban bukan berarti tidak ada yang terjadi.
- Give every request a number, so that asking again is safe.
  Beri setiap permintaan sebuah nomor, supaya bertanya lagi itu aman.
- More than half can only exist once. That is why three or five servers are used.
  Lebih dari setengah hanya bisa ada satu kali. Karena itu dipakai tiga atau lima server.
- Clocks lie. Count events instead.
  Jam bisa salah. Hitung kejadian saja.
- Use one computer as long as one is enough.
  Pakai satu komputer selama satu sudah cukup.
