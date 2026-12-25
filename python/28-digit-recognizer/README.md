# Topic 28 — Final Project: Digit Recognizer / Topik 28 — Proyek Akhir: Pengenal Angka

EN: A program that reads real handwritten digits, including one that you draw yourself.
ID: Program yang membaca angka tulisan tangan asli, termasuk yang kamu gambar sendiri.

## Goal / Tujuan

EN: Train a model on 1797 real scanned digits, choose the best one fairly, make it robust against shifted images, and let it read a drawing from a text file. If it isn't sure, it has to say so instead of guessing.
ID: Latih model dengan 1797 angka asli hasil pindaian, pilih yang terbaik dengan adil, buat ia tahan terhadap gambar yang bergeser, dan biarkan ia membaca gambar dari file teks. Kalau tidak yakin, ia harus mengatakannya, bukan menebak.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `images_basics.py` | Short lesson: images as arrays, `reshape`, `imshow`, train/check/test, nearest neighbours, how sure a model is, shifted images. **Read this first** | Materi pendek: gambar sebagai array, `reshape`, `imshow`, train/check/test, tetangga terdekat, seberapa yakin model, gambar yang bergeser. **Baca ini dulu** |
| `digit_recognizer_unsolved.py` | Starter skeleton with 11 functions, an empty `main()` and a checker (`--check`) | Kerangka awal berisi 11 fungsi, `main()` kosong, dan checker (`--check`) |
| `digit_recognizer_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `my_digit.txt` | A drawing of 8 x 8 characters (`.`, `+`, `#`). Change it yourself | Gambar 8 x 8 karakter (`.`, `+`, `#`). Ubah sendiri |
| `HINTS.md` | Graded hints, to open only when stuck | Petunjuk bertingkat, dibuka hanya kalau buntu |

## How to Run / Cara Menjalankan

```bash
python images_basics.py
python digit_recognizer_unsolved.py --check
python digit_recognizer_unsolved.py
```

EN: Needs scikit-learn and pandas, and matplotlib for the lesson. The digits come with scikit-learn, nothing is downloaded.
ID: Butuh scikit-learn dan pandas, serta matplotlib untuk materi. Angkanya sudah ada di scikit-learn, tidak ada yang diunduh.

## Build Order / Urutan Pengerjaan

| Step | What to do (EN) | Yang dikerjakan (ID) | Done when / Selesai kalau |
|:-:|---|---|---|
| 1 | Run and read `images_basics.py`, open `output_digits.png` | Jalankan dan baca `images_basics.py`, buka `output_digits.png` | you can explain why there are THREE parts / kamu bisa menjelaskan kenapa ada TIGA bagian |
| 2 | Part 1: data and `to_text` | Part 1: data dan `to_text` | `[PASS] 1-3`, and you can see a digit in the terminal / dan angkanya terlihat di terminal |
| 3 | Part 2: the baseline | Part 2: baseline | `[PASS] 4-5` |
| 4 | Part 3: shifted copies | Part 3: salinan yang digeser | `[PASS] 6-7` |
| 5 | Part 4: compare models, mistakes, one image | Part 4: bandingkan model, kesalahan, satu gambar | `[PASS] 8-10` |
| 6 | Menu 1, 2, 3 and 0 in `main()` | Menu 1, 2, 3, dan 0 di `main()` | you know which model you choose, and why / kamu tahu model mana yang kamu pilih, dan kenapa |
| 7 | Part 5 and menu 4 | Part 5 dan menu 4 | `Score: 11 / 11`, every box below is ticked / semua kotak di bawah tercentang |

EN: Run `--check` after EVERY function, not only at the end.
ID: Jalankan `--check` setelah SETIAP fungsi, jangan hanya di akhir.

## Sample Run / Contoh Jalannya Program

EN: The text after each `: ` or `? ` is what the user typed. Your layout and your choice of model may differ. The scores can differ a little with another version of scikit-learn.
ID: Teks setelah setiap `: ` atau `? ` adalah yang diketik pengguna. Tampilan dan pilihan modelmu boleh berbeda. Skornya bisa sedikit berbeda dengan versi scikit-learn lain.

```text
1797 images: 1078 train, 359 check, 360 test

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 4
No model yet. Choose 2 first.

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 1
Baseline (nearest average): 0.883
Normal training data:
     model  check  moved
neighbours  0.972  0.565
   network  0.972  0.490
    forest  0.964  0.504
  logistic  0.958  0.401
With moved copies:
     model  check  moved
    forest  0.981  0.967
neighbours  0.978  0.975
   network  0.953  0.950
  logistic  0.889  0.805

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 2
Accuracy on 360 test images: 0.992
  a real 0 was read as 4: 1x
  a real 8 was read as 1: 1x
  a real 8 was read as 3: 1x

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 3
Which image (0-359)? 999
Error: that image doesn't exist. Try again.
Which image (0-359)? abc
Error: that image doesn't exist. Try again.
Which image (0-359)? 7
...#+...
...##...
...##...
...##...
...#+...
..+#+...
...#+...
...+#...
I read a 1 (100% sure).
It really is a 1.

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 4
..+##+..
.+#+.#+.
.....#+.
...+##..
.....+#.
......#+
.++..##.
..+##+..
I read a 3 (80% sure).

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 5
Please choose 0, 1, 2, 3 or 4.

===== Digit Recognizer =====
1. Compare models
2. Final test
3. Read a test image
4. Read my drawing
0. Exit
Choose (0-4): 0
Goodbye!
```

## Self-Check / Cek Sendiri

- [ ] `--check` gives 11 / 11.
  `--check` memberi 11 / 11.
- [ ] Letters and numbers that are too big don't crash menu 3.
  Huruf dan angka yang terlalu besar tidak membuat menu 3 crash.
- [ ] A drawing with 7 lines or an `x` gives a clear message, not a crash.
  Gambar dengan 7 baris atau huruf `x` memberi pesan yang jelas, bukan crash.
- [ ] I drew at least five digits myself and wrote down which ones were read correctly.
  Aku sudah menggambar minimal lima angka sendiri dan mencatat mana yang terbaca benar.
- [ ] I used the test part only once, after choosing the model.
  Aku memakai bagian test hanya sekali, setelah memilih model.
- [ ] I can explain the difference between the columns `check` and `moved`.
  Aku bisa menjelaskan perbedaan kolom `check` dan `moved`.

## Stretch Goals / Tantangan Tambahan

- [ ] Add your own network of Topic 27 for the question "is this a 3, yes or no?".
  Tambahkan network buatanmu dari Topik 27 untuk pertanyaan "apakah ini angka 3, ya atau tidak?".
- [ ] Draw the images that the model got wrong with `imshow`. Could you read them yourself?
  Gambar angka yang salah ditebak model dengan `imshow`. Apakah kamu sendiri bisa membacanya?
- [ ] Try other values for `MINIMUM_SURE`: how many images are refused, and how many mistakes are left?
  Coba nilai lain untuk `MINIMUM_SURE`: berapa gambar yang ditolak, dan berapa kesalahan yang tersisa?
- [ ] Portfolio: write `REPORT.md` with the comparison table, the effect of the shifted copies, and the limits of your model.
  Portofolio: tulis `REPORT.md` berisi tabel perbandingan, efek salinan yang digeser, dan batasan modelmu.
