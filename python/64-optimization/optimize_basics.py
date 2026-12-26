"""
Topic 64 - Optimization
Topik 64 - Optimasi
=======================
EN: Topics covered in this lesson file. Read it before optimize_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum optimize_exercises_unsolved.py.

    1. Goal, choices, limits              | Tujuan, pilihan, batas
    2. Try the past again                 | Mencoba ulang masa lalu
    3. Waiting lines                      | Antrean
    4. Simple rules are often enough      | Aturan sederhana sering sudah cukup
    5. Corners                            | Sudut
    6. The simplex method                 | Metode simpleks
    7. Better, step by step               | Makin baik, langkah demi langkah
    8. Sometimes a step back              | Kadang mundur selangkah
    9. Remember only what matters         | Ingat hanya yang penting
   10. Stop early                         | Berhenti lebih awal
   11. Common mistakes                    | Kesalahan umum

Run this file:  python optimize_basics.py
EN: You need Topics 12 and 45. It goes well with a course about operations research.
ID: Kamu butuh Topik 12 dan 45. Cocok sebagai teman kuliah Riset Operasi.
"""

import math
import random


# ---------------------------------------------------------------------------
# 1. Goal, choices, limits
# EN: Every problem in this topic has three parts. The goal is one number that should be high (profit) or low
#     (costs, time). The choices are what you may decide. The limits say what isn't allowed. Write these three
#     down first, then the code is half done.
# ID: Setiap masalah di topik ini punya tiga bagian. Tujuannya adalah satu angka yang harus tinggi
#     (keuntungan) atau rendah (biaya, waktu). Pilihannya adalah apa yang boleh kamu tentukan. Batasnya
#     mengatakan apa yang tidak boleh. Tulis tiga hal ini dulu, maka kodenya sudah setengah jadi.
# ---------------------------------------------------------------------------
def profit(tables, chairs):
    return 30 * tables + 20 * chairs                                 # the goal / tujuannya


def allowed(tables, chairs):
    return tables + chairs <= 4 and tables <= 3                      # the limits / batasnya


print(max((profit(x, y), x, y) for x in range(5) for y in range(5) if allowed(x, y)))  # (110, 3, 1)


# ---------------------------------------------------------------------------
# 2. Try the past again
# EN: How much should you order? Calculate what every number would have earned on the days you already know,
#     and take the best one. The mean of the demand is usually NOT the best answer: if one cake costs little
#     and sells for a lot, bake more; if it costs almost as much as it brings, bake less. max with key returns
#     the first of several best ones.
# ID: Berapa banyak yang harus kamu pesan? Hitung berapa yang akan dihasilkan setiap jumlah di hari-hari yang
#     sudah kamu ketahui, lalu ambil yang terbaik. Rata-rata permintaan biasanya BUKAN jawaban terbaik: kalau
#     satu kue murah dan dijual mahal, buat lebih banyak; kalau biayanya hampir sama dengan harganya, buat
#     lebih sedikit. max dengan key mengembalikan yang pertama dari beberapa yang terbaik.
# ---------------------------------------------------------------------------
demand = [10, 20, 30]
for cost in (1, 8):
    print(cost, [(number, sum(10 * min(number, wanted) - cost * number for wanted in demand)) for number in (10, 20, 30)])
print(max([3, -4, 4], key=abs))                         # -4


# ---------------------------------------------------------------------------
# 3. Waiting lines
# EN: Remember for every counter when it is free again. The next customer takes the one that is free first,
#     and begins at that time or on arrival, whichever is later. If customers come faster than the counters
#     work, the line grows without end. Just one more counter can turn hours into minutes.
# ID: Ingat untuk setiap loket kapan ia kosong lagi. Pelanggan berikutnya mengambil yang paling cepat kosong,
#     dan mulai pada waktu itu atau saat ia tiba, mana yang lebih akhir. Kalau pelanggan datang lebih cepat
#     daripada loketnya bekerja, antreannya bertambah tanpa akhir. Satu loket tambahan saja bisa mengubah
#     hitungan jam menjadi menit.
# ---------------------------------------------------------------------------
free_at = [7, 4]                                                     # two counters / dua loket
arrives, needs = 5, 3
place = free_at.index(min(free_at))
begin = max(arrives, free_at[place])
free_at[place] = begin + needs
print(begin - arrives, free_at)                         # 0 [7, 8]


