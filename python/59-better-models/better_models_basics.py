"""
Topic 59 - Better Models
Topik 59 - Model yang Lebih Baik
================================
EN: Topics covered in this lesson file. Read it before better_models_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum better_models_exercises_unsolved.py.

    1. One test is a coin toss             | Satu tes itu seperti lempar koin
    2. Trying all settings                 | Mencoba semua pengaturan
    3. The third part of the data          | Bagian ketiga dari data
    4. Small weights: ridge                | Bobot kecil: ridge
    5. Stop at the right time              | Berhenti di saat yang tepat
    6. A stump                             | Stump
    7. Boosting: learn what is missing     | Boosting: mempelajari yang masih kurang
    8. Boosting for yes or no              | Boosting untuk ya atau tidak
    9. Stacking: ask several models        | Stacking: bertanya ke beberapa model
   10. The same with scikit-learn          | Hal yang sama dengan scikit-learn
   11. Common mistakes                     | Kesalahan umum

Run this file:  python better_models_basics.py
EN: You need Topic 20. Topic 31 (matrices) and Topic 35 (trees) help. It goes well with a machine learning
    course, because gradient boosting is often the best choice for tables.
ID: Kamu butuh Topik 20. Topik 31 (matriks) dan Topik 35 (pohon) membantu. Cocok sebagai teman kuliah Machine
    Learning, karena gradient boosting sering menjadi pilihan terbaik untuk data tabel.
"""

import itertools

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV


# ---------------------------------------------------------------------------
# 1. One test is a coin toss (cross-validation)
# EN: With one split into training and test data, luck decides which rows are in the test. So split the rows
#     into k groups, called folds. Every fold is the test once, and the other folds are the training data. You
#     get k errors, and their mean is much more reliable. Every row is tested exactly once, always by a model
#     that has never seen it.
# ID: Dengan satu pembagian menjadi data latih dan data tes, keberuntungan menentukan baris mana yang masuk
#     tes. Jadi bagi barisnya menjadi k kelompok, yang disebut fold. Setiap fold menjadi tes satu kali, dan
#     fold lainnya menjadi data latih. Kamu mendapat k error, dan rata-ratanya jauh lebih bisa dipercaya.
#     Setiap baris dites tepat satu kali, selalu oleh model yang belum pernah melihatnya.
# ---------------------------------------------------------------------------
y = np.array([10, 12, 30, 11, 9, 13])
rows = np.arange(6)
for fold in ([0, 3], [1, 4], [2, 5]):
    test = np.isin(rows, fold)                                       # True for the rows in the fold / True untuk baris di fold
    guess = y[~test].mean()                                          # this "model" only knows the mean / "model" ini hanya tahu rata-rata
    print(fold, guess, ((guess - y[test]) ** 2).mean())


# ---------------------------------------------------------------------------
# 2. Trying all settings (grid search)
# EN: How deep should a tree be? Nobody knows, so you try it. itertools.product gives you every combination,
#     the last one changes fastest. Be careful: 3 settings with 5 values each and 5 folds are 5 * 5 * 5 * 5 =
#     625 trainings.
# ID: Seberapa dalam sebuah pohon seharusnya? Tidak ada yang tahu, jadi kamu mencobanya. itertools.product
#     memberimu setiap kombinasi, yang terakhir berubah paling cepat. Hati-hati: 3 pengaturan dengan
#     masing-masing 5 nilai dan 5 fold adalah 5 * 5 * 5 * 5 = 625 kali latihan.
# ---------------------------------------------------------------------------
options = {"depth": [1, 2], "rate": [0.1, 0.5]}
for values in itertools.product(*options.values()):
    print(dict(zip(options, values)))


