"""
Topic 19 - Gradient Descent: How a Model Learns
Topik 19 - Gradient Descent: Cara Sebuah Model Belajar
======================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. A model is a function with knobs      | Model adalah fungsi dengan tombol putar
    2. The loss: how wrong are we?           | Loss: seberapa salah kita?
    3. Slope: which way is down?             | Kemiringan: ke mana arah turun?
    4. Gradient descent in one dimension     | Gradient descent satu dimensi
    5. The learning rate                     | Learning rate
    6. The gradients of w and b              | Gradien dari w dan b
    7. The training loop                     | Loop training
    8. Several features with @               | Beberapa fitur dengan @
    9. Why scaling matters                   | Kenapa skala itu penting
   10. Common mistakes                       | Kesalahan umum

Run this file:  python gradient_descent_basics.py
EN: Only NumPy is needed. No calculus needed: the slopes are measured first, the
    formulas come after. This idea trains EVERY neural network, including the CNN
    you may have used in a course. Go slowly here; it pays off.
ID: Hanya butuh NumPy. Tidak perlu kalkulus: kemiringannya diukur dulu, rumusnya
    menyusul. Ide ini melatih SEMUA neural network, termasuk CNN yang mungkin
    pernah kamu pakai di kursus. Pelan-pelan saja di sini, hasilnya sepadan.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError:
    print("NumPy or pandas is not installed. Run: python -m pip install numpy pandas")
    print("NumPy atau pandas belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit


# ---------------------------------------------------------------------------
# 1. A model is a function with knobs
# EN: We want to predict a score from study hours. The simplest model is a line:
#         prediction = w * x + b
#     w (weight) = points per extra hour, b (bias) = the score at 0 hours.
#     w and b are the PARAMETERS: knobs we can turn. TRAINING = finding good
#     values for them. A big neural network is the same, with millions of knobs.
# ID: Kita ingin memprediksi nilai dari jam belajar. Model paling sederhana adalah
#     garis: prediksi = w * x + b. w (weight/bobot) = tambahan poin per jam,
#     b (bias) = nilai saat 0 jam. w dan b adalah PARAMETER: tombol yang bisa
#     diputar. TRAINING = mencari nilai yang bagus untuk keduanya. Neural network
#     besar sama saja, hanya tombolnya jutaan.
# ---------------------------------------------------------------------------
hours = np.array([1.0, 2.0, 3.0, 4.0])
score = np.array([52.0, 54.0, 56.0, 58.0])      # secretly / diam-diam: 2 * hours + 50

print((10 * hours + 20).tolist())                       # [30.0, 40.0, 50.0, 60.0]
print((2 * hours + 50).tolist())                        # [52.0, 54.0, 56.0, 58.0]


# ---------------------------------------------------------------------------
# 2. The loss: how wrong are we?
# EN: error = prediction - real value. We need ONE number for all rows:
#         MSE = mean of the squared errors
#     Squaring makes every error positive and punishes big mistakes extra.
#     MSE 0 = perfect. Training = turn the knobs until the loss is small.
# ID: error = prediksi - nilai sebenarnya. Kita butuh SATU angka untuk semua baris:
#         MSE = rata-rata dari error yang dikuadratkan
#     Kuadrat membuat semua error positif dan menghukum kesalahan besar lebih berat.
#     MSE 0 = sempurna. Training = memutar tombol sampai loss-nya kecil.
# ---------------------------------------------------------------------------
error = (10 * hours + 20) - score
print(error.tolist())                                   # [-22.0, -14.0, -6.0, 2.0]
print((error ** 2).mean())                              # 180.0
print((((2 * hours + 50) - score) ** 2).mean())         # 0.0


# ---------------------------------------------------------------------------
# 3. Slope: which way is down?
# EN: Take f(x) = (x - 3)^2. It looks like a valley with the lowest point at x = 3.
#     Imagine standing in the valley in thick fog. You can't see the bottom, but
#     you feel the SLOPE under your feet. Measure it: step a tiny bit (h) to both
#     sides and compare the heights:
#         slope = (f(x + h) - f(x - h)) / (2 * h)
#     Positive slope: the ground rises to the right, so go LEFT.
#     Negative slope: go RIGHT. Slope 0: you are at the bottom.
#     (In calculus this slope is called the derivative / turunan. For (x - 3)^2 the
#     exact formula is 2 * (x - 3). Same numbers!)
# ID: Ambil f(x) = (x - 3)^2. Bentuknya lembah dengan titik terendah di x = 3.
#     Bayangkan berdiri di lembah itu saat kabut tebal. Dasarnya tidak kelihatan,
#     tapi KEMIRINGAN di bawah kakimu terasa. Ukur: melangkah sangat kecil (h) ke dua
#     sisi, lalu bandingkan tingginya (rumus di atas).
#     Kemiringan positif: tanah naik ke kanan, jadi pergilah ke KIRI.
#     Kemiringan negatif: pergi ke KANAN. Kemiringan 0: kamu di dasar.
#     (Di kalkulus, kemiringan ini disebut turunan. Untuk (x - 3)^2 rumus
#     tepatnya 2 * (x - 3). Angkanya sama!)
# ---------------------------------------------------------------------------
def valley(x):
    return (x - 3) ** 2


def slope(f, x, h=0.0001):                      # a function as a parameter / fungsi sebagai parameter
    return (f(x + h) - f(x - h)) / (2 * h)


print(round(slope(valley, 5), 4), 2 * (5 - 3))          # 4.0 4
print(round(slope(valley, 0), 4), 2 * (0 - 3))          # -6.0 -6
print(round(slope(valley, 3), 4))                       # 0.0


# ---------------------------------------------------------------------------
# 4. Gradient descent in one dimension
# EN: The whole algorithm is one line, repeated:
#         x = x - learning_rate * slope
#     The MINUS sends you downhill. Steep ground -> big step, almost flat -> small
#     step, so it slows down by itself near the bottom.
# ID: Seluruh algoritmanya satu baris yang diulang:
#         x = x - learning_rate * kemiringan
#     Tanda MINUS membawamu menurun. Curam -> langkah besar, hampir datar -> langkah
#     kecil, jadi ia melambat sendiri saat dekat dasar.
# ---------------------------------------------------------------------------
x = 10.0
for step in range(1, 6):
    x = x - 0.3 * slope(valley, x)
    print(step, round(x, 3), round(valley(x), 3))
    # 1 5.8 7.84
    # 2 4.12 1.254
    # 3 3.448 0.201
    # 4 3.179 0.032
    # 5 3.072 0.005


# ---------------------------------------------------------------------------
# 5. The learning rate
# EN: The learning rate decides how big the steps are:
#         too small  you are still walking tomorrow
#         good       you arrive
#         too big    you jump over the valley, higher every time: DIVERGING
#     If your loss grows or becomes nan, lower the learning rate first.
# ID: Learning rate menentukan besar langkahnya:
#         terlalu kecil  besok kamu masih berjalan
#         pas            kamu sampai
#         terlalu besar  kamu melompati lembah, makin lama makin tinggi: DIVERGEN
#     Kalau loss-mu membesar atau menjadi nan, turunkan dulu learning rate-nya.
# ---------------------------------------------------------------------------
for rate in (0.001, 0.3, 1.1):
    x = 10.0
    for step in range(20):
        x = x - rate * slope(valley, x)
    print(rate, "->", round(x, 2))
    # 0.001 -> 9.73
    # 0.3 -> 3.0
    # 1.1 -> 271.36


# ---------------------------------------------------------------------------
# 6. The gradients of w and b
# EN: Our loss has TWO knobs, so there are two slopes. Together they are called the
#     GRADIENT. The formulas for MSE with prediction = w * x + b:
#         dw = 2 * mean(error * x)
#         db = 2 * mean(error)             with error = prediction - real
#     You don't have to derive them. But don't just believe them either: measure
#     the slope, exactly like in section 3, and compare.
# ID: Loss kita punya DUA tombol, jadi ada dua kemiringan. Bersama-sama disebut
#     GRADIEN. Rumus untuk MSE dengan prediksi = w * x + b ada di atas.
#     Kamu tidak perlu menurunkan rumusnya. Tapi jangan percaya begitu saja: ukur
#     kemiringannya, persis seperti bagian 3, lalu bandingkan.
# ---------------------------------------------------------------------------
w, b = 10.0, 20.0
error = (w * hours + b) - score
dw = 2 * (error * hours).mean()
db = 2 * error.mean()
print(dw, db)                                           # -30.0 -20.0


def loss_for_w(value):                          # only w moves, b stays / hanya w yang bergerak
    return (((value * hours + b) - score) ** 2).mean()


print(round(slope(loss_for_w, w), 4))                   # -30.0


# ---------------------------------------------------------------------------
# 7. The training loop
# EN: Start with w = 0 and b = 0 (we know nothing). Then repeat many times:
#         1. predict   2. calculate the error   3. gradients   4. update w and b
#     One pass over all data = one EPOCH. Calculate BOTH gradients first, then
#     update both. This loop is the heart of every ML training.
# ID: Mulai dengan w = 0 dan b = 0 (kita belum tahu apa-apa). Lalu ulangi berkali-kali:
#         1. prediksi   2. hitung error   3. gradien   4. perbarui w dan b
#     Satu kali melewati semua data = satu EPOCH. Hitung KEDUA gradien dulu, baru
#     perbarui keduanya. Loop ini adalah jantung setiap training ML.
# ---------------------------------------------------------------------------
w, b = 0.0, 0.0
for epoch in range(1, 5001):
    error = (w * hours + b) - score
    dw = 2 * (error * hours).mean()
    db = 2 * error.mean()
    w = w - 0.05 * dw
    b = b - 0.05 * db
    if epoch in (1, 10, 100, 1000, 5000):
        print(epoch, round(w, 3), round(b, 3), round((error ** 2).mean(), 4))
        # 1 14.0 5.5 3030.0
        # 10 14.93 11.983 248.7728
        # 100 5.327 40.218 16.4719
        # 1000 2.0 50.0 0.0
        # 5000 2.0 50.0 0.0
# EN: It found w = 2 and b = 50 by itself. Nobody told it.
# ID: Ia menemukan w = 2 dan b = 50 sendiri. Tidak ada yang memberitahunya.


# ---------------------------------------------------------------------------
# 8. Several features with @
# EN: With 2 features: prediction = w1 * hours + w2 * sleep + b. Put the features in a
#     table X (rows = students) and the weights in an array, then use @ (Topic 14):
#         prediction = X @ weights + b
#         gradient of the weights = 2 * (X.T @ error) / number of rows
#     X.T @ error does "error * column, then sum" for all columns at once.
# ID: Dengan 2 fitur: prediksi = w1 * jam + w2 * tidur + b. Taruh fiturnya di tabel X
#     (baris = mahasiswa) dan bobotnya di sebuah array, lalu pakai @ (Topik 14).
#     Rumusnya ada di atas. X.T @ error mengerjakan "error * kolom, lalu jumlahkan"
#     untuk semua kolom sekaligus.
# ---------------------------------------------------------------------------
X = np.array([[1.0, 8.0], [2.0, 6.0], [3.0, 7.0]])      # hours, sleep / jam belajar, tidur
weights = np.array([2.0, 1.0])
prediction = X @ weights + 50
print(prediction.tolist())                              # [60.0, 60.0, 63.0]
error = prediction - np.array([61.0, 60.0, 63.0])
print((2 * (X.T @ error) / len(X)).round(3).tolist())   # [-0.667, -5.333]


# ---------------------------------------------------------------------------
# 9. Why scaling matters
# EN: Attendance (0-100) is much bigger than study hours (0-25), so its slope is much
#     bigger too. One learning rate can't fit both: the big one explodes or the small
#     one crawls. Solution: standardize every column first (z-score, Topic 17).
#     Use the SAME mean and std for new data: never calculate them again.
# ID: Kehadiran (0-100) jauh lebih besar dari jam belajar (0-25), jadi kemiringannya
#     juga jauh lebih besar. Satu learning rate tidak cocok untuk keduanya: yang besar
#     meledak atau yang kecil merangkak. Solusinya: standardisasi setiap kolom dulu
#     (z-score, Topik 17). Pakai mean dan std yang SAMA untuk data baru: jangan
#     dihitung ulang.
# ---------------------------------------------------------------------------
raw = np.array([[5.0, 60.0], [10.0, 80.0], [15.0, 100.0]])
mean, std = raw.mean(axis=0), raw.std(axis=0)
print(((raw - mean) / std).round(2).tolist())           # [[-1.22, -1.22], [0.0, 0.0], [1.22, 1.22]]
new_student = np.array([[10.0, 100.0]])
print(((new_student - mean) / std).round(2).tolist())   # [[0.0, 1.22]]


# ---------------------------------------------------------------------------
# 10. Common mistakes / Kesalahan umum
#
# w = w + rate * dw            -> uphill! The loss grows. It must be MINUS.
#                                 malah mendaki! Loss membesar. Harus MINUS.
# error = real - prediction    -> the sign flips, so the formulas above are wrong.
#                                 tandanya terbalik, jadi rumus di atas salah.
# w = w - rate * dw
# (new error with new w)
# b = b - rate * db            -> calculate both gradients BEFORE you change anything.
#                                 hitung kedua gradien SEBELUM mengubah apa pun.
# loss is nan or huge          -> learning rate too big, or the features are not scaled.
#                                 learning rate terlalu besar, atau fitur belum diskalakan.
# standardizing new data with its OWN mean
#                              -> the model sees other numbers than in training.
#                                 model melihat angka yang berbeda dari saat training.
# ---------------------------------------------------------------------------