# ---------------------------------------------------------------------------
# 4. Simple rules are often enough
# EN: For many problems nobody knows a fast way to the perfect answer. Then a simple rule (a heuristic) helps:
#     take the biggest thing first, the cheapest way first, the nearest city first. It is fast and usually
#     good, but not always the best. The cheapest way first can leave an expensive one for the end.
# ID: Untuk banyak masalah, tidak ada yang tahu cara cepat menuju jawaban sempurna. Maka aturan sederhana
#     (heuristik) membantu: ambil barang terbesar dulu, jalur termurah dulu, kota terdekat dulu. Cepat dan
#     biasanya bagus, tapi tidak selalu yang terbaik. Mengambil jalur termurah dulu bisa menyisakan yang mahal
#     di akhir.
# ---------------------------------------------------------------------------
costs = [[1, 2], [2, 9]]                                             # two workers, two tasks / dua pekerja, dua tugas
print("cheapest first / termurah dulu:", costs[0][0] + costs[1][1], "best / terbaik:", costs[0][1] + costs[1][0])  # cheapest first / termurah dulu: 10 best / terbaik: 4


# ---------------------------------------------------------------------------
# 5. Corners
# EN: With two products, all allowed points form an area with straight borders. The profit grows evenly in one
#     direction, so the best point is on the border, and at least one corner is among the best. You only have
#     to look at the places where two border lines cross, and drop those that break another limit. Allow a
#     tiny error (1e-9) when you compare, because of the rounding of floats.
# ID: Dengan dua produk, semua titik yang diperbolehkan membentuk daerah dengan batas lurus. Keuntungannya
#     naik secara merata ke satu arah, jadi titik terbaiknya ada di batas, dan minimal satu sudut termasuk
#     yang terbaik. Kamu hanya perlu melihat tempat dua garis batas berpotongan, dan membuang yang melanggar
#     batas lain. Izinkan kesalahan kecil (1e-9) saat membandingkan, karena pembulatan float.
# ---------------------------------------------------------------------------
(p1, q1, r1), (p2, q2, r2) = (1, 1, 4), (1, 0, 3)                    # x + y <= 4 and x <= 3
d = p1 * q2 - p2 * q1
print((r1 * q2 - r2 * q1) / d, (p1 * r2 - p2 * r1) / d)  # 3.0 1.0
print(0.1 + 0.2 <= 0.3, 0.1 + 0.2 <= 0.3 + 1e-9)        # False True


