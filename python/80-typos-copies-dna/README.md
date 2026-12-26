# Topic 80 — Typos, Copies, and DNA / Topik 80 — Salah Ketik, Salinan, dan DNA

EN: How similar are two texts? Spelling correction, plagiarism, your own `git diff`, and the plan of life.
ID: Seberapa mirip dua teks? Koreksi ejaan, plagiarisme, `git diff` buatanmu sendiri, dan rencana kehidupan.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `compare_basics.py` | Lesson code: Hamming distance, sliding window, edit distance, spelling correction, codons, shingles, longest common piece, diff, genome assembly | Kode pembelajaran: Hamming distance, jendela bergerak, edit distance, koreksi ejaan, kodon, shingles, potongan bersama terpanjang, diff, penyusunan genom |
| `compare_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `compare_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Topic 45 (algorithm patterns) helps with Exercises 4, 8, and 9. Nothing has to be installed, and you don't need to know any biology.
ID: Kamu butuh Topik 12 (Python menengah). Topik 45 (pola algoritma) membantu untuk Soal 4, 8, dan 9. Tidak ada yang perlu diinstal, dan kamu tidak perlu tahu biologi.

## How to Run / Cara Menjalankan

```bash
python compare_basics.py
python compare_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 5 uses your Exercise 4. The others don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 5 memakai Soal 4 buatanmu. Yang lain tidak saling bergantung.

## Compare Two Files / Bandingkan Dua File

```bash
python compare_exercises_solved.py --diff compare_exercises_unsolved.py compare_exercises_solved.py
```

EN: Your Exercise 9 shows what changed between two text files. Compare it with `git diff --no-index` for the same two files.
ID: Soal 9 buatanmu menunjukkan apa yang berubah di antara dua file teks. Bandingkan dengan `git diff --no-index` untuk dua file yang sama.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Spot the difference | Cari perbedaannya | Hamming distance |
| 2 | The other side of the ladder | Sisi lain dari tangganya | translate, reversing |
| 3 | Find it, even with typos | Temukan, walaupun salah ketik | sliding window |
| 4 | How many typos? | Berapa salah ketik? | edit distance |
| 5 | Did you mean ...? | Maksudmu ...? | spelling correction |
| 6 | Read the plan of life | Baca rencana kehidupan | codons |
| 7 | Did you write this yourself? | Apakah kamu menulis ini sendiri? | shingles |
| 8 | The longest piece that both have | Potongan terpanjang yang ada di keduanya | longest common substring |
| 9 | Write your own `git diff` | Tulis `git diff` buatanmu sendiri | longest common subsequence |
| 10 | The torn letter | Surat yang sobek | genome assembly with a dictionary |

## Key Takeaways / Poin Penting

- Ask the same question for shorter texts and write the answers into a table.
  Tanyakan pertanyaan yang sama untuk teks yang lebih pendek dan tulis jawabannya di tabel.
- There are len(text) - size + 1 windows.
  Ada len(text) - size + 1 jendela.
- A dictionary "beginning -> piece" replaces millions of comparisons.
  Dictionary "awal -> potongan" menggantikan jutaan perbandingan.
- Tidy up capital letters and punctuation before you compare.
  Rapikan huruf besar dan tanda baca sebelum membandingkan.
- A high similarity is a reason to look, not a proof.
  Kemiripan yang tinggi adalah alasan untuk memeriksa, bukan bukti.
