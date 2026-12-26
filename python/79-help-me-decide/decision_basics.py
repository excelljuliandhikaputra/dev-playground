"""
Topic 79 - Help Me Decide
Topik 79 - Bantu Aku Memutuskan
========================================
EN: Topics covered in this lesson file. Read it before decision_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum decision_exercises_unsolved.py.

    1. A decision is a table              | Keputusan adalah sebuah tabel
    2. Throw out the hopeless ones        | Buang yang tidak punya harapan
    3. Apples and rupiah                  | Apel dan rupiah
    4. Add or multiply?                   | Jumlahkan atau kalikan?
    5. The dream and the nightmare        | Impian dan mimpi buruk
    6. Weights from comparisons           | Bobot dari perbandingan
    7. People contradict themselves       | Orang membantah dirinya sendiri
    8. When nobody knows the future       | Saat tidak ada yang tahu masa depan
    9. Decision trees                     | Pohon keputusan
   10. How sure is it?                    | Seberapa yakin?
   11. Not enough money                   | Uangnya tidak cukup
   12. Common mistakes                    | Kesalahan umum

Run this file:  python decision_basics.py
EN: You need Topic 12 (intermediate Python). It goes well with a course about decision support systems (SPK).
    Some books use slightly different formulas: for homework, take the ones from your lecturer.
ID: Kamu butuh Topik 12 (Python menengah). Cocok sebagai teman kuliah Sistem Pendukung Keputusan (SPK).
    Beberapa buku memakai rumus yang sedikit berbeda: untuk tugas kuliah, pakai rumus dari dosenmu.
"""

import math


# ---------------------------------------------------------------------------
# 1. A decision is a table
# EN: Rows are the options (three rooms), columns are the criteria (size, price, minutes to the campus). For
#     each criterion you need to know: is more better, or less? And how important is it? Write this down
#     BEFORE you look at the results. Otherwise you change the weights until your favorite wins.
# ID: Baris adalah pilihannya (tiga kamar kos), kolom adalah kriterianya (luas, harga, menit ke kampus). Untuk
#     setiap kriteria kamu perlu tahu: lebih banyak lebih baik, atau lebih sedikit? Dan seberapa penting?
#     Tulis ini SEBELUM kamu melihat hasilnya. Kalau tidak, kamu mengubah bobotnya sampai favoritmu menang.
# ---------------------------------------------------------------------------
rooms = {"Mawar": [9, 700, 10], "Melati": [12, 900, 5], "Anggrek": [9, 800, 12]}
print(list(zip(*rooms.values())))      # rows become columns / baris menjadi kolom  # [(9, 12, 9), (700, 900, 800), (10, 5, 12)]


# ---------------------------------------------------------------------------
# 2. Throw out the hopeless ones (Pareto)
# EN: Anggrek is as large as Mawar, but more expensive and farther away. No weights in the world can make it
#     the best one. all() asks for every criterion, any() for at least one. Often half of the options
#     disappear, and you never need to argue about the weights for them.
# ID: Anggrek sama luasnya dengan Mawar, tapi lebih mahal dan lebih jauh. Tidak ada bobot di dunia yang bisa
#     membuatnya menjadi yang terbaik. all() menanyakan setiap kriteria, any() minimal satu. Sering kali
#     setengah dari pilihannya hilang, dan kamu tidak perlu berdebat tentang bobotnya.
# ---------------------------------------------------------------------------
cheap, dear = [700, 10], [800, 12]      # price and minutes, less is better / harga dan menit, lebih sedikit lebih baik
print(all(a <= b for a, b in zip(cheap, dear)), any(a < b for a, b in zip(cheap, dear)))  # True True


