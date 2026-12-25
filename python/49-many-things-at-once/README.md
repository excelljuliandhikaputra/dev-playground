# Topic 49 — Many Things at Once / Topik 49 — Banyak Hal Sekaligus

EN: Ten downloads in the time of one: threads, locks, queues and asyncio. And the bugs that only appear once a week.
ID: Sepuluh unduhan dalam waktu satu unduhan: thread, lock, queue, dan asyncio. Serta bug yang hanya muncul seminggu sekali.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `concurrency_basics.py` | Lesson code: scheduling, threads, race conditions, locks, deadlock, queues, asyncio, which one to use, an own event loop | Kode pembelajaran: penjadwalan, thread, race condition, lock, deadlock, queue, asyncio, mana yang dipakai, event loop buatan sendiri |
| `concurrency_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `concurrency_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 24 (deque), Topic 38 (heap) and Topic 43 (`yield`) first. Only plain Python, 3.11 or newer. Exercise 1, 2, 4 and 8 go well with an operating systems course.
ID: Selesaikan dulu Topik 24 (deque), Topik 38 (heap), dan Topik 43 (`yield`). Hanya Python biasa, versi 3.11 atau lebih baru. Soal 1, 2, 4, dan 8 cocok dikerjakan bersama kuliah sistem operasi.

## How to Run / Cara Menjalankan

```bash
python concurrency_basics.py
python concurrency_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. If something waits forever, the checker gives up after 4 seconds and says "it hangs".
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kalau ada yang menunggu selamanya, checker menyerah setelah 4 detik dan berkata "it hangs".

## The Race / Perlombaannya

```bash
python concurrency_exercises_solved.py --race
```

EN: The same tools, two kinds of work. With the reference answers, on one PC:
ID: Alat yang sama, dua jenis pekerjaan. Dengan jawaban acuan, di satu PC:

| | 10 downloads (waiting) | 10 calculations (working) |
|---|---:|---:|
| one after the other / satu per satu | 2.00 s | 1.18 s |
| 10 threads | 0.20 s | 1.15 s |
| asyncio | 0.19 s | - |

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | One cook, many orders | Satu koki, banyak pesanan | first come, first served |
| 2 | Everybody gets a turn | Semua mendapat giliran | round robin |
| 3 | Don't wait one after the other | Jangan menunggu satu per satu | threads |
| 4 | Two hands in one wallet | Dua tangan di satu dompet | lock |
| 5 | Four workers, one line | Empat pekerja, satu antrean | `queue.Queue` |
| 6 | One thread is enough | Satu thread sudah cukup | `gather` |
| 7 | Not all at the same door | Jangan semua di pintu yang sama | `Semaphore` |
| 8 | Everybody waits for everybody | Semua menunggu semua | deadlock |
| 9 | Ask three, take one (challenge) | Tanya tiga, ambil satu (tantangan) | timeout, cancel |
| 10 | Build your own asyncio (challenge) | Buat asyncio-mu sendiri (tantangan) | generators, heap |

## Key Takeaways / Poin Penting

- Threads and asyncio help with waiting, not with calculating.
  Thread dan asyncio membantu saat menunggu, bukan saat menghitung.
- The check and the change belong into the same lock.
  Pemeriksaan dan perubahan harus ada di lock yang sama.
- Start all threads first, then join them.
  Start semua thread dulu, baru join.
- A deadlock needs a circle. Taking locks in the same order prevents it.
  Deadlock butuh lingkaran. Mengambil lock dengan urutan yang sama mencegahnya.
- No threads, no thread bugs. Measure before you add them.
  Tanpa thread, tanpa bug thread. Ukur dulu sebelum menambahkannya.