# ---------------------------------------------------------------------------
# 3. The third part of the data
# EN: If you try 625 settings, one of them looks good by luck. So its error is too optimistic. Keep one more
#     part of the data that you use only once, at the very end: choose the settings with cross-validation on
#     the training data, then measure the winner on the test data. After that, don't change anything any more.
# ID: Kalau kamu mencoba 625 pengaturan, salah satunya terlihat bagus karena beruntung. Jadi error-nya terlalu
#     optimis. Simpan satu bagian data lagi yang hanya kamu pakai sekali, di paling akhir: pilih pengaturan
#     dengan cross-validation pada data latih, lalu ukur pemenangnya pada data tes. Setelah itu, jangan
#     mengubah apa pun lagi.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 4. Small weights (ridge regression)
# EN: Two columns say almost the same, for example height in cm and height in inches. Then a linear model can
#     choose +1000 for one and -1000 for the other, and small changes in the data turn everything upside down.
#     Ridge adds a price for big weights: strength * the sum of the squared weights. With 0 it is the normal
#     linear regression, with a huge strength all weights are almost 0 and every prediction is almost the
#     mean. In the formula, only strength * np.eye(n) is new: it is added to the diagonal. Scale your columns
#     before (Topic 20), otherwise a column in cm is punished differently from one in m.
# ID: Dua kolom mengatakan hal yang hampir sama, misalnya tinggi dalam cm dan tinggi dalam inci. Maka model
#     linear bisa memilih +1000 untuk yang satu dan -1000 untuk yang lain, dan perubahan kecil di data
#     membalikkan semuanya. Ridge menambahkan harga untuk bobot besar: strength * jumlah bobot kuadrat. Dengan
#     0 itu regresi linear biasa, dengan strength yang sangat besar semua bobot hampir 0 dan setiap prediksi
#     hampir sama dengan rata-rata. Di rumusnya hanya strength * np.eye(n) yang baru: ditambahkan ke diagonal.
#     Samakan skala kolommu dulu (Topik 20), kalau tidak, kolom dalam cm dihukum berbeda dari kolom dalam m.
# ---------------------------------------------------------------------------
print(np.array([[4.0, 2.0], [2.0, 3.0]]) + 10 * np.eye(2))
X = np.array([[1.0, 1.01], [2.0, 1.99], [3.0, 3.02], [4.0, 3.98]])   # two columns, almost the same / dua kolom yang hampir sama
goal = np.array([2.1, 3.9, 6.2, 7.8])
for strength in (0.000001, 0.1, 10):
    print(strength, Ridge(alpha=strength).fit(X, goal).coef_.round(2))


# ---------------------------------------------------------------------------
# 5. Stop at the right time (early stopping)
# EN: A model that trains in rounds gets better and better on the training data. On new data it first gets
#     better, then worse, because it begins to learn by heart. So measure the error on new data after every
#     round. If it hasn't reached a new lowest value for some rounds, stop, and use the best round. The number
#     of rounds that you wait is called patience.
# ID: Model yang berlatih dalam putaran menjadi makin baik di data latih. Di data baru ia awalnya membaik,
#     lalu memburuk, karena mulai menghafal. Jadi ukur error pada data baru setelah setiap putaran. Kalau
#     selama beberapa putaran tidak ada nilai terendah baru, berhenti, dan pakai putaran terbaik. Jumlah
#     putaran yang kamu tunggu disebut patience (kesabaran).
# ---------------------------------------------------------------------------
lowest = None
for number, error in enumerate([9, 7, 8, 7.5], start=1):
    if lowest is None or error < lowest:
        lowest = error
        print("round", number, "is the best so far:", error)


# ---------------------------------------------------------------------------
# 6. A stump
# EN: A stump is a tree with only one question. For numbers, the answer of a side is the mean of its rows,
#     because the mean has the lowest squared error. np.unique returns the sorted different values, and the
#     possible limits are halfway between two neighbors. np.where chooses between two answers for every row at
#     once.
# ID: Stump adalah pohon dengan hanya satu pertanyaan. Untuk angka, jawaban sebuah sisi adalah rata-rata
#     barisnya, karena rata-rata punya error kuadrat terendah. np.unique mengembalikan nilai-nilai berbeda
#     yang terurut, dan limit yang mungkin ada di tengah dua tetangga. np.where memilih di antara dua jawaban
#     untuk semua baris sekaligus.
# ---------------------------------------------------------------------------
hours = np.array([1, 8, 2, 2])
marks = np.array([50, 90, 60, 58])
values = np.unique(hours)
print(values, (values[:-1] + values[1:]) / 2)           # [1 2 8] [1.5 5. ]
yes = hours <= 5.0
print(np.where(yes, marks[yes].mean(), marks[~yes].mean()))  # [56. 90. 56. 56.]


# ---------------------------------------------------------------------------
# 7. Boosting: learn what is missing
# EN: One stump is a weak model. But a second one can learn what the first one got wrong, a third one what is
#     still wrong after that, and so on. Every stump only corrects a little: its answer is multiplied by the
#     rate, for example 0.1. Small steps need more rounds, but they usually give a better model. A random
#     forest (Topic 35) asks many big trees at the same time and takes the mean. Boosting builds many small
#     trees one after the other, and adds them up.
# ID: Satu stump adalah model yang lemah. Tapi yang kedua bisa mempelajari kesalahan yang pertama, yang ketiga
#     mempelajari apa yang masih salah setelah itu, dan seterusnya. Setiap stump hanya mengoreksi sedikit:
#     jawabannya dikalikan rate, misalnya 0.1. Langkah kecil butuh lebih banyak putaran, tapi biasanya
#     menghasilkan model yang lebih baik. Random forest (Topik 35) bertanya ke banyak pohon besar sekaligus
#     dan mengambil rata-ratanya. Boosting membuat banyak pohon kecil satu per satu, lalu menjumlahkannya.
# ---------------------------------------------------------------------------
now = np.full(4, marks.mean())
for number in range(3):
    missing = marks - now
    print(now.round(1), "missing / kurang:", missing.round(1))
    now = now + 0.5 * np.where(yes, missing[yes].mean(), missing[~yes].mean())


