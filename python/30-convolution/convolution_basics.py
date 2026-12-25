"""
Topic 30 - How a CNN Sees
Topik 30 - Cara CNN Melihat
===========================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Why not a normal network?           | Kenapa bukan network biasa?
    2. A kernel: a small window of weights | Kernel: jendela kecil berisi bobot
    3. Slide it: convolution               | Geser: konvolusi
    4. What a kernel sees in a real digit  | Yang dilihat kernel di angka asli
    5. Padding and stride                  | Padding dan stride
    6. Max pooling                         | Max pooling
    7. Many kernels, many channels         | Banyak kernel, banyak channel
    8. The complete CNN and softmax        | CNN lengkap dan softmax
    9. Read a Keras model                  | Membaca model Keras
   10. Where do the kernels come from?     | Dari mana kernel-nya berasal?
   11. Common mistakes                     | Kesalahan umum

Run this file:  python convolution_basics.py
EN: Needs NumPy and scikit-learn (only for the digit images). Read Topic 27 and 28 first.
ID: Butuh NumPy dan scikit-learn (hanya untuk gambar angkanya). Baca Topik 27 dan 28 dulu.
"""

try:
    import numpy as np
    from sklearn.datasets import load_digits
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy scikit-learn")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy scikit-learn")
    raise SystemExit


# ---------------------------------------------------------------------------
# 1. Why not a normal network?
# EN: In Topic 27 every neuron had one weight for EVERY input. A small photo of 150 x 150 pixels in
#     color has 67500 numbers, so one layer of 128 neurons already needs millions of weights. And it
#     learns every position separately: a cat in the left corner says nothing about a cat on the
#     right. A CNN (convolutional neural network) solves both problems with one idea: a small window
#     that slides over the image and uses THE SAME few weights everywhere.
# ID: Di Topik 27, setiap neuron punya satu bobot untuk SETIAP input. Foto kecil berwarna 150 x 150
#     piksel berisi 67500 angka, jadi satu layer berisi 128 neuron sudah butuh jutaan bobot. Ia juga
#     mempelajari setiap posisi secara terpisah: kucing di pojok kiri tidak membantu mengenali kucing
#     di kanan. CNN (convolutional neural network) menyelesaikan keduanya dengan satu ide: jendela
#     kecil yang bergeser di atas gambar dan memakai BEBERAPA BOBOT YANG SAMA di mana-mana.
# ---------------------------------------------------------------------------
inputs = 150 * 150 * 3
print("normal layer:", (inputs + 1) * 128, "weights")   # normal layer: 8640128 weights
print("32 kernels of 3 x 3:", (3 * 3 * 3 + 1) * 32, "weights")  # 32 kernels of 3 x 3: 896 weights


# ---------------------------------------------------------------------------
# 2. A kernel: a small window of weights
# EN: A kernel (or filter) is a small table of weights, usually 3 x 3. Put it on a part of the image
#     of the same size, multiply each pixel by the weight above it, and add everything up. One number
#     comes out: the SCORE. This is one neuron that looks at only 9 pixels.
#     The kernel below gives a high score where the left side is bright and the right side is dark.
# ID: Kernel (atau filter) adalah tabel kecil berisi bobot, biasanya 3 x 3. Letakkan di atas bagian
#     gambar yang seukuran, kalikan setiap piksel dengan bobot di atasnya, lalu jumlahkan semuanya.
#     Hasilnya satu angka: SKOR. Ini adalah satu neuron yang hanya melihat 9 piksel.
#     Kernel di bawah memberi skor tinggi kalau sisi kirinya terang dan sisi kanannya gelap.
# ---------------------------------------------------------------------------
kernel = np.array([[1, 0, -1],
                   [1, 0, -1],
                   [1, 0, -1]])
bright_left = np.array([[9, 5, 0], [9, 5, 0], [9, 5, 0]])
all_the_same = np.array([[7, 7, 7], [7, 7, 7], [7, 7, 7]])
print((bright_left * kernel).sum())                     # 27
print((all_the_same * kernel).sum())                    # 0
print((bright_left[:, ::-1] * kernel).sum())            # -27
# EN: High = "this is my pattern", 0 = "nothing here", negative = "exactly the opposite".
# ID: Tinggi = "ini polaku", 0 = "tidak ada apa-apa", negatif = "justru kebalikannya".


