"""
Topic 62 - Data Mining
Topik 62 - Data Mining
======================
EN: Topics covered in this lesson file. Read it before mining_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum mining_exercises_unsolved.py.

    1. What is bought together             | Apa yang dibeli bersamaan
    2. Rare things stay rare (Apriori)     | Yang jarang tetap jarang (Apriori)
    3. How similar are two sets?           | Seberapa mirip dua set?
    4. Points that don't fit               | Titik yang tidak cocok
    5. Groups of any shape                 | Kelompok dengan bentuk apa pun
    6. Which page is important?            | Halaman mana yang penting?
    7. Short fingerprints                  | Sidik jari yang pendek
    8. Boxes instead of comparing          | Kotak, bukan perbandingan
    9. Data that never ends                | Data yang tidak pernah habis
   10. Common mistakes                     | Kesalahan umum

Run this file:  python mining_basics.py
EN: You need Topic 12 (sets, dicts, Counter). Topic 24 helps with speed. It goes well with a course about data
    mining or big data.
ID: Kamu butuh Topik 12 (set, dict, Counter). Topik 24 membantu soal kecepatan. Cocok sebagai teman kuliah
    Data Mining atau Big Data.
"""

import math
import random
import zlib


# ---------------------------------------------------------------------------
# 1. What is bought together
# EN: One basket is a set of products. A rule says: who buys coffee also buys a snack. Three numbers tell you
#     how good it is. Support: how often does it happen at all? Confidence: how many of the coffee buyers do
#     it? Lift: is that more than among all customers? If everybody buys water, "coffee -> water" has a high
#     confidence, but a lift of 1: the coffee has nothing to do with it.
# ID: Satu keranjang adalah satu set produk. Sebuah aturan mengatakan: yang membeli kopi juga membeli
#     gorengan. Tiga angka memberi tahu seberapa bagus aturan itu. Support: seberapa sering itu terjadi?
#     Confidence: berapa bagian dari pembeli kopi yang melakukannya? Lift: apakah itu lebih banyak daripada di
#     antara semua pelanggan? Kalau semua orang membeli air, "kopi -> air" punya confidence tinggi, tapi lift
#     1: kopinya tidak ada hubungannya.
# ---------------------------------------------------------------------------
baskets = [{"coffee", "snack", "water"}, {"coffee", "snack", "water"}, {"coffee", "water"}, {"tea", "water"}, {"tea", "water"}, {"snack", "water"}]
coffee = [basket for basket in baskets if "coffee" in basket]
for other in ("snack", "water"):
    confidence = sum(other in basket for basket in coffee) / len(coffee)
    everybody = sum(other in basket for basket in baskets) / len(baskets)
    print(f"coffee -> {other}: confidence {confidence:.2f}, lift {confidence / everybody:.2f}")


# ---------------------------------------------------------------------------
# 2. Rare things stay rare (Apriori)
# EN: With 100 products, there are more than 10**30 possible sets. But a set can't be more frequent than its
#     parts: if only 3 people buy tea, at most 3 people buy tea and rice. So find the frequent single products
#     first, combine only those to pairs, keep the frequent pairs, and so on. A set can't be a dict key,
#     because it can change. A frozenset can.
# ID: Dengan 100 produk, ada lebih dari 10**30 set yang mungkin. Tapi sebuah set tidak bisa lebih sering
#     daripada bagian-bagiannya: kalau hanya 3 orang membeli teh, paling banyak 3 orang membeli teh dan nasi.
#     Jadi cari dulu produk tunggal yang sering, gabungkan hanya itu menjadi pasangan, simpan pasangan yang
#     sering, dan seterusnya. Set tidak bisa menjadi key dict, karena bisa berubah. frozenset bisa.
# ---------------------------------------------------------------------------
small = frozenset(["tea"])
bigger = small | {"rice"}                                            # | makes a new, bigger frozenset / | membuat frozenset baru yang lebih besar
print(small <= bigger, len(bigger), {frozenset(["a", "b"]): 5}[frozenset(["b", "a"])])  # True 2 5


