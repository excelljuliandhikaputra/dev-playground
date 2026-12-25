"""
Topic 31 - Math for Machine Learning
Topik 31 - Matematika untuk Machine Learning
============================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Vectors: arrows made of numbers     | Vektor: panah berisi angka
    2. The dot product and angles          | Dot product dan sudut
    3. A matrix is a machine               | Matriks adalah mesin
    4. Matrix times matrix                 | Matriks kali matriks
    5. The determinant                     | Determinan
    6. Solving equations                   | Menyelesaikan persamaan
    7. Eigenvectors                        | Vektor eigen
    8. The derivative and the power rule   | Turunan dan aturan pangkat
    9. The chain rule                      | Aturan rantai
   10. The exact answer of a linear model  | Jawaban eksak model linear
   11. Common mistakes                     | Kesalahan umum

Run this file:  python math_basics.py
EN: Needs only NumPy (Topic 14). You can use this module next to your Linear Algebra course: solve
    an exercise of the course by hand, then let your own functions check it.
ID: Hanya butuh NumPy (Topik 14). Modul ini bisa dipakai bersama kuliah Aljabar Linier: kerjakan
    soal kuliah dengan tangan, lalu periksa dengan fungsi buatanmu sendiri.
"""

try:
    import numpy as np
except ModuleNotFoundError:
    print("NumPy is not installed. Run: python -m pip install numpy")
    print("NumPy belum terinstal. Jalankan: python -m pip install numpy")
    raise SystemExit


# ---------------------------------------------------------------------------
# 1. Vectors: arrows made of numbers
# EN: [3, 4] is a point, and also an arrow: 3 to the right, 4 up. Adding two vectors = walking one
#     arrow after the other. A number times a vector makes the arrow longer or shorter.
#     The length comes from Pythagoras: square everything, add up, take the square root.
#     In machine learning a vector is one row of data: one student, one image, one text.
# ID: [3, 4] adalah titik, dan juga panah: 3 ke kanan, 4 ke atas. Menjumlahkan dua vektor = berjalan
#     mengikuti panah satu demi satu. Angka kali vektor membuat panahnya lebih panjang atau pendek.
#     Panjangnya dari Pythagoras: kuadratkan semua, jumlahkan, lalu akarkan.
#     Dalam machine learning, satu vektor adalah satu baris data: satu mahasiswa, gambar, atau teks.
# ---------------------------------------------------------------------------
a = np.array([3, 4])
b = np.array([1, -2])
print(a + b, 2 * a)                                     # [4 2] [6 8]
print(np.sqrt((a ** 2).sum()), np.linalg.norm(a))       # 5.0 5.0


# ---------------------------------------------------------------------------
# 2. The dot product and angles
# EN: Multiply the numbers in pairs and add up: 3 * 1 + 4 * -2 = -5. NumPy writes a @ b.
#     It tells how much two arrows point in the same direction:
#         positive = roughly the same way, 0 = at a right angle, negative = opposite ways
#     The exact angle:  cos(angle) = (a @ b) / (length of a * length of b)
#     Every neuron and every linear model is a dot product: weights @ features.
# ID: Kalikan angkanya berpasangan lalu jumlahkan: 3 * 1 + 4 * -2 = -5. Di NumPy ditulis a @ b.
#     Hasilnya memberi tahu seberapa searah kedua panah: positif = kurang lebih searah, 0 = tegak
#     lurus, negatif = berlawanan arah. Rumus sudut tepatnya ada di atas.
#     Setiap neuron dan setiap model linear adalah dot product: bobot @ fitur.
# ---------------------------------------------------------------------------
print(a @ b)                                            # -5
print(np.array([1, 0]) @ np.array([0, 5]))              # 0
cosine = (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))
print(round(np.degrees(np.arccos(cosine)), 1))          # 116.6
# EN: arccos turns a cosine back into an angle in radians, degrees() makes it degrees. Rounding errors
#     can give 1.0000000000000002, and arccos of that is nan. np.clip(cosine, -1, 1) prevents it.
# ID: arccos mengubah cosinus kembali menjadi sudut dalam radian, degrees() mengubahnya ke derajat.
#     Kesalahan pembulatan bisa menghasilkan 1.0000000000000002, dan arccos-nya nan.
#     np.clip(cosine, -1, 1) mencegahnya.


