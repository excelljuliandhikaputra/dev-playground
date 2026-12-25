# Topic 40 — Project: Task App / Topik 40 — Proyek: Aplikasi Tugas

EN: A complete web app for your homework: a page in the browser, your own API, and a database that remembers everything.
ID: Aplikasi web lengkap untuk tugas kuliahmu: halaman di browser, API buatanmu sendiri, dan database yang mengingat semuanya.

## Goal / Tujuan

EN: The page is finished, but it can do nothing without you. You write the database functions, the checks, and the API behind it. At the end you have an app that you can really use every day.
ID: Halamannya sudah jadi, tapi tidak bisa apa-apa tanpa kamu. Kamu menulis fungsi database, pemeriksaan data, dan API di belakangnya. Di akhir, kamu punya aplikasi yang benar-benar bisa kamu pakai setiap hari.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `api_basics.py` | Short lesson: three layers, REST, `IF NOT EXISTS`, optional filters, changing only some columns, counting with conditions, real dates. **Read this first** | Materi pendek: tiga lapisan, REST, `IF NOT EXISTS`, filter opsional, mengubah sebagian kolom, menghitung dengan syarat, tanggal yang nyata. **Baca ini dulu** |
| `task_app_unsolved.py` | Starter skeleton with 12 functions, a finished server and a checker (`--check`) | Kerangka awal berisi 12 fungsi, server yang sudah jadi, dan checker (`--check`) |
| `task_app_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `index.html` | The finished page: form, task list and course table | Halaman yang sudah jadi: form, daftar tugas, dan tabel mata kuliah |
| `tasks.db` | Your tasks. Created at the first start, ignored by git, so it stays on this computer | Tugas-tugasmu. Dibuat saat pertama dijalankan, diabaikan git, jadi hanya ada di komputer ini |
| `HINTS.md` | Graded hints, to open only when stuck | Petunjuk bertingkat, dibuka hanya kalau buntu |

## How to Run / Cara Menjalankan

```bash
python api_basics.py
python task_app_unsolved.py --check
python task_app_unsolved.py
```

EN: The last command starts the app at http://localhost:8000. `Ctrl + C` stops it. Start it again after every change in your code. You need Topic 13 (SQL) and Topic 29 (web app); Topic 34 helps.
ID: Perintah terakhir menjalankan aplikasinya di http://localhost:8000. `Ctrl + C` menghentikannya. Jalankan ulang setelah setiap perubahan kode. Kamu butuh Topik 13 (SQL) dan Topik 29 (web app); Topik 34 membantu.

## Build Order / Urutan Pengerjaan

| Step | What to do (EN) | Yang dikerjakan (ID) | Done when / Selesai kalau |
|:-:|---|---|---|
| 1 | Run and read `api_basics.py` | Jalankan dan baca `api_basics.py` | you can say what 201, 204, 400, 404 and 405 mean / kamu bisa menyebut arti 201, 204, 400, 404, dan 405 |
| 2 | Part 1: the tables, adding and finding | Part 1: tabel, menambah, dan mencari | `[PASS] 1-5` |
| 3 | Part 1: changing, deleting, summary | Part 1: mengubah, menghapus, ringkasan | `[PASS] 6-8` |
| 4 | Part 2: check what comes in (10 before 9) | Part 2: periksa data yang masuk (10 sebelum 9) | `[PASS] 9-10` |
| 5 | Part 3: the API | Part 3: API-nya | `Score: 12 / 12` |
| 6 | Start the app and enter your real homework | Jalankan aplikasinya dan masukkan tugas aslimu | a task is still there after `Ctrl + C` and a new start / tugasnya masih ada setelah `Ctrl + C` dan dijalankan ulang |

EN: Run `--check` after EVERY function, not only at the end.
ID: Jalankan `--check` setelah SETIAP fungsi, jangan hanya di akhir.

## The API / API-nya

| Request | Status | Answer / Jawaban |
|---|:-:|---|
| `GET /api/tasks?done=0&course=Calculus` | 200 | list of tasks, both filters optional / list tugas, kedua filter opsional |
| `POST /api/tasks` | 201 | the new task / tugas baru |
| `PATCH /api/tasks/3` | 200 | the changed task / tugas yang diubah |
| `DELETE /api/tasks/3` | 204 | empty / kosong |
| `GET /api/courses` | 200 | open, late and done per course / terbuka, terlambat, dan selesai per matkul |

## Self-Check / Cek Sendiri

- [ ] `--check` gives 12 / 12.
  `--check` memberi 12 / 12.
- [ ] A task called `<b>test</b>` appears exactly like that, not in bold.
  Tugas bernama `<b>test</b>` tampil persis seperti itu, tidak tebal.
- [ ] I can explain why the API checks the date, although the form has a date field.
  Aku bisa menjelaskan kenapa API memeriksa tanggal, padahal form-nya punya kolom tanggal.
- [ ] In the browser, F12 > Network shows me the requests of the page, and I can explain each one.
  Di browser, F12 > Network menampilkan request halamannya, dan aku bisa menjelaskan setiap request.
- [ ] I can say what would happen without `with conn:`.
  Aku bisa menyebut apa yang terjadi tanpa `with conn:`.

## Stretch Goals / Tantangan Tambahan

- [ ] Add a filter by course to the page. The API can do it already.
  Tambahkan filter mata kuliah di halamannya. API-nya sudah bisa.
- [ ] Give tasks a priority (1-3). Which three layers have to change? An existing `tasks.db` needs `ALTER TABLE tasks ADD COLUMN ...`.
  Beri tugas sebuah prioritas (1-3). Tiga lapisan mana yang harus berubah? `tasks.db` yang sudah ada butuh `ALTER TABLE tasks ADD COLUMN ...`.
- [ ] Write `remind.py`: it reads the API with `urlopen` and prints everything that is due in the next three days.
  Tulis `remind.py`: membaca API dengan `urlopen` dan mencetak semua yang jatuh tempo dalam tiga hari.
- [ ] Write the page again yourself after JavaScript 04 and 05, with your own design.
  Tulis ulang halamannya sendiri setelah JavaScript 04 dan 05, dengan desainmu sendiri.

## Key Takeaways / Poin Penting

- The page shows, the API decides, the database remembers.
  Halaman menampilkan, API memutuskan, database mengingat.
- Values go through `?`. Column names come only from your own list.
  Nilai lewat `?`. Nama kolom hanya dari daftar buatanmu sendiri.
- The status code is part of the answer.
  Status code adalah bagian dari jawaban.
- Without a login, an app belongs only on your own computer.
  Tanpa login, aplikasi hanya cocok untuk komputermu sendiri.
