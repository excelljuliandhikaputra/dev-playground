# Hints: Topic 37 / Petunjuk: Topik 37

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Bagian `git_basics.md` dengan nomor yang sama menjelaskan setiap misi. Sebelum mengetik perintah apa pun, jalankan `git status`: pesannya hampir selalu menyebut perintah berikutnya. Kalau folder latihannya jadi kacau, mulai misinya lagi: kamu mendapat folder baru.

## 1. Mengenal terminal

<details><summary>Petunjuk 1: cara berpikir</summary>

Jalankan `ls` dulu: apa saja yang ada di sini? Lalu tiga perintah, satu untuk setiap tugas.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
mkdir ___
Copy-Item todo.txt ___
Rename-Item fotto.txt ___
```

</details>

## 2. Commit pertamamu

<details><summary>Petunjuk 1: cara berpikir</summary>

Ingat gambar empat tempat: simpan file-nya, masukkan ke staging, lalu buat commit. `git status` di antara setiap langkah.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
# ubah about.txt di VS Code, lalu simpan
git add ___
git commit -m "___"
```

</details>

## 3. Hanya file yang benar

<details><summary>Petunjuk 1: cara berpikir</summary>

Jangan pakai `git add .`. Sebut satu nama file, lalu lihat dengan `git status` mana yang hijau dan mana yang merah.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git add ___
git commit -m "Add exercise"
git ___
```

</details>

## 4. Aduh, git add .

<details><summary>Petunjuk 1: cara berpikir</summary>

`git status` sendiri menyebutkan perintahnya: `use "git restore --staged <file>..." to unstage`.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git restore ___ passwords.txt
git commit -m "Improve report"
```

</details>

## 5. File-ku rusak

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat dulu kerusakannya dengan `git diff bill.py`. Perintahnya sama seperti di misi 4, tapi tanpa `--staged`, dan hanya untuk satu file.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git restore ___
```

</details>

## 6. Pekerjaan dari laptop

<details><summary>Petunjuk 1: cara berpikir</summary>

`git status` bilang "up to date", tapi ia tidak bertanya ke GitHub. Perintah mana yang bertanya dan mengambil?

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git ___
```

</details>

## 7. rejected

<details><summary>Petunjuk 1: cara berpikir</summary>

Coba `git push` dan baca pesannya: GitHub punya commit yang belum kamu punya. Ambil dulu, lalu push lagi. Tanpa `--force`.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git pull ___
git ___
```

</details>

## 8. would be overwritten

<details><summary>Petunjuk 1: cara berpikir</summary>

Coba `git pull` dan baca pesannya. Git minta kamu menyimpan perubahanmu dulu. Setelah itu, perubahan dari laptop dan perubahanmu bisa digabung.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git add scores.txt plan.txt
git commit -m "___"
git pull ___
git push
```

</details>

## 9. CONFLICT

<details><summary>Petunjuk 1: cara berpikir</summary>

Jangan panik: buka file-nya dan baca kedua versinya. Tujuannya sebuah file biasa berisi tiga baris, tanpa `<<<<<<<`, `=======`, dan `>>>>>>>`.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git pull --rebase
# ubah project.txt: tiga baris, status dari pc, tanpa baris penanda. Simpan.
git add ___
git rebase ___
git push
```

</details>

## 10. Versi yang rusak sudah online

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat riwayatnya dengan `git log --oneline`. Commit yang salah adalah yang terakhir, namanya `HEAD`. Kamu butuh commit baru yang melakukan kebalikannya.

</details>

<details><summary>Petunjuk 2: perintahnya</summary>

```powershell
git ___ HEAD
git push
```

</details>