# ---------------------------------------------------------------------------
# 3. A matrix is a machine
# EN: matrix @ vector puts a vector into a machine; another vector comes out. Every number of the
#     result is one ROW of the matrix, dot the vector. How to see what a matrix does? Look at its
#     COLUMNS: the first column is where [1, 0] lands, the second one is where [0, 1] lands.
#     Turning by an angle, against the clock:  [[cos, -sin], [sin, cos]]
# ID: matriks @ vektor memasukkan vektor ke sebuah mesin; vektor lain keluar. Setiap angka hasilnya
#     adalah satu BARIS matriks, di-dot dengan vektornya. Bagaimana melihat apa yang dilakukan sebuah
#     matriks? Lihat KOLOM-nya: kolom pertama adalah tempat [1, 0] mendarat, kolom kedua tempat
#     [0, 1] mendarat. Matriks untuk memutar berlawanan arah jarum jam ada di atas.
# ---------------------------------------------------------------------------
stretch = np.array([[2, 0],
                    [0, 1]])                        # 2 x wider / 2 kali lebih lebar
print(stretch @ np.array([3, 4]))                       # [6 4]
angle = np.radians(90)
turn = np.array([[np.cos(angle), -np.sin(angle)],
                 [np.sin(angle), np.cos(angle)]])
print((turn @ np.array([3, 4])).round(2))               # [-4.  3.]
# EN: Many points at once, one per ROW? Then write points @ turn.T (.T swaps rows and columns).
# ID: Banyak titik sekaligus, satu per BARIS? Tulis points @ turn.T (.T menukar baris dan kolom).
points = np.array([[3, 4], [1, 0]])
print((points @ turn.T).round(2) + 0)
# [[-4.  3.]
#  [ 0.  1.]]


# ---------------------------------------------------------------------------
# 4. Matrix times matrix
# EN: A @ B is one machine after the other: first B, then A. The number in row i, column j is
#     row i of A, dot column j of B. So a row of A must be as long as a column of B:
#         (2, 3) @ (3, 4) -> (2, 4)        the inner numbers must be equal, the outer ones stay
#     The order matters: A @ B is usually not B @ A.
# ID: A @ B adalah dua mesin berurutan: B dulu, lalu A. Angka di baris i, kolom j adalah baris i dari
#     A, di-dot dengan kolom j dari B. Jadi baris A harus sepanjang kolom B (lihat di atas): angka
#     dalam harus sama, angka luar menjadi bentuk hasilnya.
#     Urutannya penting: A @ B biasanya tidak sama dengan B @ A.
# ---------------------------------------------------------------------------
A = np.array([[1, 2], [3, 4]])
B = np.array([[0, 1], [1, 0]])
print(A @ B)
# [[2 1]
#  [4 3]]
print(B @ A)
# [[3 4]
#  [1 2]]
print("row 0, column 1:", 1 * 1 + 2 * 0)                # row 0, column 1: 1


# ---------------------------------------------------------------------------
# 5. The determinant
# EN: The determinant tells how much a machine changes AREAS. 2 = everything becomes twice as big.
#     Negative = the picture is also mirrored. 0 = everything is squeezed flat onto a line: then
#     information is lost and nobody can undo it (there is no inverse).
#         | a b |                    | a b c |
#         | c d | = a*d - b*c        | d e f | = a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
#                                    | g h i |
# ID: Determinan memberi tahu seberapa banyak sebuah mesin mengubah LUAS. 2 = semuanya dua kali lebih
#     besar. Negatif = gambarnya juga tercermin. 0 = semuanya tergencet menjadi garis: informasinya
#     hilang dan tidak bisa dikembalikan (tidak ada invers). Rumusnya ada di atas.
# ---------------------------------------------------------------------------
print(1 * 4 - 2 * 3, np.linalg.det(A).round(2))         # -2 -2.0
print(np.linalg.det(turn).round(2), np.linalg.det(stretch).round(2))  # 1.0 2.0
flat = np.array([[1, 2], [2, 4]])                   # row 2 = 2 * row 1 / baris 2 = 2 * baris 1
print(np.linalg.det(flat).round(2))                     # 0.0


