# Topic 50 — Project: Your Own Programming Language / Topik 50 — Proyek: Bahasa Pemrograman Buatanmu

EN: Kopi: a small language with Indonesian words, functions, loops and its own error messages. You write the program that understands it.
ID: Kopi: bahasa kecil dengan kata-kata Indonesia, fungsi, loop, dan pesan error sendiri. Kamu menulis program yang memahaminya.

## Goal / Tujuan

EN: After this project, a programming language is no magic anymore. It is a program of 12 functions that turns text into a tree and walks through it.
ID: Setelah proyek ini, bahasa pemrograman bukan sihir lagi. Ia adalah program berisi 12 fungsi yang mengubah teks menjadi pohon, lalu berjalan melewatinya.

```text
fungsi fak(n) {
    jika n <= 1 { kembali 1 }
    kembali n * fak(n - 1)
}
cetak "5! = " + fak(5)          # 5! = 120
```

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `language_basics.py` | Short lesson with a tiny calculator: tokens, trees, which sign first, own names, an exception as an exit. **Read this first** | Materi pendek dengan kalkulator kecil: token, pohon, tanda mana yang dulu, nama sendiri, exception sebagai jalan keluar. **Baca ini dulu** |
| `kopi_unsolved.py` | Starter skeleton with 12 functions, finished helper classes and a checker (`--check`) | Kerangka awal berisi 12 fungsi, class pembantu yang sudah jadi, dan checker (`--check`) |
| `kopi_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `menu.kopi` | The first Kopi program | Program Kopi pertama |

## How to Run / Cara Menjalankan

```bash
python language_basics.py
python kopi_unsolved.py --check
python kopi_solved.py menu.kopi
```

EN: You need Topic 12 (exceptions, recursion), Topic 26 or 33 (`re`) and Topic 35 (trees). Only plain Python.
ID: Kamu butuh Topik 12 (exception, rekursi), Topik 26 atau 33 (`re`), dan Topik 35 (pohon). Hanya Python biasa.

## Build Order / Urutan Pengerjaan

| Step | What to do (EN) | Yang dikerjakan (ID) | Done when / Selesai kalau |
|:-:|---|---|---|
| 1 | Run and read `language_basics.py` | Jalankan dan baca `language_basics.py` | you can draw the tree of `(1 + 2) * 3 - 4` on paper / kamu bisa menggambar pohon `(1 + 2) * 3 - 4` di kertas |
| 2 | Part 1: text to tokens | Part 1: teks ke token | `[PASS] 1` |
| 3 | Part 2: calculations | Part 2: perhitungan | `[PASS] 2-4` |
| 4 | Part 2: blocks and commands | Part 2: blok dan perintah | `[PASS] 5-6` |
| 5 | Part 3: values | Part 3: nilai | `[PASS] 7-9` |
| 6 | Part 3: commands, functions, whole programs | Part 3: perintah, fungsi, seluruh program | `Score: 12 / 12` |
| 7 | Run `menu.kopi`, then write your own Kopi program | Jalankan `menu.kopi`, lalu tulis program Kopi-mu sendiri | it prints what you planned / ia mencetak yang kamu rencanakan |

EN: Run `--check` after EVERY function, not only at the end.
ID: Jalankan `--check` setelah SETIAP fungsi, jangan hanya di akhir.

## Self-Check / Cek Sendiri

- [ ] `--check` gives 12 / 12.
  `--check` memberi 12 / 12.
- [ ] `menu.kopi` prints `Total: Rp42000` and ends with `fizzbuzz`.
  `menu.kopi` mencetak `Total: Rp42000` dan berakhir dengan `fizzbuzz`.
- [ ] A wrong Kopi program gives a line with `KESALAHAN:`, never a Python traceback.
  Program Kopi yang salah memberi baris `KESALAHAN:`, tidak pernah traceback Python.
- [ ] I can explain why `10 - 3 - 2` is 5 and not 9.
  Aku bisa menjelaskan kenapa `10 - 3 - 2` adalah 5, bukan 9.
- [ ] I can explain why `kembali` works even inside two loops.
  Aku bisa menjelaskan kenapa `kembali` tetap bekerja di dalam dua loop.

## Stretch Goals / Tantangan Tambahan

- [ ] Add `dan`, `atau` and `bukan`. Which level do they belong to?
  Tambahkan `dan`, `atau`, dan `bukan`. Mereka masuk tingkat yang mana?
- [ ] Add `tanya "Nama? "`, which reads a line from the keyboard.
  Tambahkan `tanya "Nama? "`, yang membaca satu baris dari keyboard.
- [ ] Make a mode without a file: it reads one line, runs it and waits for the next, like Python's `>>>`.
  Buat mode tanpa file: ia membaca satu baris, menjalankannya, lalu menunggu baris berikutnya, seperti `>>>` di Python.
- [ ] Runtime errors have no line number yet. What must the tree remember?
  Error saat program berjalan belum punya nomor baris. Apa yang harus diingat pohonnya?

## Key Takeaways / Poin Penting

- Text, tokens, tree, result: four simple forms instead of one hard step.
  Teks, token, pohon, hasil: empat bentuk sederhana, bukan satu langkah yang sulit.
- One function per rule, one level per strength.
  Satu fungsi per aturan, satu tingkat per kekuatan tanda.
- Look first, then take exactly what is yours.
  Lihat dulu, lalu ambil hanya yang menjadi milikmu.
- Every call has its own names.
  Setiap panggilan punya nama sendiri.
- A good language explains your mistake.
  Bahasa yang baik menjelaskan kesalahanmu.
