# Topic 85 — Programs That Make Art / Topik 85 — Program yang Membuat Karya

EN: Rules plus luck: stars, rhythms, plants, stories, mountains, and mazes, and all of it on one web page.
ID: Aturan ditambah keberuntungan: bintang, ritme, tanaman, cerita, pegunungan, dan labirin, semuanya di satu halaman web.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `art_basics.py` | Lesson code: seeds, circles, even spacing, mirrors, L-systems, turtle graphics, SVG, Markov chains, text grammars, noise, mazes | Kode pembelajaran: seed, lingkaran, jarak rata, cermin, L-system, turtle graphics, SVG, Markov chain, teks bercelah, noise, labirin |
| `art_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `art_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 10. Topic 39 (regular expressions) helps with Exercise 8, and Topic 24 (algorithms) with the maze. Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 10. Topik 39 (regular expression) membantu untuk Soal 8, dan Topik 24 (algoritma) untuk labirin. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python art_basics.py
python art_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Your Gallery / Galerimu

```bash
python art_exercises_solved.py --draw 7
```

EN: This makes `output_art.html`. Open it in your browser. Every number gives another plant, star, maze, and landscape, and the same number always gives the same ones. Change the rules in `make_art` and the lists in `STORY` to make it yours.
ID: Ini membuat `output_art.html`. Buka di browser. Setiap angka memberi tanaman, bintang, labirin, dan pemandangan yang lain, dan angka yang sama selalu memberi yang sama. Ubah aturan di `make_art` dan list di `STORY` supaya jadi karyamu sendiri.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A star without lifting the pen | Bintang tanpa mengangkat pena | modulo |
| 2 | A rhythm from a division | Ritme dari sebuah pembagian | even spacing, ceil |
| 3 | Two mirrors | Dua cermin | slicing |
| 4 | How a plant grows | Bagaimana tanaman tumbuh | L-system |
| 5 | The turtle with a pen | Kura-kura dengan pena | cos and sin, stack |
| 6 | Onto the page | Ke halaman | scaling, SVG coordinates |
| 7 | What comes next? | Apa yang muncul berikutnya? | Markov chain |
| 8 | A new story every time | Cerita baru setiap kali | text grammar |
| 9 | Nature isn't smooth | Alam tidak halus | noise |
| 10 | Get lost | Tersesatlah | maze, depth-first search |

## Key Takeaways / Poin Penting

- The same seed gives the same world.
  Seed yang sama memberi dunia yang sama.
- In an L-system, all signs change at the same time.
  Di L-system, semua tanda berubah pada saat yang sama.
- A turtle only needs a place, a direction, and a memory.
  Kura-kura hanya butuh tempat, arah, dan ingatan.
- One scale for both directions keeps the proportions.
  Satu skala untuk kedua arah menjaga proporsinya.
- Large shapes plus small details look natural.
  Bentuk besar ditambah detail kecil terlihat alami.
