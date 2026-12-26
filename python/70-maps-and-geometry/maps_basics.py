"""
Topic 70 - Maps and Geometry
Topik 70 - Peta dan Geometri
============================
EN: Topics covered in this lesson file. Read it before maps_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum maps_exercises_unsolved.py.

    1. Latitude and longitude             | Latitude dan longitude
    2. Distance on a ball                 | Jarak di permukaan bola
    3. Area from corners                  | Luas dari sudut-sudutnya
    4. A round world on a flat screen     | Dunia bulat di layar datar
    5. A place as a short word            | Tempat sebagai kata pendek
    6. The closest spot on a road         | Titik terdekat di sebuah jalan
    7. Left or right turn?                | Belok kiri atau kanan?
    8. A grid saves work                  | Grid menghemat kerja
    9. Fewer points, same picture         | Titik lebih sedikit, gambar tetap sama
   10. Cut in half and meet in the middle | Belah dua dan bertemu di tengah
   11. Common mistakes                    | Kesalahan umum

Run this file:  python maps_basics.py
EN: You need Topic 24 (algorithms). It goes well with a course about geographic information systems (GIS).
ID: Kamu butuh Topik 24 (algoritma). Cocok sebagai teman kuliah Sistem Informasi Geografis (SIG).
"""

import math


# ---------------------------------------------------------------------------
# 1. Latitude and longitude
# EN: Latitude says how far north (+) or south (-) of the equator you are, from -90 to 90. Longitude says how
#     far east (+) or west (-) of London you are, from -180 to 180. Surabaya is south and east. On a map,
#     longitude is x and latitude is y, but almost everybody writes latitude first. Mixing them up is the most
#     common mistake with maps.
# ID: Latitude (lintang) mengatakan seberapa jauh kamu di utara (+) atau selatan (-) khatulistiwa, dari -90
#     sampai 90. Longitude (bujur) mengatakan seberapa jauh kamu di timur (+) atau barat (-) London, dari -180
#     sampai 180. Surabaya ada di selatan dan timur. Di peta, longitude adalah x dan latitude adalah y, tapi
#     hampir semua orang menulis latitude dulu. Menukarnya adalah kesalahan paling umum dengan peta.
# ---------------------------------------------------------------------------
surabaya = (-7.2575, 112.7521)
print("south / selatan:", surabaya[0] < 0, " east / timur:", surabaya[1] > 0)  # south / selatan: True  east / timur: True


# ---------------------------------------------------------------------------
# 2. Distance on a ball
# EN: At the equator, one degree of longitude is about 111 km. Near the poles, the same degree is only a few
#     steps. So a**2 + b**2 with degrees is wrong. The haversine formula calculates the way over the ground.
#     The functions of math want radians: 180 degrees are pi.
# ID: Di khatulistiwa, satu derajat longitude kira-kira 111 km. Di dekat kutub, derajat yang sama hanya
#     beberapa langkah. Jadi a**2 + b**2 dengan derajat itu salah. Rumus haversine menghitung jarak di
#     permukaan. Fungsi di math butuh radian: 180 derajat adalah pi.
# ---------------------------------------------------------------------------
print(round(math.radians(180), 4), round(math.sin(math.radians(30)), 4), math.sin(30) == 0.5)  # 3.1416 0.5 False
for lat in (0, 60, 89):
    print(lat, round(2 * math.pi * 6371 / 360 * math.cos(math.radians(lat)), 1), "km")
    # 0 111.2 km
    # 60 55.6 km
    # 89 1.9 km


# ---------------------------------------------------------------------------
# 3. Area from corners (shoelace)
# EN: Every side makes a triangle with the point (0, 0). x1 * y2 - x2 * y1 is twice the area of this triangle,
#     with a plus or a minus. If you go around the whole field, everything outside of it adds up to 0.
#     zip(corners, corners[1:] + corners[:1]) gives every corner together with the next one, and the last one
#     with the first.
# ID: Setiap sisi membentuk segitiga dengan titik (0, 0). x1 * y2 - x2 * y1 adalah dua kali luas segitiga ini,
#     dengan plus atau minus. Kalau kamu mengelilingi seluruh lahan, semua yang di luarnya berjumlah 0.
#     zip(corners, corners[1:] + corners[:1]) memberi setiap sudut bersama sudut berikutnya, dan yang terakhir
#     dengan yang pertama.
# ---------------------------------------------------------------------------
names = ["a", "b", "c"]
print(list(zip(names, names[1:] + names[:1])))          # [('a', 'b'), ('b', 'c'), ('c', 'a')]


