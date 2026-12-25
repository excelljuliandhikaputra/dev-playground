# Topic 22 — Final Project: Student Risk Predictor / Topik 22 — Proyek Akhir: Prediksi Risiko Mahasiswa

EN: A complete machine learning program: load, prepare, compare models, test, save, and predict for new students.
ID: Program machine learning yang utuh: memuat, menyiapkan, membandingkan model, menguji, menyimpan, dan memprediksi mahasiswa baru.

## Goal / Tujuan

EN: Build a menu program that learns from 400 former students and tells which new students are at risk of a final score below 65. The data has text columns and holes, like real data. Wrong input must never crash the program.
ID: Buat program menu yang belajar dari 400 mahasiswa terdahulu lalu memberi tahu mahasiswa baru mana yang berisiko mendapat nilai akhir di bawah 65. Datanya punya kolom teks dan data kosong, seperti data sungguhan. Input yang salah tidak boleh membuat program crash.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `pipeline_basics.py` | Short lesson: `SimpleImputer`, `OneHotEncoder`, `ColumnTransformer`, random forest, `joblib`. **Read this first** | Materi pendek: `SimpleImputer`, `OneHotEncoder`, `ColumnTransformer`, random forest, `joblib`. **Baca ini dulu** |
| `risk_predictor_unsolved.py` | Starter skeleton with 11 functions, an empty `main()` and a checker (`--check`) | Kerangka awal berisi 11 fungsi, `main()` kosong, dan checker (`--check`) |
| `risk_predictor_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `students_history.csv` | Made-up data: 400 students with a final score, some values missing | Data rekaan: 400 mahasiswa dengan nilai akhir, sebagian data kosong |
| `new_students.csv` | Made-up data: 15 new students without a score | Data rekaan: 15 mahasiswa baru tanpa nilai |
| `HINTS.md` | Graded hints, to open only when stuck | Petunjuk bertingkat, dibuka hanya kalau buntu |
| `output_*` | Saved model and predictions, skipped by Git | Model dan prediksi yang disimpan, diabaikan Git |

## How to Run / Cara Menjalankan

```bash
python pipeline_basics.py
python risk_predictor_unsolved.py --check
python risk_predictor_unsolved.py
```

EN: Needs scikit-learn and pandas (joblib comes with scikit-learn). `--check` trains many models, so it can take 10-20 seconds.
ID: Butuh scikit-learn dan pandas (joblib ikut terinstal bersama scikit-learn). `--check` melatih banyak model, jadi bisa memakan 10-20 detik.

## Build Order / Urutan Pengerjaan

| Step | What to do (EN) | Yang dikerjakan (ID) | Done when / Selesai kalau |
|:-:|---|---|---|
| 1 | Run and read `pipeline_basics.py` | Jalankan dan baca `pipeline_basics.py` | you can explain why text needs `OneHotEncoder` / kamu bisa menjelaskan kenapa teks butuh `OneHotEncoder` |
| 2 | Part 1: data and split | Part 1: data dan pembagian | `[PASS] 1-2` |
| 3 | `build_pipeline` | `build_pipeline` | `[PASS] 3` |
| 4 | Compare, train, test | Bandingkan, latih, uji | `[PASS] 4-6` |
| 5 | Menu 1 and `0` in `main()`, save the model | Menu 1 dan `0` di `main()`, simpan modelnya | `output_model.joblib` exists / sudah ada |
| 6 | Part 3: load, input, prediction | Part 3: muat, input, prediksi | `Score: 11 / 11` |
| 7 | Menu 2 and 3 | Menu 2 dan 3 | every box below is ticked / semua kotak di bawah tercentang |

EN: Run `--check` after EVERY function, not only at the end.
ID: Jalankan `--check` setelah SETIAP fungsi, jangan hanya di akhir.

## Sample Run / Contoh Jalannya Program

EN: The text after each `: ` is what the user typed. Your layout may differ. The scores can differ a little with another version of scikit-learn.
ID: Teks setelah setiap `: ` adalah yang diketik pengguna. Tampilanmu boleh berbeda. Skornya bisa sedikit berbeda dengan versi scikit-learn lain.

```text
===== Student Risk Predictor =====
1. Train and test
2. Predict one student
3. Predict a file
0. Exit
Choose (0-3): 2
No model yet. Choose 1 first.

