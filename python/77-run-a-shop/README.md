# Topic 77 — Run a Shop / Topik 77 — Menjalankan Toko

EN: The cash desk, the stock, the books, and the loan: programs that nearly every company needs.
ID: Kasir, stok, pembukuan, dan pinjaman: program yang dibutuhkan hampir setiap perusahaan.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `shop_basics.py` | Lesson code: money as whole numbers, check digits, rounding, offers, double-entry bookkeeping, first in first out, order quantity, loans, reconciliation, subset sum, fixed costs | Kode pembelajaran: uang sebagai bilangan bulat, check digit, pembulatan, promo, pembukuan berpasangan, first in first out, jumlah pemesanan, pinjaman, rekonsiliasi, subset sum, biaya tetap |
| `shop_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `shop_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Topic 41 (patterns for algorithms) helps with Exercises 9 and 10. Nothing has to be installed. The tax rates and loans here are examples, not advice.
ID: Kamu butuh Topik 12 (Python menengah). Topik 41 (pola algoritma) membantu untuk Soal 9 dan 10. Tidak ada yang perlu diinstal. Tarif pajak dan pinjaman di sini adalah contoh, bukan nasihat.

## How to Run / Cara Menjalankan

```bash
python shop_basics.py
python shop_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Open the Shop / Buka Tokonya

```bash
python shop_exercises_solved.py --day
```

EN: Three customers visit a small shop. Your Exercises 2, 3, 4, and 5 write the receipts, find out what the sold goods cost, and close the books. The sum of all accounts must be 0.
ID: Tiga pelanggan datang ke toko kecil. Soal 2, 3, 4, dan 5 buatanmu menulis struknya, mencari biaya barang yang terjual, dan menutup pembukuan. Jumlah semua akun harus 0.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Did the scanner read it right? | Apakah pemindainya membaca dengan benar? | check digit |
| 2 | The receipt is wrong by 1 rupiah | Struknya salah 1 rupiah | rounding |
| 3 | Buy 2, get 1 free | Beli 2, gratis 1 | groups and rests |
| 4 | Money never just disappears | Uang tidak pernah hilang begitu saja | double-entry bookkeeping |
| 5 | Which bag of rice did I sell? | Karung beras mana yang kujual? | first in, first out |
| 6 | Order every day, or once a year? | Pesan setiap hari, atau setahun sekali? | economic order quantity |
| 7 | "Only 200,000 per month" | "Cuma 200.000 per bulan" | paying back a loan |
| 8 | Who has paid? | Siapa yang sudah membayar? | reconciliation |
| 9 | One transfer for many bills | Satu transfer untuk banyak tagihan | subset sum |
| 10 | The cheap shop with the expensive truck | Toko murah dengan truk mahal | fixed costs |

## Key Takeaways / Poin Penting

- Money is int, in the smallest unit.
  Uang adalah int, dalam satuan terkecil.
- Round once, at the end.
  Bulatkan satu kali, di akhir.
- Write every amount down twice, and the sum must be 0.
  Tulis setiap jumlah dua kali, dan jumlahnya harus 0.
- Don't delete a wrong entry: write one that takes it back.
  Jangan hapus catatan yang salah: tulis catatan yang membatalkannya.
- "1.5% per month" can mean two very different loans.
  "1,5% per bulan" bisa berarti dua pinjaman yang sangat berbeda.
