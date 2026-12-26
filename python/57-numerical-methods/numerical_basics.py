"""
Topic 57 - Numerical Methods
Topik 57 - Metode Numerik
============================
EN: Topics covered in this lesson file. Read it before numerical_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum numerical_exercises_unsolved.py.

    1. Computers round                     | Komputer membulatkan
    2. The dangerous minus                 | Pengurangan yang berbahaya
    3. Halving: bisection                  | Membelah dua: bisection
    4. Sliding down the tangent: Newton    | Meluncur di garis singgung: Newton
    5. The bottom of a valley              | Dasar sebuah lembah
    6. One curve through all points        | Satu kurva melewati semua titik
    7. Areas: trapezoids and Simpson       | Luas: trapesium dan Simpson
    8. Let the error decide                | Biarkan kesalahannya yang menentukan
    9. Guess, correct, repeat              | Tebak, perbaiki, ulangi
   10. Predicting the future: Euler        | Meramal masa depan: Euler
   11. Four looks per step: Runge-Kutta    | Empat kali melihat per langkah: Runge-Kutta
   12. Common mistakes                     | Kesalahan umum

Run this file:  python numerical_basics.py
EN: You only need Topic 12. It is a good companion for a course about numerical methods. Libraries like SciPy
    do all of this for you, but then you should know when they fail.
ID: Kamu hanya butuh Topik 12. Cocok sebagai teman kuliah Metode Numerik. Library seperti SciPy melakukan
    semua ini untukmu, tapi kamu tetap perlu tahu kapan hasilnya bisa salah.
"""

import math


# ---------------------------------------------------------------------------
# 1. Computers round
# EN: A float has about 16 digits, and most fractions don't fit into it, not even 0.1. So never compare floats
#     with ==. Ask whether they are close enough: abs(a - b) <= tolerance, or math.isclose. "Exact to 0.001"
#     is a normal answer in numerical work.
# ID: Sebuah float punya kira-kira 16 digit, dan kebanyakan pecahan tidak muat di dalamnya, bahkan 0.1 pun
#     tidak. Jadi jangan pernah membandingkan float dengan ==. Tanyakan apakah keduanya cukup dekat: abs(a -
#     b) <= tolerance, atau math.isclose. "Tepat sampai 0.001" adalah jawaban yang wajar di metode numerik.
# ---------------------------------------------------------------------------
print(0.1 + 0.2 == 0.3, 0.1 + 0.2, math.isclose(0.1 + 0.2, 0.3))  # False 0.30000000000000004 True
print(1e16 + 1 - 1e16)                                  # 0.0


# ---------------------------------------------------------------------------
# 2. The dangerous minus (cancellation)
# EN: If you subtract two almost equal numbers, the correct digits disappear and the rounding errors stay.
#     sqrt(x + 1) - sqrt(x) for a huge x is an example. Often you can write the same thing without the minus:
#     1 / (sqrt(x + 1) + sqrt(x)). A quadratic equation has the same problem: -b + sqrt(b * b - 4 * a * c) is
#     nearly 0 if b is huge and positive. -b - sqrt(...) isn't dangerous then, because both parts have the
#     same sign.
# ID: Kalau kamu mengurangkan dua angka yang hampir sama, digit yang benar hilang dan kesalahan pembulatannya
#     tersisa. Contohnya sqrt(x + 1) - sqrt(x) untuk x yang sangat besar. Sering kali kamu bisa menulis hal
#     yang sama tanpa pengurangan: 1 / (sqrt(x + 1) + sqrt(x)). Persamaan kuadrat punya masalah yang sama: -b
#     + sqrt(b * b - 4 * a * c) hampir 0 kalau b sangat besar dan positif. -b - sqrt(...) saat itu tidak
#     berbahaya, karena kedua bagiannya bertanda sama.
# ---------------------------------------------------------------------------
x = 10 ** 15
print(math.sqrt(x + 1) - math.sqrt(x), 1 / (math.sqrt(x + 1) + math.sqrt(x)))  # 1.862645149230957e-08 1.5811388300841893e-08


