"""
Topic 35 - Trees and Forests from Scratch
Topik 35 - Pohon Keputusan dan Forest dari Nol
==============================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. A tree is a list of questions       | Pohon adalah daftar pertanyaan
    2. How mixed is a group? Gini          | Seberapa campur sebuah kelompok? Gini
    3. Where can you cut?                  | Di mana bisa dipotong?
    4. How good is a question?             | Seberapa bagus sebuah pertanyaan?
    5. A tree as a dict                    | Pohon sebagai dict
    6. Growing: recursion                  | Menumbuhkan: rekursi
    7. Too deep: learning by heart         | Terlalu dalam: menghafal
    8. A forest: many different trees      | Forest: banyak pohon yang berbeda
    9. When to use what?                   | Kapan memakai yang mana?
   10. Common mistakes                     | Kesalahan umum

Run this file:  python trees_basics.py
EN: Needs only NumPy. Finish Topic 21 (classification) and 24 (recursion) first.
ID: Hanya butuh NumPy. Selesaikan dulu Topik 21 (klasifikasi) dan 24 (rekursi).
"""

try:
    import numpy as np
except ModuleNotFoundError:
    print("NumPy is not installed. Run: python -m pip install numpy")
    print("NumPy belum terinstal. Jalankan: python -m pip install numpy")
    raise SystemExit


# ---------------------------------------------------------------------------
# 1. A tree is a list of questions
# EN: You used DecisionTreeClassifier in Topic 21. What is inside? Only questions of the form "is column A at
#     most x?". The computer finds the questions by itself. In this topic you write that part. The data: hours of
#     study, hours of sleep, and the result.
# ID: Kamu sudah memakai DecisionTreeClassifier di Topik 21. Apa isinya? Hanya pertanyaan berbentuk "apakah kolom
#     A maksimal x?". Komputer menemukan pertanyaannya sendiri. Di topik ini kamu menulis bagian itu. Datanya: jam
#     belajar, jam tidur, dan hasilnya.
# ---------------------------------------------------------------------------
X = np.array([[1, 8], [2, 5], [3, 7], [6, 8], [7, 4], [8, 7]])
y = np.array(["fail", "fail", "fail", "pass", "fail", "pass"])
by_hand = ["pass" if hours > 4.5 and sleep > 5.5 else "fail" for hours, sleep in X]
print("right:", (np.array(by_hand) == y).sum(), "of", len(y))  # right: 6 of 6


# ---------------------------------------------------------------------------
# 2. How mixed is a group? Gini
# EN: Take two random members of a group (you may take the same one twice). GINI is the chance that their labels
#     are different: 1 - (sum of the squared shares). 0 = pure, everybody has the same label.
#     np.unique(..., return_counts=True) gives the different labels, sorted, and how often each one occurs.
# ID: Ambil dua anggota acak dari sebuah kelompok (boleh orang yang sama dua kali). GINI adalah peluang bahwa
#     labelnya berbeda: 1 - (jumlah kuadrat bagian). 0 = murni, semua berlabel sama.
#     np.unique(..., return_counts=True) memberi label yang berbeda, terurut, dan berapa kali masing-masing muncul.
# ---------------------------------------------------------------------------
labels, counts = np.unique(y, return_counts=True)
print(labels, counts)                                   # ['fail' 'pass'] [4 2]
print("gini:", round(1 - (4 / 6) ** 2 - (2 / 6) ** 2, 3))  # gini: 0.444


# ---------------------------------------------------------------------------
# 3. Where can you cut?
# EN: Between 3 and 6 hours, every limit separates the training rows in the same way. The usual choice is the
#     middle, 4.5. So one column with 6 different values gives only 5 limits to try.
# ID: Di antara 3 dan 6 jam, setiap batas memisahkan baris training dengan cara yang sama. Pilihan yang umum adalah
#     tengahnya, 4.5. Jadi satu kolom dengan 6 nilai berbeda hanya memberi 5 batas untuk dicoba.
# ---------------------------------------------------------------------------
different = np.array([1, 2, 3, 6])
print("left neighbours: ", different[:-1])              # left neighbours:  [1 2 3]
print("right neighbours:", different[1:])               # right neighbours: [2 3 6]


