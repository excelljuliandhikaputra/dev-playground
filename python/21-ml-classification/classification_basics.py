"""
Topic 21 - Machine Learning: Classification
Topik 21 - Machine Learning: Klasifikasi
===========================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. From a number to a category          | Dari angka ke kategori
    2. A stratified split                   | Pembagian yang seimbang (stratify)
    3. Logistic regression                  | Regresi logistik
    4. Probabilities and the threshold      | Peluang dan ambang batas
    5. Accuracy and its trap                | Akurasi dan jebakannya
    6. The confusion matrix                 | Confusion matrix
    7. Precision, recall, F1                | Precision, recall, F1
    8. Moving the threshold                 | Menggeser ambang batas
    9. K-nearest neighbors (KNN)            | K-nearest neighbors (KNN)
   10. Decision tree you can read           | Decision tree yang bisa dibaca
   11. Tuning with cross-validation         | Tuning dengan cross-validation
   12. Common mistakes                      | Kesalahan umum

Run this file:  python classification_basics.py
EN: scikit-learn must be installed (Topic 20).
ID: scikit-learn harus sudah terinstal (Topik 20).
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. From a number to a category
# EN: Classification predicts a CATEGORY. Our question: which students are AT RISK of
#     failing (score below 65), so that a lecturer can help them in time?
#     The class we want to FIND gets the number 1 ("positive"), the other one 0.
#     Positive does not mean good: here 1 = at risk.
# ID: Klasifikasi memprediksi KATEGORI. Pertanyaan kita: mahasiswa mana yang BERISIKO
#     tidak lulus (nilai di bawah 65), supaya dosen bisa membantu tepat waktu?
#     Kelas yang ingin kita TEMUKAN diberi angka 1 ("positif"), yang lain 0.
#     Positif bukan berarti bagus: di sini 1 = berisiko.
# ---------------------------------------------------------------------------
habits = pd.read_csv(HERE / "study_habits.csv")     # 120 made-up students / mahasiswa rekaan
features = ["study_hours", "sleep_hours", "attendance", "assignments_done"]
X = habits[features]
y = (habits["final_score"] < 65).astype(int)        # True/False -> 1/0
print(y.value_counts().to_dict())                       # {0: 81, 1: 39}
# EN: final_score is NOT a feature! The label is made from it, so the model would only
#     have to copy the answer. That is LEAKAGE: 100% accuracy and completely useless.
# ID: final_score BUKAN fitur! Label dibuat darinya, jadi model tinggal menyalin jawaban.
#     Itu LEAKAGE: akurasi 100% dan sama sekali tidak berguna.


# ---------------------------------------------------------------------------
# 2. A stratified split
# EN: stratify=y keeps the same share of 1s in train and test. Without it, a small test
#     set can by accident contain almost no students at risk.
# ID: stratify=y menjaga proporsi angka 1 tetap sama di train dan test. Tanpa itu, data
#     test yang kecil bisa kebetulan hampir tidak berisi mahasiswa berisiko.
# ---------------------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
print(round(y_train.mean(), 2), round(y_test.mean(), 2))  # 0.32 0.33


# ---------------------------------------------------------------------------
# 3. Logistic regression
# EN: Despite its name it is a CLASSIFIER. It calculates w1 * x1 + w2 * x2 + ... + b, just
#     like Topic 19, and squeezes the result into a probability between 0 and 1 with an
#     S-shaped curve (the sigmoid). It learns with a method like gradient descent, so
#     scale the features first: use a pipeline.
# ID: Walaupun namanya regresi, ini CLASSIFIER. Ia menghitung w1 * x1 + w2 * x2 + ... + b,
#     sama seperti Topik 19, lalu memampatkan hasilnya menjadi peluang antara 0 dan 1
#     dengan kurva berbentuk S (sigmoid). Ia belajar dengan metode yang mirip gradient
#     descent, jadi skalakan fiturnya dulu: pakai pipeline.
# ---------------------------------------------------------------------------
def sigmoid(z):
    return 1 / (1 + np.exp(-z))                 # np.exp(z) = e to the power z / e pangkat z


print(sigmoid(np.array([-4, -1, 0, 1, 4])).round(2).tolist())  # [0.02, 0.27, 0.5, 0.73, 0.98]

model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)
prediction = model.predict(X_test)
print(prediction[:10].tolist())                         # [0, 0, 1, 1, 1, 0, 0, 0, 1, 0]
print(y_test.head(10).tolist())                         # [0, 0, 1, 1, 0, 0, 0, 0, 1, 0]


# ---------------------------------------------------------------------------
# 4. Probabilities and the threshold
# EN: predict_proba() returns a table with 2 columns: [chance of 0, chance of 1]. You
#     usually want the second one: [:, 1]. predict() simply says 1 when that chance is
#     above 0.5. That border is the THRESHOLD.
# ID: predict_proba() mengembalikan tabel 2 kolom: [peluang 0, peluang 1]. Biasanya kamu
#     butuh yang kedua: [:, 1]. predict() hanya menjawab 1 kalau peluang itu di atas 0.5.
#     Batas itu disebut THRESHOLD (ambang batas).
# ---------------------------------------------------------------------------
chances = model.predict_proba(X_test)
print(chances[:2].round(2).tolist())                    # [[0.92, 0.08], [0.99, 0.01]]
risk = chances[:, 1]
print(risk[:5].round(2).tolist())                       # [0.08, 0.01, 0.84, 0.99, 0.72]


# ---------------------------------------------------------------------------
# 5. Accuracy and its trap
# EN: ACCURACY = the share of correct answers. Trap: if only 5 of 100 students are at risk,
#     a model that always says "no risk" has 95% accuracy and finds nobody. So always
#     compare with the baseline (always the biggest class) and look at section 6 and 7.
# ID: AKURASI = proporsi jawaban yang benar. Jebakannya: kalau hanya 5 dari 100 mahasiswa
#     berisiko, model yang selalu bilang "tidak berisiko" punya akurasi 95% dan tidak
#     menemukan siapa pun. Jadi selalu bandingkan dengan baseline (selalu kelas terbesar)
#     dan lihat bagian 6 dan 7.
# ---------------------------------------------------------------------------
print(round(accuracy_score(y_test, prediction), 2))     # 0.9
always_zero = np.zeros(len(y_test), dtype=int)
print(round(accuracy_score(y_test, always_zero), 2))    # 0.67


# ---------------------------------------------------------------------------
# 6. The confusion matrix
# EN:                      predicted 0            predicted 1
#         really 0         TN  correct            FP  false alarm
#         really 1         FN  missed!            TP  found
#     Rows = reality, columns = prediction. .ravel() gives them in the order tn, fp, fn, tp.
# ID:                      diprediksi 0           diprediksi 1
#         aslinya 0        TN  benar              FP  alarm palsu
#         aslinya 1        FN  terlewat!          TP  ditemukan
#     Baris = kenyataan, kolom = prediksi. .ravel() memberi urutan tn, fp, fn, tp.
# ---------------------------------------------------------------------------
matrix = confusion_matrix(y_test, prediction)
print(matrix.tolist())                                  # [[19, 1], [2, 8]]
tn, fp, fn, tp = matrix.ravel().tolist()
print(tn, fp, fn, tp)                                   # 19 1 2 8


# ---------------------------------------------------------------------------
# 7. Precision, recall, F1
# EN: PRECISION = tp / (tp + fp)   "When the model says at risk, how often is it right?"
#     RECALL    = tp / (tp + fn)   "Of all students at risk, how many did we find?"
#     F1        = 2 * precision * recall / (precision + recall)   one number for both
#     Which matters more? Missing a student in trouble is worse than one extra talk: RECALL.
#     A spam filter that throws away a real e-mail is worse than one spam mail: PRECISION.
# ID: PRECISION = tp / (tp + fp)   "Saat model bilang berisiko, seberapa sering benar?"
#     RECALL    = tp / (tp + fn)   "Dari semua yang berisiko, berapa yang kita temukan?"
#     F1        = gabungan keduanya dalam satu angka (rumus di atas)
#     Mana yang lebih penting? Melewatkan mahasiswa yang kesulitan lebih buruk daripada
#     satu obrolan tambahan: RECALL. Filter spam yang membuang e-mail penting lebih buruk
#     daripada satu spam yang lolos: PRECISION.
# ---------------------------------------------------------------------------
print(round(tp / (tp + fp), 2), round(precision_score(y_test, prediction), 2))  # 0.89 0.89
print(round(tp / (tp + fn), 2), round(recall_score(y_test, prediction), 2))  # 0.8 0.8
print(round(f1_score(y_test, prediction), 2))           # 0.84


# ---------------------------------------------------------------------------
# 8. Moving the threshold
# EN: Lower threshold -> more alarms -> higher recall, usually lower precision. It is a
#     trade: YOU decide what a mistake costs, not the computer.
#     (In a real project you choose the threshold with validation data, not with the
#     final test set.)
# ID: Ambang lebih rendah -> lebih banyak alarm -> recall naik, precision biasanya turun.
#     Ini tawar-menawar: KAMU yang menentukan harga sebuah kesalahan, bukan komputer.
#     (Di proyek sungguhan, ambang dipilih dengan data validasi, bukan data test akhir.)
# ---------------------------------------------------------------------------
print("threshold  precision  recall")
for threshold in (0.7, 0.5, 0.3):
    guess = (risk >= threshold).astype(int)
    print(threshold, round(precision_score(y_test, guess), 2), round(recall_score(y_test, guess), 2))
    # 0.7 0.88 0.7
    # 0.5 0.89 0.8
    # 0.3 0.69 0.9


# ---------------------------------------------------------------------------
# 9. K-nearest neighbors (KNN)
# EN: KNN has no formula. For a new student it looks up the k most similar students in the
#     training data and lets them vote. "Similar" = small distance, so scaling is a MUST:
#     otherwise attendance (0-100) drowns out sleep (4-9).
#     Small k = nervous (overfitting), large k = too smooth (underfitting).
# ID: KNN tidak punya rumus. Untuk mahasiswa baru, ia mencari k mahasiswa paling mirip di
#     data latih lalu mereka voting. "Mirip" = jaraknya kecil, jadi skala itu WAJIB: kalau
#     tidak, kehadiran (0-100) menenggelamkan jam tidur (4-9).
#     k kecil = mudah gugup (overfitting), k besar = terlalu rata (underfitting).
# ---------------------------------------------------------------------------
knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
knn.fit(X_train, y_train)
print(round(knn.score(X_test, y_test), 2))              # 0.73
# EN: .score() of a classifier gives the ACCURACY (for regression it was R2).
# ID: .score() pada classifier memberi AKURASI (pada regresi, R2).


# ---------------------------------------------------------------------------
# 10. Decision tree you can read
# EN: A tree needs no scaling, and you can print its rules and explain them to a lecturer.
# ID: Tree tidak butuh skala, dan aturannya bisa kamu cetak lalu jelaskan ke dosen.
# ---------------------------------------------------------------------------
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(X_train, y_train)
print(export_text(tree, feature_names=features).rstrip())
# |--- study_hours <= 8.35
# |   |--- sleep_hours <= 6.95
# |   |   |--- class: 1
# |   |--- sleep_hours >  6.95
# |   |   |--- class: 0
# |--- study_hours >  8.35
# |   |--- study_hours <= 12.25
# |   |   |--- class: 0
# |   |--- study_hours >  12.25
# |   |   |--- class: 0


# ---------------------------------------------------------------------------
# 11. Tuning with cross-validation
# EN: k and max_depth are HYPERPARAMETERS: you choose them, fit() doesn't learn them.
#     Try several, judge each one with cross-validation on the TRAIN set, and touch the
#     test set only once, at the very end. scoring="recall" picks another measure.
# ID: k dan max_depth adalah HYPERPARAMETER: kamu yang memilih, fit() tidak mempelajarinya.
#     Coba beberapa, nilai masing-masing dengan cross-validation pada data TRAIN, dan
#     sentuh data test sekali saja, di paling akhir. scoring="recall" memilih ukuran lain.
# ---------------------------------------------------------------------------
for k in (1, 5, 15):
    candidate = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
    accuracy = cross_val_score(candidate, X_train, y_train, cv=5).mean()
    recall = cross_val_score(candidate, X_train, y_train, cv=5, scoring="recall").mean()
    print(k, round(accuracy, 2), round(recall, 2))
    # 1 0.78 0.65
    # 5 0.84 0.69
    # 15 0.81 0.52


# ---------------------------------------------------------------------------
# 12. Common mistakes / Kesalahan umum
#
# final_score as a feature            -> leakage: the answer is in the question.
#                                        leakage: jawabannya ada di soal.
# "95% accuracy, so it is great"      -> compare with the baseline and look at recall.
#                                        bandingkan dengan baseline dan lihat recall.
# confusion_matrix(prediction, y_test)-> wrong order: fp and fn are swapped. Reality first.
#                                        urutan salah: fp dan fn tertukar. Kenyataan dulu.
# predict_proba(X)[1]                 -> the second ROW. You want the column: [:, 1].
#                                        itu BARIS kedua. Yang kamu mau kolom: [:, 1].
# KNN without a scaler                -> the feature with the biggest numbers wins.
#                                        fitur dengan angka terbesar yang menang.
# choosing the threshold or k on the test set
#                                     -> the test set is no longer unseen.
#                                        data test jadi tidak lagi "belum pernah dilihat".
# ---------------------------------------------------------------------------