# ---------------------------------------------------------------------------
# 4. A round world on a flat screen
# EN: No flat map is right everywhere. Web maps use the Mercator projection: angles are right, so a street
#     corner looks like a street corner, but countries near the poles look much too big. The map is cut into
#     pictures (tiles), and the app loads only the ones you see. Each zoom step has 4 times as many.
# ID: Tidak ada peta datar yang benar di semua tempat. Peta web memakai proyeksi Mercator: sudutnya benar,
#     jadi sudut jalan terlihat seperti sudut jalan, tapi negara di dekat kutub terlihat terlalu besar.
#     Petanya dipotong menjadi gambar-gambar (tile), dan aplikasinya hanya memuat yang kamu lihat. Setiap
#     langkah zoom punya 4 kali lebih banyak.
# ---------------------------------------------------------------------------
print([4 ** zoom for zoom in (0, 1, 10)])               # [1, 4, 1048576]
print("too tall at 60 degrees / terlalu tinggi di 60 derajat:", round(1 / math.cos(math.radians(60)), 1), "x")  # too tall at 60 degrees / terlalu tinggi di 60 derajat: 2.0 x


# ---------------------------------------------------------------------------
# 5. A place as a short word (geohash)
# EN: It is a guessing game: is the number in the upper or in the lower half? Every answer is one bit and
#     makes the area half as big. With longitude and latitude taking turns, you get a small rectangle. 5 bits
#     are one letter. A longer word is a smaller rectangle.
# ID: Ini permainan tebak-tebakan: angkanya di setengah atas atau setengah bawah? Setiap jawaban adalah satu
#     bit dan membuat areanya setengah lebih kecil. Dengan longitude dan latitude bergantian, kamu mendapat
#     sebuah persegi panjang kecil. 5 bit adalah satu huruf. Kata yang lebih panjang berarti persegi panjang
#     yang lebih kecil.
# ---------------------------------------------------------------------------
low, high, bits = -180, 180, ""
for _ in range(5):
    middle = (low + high) / 2
    if 112.7521 >= middle:
        low, bits = middle, bits + "1"
    else:
        high, bits = middle, bits + "0"
print(bits, int(bits, 2), (low, high))                  # 11010 26 (112.5, 123.75)


# ---------------------------------------------------------------------------
# 6. The closest spot on a road
# EN: Go from a in the direction of b. The formula for the share tells you where you are right next to the
#     point: 0 is a, 1 is b, 0.5 is the middle. Below 0 or above 1, the road has already ended, so the end
#     itself is the closest spot.
# ID: Jalan dari a ke arah b. Rumus bagian (share) memberi tahu di mana kamu tepat di sebelah titiknya: 0
#     adalah a, 1 adalah b, 0.5 adalah tengahnya. Di bawah 0 atau di atas 1, jalannya sudah habis, jadi
#     ujungnya sendiri adalah titik terdekat.
# ---------------------------------------------------------------------------
def closest(point, a, b):
    share = ((point[0] - a[0]) * (b[0] - a[0]) + (point[1] - a[1]) * (b[1] - a[1])) / math.dist(a, b) ** 2
    share = min(max(share, 0), 1)
    return a[0] + share * (b[0] - a[0]), a[1] + share * (b[1] - a[1])


print(closest((3, 4), (0, 0), (10, 0)), closest((15, 4), (0, 0), (10, 0)))  # (3.0, 0.0) (10, 0)


# ---------------------------------------------------------------------------
# 7. Left or right turn?
# EN: You walk from a to b and then to c. Do you turn left? One small formula answers this, and with it you
#     can build a fence, check if roads cross, or find out if a point is inside. More than 0: left. Less than
#     0: right. 0: straight on.
# ID: Kamu berjalan dari a ke b lalu ke c. Apakah kamu belok kiri? Satu rumus kecil menjawabnya, dan dengannya
#     kamu bisa membuat pagar, memeriksa apakah dua jalan berpotongan, atau mengetahui apakah sebuah titik ada
#     di dalam. Lebih dari 0: kiri. Kurang dari 0: kanan. 0: lurus.
# ---------------------------------------------------------------------------
def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