===== Student Risk Predictor =====
1. Train and test
2. Predict one student
3. Predict a file
0. Exit
Choose (0-3): 1
Comparing models, this takes a few seconds...
   model  recall  accuracy
logistic   0.760     0.828
    tree   0.714     0.784
  forest   0.698     0.791
Best model: logistic
  accuracy  0.88
  precision 0.82
  recall    0.88
  f1        0.85
  baseline  0.60
Saved to output_model.joblib.

===== Student Risk Predictor =====
1. Train and test
2. Predict one student
3. Predict a file
0. Exit
Choose (0-3): 2
study_hours: abc
Error: study_hours must be a number. Try again.
study_hours: 6
sleep_hours: 5.5
attendance: 150
Error: attendance must be between 0 and 100. Try again.
attendance: 68
assignments_done: 6
commute_minutes: 30
program (Data Science, Informatics, Information Systems): informatics
works_part_time (yes, no): maybe
Error: choose one of the options. Try again.
works_part_time (yes, no): yes
Risk: 99% (high)

===== Student Risk Predictor =====
1. Train and test
2. Predict one student
3. Predict a file
0. Exit
Choose (0-3): 3
 student_id  risk  level
       5003  1.00   high
       5008  0.90   high
       5007  0.85   high
       5011  0.60   high
       5015  0.42 medium
Saved to output_predictions.csv.

===== Student Risk Predictor =====
1. Train and test
2. Predict one student
3. Predict a file
0. Exit
Choose (0-3): 9
Please choose 0, 1, 2 or 3.

===== Student Risk Predictor =====
1. Train and test
2. Predict one student
3. Predict a file
0. Exit
Choose (0-3): 0
Goodbye!
```

## Self-Check / Cek Sendiri

- [ ] `--check` gives 11 / 11.
  `--check` memberi 11 / 11.
- [ ] Menu 2 and 3 without a saved model give a message, not a crash.
  Menu 2 dan 3 tanpa model tersimpan memberi pesan, bukan crash.
- [ ] Letters, an empty answer, 150 for attendance and `nan` are all refused.
  Huruf, jawaban kosong, 150 untuk kehadiran, dan `nan` semuanya ditolak.
- [ ] After a restart, menu 3 works without training again.
  Setelah program dibuka ulang, menu 3 jalan tanpa training lagi.
- [ ] I can explain in two sentences why I choose by recall and not by accuracy.
  Aku bisa menjelaskan dalam dua kalimat kenapa aku memilih berdasarkan recall, bukan akurasi.
- [ ] I can name two reasons why this model must NOT decide alone about a real student.
  Aku bisa menyebut dua alasan kenapa model ini TIDAK boleh memutuskan sendiri tentang mahasiswa sungguhan.

## Stretch Goals / Tantangan Tambahan

- [ ] Add a KNN pipeline to the competition.
  Tambahkan pipeline KNN ke perbandingan.
- [ ] Save a confusion matrix chart as a picture.
  Simpan grafik confusion matrix sebagai gambar.
- [ ] Let the user choose the threshold, and show how many students would get an alarm.
  Biarkan pengguna memilih threshold, dan tampilkan berapa mahasiswa yang akan mendapat alarm.
- [ ] Portfolio: write `REPORT.md` with the problem, the data, your results, and the limits of the model (the data is made up!).
  Portofolio: tulis `REPORT.md` berisi masalah, data, hasilmu, dan batasan modelnya (datanya rekaan!).