# ---------------------------------------------------------------------------
# 3. Halving (bisection)
# EN: f(1) is negative and f(2) is positive, and f has no jumps. So it is 0 somewhere between 1 and 2. Look at
#     the middle: its sign tells you which half to keep. Every call halves the area: 10 calls make it 1000
#     times smaller, 20 calls a million times. Slow, but it can't fail.
# ID: f(1) negatif dan f(2) positif, dan f tidak punya lompatan. Jadi di suatu tempat antara 1 dan 2 nilainya
#     0. Lihat tengahnya: tandanya memberi tahu paruh mana yang harus disimpan. Setiap panggilan membelah dua
#     daerahnya: 10 panggilan membuatnya 1000 kali lebih kecil, 20 panggilan sejuta kali. Lambat, tapi tidak
#     bisa gagal.
# ---------------------------------------------------------------------------
low, high = 1, 2                                                     # x ** 2 - 2 == 0
for _ in range(4):
    middle = (low + high) / 2
    if middle ** 2 - 2 < 0:
        low = middle
    else:
        high = middle
    print((low, high), end=" ")
print()


# ---------------------------------------------------------------------------
# 4. Sliding down the tangent (Newton's method)
# EN: Stand on the curve at x, follow the tangent down to 0, and stand there next: x - f(x) / slope(x). Close
#     to the solution, every step doubles the number of correct digits. But it needs the slope, and it can
#     fail: where the slope is 0, the tangent never reaches 0, and some curves send you back and forth
#     forever. So always limit the steps.
# ID: Berdirilah di kurva pada x, ikuti garis singgungnya turun sampai 0, lalu berdiri di sana: x - f(x) /
#     slope(x). Di dekat solusinya, setiap langkah menggandakan jumlah digit yang benar. Tapi butuh
#     kemiringan, dan bisa gagal: kalau kemiringannya 0, garis singgungnya tidak pernah sampai ke 0, dan
#     beberapa kurva membuatmu bolak-balik selamanya. Jadi selalu batasi jumlah langkahnya.
# ---------------------------------------------------------------------------
x = 1
for _ in range(5):
    x = x - (x ** 2 - 2) / (2 * x)
    print(x, end=" ")
print()


# ---------------------------------------------------------------------------
# 5. The bottom of a valley (ternary search)
# EN: Which price gives the smallest loss? If the curve goes down and then up, two looks are enough to throw a
#     third away. Take two places at 1/3 and 2/3. If the left one is lower, the bottom can't be right of the
#     right place. To find the highest place instead, search the lowest place of -f.
# ID: Harga mana yang memberi kerugian terkecil? Kalau kurvanya turun lalu naik, dua kali melihat cukup untuk
#     membuang sepertiganya. Ambil dua tempat di 1/3 dan 2/3. Kalau yang kiri lebih rendah, dasarnya tidak
#     mungkin di sebelah kanan tempat yang kanan. Untuk mencari tempat tertinggi, cari tempat terendah dari
#     -f.
# ---------------------------------------------------------------------------
def loss(price):
    return (price - 7) ** 2 + 3


print(loss(0 + 10 / 3) < loss(10 - 10 / 3))             # False


# ---------------------------------------------------------------------------
# 6. One curve through all points (interpolation)
# EN: You measured at 8, 10 and 12 o'clock. What was it at 11? For every point, (x - other) / (place - other)
#     is 1 at its own place and 0 at the other place. Multiply this for all others, and you get a curve that
#     only "sees" its own point. The sum of y * curve goes through all points. Don't use it with many points
#     or far outside of them: such curves swing wildly.
# ID: Kamu mengukur pada jam 8, 10, dan 12. Berapa nilainya pada jam 11? Untuk setiap titik, (x - other) /
#     (place - other) bernilai 1 di tempatnya sendiri dan 0 di tempat yang lain. Kalikan ini untuk semua titik
#     lain, dan kamu mendapat kurva yang hanya "melihat" titiknya sendiri. Jumlah dari y * kurva melewati
#     semua titik. Jangan memakainya dengan banyak titik atau jauh di luar titik-titiknya: kurva seperti itu
#     berayun liar.
# ---------------------------------------------------------------------------
def only_ten(x):
    return (x - 8) / (10 - 8) * (x - 12) / (10 - 12)