# ---------------------------------------------------------------------------
# 3. How similar are two sets?
# EN: The number of common items alone isn't enough: two long texts always have a few words in common. The
#     Jaccard similarity divides by the number of all items: 0 means nothing in common, 1 means the same set.
#     For texts, use groups of 3 words in a row, then the order counts too.
# ID: Jumlah item yang sama saja tidak cukup: dua teks panjang selalu punya beberapa kata yang sama. Kemiripan
#     Jaccard membaginya dengan jumlah semua item: 0 berarti tidak ada yang sama, 1 berarti set yang sama.
#     Untuk teks, pakai kelompok 3 kata berurutan, maka urutannya juga diperhitungkan.
# ---------------------------------------------------------------------------
words = "saya suka makan nasi goreng".split()
print({" ".join(words[place:place + 3]) for place in range(len(words) - 2)} == {"saya suka makan", "suka makan nasi", "makan nasi goreng"})  # True
a, b = {1, 2, 3, 4}, {3, 4, 5}
print(a & b, a | b, len(a & b) / len(a | b))            # {3, 4} {1, 2, 3, 4, 5} 0.4


# ---------------------------------------------------------------------------
# 4. Points that don't fit
# EN: A wrong price, a stolen card, a broken sensor: they are far away from everything else. math.dist is the
#     distance between two points. The distance to the NEAREST neighbor is easy to fool: two wrong values next
#     to each other protect each other. The distance to the 3rd or 5th neighbor is safer.
# ID: Harga yang salah, kartu curian, sensor rusak: semuanya jauh dari yang lain. math.dist adalah jarak
#     antara dua titik. Jarak ke tetangga TERDEKAT mudah tertipu: dua nilai salah yang berdekatan saling
#     melindungi. Jarak ke tetangga ke-3 atau ke-5 lebih aman.
# ---------------------------------------------------------------------------
points = [(0, 0), (1, 0), (0, 1), (1, 1), (9, 9), (9, 8)]
for own in (0, 4):
    distances = sorted(math.dist(points[own], points[other]) for other in range(len(points)) if other != own)
    print(points[own], [round(distance, 1) for distance in distances])


# ---------------------------------------------------------------------------
# 5. Groups of any shape (DBSCAN)
# EN: k-means (Topic 25) wants to know the number of groups, and it finds only round ones. DBSCAN asks: where
#     is it crowded? A point with enough neighbors is a core point. Core points next to each other are one
#     group, even if they form a ring or a snake. Points without a core point nearby are noise. Begin at one
#     core point and go from neighbor to neighbor. Only core points pass the group on.
# ID: k-means (Topik 25) ingin tahu jumlah kelompoknya, dan hanya menemukan yang bulat. DBSCAN bertanya: di
#     mana yang ramai? Titik dengan cukup banyak tetangga adalah titik inti. Titik inti yang berdekatan
#     menjadi satu kelompok, walaupun bentuknya cincin atau ular. Titik tanpa titik inti di dekatnya adalah
#     noise. Mulai dari satu titik inti dan pergi dari tetangga ke tetangga. Hanya titik inti yang meneruskan
#     kelompoknya.
# ---------------------------------------------------------------------------
street = [0, 1, 2, 3, 10]                                            # one number per point, radius 1, at least 3 neighbors / satu angka per titik, radius 1, minimal 3 tetangga
for place in street:
    near = [other for other in street if abs(other - place) <= 1]
    print(place, near, "core / inti" if len(near) >= 3 else "")


# ---------------------------------------------------------------------------
# 6. Which page is important? (PageRank)
# EN: A page is important if important pages link to it. That sounds like a circle, but you can calculate it:
#     begin with the same chance for all, pass the chances along the links, again and again, until nothing
#     changes. Two traps: a page without links swallows the chances, so its share goes to all pages. And with
#     (1 - stay), the visitor sometimes jumps anywhere.
# ID: Sebuah halaman penting kalau halaman penting menautnya. Kedengarannya berputar-putar, tapi bisa
#     dihitung: mulai dengan peluang yang sama untuk semua, teruskan peluangnya lewat tautan, berulang-ulang,
#     sampai tidak ada yang berubah. Dua jebakan: halaman tanpa tautan menelan peluang, jadi bagiannya
#     diberikan ke semua halaman. Dan dengan (1 - stay), pengunjungnya kadang melompat ke mana saja.
# ---------------------------------------------------------------------------
chances = {"home": 0.5, "news": 0.5}
links = {"home": ["news"], "news": ["home", "news"]}
for _ in range(3):
    new = {"home": 0, "news": 0}
    for page, goals in links.items():
        for goal in goals:
            new[goal] += chances[page] / len(goals)
    chances = new                                                    # only now, after all pages / baru sekarang, setelah semua halaman
    print(chances)


