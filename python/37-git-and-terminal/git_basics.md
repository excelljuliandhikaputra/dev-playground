# Git & Terminal in Ten Short Parts / Git & Terminal dalam Sepuluh Bagian Pendek

EN: Read one part, then do the mission next to it. In VS Code press `Ctrl + Shift + V` to read this page nicely.
ID: Baca satu bagian, lalu kerjakan misi yang disebut di sampingnya. Di VS Code, tekan `Ctrl + Shift + V` supaya halaman ini nyaman dibaca.

## 1. Where am I? / Aku ada di mana? (mission 1 / misi 1)

EN: A terminal always stands in one folder. The prompt shows which one: `PS C:\Users\...\python>`. Every command works from there, so "file not found" often only means "wrong folder".
ID: Terminal selalu berada di satu folder. Prompt menunjukkan yang mana: `PS C:\Users\...\python>`. Setiap perintah bekerja dari sana, jadi "file tidak ditemukan" sering kali hanya berarti "salah folder".

| PowerShell | EN | ID |
|---|---|---|
| `pwd` | where am I? | aku di mana? |
| `ls` | what is in this folder? | apa isi folder ini? |
| `cd python` | go into a folder | masuk ke folder |
| `cd ..` | go one folder up | naik satu folder |
| `cd $HOME\GitHub` | go to a full path, on every computer the right user name | ke alamat lengkap, nama user-nya selalu benar di setiap komputer |
| `mkdir notes` | make a folder | buat folder |
| `Copy-Item a.txt notes\b.txt` | copy | salin |
| `Rename-Item a.txt b.txt` | rename | ganti nama |
| `code a.txt` | open in VS Code | buka di VS Code |

EN: Type the first letters and press `Tab`: the terminal completes the name. `↑` brings back the last command. `Ctrl + C` stops a running program.
ID: Ketik huruf-huruf pertama lalu tekan `Tab`: terminal melengkapi namanya. `↑` memunculkan perintah terakhir. `Ctrl + C` menghentikan program yang sedang berjalan.

## 2. The four places of a change / Empat tempat sebuah perubahan (mission 2 / misi 2)

```text
your file  --git add-->  staging area  --git commit-->  your commits  --git push-->  GitHub
           (you saved)   (the next photo)               (the album)                 (the album online)
```

EN: Saving in VS Code changes only your file. `git add` puts it in the next photo, `git commit` takes the photo, `git push` sends the album to GitHub. `git pull` is the way back.
ID: Menyimpan di VS Code hanya mengubah file-mu. `git add` memasukkannya ke foto berikutnya, `git commit` mengambil fotonya, `git push` mengirim albumnya ke GitHub. `git pull` adalah jalan sebaliknya.

## 3. Read git status / Membaca git status (mission 3 / misi 3)

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:                 <- green: will be in the next commit / hijau: masuk commit berikutnya
        new file:   exercise.py

Untracked files:                         <- red: git leaves it alone / merah: dibiarkan git
        .vscode/
        try_out.py
```

EN: Run `git status` before AND after every `git add`. Name your files: `git add exercise.py`. `git add .` takes everything, also what you don't want online.
ID: Jalankan `git status` sebelum DAN sesudah setiap `git add`. Sebut nama file-nya: `git add exercise.py`. `git add .` mengambil semuanya, juga yang tidak kamu inginkan ada di internet.

## 4. Taken by mistake / Tidak sengaja ikut (mission 4 / misi 4)

EN: `git restore --staged FILE` takes a file out of the staging area. Your file itself doesn't change. A password that was in a pushed commit is not secret anymore, not even after you delete it: change the password.
ID: `git restore --staged FILE` mengeluarkan file dari staging area. File-nya sendiri tidak berubah. Password yang pernah masuk commit yang sudah di-push bukan rahasia lagi, walaupun sudah kamu hapus: ganti password-nya.

## 5. Back to the last commit / Kembali ke commit terakhir (mission 5 / misi 5)

EN: `git restore FILE` (without `--staged`) throws away your changes in that file. Careful: git can't bring those changes back, because they were never in a commit. Look first with `git diff FILE`.
ID: `git restore FILE` (tanpa `--staged`) membuang perubahanmu di file itu. Hati-hati: git tidak bisa mengembalikan perubahan itu, karena belum pernah masuk commit. Lihat dulu dengan `git diff FILE`.

## 6. Two computers / Dua komputer (mission 6 / misi 6)

EN: Start with `git pull`, end with `git push`. `git status` does NOT ask GitHub: "up to date" only means "the same as the last time I asked". `git fetch` asks, `git pull` asks and brings the work.
ID: Mulai dengan `git pull`, akhiri dengan `git push`. `git status` TIDAK bertanya ke GitHub: "up to date" hanya berarti "sama dengan terakhir kali aku bertanya". `git fetch` bertanya, `git pull` bertanya dan mengambil pekerjaannya.

## 7. rejected (mission 7 / misi 7)

```text
 ! [rejected]        main -> main (fetch first)