# ---------------------------------------------------------------------------
# 4. How good is a question?
# EN: A question makes two groups. Calculate the gini of both and take the average, weighted by the group size: a
#     pure group of 1 person is worth less than a pure group of 50. The question with the LOWEST value wins.
#     The computer simply tries all columns and all limits.
# ID: Sebuah pertanyaan membuat dua kelompok. Hitung gini keduanya lalu ambil rata-ratanya, dengan bobot sesuai
#     ukuran kelompok: kelompok murni berisi 1 orang kurang berharga dibanding kelompok murni berisi 50 orang.
#     Pertanyaan dengan nilai TERENDAH menang. Komputer cukup mencoba semua kolom dan semua batas.
# ---------------------------------------------------------------------------
hours = X[:, 0]
print("hours <= 4.5:", y[hours <= 4.5], " hours > 4.5:", y[hours > 4.5])  # hours <= 4.5: ['fail' 'fail' 'fail']  hours > 4.5: ['pass' 'fail' 'pass']
print("weighted gini:", round((3 * 0 + 3 * (1 - (1 / 3) ** 2 - (2 / 3) ** 2)) / 6, 3))  # weighted gini: 0.222


# ---------------------------------------------------------------------------
# 5. A tree as a dict
# EN: Every question is a dict with two smaller trees inside, "left" and "right". A tree without questions is a
#     leaf: it only holds a guess. To predict, start at the top and move into one side again and again, until you
#     stand on a leaf.
# ID: Setiap pertanyaan adalah dict yang berisi dua pohon lebih kecil, "left" dan "right". Pohon tanpa pertanyaan
#     adalah daun: isinya hanya sebuah tebakan. Untuk memprediksi, mulai dari atas lalu masuk ke salah satu sisi,
#     berulang kali, sampai kamu berdiri di sebuah daun.
# ---------------------------------------------------------------------------
tree = {"column": 0, "limit": 4.5, "left": {"guess": "fail"},
        "right": {"column": 1, "limit": 5.5, "left": {"guess": "fail"}, "right": {"guess": "pass"}}}
print("guess" in tree, "guess" in tree["left"])         # False True
print(tree["right"]["right"]["guess"])                  # pass


# ---------------------------------------------------------------------------
# 6. Growing: recursion
# EN: Growing a tree = find the best question, split the rows, and grow a tree on each side. The same job on less
#     data: recursion (Topic 24). The base cases: the group is pure, the depth is used up, or no cut is possible.
#     ~mask turns True into False and back: X[~mask] are all the other rows. The function below only counts the
#     leaves, but it walks through the tree in the same way.
# ID: Menumbuhkan pohon = temukan pertanyaan terbaik, bagi barisnya, lalu tumbuhkan pohon di setiap sisi. Pekerjaan
#     yang sama dengan data lebih sedikit: rekursi (Topik 24). Base case-nya: kelompoknya murni, kedalamannya habis,
#     atau tidak ada potongan yang mungkin. ~mask membalik True dan False: X[~mask] adalah semua baris lainnya.
#     Fungsi di bawah hanya menghitung daun, tapi cara berjalannya di dalam pohon sama.
# ---------------------------------------------------------------------------
def count_leaves(tree):
    if "guess" in tree:                                     # base case
        return 1
    return count_leaves(tree["left"]) + count_leaves(tree["right"])


print("leaves:", count_leaves(tree))                    # leaves: 3
mask = hours <= 4.5
print(mask.sum(), (~mask).sum())                        # 3 3