# ---------------------------------------------------------------------------
# 6. Solving equations
# EN: 2 rice + 1 tea costs 24, 1 rice + 3 tea costs 22. What does each cost? As a matrix: A @ x = b.
#     GAUSSIAN ELIMINATION, as in your course: write [A | b], then
#         1. choose the row with the biggest number (without sign) in this column, swap it up
#         2. divide that row by this number, so the pivot becomes 1
#         3. subtract it from ALL other rows, as often as needed to make their number 0
#         4. next column. At the end the left side is 1s on the diagonal, the right side is x.
#     If the biggest number in step 1 is 0, there is no single solution.
# ID: 2 nasi + 1 teh harganya 24, 1 nasi + 3 teh harganya 22. Berapa harga masing-masing? Sebagai
#     matriks: A @ x = b. ELIMINASI GAUSS, seperti di kuliahmu: tulis [A | b], lalu
#         1. pilih baris dengan angka terbesar (tanpa tanda) di kolom ini, tukar ke atas
#         2. bagi baris itu dengan angka tersebut, sehingga pivotnya menjadi 1
#         3. kurangkan dari SEMUA baris lain, sebanyak yang diperlukan supaya angkanya menjadi 0
#         4. kolom berikutnya. Di akhir, sisi kiri berisi 1 di diagonal, sisi kanan adalah x.
#     Kalau angka terbesar di langkah 1 adalah 0, tidak ada satu solusi tunggal.
# ---------------------------------------------------------------------------
table = np.array([[2.0, 1, 24],
                  [1.0, 3, 22]])
table[0] = table[0] / 2                             # column 0: 2 is the biggest / 2 yang terbesar
table[1] = table[1] - 1 * table[0]
print(table)
# [[ 1.   0.5 12. ]
#  [ 0.   2.5 10. ]]
table[1] = table[1] / 2.5                           # column 1
table[0] = table[0] - 0.5 * table[1]
print(table)
# [[ 1.  0. 10.]
#  [ 0.  1.  4.]]
print(np.linalg.solve(np.array([[2, 1], [1, 3]]), np.array([24, 22])))  # [10.  4.]
# EN: Swapping two rows in NumPy:  table[[0, 1]] = table[[1, 0]]
# ID: Menukar dua baris di NumPy:  table[[0, 1]] = table[[1, 0]]


# ---------------------------------------------------------------------------
# 7. Eigenvectors
# EN: A machine turns almost every arrow. But some arrows keep their direction and only become longer
#     or shorter: the EIGENVECTORS. How much longer is the EIGENVALUE:  A @ v = value * v.
#     How to find the strongest one? Put any arrow into the machine again and again, and make its length
#     1 after every step. It turns towards the strongest direction by itself. This is called POWER
#     ITERATION. PCA (Topic 25) looks for exactly this: the direction in which data spreads the most.
# ID: Sebuah mesin membelokkan hampir semua panah. Tapi ada panah yang arahnya tetap dan hanya menjadi
#     lebih panjang atau pendek: VEKTOR EIGEN. Seberapa panjangnya disebut NILAI EIGEN (rumus di atas).
#     Bagaimana mencari yang terkuat? Masukkan panah apa pun ke mesin berulang kali, dan jadikan
#     panjangnya 1 setelah setiap langkah. Dengan sendirinya ia berbelok ke arah yang terkuat. Ini
#     disebut POWER ITERATION. PCA (Topik 25) mencari persis ini: arah sebaran data yang terbesar.
# ---------------------------------------------------------------------------
S = np.array([[2, 1], [1, 2]])
v = np.array([1.0, 0.0])
for step in range(4):
    v = S @ v
    v = v / np.linalg.norm(v)
    print(step, v.round(3))
    # 0 [0.894 0.447]
    # 1 [0.781 0.625]
    # 2 [0.733 0.68 ]
    # 3 [0.716 0.698]
print("value:", (v @ S @ v).round(3))                   # value: 3.0
values, vectors = np.linalg.eigh(S)                 # eigh: for symmetric matrices / untuk matriks simetris
print(values.round(2))                                  # [1. 3.]
# EN: The exact values are 1 and 3, the strongest direction is [0.707, 0.707]. More steps come closer.
# ID: Nilai tepatnya 1 dan 3, arah terkuatnya [0.707, 0.707]. Semakin banyak langkah, semakin dekat.


# ---------------------------------------------------------------------------
# 8. The derivative and the power rule
# EN: The derivative is the slope of a function at one point: if x grows a tiny bit, how fast does the
#     result change? In Topic 19 you measured it. For powers there is an exact rule:
#         c * x ** n   ->   n * c * x ** (n - 1)        a number alone   ->   0
#     So 5 + 3x + 2x**2 becomes 3 + 4x. Store a polynomial as a list of its numbers, the position is the
#     power: [5, 3, 2] -> [3, 4].
# ID: Turunan adalah kemiringan fungsi di satu titik: kalau x naik sedikit sekali, seberapa cepat
#     hasilnya berubah? Di Topik 19 kamu mengukurnya. Untuk pangkat ada aturan pasti (lihat di atas):
#     pangkatnya turun ke depan, lalu berkurang satu; angka tanpa x menjadi 0.
#     Jadi 5 + 3x + 2x**2 menjadi 3 + 4x. Simpan polinom sebagai list angkanya, posisi = pangkat:
#     [5, 3, 2] -> [3, 4].
# ---------------------------------------------------------------------------
def f(x):
    return 5 + 3 * x + 2 * x ** 2


