# Topic 29 — Web App & API / Topik 29 — Web App & API

EN: Putting a model on a web page: requests, responses, HTML, JSON, and a small server, with plain Python.
ID: Menampilkan model di halaman web: request, response, HTML, JSON, dan server kecil, dengan Python biasa.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `web_basics.py` | Lesson code: request and response, URL parts, HTML, `html.escape`, JSON, status codes, checking input, `http.server`, `urlopen`, a model as plain numbers | Kode pembelajaran: request dan response, bagian URL, HTML, `html.escape`, JSON, kode status, memeriksa input, `http.server`, `urlopen`, model sebagai angka biasa |
| `web_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `web_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Only plain Python, and no internet: the server runs on your own PC (`localhost`), and other people can't reach it. You don't need HTML or JavaScript knowledge. The small JavaScript part is given.
ID: Hanya Python biasa, dan tanpa internet: server-nya jalan di PC-mu sendiri (`localhost`), dan orang lain tidak bisa membukanya. Kamu tidak perlu bisa HTML atau JavaScript. Bagian kecil JavaScript-nya sudah jadi.

## How to Run / Cara Menjalankan

```bash
python web_basics.py
python web_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Your Website / Website-mu

```bash
python web_exercises_solved.py --serve
```

EN: When Exercise 9 passes, open <http://localhost:8000> in your browser, fill in the form, and click the button. Then try `/students`, `/api/students?program=Informatics`, and a path that doesn't exist. Press `Ctrl + C` in the terminal to stop. After changing your code, start the server again.
ID: Kalau Soal 9 sudah benar, buka <http://localhost:8000> di browser, isi form-nya, lalu klik tombolnya. Coba juga `/students`, `/api/students?program=Informatics`, dan path yang tidak ada. Tekan `Ctrl + C` di terminal untuk berhenti. Setelah mengubah kode, nyalakan ulang server-nya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Cut a URL into parts | Memotong URL | `urlsplit`, `parse_qs` |
| 2 | An answer for programs | Jawaban untuk program | JSON, status |
| 3 | An answer for people | Jawaban untuk manusia | HTML, `html.escape` |
| 4 | A list of dicts as a table | List dict sebagai tabel | `join`, escaping |
| 5 | Read what the client sent | Membaca kiriman client | `json.loads`, `ValueError` |
| 6 | Check everything, report everything | Periksa semua, laporkan semua | validation |
| 7 | Your model without scikit-learn | Modelmu tanpa scikit-learn | sigmoid, weights |
| 8 | Who answers this request? | Siapa yang menjawab request ini? | routes, 404, 405 |
| 9 | The whole website (challenge) | Seluruh website (tantangan) | combining functions |
| 10 | A client for any JSON API (challenge) | Client untuk API JSON apa pun (tantangan) | `urlopen`, `HTTPError` |

## Key Takeaways / Poin Penting

- A website is a function: request in, response out.
  Website adalah fungsi: request masuk, response keluar.
- Escape every value that you put into HTML.
  Escape setiap nilai yang kamu taruh di HTML.
- Never trust what a client sends. Check it on the server, even if the form checks it too.
  Jangan percaya kiriman client. Periksa di server, walaupun form-nya juga memeriksa.
- The status code tells programs what happened: 2xx fine, 4xx the client's mistake, 5xx yours.
  Kode status memberi tahu program apa yang terjadi: 2xx beres, 4xx kesalahan client, 5xx kesalahanmu.
- A trained linear model is only a handful of numbers. It can run anywhere, even in a browser.
  Model linear yang sudah dilatih hanyalah beberapa angka. Ia bisa jalan di mana saja, bahkan di browser.