print(only_ten(8), only_ten(10), only_ten(12), only_ten(11))  # 0.0 1.0 -0.0 0.75


# ---------------------------------------------------------------------------
# 7. Areas (numerical integration)
# EN: Most areas have no formula. Cut them into strips. If every strip is a trapezoid, twice as many strips
#     make the error 4 times smaller. Simpson lays a parabola over every pair of strips: with the weights 1,
#     4, 2, 4, ..., 4, 1 the error becomes 16 times smaller. That is why the number of strips must be even.
# ID: Kebanyakan luas tidak punya rumus. Potong menjadi lajur-lajur. Kalau setiap lajur berupa trapesium, dua
#     kali lebih banyak lajur membuat kesalahannya 4 kali lebih kecil. Simpson meletakkan parabola di atas
#     setiap pasang lajur: dengan bobot 1, 4, 2, 4, ..., 4, 1 kesalahannya menjadi 16 kali lebih kecil. Karena
#     itu jumlah lajurnya harus genap.
# ---------------------------------------------------------------------------
for parts in (4, 8, 16):                                             # sin from 0 to pi: exactly 2 / tepat 2
    h = math.pi / parts
    inside = [math.sin(number * h) for number in range(1, parts)]
    trapezoids = h * sum(inside)
    parabolas = h / 3 * (4 * sum(inside[::2]) + 2 * sum(inside[1::2]))
    print(parts, round(2 - trapezoids, 7), round(parabolas - 2, 7))
    # 4 0.1038811 0.0045598
    # 8 0.0257684 0.0002692
    # 16 0.0064297 1.66e-05


# ---------------------------------------------------------------------------
# 8. Let the error decide (adaptive methods)
# EN: How do you know the error if you don't know the answer? Calculate twice, once roughly and once more
#     finely. If both agree, you are done. If not, cut this part into halves and look at each of them again.
#     So the work goes where the curve is difficult. For Simpson, the finer result is about 15 times better
#     than the difference between the two.
# ID: Bagaimana mengetahui kesalahannya kalau kamu tidak tahu jawabannya? Hitung dua kali, sekali secara kasar
#     dan sekali lebih halus. Kalau keduanya cocok, selesai. Kalau tidak, belah bagian ini menjadi dua dan
#     periksa masing-masing lagi. Jadi kerjanya terpusat di tempat kurvanya sulit. Untuk Simpson, hasil yang
#     lebih halus kira-kira 15 kali lebih baik daripada selisih keduanya.
# ---------------------------------------------------------------------------
rough = math.pi / 6 * (0 + 4 * 1 + 0)                                # sin, 2 strips / 2 lajur
fine = math.pi / 12 * (0 + 4 * math.sin(math.pi / 4) + 2 * 1 + 4 * math.sin(3 * math.pi / 4) + 0)
print(round(rough - fine, 4), round((rough - fine) / 15, 4), round(fine - 2, 4))  # 0.0898 0.006 0.0046


# ---------------------------------------------------------------------------
# 9. Guess, correct, repeat (Gauss-Seidel)
# EN: 4x + y = 9 and 2x + 5y = 9. Guess x = y = 0. The first row says x = (9 - y) / 4, the second one y = (9 -
#     2x) / 5. Use them again and again, always with the newest numbers. If the numbers on the diagonal are
#     the biggest of their row, this always settles. For millions of equations it is much cheaper than
#     elimination. If it doesn't settle, the numbers explode until they are inf or nan. Careful: every
#     comparison with nan is False.
# ID: 4x + y = 9 dan 2x + 5y = 9. Tebak x = y = 0. Baris pertama berkata x = (9 - y) / 4, baris kedua y = (9 -
#     2x) / 5. Pakai berulang kali, selalu dengan angka terbaru. Kalau angka di diagonal adalah yang terbesar
#     di barisnya, ini selalu menjadi tenang. Untuk jutaan persamaan, cara ini jauh lebih murah daripada
#     eliminasi. Kalau tidak menjadi tenang, angkanya meledak sampai inf atau nan. Hati-hati: setiap
#     perbandingan dengan nan bernilai False.
# ---------------------------------------------------------------------------
x = y = 0
for _ in range(4):
    x = (9 - y) / 4
    y = (9 - 2 * x) / 5
    print((round(x, 5), round(y, 5)), end=" ")