h = 0.001
print(round((f(2 + h) - f(2 - h)) / (2 * h), 3), "=", 3 + 4 * 2)  # 11.0 = 11


# ---------------------------------------------------------------------------
# 9. The chain rule
# EN: Two machines after each other: x -> [z = 3x + 1] -> [y = z**2]. If the first one changes 3 times as
#     fast as x, and the second one 2z times as fast as z, then together 3 * 2z times. The CHAIN RULE:
#     multiply the slopes along the way. Backpropagation (Topic 27) is nothing else.
#     One neuron with a squared error:
#         z = w * x + b      slope to w: x, slope to b: 1
#         p = sigmoid(z)     slope: p * (1 - p)
#         loss = (p - y)**2  slope: 2 * (p - y)
#     So the slope of the loss for w = 2 * (p - y)  *  p * (1 - p)  *  x
# ID: Dua mesin berurutan: x -> [z = 3x + 1] -> [y = z**2]. Kalau yang pertama berubah 3 kali secepat x,
#     dan yang kedua 2z kali secepat z, maka bersama-sama 3 * 2z kali. ATURAN RANTAI: kalikan semua
#     kemiringan di sepanjang jalan. Backpropagation (Topik 27) tidak lebih dari ini.
#     Contoh satu neuron dengan error kuadrat ada di atas: kemiringan loss terhadap w adalah hasil kali
#     ketiga kemiringannya.
# ---------------------------------------------------------------------------
x = 2
z = 3 * x + 1
print(z ** 2, "slope:", 2 * z * 3)                      # 49 slope: 42
print("measured:", round(((3 * (x + h) + 1) ** 2 - (3 * (x - h) + 1) ** 2) / (2 * h), 3))  # measured: 42.0


# ---------------------------------------------------------------------------
# 10. The exact answer of a linear model
# EN: At the lowest point of the loss all slopes are 0. For a linear model with the mean squared error you
#     can solve that directly, without gradient descent. Put a column of 1s next to X (for the
#     intercept), call the table T, and solve these equations (the NORMAL EQUATION):
#         (T.T @ T) @ w = T.T @ y
#     This gives what LinearRegression (Topic 20) finds. Then why gradient descent? For a neural network
#     there is no such formula.
# ID: Di titik terendah loss, semua kemiringan bernilai 0. Untuk model linear dengan mean squared error,
#     itu bisa diselesaikan langsung, tanpa gradient descent. Tambahkan kolom berisi 1 di samping X
#     (untuk intercept), sebut tabelnya T, lalu selesaikan persamaan di atas (PERSAMAAN NORMAL).
#     Hasilnya sama dengan yang ditemukan LinearRegression (Topik 20). Lalu kenapa ada gradient descent?
#     Untuk neural network tidak ada rumus seperti ini.
# ---------------------------------------------------------------------------
hours = np.array([1.0, 2, 3, 4])
scores = np.array([52.0, 54, 57, 57])
T = np.column_stack([hours, np.ones(4)])            # puts columns next to each other / menyusun kolom
print(T[:2])
# [[1. 1.]
#  [2. 1.]]
print(np.linalg.solve(T.T @ T, T.T @ scores).round(2))  # [ 1.8 50.5]
# EN: score = 1.8 * hours + 50.5
# ID: nilai = 1.8 * jam + 50.5


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
# EN: - A * B multiplies number by number. The matrix product is A @ B.
#     - Mixing up the order: first B, then A is written A @ B.
#     - Degrees in np.cos: it wants radians. Use np.radians(90).
#     - det == 0 with floats: rounding gives 0.0000000001. Compare with a tiny border instead.
#     - An integer array can't hold 0.5: start elimination with .astype(float).
# ID: - A * B mengalikan angka per angka. Perkalian matriks adalah A @ B.
#     - Tertukar urutan: B dulu lalu A ditulis A @ B.
#     - Derajat di np.cos: ia meminta radian. Pakai np.radians(90).
#     - det == 0 dengan float: pembulatan bisa menghasilkan 0.0000000001. Bandingkan dengan batas kecil.
#     - Array integer tidak bisa menyimpan 0.5: mulai eliminasi dengan .astype(float).
# ---------------------------------------------------------------------------
print(A * B)
# [[0 2]
#  [3 0]]
numbers = np.array([1, 2])
numbers[0] = 0.5
print(numbers)                                          # [0 2]