# ---------------------------------------------------------------------------
# 3. Slide it: convolution
# EN: Now do the same at every position: row 0, column 0, 1, 2, ...; row 1, column 0, 1, 2, ...
#     All scores together form a new, slightly smaller image: the FEATURE MAP. It shows WHERE the
#     pattern is. The image below is dark with a bright vertical bar in the middle.
# ID: Sekarang lakukan hal yang sama di setiap posisi: baris 0, kolom 0, 1, 2, ...; baris 1, kolom
#     0, 1, 2, ... Semua skor bersama-sama membentuk gambar baru yang sedikit lebih kecil: FEATURE
#     MAP. Isinya menunjukkan DI MANA polanya berada. Gambar di bawah gelap, dengan garis tegak
#     terang di tengah.
# ---------------------------------------------------------------------------
image = np.array([[0, 0, 1, 1, 0, 0]] * 4)
print(image)
# [[0 0 1 1 0 0]
#  [0 0 1 1 0 0]
#  [0 0 1 1 0 0]
#  [0 0 1 1 0 0]]
for column in range(4):                                     # row 0, four positions / empat posisi
    window = image[0:3, column:column + 3]
    print("column", column, "score", (window * kernel).sum())
    # column 0 score -3
    # column 1 score -3
    # column 2 score 3
    # column 3 score 3
# EN: -3 at the left edge of the bar (dark to bright), 3 at the right edge (bright to dark).
#     In mathematics, "convolution" flips the kernel first. Neural networks don't do that.
# ID: -3 di tepi kiri garis (gelap ke terang), 3 di tepi kanan (terang ke gelap).
#     Dalam matematika, "konvolusi" membalik kernel dulu. Neural network tidak melakukannya.


# ---------------------------------------------------------------------------
# 4. What a kernel sees in a real digit
# EN: Two kernels on a scanned 7 (Topic 28). After the convolution comes ReLU: negative scores become
#     0, only the hits stay. "#" is a strong hit. One kernel finds the lower edge of strokes that lie
#     flat, the other one the right edge of strokes that stand up.
# ID: Dua kernel pada angka 7 hasil pindaian (Topik 28). Setelah konvolusi ada ReLU: skor negatif
#     menjadi 0, hanya yang cocok yang tersisa. "#" berarti sangat cocok. Satu kernel menemukan tepi
#     bawah goresan mendatar, yang lain menemukan tepi kanan goresan tegak.
# ---------------------------------------------------------------------------
seven = load_digits().images[7] / 16


def to_text(table, strong):
    """A 2D array as text: # strong, + weak. / Array 2D sebagai teks: # kuat, + lemah."""
    lines = []
    for row in table:
        lines.append("".join("#" if value >= strong else "+" if value >= strong / 2 else "." for value in row))
    return "\n".join(lines)


print(to_text(seven, 0.7))
# ..++###.
# ..++.+#.
# ....+#..
# ..++##+.
# ..+##...
# ...#....
# ..+#....
# ..#.....
for name, weights in (("lower edge", kernel.T), ("right edge", kernel)):
    hits = np.zeros((6, 6))
    for row, column in np.ndindex(6, 6):
        hits[row, column] = max(0, (seven[row:row + 3, column:column + 3] * weights).sum())
    print(name + "\n" + to_text(hits, 1.5))
    # lower edge
    # .+++++
    # ......
    # ......
    # +..+#+
    # ..+++.
    # ...+..
    # right edge
    # .....#
    # .....#
    # ....##
    # ...+#+
    # ...#+.
    # ..+#..