print(turn((0, 0), (1, 0), (2, 1)), turn((0, 0), (1, 0), (2, -1)), turn((0, 0), (1, 0), (2, 0)))  # 1 -1 0


# ---------------------------------------------------------------------------
# 8. A grid saves work
# EN: 30000 places and 30000 shops are 900 million pairs. But a shop on the other side of the town can't be
#     near. Put every shop into a square of a grid, with a dict from (column, row) to a list. If the squares
#     are as big as the radius, a shop within the radius is in your own square or in one of the 8 next to it.
#     // rounds down also for negative numbers, int() doesn't.
# ID: 30000 tempat dan 30000 toko adalah 900 juta pasangan. Tapi toko di sisi lain kota tidak mungkin dekat.
#     Masukkan setiap toko ke sebuah kotak dari grid, dengan dict dari (kolom, baris) ke sebuah list. Kalau
#     kotaknya sebesar radius, toko di dalam radius ada di kotakmu sendiri atau di salah satu dari 8 di
#     sebelahnya. // membulatkan ke bawah juga untuk angka negatif, int() tidak.
# ---------------------------------------------------------------------------
print(-7 // 5, int(-7 / 5), 7 // 5)                     # -2 -1 1


# ---------------------------------------------------------------------------
# 9. Fewer points, same picture
# EN: A phone saves a point every second, also on a straight road. Douglas-Peucker keeps only the points that
#     matter: draw a straight line from the first to the last point. If all others are close to it, throw them
#     away. If not, the farthest one is important: cut there and do the same with both parts (recursion).
# ID: Ponsel menyimpan satu titik setiap detik, juga di jalan yang lurus. Douglas-Peucker menyimpan hanya
#     titik yang penting: tarik garis lurus dari titik pertama ke titik terakhir. Kalau semua yang lain dekat
#     dengan garis itu, buang. Kalau tidak, yang terjauh itu penting: potong di sana dan lakukan hal yang sama
#     dengan kedua bagian (rekursi).
# ---------------------------------------------------------------------------
left, right = [1, 2, 3], [3, 4, 5]
print(left[:-1] + right)  # the point in the middle only once / titik di tengah hanya sekali


# ---------------------------------------------------------------------------
# 10. Cut in half and meet in the middle (divide and conquer)
# EN: The closest pair is in the left half, in the right half, or it goes over the border. The first two are
#     the same task again, only smaller. For the third, only points in a small strip around the border matter.
#     If you sort this strip by y, every point has to be compared with only a few neighbors.
# ID: Pasangan terdekat ada di setengah kiri, di setengah kanan, atau melewati perbatasannya. Dua yang pertama
#     adalah tugas yang sama lagi, hanya lebih kecil. Untuk yang ketiga, hanya titik-titik di lajur sempit
#     sekitar perbatasan yang penting. Kalau lajur ini diurutkan menurut y, setiap titik hanya perlu
#     dibandingkan dengan beberapa tetangga.
# ---------------------------------------------------------------------------
points = 20000
print(points * (points - 1) // 2, "pairs / pasangan, or / atau", round(points * math.log2(points)), "steps / langkah")  # 199990000 pairs / pasangan, or / atau 285754 steps / langkah


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Latitude and longitude mixed up: your shop is suddenly in the ocean.
#     - Degrees given to math.sin or math.tan.
#     - The Pythagorean theorem with degrees. It is only right for x and y in meters.
#     - == with decimal numbers from geometry. Compare with a small tolerance (math.isclose).
#     - Comparing distances with sqrt. d ** 2 <= r ** 2 is faster and exact for whole numbers.
#     - Publishing GPS data without thinking: the first point of a run is often somebody's home.
# ID: - Latitude dan longitude tertukar: tokomu tiba-tiba ada di laut.
#     - Derajat diberikan ke math.sin atau math.tan.
#     - Teorema Pythagoras dengan derajat. Itu hanya benar untuk x dan y dalam meter.
#     - == dengan angka desimal dari geometri. Bandingkan dengan toleransi kecil (math.isclose).
#     - Membandingkan jarak dengan sqrt. d ** 2 <= r ** 2 lebih cepat dan tepat untuk bilangan bulat.
#     - Mempublikasikan data GPS tanpa berpikir: titik pertama sebuah lari sering kali rumah seseorang.
# ---------------------------------------------------------------------------