# ---------------------------------------------------------------------------
# 6. The simplex method
# EN: With 10 products there are too many corners. The simplex method walks from corner to corner, always
#     uphill. Every limit gets a "rest" (what is left of the material), and everything goes into one table:
#         one row per limit:  its numbers | a 1 for its own rest, 0 for the others | how much you have
#         the last row:       minus the profits | 0 for all rests | 0
#     At the beginning you make nothing, so the "base" (what isn't 0) contains only the rests. Then repeat:
#         a. Column: the first one with a negative number in the last row. There is none? Finished: the profit
#         is in the lower right corner, and every product in the base has the amount at the right end of its
#         row.
#         b. Row: among the rows with a POSITIVE number in this column, the one with the smallest (right end /
#         this number). There is none? The profit can grow forever. (Equal? Take the one with the lower number
#         in the base, otherwise it can run in a circle.)
#         c. Divide this row by its number in the column. Then subtract a multiple of it from ALL other rows,
#         also the last one, so that they have 0 in this column. The product moves into the base in this row.
# ID: Dengan 10 produk, sudutnya terlalu banyak. Metode simpleks berjalan dari sudut ke sudut, selalu naik.
#     Setiap batas mendapat "sisa" (bahan yang tersisa), dan semuanya masuk ke satu tabel:
#         satu baris per batas:  angka-angkanya | 1 untuk sisanya sendiri, 0 untuk yang lain | berapa yang kamu punya
#         baris terakhir:        minus keuntungannya | 0 untuk semua sisa | 0
#     Di awal kamu tidak membuat apa-apa, jadi "basis" (yang tidak 0) hanya berisi sisa. Lalu ulangi:
#         a. Kolom: yang pertama dengan angka negatif di baris terakhir. Tidak ada? Selesai: keuntungannya ada
#         di pojok kanan bawah, dan setiap produk di basis berjumlah angka di ujung kanan barisnya.
#         b. Baris: di antara baris dengan angka POSITIF di kolom ini, yang (ujung kanan / angka ini) paling
#         kecil. Tidak ada? Keuntungannya bisa naik selamanya. (Sama? Ambil yang nomornya di basis lebih
#         kecil, kalau tidak, bisa berputar-putar.)
#         c. Bagi baris ini dengan angkanya di kolom itu. Lalu kurangi SEMUA baris lain, juga yang terakhir,
#         dengan kelipatannya, sehingga berisi 0 di kolom ini. Produknya masuk ke basis di baris ini.
# ---------------------------------------------------------------------------
table = [[1, 1, 1, 0, 4], [1, 0, 0, 1, 3], [-3, -2, 0, 0, 0]]        # profit 3 and 2, x + y <= 4, x <= 3
for column, chosen in ((0, 1), (1, 0)):                              # two steps, found with a. and b. / dua langkah, ditemukan dengan a. dan b.
    table[chosen] = [value / table[chosen][column] for value in table[chosen]]
    for number, row in enumerate(table):
        if number != chosen:
            factor = row[column]
            table[number] = [a - factor * b for a, b in zip(row, table[chosen])]
    print(table)


# ---------------------------------------------------------------------------
# 7. Better, step by step (local search)
# EN: Begin with any answer, change a little bit, keep it if it is better, and repeat until nothing helps. For
#     a route, turn a section around: a -> b ... c -> d becomes a -> c ... b -> d. Only two connections
#     change, so you compare only those. Slices make it easy: route[i:j + 1][::-1] is the section from i to j,
#     backwards. The number after the last place is 0 again: use %.
# ID: Mulai dengan jawaban apa saja, ubah sedikit, simpan kalau lebih baik, dan ulangi sampai tidak ada yang
#     membantu. Untuk sebuah rute, balik satu bagian: a -> b ... c -> d menjadi a -> c ... b -> d. Hanya dua
#     sambungan yang berubah, jadi bandingkan hanya itu. Slice memudahkannya: route[i:j + 1][::-1] adalah
#     bagian dari i sampai j, dibalik. Setelah tempat terakhir kembali ke 0: pakai %.
# ---------------------------------------------------------------------------
route, i, j = [0, 3, 2, 1, 4], 1, 3
route[i:j + 1] = route[i:j + 1][::-1]
print(route, [(place + 1) % 5 for place in range(5)])   # [0, 1, 2, 3, 4] [1, 2, 3, 4, 0]


# ---------------------------------------------------------------------------
# 8. Sometimes a step back (simulated annealing)
# EN: Local search stops in the first valley, although there may be a deeper one behind the next hill. So
#     accept a worse answer with the chance exp(-worse / heat). When it is hot, almost everything goes; when
#     it gets cold, almost nothing. Always remember the best one you have seen, because you may leave it
#     again.
# ID: Pencarian lokal berhenti di lembah pertama, padahal mungkin ada yang lebih dalam di balik bukit
#     berikutnya. Jadi terima jawaban yang lebih buruk dengan peluang exp(-lebih buruk / panas). Saat panas,
#     hampir semuanya boleh; saat mendingin, hampir tidak ada. Selalu ingat yang terbaik yang pernah kamu
#     lihat, karena kamu mungkin meninggalkannya lagi.
# ---------------------------------------------------------------------------
for heat in (100, 5, 1, 0.2):
    print(f"heat / panas {heat:>5}: 3 worse is accepted in / diterima di {math.exp(-3 / heat):.1%}")
