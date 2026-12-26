"""
Topic 28 - Images as Numbers (read this before the project)
Topik 28 - Gambar sebagai Angka (baca ini sebelum proyek)
===========================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. An image is a table of numbers      | Gambar adalah tabel angka
    2. Look at the data                    | Lihat datanya
    3. From image to row                   | Dari gambar ke baris
    4. Three parts: train, check, test     | Tiga bagian: train, check, test
    5. A baseline: the average image       | Baseline: gambar rata-rata
    6. The nearest neighbours              | Tetangga terdekat
    7. How sure is the model?              | Seberapa yakin modelnya?
    8. A model only knows what it has seen | Model hanya tahu yang pernah dilihatnya
    9. Common mistakes                     | Kesalahan umum

Run this file:  python images_basics.py
EN: Needs scikit-learn and matplotlib. The images come with scikit-learn, nothing is downloaded.
    Creates output_digits.png.
ID: Butuh scikit-learn dan matplotlib. Gambarnya sudah ada di scikit-learn, tidak ada yang diunduh.
    Membuat output_digits.png.
"""

try:
    import matplotlib
    import sklearn
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install scikit-learn matplotlib")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install scikit-learn matplotlib")
    raise SystemExit

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from sklearn.datasets import load_digits
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. An image is a table of numbers
# EN: 1797 REAL digits, written by hand by many people and scanned. Every image is 8 x 8 pixels, and
#     every pixel is a number from 0 (paper) to 16 (ink). So all images together are one array with
#     three dimensions: (images, rows, columns).
# ID: 1797 angka ASLI, ditulis tangan oleh banyak orang lalu dipindai. Setiap gambar berukuran 8 x 8
#     piksel, dan setiap piksel adalah angka dari 0 (kertas) sampai 16 (tinta). Jadi semua gambar
#     bersama-sama adalah satu array tiga dimensi: (gambar, baris, kolom).
# ---------------------------------------------------------------------------
digits = load_digits()
images = digits.images
y = digits.target
print(images.shape, y.shape)                            # (1797, 8, 8) (1797,)
print(images[0].astype(int))
# [[ 0  0  5 13  9  1  0  0]
#  [ 0  0 13 15 10 15  5  0]
#  [ 0  3 15  2  0 11  8  0]
#  [ 0  4 12  0  0  8  8  0]
#  [ 0  5  8  0  0  9  8  0]
#  [ 0  4 11  0  1 12  7  0]
#  [ 0  2 14  5 10 12  0  0]
#  [ 0  0  6 13 10  0  0  0]]
print("This is a", y[0])                                # This is a 0


# ---------------------------------------------------------------------------
# 2. Look at the data
# EN: imshow draws a 2D array as an image. ALWAYS look at your images before you train anything:
#     you will find cut-off, tilted and unreadable ones.
# ID: imshow menggambar array 2D sebagai gambar. SELALU lihat gambarmu sebelum melatih apa pun: kamu
#     akan menemukan yang terpotong, miring, dan tidak terbaca.
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(2, 5)
for number, ax in enumerate(axes.ravel()):          # ravel(): from a 2 x 5 table to a row of 10
    ax.imshow(images[number], cmap="gray_r")        # gray_r: 0 is white / 0 berwarna putih
    ax.set_title(f"y = {y[number]}")
    ax.axis("off")
fig.savefig(HERE / "output_digits.png")
plt.close(fig)
print(np.bincount(y).tolist())                          # [178, 182, 177, 183, 181, 182, 181, 179, 174, 180]
# EN: bincount counts how often 0, 1, 2, ... occur: about 180 images for every digit.
# ID: bincount menghitung berapa kali 0, 1, 2, ... muncul: sekitar 180 gambar untuk setiap angka.


# ---------------------------------------------------------------------------
# 3. From image to row
# EN: Our models want a table: one row per image, one column per pixel. reshape(len(images), -1) means
#     "keep the number of images, and work out the rest": 8 * 8 = 64. We also divide by 16, so every
#     pixel is between 0 and 1.
# ID: Model kita butuh tabel: satu baris per gambar, satu kolom per piksel. reshape(len(images), -1)
#     artinya "pertahankan jumlah gambar, hitung sendiri sisanya": 8 * 8 = 64. Kita juga membagi
#     dengan 16, supaya setiap piksel bernilai antara 0 dan 1.
# ---------------------------------------------------------------------------
X = images.reshape(len(images), -1) / 16
print(X.shape, X.min(), X.max())                        # (1797, 64) 0.0 1.0
print(X[0].reshape(8, 8).shape)                         # (8, 8)


# ---------------------------------------------------------------------------
# 4. Three parts: train, check, test
# EN: You compare five models and take the best one. If you compare them on the TEST part, you pick
#     the model that was luckiest there, and its score is too good to be true. So use three parts:
#         train   60%   the models learn from this
#         check   20%   you compare models and settings with this (also called "validation")
#         test    20%   you use it ONCE, at the very end, for the honest score
# ID: Kamu membandingkan lima model lalu mengambil yang terbaik. Kalau membandingkannya dengan bagian
#     TEST, kamu memilih model yang paling beruntung di sana, dan skornya terlalu bagus untuk
#     dipercaya. Jadi pakai tiga bagian:
#         train   60%   model belajar dari sini
#         check   20%   kamu membandingkan model dan pengaturan di sini (disebut juga "validation")
#         test    20%   dipakai SEKALI, paling akhir, untuk skor yang jujur
# ---------------------------------------------------------------------------
X_train, X_rest, y_train, y_rest = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
X_check, X_test, y_check, y_test = train_test_split(X_rest, y_rest, test_size=0.5, random_state=0, stratify=y_rest)
print(len(X_train), len(X_check), len(X_test))          # 1078 359 360


