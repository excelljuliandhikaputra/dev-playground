"""
Topic 17 - Statistics for Data
Topik 17 - Statistik untuk Data
===============================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. The center: mean, median, mode      | Pusat data: mean, median, modus
    2. The spread: range, variance, std    | Sebaran: range, varians, simpangan baku
    3. Quartiles, IQR and outliers         | Kuartil, IQR, dan outlier
    4. The normal distribution             | Distribusi normal
    5. Z-scores (standardization)          | Z-score (standardisasi)
    6. Min-max scaling                     | Skala min-max
    7. Correlation                         | Korelasi
    8. Probability by simulation           | Peluang lewat simulasi
    9. Samples and uncertainty             | Sampel dan ketidakpastian
   10. Common mistakes                     | Kesalahan umum

Run this file:  python statistics_basics.py
EN: You need NumPy and pandas (Topic 14 and 15). No new library.
    No difficult formulas: every idea is shown with a few numbers you can
    check with a calculator. Do that once per section, it really helps.
ID: Kamu butuh NumPy dan pandas (Topik 14 dan 15). Tidak ada library baru.
    Tidak ada rumus sulit: setiap ide ditunjukkan dengan beberapa angka yang
    bisa kamu cek dengan kalkulator. Lakukan sekali per bagian, sangat membantu.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError:
    print("NumPy or pandas is not installed. Run: python -m pip install numpy pandas")
    print("NumPy atau pandas belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

from pathlib import Path

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. The center: mean, median, mode
# EN: MEAN   = sum / how many. Every value counts, so one extreme value pulls it.
#     MEDIAN = the middle value after sorting. Extreme values barely matter.
#     MODE   = the value that appears most often.
#     Mean far away from the median? Then there are extreme values: look at them.
# ID: MEAN   = jumlah / banyaknya. Semua nilai ikut, jadi satu nilai ekstrem
#              bisa menariknya.
#     MEDIAN = nilai tengah setelah diurutkan. Hampir tidak terpengaruh nilai ekstrem.
#     MODUS  = nilai yang paling sering muncul.
#     Mean jauh dari median? Berarti ada nilai ekstrem: periksa.
# ---------------------------------------------------------------------------
money = np.array([20, 25, 25, 30, 35])          # pocket money, x1000 rupiah / uang saku, ribu rupiah
print(money.mean())                                     # 27.0
print(np.median(money))                                 # 25.0
print(pd.Series(money).mode().tolist())                 # [25]

with_rich_friend = np.array([20, 25, 25, 30, 500])
print(with_rich_friend.mean())                          # 120.0
print(np.median(with_rich_friend))                      # 25.0
# EN: One rich friend moved the mean from 27 to 120. The median did not move.
# ID: Satu teman kaya menggeser mean dari 27 ke 120. Mediannya tidak bergeser.


# ---------------------------------------------------------------------------
# 2. The spread: range, variance, standard deviation
# EN: Two classes can have the same mean but feel totally different.
#     RANGE    = highest - lowest
#     VARIANCE = the average of the squared distances to the mean
#     STD      = square root of the variance: "how far is a typical value from
#                the mean?", in the same unit as the data.
#     Step by step for [60, 70, 80]: mean 70, distances -10 0 10, squared
#     100 0 100, average 66.67, square root 8.16.
#     ddof=0 divides by n (you have EVERYBODY: a population).
#     ddof=1 divides by n - 1 (you only have a SAMPLE).
#     NumPy uses ddof=0, pandas uses ddof=1. That is why they disagree!
# ID: Dua kelas bisa punya mean sama tapi rasanya sangat berbeda.
#     RANGE    = tertinggi - terendah
#     VARIANS  = rata-rata dari kuadrat jarak ke mean
#     STD      = akar dari varians: "seberapa jauh nilai pada umumnya dari
#                mean?", dalam satuan yang sama dengan datanya.
#     Langkah untuk [60, 70, 80]: lihat angka di atas.
#     ddof=0 membagi dengan n (kamu punya SEMUA datanya: populasi).
#     ddof=1 membagi dengan n - 1 (kamu hanya punya SAMPEL).
#     NumPy memakai ddof=0, pandas memakai ddof=1. Karena itu hasilnya beda!
# ---------------------------------------------------------------------------
calm = np.array([68, 70, 72])
wild = np.array([40, 70, 100])
print(calm.mean(), wild.mean())                         # 70.0 70.0
print(wild.max() - wild.min())                          # 60
print(round(calm.std(), 2), round(wild.std(), 2))       # 1.63 24.49

three = np.array([60, 70, 80])
distances = three - three.mean()
print(distances.tolist())                               # [-10.0, 0.0, 10.0]
print(round((distances ** 2).mean(), 2))                # 66.67
print(round(three.std(), 2))                            # 8.16
print(round(three.std(ddof=1), 2), pd.Series(three).std())  # 10.0 10.0


# ---------------------------------------------------------------------------
# 3. Quartiles, IQR and outliers
# EN: Q1 = 25% of the values are below it. Q2 = the median. Q3 = 75% are below.
#     IQR = Q3 - Q1, the width of the middle half (the box in a box plot).
#     A common rule: a value is an OUTLIER when it is
#         below Q1 - 1.5 * IQR   or   above Q3 + 1.5 * IQR
#     An outlier is not automatically wrong. Ask first: a typo or a real case?
# ID: Q1 = 25% nilai ada di bawahnya. Q2 = median. Q3 = 75% ada di bawahnya.
#     IQR = Q3 - Q1, lebar separuh data yang di tengah (kotak pada box plot).
#     Aturan umum: sebuah nilai adalah OUTLIER kalau
#         di bawah Q1 - 1.5 * IQR   atau   di atas Q3 + 1.5 * IQR
#     Outlier belum tentu salah. Tanya dulu: salah ketik atau memang nyata?
# ---------------------------------------------------------------------------
minutes = np.array([10, 15, 20, 25, 30, 35, 120])
q1, q2, q3 = np.percentile(minutes, [25, 50, 75])
iqr = q3 - q1
print(q1, q2, q3, iqr)                                  # 17.5 25.0 32.5 15.0
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(low, high)                                        # -5.0 55.0
print(minutes[(minutes < low) | (minutes > high)].tolist())  # [120]


# ---------------------------------------------------------------------------
# 4. The normal distribution
# EN: Heights, measurement errors and many exam scores look like a hill: most
#     values near the mean, few far away. For such data:
#         about 68% lies within 1 std of the mean
#         about 95% lies within 2 std, and almost everything within 3 std
#     rng.normal(mean, std, how_many) makes random numbers like that.
# ID: Tinggi badan, kesalahan ukur, dan banyak nilai ujian berbentuk seperti
#     bukit: kebanyakan dekat mean, sedikit yang jauh. Untuk data seperti itu:
#         sekitar 68% ada dalam jarak 1 std dari mean
#         sekitar 95% dalam jarak 2 std, dan hampir semuanya dalam 3 std
#     rng.normal(mean, std, banyaknya) membuat angka acak seperti itu.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(17)
exam = rng.normal(70, 10, 100_000)
print(round(exam.mean(), 1), round(exam.std(), 1))      # 70.0 10.0
print(round(((exam > 60) & (exam < 80)).mean(), 2))     # 0.68
print(round(((exam > 50) & (exam < 90)).mean(), 2))     # 0.95
# EN: (a boolean array).mean() = the share of True values. Remember this trick.
# ID: (array boolean).mean() = proporsi nilai True. Ingat trik ini.


# ---------------------------------------------------------------------------
# 5. Z-scores (standardization)
# EN: z = (value - mean) / std. "How many std above or below the mean?"
#     It makes different things comparable. Ani got 80 in Calculus and 85 in
#     English. Which result is more special? Look at the class.
#     Many ML models need this step (StandardScaler in Topic 20 does exactly it).
# ID: z = (nilai - mean) / std. "Berapa std di atas atau di bawah mean?"
#     Ini membuat hal yang berbeda bisa dibandingkan. Ani dapat 80 di Calculus
#     dan 85 di English. Mana yang lebih istimewa? Lihat kelasnya.
#     Banyak model ML butuh langkah ini (StandardScaler di Topik 20 persis ini).
# ---------------------------------------------------------------------------
print((80 - 60) / 10)                                   # 2.0
print((85 - 80) / 5)                                    # 1.0
# EN: Calculus: mean 60, std 10 -> z = 2. English: mean 80, std 5 -> z = 1.
#     So the 80 in Calculus is the more special result.
# ID: Calculus: mean 60, std 10 -> z = 2. English: mean 80, std 5 -> z = 1.
#     Jadi nilai 80 di Calculus lebih istimewa.
z = (three - three.mean()) / three.std()
print(np.round(z, 2).tolist())                          # [-1.22, 0.0, 1.22]
print(round(z.mean(), 2), round(z.std(), 2))            # 0.0 1.0


# ---------------------------------------------------------------------------
# 6. Min-max scaling
# EN: scaled = (value - min) / (max - min). The lowest becomes 0, the highest 1.
#     For a table, use axis=0 so every COLUMN is scaled on its own.
# ID: scaled = (nilai - min) / (max - min). Yang terendah jadi 0, tertinggi jadi 1.
#     Untuk tabel, pakai axis=0 supaya setiap KOLOM diskalakan sendiri-sendiri.
# ---------------------------------------------------------------------------
print(((three - three.min()) / (three.max() - three.min())).tolist())  # [0.0, 0.5, 1.0]
table = np.array([[2, 100], [4, 300], [6, 200]])
lowest, highest = table.min(axis=0), table.max(axis=0)
print(((table - lowest) / (highest - lowest)).tolist())  # [[0.0, 0.0], [0.5, 1.0], [1.0, 0.5]]


# ---------------------------------------------------------------------------
# 7. Correlation
# EN: The correlation r tells how well two numbers move together on a line:
#         r close to  1   both go up together
#         r close to -1   one goes up, the other goes down
#         r close to  0   no straight-line relation
#     np.corrcoef(x, y) returns a 2x2 table; the number you want is at [0, 1].
#     CORRELATION IS NOT CAUSATION: ice cream sales and drowning go up together,
#     because of a third thing: hot weather.
# ID: Korelasi r menunjukkan seberapa baik dua angka bergerak bersama pada satu
#     garis: dekat 1 (naik bersama), dekat -1 (satu naik, satu turun), dekat 0
#     (tidak ada hubungan garis lurus).
#     np.corrcoef(x, y) mengembalikan tabel 2x2; angka yang kamu mau ada di [0, 1].
#     KORELASI BUKAN SEBAB-AKIBAT: penjualan es krim dan kasus tenggelam naik
#     bersama, karena hal ketiga: cuaca panas.
# ---------------------------------------------------------------------------
hours = np.array([1, 2, 3, 4, 5])
marks = np.array([50, 58, 61, 72, 80])
print(round(np.corrcoef(hours, marks)[0, 1], 3))        # 0.988

habits = pd.read_csv(HERE / "study_habits.csv")     # made-up data / data rekaan
relation = habits.corr(numeric_only=True)["final_score"].round(2)
print(relation.sort_values(ascending=False).to_string())
# final_score         1.00
# study_hours         0.80
# attendance          0.44
# sleep_hours         0.43
# assignments_done    0.29
# student_id          0.03
# commute_minutes    -0.08
# EN: .corr() compares every number column with every other one. student_id is
#     only a label: its small value is pure chance.
# ID: .corr() membandingkan setiap kolom angka dengan yang lain. student_id
#     hanya label: nilainya yang kecil itu kebetulan belaka.


# ---------------------------------------------------------------------------
# 8. Probability by simulation
# EN: Probability = the share of times something happens in the long run.
#     Can't calculate it? Let the computer try it 100,000 times and count.
#     The chance of a 6 with one die is 1/6 = 0.1667.
# ID: Peluang = proporsi terjadinya sesuatu dalam jangka panjang.
#     Tidak bisa menghitungnya? Biarkan komputer mencoba 100.000 kali lalu hitung.
#     Peluang muncul angka 6 dengan satu dadu adalah 1/6 = 0.1667.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(1)
for tries in (10, 1000, 100_000):
    dice = rng.integers(1, 7, tries)            # 1 to 6, the 7 is not included / 7 tidak ikut
    print(tries, round((dice == 6).mean(), 4))
    # 10 0.2
    # 1000 0.162
    # 100000 0.1666
# EN: More tries, closer to 0.1667. (law of large numbers)
# ID: Makin banyak percobaan, makin dekat ke 0.1667. (hukum bilangan besar)

both = rng.integers(1, 7, size=(100_000, 2))    # one row = two dice / satu baris = dua dadu
print(round((both.sum(axis=1) == 7).mean(), 2))         # 0.17


# ---------------------------------------------------------------------------
# 9. Samples and uncertainty
# EN: You ask 40 students, not all 30,000. Another 40 give another mean. How far
#     off can it be? The STANDARD ERROR = std / sqrt(n) estimates that, and
#         mean - 1.96 * SE   to   mean + 1.96 * SE
#     is the 95% CONFIDENCE INTERVAL: a method that catches the real mean about
#     95 times out of 100. 4 times more data makes the interval 2 times narrower.
#     (For small samples, below about 30, a slightly larger number than 1.96 is
#     used. We ignore that here.)
# ID: Kamu bertanya ke 40 mahasiswa, bukan semua 30.000. 40 orang lain memberi
#     mean lain. Seberapa jauh melesetnya? STANDARD ERROR = std / akar(n)
#     memperkirakannya, dan mean - 1.96 * SE sampai mean + 1.96 * SE adalah
#     CONFIDENCE INTERVAL 95%: metode yang menangkap mean sebenarnya sekitar 95
#     dari 100 kali. Data 4 kali lebih banyak membuat intervalnya 2 kali lebih sempit.
#     (Untuk sampel kecil, di bawah sekitar 30, dipakai angka yang sedikit lebih
#     besar dari 1.96. Di sini kita abaikan.)
# ---------------------------------------------------------------------------
sample = habits["final_score"].head(40)
error = sample.std() / np.sqrt(len(sample))     # pandas std = ddof=1, right for a sample / cocok untuk sampel
print(round(sample.mean(), 2), round(error, 2))         # 68.06 1.98
print(round(sample.mean() - 1.96 * error, 2), round(sample.mean() + 1.96 * error, 2))  # 64.18 71.93
print(round(habits["final_score"].mean(), 2))           # 68.6


# ---------------------------------------------------------------------------
# 10. Common mistakes / Kesalahan umum
#
# np.std(sample) vs sample.std()  -> different answers: ddof=0 and ddof=1. Choose on purpose.
#                                    hasilnya beda: ddof=0 dan ddof=1. Pilih dengan sadar.
# np.corrcoef(x, y)               -> a 2x2 TABLE. You want np.corrcoef(x, y)[0, 1].
#                                    hasilnya TABEL 2x2. Ambil [0, 1].
# (x - x.mean()) / x.std()        -> divides by 0 when all values are the same.
#                                    membagi dengan 0 kalau semua nilainya sama.
# "the mean is 70, so most students have 70"
#                                 -> not true. Always look at the spread and a histogram.
#                                    tidak benar. Selalu lihat sebaran dan histogramnya.
# deleting every outlier          -> you may delete the most interesting students.
#                                    bisa jadi kamu menghapus data yang paling menarik.
# "r = 0, so there is no relation"-> r only sees straight lines, not curves.
#                                    r hanya melihat garis lurus, bukan kurva.
# ---------------------------------------------------------------------------
