# Topic 88 — Git from the Inside / Topik 88 — Git dari Dalam

EN: You use git every day. Now build its heart: names from content, history, status, merge, conflicts, and .gitignore.
ID: Kamu memakai git setiap hari. Sekarang buat jantungnya: nama dari isi, riwayat, status, merge, konflik, dan .gitignore.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `inside_basics.py` | Lesson code: objects and hashes, trees, commits, branches, the index, ahead and behind, merge base, three-way merge, conflict markers, ignore rules | Kode pembelajaran: objek dan hash, tree, commit, branch, index, ahead dan behind, merge base, three-way merge, tanda konflik, aturan ignore |
| `inside_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `inside_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12, and Topic 37 (Git & Terminal), so that you know the commands from the outside. Nothing has to be installed. The right answers in the checker were made with the real git.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 37 (Git & Terminal), supaya kamu mengenal perintahnya dari luar. Tidak ada yang perlu diinstal. Jawaban benar di checker dibuat dengan git asli.

## How to Run / Cara Menjalankan

```bash
python inside_basics.py
python inside_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercises 3, 5, and 6 use your Exercise 2. Exercise 9 uses your Exercise 1.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 3, 5, dan 6 memakai Soal 2 buatanmu. Soal 9 memakai Soal 1 buatanmu.

## You Against Git / Kamu Melawan Git

```bash
python inside_exercises_solved.py --look
```

EN: Your functions calculate the name of this file and of this folder, the number of commits, and how far you are ahead of GitHub. Next to it you see what git says. It only reads, it changes nothing. It needs your Exercises 1, 2, 3, 5, and 9.
ID: Fungsi buatanmu menghitung nama file ini dan folder ini, jumlah commit, dan seberapa jauh kamu di depan GitHub. Di sebelahnya kamu melihat jawaban git. Ini hanya membaca, tidak mengubah apa pun. Ini butuh Soal 1, 2, 3, 5, dan 9 buatanmu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Where do these strange names come from? | Dari mana nama-nama aneh ini? | SHA-1, bytes |
| 2 | What does `git log` show? | Apa yang ditampilkan `git log`? | graph search |
| 3 | Why was my push rejected? | Kenapa push-ku ditolak? | fast-forward |
| 4 | The two letters of `git status --short` | Dua huruf di `git status --short` | HEAD, index, folder |
| 5 | "Your branch is ahead by 2 commits" | "Your branch is ahead by 2 commits" | sets |
| 6 | Where did we separate? | Di mana kita berpisah? | merge base |
| 7 | Who changed what? | Siapa mengubah apa? | three-way merge |
| 8 | The file .gitignore | File .gitignore | patterns |
| 9 | One name for a whole folder | Satu nama untuk seluruh folder | trees, recursion |
| 10 | Make your own CONFLICT | Buat CONFLICT-mu sendiri | merging lines |

## Key Takeaways / Poin Penting

- Git is a dictionary: name of a content -> content.
  Git adalah dictionary: nama sebuah isi -> isinya.
- A commit is a photo of the whole project, with a link to the commit before it.
  Commit adalah foto seluruh proyek, dengan tautan ke commit sebelumnya.
- A branch is only a name for one commit.
  Branch hanyalah nama untuk satu commit.
- Rejected means: there is something on GitHub that you don't have.
  Rejected berarti: ada sesuatu di GitHub yang belum kamu punya.
- A merge needs three versions, not two.
  Merge butuh tiga versi, bukan dua.