# ---------------------------------------------------------------------------
# 7. Short fingerprints (MinHash)
# EN: Give every word a random-looking number, always the same one for the same word, and keep only the
#     lowest. Two texts have the same lowest number exactly if the word with the lowest number of BOTH
#     together is in both. The chance for that is their similarity. One number says little, so do it 60 times
#     with other numbers and count how often they agree.
# ID: Beri setiap kata angka yang tampak acak, selalu sama untuk kata yang sama, dan simpan hanya yang
#     terendah. Dua teks punya angka terendah yang sama persis kalau kata dengan angka terendah dari KEDUANYA
#     ada di keduanya. Peluangnya sama dengan kemiripannya. Satu angka tidak banyak berarti, jadi lakukan 60
#     kali dengan angka lain dan hitung seberapa sering sama.
# ---------------------------------------------------------------------------
def number(seed, word):
    return zlib.crc32(f"{word}|{seed}".encode()) * 2654435761 % 2 ** 32


a = {str(value) for value in range(0, 80)}
b = {str(value) for value in range(20, 100)}
same = sum(min(number(seed, word) for word in a) == min(number(seed, word) for word in b) for seed in range(200))
print(len(a & b) / len(a | b), same / 200)                           # the real similarity and the guess / kemiripan sebenarnya dan tebakannya


# ---------------------------------------------------------------------------
# 8. Boxes instead of comparing
# EN: 20000 texts are 200 million pairs, that takes too long. Instead, put every text into boxes with a dict:
#     the key is a piece of its fingerprint. Only texts in the same box can be twins. Put the position into
#     the key too, because the same numbers at another position mean nothing.
# ID: 20000 teks berarti 200 juta pasangan, itu terlalu lama. Sebagai gantinya, masukkan setiap teks ke kotak
#     dengan dict: key-nya sepotong dari sidik jarinya. Hanya teks di kotak yang sama yang mungkin kembar.
#     Masukkan juga posisinya ke key, karena angka yang sama di posisi lain tidak berarti apa-apa.
# ---------------------------------------------------------------------------
prints = {"x": [7, 7, 5, 1], "y": [7, 7, 2, 2], "z": [5, 1, 7, 7]}
boxes = {}
for name, numbers in prints.items():
    for begin in range(0, 4, 2):
        boxes.setdefault((begin, tuple(numbers[begin:begin + 2])), []).append(name)
print(boxes)


# ---------------------------------------------------------------------------
# 9. Data that never ends
# EN: You can't store all clicks of a website. A generator gives you one item after the other, and you can go
#     through it only once. len(stream) doesn't work. So decide at once what to remember. A fair sample of k
#     items: number n gets a place with the chance k / n.
# ID: Kamu tidak bisa menyimpan semua klik sebuah website. Generator memberimu item satu per satu, dan kamu
#     hanya bisa melewatinya satu kali. len(stream) tidak bisa. Jadi putuskan saat itu juga apa yang diingat.
#     Sampel adil berisi k item: item nomor n mendapat tempat dengan peluang k / n.
# ---------------------------------------------------------------------------
stream = (value * value for value in range(5))
for position, item in enumerate(stream, start=1):
    print(position, item, end="  ")
print("| again / lagi:", list(stream))
rng = random.Random(1)
print([rng.randrange(10) < 3 for _ in range(12)])                    # randrange(10) is 0 to 9: true in 3 of 10 cases / benar pada 3 dari 10 kasus


# ---------------------------------------------------------------------------
# 10. Common mistakes
# EN: - Looking only at the confidence. Without lift, you recommend what everybody buys anyway.
#     - "Bought together" doesn't mean that one is the reason for the other (Topic 17).
#     - Comparing everything with everything. Ask first how many pairs that are.
#     - Changing a dict while you calculate the next round from it. Use a new one.
#     - Calling an outlier an error. It can be the most interesting point of all: look at it first.
#     - Accusing somebody because a program says 80% similar. It only tells you where to look.
# ID: - Hanya melihat confidence. Tanpa lift, kamu merekomendasikan yang memang dibeli semua orang.
#     - "Dibeli bersamaan" tidak berarti yang satu penyebab yang lain (Topik 17).
#     - Membandingkan semua dengan semua. Tanya dulu ada berapa pasangan.
#     - Mengubah dict saat kamu menghitung putaran berikutnya dari dict itu. Pakai yang baru.
#     - Menganggap outlier pasti kesalahan. Bisa jadi itu titik yang paling menarik: lihat dulu.
#     - Menuduh seseorang karena programnya bilang 80% mirip. Program hanya memberi tahu di mana kamu harus melihat.
# ---------------------------------------------------------------------------
