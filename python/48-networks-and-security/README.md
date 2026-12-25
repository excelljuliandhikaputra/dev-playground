# Topic 48 — Networks and Security / Topik 48 — Jaringan dan Keamanan

EN: From an IP address to a safe login: networks and routes, sockets, HTTP by hand, password hashing, signed tickets, and a guard against guessing.
ID: Dari alamat IP sampai login yang aman: jaringan dan rute, socket, HTTP dengan tangan, hashing password, tiket bertanda tangan, dan penjaga terhadap tebakan.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `network_basics.py` | Lesson code: layers, IP addresses, networks, routes, sockets, HTTP, hashes, passwords, signatures, too many tries | Kode pembelajaran: lapisan, alamat IP, jaringan, rute, socket, HTTP, hash, password, tanda tangan, terlalu banyak percobaan |
| `network_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `network_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: Finish Topic 29 (web app) and Topic 47 (bytes) first. Only plain Python, and no internet: the server only listens on your own PC (`127.0.0.1`). Exercise 1-4 go well with a computer networks course.
ID: Selesaikan dulu Topik 29 (web app) dan Topik 47 (byte). Hanya Python biasa, tanpa internet: servernya hanya mendengarkan di PC-mu sendiri (`127.0.0.1`). Soal 1-4 cocok dikerjakan bersama kuliah jaringan komputer.

EN: Attack only programs that are your own. Trying passwords on systems of other people is a crime.
ID: Seranglah hanya program milikmu sendiri. Mencoba password di sistem orang lain adalah tindak pidana.

## How to Run / Cara Menjalankan

```bash
python network_basics.py
python network_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The checker cuts the data at every possible place, as a bad network does.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Checker memotong datanya di semua tempat yang mungkin, seperti jaringan yang buruk.

## Live / Sungguhan

```bash
python network_exercises_solved.py --live
```

EN: A real server and a real client talk to each other with your functions, byte by byte. Budi logs in, somebody changes the name on Budi's ticket, and somebody guesses the password of Ani:
ID: Server dan client sungguhan berbicara memakai fungsimu, byte demi byte. Budi login, ada yang mengganti nama di tiket Budi, dan ada yang menebak password Ani:

```text
LOGIN ani password      ERROR wrong name or password
LOGIN ani ani123        ERROR wrong name or password
LOGIN ani kopi-susu-3   ERROR too many tries, wait a moment
```

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Four numbers are one | Empat angka adalah satu | IP address, base 256 |
| 2 | Neighbor, or far away? | Tetangga, atau jauh? | subnets |
| 3 | The question in every network exam | Pertanyaan di setiap ujian jaringan | network, broadcast, hosts |
| 4 | What a router does all day | Pekerjaan router sepanjang hari | longest prefix |
| 5 | The network cuts wherever it wants | Jaringan memotong sesukanya | TCP, buffer |
| 6 | Read what a browser really sends | Baca apa yang sebenarnya dikirim browser | HTTP by hand |
| 7 | Never save a password | Jangan pernah menyimpan password | salt, PBKDF2 |
| 8 | Is it the right one? | Apakah benar? | `compare_digest` |
| 9 | A ticket nobody can fake (challenge) | Tiket yang tidak bisa dipalsukan (tantangan) | HMAC |
| 10 | Not so fast (challenge) | Jangan terlalu cepat (tantangan) | rate limit |

## Key Takeaways / Poin Penting

- An IP network is a block of numbers. The slash says how large.
  Jaringan IP adalah blok angka. Garis miringnya menentukan ukurannya.
- TCP delivers bytes in the right order, but not messages.
  TCP mengantar byte dengan urutan yang benar, bukan pesan.
- Store passwords with a salt and a slow hash, never as text.
  Simpan password dengan salt dan hash yang lambat, jangan pernah sebagai teks.
- A signature shows that a text is unchanged. It doesn't hide it.
  Tanda tangan menunjukkan bahwa teksnya tidak berubah. Ia tidak menyembunyikannya.
- Never trust what the client sends.
  Jangan pernah memercayai kiriman client.