# ---------------------------------------------------------------------------
# 5. A baseline: the average image
# EN: Average all training images of the 0, of the 1, ... Then a new image gets the digit of the
#     nearest average: exactly step 1 of k-means (Topic 25). With 10 classes, guessing gives only 10%.
# ID: Rata-ratakan semua gambar training angka 0, angka 1, dan seterusnya. Gambar baru lalu mendapat
#     angka dari rata-rata terdekat: persis langkah 1 dari k-means (Topik 25). Dengan 10 kelas,
#     menebak hanya memberi 10%.
# ---------------------------------------------------------------------------
three = X_train[y_train == 3].mean(axis=0)
print((three.reshape(8, 8) * 9).round().astype(int))
# [[0 0 5 8 8 4 0 0]
#  [0 2 7 5 6 7 1 0]
#  [0 1 2 2 7 5 0 0]
#  [0 0 1 5 8 3 0 0]
#  [0 0 1 3 7 6 1 0]
#  [0 0 1 1 2 7 4 0]
#  [0 1 4 4 5 7 3 0]
#  [0 0 5 8 8 5 1 0]]


# ---------------------------------------------------------------------------
# 6. The nearest neighbours
# EN: You know KNN from Topic 21: find the 5 training images that look most like the new one, and let them
#     VOTE. It works very well for small images. There is no real training, the model just remembers everything.
# ID: Kamu sudah kenal KNN dari Topik 21: cari 5 gambar training yang paling mirip dengan gambar baru, lalu
#     biarkan mereka MEMILIH. Cara ini sangat bagus untuk gambar kecil. Tidak ada training sungguhan, modelnya
#     hanya mengingat semuanya.
# ---------------------------------------------------------------------------
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)
print(round(accuracy_score(y_check, model.predict(X_check)), 3))  # 0.992


# ---------------------------------------------------------------------------
# 7. How sure is the model?
# EN: predict_proba gives one column per digit. The highest one is the answer, and its value says how
#     sure the model is. model.classes_ says which digit belongs to which column. A post office would let a
#     person read the letters below 80%.
# ID: predict_proba memberi satu kolom per angka. Yang tertinggi adalah jawabannya, dan nilainya
#     menunjukkan seberapa yakin modelnya. model.classes_ menunjukkan kolom mana milik angka mana. Kantor pos
#     akan meminta manusia membaca surat di bawah 80%.
# ---------------------------------------------------------------------------
chances = model.predict_proba(X_check)
print(chances.shape, model.classes_.tolist())           # (359, 10) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sure = chances.max(axis=1)                          # the highest chance of every row
right = model.predict(X_check) == y_check
for low, high in ((0.0, 0.8), (0.8, 1.01)):
    group = (sure >= low) & (sure < high)
    print(f"sure {low} - {min(high, 1.0)}: {group.sum()} images, {right[group].mean():.2f} correct")
    # sure 0.0 - 0.8: 11 images, 0.91 correct
    # sure 0.8 - 1.0: 348 images, 0.99 correct


# ---------------------------------------------------------------------------
# 8. A model only knows what it has seen
# EN: All images are nicely in the middle. Move every image ONE pixel to the right, and a person sees
#     no difference. The model does! The cure: also train on moved copies. That is called data
#     AUGMENTATION, and you will build it in the project.
# ID: Semua gambar rapi di tengah. Geser setiap gambar SATU piksel ke kanan, dan manusia tidak melihat
#     bedanya. Modelnya melihat! Obatnya: latih juga dengan salinan yang digeser. Itu disebut data
#     AUGMENTATION, dan kamu akan membuatnya di proyek ini.
# ---------------------------------------------------------------------------
moved = np.zeros((len(X_check), 8, 8))
moved[:, :, 1:] = X_check.reshape(-1, 8, 8)[:, :, :-1]      # column 0-6 goes to column 1-7
print(round(accuracy_score(y_check, model.predict(moved.reshape(-1, 64))), 3))  # 0.579


# ---------------------------------------------------------------------------
# 9. Common mistakes / Kesalahan umum
#
# Expected 2D array, got 1D array         -> one image is also a table: X[0:1] or image.reshape(1, -1).
#                                            satu gambar juga tabel: X[0:1] atau image.reshape(1, -1).
# training on 0-16, predicting on 0-1     -> no error, but nonsense. Prepare all images the same way.
#                                            tidak error, tapi asal. Siapkan semua gambar dengan cara sama.
# choosing the model on the test part     -> the score is too good. That's what the check part is for.
#                                            skornya terlalu bagus. Untuk itulah ada bagian check.
# augmenting the check or test part       -> only add moved copies to the TRAINING part.
#                                            tambahkan salinan yang digeser hanya ke bagian TRAINING.
# "98%, so it can read everything"        -> only 8 x 8 images that look like these ones.
#                                            hanya gambar 8 x 8 yang mirip dengan yang ini.
# ---------------------------------------------------------------------------
