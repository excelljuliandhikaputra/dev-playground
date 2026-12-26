"""
Topic 65 - Computer Graphics
Topik 65 - Grafika Komputer
============================
EN: Topics covered in this lesson file. Read it before graphics_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum graphics_exercises_unsolved.py.

    1. Pixels and lines                   | Piksel dan garis
    2. Curves                             | Kurva
    3. Inside or outside                  | Di dalam atau di luar
    4. A bit of every corner              | Sedikit dari setiap sudut
    5. Moving with matrices               | Bergerak dengan matriks
    6. Clipping                           | Memotong di tepi layar
    7. From space to the screen           | Dari ruang ke layar
    8. What is in front?                  | Apa yang di depan?
    9. Arrows and the dot product         | Panah dan dot product
   10. Rays of light                      | Sinar cahaya
   11. Common mistakes                    | Kesalahan umum

Run this file:  python graphics_basics.py
EN: You need Topic 12, and Exercises 1 to 3 of Topic 31 (dot product, matrices). It goes well with a course
    about computer graphics.
ID: Kamu butuh Topik 12, dan Soal 1 sampai 3 dari Topik 31 (dot product, matriks). Cocok sebagai teman kuliah
    Grafika Komputer.
"""

import math


# ---------------------------------------------------------------------------
# 1. Pixels and lines
# EN: The screen is a table of squares. A line from (0, 0) to (8, 3) can't be drawn exactly. So walk along the
#     longer direction, one pixel per step, and round the other coordinate to the nearest whole number. If you
#     walked along the shorter direction, the line would have holes. y goes DOWN on most screens.
# ID: Layar adalah tabel berisi kotak-kotak. Garis dari (0, 0) ke (8, 3) tidak bisa digambar dengan tepat.
#     Jadi berjalanlah sepanjang arah yang lebih panjang, satu piksel per langkah, dan bulatkan koordinat yang
#     lain ke bilangan bulat terdekat. Kalau kamu berjalan sepanjang arah yang lebih pendek, garisnya
#     berlubang. Di kebanyakan layar, y berjalan ke BAWAH.
# ---------------------------------------------------------------------------
pixels = [(step, round(3 * step / 8)) for step in range(9)]
for row in range(4):
    print("".join("#" if (column, row) in pixels else "." for column in range(9)))


# ---------------------------------------------------------------------------
# 2. Curves (Bezier)
# EN: Fonts and drawing programs store a curve as a few points. The share t of the way between two numbers a
#     and b is (1 - t) * a + t * b. Do this between all neighbors, then between the results, until one point
#     is left. With t from 0 to 1 you walk along the whole curve.
# ID: Font dan program gambar menyimpan kurva sebagai beberapa titik. Bagian t dari perjalanan antara dua
#     angka a dan b adalah (1 - t) * a + t * b. Lakukan ini di antara semua tetangga, lalu di antara hasilnya,
#     sampai tersisa satu titik. Dengan t dari 0 sampai 1 kamu berjalan di sepanjang kurvanya.
# ---------------------------------------------------------------------------
t, row = 0.25, [0, 8, 16, 0]                                         # only x / hanya x
while len(row) > 1:
    row = [(1 - t) * a + t * b for a, b in zip(row, row[1:])]
    print(row)


# ---------------------------------------------------------------------------
# 3. Inside or outside
# EN: Walk from the point to the right. Every time you cross an edge you change between outside and inside. An
#     edge from (a, b) to (c, d) crosses your height y only if one end is above and the other one is not: (b >
#     y) != (d > y). Then calculate the x of the crossing and look if it is on your right.
# ID: Berjalanlah dari titiknya ke kanan. Setiap kali melewati sebuah sisi, kamu berganti antara luar dan
#     dalam. Sisi dari (a, b) ke (c, d) melewati ketinggianmu y hanya kalau satu ujungnya di atas dan yang
#     lain tidak: (b > y) != (d > y). Lalu hitung x tempat perpotongannya dan lihat apakah ada di sebelah
#     kananmu.
# ---------------------------------------------------------------------------
(a, b), (c, d), y = (8, 0), (0, 4), 1
print((b > y) != (d > y), a + (y - b) * (c - a) / (d - b))  # True 6.0
corners = ["A", "B", "C"]
print(list(zip(corners, corners[1:] + corners[:1])))                 # every corner with the next one / setiap sudut dengan yang berikutnya


# ---------------------------------------------------------------------------
# 4. A bit of every corner
# EN: Every point in a triangle is a mix of the three corners. The share of corner a is the area of the small
#     triangle opposite to it, divided by the whole area. With the same shares you can mix everything the
#     corners have: colors, distances, places in a texture. Keep the sign of the area: a negative share means
#     outside.
# ID: Setiap titik di dalam segitiga adalah campuran dari ketiga sudutnya. Bagian sudut a adalah luas segitiga
#     kecil di seberangnya, dibagi luas seluruhnya. Dengan bagian yang sama kamu bisa mencampur semua yang
#     dimiliki sudut-sudutnya: warna, jarak, tempat di tekstur. Pertahankan tanda luasnya: bagian negatif
#     berarti di luar.
# ---------------------------------------------------------------------------
def area(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])


