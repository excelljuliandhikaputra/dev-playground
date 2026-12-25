"""
Topic 20 - Machine Learning: Regression with scikit-learn
Topik 20 - Machine Learning: Regresi dengan scikit-learn
=========================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. What is supervised learning?        | Apa itu supervised learning?
    2. Features X and target y             | Fitur X dan target y
    3. Train/test split                    | Membagi data train/test
    4. fit and predict                     | fit dan predict
    5. Reading the model                   | Membaca isi model
    6. MAE, RMSE, R2                       | MAE, RMSE, R2
    7. The baseline                        | Baseline (pembanding)
    8. Overfitting with a decision tree    | Overfitting dengan decision tree
    9. Pipeline: scaling + model           | Pipeline: skala + model
   10. Cross-validation                    | Cross-validation
   11. Common mistakes                     | Kesalahan umum

Run this file:  python regression_basics.py
EN: scikit-learn must be installed first:  python -m pip install scikit-learn
    (The package is called scikit-learn, but you import it as sklearn.)
ID: scikit-learn harus diinstal dulu:  python -m pip install scikit-learn
    (Nama paketnya scikit-learn, tapi di-import sebagai sklearn.)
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
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. What is supervised learning?
# EN: Normal programming:   rules + data    -> answers
#     Machine learning:     data + answers  -> rules (the model)
#     SUPERVISED = the training data contains the right answers.
#         REGRESSION      the answer is a number (a score, a price)   this topic
#         CLASSIFICATION  the answer is a category (pass / fail)      Topic 21
# ID: Pemrograman biasa:    aturan + data    -> jawaban
#     Machine learning:     data + jawaban   -> aturan (model)
#     SUPERVISED = data latihnya berisi jawaban yang benar.
#         REGRESI      jawabannya angka (nilai, harga)               topik ini
#         KLASIFIKASI  jawabannya kategori (lulus / tidak)           Topik 21
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Features X and target y
# EN: X = the inputs (a TABLE, 2D, big letter), y = the answer (one COLUMN, 1D).
#     Double brackets [[ ]] keep X a table, even with one column.
# ID: X = input (sebuah TABEL, 2D, huruf besar), y = jawaban (satu KOLOM, 1D).
#     Kurung siku ganda [[ ]] membuat X tetap tabel, walaupun hanya satu kolom.
# ---------------------------------------------------------------------------
habits = pd.read_csv(HERE / "study_habits.csv")     # 120 made-up students / mahasiswa rekaan
features = ["study_hours", "sleep_hours", "attendance", "assignments_done"]
X = habits[features]
y = habits["final_score"]
print(X.shape, y.shape)                                 # (120, 4) (120,)


# ---------------------------------------------------------------------------
# 3. Train/test split
# EN: Never test a student with the exact questions they practised: they could have
#     memorised the answers. The same for a model. Hide 25% of the rows (the TEST set),
#     train on the rest, and use the test set only at the end.
#     random_state = the seed: the same split every time.
#     The order of the four results is fixed. Learn it by heart!
# ID: Jangan menguji mahasiswa dengan soal yang persis sama seperti latihannya: ia bisa
#     saja menghafal jawabannya. Model juga begitu. Sembunyikan 25% baris (data TEST),
#     latih dengan sisanya, dan pakai data test hanya di akhir.
#     random_state = seed: pembagiannya selalu sama.
#     Urutan keempat hasilnya tetap. Hafalkan!
# ---------------------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
print(len(X_train), len(X_test))                        # 90 30


# ---------------------------------------------------------------------------
# 4. fit and predict
# EN: Every scikit-learn model works the same way:
#         model = SomeModel()             make it
#         model.fit(X_train, y_train)     learn (your train() from Topic 19)
#         model.predict(X_test)           answer for new rows
# ID: Semua model scikit-learn cara kerjanya sama: buat modelnya, fit() untuk belajar
#     (seperti train() buatanmu di Topik 19), predict() untuk menjawab baris baru.
# ---------------------------------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)
prediction = model.predict(X_test)
print(prediction[:3].round(1).tolist())                 # [88.4, 72.0, 73.3]
print(y_test.head(3).tolist())                          # [87.3, 67.2, 72.5]

# EN: One new student. Same column names, same order as in training.
# ID: Satu mahasiswa baru. Nama dan urutan kolom sama seperti saat training.
new_student = pd.DataFrame([{"study_hours": 12, "sleep_hours": 7, "attendance": 90, "assignments_done": 8}])
print(model.predict(new_student).round(1).tolist())     # [74.9]


# ---------------------------------------------------------------------------
# 5. Reading the model
# EN: coef_ = the weights w, intercept_ = b (Topic 19). The underscore at the end means:
#     "learned by fit()". Weight 1.5 for study_hours: one hour more, while the other
#     features stay equal, gives a prediction that is 1.5 points higher.
#     It does not PROVE that studying causes it (Topic 17).
# ID: coef_ = bobot w, intercept_ = b (Topik 19). Garis bawah di akhir artinya "dipelajari
#     oleh fit()". Bobot 1.5 untuk study_hours: tambah satu jam, sementara fitur lain
#     tetap, membuat prediksi naik 1.5 poin. Ini tidak MEMBUKTIKAN bahwa belajar adalah
#     penyebabnya (Topik 17).
# ---------------------------------------------------------------------------
for name, weight in zip(features, model.coef_):
    print(f"{name:<18}{weight:6.2f}")
    # study_hours         1.58
    # sleep_hours         1.81
    # attendance          0.34
    # assignments_done    0.79
print(round(model.intercept_, 2))                       # 6.77


# ---------------------------------------------------------------------------
# 6. MAE, RMSE, R2
# EN: MAE  = mean absolute error: "on average we are ... points wrong". Easy to explain.
#     RMSE = square root of the MSE: also in points, but punishes big mistakes extra.
#     R2   = how much of the differences between students the model explains:
#            1 = perfect, 0 = not better than always guessing the mean, negative = worse.
# ID: MAE  = rata-rata selisih mutlak: "rata-rata meleset ... poin". Mudah dijelaskan.
#     RMSE = akar dari MSE: juga dalam poin, tapi menghukum kesalahan besar lebih berat.
#     R2   = seberapa banyak perbedaan antar mahasiswa yang dijelaskan model:
#            1 = sempurna, 0 = tidak lebih baik dari selalu menebak rata-rata,
#            negatif = lebih buruk.
# ---------------------------------------------------------------------------
print(round(mean_absolute_error(y_test, prediction), 2))  # 4.02
print(round(np.sqrt(mean_squared_error(y_test, prediction)), 2))  # 4.92
print(round(r2_score(y_test, prediction), 2))           # 0.8


# ---------------------------------------------------------------------------
# 7. The baseline
# EN: Is an MAE of 4 good? You can only say that next to a BASELINE: the dumbest
#     possible model, which always predicts the mean of y_train. If your model does not
#     beat it, it has learned nothing.
# ID: Apakah MAE 4 itu bagus? Kamu hanya bisa menilainya di samping BASELINE: model
#     paling bodoh yang selalu menebak rata-rata y_train. Kalau modelmu tidak
#     mengalahkannya, berarti ia tidak belajar apa-apa.
# ---------------------------------------------------------------------------
guess = np.full(len(y_test), y_train.mean())
print(round(mean_absolute_error(y_test, guess), 2))     # 8.31


# ---------------------------------------------------------------------------
# 8. Overfitting with a decision tree
# EN: A decision tree asks yes/no questions ("study_hours <= 9.5?"). Without a limit it
#     keeps asking until every training row has its own answer. It MEMORISES:
#     perfect on train, clearly worse on test. That gap is called OVERFITTING.
#     max_depth limits the number of questions. Too few questions = UNDERFITTING:
#     bad on both.
# ID: Decision tree mengajukan pertanyaan ya/tidak ("study_hours <= 9.5?"). Tanpa batas,
#     ia terus bertanya sampai setiap baris latih punya jawabannya sendiri. Ia MENGHAFAL:
#     sempurna di train, jelas lebih buruk di test. Selisih itu disebut OVERFITTING.
#     max_depth membatasi jumlah pertanyaan. Terlalu sedikit pertanyaan = UNDERFITTING:
#     buruk di keduanya.
# ---------------------------------------------------------------------------
print("depth  train  test")
for depth in (1, 3, None):
    tree = DecisionTreeRegressor(max_depth=depth, random_state=0)
    tree.fit(X_train, y_train)
    print(depth, round(tree.score(X_train, y_train), 2), round(tree.score(X_test, y_test), 2))
    # 1 0.46 0.38
    # 3 0.76 0.51
    # None 1.0 0.41
# EN: .score() of a regression model gives R2. The exact numbers may differ a little in
#     another scikit-learn version.
# ID: .score() pada model regresi memberi R2. Angka persisnya bisa sedikit berbeda di
#     versi scikit-learn yang lain.


# ---------------------------------------------------------------------------
# 9. Pipeline: scaling + model
# EN: StandardScaler makes z-scores (Topic 17). Which mean and std? Only from the TRAIN
#     set! If you scale before the split, information from the test set leaks into the
#     training: DATA LEAKAGE, and your result looks better than it really is.
#     A PIPELINE does it right automatically: fit() learns the mean and std from the
#     training rows only, and predict() reuses them.
# ID: StandardScaler membuat z-score (Topik 17). Mean dan std dari mana? Hanya dari data
#     TRAIN! Kalau diskalakan sebelum dibagi, informasi dari data test bocor ke training:
#     DATA LEAKAGE, dan hasilmu terlihat lebih bagus dari kenyataan.
#     PIPELINE melakukannya dengan benar secara otomatis: fit() mempelajari mean dan std
#     dari baris latih saja, dan predict() memakainya lagi.
# ---------------------------------------------------------------------------
pipeline = make_pipeline(StandardScaler(), LinearRegression())
pipeline.fit(X_train, y_train)
print(round(pipeline.score(X_test, y_test), 2))         # 0.8
print(list(pipeline.named_steps))                       # ['standardscaler', 'linearregression']
# EN: The score is the same as without scaling: LinearRegression doesn't need it. But
#     now the weights are comparable: the biggest one matters most.
# ID: Skornya sama seperti tanpa skala: LinearRegression tidak membutuhkannya. Tapi
#     sekarang bobotnya bisa dibandingkan: yang terbesar paling berpengaruh.
print(dict(zip(features, pipeline[-1].coef_.round(1).tolist())))  # {'study_hours': 7.2, 'sleep_hours': 1.8, 'attendance': 3.7, 'assignments_done': 1.2}


# ---------------------------------------------------------------------------
# 10. Cross-validation
# EN: One split can be lucky or unlucky. cross_val_score(cv=5) cuts the data into 5 parts
#     and trains 5 times; every part is the test set once. The mean is more trustworthy,
#     and the std shows how much it changes. Use it to COMPARE models.
# ID: Satu pembagian bisa beruntung atau sial. cross_val_score(cv=5) memotong data menjadi
#     5 bagian dan melatih 5 kali; setiap bagian menjadi data test sekali. Rata-ratanya
#     lebih bisa dipercaya, dan std-nya menunjukkan seberapa besar perubahannya. Pakai
#     ini untuk MEMBANDINGKAN model.
# ---------------------------------------------------------------------------
scores = cross_val_score(LinearRegression(), X, y, cv=5)
print(scores.round(2).tolist())                         # [0.73, 0.71, 0.73, 0.76, 0.78]
print(round(scores.mean(), 2), round(scores.std(), 2))  # 0.74 0.02


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
#
# X = habits["study_hours"]          -> ValueError: Expected 2D array, got 1D array.
#                                       Use [["study_hours"]]. / Pakai kurung siku ganda.
# X_train, y_train, X_test, y_test = train_test_split(...)
#                                    -> WRONG ORDER. It is X_train, X_test, y_train, y_test.
#                                       URUTAN SALAH.
# model.predict() before model.fit() -> NotFittedError
# model.score(X_train, y_train) as the final result
#                                    -> that is the practice exam, not the real one.
#                                       itu ujian latihan, bukan ujian sebenarnya.
# "student_id" as a feature          -> only a label. The model can memorise it.
#                                       hanya label. Model bisa menghafalnya.
# missing values in X                -> ValueError: Input X contains NaN. Fill them first (Topic 18).
#                                       Isi dulu (Topik 18).
# ---------------------------------------------------------------------------
