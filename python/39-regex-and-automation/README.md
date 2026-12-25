# Topic 39 — Regex & Automation / Topik 39 — Regex & Otomasi

EN: Finding patterns in text and letting Python do boring work with files, ending with your own tool that tidies a folder.
ID: Menemukan pola di dalam teks dan membiarkan Python mengerjakan urusan file yang membosankan, sampai menjadi alat buatanmu sendiri untuk merapikan folder.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `automation_basics.py` | Lesson code: building blocks, repetition, groups, `findall`, `sub`, `fullmatch`, greedy or modest, `Path`, dry run, `argparse` | Kode pembelajaran: bahan-bahan pola, pengulangan, group, `findall`, `sub`, `fullmatch`, rakus atau secukupnya, `Path`, dry run, `argparse` |
| `automation_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `automation_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You only need Topics 01-12, so you can do this one early. The checker works in its own temporary folder and never touches your files.
ID: Kamu hanya butuh Topik 01-12, jadi topik ini bisa dikerjakan lebih awal. Checker bekerja di folder sementaranya sendiri dan tidak pernah menyentuh file-mu.

## How to Run / Cara Menjalankan

```bash
python automation_basics.py
python automation_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Your Own Tool / Alat Buatanmu

EN: When Exercise 10 passes, your file can tidy a real folder. The first command only shows the plan:
ID: Kalau Soal 10 sudah benar, file-mu bisa merapikan folder sungguhan. Perintah pertama hanya menampilkan rencananya:

```powershell
python automation_exercises_solved.py --tidy $HOME\Downloads
```

EN: Read the plan. Only this command really moves the files into subfolders such as `pdf` and `jpg`. Nothing is overwritten or deleted, but there is no undo button, so try it on a copy of a small folder first:
ID: Baca rencananya. Hanya perintah ini yang benar-benar memindahkan file ke subfolder seperti `pdf` dan `jpg`. Tidak ada yang ditimpa atau dihapus, tapi tidak ada tombol batal, jadi coba dulu di salinan sebuah folder kecil:

```powershell
python automation_exercises_solved.py --tidy $HOME\Desktop\copy --really
```

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Check what someone typed | Memeriksa ketikan seseorang | `fullmatch` |
| 2 | All dates in a message | Semua tanggal di sebuah pesan | `findall`, `\b` |
| 3 | One way to write a phone number | Satu cara menulis nomor HP | `sub`, `\D`, `^` |
| 4 | Cut a line into parts | Memotong baris menjadi bagian | groups, `None` |
| 5 | What happened last night? | Apa yang terjadi tadi malam? | counting log levels |
| 6 | Protect e-mail addresses | Melindungi alamat e-mail | `\1` in `sub` |
| 7 | Readable names for photos | Nama foto yang mudah dibaca | optional group |
| 8 | What is in this folder? | Apa isi folder ini? | `rglob`, `suffix` |
| 9 | Plan without accidents (challenge) | Rencana tanpa kecelakaan (tantangan) | names that are taken |
| 10 | Tidy your Downloads folder (challenge) | Merapikan folder Downloads (tantangan) | dry run, `rename` |

## Key Takeaways / Poin Penting

- Write patterns as `r"..."` and build them step by step.
  Tulis pola sebagai `r"..."` dan susun sedikit demi sedikit.
- `search` looks anywhere, `fullmatch` wants the whole text.
  `search` mencari di mana saja, `fullmatch` menuntut seluruh teks.
- A match can be `None`: check before `.group()`.
  Match bisa `None`: periksa sebelum `.group()`.
- First print the plan, then move files. Never overwrite.
  Tampilkan rencananya dulu, baru pindahkan file. Jangan pernah menimpa.
- For CSV, JSON and HTML use their own tools, not regex.
  Untuk CSV, JSON, dan HTML pakai alatnya sendiri, bukan regex.