# ---------------------------------------------------------------------------
# 5. Padding and stride
# EN: A 3 x 3 window fits only 6 times into 8 pixels, so the image shrinks. Two knobs:
#         PADDING = a border of zeros around the image. With 1 pixel around it, 8 stays 8.
#         STRIDE  = how far the window jumps. With stride 2 the result is half as big.
#     new size = (size + 2 * padding - kernel) // stride + 1
# ID: Jendela 3 x 3 hanya muat 6 kali di 8 piksel, jadi gambarnya mengecil. Ada dua tombol:
#         PADDING = pinggiran berisi nol di sekeliling gambar. Dengan 1 piksel, 8 tetap 8.
#         STRIDE  = seberapa jauh jendelanya melompat. Dengan stride 2, hasilnya setengahnya.
#     ukuran baru = (ukuran + 2 * padding - kernel) // stride + 1
# ---------------------------------------------------------------------------
for size, padding, stride in ((8, 0, 1), (8, 1, 1), (8, 1, 2), (150, 0, 1)):
    print(size, "->", (size + 2 * padding - 3) // stride + 1, f"(padding {padding}, stride {stride})")
    # 8 -> 6 (padding 0, stride 1)
    # 8 -> 8 (padding 1, stride 1)
    # 8 -> 4 (padding 1, stride 2)
    # 150 -> 148 (padding 0, stride 1)


# ---------------------------------------------------------------------------
# 6. Max pooling
# EN: Cut the feature map into blocks of 2 x 2 and keep only the biggest number of each block. The map
#     becomes half as wide and half as high. "The pattern is SOMEWHERE in this block" is enough, so a
#     small shift of the image matters less. Pooling has no weights, there is nothing to learn.
# ID: Potong feature map menjadi blok 2 x 2 dan simpan hanya angka terbesar dari setiap blok. Lebar dan
#     tingginya menjadi setengah. "Polanya ada DI SUATU TEMPAT di blok ini" sudah cukup, jadi sedikit
#     pergeseran gambar tidak terlalu berpengaruh. Pooling tidak punya bobot, tidak ada yang dipelajari.
# ---------------------------------------------------------------------------
hits = np.array([[0, 3, 0, 0],
                 [0, 1, 0, 2],
                 [5, 0, 0, 0],
                 [0, 0, 0, 0]])
print(hits[0:2, 0:2].max(), hits[0:2, 2:4].max())       # 3 2
print(hits[2:4, 0:2].max(), hits[2:4, 2:4].max())       # 5 0


# ---------------------------------------------------------------------------
# 7. Many kernels, many channels
# EN: One kernel finds one pattern, so a layer has many: 32 kernels give 32 feature maps. A color image
#     has 3 CHANNELS (red, green, blue), so its shape is (rows, columns, 3), and every kernel has 3
#     layers too. The next layer sees 32 channels, so there each kernel is 3 x 3 x 32.
#         weights = (kernel * kernel * channels in + 1) * number of kernels        (+ 1 = the bias)
#     The first layer finds edges, the next one combines edges into corners and curves, later ones
#     find eyes, wheels, letters, ...
# ID: Satu kernel menemukan satu pola, jadi sebuah layer punya banyak: 32 kernel menghasilkan 32 feature
#     map. Gambar berwarna punya 3 CHANNEL (merah, hijau, biru), jadi bentuknya (baris, kolom, 3), dan
#     setiap kernel juga punya 3 lapis. Layer berikutnya melihat 32 channel, jadi di sana setiap
#     kernel berukuran 3 x 3 x 32. Rumus jumlah bobotnya ada di atas (+ 1 = bias).
#     Layer pertama menemukan tepi, layer berikutnya menggabungkan tepi menjadi sudut dan lengkungan,
#     layer-layer selanjutnya menemukan mata, roda, huruf, ...
# ---------------------------------------------------------------------------
print("layer 1:", (3 * 3 * 3 + 1) * 32)                 # layer 1: 896
print("layer 2:", (3 * 3 * 32 + 1) * 64)                # layer 2: 18496


# ---------------------------------------------------------------------------
# 8. The complete CNN and softmax
# EN: image -> [convolution + ReLU -> pooling], repeated a few times -> flatten (one long row) -> a
#     normal network (Topic 27) -> softmax.
#     With more than two classes, the last layer has one number per class. SOFTMAX turns these numbers
#     into chances that add up to 1: e^z of each, divided by the sum of all e^z. e^1000 is too big for
#     the computer, so subtract the biggest z first: the result stays the same.
# ID: gambar -> [konvolusi + ReLU -> pooling], diulang beberapa kali -> flatten (satu baris panjang) ->
#     network biasa (Topik 27) -> softmax.
#     Kalau kelasnya lebih dari dua, layer terakhir punya satu angka per kelas. SOFTMAX mengubahnya
#     menjadi peluang yang jumlahnya 1: e^z masing-masing, dibagi jumlah semua e^z. e^1000 terlalu besar
#     untuk komputer, jadi kurangi dulu dengan z terbesar: hasilnya tetap sama.
# ---------------------------------------------------------------------------
z = np.array([2.0, 1.0, -1.0])                              # cat, dog, bird / kucing, anjing, burung
print(np.exp(z).round(2), np.exp(z).sum().round(2))     # [7.39 2.72 0.37] 10.48
print((np.exp(z) / np.exp(z).sum()).round(2))           # [0.71 0.26 0.04]
print(np.exp(z - z.max()).round(2))                     # [1.   0.37 0.05]


# ---------------------------------------------------------------------------
# 9. Read a Keras model
# EN: Keras is a popular library for deep learning. You don't need it here, but you can read it now:
#         Conv2D(32, (3, 3), activation="relu")     32 kernels of 3 x 3, no padding, stride 1
#         Conv2D(32, (3, 3), padding="same")        with a border, so the size stays the same
#         MaxPooling2D((2, 2))                      keeps the biggest of every 2 x 2 block
#         Flatten()                                 one long row
#         Dense(128, activation="relu")             a normal layer with 128 neurons
#         Dropout(0.5)                              switches off half of the inputs at random, but only
#                                                   during training: against overfitting
#         Dense(10, activation="softmax")           one chance per class
#     model.summary() prints the shape and the number of weights of every layer. By hand, for an image
#     of (28, 28, 1), 32 kernels of 3 x 3, pooling 2 x 2, flatten and 10 classes:
# ID: Keras adalah library populer untuk deep learning. Kamu tidak membutuhkannya di sini, tapi sekarang
#     kamu bisa membacanya (lihat di atas): 32 kernel 3 x 3 tanpa padding dengan stride 1; "same" berarti
#     diberi pinggiran supaya ukurannya tetap; ambil yang terbesar dari setiap blok 2 x 2; satu baris
#     panjang; layer biasa berisi 128 neuron; Dropout mematikan setengah input secara acak, tapi hanya
#     saat training, untuk melawan overfitting; dan satu peluang per kelas.
#     model.summary() mencetak bentuk dan jumlah bobot setiap layer. Dihitung manual, untuk gambar
#     (28, 28, 1), 32 kernel 3 x 3, pooling 2 x 2, flatten, dan 10 kelas:
# ---------------------------------------------------------------------------
print("conv   ", (26, 26, 32), (3 * 3 * 1 + 1) * 32)    # conv    (26, 26, 32) 320
print("pool   ", (13, 13, 32), 0)                       # pool    (13, 13, 32) 0
print("flatten", (13 * 13 * 32,), 0)                    # flatten (5408,) 0
print("dense  ", (10,), (13 * 13 * 32 + 1) * 10)        # dense   (10,) 54090
# EN: Surprise: almost all weights are in the last, normal layer, not in the convolution.
# ID: Kejutan: hampir semua bobot ada di layer biasa yang terakhir, bukan di konvolusi.


# ---------------------------------------------------------------------------
# 10. Where do the kernels come from?
# EN: Nobody designs them. They start random (or zero) and are LEARNED with gradient descent, like every
#     weight. How much should the weight at row i, column j of the kernel change? While the kernel
#     slides, this weight meets many pixels. So:
#         slope = 2 * mean(error * the pixels that this weight met)
#     This is the rule of Topic 19 again: 2 * mean(error * x). In an image with 4 columns and a kernel
#     with 3 columns there are 2 positions; the weight in column 0 meets pixels 0 and 1, the weight in
#     column 2 meets pixels 2 and 3. Below, one row, to keep it small. The network never sees the
#     secret kernel, only the image and the wanted feature map.
# ID: Tidak ada yang merancangnya. Kernel dimulai dari acak (atau nol) lalu DIPELAJARI dengan gradient
#     descent, seperti semua bobot. Seberapa banyak bobot di baris i, kolom j harus berubah? Selama
#     kernel bergeser, bobot ini bertemu banyak piksel. Rumusnya ada di atas: kemiringan = 2 * rata-rata
#     dari (error * piksel yang ditemui bobot itu). Ini aturan Topik 19 lagi: 2 * mean(error * x).
#     Di gambar dengan 4 kolom dan kernel 3 kolom ada 2 posisi; bobot di kolom 0 bertemu piksel 0 dan 1,
#     bobot di kolom 2 bertemu piksel 2 dan 3. Di bawah hanya satu baris supaya ringkas. Network tidak
#     pernah melihat kernel rahasianya, hanya gambar dan feature map yang diinginkan.
# ---------------------------------------------------------------------------
row = np.array([0.0, 1.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0])
secret = np.array([1.0, 0.0, -1.0])
wanted = np.array([(row[p:p + 3] * secret).sum() for p in range(6)])
learned = np.zeros(3)
for epoch in range(200):
    error = np.array([(row[p:p + 3] * learned).sum() for p in range(6)]) - wanted
    slopes = np.array([2 * np.mean(error * row[j:j + 6]) for j in range(3)])
    learned = learned - 0.5 * slopes
print(wanted)                                           # [-1.  1.  1. -1.  0.  1.]
print(learned.round(2) + 0)                             # [ 1.  0. -1.]


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
# EN: - Forgetting the channel dimension: Keras wants (images, rows, columns, channels), also for gray
#       images: images.reshape(-1, 28, 28, 1).
#     - Pixels from 0 to 255 without dividing by 255: training becomes slow or fails.
#     - A different size, color order or scaling when predicting than when training.
#     - Too many Conv + pooling layers for a small image: nothing is left of it.
#     - Judging the model on the training images. A CNN has enough weights to learn them by heart.
# ID: - Lupa dimensi channel: Keras meminta (gambar, baris, kolom, channel), juga untuk gambar
#       hitam-putih: images.reshape(-1, 28, 28, 1).
#     - Piksel 0 sampai 255 tidak dibagi 255: training menjadi lambat atau gagal.
#     - Ukuran, urutan warna, atau skala saat memprediksi berbeda dari saat training.
#     - Terlalu banyak layer Conv + pooling untuk gambar kecil: gambarnya habis.
#     - Menilai model dengan gambar training. Bobot CNN cukup banyak untuk menghafalnya.
# ---------------------------------------------------------------------------
print(np.zeros((5, 28, 28)).reshape(-1, 28, 28, 1).shape)  # (5, 28, 28, 1)
