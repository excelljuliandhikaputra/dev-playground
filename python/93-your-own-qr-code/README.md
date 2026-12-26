# Topic 93 — Your Own QR Code / Topik 93 — QR Code Buatanmu Sendiri

EN: Turn a text into a QR code that your phone can read, without any library: bits, check numbers, eyes, zigzag, and masks.
ID: Mengubah teks menjadi QR code yang bisa dibaca ponselmu, tanpa library apa pun: bit, angka pemeriksa, mata, zigzag, dan mask.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `qr_basics.py` | Lesson code: sizes, bits, arithmetic in one byte, check numbers, long division, targets, the way of the bits, masks, the label | Kode pembelajaran: ukuran, bit, aritmetika satu byte, angka pemeriksa, pembagian bersusun, sasaran, jalannya bit, mask, label |
| `qr_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `qr_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12, and Topic 47 (bits and bytes). Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 47 (bit dan byte). Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python qr_basics.py
python qr_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 4 and 5 use your Exercise 3. The others don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 4 dan 5 memakai Soal 3 buatanmu. Yang lain tidak saling bergantung.

## Make a Real One / Buat yang Sungguhan

```bash
python qr_exercises_solved.py --make "https://example.com"
python qr_exercises_solved.py --make "Halo dari Python" halo.svg
```

EN: Writes an image file (qr.svg if you give no name). Open it in your browser and scan it with your phone. At most 106 bytes of text. It needs all ten exercises.
ID: Menulis sebuah file gambar (qr.svg kalau kamu tidak memberi nama). Buka di browser dan pindai dengan ponselmu. Teksnya paling banyak 106 byte. Ini butuh kesepuluh soal.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Which size? | Ukuran yang mana? | bytes, not letters |
| 2 | From text to numbers | Dari teks ke angka | bits, cutting into bytes |
| 3 | Strange multiplication | Perkalian yang aneh | GF(256), & and >> |
| 4 | The number everyone agreed on | Angka yang disepakati semua orang | multiplying polynomials |
| 5 | The part that repairs scratches | Bagian yang memperbaiki goresan | Reed-Solomon, long division |
| 6 | The three eyes | Ketiga mata | distance in a grid |
| 7 | Where does the first bit go? | Ke mana bit pertama? | walking through a grid |
| 8 | Shake it up | Kocok | masks |
| 9 | Which one is easiest to read? | Yang mana paling mudah dibaca? | groups in rows and columns |
| 10 | Fifteen bits that say how to read the rest | Lima belas bit yang memberi tahu cara membaca sisanya | error-correcting label |

## Key Takeaways / Poin Penting

- A QR code is just a text: look at it before you open it.
  QR code hanyalah teks: lihat dulu sebelum membukanya.
- Extra numbers can repair mistakes, not only find them.
  Angka tambahan bisa memperbaiki kesalahan, bukan hanya menemukannya.
- Count bytes when a format counts bytes.
  Hitung byte kalau formatnya menghitung byte.
- Turning the same cells around twice gives the original back.
  Membalik sel yang sama dua kali mengembalikan yang asli.
- Follow a standard exactly, and programs you have never seen can read your work.
  Ikuti standar dengan tepat, dan program yang belum pernah kamu lihat bisa membaca hasilmu.