# ---------------------------------------------------------------------------
# 8. Boosting for yes or no
# EN: Now the model adds up a score, and 1 / (1 + e ** -score) turns it into a chance between 0 and 1 (Topic
#     21). What is missing is label - chance: +0.3 for a 1 with the chance 0.7. A step in the score changes
#     the chance a lot near 0.5, but only a little near 0 and 1. chance * (1 - chance) says how much, so you
#     divide by it.
# ID: Sekarang modelnya menjumlahkan sebuah skor, dan 1 / (1 + e ** -skor) mengubahnya menjadi peluang antara
#     0 dan 1 (Topik 21). Yang kurang adalah label - peluang: +0.3 untuk label 1 dengan peluang 0.7. Satu
#     langkah di skor sangat mengubah peluang di dekat 0.5, tapi hanya sedikit di dekat 0 dan 1. chance * (1 -
#     chance) menyatakan seberapa besar, jadi kamu membagi dengan angka itu.
# ---------------------------------------------------------------------------
chance = np.array([0.5, 0.9, 0.99])
print((chance * (1 - chance)).round(4), np.log(0.75 / (1 - 0.75)).round(3))  # [0.25   0.09   0.0099] 1.099


# ---------------------------------------------------------------------------
# 9. Stacking: ask several models
# EN: Two different models make different mistakes. A small second model can learn how much to trust each of
#     them. It must not learn from predictions for rows that the first models already know, otherwise it
#     trusts the one that is best at learning by heart. So every row gets its prediction from a version that
#     was trained without it, as in part 1.
# ID: Dua model yang berbeda membuat kesalahan yang berbeda. Model kedua yang kecil bisa belajar seberapa
#     besar ia mempercayai masing-masing. Ia tidak boleh belajar dari prediksi untuk baris yang sudah dikenal
#     model pertama, kalau tidak, ia mempercayai yang paling pandai menghafal. Jadi setiap baris mendapat
#     prediksi dari versi yang dilatih tanpa baris itu, seperti di bagian 1.
# ---------------------------------------------------------------------------
print(np.column_stack([np.array([1.0, 2.0]), np.array([7.0, 8.0])]))


# ---------------------------------------------------------------------------
# 10. The same with scikit-learn
# EN: In a real project you don't write this yourself. GridSearchCV does parts 1 and 2 together. Its scores
#     are "higher is better", so the error has a minus. best_params_ contains the best settings, and the
#     object itself is a model that was trained again with all rows.
# ID: Di proyek sungguhan kamu tidak menulis ini sendiri. GridSearchCV mengerjakan bagian 1 dan 2 sekaligus.
#     Skornya "makin tinggi makin baik", jadi error-nya memakai tanda minus. best_params_ berisi pengaturan
#     terbaik, dan objeknya sendiri adalah model yang sudah dilatih lagi dengan semua baris.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(0)
X = rng.uniform(0, 10, (120, 2))
goal = np.sin(X[:, 0]) * 10 + X[:, 1] + rng.normal(0, 1, 120)
search = GridSearchCV(GradientBoostingRegressor(random_state=0), {"max_depth": [1, 3], "learning_rate": [0.1, 0.5]}, cv=5, scoring="neg_mean_squared_error")
search.fit(X, goal)
print(search.best_params_, round(-search.best_score_, 2))


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Scaling or filling gaps with ALL rows before cross-validation. Then every fold has already seen the
#     test. Put these steps into a Pipeline (Topic 22).
#     - Reporting the best error of a grid search as the result. Use the test data that nobody has touched.
#     - Rows that belong together (the same student, the same day) in different folds. Keep them in the same fold.
#     - Shuffling data over time. For a forecast, the test must lie after the training data (Topic 41).
#     - Trying 100 settings before you have a simple model to compare with. Begin with the mean, then a linear model.
# ID: - Menyamakan skala atau mengisi data kosong dengan SEMUA baris sebelum cross-validation. Maka setiap
#     fold sudah melihat tesnya. Masukkan langkah-langkah ini ke Pipeline (Topik 22).
#     - Melaporkan error terbaik dari grid search sebagai hasil akhir. Pakai data tes yang belum disentuh siapa pun.
#     - Baris yang saling terkait (mahasiswa yang sama, hari yang sama) di fold yang berbeda. Simpan di fold
#       yang sama.
#     - Mengacak data yang berurutan waktu. Untuk peramalan, tesnya harus terletak setelah data latih (Topik 41).
#     - Mencoba 100 pengaturan sebelum punya model sederhana sebagai pembanding. Mulai dari rata-rata, lalu
#       model linear.
# ---------------------------------------------------------------------------
