# JavaScript 06 — TypeScript: Mistakes Found Before You Run / TypeScript: Kesalahan Ketahuan Sebelum Dijalankan

EN: JavaScript plus types. VS Code draws a red line under a wrong key, a forgotten `null`, or a typo, before you run anything.
ID: JavaScript ditambah tipe. VS Code memberi garis merah di bawah key yang salah, `null` yang terlupa, atau salah ketik,
sebelum kamu menjalankan apa pun.

## Before You Start / Sebelum Mulai

EN: Finish JavaScript 01-03 first (05 helps). You need Node.js 24 or newer (`node --version`) and VS Code. Nothing else to
install: Node runs `.ts` files, and the checker borrows the TypeScript that comes with VS Code.
ID: Selesaikan dulu JavaScript 01-03 (05 membantu). Kamu butuh Node.js 24 ke atas (`node --version`) dan VS Code. Tidak ada
lagi yang perlu diinstal: Node menjalankan file `.ts`, dan checker meminjam TypeScript yang ada di dalam VS Code.

## How to Run / Cara Menjalankan

```powershell
node typescript_basics.ts
```
```powershell
Copy-Item typescript_exercises_unsolved.ts typescript_exercises_solved.ts
```
```powershell
node typescript_exercises_solved.ts
```

EN: Copy the file only once, then write in your copy. Work in VS Code: the red lines are half of the lesson. All of them in one
list: `Ctrl + Shift + M`. Stuck for 15 minutes? Open `HINTS.md`.
ID: Salin file-nya sekali saja, lalu kerjakan di salinannya. Kerjakan di VS Code: garis merahnya adalah separuh dari
pelajaran ini. Semuanya dalam satu daftar: `Ctrl + Shift + M`. Buntu 15 menit? Buka `HINTS.md`.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The shape of a student | Bentuk seorang mahasiswa | `type`, optional keys |
| 2 | Passed? | Lulus? | parameter and result types |
| 3 | The average, or nothing | Rata-rata, atau tidak ada | `number \| null` |
| 4 | Only three words | Hanya tiga kata | union of texts |
| 5 | Three kinds of values | Tiga jenis nilai | narrowing with `typeof` |
| 6 | The answer of your API | Jawaban API-mu | two shapes, told apart by `ok` |
| 7 | A function as a parameter | Fungsi sebagai parameter | function types |
| 8 | The first one, of any type | Yang pertama, tipe apa pun | generics |
| 9 | Count anything (challenge) | Menghitung apa saja (tantangan) | generics, `Record` |
| 10 | Don't trust the server (challenge) | Jangan percaya server (tantangan) | `unknown` |

## Next: Your Own Page in TypeScript / Berikutnya: Halamanmu dalam TypeScript

EN: Copy your `app_solved.js` from topic 05 to a new file `app.ts` in this folder and add types until all red lines are gone.
Which mistakes would TypeScript have found for you? (A browser can't run `.ts` files. Real projects translate them to `.js` with a
tool like Vite. That comes with your first own project.)
ID: Salin `app_solved.js`-mu dari topik 05 ke file baru `app.ts` di folder ini, lalu tambahkan tipe sampai semua garis merah
hilang. Kesalahan mana yang akan ditemukan TypeScript untukmu? (Browser tidak bisa menjalankan file `.ts`. Proyek sungguhan
menerjemahkannya ke `.js` dengan alat seperti Vite. Itu datang bersama proyek pertamamu sendiri.)

## Key Takeaways / Poin Penting

- Write types for parameters and results, let TypeScript guess the rest.
  Tulis tipe untuk parameter dan hasil, biarkan TypeScript menebak sisanya.
- `any` and `as` don't fix a mistake, they hide it. / `any` dan `as` tidak memperbaiki kesalahan, hanya menyembunyikannya.
- Types disappear when the program runs. Data from a server must still be checked.
  Tipe hilang saat program dijalankan. Data dari server tetap harus diperiksa.