# ---------------------------------------------------------------------------
# 7. Too deep: learning by heart
# EN: With enough depth, a tree gives every training row its own leaf: 100% on the training data, and it also learned
#     all mistakes and coincidences (overfitting, Topic 20). A smaller depth is a brake. Another weakness: change a
#     few rows, and the first question can change, and with it the whole tree.
# ID: Dengan kedalaman yang cukup, pohon memberi setiap baris training daunnya sendiri: 100% di data training, dan ia
#     juga menghafal semua kesalahan dan kebetulan (overfitting, Topik 20). Kedalaman yang lebih kecil adalah remnya.
#     Kelemahan lain: ubah beberapa baris, dan pertanyaan pertamanya bisa berubah, bersama seluruh pohonnya.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 8. A forest: many different trees
# EN: Ask one friend, and you get one opinion with its own mistakes. Ask 40 friends and count the votes: the mistakes
#     cancel out, IF the friends are different. A RANDOM FOREST makes its trees different in two ways:
#         - every tree sees a random sample of the rows, drawn WITH repetition (a bootstrap)
#         - every tree sees only some of the columns, often the root of their number
#     (scikit-learn chooses new columns for every question, we choose once per tree. That is simpler.)
# ID: Tanya satu teman, kamu mendapat satu pendapat dengan kesalahannya sendiri. Tanya 40 teman dan hitung suaranya:
#     kesalahannya saling meniadakan, KALAU teman-temannya berbeda. RANDOM FOREST membuat pohonnya berbeda dengan dua
#     cara: setiap pohon melihat sampel baris acak yang diambil DENGAN pengulangan (bootstrap), dan setiap pohon hanya
#     melihat sebagian kolom, sering kali sebanyak akar dari jumlahnya. (scikit-learn memilih kolom baru untuk setiap
#     pertanyaan, kita memilih sekali per pohon. Itu lebih sederhana.)
# ---------------------------------------------------------------------------
rng = np.random.default_rng(1)
print("rows:   ", rng.integers(0, 6, 6))                # rows:    [2 3 4 5 0 0]
print("columns:", rng.choice(9, size=3, replace=False))  # columns: [2 7 5]
right = sum(rng.random(1000) < 0.7)
print("one friend who is right 70% of the time:", right / 1000)  # one friend who is right 70% of the time: 0.687
votes = (rng.random((1000, 41)) < 0.7).sum(axis=1)
print("41 independent friends, majority:", (votes > 20).mean())  # 41 independent friends, majority: 0.992
# EN: Real trees see almost the same data, so they are never fully independent. The gain is smaller in practice.
# ID: Pohon sungguhan melihat data yang hampir sama, jadi tidak pernah benar-benar independen. Dalam praktik,
#     peningkatannya lebih kecil.


# ---------------------------------------------------------------------------
# 9. When to use what?
# EN: - One small tree: when people must be able to read and check the decision.
#     - A forest: a strong first model for tables, almost without preparation. Trees don't need scaling, because a
#       question only looks at the order of the values.
#     - Images, sound and text: neural networks (Topic 27, 30, 32).
# ID: - Satu pohon kecil: kalau manusia harus bisa membaca dan memeriksa keputusannya.
#     - Forest: model pertama yang kuat untuk tabel, hampir tanpa persiapan. Pohon tidak butuh scaling, karena sebuah
#       pertanyaan hanya melihat urutan nilainya.
#     - Gambar, suara, dan teks: neural network (Topik 27, 30, 32).
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 10. Common mistakes / Kesalahan umum
# EN: - Forgetting a base case: RecursionError.
#     - The plain average of two ginis, without the group sizes.
#     - Judging a tree by its training score. A deep tree always has almost 100%.
#     - Using "not mask" or "-mask" for an array. It is ~mask.
#     - Reading a tree as cause and effect. It only found a pattern in this data.
# ID: - Lupa base case: RecursionError.
#     - Rata-rata biasa dari dua gini, tanpa ukuran kelompok.
#     - Menilai pohon dari skor training. Pohon yang dalam selalu mendapat hampir 100%.
#     - Memakai "not mask" atau "-mask" untuk array. Yang benar ~mask.
#     - Membaca pohon sebagai sebab-akibat. Ia hanya menemukan pola di data ini.
# ---------------------------------------------------------------------------