# ---------------------------------------------------------------------------
# 3. Apples and rupiah (normalizing)
# EN: 12 square meters + 900 thousand rupiah = nonsense. So first turn each column into numbers between 0 and
#     1. If more is better: value / largest. If less is better: smallest / value. The best one of each column
#     gets 1.
# ID: 12 meter persegi + 900 ribu rupiah = omong kosong. Jadi ubah dulu setiap kolom menjadi angka di antara 0
#     dan 1. Kalau lebih banyak lebih baik: nilai / terbesar. Kalau lebih sedikit lebih baik: terkecil /
#     nilai. Yang terbaik di setiap kolom mendapat 1.
# ---------------------------------------------------------------------------
print([round(size / 12, 2) for size in (9, 12, 9)], [round(700 / price, 2) for price in (700, 900, 800)])  # [0.75, 1.0, 0.75] [1.0, 0.78, 0.88]


# ---------------------------------------------------------------------------
# 4. Add or multiply? (SAW and WP)
# EN: SAW adds weight * part. A very bad value can be hidden by a very good one. WP multiplies value **
#     weight, so one terrible value pulls everything down. A nice thing about WP: it doesn't matter whether
#     you measure in grams or kilograms. A negative power means "divided by". math.prod multiplies all numbers
#     of a list.
# ID: SAW menjumlahkan bobot * bagian. Nilai yang sangat buruk bisa ditutupi oleh nilai yang sangat baik. WP
#     mengalikan nilai ** bobot, jadi satu nilai yang parah menarik semuanya ke bawah. Hal yang bagus dari WP:
#     tidak penting apakah kamu mengukur dalam gram atau kilogram. Pangkat negatif berarti "dibagi". math.prod
#     mengalikan semua angka di sebuah list.
# ---------------------------------------------------------------------------
print("add / jumlah:   ", 0.5 * 1 + 0.5 * 0.1, "or / atau", 0.5 * 0.5 + 0.5 * 0.5)  # add / jumlah:    0.55 or / atau 0.5
print("multiply / kali:", round(1 ** 0.5 * 0.1 ** 0.5, 2), "or / atau", round(0.5 ** 0.5 * 0.5 ** 0.5, 2))  # multiply / kali: 0.32 or / atau 0.5
print(math.prod([2, 3, 4]), 10 ** -2)                   # 24 0.01


# ---------------------------------------------------------------------------
# 5. The dream and the nightmare (TOPSIS)
# EN: Imagine a room that is the largest, the cheapest, and the nearest: the dream. And one that is the worst
#     in everything: the nightmare. Both don't exist, but you can measure how far away every real room is.
#     math.dist gives the distance between two points with any number of coordinates. The score is between 0
#     (it is the nightmare) and 1 (it is the dream).
# ID: Bayangkan kamar yang paling luas, paling murah, dan paling dekat: impiannya. Dan satu kamar yang paling
#     buruk di semua hal: mimpi buruknya. Keduanya tidak ada, tapi kamu bisa mengukur seberapa jauh setiap
#     kamar yang nyata. math.dist memberi jarak di antara dua titik dengan berapa pun koordinatnya. Skornya di
#     antara 0 (itu mimpi buruknya) dan 1 (itu impiannya).
# ---------------------------------------------------------------------------
to_dream, to_nightmare = math.dist([0.3, 0.2], [0.6, 0.6]), math.dist([0.3, 0.2], [0.3, 0.1])
print(round(to_dream, 2), round(to_nightmare, 2), round(to_nightmare / (to_nightmare + to_dream), 2))  # 0.5 0.1 0.17


