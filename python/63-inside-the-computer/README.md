# Topic 63 — Inside the Computer / Topik 63 — Isi Komputer

EN: See what the operating system does all day: hand out memory, bring a dead disk back, repair a broken message, and survive a power cut.
ID: Melihat apa yang dikerjakan sistem operasi sepanjang hari: membagi memori, menghidupkan disk yang mati, memperbaiki pesan yang rusak, dan selamat dari listrik padam.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `system_basics.py` | Lesson code: paging, page replacement, holes, blocks, the disk arm, RAID, Hamming code, banker's algorithm, write-ahead log | Kode pembelajaran: paging, page replacement, lubang memori, blok, lengan disk, RAID, kode Hamming, banker's algorithm, write-ahead log |
| `system_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `system_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12, and part 1 of Topic 47 (binary numbers, `^`). Nothing has to be installed.
ID: Kamu butuh Topik 12, dan bagian 1 dari Topik 47 (bilangan biner, `^`). Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python system_basics.py
python system_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other. They only calculate, so nothing can happen to your real disk.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soalnya tidak saling bergantung. Semuanya hanya hitungan, jadi disk aslimu aman.

## Try It / Coba

```bash
python system_exercises_solved.py --pages
python system_exercises_solved.py --noise
```

EN: `--pages` compares three rules for a full memory, and shows a case where more memory makes it worse. `--noise` sends a text through a bad cable, with and without your `repair`.
ID: `--pages` membandingkan tiga aturan untuk memori yang penuh, dan menunjukkan kasus di mana memori yang lebih besar malah lebih buruk. `--noise` mengirim teks lewat kabel yang jelek, dengan dan tanpa `repair` buatanmu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Where is it really? | Sebenarnya ada di mana? | paging, `divmod` |
| 2 | A file is scattered over the disk | File yang tersebar di disk | chains, damaged disks |
| 3 | One disk is dead, nothing is lost | Satu disk mati, tidak ada yang hilang | RAID 5, XOR |
| 4 | The memory is full, who has to go? | Memori penuh, siapa yang harus pergi? | page replacement, FIFO |
| 5 | The best rule that nobody can use | Aturan terbaik yang tidak bisa dipakai siapa pun | Belady's algorithm |
| 6 | The arm of the disk is an elevator | Lengan disk adalah lift | disk scheduling |
| 7 | A message that repairs itself | Pesan yang memperbaiki dirinya sendiri | Hamming code |
| 8 | Can everybody finish? | Apakah semuanya bisa selesai? | banker's algorithm |
| 9 | Give me 100 bytes (challenge) | Beri aku 100 byte (tantangan) | first fit, fragmentation |
| 10 | The power went out (challenge) | Listrik padam (tantangan) | write-ahead log, redo, undo |

## Key Takeaways / Poin Penting

- Every program sees its own memory, and a table translates.
  Setiap program melihat memorinya sendiri, dan sebuah table menerjemahkannya.
- The best possible result is a good ruler, even if nobody can reach it.
  Hasil terbaik yang mungkin adalah penggaris yang bagus, walaupun tidak ada yang bisa mencapainya.
- A few additional bits can bring lost data back.
  Beberapa bit tambahan bisa mengembalikan data yang hilang.
- RAID is not a backup.
  RAID bukan backup.
- Write down what you will do before you do it.
  Tulis apa yang akan kamu lakukan sebelum melakukannya.