print(area((0, 0), (4, 0), (0, 4)), area((0, 0), (0, 4), (4, 0)))    # twice the area; the sign shows the direction / dua kali luasnya; tandanya menunjukkan arah
red, green, blue = 0.5, 0.25, 0.25
print("distance / jarak:", red * 10 + green * 20 + blue * 30)  # distance / jarak: 17.5


# ---------------------------------------------------------------------------
# 5. Moving with matrices
# EN: A 2 x 2 matrix can turn and scale, but not move. The trick: add a 1 to every point, (x, y, 1), and use 3
#     x 3 matrices. Then every movement is a matrix, and the product of several matrices does all of them at
#     once. The order matters: in B @ A, A happens first. For a million points you calculate the product only
#     once.
# ID: Matriks 2 x 2 bisa memutar dan mengubah ukuran, tapi tidak bisa menggeser. Triknya: tambahkan angka 1 ke
#     setiap titik, (x, y, 1), dan pakai matriks 3 x 3. Maka setiap gerakan adalah matriks, dan hasil kali
#     beberapa matriks melakukan semuanya sekaligus. Urutannya penting: di B @ A, A terjadi lebih dulu. Untuk
#     satu juta titik, kamu menghitung hasil kalinya hanya sekali.
# ---------------------------------------------------------------------------
def product(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


move, double = [[1, 0, 5], [0, 1, 0], [0, 0, 1]], [[2, 0, 0], [0, 2, 0], [0, 0, 1]]
print("first move / geser dulu:  ", product(double, move))
print("first double / besar dulu:", product(move, double))
print(round(math.cos(math.radians(60)), 3))                          # sin and cos want radians / sin dan cos memakai radian


# ---------------------------------------------------------------------------
# 6. Clipping
# EN: A line can begin far outside of the screen. Write it as start + t * (end - start), with t from 0 to 1.
#     Each border allows only a part of this range: coming in raises the beginning, going out lowers the end.
#     If the beginning is after the end, nothing is visible. If the line is parallel to a border, it is either
#     completely on the right side of it or completely on the wrong one.
# ID: Garis bisa mulai jauh di luar layar. Tulis sebagai start + t * (end - start), dengan t dari 0 sampai 1.
#     Setiap batas hanya mengizinkan sebagian dari rentang ini: masuk menaikkan awalnya, keluar menurunkan
#     akhirnya. Kalau awalnya setelah akhirnya, tidak ada yang terlihat. Kalau garisnya sejajar dengan sebuah
#     batas, ia sepenuhnya di sisi yang benar atau sepenuhnya di sisi yang salah.
# ---------------------------------------------------------------------------
start, end = -5, 15                                                  # only x, the screen goes from 0 to 10 / hanya x, layarnya dari 0 sampai 10
print((0 - start) / (end - start), (10 - start) / (end - start))     # it comes in here and goes out there / masuk di sini dan keluar di sana


# ---------------------------------------------------------------------------
# 7. From space to the screen
# EN: Something twice as far away looks half as big. So divide x and y by z. Then multiply by the zoom, which
#     depends on how much the camera sees, and move the result to the middle of the picture. Up in space is a
#     smaller y on the screen, so subtract. With z = 0 or behind the camera, this makes no sense.
# ID: Sesuatu yang dua kali lebih jauh terlihat setengah besarnya. Jadi bagi x dan y dengan z. Lalu kalikan
#     dengan zoom, yang bergantung pada seberapa lebar pandangan kameranya, dan geser hasilnya ke tengah
#     gambar. Naik di ruang berarti y yang lebih kecil di layar, jadi kurangkan. Dengan z = 0 atau di belakang
#     kamera, ini tidak masuk akal.
# ---------------------------------------------------------------------------
width, angle = 200, 90
zoom = width / 2 / math.tan(math.radians(angle / 2))                 # tan: how far to the side per step forward / seberapa jauh ke samping per langkah ke depan
for z in (2, 4, 8):
    print(f"x = 1 at a distance of / pada jarak {z}: pixel {width / 2 + zoom * 1 / z:.1f}")


# ---------------------------------------------------------------------------
# 8. What is in front? (z-buffer)
# EN: Drawing the far things first and the near ones on top fails when two things cut through each other. So
#     every pixel remembers how near its nearest triangle is, and only something nearer may paint over it. The
#     order of the triangles doesn't matter anymore. Every game does it like this.
# ID: Menggambar yang jauh dulu lalu yang dekat di atasnya gagal kalau dua benda saling menembus. Jadi setiap
#     piksel mengingat seberapa dekat segitiga terdekatnya, dan hanya yang lebih dekat yang boleh menimpanya.
#     Urutan segitiganya tidak penting lagi. Setiap game melakukannya seperti ini.
# ---------------------------------------------------------------------------
nearest, shown = math.inf, "."
for z, sign in ((7, "tree"), (3, "cat"), (5, "wall")):
    if z < nearest:
        nearest, shown = z, sign
print(shown, nearest)                                   # cat 3


# ---------------------------------------------------------------------------
# 9. Arrows and the dot product
# EN: b - a is the arrow from a to b. Divide an arrow by its length and it has the length 1: only the
#     direction is left. For two arrows with length 1, the dot product is 1 for the same direction, 0 for a
#     right angle, and negative for opposite directions. That is exactly how brightly a lamp shines on a
#     surface. A mirror turns around only the part of the arrow that goes into the surface: d - 2 * (d . n) *
#     n.
# ID: b - a adalah panah dari a ke b. Bagi sebuah panah dengan panjangnya dan panjangnya menjadi 1: hanya
#     arahnya yang tersisa. Untuk dua panah dengan panjang 1, dot product-nya 1 untuk arah yang sama, 0 untuk
#     sudut siku-siku, dan negatif untuk arah berlawanan. Itulah persis seberapa terang lampu menyinari sebuah
#     permukaan. Cermin hanya membalik bagian panah yang masuk ke permukaannya: d - 2 * (d . n) * n.
# ---------------------------------------------------------------------------
def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


up = (0, 1)
for lamp in ((0, 1), (0.6, 0.8), (1, 0), (0, -1)):
    print(lamp, dot(lamp, up), "brightness / terang:", max(0, dot(lamp, up)))
way = (0.6, -0.8)                                                    # down to the right, onto the floor / ke kanan bawah, ke lantai
print(tuple(round(d - 2 * dot(way, up) * n, 2) for d, n in zip(way, up)))  # (0.6, 0.8)


# ---------------------------------------------------------------------------
# 10. Rays of light (ray tracing)
# EN: Send a ray from the eye through every pixel and look what it hits first. The places of a ray are origin
#     + t * direction. If you put this into the equation of a ball, you get t * t + 2 * b * t + c = 0 with the
#     solutions -b - sqrt(b * b - c) and -b + sqrt(b * b - c). Nothing under the root? Missed. The smaller one
#     is the front side. From the place where it hits, a second ray goes to the lamp: if something is in
#     between, there is a shadow. On a mirror, a third ray flies on, and the same function calculates what it
#     sees (recursion).
# ID: Kirim sebuah sinar dari mata melewati setiap piksel dan lihat apa yang pertama dikenainya. Tempat-tempat
#     sebuah sinar adalah origin + t * direction. Kalau ini dimasukkan ke persamaan bola, kamu mendapat t * t
#     + 2 * b * t + c = 0 dengan solusi -b - sqrt(b * b - c) dan -b + sqrt(b * b - c). Di dalam akarnya
#     negatif? Tidak kena. Yang lebih kecil adalah sisi depannya. Dari tempat yang kena, sinar kedua pergi ke
#     lampu: kalau ada sesuatu di antaranya, ada bayangan. Di cermin, sinar ketiga terbang terus, dan fungsi
#     yang sama menghitung apa yang dilihatnya (rekursi).
# ---------------------------------------------------------------------------
b, c = -5, 21                                                        # a ball with the radius 2, 5 away / bola dengan radius 2, sejauh 5
print(-b - math.sqrt(b * b - c), -b + math.sqrt(b * b - c))  # 3.0 7.0


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Mixing up degrees and radians.
#     - Multiplying the matrices in the wrong order: the first movement is on the right.
#     - Forgetting that y goes down on the screen.
#     - Forgetting unit(): then the brightness is wrong, and t isn't a distance anymore.
#     - Taking the first ball in the list instead of the nearest one.
#     - A shadow from a ball that is BEHIND the lamp. Compare the distances.
#     - `if t:` treats 0 like nothing. Ask `if t is not None:`.
# ID: - Tertukar antara derajat dan radian.
#     - Mengalikan matriks dalam urutan yang salah: gerakan pertama ada di kanan.
#     - Lupa bahwa y berjalan ke bawah di layar.
#     - Lupa unit(): maka terangnya salah, dan t bukan jarak lagi.
#     - Mengambil bola pertama di list, bukan yang terdekat.
#     - Bayangan dari bola yang ada di BELAKANG lampu. Bandingkan jaraknya.
#     - `if t:` menganggap 0 seperti tidak ada. Tanyakan `if t is not None:`.
# ---------------------------------------------------------------------------