# ---------------------------------------------------------------------------
# 6. Weights from comparisons (AHP)
# EN: "How important is the price, in percent?" is hard to answer. "Is the price more important than the size?
#     A little (3), clearly (5), extremely (9)?" is easy. Three criteria need 3 questions, five need 10. Put
#     the answers into a table, with 1 / answer on the other side. Then every column tells nearly the same
#     story, and the average of a row is the weight.
# ID: "Seberapa penting harganya, dalam persen?" sulit dijawab. "Apakah harga lebih penting dari luas? Sedikit
#     (3), jelas (5), ekstrem (9)?" itu mudah. Tiga kriteria butuh 3 pertanyaan, lima butuh 10. Masukkan
#     jawabannya ke sebuah tabel, dengan 1 / jawaban di sisi lainnya. Lalu setiap kolom menceritakan hal yang
#     hampir sama, dan rata-rata sebuah baris adalah bobotnya.
# ---------------------------------------------------------------------------
table = [[1, 2, 6], [1 / 2, 1, 3], [1 / 6, 1 / 3, 1]]
for column in zip(*table):
    print([round(value / sum(column), 3) for value in column])
    # [0.6, 0.3, 0.1]
    # [0.6, 0.3, 0.1]
    # [0.6, 0.3, 0.1]


