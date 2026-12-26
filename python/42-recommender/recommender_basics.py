"""
Topic 42 - Recommender Systems from Scratch
Topik 42 - Sistem Rekomendasi dari Nol
===========================================
EN: Topics covered in this lesson file. Read it before recommender_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum recommender_exercises_unsolved.py.

    1. The idea                            | Idenya
    2. From a long list to a table         | Dari daftar panjang ke tabel
    3. Popular is a good start             | Yang populer adalah awal yang baik
    4. Strict and friendly people          | Orang yang pelit dan yang murah hati
    5. Similar, in spite of the holes      | Mirip, walaupun ada yang kosong
    6. A weighted average                  | Rata-rata berbobot
    7. From guesses to a short list        | Dari tebakan ke daftar pendek
    8. Nobody knows the new one            | Belum ada yang kenal si pendatang baru
    9. A fair exam                         | Ujian yang adil
   10. Tastes without names                | Selera tanpa nama
   11. What it does to people              | Pengaruhnya pada manusia
   12. Common mistakes                     | Kesalahan umum

Run this file:  python recommender_basics.py
EN: Needs pandas and NumPy. You need Topic 15 (pandas); section 10 also needs Topic 19 (gradient descent).
ID: Butuh pandas dan NumPy. Kamu butuh Topik 15 (pandas); bagian 10 juga butuh Topik 19 (gradient descent).
"""

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# 1. The idea
# EN: "People who liked this also liked..." Shops, video sites and music apps all do it. You don't need to know
#     anything about the products. You only need the ratings of many people: find people who are like you, and see
#     what they liked and you don't know yet. This is called collaborative filtering.
# ID: "Orang yang menyukai ini juga menyukai..." Toko online, situs video, dan aplikasi musik melakukannya. Kamu tidak
#     perlu tahu apa pun tentang produknya. Kamu hanya butuh rating dari banyak orang: cari orang yang mirip denganmu,
#     lalu lihat apa yang mereka sukai dan belum kamu kenal. Ini disebut collaborative filtering.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 2. From a long list to a table
# EN: Ratings are stored as a list: who, what, how many stars. pivot_table turns it into a table. Combinations that
#     don't exist become NaN. That means "unknown", not 0! aggfunc says what to do with double entries.
# ID: Rating disimpan sebagai daftar: siapa, apa, berapa bintang. pivot_table mengubahnya menjadi tabel.
#     Kombinasi yang tidak ada menjadi NaN. Artinya "tidak diketahui", bukan 0! aggfunc menentukan nasib data
#     yang ganda.
# ---------------------------------------------------------------------------
ratings = pd.DataFrame({
    "who": ["Rani", "Rani", "Rani", "Tono", "Tono", "Tono", "Umar", "Umar", "Umar"],
    "film": ["Alien", "Coco", "Dilan", "Alien", "Coco", "Up", "Coco", "Dilan", "Up"],
    "stars": [5, 2, 2, 4, 1, 1, 5, 4, 5]})
films = ratings.pivot_table(index="who", columns="film", values="stars", aggfunc="mean")
print(films)
# film  Alien  Coco  Dilan   Up
# who
# Rani    5.0   2.0    2.0  NaN
# Tono    4.0   1.0    NaN  1.0
# Umar    NaN   5.0    4.0  5.0


# ---------------------------------------------------------------------------
# 3. Popular is a good start
# EN: The simplest recommender gives everybody the best film on average. mean() and count() skip NaN by
#     themselves. Look at the number of ratings too: an average of one rating is only one opinion. A condition
#     with the same index filters.
# ID: Recommender paling sederhana memberi semua orang film dengan rata-rata terbaik. mean() dan count() melewati NaN
#     dengan sendirinya. Lihat juga jumlah rating-nya: rata-rata dari satu rating hanyalah satu pendapat.
#     Syarat dengan
#     index yang sama bisa menyaring.
# ---------------------------------------------------------------------------
print(films.mean().round(2).to_dict())                  # {'Alien': 4.5, 'Coco': 2.67, 'Dilan': 3.0, 'Up': 3.0}
print(films.count().to_dict())                          # {'Alien': 2, 'Coco': 3, 'Dilan': 2, 'Up': 2}
print(films.mean()[films.count() >= 3].round(2).to_dict())  # {'Coco': 2.67}


