"""
Topic 81 - Fair for Everyone?
Topik 81 - Adil untuk Semua?
========================================
EN: Topics covered in this lesson file. Read it before fair_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum fair_exercises_unsolved.py.

    1. One vote, many winners             | Satu pemungutan suara, banyak pemenang
    2. Counting first places              | Menghitung tempat pertama
    3. Points for places                  | Poin untuk tempat
    4. One against one                    | Satu lawan satu
    5. One leaves, count again            | Satu keluar, hitung lagi
    6. Half a seat doesn't exist          | Setengah kursi tidak ada
    7. How strong are you?                | Seberapa kuat kamu?
    8. What if the other one does that?   | Bagaimana kalau yang lain melakukan itu?
    9. Pairs that hold                    | Pasangan yang bertahan
   10. Who pays how much?                 | Siapa membayar berapa?
   11. Functions as players               | Fungsi sebagai pemain
   12. Common mistakes                    | Kesalahan umum

Run this file:  python fair_basics.py
EN: You need Topic 12 (intermediate Python). Topic 79 (Help Me Decide) is about one person with many criteria;
    here many people decide together.
ID: Kamu butuh Topik 12 (Python menengah). Topik 79 (Bantu Aku Memutuskan) tentang satu orang dengan banyak
    kriteria; di sini banyak orang memutuskan bersama.
"""

import math
from itertools import combinations, permutations


# ---------------------------------------------------------------------------
# 1. One vote, many winners
# EN: Friends choose a place for lunch, a class chooses its speaker, a jury chooses the best film. Everybody
#     puts the options in order, and then somebody counts. But there are many ways to count, and they can have
#     different winners for the same votes. In 1951 Kenneth Arrow proved that with three or more options no
#     way of counting orders can fulfill a short list of conditions that all sound fair. So agree on the
#     method BEFORE you vote.
# ID: Teman-teman memilih tempat makan siang, sebuah kelas memilih ketuanya, juri memilih film terbaik. Semua
#     orang mengurutkan pilihannya, lalu seseorang menghitung. Tapi ada banyak cara menghitung, dan
#     pemenangnya bisa berbeda untuk suara yang sama. Pada tahun 1951 Kenneth Arrow membuktikan bahwa dengan
#     tiga pilihan atau lebih, tidak ada cara menghitung urutan yang bisa memenuhi daftar pendek berisi syarat
#     yang semuanya terdengar adil. Jadi sepakati metodenya SEBELUM memilih.
# ---------------------------------------------------------------------------
ballots = [["Tea", "Milk", "Juice"], ["Tea", "Milk", "Juice"], ["Juice", "Milk", "Tea"], ["Milk", "Juice", "Tea"]]
print(len(ballots), "people / orang,", "favorite of the first / favorit orang pertama:", ballots[0][0])  # 4 people / orang, favorite of the first / favorit orang pertama: Tea


# ---------------------------------------------------------------------------
# 2. Counting first places (plurality)
# EN: The usual way: only the first place counts. It is simple, but it ignores everything else on the ballot.
#     An option that more than half of the people like least can win. For "the most, and if equal the first in
#     alphabetical order", use min with a tuple: minus the count, then the name.
# ID: Cara yang biasa: hanya tempat pertama yang dihitung. Ini sederhana, tapi mengabaikan semua hal lain di
#     surat suara. Pilihan yang paling tidak disukai oleh lebih dari setengah orang bisa menang. Untuk "yang
#     terbanyak, dan kalau sama yang pertama menurut alfabet", pakai min dengan tuple: minus jumlahnya, lalu
#     namanya.
# ---------------------------------------------------------------------------
first = [ballot[0] for ballot in ballots]
print(first, first.count("Tea"))                        # ['Tea', 'Tea', 'Juice', 'Milk'] 2
print(min(["b", "a", "c"], key=lambda name: (-{"a": 2, "b": 2, "c": 1}[name], name)))  # a


