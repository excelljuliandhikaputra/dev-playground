# JavaScript 04 — The Page: Elements, Events and Forms / Halaman Web: Elemen, Event, dan Form

EN: Change a web page while someone uses it: lists, messages, buttons, forms, and "Loading..." that always ends.
ID: Mengubah halaman web selama dipakai orang: daftar, pesan, tombol, form, dan "Loading..." yang pasti berakhir.

## Before You Start / Sebelum Mulai

EN: Finish JavaScript 01-03 first. This topic runs in the browser, not in the terminal. You should recognize basic HTML
(Python 29 shows it).
ID: Selesaikan dulu JavaScript 01-03. Topik ini jalan di browser, bukan di terminal. Kamu perlu mengenali HTML dasar
(ada di Python 29).

## How to Run / Cara Menjalankan

1. Copy the exercises, only once / Salin latihannya, sekali saja:

   ```powershell
   Copy-Item page_exercises_unsolved.js page_exercises_solved.js
   ```

2. Start the small server in the folder `javascript`, and leave this terminal open / Jalankan server kecilnya di folder
   `javascript`, dan biarkan terminal ini terbuka:

   ```powershell
   cd $HOME\GitHub\dev-playground\javascript
   ```
   ```powershell
   node serve.js
   ```

3. Open the addresses that it prints. First `lesson.html`, together with `lesson.js` in VS Code, then `exercises.html`.
   Buka alamat yang dicetaknya. Pertama `lesson.html`, bersama `lesson.js` di VS Code, lalu `exercises.html`.

4. After every change: save, then `F5` in the browser. `F12` opens the console with `console.log` and all errors.
   Setiap ada perubahan: simpan, lalu `F5` di browser. `F12` membuka console berisi `console.log` dan semua error.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Safe text | Teks yang aman | `textContent`, XSS |
| 2 | Fill a list | Isi daftar | `createElement`, `replaceChildren` |
| 3 | A message | Pesan | `classList.toggle`, `hidden` |
| 4 | A counter | Penghitung | `addEventListener` |
| 5 | A card | Kartu | nested elements, `append` |
| 6 | The form | Form | `submit`, `preventDefault`, `FormData` |
| 7 | Filter while typing | Menyaring sambil mengetik | the `input` event |
| 8 | Remove buttons | Tombol hapus | one listener, `closest` |
| 9 | Loading, done, error (challenge) | Memuat, selesai, error (tantangan) | `async` listener, `finally` |
| 10 | Data first, page second (challenge) | Data dulu, halaman kemudian (tantangan) | state and `draw()` |

## Something Doesn't Work? / Ada yang Tidak Jalan?

| You see / Yang terlihat | Cause / Penyebab |
|---|---|
| The page is empty, `CORS` or `file://` in the console | You opened the file by double click. Use `node serve.js`. / Kamu membuka file-nya dengan klik dua kali. |
| `Port 8002 is already used` | `serve.js` is still running in another terminal. / `serve.js` masih jalan di terminal lain. |
| `Cannot read properties of null` | A selector found nothing. / Selector tidak menemukan apa pun. |
| The page flashes and your text is gone / Halaman berkedip dan teksmu hilang | `event.preventDefault()` is missing. / `event.preventDefault()` belum ada. |
| Your change isn't there / Perubahanmu tidak muncul | Save the file, then `F5`. Is the page using `page_exercises_solved.js`? It says so at the top. / Simpan file-nya, lalu `F5`. Lihat nama file di bagian atas halaman. |

## Key Takeaways / Poin Penting

- `textContent` for everything that a person or a server wrote. Never `innerHTML`.
  `textContent` untuk semua yang ditulis orang atau server. Jangan pernah `innerHTML`.
- Change the data, then draw the page from the data. / Ubah datanya, lalu gambar halaman dari data itu.
- Every request has three states: loading, done, error. Show all three.
  Setiap permintaan punya tiga keadaan: memuat, selesai, error. Tampilkan ketiganya.
- Use real `<button>`, `<label>` and `<form>`: then the keyboard and screen readers work too.
  Pakai `<button>`, `<label>`, dan `<form>` yang asli: jadi keyboard dan pembaca layar juga berfungsi.