# ---------------------------------------------------------------------------
# 4. Strict and friendly people
# EN: Umar gives high marks, Tono low ones. Subtract from every row its own average: now 0 means "as usual for me".
#     table - averages would match the names with the COLUMNS. sub(..., axis=0) matches them with the rows.
# ID: Umar memberi nilai tinggi, Tono rendah. Kurangi setiap baris dengan rata-ratanya sendiri: sekarang 0
#     berarti "seperti biasa bagiku". table - averages akan mencocokkan nama dengan KOLOM. sub(..., axis=0)
#     mencocokkannya dengan baris.
# ---------------------------------------------------------------------------
usual = films.mean(axis=1)
print(usual.round(2).to_dict())                         # {'Rani': 3.0, 'Tono': 2.0, 'Umar': 4.67}
relative = films.sub(usual, axis=0)
print(relative.round(1))
# film  Alien  Coco  Dilan   Up
# who
# Rani    2.0  -1.0   -1.0  NaN
# Tono    2.0  -1.0    NaN -1.0
# Umar    NaN   0.3   -0.7  0.3


# ---------------------------------------------------------------------------
# 5. Similar, in spite of the holes
# EN: Cosine similarity (Topic 26 and 32) compares two rows: 1 = same taste, -1 = opposite taste. It can't
#     work with NaN, so first keep only the films that both have seen. notna() gives True where a value is
#     known. With two rows as arrays, a @ b is the dot product. If they have too little in common, you know
#     nothing: 0.
# ID: Cosine similarity (Topik 26 dan 32) membandingkan dua baris: 1 = selera sama, -1 = selera berlawanan. Ia
#     tidak bisa bekerja dengan NaN, jadi pertahankan dulu film yang ditonton keduanya. notna() memberi True
#     di tempat yang nilainya diketahui. Dengan dua baris sebagai array, a @ b adalah dot product. Kalau
#     terlalu sedikit yang sama, kamu tidak tahu apa-apa: 0.
# ---------------------------------------------------------------------------
rani, tono, umar = relative.loc["Rani"], relative.loc["Tono"], relative.loc["Umar"]
both = rani.notna() & tono.notna()
print(both.to_dict())                                   # {'Alien': True, 'Coco': True, 'Dilan': False, 'Up': False}
a, b = rani[both].to_numpy(), tono[both].to_numpy()
print(round(float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))), 3), "Rani - Tono")  # 1.0 Rani - Tono
both = rani.notna() & umar.notna()
a, b = rani[both].to_numpy(), umar[both].to_numpy()
print(round(float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))), 3), "Rani - Umar")  # 0.316 Rani - Umar


# ---------------------------------------------------------------------------
# 6. A weighted average
# EN: Several people give advice, and you trust some more than others: multiply every opinion by its weight,
#     add, and divide by the sum of the WEIGHTS (not by the number of people). Afterwards, bring the result
#     into the allowed range.
# ID: Beberapa orang memberi saran, dan sebagian lebih kamu percaya: kalikan setiap pendapat dengan bobotnya,
#     jumlahkan, lalu bagi dengan jumlah BOBOTNYA (bukan jumlah orangnya). Setelah itu, masukkan hasilnya ke
#     rentang yang diizinkan.
# ---------------------------------------------------------------------------
advice = [(2.0, 0.9), (-1.0, 0.1)]
print(sum(opinion * weight for opinion, weight in advice) / sum(weight for opinion, weight in advice))  # 1.7
print(min(5, max(1, 4.6 + 1.7)))                        # 5
print(pd.notna(films.loc["Rani", "Up"]), pd.notna(films.loc["Rani", "Coco"]))  # False True


# ---------------------------------------------------------------------------
# 7. From guesses to a short list
# EN: Guess a rating for everything the person doesn't know yet, and show the best ones. row.index[row.isna()]
#     gives the names of the unknown ones. The key (-guess, name) sorts by guess, highest first, and equal
#     guesses by name.
# ID: Tebak rating untuk semua yang belum dikenal orang itu, lalu tampilkan yang terbaik.
#     row.index[row.isna()] memberi nama yang belum dikenal. Key (-tebakan, nama) mengurutkan menurut tebakan,
#     tertinggi dulu, dan tebakan yang sama menurut nama.
# ---------------------------------------------------------------------------
row = films.loc["Tono"]
print(row.index[row.isna()].tolist())                   # ['Dilan']
guesses = {"Up": 3.5, "Coco": 4.1, "Alien": 4.1}
print(sorted(guesses, key=lambda film: (-guesses[film], film)))  # ['Alien', 'Coco', 'Up']


# ---------------------------------------------------------------------------
# 8. Nobody knows the new one
# EN: A new user has no ratings, so no neighbours. This is the "cold start" problem. Real apps start with
#     popular things, or ask you to choose three favourites first. A new PRODUCT has the same problem: nobody
#     has rated it, so nobody gets it shown.
# ID: Pengguna baru tidak punya rating, jadi tidak punya tetangga. Ini masalah "cold start". Aplikasi
#     sungguhan mulai dengan yang populer, atau memintamu memilih tiga favorit dulu. PRODUK baru punya masalah
#     yang sama: belum ada yang menilai, jadi tidak pernah ditampilkan.
# ---------------------------------------------------------------------------
print("Wati" in films.index, "Umar" in films.index)     # False True