# ---------------------------------------------------------------------------
# 3. Points for places (Borda count)
# EN: The last place gets 0 points, the one before it 1, and so on. enumerate(reversed(ballot)) counts from
#     the end. An option that is second for everybody can win this way. The weakness: a hopeless extra option
#     changes how many points the others get.
# ID: Tempat terakhir mendapat 0 poin, yang sebelumnya 1, dan seterusnya. enumerate(reversed(ballot))
#     menghitung dari belakang. Pilihan yang ada di tempat kedua untuk semua orang bisa menang dengan cara
#     ini. Kelemahannya: pilihan tambahan yang tidak punya harapan mengubah berapa poin yang didapat pilihan
#     lain.
# ---------------------------------------------------------------------------
print(list(enumerate(reversed(["Tea", "Milk", "Juice"]))))  # [(0, 'Juice'), (1, 'Milk'), (2, 'Tea')]


# ---------------------------------------------------------------------------
# 4. One against one (Condorcet)
# EN: Put only two options next to each other: how many people prefer the first one? An option that wins every
#     duel is a strong winner. But sometimes there is none: A beats B, B beats C, and C beats A, like rock,
#     paper, scissors. ballot.index(option) tells the place, and a smaller place is better.
# ID: Letakkan hanya dua pilihan berdampingan: berapa orang yang lebih suka yang pertama? Pilihan yang
#     memenangkan setiap duel adalah pemenang yang kuat. Tapi kadang-kadang tidak ada: A mengalahkan B, B
#     mengalahkan C, dan C mengalahkan A, seperti batu, kertas, gunting. ballot.index(option) memberi tahu
#     tempatnya, dan tempat yang lebih kecil lebih baik.
# ---------------------------------------------------------------------------
circle = [["A", "B", "C"], ["B", "C", "A"], ["C", "A", "B"]]
for one, two in ("AB", "BC", "CA"):
    print(one, "before / sebelum", two, ":", sum(ballot.index(one) < ballot.index(two) for ballot in circle), "of / dari 3")
    # A before / sebelum B : 2 of / dari 3
    # B before / sebelum C : 2 of / dari 3
    # C before / sebelum A : 2 of / dari 3


# ---------------------------------------------------------------------------
# 5. One leaves, count again (instant runoff)
# EN: Nobody has more than half? Then the weakest option leaves, and the people who had it first now count for
#     their next choice. Repeat this. next(...) with a generator finds the first option on a ballot that is
#     still there. "More than half" without fractions: 2 * count > number of ballots.
# ID: Tidak ada yang punya lebih dari setengah? Maka pilihan terlemah keluar, dan orang yang menempatkannya di
#     urutan pertama sekarang dihitung untuk pilihan berikutnya. Ulangi. next(...) dengan generator menemukan
#     pilihan pertama di surat suara yang masih ada. "Lebih dari setengah" tanpa pecahan: 2 * jumlah >
#     banyaknya surat suara.
# ---------------------------------------------------------------------------
out = ["Milk"]
print([next(option for option in ballot if option not in out) for ballot in ballots])  # ['Tea', 'Tea', 'Juice', 'Juice']


# ---------------------------------------------------------------------------
# 6. Half a seat doesn't exist
# EN: 500, 300, and 100 students share 5 seats: that would be 2.78, 1.67, and 0.56 seats. Simple rounding
#     gives 3 + 2 + 1 = 6 seats, one too many! Better: give the seats away one after the other. A faculty that
#     already has seats has to divide its number by 3, 5, 7, ... and so the others get their turn.
# ID: 500, 300, dan 100 mahasiswa berbagi 5 kursi: itu 2,78, 1,67, dan 0,56 kursi. Pembulatan biasa memberi 3
#     + 2 + 1 = 6 kursi, satu terlalu banyak! Lebih baik: bagikan kursinya satu per satu. Fakultas yang sudah
#     punya kursi harus membagi jumlahnya dengan 3, 5, 7, ... dan dengan begitu yang lain mendapat giliran.
# ---------------------------------------------------------------------------
print([round(number / 900 * 5, 2) for number in (500, 300, 100)], [round(number / 900 * 5) for number in (500, 300, 100)])  # [2.78, 1.67, 0.56] [3, 2, 1]
for have in range(3):
    print("already / sudah", have, "->", [round(number / (2 * have + 1), 1) for number in (500, 300, 100)])
    # already / sudah 0 -> [500.0, 300.0, 100.0]
    # already / sudah 1 -> [166.7, 100.0, 33.3]
    # already / sudah 2 -> [100.0, 60.0, 20.0]