# ---------------------------------------------------------------------------
# 7. People contradict themselves (consistency)
# EN: Price is 2 times size, size is 3 times distance: then price has to be 6 times distance. If somebody
#     answers 6, all columns are equal (look above). If they answer 1/4, something is wrong. The consistency
#     ratio compares this with completely random answers: 0 is perfect, 1 is as bad as throwing dice. Up to
#     0.1 is accepted.
# ID: Harga 2 kali luas, luas 3 kali jarak: berarti harga harus 6 kali jarak. Kalau seseorang menjawab 6,
#     semua kolomnya sama (lihat di atas). Kalau jawabannya 1/4, ada yang salah. Rasio konsistensi
#     membandingkan ini dengan jawaban yang sepenuhnya acak: 0 itu sempurna, 1 sama buruknya dengan melempar
#     dadu. Sampai 0,1 diterima.
# ---------------------------------------------------------------------------
print("answers needed / jawaban yang dibutuhkan:", {criteria: criteria * (criteria - 1) // 2 for criteria in (3, 5, 9)})  # answers needed / jawaban yang dibutuhkan: {3: 3, 5: 10, 9: 36}


# ---------------------------------------------------------------------------
# 8. When nobody knows the future
# EN: Three famous attitudes. The optimist takes the option with the largest best case. The careful one takes
#     the option with the largest worst case. The third one asks: how much will I be angry with myself
#     afterwards? That is regret: the best that was possible in this situation minus what you got.
# ID: Tiga sikap yang terkenal. Si optimis mengambil pilihan dengan kasus terbaik yang paling besar. Si
#     hati-hati mengambil pilihan dengan kasus terburuk yang paling besar. Yang ketiga bertanya: seberapa
#     marah aku pada diriku sendiri nanti? Itulah penyesalan: yang terbaik yang mungkin di situasi ini
#     dikurangi yang kamu dapat.
# ---------------------------------------------------------------------------
profit = {"umbrellas": [0, 90], "ice": [100, 5], "snacks": [50, 45]}
print("optimist:", max(profit, key=lambda name: max(profit[name])), "| careful:", max(profit, key=lambda name: min(profit[name])))  # optimist: ice | careful: snacks
print("best per situation / terbaik per situasi:", [max(column) for column in zip(*profit.values())])  # best per situation / terbaik per situasi: [100, 90]


# ---------------------------------------------------------------------------
# 9. Decision trees
# EN: If you know the chances, use the average: 0.3 * 200 + 0.7 * 10. In a tree, your own decisions and luck
#     take turns. Calculate from the end back to the beginning: where you decide, take the best; where luck
#     decides, take the average. This is a function that calls itself (recursion). isinstance(x, tuple) asks
#     whether something is a tuple. (Topic 35 has another kind of tree: one that learns from data.)
# ID: Kalau kamu tahu peluangnya, pakai rata-rata: 0.3 * 200 + 0.7 * 10. Di sebuah pohon, keputusanmu sendiri
#     dan kebetulan bergantian. Hitung dari akhir kembali ke awal: di tempat kamu memutuskan, ambil yang
#     terbaik; di tempat kebetulan memutuskan, ambil rata-ratanya. Ini adalah fungsi yang memanggil dirinya
#     sendiri (rekursi). isinstance(x, tuple) menanyakan apakah sesuatu itu tuple. (Topik 35 punya jenis pohon
#     lain: yang belajar dari data.)
# ---------------------------------------------------------------------------
print(0.3 * 200 + 0.7 * 10)                             # 67.0
def depth(box):
    return 1 + max(depth(inside) for inside in box) if isinstance(box, tuple) else 0
print(depth((1, (2, (3, 4)), 5)), depth(7))             # 3 0


# ---------------------------------------------------------------------------
# 10. How sure is it? (sensitivity)
# EN: The scores 0.6632 and 0.6206 look exact, but the weights were only an opinion. So change them a little
#     and look at whether the winner stays. If a change from 30% to 32% is enough, tell this to the people who
#     have to decide: "these two are equally good" is an honest result, too.
# ID: Skor 0,6632 dan 0,6206 terlihat tepat, tapi bobotnya hanya sebuah pendapat. Jadi ubah sedikit dan lihat
#     apakah pemenangnya tetap. Kalau perubahan dari 30% ke 32% sudah cukup, katakan ini kepada orang yang
#     harus memutuskan: "keduanya sama baiknya" juga hasil yang jujur.
# ---------------------------------------------------------------------------
weights, new = [30, 50, 20], 40      # the first weight becomes 40, the others share the rest / sisanya dibagi
print([new] + [weight * (100 - new) / (100 - weights[0]) for weight in weights[1:]])  # [40, 42.857142857142854, 17.142857142857142]


# ---------------------------------------------------------------------------
# 11. Not enough money (knapsack)
# EN: Ten good projects, and money for four. Taking the most valuable one first can be wrong, and so can "most
#     value per rupiah" first. Remember for each amount of money: what is the best value I can reach if I
#     spend exactly this much? Take one project after the other, and make new entries from all old ones. There
#     are never more entries than the budget has numbers.
# ID: Sepuluh proyek bagus, dan uang untuk empat. Mengambil yang paling bernilai dulu bisa salah, dan "nilai
#     per rupiah tertinggi" dulu juga bisa salah. Ingat untuk setiap jumlah uang: berapa nilai terbaik yang
#     bisa kucapai kalau aku menghabiskan tepat sebanyak ini? Ambil proyek satu per satu, dan buat isi baru
#     dari semua isi lama. Isinya tidak pernah lebih banyak dari angka di budget.
# ---------------------------------------------------------------------------
best = {0: 0}
for cost, value in [(3, 50), (2, 30), (2, 25)]:
    for spent, total in list(best.items()):      # list(...): a copy, because best changes / salinan, karena best berubah
        best[spent + cost] = max(best.get(spent + cost, 0), total + value)
    print(best)
    # {0: 0, 3: 50}
    # {0: 0, 3: 50, 2: 30, 5: 80}
    # {0: 0, 3: 50, 2: 30, 5: 80, 4: 55, 7: 105}


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Choosing the weights after seeing the result.
#     - Mixing up "more" and "less": suddenly the most expensive one wins.
#     - Counting the same thing twice: "price" and "monthly payment" are one criterion.
#     - Believing that the method decides. It only shows what your own weights mean. Three methods can have
#       three winners.
#     - Adding a hopeless option can even change the order of the others in some methods.
# ID: - Memilih bobot setelah melihat hasilnya.
#     - Tertukar antara "more" dan "less": tiba-tiba yang paling mahal menang.
#     - Menghitung hal yang sama dua kali: "harga" dan "cicilan per bulan" adalah satu kriteria.
#     - Percaya bahwa metodenya yang memutuskan. Metode hanya menunjukkan arti dari bobotmu sendiri. Tiga
#       metode bisa punya tiga pemenang.
#     - Menambahkan pilihan yang tidak punya harapan bahkan bisa mengubah urutan yang lain di beberapa metode.
# ---------------------------------------------------------------------------