```

EN: GitHub has a commit that you don't have. Get it, put your commit on top, and push again:
ID: GitHub punya commit yang belum kamu punya. Ambil, letakkan commit-mu di atasnya, lalu push lagi:

```powershell
git pull --rebase
```
```powershell
git push
```

EN: Never use `git push --force` here: it throws away the work of the other computer.
ID: Jangan pernah pakai `git push --force` di sini: perintah itu membuang pekerjaan dari komputer lain.

## 8. would be overwritten (mission 8 / misi 8)

```text
error: Your local changes to the following files would be overwritten by merge:
        scores.txt
Please commit your changes or stash them before you merge.
```

EN: Git protects you: `scores.txt` has changes without a commit, and the pull would write over them. Nothing happened yet. Commit your changes first, then `git pull --rebase`.
ID: Git melindungimu: `scores.txt` punya perubahan yang belum di-commit, dan pull akan menimpanya. Belum ada yang terjadi. Commit dulu perubahanmu, lalu `git pull --rebase`.

## 9. CONFLICT (mission 9 / misi 9)

```text
title: Grade Manager
<<<<<<< HEAD
status: 15 of 21 checks
=======
status: 18 of 21 checks
>>>>>>> beb29fe (PC: update status)
author: me
```

EN: Two computers changed the same line, and only you know which one is right. Between `<<<<<<<` and `=======` is one version, between `=======` and `>>>>>>>` the other.
ID: Dua komputer mengubah baris yang sama, dan hanya kamu yang tahu mana yang benar. Di antara `<<<<<<<` dan `=======` ada satu versi, di antara `=======` dan `>>>>>>>` versi lainnya.

1. EN: Edit the file: keep what is right and delete the three marker lines. Save. / ID: Ubah file-nya: pertahankan yang benar dan hapus ketiga baris penandanya. Simpan.
2. `git add FILE`
3. `git rebase --continue`
4. EN: An editor may open for the message of the commit. In VS Code: save and close that tab. In a black window with `~` signs (Vim): type `:wq` and Enter. / ID: Sebuah editor bisa terbuka untuk pesan commit. Di VS Code: simpan lalu tutup tab itu. Di jendela hitam dengan tanda `~` (Vim): ketik `:wq` lalu Enter.
5. `git push`

EN: Lost? `git rebase --abort` brings you back to the moment before the pull.
ID: Bingung? `git rebase --abort` mengembalikanmu ke saat sebelum pull.

## 10. Undo / Membatalkan (mission 10 / misi 10)

| EN | ID | Command / Perintah |
|---|---|---|
| wrong change, no commit yet | perubahan salah, belum di-commit | `git restore FILE` |
| staged by mistake | tidak sengaja masuk staging | `git restore --staged FILE` |
| typo in the last message, not pushed yet | salah ketik di pesan terakhir, belum di-push | `git commit --amend -m "..."` |
| a commit that is already on GitHub | commit yang sudah ada di GitHub | `git revert HEAD`, then / lalu `git push` |

EN: `git revert` makes a NEW commit that does the opposite. The history stays, so the other computer has no problem. `git log --oneline -5` shows your last commits.
ID: `git revert` membuat commit BARU yang melakukan kebalikannya. Riwayatnya tetap ada, jadi komputer lain tidak bermasalah. `git log --oneline -5` menampilkan commit-commit terakhirmu.
