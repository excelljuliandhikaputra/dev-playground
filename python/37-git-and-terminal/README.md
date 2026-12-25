# Topic 37 — Git & Terminal / Topik 37 — Git & Terminal

EN: Ten missions with real git commands in a safe practice folder: from the first commit to `rejected`, `CONFLICT`, and undoing a pushed commit.
ID: Sepuluh misi dengan perintah git sungguhan di folder latihan yang aman: dari commit pertama sampai `rejected`, `CONFLICT`, dan membatalkan commit yang sudah di-push.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `git_basics.md` | Lesson in ten short parts, one for every mission | Materi dalam sepuluh bagian pendek, satu untuk setiap misi |
| `git_practice.py` | Builds the missions and checks them | Membuat misinya dan memeriksanya |
| `HINTS.md` | Graded hints per mission, to open only when stuck | Petunjuk bertingkat per misi, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need no other topic, only git. The missions are built in a new folder `git-practice` next to `dev-playground`. "GitHub" is only a folder there: nothing goes online, and your real repositories don't change. When you have finished everything, you can delete `git-practice` yourself.
ID: Kamu tidak butuh topik lain, hanya git. Misinya dibuat di folder baru `git-practice` di sebelah `dev-playground`. "GitHub" di sana hanya sebuah folder: tidak ada yang masuk internet, dan repo aslimu tidak berubah. Kalau semuanya sudah selesai, folder `git-practice` boleh kamu hapus sendiri.

## How to Run / Cara Menjalankan

```powershell
python git_practice.py 1
```

EN: This starts mission 1 and prints two lines: a `cd` command to the practice folder, and the command to check your work. Copy them. If you made a mess, start the mission again: you get a fresh folder. Without a number, the program shows your progress.
ID: Perintah ini memulai misi 1 dan mencetak dua baris: perintah `cd` ke folder latihan, dan perintah untuk memeriksa pekerjaanmu. Salin keduanya. Kalau foldernya jadi kacau, mulai misinya lagi: kamu mendapat folder baru. Tanpa angka, programnya menampilkan kemajuanmu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Find your way in the terminal | Mengenal terminal | `ls`, `mkdir`, `Copy-Item`, `Rename-Item` |
| 2 | Your first commit | Commit pertamamu | `git add`, `git commit` |
| 3 | Only the right file | Hanya file yang benar | `git status`, `git push` |
| 4 | Oops, `git add .` | Aduh, `git add .` | `git restore --staged` |
| 5 | I broke my file | File-ku rusak | `git restore` |
| 6 | Work from the laptop | Pekerjaan dari laptop | `git pull` |
| 7 | `rejected` | `rejected` | `git pull --rebase` |
| 8 | `would be overwritten` | `would be overwritten` | commit before you pull |
| 9 | `CONFLICT` | `CONFLICT` | `git rebase --continue` |
| 10 | The broken version is online | Versi yang rusak sudah online | `git revert` |

## Key Takeaways / Poin Penting

- `git status` before and after every step. It usually names the next command.
  `git status` sebelum dan sesudah setiap langkah. Biasanya ia menyebut perintah berikutnya.
- Pull when you start, push when you stop.
  Pull saat mulai, push saat berhenti.
- Add files by name, not with `git add .`.
  Tambahkan file dengan namanya, bukan dengan `git add .`.
- What is in a commit is almost never lost. What isn't in a commit can be gone with one command.
  Yang sudah masuk commit hampir tidak pernah hilang. Yang belum masuk commit bisa hilang dengan satu perintah.
- Never `--force` when something is rejected.
  Jangan pernah `--force` kalau ada yang ditolak.