# ---------------------------------------------------------------------------
# 7. How strong are you? (Elo)
# EN: Chess and many online games give every player a number. Before a game, the difference of the two numbers
#     says what to expect: 0.5 for equal players, about 0.91 for 400 points more. Afterwards both numbers move
#     by 32 * (result - expected). If the favorite wins, almost nothing happens. If the weak one wins, both
#     numbers jump. What one gets, the other one loses.
# ID: Catur dan banyak game online memberi setiap pemain sebuah angka. Sebelum pertandingan, selisih kedua
#     angka itu mengatakan apa yang diharapkan: 0,5 untuk pemain yang setara, sekitar 0,91 untuk 400 poin
#     lebih banyak. Setelahnya kedua angka bergeser sebesar 32 * (hasil - harapan). Kalau favoritnya menang,
#     hampir tidak ada yang terjadi. Kalau yang lemah menang, kedua angkanya melompat. Yang didapat satu
#     pemain, hilang dari yang lain.
# ---------------------------------------------------------------------------
for difference in (0, 100, 400):
    print(difference, round(1 / (1 + 10 ** (-difference / 400)), 2))
    # 0 0.5
    # 100 0.64
    # 400 0.91


# ---------------------------------------------------------------------------
# 8. What if the other one does that? (game theory)
# EN: Two shops choose their prices, two drivers meet on a narrow road. What is good for you depends on the
#     other one. Write a table with a pair of points in every field. A field where nobody wants to change
#     their decision alone is called a Nash equilibrium. Careful: it isn't always the best field for both! To
#     compare, the first one looks along the column (other rows), the second one along the row (other
#     columns).
# ID: Dua toko memilih harganya, dua pengemudi bertemu di jalan sempit. Apa yang baik untukmu bergantung pada
#     yang lain. Tulis tabel dengan sepasang poin di setiap kotak. Kotak di mana tidak ada yang mau mengubah
#     keputusannya sendirian disebut Nash equilibrium. Hati-hati: itu tidak selalu kotak terbaik untuk
#     keduanya! Untuk membandingkan, yang pertama melihat sepanjang kolom (baris lain), yang kedua sepanjang
#     baris (kolom lain).
# ---------------------------------------------------------------------------
table = [[(2, 1), (0, 0)], [(0, 0), (1, 2)]]
print("column / kolom 0:", [row[0][0] for row in table], "| row / baris 0:", [pair[1] for pair in table[0]])  # column / kolom 0: [2, 0] | row / baris 0: [1, 0]


# ---------------------------------------------------------------------------
# 9. Pairs that hold (stable matching)
# EN: Students want certain companies, and companies want certain students. A result is bad if a student and a
#     company both prefer each other to what they got: then they simply make their own deal. In 1962 David
#     Gale and Lloyd Shapley showed that this can always be avoided: one side asks, the other side keeps the
#     best so far. Keep a list of the students who still have to ask. For fast comparisons, turn every
#     company's list into a dictionary name -> place.
# ID: Mahasiswa ingin perusahaan tertentu, dan perusahaan ingin mahasiswa tertentu. Hasilnya buruk kalau
#     seorang mahasiswa dan sebuah perusahaan sama-sama lebih menyukai satu sama lain daripada yang mereka
#     dapat: mereka akan membuat kesepakatan sendiri. Pada tahun 1962 David Gale dan Lloyd Shapley menunjukkan
#     bahwa ini selalu bisa dihindari: satu pihak bertanya, pihak lain menyimpan yang terbaik sejauh ini.
#     Simpan list berisi mahasiswa yang masih harus bertanya. Untuk perbandingan yang cepat, ubah list setiap
#     perusahaan menjadi dictionary nama -> tempat.
# ---------------------------------------------------------------------------
wanted = ["Budi", "Ani", "Citra"]
rank = {name: place for place, name in enumerate(wanted)}
print(rank, rank["Ani"] < rank["Citra"], "Dewi" in rank, dict.fromkeys(["Ani", "Budi"]))  # {'Budi': 0, 'Ani': 1, 'Citra': 2} True False {'Ani': None, 'Budi': None}