print()
print(math.nan > 0.1, math.nan <= 0.1)                  # False False


# ---------------------------------------------------------------------------
# 10. Predicting the future (Euler's method)
# EN: You often don't know a formula for something, but you know how fast it changes: a cup of tea cools
#     faster when it is hotter. change = -0.1 * (tea - room) per minute. Euler: go a small step with the speed
#     of this moment, then look again. Smaller steps are better, but the error only halves with half the step.
# ID: Sering kali kamu tidak tahu rumus untuk sesuatu, tapi tahu seberapa cepat ia berubah: secangkir teh
#     mendingin lebih cepat saat lebih panas. perubahan = -0.1 * (teh - ruangan) per menit. Euler: melangkah
#     sedikit dengan kecepatan saat ini, lalu lihat lagi. Langkah yang lebih kecil lebih baik, tapi
#     kesalahannya hanya menjadi setengah kalau langkahnya setengah.
# ---------------------------------------------------------------------------
exact = 25 + 65 * math.exp(-1)
for steps in (10, 20, 40):
    tea = 90
    for _ in range(steps):
        tea += 10 / steps * -0.1 * (tea - 25)
    print(steps, round(tea, 3), round(exact - tea, 3))
    # 10 47.664 1.248
    # 20 48.302 0.611
    # 40 48.61 0.302


# ---------------------------------------------------------------------------
# 11. Four looks per step (Runge-Kutta)
# EN: Euler uses the speed at the beginning of a step, although it changes on the way. Runge-Kutta takes test
#     steps and looks at the speed four times: at the start, twice in the middle, and at the end. Half the
#     step makes the error 16 times smaller. With several numbers (position and velocity), keep them in a list
#     and do the same with each of them.
# ID: Euler memakai kecepatan di awal langkah, padahal kecepatannya berubah di jalan. Runge-Kutta mengambil
#     langkah percobaan dan melihat kecepatannya empat kali: di awal, dua kali di tengah, dan di akhir.
#     Setengah langkah membuat kesalahannya 16 kali lebih kecil. Kalau angkanya beberapa (posisi dan
#     kecepatan), simpan di list dan lakukan hal yang sama untuk masing-masing.
# ---------------------------------------------------------------------------
def cool(tea):
    return -0.1 * (tea - 25)


tea, h = 90, 5                                                       # only two steps of 5 minutes / hanya dua langkah 5 menit
for _ in range(2):
    k1 = cool(tea)
    k2 = cool(tea + h / 2 * k1)
    k3 = cool(tea + h / 2 * k2)
    k4 = cool(tea + h * k3)
    tea += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
print(round(tea, 3), round(tea - exact, 3))             # 48.931 0.019
print([value + 2 * speed for value, speed in zip([1.0, 5.0], [0.5, -1.0])])  # [2.0, 3.0]


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Comparing floats with ==, or waiting in a loop for exactly 0. Use a tolerance.
#     - A tolerance that is too small. Near 1000000, floats can't come closer than about 1e-10, so the loop
#       never ends.
#     - No limit for the number of steps.
#     - Trusting one result. Calculate again with half the step: do the digits stay the same?
#     - Using a value that is already new while you still calculate the old step, for example the new position
#       for the old velocity.
# ID: - Membandingkan float dengan ==, atau menunggu tepat 0 di dalam loop. Pakai toleransi.
#     - Toleransi yang terlalu kecil. Di sekitar 1000000, float tidak bisa lebih dekat dari kira-kira 1e-10,
#       jadi loop-nya tidak pernah selesai.
#     - Tidak membatasi jumlah langkah.
#     - Mempercayai satu hasil. Hitung lagi dengan setengah langkah: apakah digitnya tetap sama?
#     - Memakai nilai yang sudah baru saat masih menghitung langkah yang lama, misalnya posisi baru untuk
#       kecepatan lama.
# ---------------------------------------------------------------------------
