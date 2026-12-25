"""
Topic 27 - A Neural Network from Scratch
Topik 27 - Neural Network dari Nol
========================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. One neuron                          | Satu neuron
    2. Why one neuron is not enough        | Kenapa satu neuron tidak cukup
    3. Activation functions                | Fungsi aktivasi
    4. Layers are matrices                 | Layer adalah matriks
    5. The forward pass                    | Forward pass
    6. The loss: cross-entropy             | Loss: cross-entropy
    7. The backward pass                   | Backward pass
    8. Is my gradient right?               | Apakah gradienku benar?
    9. Training: XOR solved                | Training: XOR terpecahkan
   10. The same in scikit-learn            | Hal yang sama di scikit-learn
   11. Common mistakes                     | Kesalahan umum

Run this file:  python neural_network_basics.py
EN: Read Topic 19 (gradient descent) and Topic 21 (classification) again first. Section 1-9 use
    only NumPy, section 10 uses scikit-learn.
ID: Baca ulang Topik 19 (gradient descent) dan Topik 21 (klasifikasi) dulu. Bagian 1-9 hanya
    memakai NumPy, bagian 10 memakai scikit-learn.
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import numpy as np
from sklearn.neural_network import MLPClassifier


# ---------------------------------------------------------------------------
# 1. One neuron
# EN: A neuron multiplies every input by a weight, adds a bias, and squeezes the result with an
#     ACTIVATION function. With the sigmoid this is exactly logistic regression (Topic 21).
# ID: Sebuah neuron mengalikan setiap input dengan bobot, menambahkan bias, lalu memampatkan
#     hasilnya dengan fungsi AKTIVASI. Dengan sigmoid, ini persis regresi logistik (Topik 21).
# ---------------------------------------------------------------------------
def sigmoid(z):
    return 1 / (1 + np.exp(-z))


inputs = np.array([2.0, 1.0])
weights = np.array([0.5, -1.0])
bias = 0.3
print(round(float(sigmoid(inputs @ weights + bias)), 3))  # 0.574


# ---------------------------------------------------------------------------
# 2. Why one neuron is not enough
# EN: One neuron can only draw ONE STRAIGHT line between the classes. XOR ("exactly one of the two
#     is 1") can't be separated by one line. Draw the four points on paper and try!
#         1 | 1   0          class 1 lies on one diagonal,
#         0 | 0   1          class 0 on the other one
#             0   1
#     The solution: a HIDDEN LAYER. Its neurons draw several lines, the last neuron combines them.
# ID: Satu neuron hanya bisa menggambar SATU garis LURUS di antara kelas-kelasnya. XOR ("tepat
#     salah satu dari keduanya bernilai 1") tidak bisa dipisahkan oleh satu garis. Gambar empat
#     titiknya di kertas dan coba sendiri!
#     Solusinya: HIDDEN LAYER. Neuron-neuronnya menggambar beberapa garis, lalu neuron terakhir
#     menggabungkannya.
# ---------------------------------------------------------------------------
X = np.array([[0.0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 1, 1, 0])


# ---------------------------------------------------------------------------
# 3. Activation functions
# EN: Without an activation, two layers collapse into one: a line of a line is still a line. ReLU is
#     the most used one in hidden layers: negative -> 0, positive stays. np.maximum compares item by
#     item. The sigmoid is used at the end, to get a probability.
# ID: Tanpa aktivasi, dua layer runtuh menjadi satu: garis dari garis tetaplah garis. ReLU paling
#     sering dipakai di hidden layer: negatif -> 0, positif tetap. np.maximum membandingkan item per
#     item. Sigmoid dipakai di akhir, untuk mendapat peluang.
# ---------------------------------------------------------------------------
def relu(z):
    return np.maximum(0, z)


z = np.array([-2.0, 0.0, 3.0])
print(relu(z).tolist(), sigmoid(z).round(2).tolist())   # [0.0, 0.0, 3.0] [0.12, 0.5, 0.95]


# ---------------------------------------------------------------------------
# 4. Layers are matrices
# EN: Put the weights of all hidden neurons next to each other: one COLUMN per neuron. Then one @
#     calculates the whole layer for all rows. Always check the shapes:
#         X   (4 rows, 2 inputs)  @  W1  (2 inputs, 3 neurons)   ->  (4 rows, 3 neurons)
#         A1  (4 rows, 3 neurons) @  W2  (3 neurons, 1 output)   ->  (4 rows, 1 output)
#     The weights start RANDOM. If all neurons started equal, they would stay equal forever.
# ID: Taruh bobot semua hidden neuron bersebelahan: satu KOLOM per neuron. Lalu satu @ menghitung
#     seluruh layer untuk semua baris. Selalu cek bentuknya (lihat di atas).
#     Bobotnya dimulai ACAK. Kalau semua neuron mulai dengan nilai sama, mereka akan sama selamanya.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(1)
network = {
    "W1": rng.normal(size=(2, 3)), "b1": np.zeros(3),
    "W2": rng.normal(size=(3, 1)), "b2": np.zeros(1),
}
print((X @ network["W1"]).shape)                        # (4, 3)
print(sum(part.size for part in network.values()), "knobs to turn")  # 13 knobs to turn


# ---------------------------------------------------------------------------
# 5. The forward pass
# EN: From the input to the prediction. [:, 0] turns the shape (4, 1) into (4,).
# ID: Dari input ke prediksi. [:, 0] mengubah bentuk (4, 1) menjadi (4,).
# ---------------------------------------------------------------------------
def forward(X, network):
    A1 = relu(X @ network["W1"] + network["b1"])                # hidden layer
    p = sigmoid(A1 @ network["W2"] + network["b2"])[:, 0]       # output: chance of class 1
    return A1, p


A1, p = forward(X, network)
print(A1.shape, p.round(2).tolist())                    # (4, 3) [0.5, 0.67, 0.6, 0.78]
# EN: Not trained yet, so the predictions are nonsense. / ID: Belum dilatih, jadi prediksinya asal.


# ---------------------------------------------------------------------------
# 6. The loss: cross-entropy
# EN: For probabilities we use cross-entropy instead of the squared error. It is small when the
#     network is right, and huge when it is SURE and WRONG:
#         loss = - average of ( log(p) where y is 1, log(1 - p) where y is 0 )
# ID: Untuk peluang, kita memakai cross-entropy, bukan error kuadrat. Nilainya kecil kalau network
#     benar, dan sangat besar kalau ia YAKIN tapi SALAH (rumus di atas).
# ---------------------------------------------------------------------------
def cross_entropy(y, p):
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


one = np.array([1])
for chance in (0.99, 0.5, 0.01):
    print(chance, round(cross_entropy(one, np.array([chance])), 2))
    # 0.99 0.01
    # 0.5 0.69
    # 0.01 4.61


# ---------------------------------------------------------------------------
# 7. The backward pass
# EN: Which way must every knob turn? We go BACK from the output to the input and pass on the blame:
#         1. error at the output      p - y        (sigmoid + cross-entropy give this simple result)
#         2. slope of W2              A1.T @ error (as in Topic 19: input times error)
#         3. blame for each neuron    error @ W2.T (a neuron with a big weight gets more blame)
#         4. through the ReLU         only neurons that were ON (A1 > 0) get blame
#         5. slope of W1              X.T @ blame  (again: input times error)
#     The slope of a bias is the sum of the errors. We divide by the number of rows once, at step 1.
#     This is BACKPROPAGATION. PyTorch does exactly this for you, for any number of layers.
# ID: Ke arah mana setiap tombol harus diputar? Kita berjalan MUNDUR dari output ke input dan
#     meneruskan "kesalahan"-nya:
#         1. error di output          p - y        (sigmoid + cross-entropy memberi hasil sederhana ini)
#         2. kemiringan W2            A1.T @ error (seperti Topik 19: input kali error)
#         3. kesalahan tiap neuron    error @ W2.T (neuron berbobot besar mendapat bagian lebih besar)
#         4. melewati ReLU            hanya neuron yang AKTIF (A1 > 0) yang mendapat bagian
#         5. kemiringan W1            X.T @ blame  (lagi: input kali error)
#     Kemiringan bias adalah jumlah error-nya. Kita membagi dengan jumlah baris sekali saja, di
#     langkah 1. Inilah BACKPROPAGATION. PyTorch melakukan persis ini untukmu, untuk berapa pun layer.
# ---------------------------------------------------------------------------
def backward(X, y, network):
    A1, p = forward(X, network)
    error = (p - y)[:, None] / len(y)           # shape (rows, 1)
    blame = (error @ network["W2"].T) * (A1 > 0)    # shape (rows, neurons)
    return {"W1": X.T @ blame, "b1": blame.sum(axis=0), "W2": A1.T @ error, "b2": error.sum(axis=0)}


slopes = backward(X, y, network)
for name in network:
    print(name, network[name].shape == slopes[name].shape, slopes[name].ravel().round(3).tolist())
    # W1 True [0.053, 0.056, 0.035, 0.0, 0.065, 0.041]
    # b1 True [0.053, 0.007, 0.005]
    # W2 True [-0.034, 0.181, 0.082]
    # b2 True [0.138]


# ---------------------------------------------------------------------------
# 8. Is my gradient right?
# EN: A wrong gradient gives no error message, the network just learns badly. So compare it with the
#     MEASURED slope of Topic 19: turn one knob a tiny bit up and down, and look at the loss.
# ID: Gradien yang salah tidak memberi pesan error, network-nya hanya belajar dengan buruk. Jadi
#     bandingkan dengan kemiringan yang DIUKUR seperti di Topik 19: putar satu tombol sedikit ke atas
#     dan ke bawah, lalu lihat loss-nya.
# ---------------------------------------------------------------------------
def loss_with(change):
    test = {name: part.copy() for name, part in network.items()}
    test["W1"][0, 1] += change
    return cross_entropy(y, forward(X, test)[1])


measured = (loss_with(0.00001) - loss_with(-0.00001)) / 0.00002
print(round(measured, 5), round(float(slopes["W1"][0, 1]), 5))  # 0.05597 0.05597


# ---------------------------------------------------------------------------
# 9. Training: XOR solved
# EN: The same loop as in Topic 19, only with four groups of knobs.
# ID: Loop yang sama seperti di Topik 19, hanya dengan empat kelompok tombol.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(4)
network = {"W1": rng.normal(size=(2, 8)), "b1": np.zeros(8), "W2": rng.normal(size=(8, 1)), "b2": np.zeros(1)}
for epoch in range(2001):
    if epoch % 500 == 0:
        print(epoch, round(cross_entropy(y, forward(X, network)[1]), 4))
        # 0 1.0707
        # 500 0.0083
        # 1000 0.0036
        # 1500 0.0022
        # 2000 0.0016
    slopes = backward(X, y, network)
    network = {name: network[name] - 0.5 * slopes[name] for name in network}
print(forward(X, network)[1].round(2).tolist(), y.tolist())  # [0.0, 1.0, 1.0, 0.0] [0, 1, 1, 0]


# ---------------------------------------------------------------------------
# 10. The same in scikit-learn
# EN: hidden_layer_sizes=(8,) = one hidden layer with 8 neurons, (32, 16) = two layers. It uses a
#     smarter version of gradient descent (Adam). For images, sound and language people use PyTorch.
# ID: hidden_layer_sizes=(8,) = satu hidden layer berisi 8 neuron, (32, 16) = dua layer. Ia memakai
#     versi gradient descent yang lebih pintar (Adam). Untuk gambar, suara, dan bahasa, orang memakai
#     PyTorch.
# ---------------------------------------------------------------------------
model = MLPClassifier(hidden_layer_sizes=(8,), learning_rate_init=0.05, max_iter=2000, random_state=1)
model.fit(X, y)
print(model.predict(X).tolist())                        # [0, 1, 1, 0]


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
#
# matmul ... mismatch in its core dimension    -> print the .shape of both sides of the @.
#                                                 cetak .shape kedua sisi dari @.
# all weights start at 0                       -> all neurons stay equal; use random numbers.
#                                                 semua neuron tetap sama; pakai angka acak.
# y with the shape (n, 1) and p with (n,)      -> p - y silently becomes an (n, n) table!
#                                                 p - y diam-diam menjadi tabel (n, n)!
# log(0) -> inf or nan                         -> keep p a tiny bit away from 0 and 1: np.clip.
#                                                 jaga p sedikit di atas 0 dan di bawah 1: np.clip.
# features that are not scaled                 -> training is slow or explodes (Topic 19).
#                                                 training lambat atau meledak (Topik 19).
# ---------------------------------------------------------------------------
