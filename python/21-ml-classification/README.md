# Topic 21 — Machine Learning: Classification / Topik 21 — Machine Learning: Klasifikasi

EN: Predicting a category: which students are at risk of failing? And learning why accuracy alone can fool you.
ID: Memprediksi kategori: mahasiswa mana yang berisiko tidak lulus? Sekaligus belajar kenapa akurasi saja bisa menipu.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `classification_basics.py` | Lesson code: labels, `stratify`, logistic regression, `predict_proba`, accuracy and its trap, confusion matrix, precision, recall, F1, the threshold, KNN, decision tree, tuning | Kode pembelajaran: label, `stratify`, regresi logistik, `predict_proba`, akurasi dan jebakannya, confusion matrix, precision, recall, F1, threshold, KNN, decision tree, tuning |
| `classification_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `classification_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `study_habits.csv` | Made-up data: 120 students with study hours, sleep hours, attendance, assignments done, commute minutes and final score | Data rekaan: 120 mahasiswa dengan jam belajar, jam tidur, kehadiran, tugas selesai, menit perjalanan, dan nilai akhir |

## Install / Instalasi

EN: The same libraries as Topic 20. Keep `study_habits.csv` in the **same folder** as the `.py` files. The scripts find it with `HERE` from Topic 09.
ID: Library yang sama dengan Topik 20. Simpan `study_habits.csv` di **folder yang sama** dengan file `.py`. Script mencarinya dengan `HERE` dari Topik 09.

## How to Run / Cara Menjalankan

```bash
python classification_basics.py
python classification_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | From scores to 1 and 0 | Dari nilai ke 1 dan 0 | `.astype(int)` |
| 2 | A split that keeps the balance | Pembagian yang menjaga proporsi | `stratify=y` |
| 3 | Scaler + logistic regression | Scaler + regresi logistik | `make_pipeline` |
| 4 | Is the accuracy really good? | Apakah akurasinya benar-benar bagus? | baseline, `.mode()` |
| 5 | Your own confusion matrix | Confusion matrix buatanmu | masks with `&` |
| 6 | Precision, recall and F1 by hand | Precision, recall, dan F1 manual | dividing by 0 |
| 7 | Who needs help first? | Siapa yang perlu dibantu dulu? | `predict_proba`, `sort_values` |
| 8 | Your own border | Batas buatanmu sendiri | threshold |
| 9 | Tune KNN (challenge) | Menyetel KNN (tantangan) | `cross_val_score` |
| 10 | Choose the threshold (challenge) | Memilih threshold (tantangan) | recall vs false alarms |

## Key Takeaways / Poin Penting

- 1 = the class you want to find; it is called positive, even when it is bad news.
  1 = kelas yang ingin kamu temukan; disebut positif, walaupun kabar buruk.
- With unbalanced classes, a useless model can have a high accuracy.
  Pada kelas yang tidak seimbang, model yang tidak berguna bisa punya akurasi tinggi.
- Precision: how many alarms are right? Recall: how many cases did we find?
  Precision: berapa alarm yang benar? Recall: berapa kasus yang kita temukan?
- Lowering the threshold raises recall and usually costs precision. You choose the trade.
  Menurunkan threshold menaikkan recall dan biasanya menurunkan precision. Kamu yang memilih.
- If a feature already contains the answer, the model is worthless: leakage.
  Kalau sebuah fitur sudah berisi jawabannya, modelnya tidak berguna: leakage.