# ---------------------------------------------------------------------------
# 9. A fair exam
# EN: Hide some known ratings, let the program guess them, compare. permutation(n) gives the numbers 0 to n -
#     1 in random order. The first part is the exam. np.sort brings the chosen rows back into the original
#     order, isin checks many names at once.
# ID: Sembunyikan beberapa rating yang diketahui, biarkan programnya menebak, lalu bandingkan. permutation(n)
#     memberi angka 0 sampai n - 1 dalam urutan acak. Bagian pertamanya menjadi ujian. np.sort mengembalikan
#     baris terpilih ke urutan asli, isin memeriksa banyak nama sekaligus.
# ---------------------------------------------------------------------------
order = np.random.default_rng(5).permutation(len(ratings))
print(order, "->", np.sort(order[:3]))                  # [1 4 2 3 0 7 5 6 8] -> [1 2 4]
print(ratings.iloc[np.sort(order[:3])])
#     who   film  stars
# 1  Rani   Coco      2
# 2  Rani  Dilan      2
# 4  Tono   Coco      1
print(pd.Series(["Rani", "Wati"]).isin(ratings["who"]).tolist())  # [True, False]


# ---------------------------------------------------------------------------
# 10. Tastes without names
# EN: Suppose every person and every film has one secret number: "how much action". Person x film then gives
#     the rating. With several numbers per person you get several tastes. We don't know these numbers, but
#     gradient descent can find them: start with small random numbers, look at the errors of the KNOWN
#     ratings, and improve both sides. Unknown ratings get the error 0, so they don't pull. This is matrix
#     factorization.
# ID: Misalkan setiap orang dan setiap film punya satu angka rahasia: "seberapa banyak aksinya". Orang x film
#     memberi rating-nya. Dengan beberapa angka per orang, kamu mendapat beberapa selera. Kita tidak tahu
#     angka-angka itu, tapi gradient descent bisa menemukannya: mulai dari angka acak kecil, lihat error dari
#     rating yang DIKETAHUI, lalu perbaiki kedua sisi. Rating yang tidak diketahui mendapat error 0, jadi
#     tidak menarik ke mana-mana. Ini disebut matrix factorization.
# ---------------------------------------------------------------------------
people, movies = np.array([[2.0], [-1.0]]), np.array([[1.0], [0.5], [-1.0]])
print(people @ movies.T)
# [[ 2.   1.  -2. ]
#  [-1.  -0.5  1. ]]
known = np.array([[1.0, np.nan], [np.nan, -2.0]])
print(np.where(np.isnan(known), 0, 5 - known))
# [[4. 0.]
#  [0. 7.]]


# ---------------------------------------------------------------------------
# 11. What it does to people
# EN: A recommender changes what people see, and then learns from what they saw. Popular things become more
#     popular, and you get more and more of the same: a filter bubble. Many apps don't optimise "are you
#     happy?" but "do you stay longer?". And ratings say a lot about a person, so treat them as private data.
#     Ask of every recommender: who profits from it?
# ID: Recommender mengubah apa yang dilihat orang, lalu belajar dari apa yang mereka lihat. Yang populer makin
#     populer, dan kamu makin sering mendapat hal yang sama: filter bubble. Banyak aplikasi tidak mengejar
#     "apakah kamu senang?", tapi "apakah kamu bertahan lebih lama?". Dan rating bercerita banyak tentang
#     seseorang, jadi perlakukan sebagai data pribadi. Tanyakan pada setiap recommender: siapa yang
#     diuntungkan?
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - fillna(0) on the rating table: now "unknown" means "terrible".
#     - Similar because of ONE common dish: with a single number the result is always 1 or -1 (or nothing).
#     - Recommending what the person has already rated, or finding the person as their own best neighbour.
#     - Testing with ratings that were in the training data.
#     - Only looking at the average error. In the end, people see a short list. Is THAT good?
# ID: - fillna(0) pada tabel rating: sekarang "tidak diketahui" berarti "sangat buruk".
#     - Mirip karena SATU menu yang sama: dengan satu angka, hasilnya selalu 1 atau -1 (atau kosong).
#     - Merekomendasikan yang sudah dinilai orang itu, atau menemukan orang itu sendiri sebagai tetangga terdekatnya.
#     - Menguji dengan rating yang ada di data training.
#     - Hanya melihat rata-rata error. Akhirnya, orang melihat sebuah daftar pendek. Apakah ITU bagus?
# ---------------------------------------------------------------------------
