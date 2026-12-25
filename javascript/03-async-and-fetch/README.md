# JavaScript 03 — Waiting for Data: async and fetch / Menunggu Data: async dan fetch

EN: Ask a server for data, send data to it, and handle everything that can go wrong: 404, a slow server, no server at all.
ID: Meminta data dari server, mengirim data, dan menangani semua yang bisa salah: 404, server lambat, atau server yang mati.

## Before You Start / Sebelum Mulai

EN: Finish JavaScript 01 and 02 first. Python 29 (Web App) helps: it is the other side of the same conversation.
ID: Selesaikan dulu JavaScript 01 dan 02. Python 29 (Web App) membantu: itu sisi lain dari percakapan yang sama.

## How to Run / Cara Menjalankan

```powershell
node async_basics.js
```
```powershell
Copy-Item async_exercises_unsolved.js async_exercises_solved.js
```
```powershell
node async_exercises_solved.js
```

EN: Copy the file only once, then write in your copy. The lesson and the checker start their own small server
(`test_server.js`), so you need no internet. To look at the server in your browser: `node test_server.js`.
ID: Salin file-nya sekali saja, lalu kerjakan di salinannya. Materi dan checker menjalankan server kecilnya sendiri
(`test_server.js`), jadi kamu tidak butuh internet. Untuk melihat servernya di browser: `node test_server.js`.

## What Can Go Wrong / Apa yang Bisa Salah

| Situation / Situasi | What fetch does / Yang dilakukan fetch | What you do / Yang kamu lakukan |
|---|---|---|
| 200 | gives a response, `ok` is true | `await response.json()` |
| 404, 400, 500 | gives a response, `ok` is false. No error! | check `response.ok` |
| server off, no network / server mati | throws a `TypeError` | `try` / `catch` |
| too slow, with `AbortSignal.timeout(ms)` / terlalu lama | throws a `TimeoutError` | `try` / `catch`, `error.name` |

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Wait | Tunggu | `new Promise`, `setTimeout` |
| 2 | Get data, or say what is wrong | Ambil data, atau katakan apa yang salah | `fetch`, `response.ok` |
| 3 | An address with filters | Alamat dengan filter | `URLSearchParams` |
| 4 | Send data | Kirim data | POST, headers, body |
| 5 | The name, or a fallback | Nama, atau cadangannya | catching one error, rethrowing the rest |
| 6 | All at the same time | Semua sekaligus | `Promise.all` |
| 7 | What worked, what failed | Yang berhasil, yang gagal | `Promise.allSettled` |
| 8 | Try again | Coba lagi | `await` in a loop |
| 9 | An answer for every situation (challenge) | Jawaban untuk setiap situasi (tantangan) | `AbortSignal.timeout` |
| 10 | Only the newest answer (challenge) | Hanya jawaban terbaru (tantangan) | race conditions, closures |

## Key Takeaways / Poin Penting

- Data that looks like `Promise { ... }`, `[object Promise]` or `undefined`: an `await` is missing.
  Data yang terlihat seperti `Promise { ... }`, `[object Promise]`, atau `undefined`: ada `await` yang kurang.
- `fetch` doesn't throw on 404 or 500. Check `response.ok`.
  `fetch` tidak melempar error pada 404 atau 500. Periksa `response.ok`.
- Independent requests go together in `Promise.all`, not one by one in a loop.
  Permintaan yang tidak saling bergantung dijalankan bersama dengan `Promise.all`, bukan satu per satu di loop.
- Answers can arrive in a different order than the questions.
  Jawaban bisa tiba dengan urutan yang berbeda dari pertanyaannya.