# ---------------------------------------------------------------------------
# 10. Who pays how much? (Shapley value)
# EN: Ani lives near (20), Budi lives far away (50), and they share a taxi that costs 50. Half and half is
#     unfair for Ani. If Ani gets in first, she pays 20 and Budi 30. If Budi gets in first, he pays 50 and Ani
#     nothing. Take the average of all orders: Ani 10, Budi 40. permutations gives all orders, and
#     math.factorial tells how many there are. The same idea explains which feature was important for a
#     prediction in machine learning.
# ID: Ani tinggal dekat (20), Budi tinggal jauh (50), dan mereka berbagi taksi seharga 50. Setengah-setengah
#     tidak adil untuk Ani. Kalau Ani naik dulu, ia membayar 20 dan Budi 30. Kalau Budi naik dulu, ia membayar
#     50 dan Ani tidak membayar. Ambil rata-rata dari semua urutan: Ani 10, Budi 40. permutations memberi
#     semua urutan, dan math.factorial mengatakan ada berapa. Ide yang sama menjelaskan fitur mana yang
#     penting untuk sebuah prediksi di machine learning.
# ---------------------------------------------------------------------------
print(["".join(order) for order in permutations("ABC")], math.factorial(3), "".join(sorted("CAB")))  # ['ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA'] 6 ABC


# ---------------------------------------------------------------------------
# 11. Functions as players
# EN: Two people can work together ("C") or take advantage ("D"). In a single game, "D" always brings more, so
#     both take it, and both end up worse than if they had worked together. If they meet again and again, this
#     changes: whoever is mean gets the same back. A function can be stored in a dictionary and called later,
#     so every player is simply a function. combinations gives every pair once. Give the players copies of
#     your lists (moves[:]), otherwise a player can change the past.
# ID: Dua orang bisa bekerja sama ("C") atau mengambil keuntungan ("D"). Dalam satu permainan, "D" selalu
#     membawa lebih banyak, jadi keduanya mengambilnya, dan keduanya berakhir lebih buruk daripada kalau
#     bekerja sama. Kalau mereka bertemu berulang kali, ini berubah: siapa yang jahat mendapat balasan yang
#     sama. Fungsi bisa disimpan di dictionary dan dipanggil nanti, jadi setiap pemain hanyalah sebuah fungsi.
#     combinations memberi setiap pasangan satu kali. Beri pemain salinan dari list-mu (moves[:]), kalau tidak
#     seorang pemain bisa mengubah masa lalu.
# ---------------------------------------------------------------------------
def always(mine, theirs):
    return "C"


def answer(mine, theirs):
    return "D" if theirs[-1:] == ["D"] else "C"


players = {"always": always, "answer": answer}
print(players["answer"](["C"], ["D"]), players["always"](["C"], ["D"]), list(combinations("ABC", 2)))  # D C [('A', 'B'), ('A', 'C'), ('B', 'C')]


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Choosing the way of counting after you have seen the votes.
#     - ">= half" instead of "> half": then two options can win at the same time.
#     - Rounding every share by itself: the seats don't add up.
#     - Elo: changing a's number first and then using the new one for b.
#     - Letting the second player see what the first one has just decided.
#     - Believing that who wins a tournament is always the best: it depends on who else takes part. Try it
#       with --lunch.
# ID: - Memilih cara menghitung setelah kamu melihat suaranya.
#     - ">= setengah" padahal "> setengah": dua pilihan bisa menang sekaligus.
#     - Membulatkan setiap bagian sendiri-sendiri: jumlah kursinya tidak pas.
#     - Elo: mengubah angka a dulu, lalu memakai yang baru untuk b.
#     - Membiarkan pemain kedua melihat apa yang baru saja diputuskan pemain pertama.
#     - Percaya bahwa pemenang turnamen selalu yang terbaik: itu bergantung pada siapa lagi yang ikut. Coba
#       dengan --lunch.
# ---------------------------------------------------------------------------