rng = random.Random(2)
print([rng.random() < 0.5 for _ in range(6)])                        # true in about half of the cases / benar di kira-kira setengah kasus


# ---------------------------------------------------------------------------
# 9. Remember only what matters
# EN: 14 persons and 14 tasks: 14! = 87 billion ways. But if the first three persons took the tasks 2, 5 and
#     7, it doesn't matter for the others who took which. Keep only the best way for every SET of taken tasks:
#     at most 2**14 = 16384 sets. A whole number can be such a set (Topic 47): bit number 5 is 1 if task 5 is
#     taken.
# ID: 14 orang dan 14 tugas: 14! = 87 miliar cara. Tapi kalau tiga orang pertama mengambil tugas 2, 5, dan 7,
#     bagi yang lain tidak penting siapa mengambil yang mana. Simpan hanya cara terbaik untuk setiap SET tugas
#     yang sudah diambil: paling banyak 2**14 = 16384 set. Sebuah bilangan bulat bisa menjadi set seperti itu
#     (Topik 47): bit nomor 5 berisi 1 kalau tugas 5 sudah diambil.
# ---------------------------------------------------------------------------
taken = 0
for task in (2, 0):
    taken = taken | 1 << task
print(taken, bin(taken), bool(taken & 1 << 2), bool(taken & 1 << 1))  # 5 0b101 True False


# ---------------------------------------------------------------------------
# 10. Stop early (branch and bound)
# EN: For every thing there are two ways: take it or leave it. Before you follow a way, calculate the best
#     that you could still HOPE for, with an easier problem: things may be cut into pieces. If the hope isn't
#     higher than your best answer so far, leave this way out. The answer stays perfect, because the hope is
#     never too low.
# ID: Untuk setiap barang ada dua jalan: ambil atau tinggalkan. Sebelum mengikuti sebuah jalan, hitung hasil
#     terbaik yang masih bisa kamu HARAPKAN, dengan masalah yang lebih mudah: barang boleh dipotong. Kalau
#     harapannya tidak lebih tinggi dari jawaban terbaikmu sejauh ini, lewati jalan itu. Jawabannya tetap
#     sempurna, karena harapannya tidak pernah terlalu rendah.
# ---------------------------------------------------------------------------
room, hope = 5, 0
for weight, value in [(4, 40), (3, 28), (2, 15)]:                    # highest value per weight first / nilai per berat tertinggi dulu
    part = min(1, room / weight)
    hope += part * value
    room -= part * weight
print(round(hope, 2), "is never too low, the best real answer is / tidak pernah terlalu rendah, jawaban asli terbaik:", 28 + 15)


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Optimizing the wrong goal: the shortest route isn't always the fastest one.
#     - Changing the list you received. Copy supply, demand and order first.
#     - Comparing floats without a tiny tolerance: an "improvement" of 0.0000000001 can go on forever.
#     - Returning the last answer instead of the best one.
#     - Forgetting to change the last row in the simplex table.
#     - Believing the plan more than the world. Real customers don't come evenly.
# ID: - Mengoptimalkan tujuan yang salah: rute terpendek tidak selalu yang tercepat.
#     - Mengubah list yang kamu terima. Salin supply, demand, dan order dulu.
#     - Membandingkan float tanpa toleransi kecil: "perbaikan" 0.0000000001 bisa berlangsung selamanya.
#     - Mengembalikan jawaban terakhir, bukan yang terbaik.
#     - Lupa mengubah baris terakhir di tabel simpleks.
#     - Lebih percaya rencana daripada kenyataan. Pelanggan sungguhan tidak datang secara merata.
# ---------------------------------------------------------------------------
