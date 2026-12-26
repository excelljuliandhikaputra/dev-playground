"""
Topic 55 - Discrete Math in Code
Topik 55 - Matematika Diskrit dalam Kode
========================================
EN: Topics covered in this lesson file. Read it before discrete_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum discrete_exercises_unsolved.py.

    1. Logic and truth tables              | Logika dan tabel kebenaran
    2. Sets and relations                  | Himpunan dan relasi
    3. Counting without counting           | Menghitung tanpa mencacah
    4. The greatest common divisor         | Faktor persekutuan terbesar
    5. Numbers on a clock: modulo          | Angka di jam: modulo
    6. Fast powers                         | Pangkat cepat
    7. The inverse, and RSA                | Invers, dan RSA
    8. Groups: equivalence relations       | Kelompok: relasi ekuivalen
    9. Orders: permutations                | Urutan: permutasi
   10. Coloring a graph                    | Mewarnai graf
   11. Clauses: puzzles as logic           | Klausa: teka-teki sebagai logika
   12. Common mistakes                     | Kesalahan umum

Run this file:  python discrete_basics.py
EN: You only need Topic 12. It is a good companion for a course about discrete mathematics.
ID: Kamu hanya butuh Topik 12. Cocok sebagai teman kuliah Matematika Diskrit.
"""

import math
from itertools import combinations, permutations, product


# ---------------------------------------------------------------------------
# 1. Logic and truth tables
# EN: "if a, then b" (a -> b) is only False if a is True and b is False. In Python: not a or b. "a exactly if
#     b" (a <-> b) is a == b. A truth table has one line for every case: product([False, True], repeat=2)
#     creates them, and with n variables there are 2 ** n lines. A formula that is always True is a tautology.
#     One False line is enough to show that it isn't one: a counterexample.
# ID: "jika a, maka b" (a -> b) hanya False kalau a True dan b False. Di Python: not a or b. "a jika dan hanya
#     jika b" (a <-> b) adalah a == b. Tabel kebenaran punya satu baris untuk setiap kemungkinan:
#     product([False, True], repeat=2) membuatnya, dan dengan n variabel ada 2 ** n baris. Formula yang selalu
#     True disebut tautologi. Satu baris False cukup untuk menunjukkan bahwa itu bukan tautologi: sebuah
#     counterexample.
# ---------------------------------------------------------------------------
for a, b in product([False, True], repeat=2):
    print(a, b, not a or b)
    # False False True
    # False True True
    # True False False
    # True True True


# ---------------------------------------------------------------------------
# 2. Sets and relations
# EN: A relation is a set of pairs. "a divides b" on {1, 2, 4} is {(1, 1), (1, 2), ...}. With all(...) you can
#     check a rule for every pair: symmetric means that every pair is there in both directions. If a relation
#     has no pairs, there is nothing that could break the rule, so all([]) is True.
# ID: Relasi adalah himpunan pasangan. "a membagi b" pada {1, 2, 4} adalah {(1, 1), (1, 2), ...}. Dengan
#     all(...) kamu bisa memeriksa sebuah aturan untuk setiap pasangan: simetris berarti setiap pasangan ada
#     di dua arah. Kalau relasinya tidak punya pasangan, tidak ada yang bisa melanggar aturannya, jadi all([])
#     adalah True.
# ---------------------------------------------------------------------------
divides = {(a, b) for a in (1, 2, 4) for b in (1, 2, 4) if b % a == 0}
print(sorted(divides))                                  # [(1, 1), (1, 2), (1, 4), (2, 2), (2, 4), (4, 4)]
print(all((b, a) in divides for a, b in divides), all([]))  # False True


# ---------------------------------------------------------------------------
# 3. Counting without counting
# EN: How many of 1..100 are divisible by 3? 100 // 3 = 33, without a loop. By 2 or 3? 50 + 33 is too much,
#     because 6, 12, 18, ... were counted twice. So subtract the numbers divisible by both (by 6, their least
#     common multiple): 50 + 33 - 16 = 67. This is inclusion-exclusion. With three divisors: add single ones,
#     subtract pairs, add the group of three. combinations(list, size) creates the groups, math.lcm(*group)
#     the common multiple.
# ID: Berapa banyak dari 1..100 yang habis dibagi 3? 100 // 3 = 33, tanpa loop. Oleh 2 atau 3? 50 + 33 terlalu
#     banyak, karena 6, 12, 18, ... dihitung dua kali. Jadi kurangi bilangan yang habis dibagi keduanya (oleh
#     6, kelipatan persekutuan terkecilnya): 50 + 33 - 16 = 67. Inilah inklusi-eksklusi. Dengan tiga pembagi:
#     tambahkan yang tunggal, kurangi pasangan, tambahkan kelompok tiga. combinations(list, size) membuat
#     kelompoknya, math.lcm(*group) kelipatan persekutuannya.
# ---------------------------------------------------------------------------
print(100 // 2 + 100 // 3 - 100 // 6, sum(number % 2 == 0 or number % 3 == 0 for number in range(1, 101)))  # 67 67
print(list(combinations([2, 3, 5], 2)), math.lcm(4, 6), math.lcm(*[2, 3, 5]))  # [(2, 3), (2, 5), (3, 5)] 12 30


# ---------------------------------------------------------------------------
# 4. The greatest common divisor
# EN: Euclid, 2300 years ago: the common divisors of (a, b) are the same as those of (b, a % b). So replace
#     the pair until the second number is 0. 48, 18 -> 18, 12 -> 12, 6 -> 6, 0. The answer is 6. Going back
#     up, you also find x and y with a * x + b * y == gcd. If (x, y) is right for (b, a % b), then (y, x - a
#     // b * y) is right for (a, b), because a % b == a - a // b * b.
# ID: Euclid, 2300 tahun lalu: faktor persekutuan dari (a, b) sama dengan milik (b, a % b). Jadi ganti
#     pasangannya sampai angka kedua menjadi 0. 48, 18 -> 18, 12 -> 12, 6 -> 6, 0. Jawabannya 6. Saat kembali
#     ke atas, kamu juga menemukan x dan y dengan a * x + b * y == gcd. Kalau (x, y) benar untuk (b, a % b),
#     maka (y, x - a // b * y) benar untuk (a, b), karena a % b == a - a // b * b.
# ---------------------------------------------------------------------------
a, b = 48, 18
while b != 0:
    print((a, b), end=" ")
    a, b = b, a % b
print("->", a)
print(48 * -1 + 18 * 3)                                 # 6


# ---------------------------------------------------------------------------
# 5. Numbers on a clock: modulo
# EN: 10 o'clock + 5 hours = 3 o'clock: (10 + 5) % 12. You may take % after every single + and *, the result
#     stays the same. In Python, the result of % is never negative if the modulus is positive: -1 % 12 is 11.
# ID: Jam 10 + 5 jam = jam 3: (10 + 5) % 12. Kamu boleh mengambil % setelah setiap + dan *, hasilnya tetap
#     sama. Di Python, hasil % tidak pernah negatif kalau modulusnya positif: -1 % 12 adalah 11.
# ---------------------------------------------------------------------------
print((123 * 456) % 7, (123 % 7) * (456 % 7) % 7, -1 % 12)  # 4 4 11


# ---------------------------------------------------------------------------
# 6. Fast powers
# EN: 3 ** 13 needs 12 multiplications, or only a few: square again and again (3, 3 ** 2, 3 ** 4, 3 ** 8), and
#     multiply those that you need: 13 = 8 + 4 + 1. The odd exponents tell you which ones. An exponent with 30
#     digits only needs about 100 steps.
# ID: 3 ** 13 butuh 12 perkalian, atau hanya beberapa: kuadratkan terus (3, 3 ** 2, 3 ** 4, 3 ** 8), lalu
#     kalikan yang kamu butuhkan: 13 = 8 + 4 + 1. Eksponen ganjil memberi tahu yang mana. Eksponen 30 digit
#     hanya butuh kira-kira 100 langkah.
# ---------------------------------------------------------------------------
base, exponent, result = 3, 13, 1
while exponent > 0:
    if exponent % 2 == 1:
        result *= base
    print((exponent, base, result), end=" ")
    base *= base
    exponent //= 2
print(result == 3 ** 13)


# ---------------------------------------------------------------------------
# 7. The inverse, and RSA
# EN: On a clock with 40 hours, 7 * 23 = 161 is 1. So 23 undoes the 7: it is the inverse. It only exists if
#     the gcd is 1, and Euclid finds it: 7 * x + 40 * y == 1, so 7 * x is 1 on the clock, and x % 40 is the
#     inverse. RSA uses this. n = p * q is public, and message ** e % n locks. Unlocking needs the inverse of
#     e on the clock with (p - 1) * (q - 1) hours, and you only know this number if you know p and q. For huge
#     primes, nobody can find them from n.
# ID: Di jam dengan 40 angka, 7 * 23 = 161 adalah 1. Jadi 23 membatalkan 7: itulah inversnya. Invers hanya ada
#     kalau gcd-nya 1, dan Euclid menemukannya: 7 * x + 40 * y == 1, jadi 7 * x adalah 1 di jam itu, dan x %
#     40 adalah inversnya. RSA memakai ini. n = p * q bersifat publik, dan message ** e % n mengunci.
#     Membukanya butuh invers dari e di jam dengan (p - 1) * (q - 1) angka, dan kamu hanya tahu angka itu
#     kalau tahu p dan q. Untuk bilangan prima yang sangat besar, tidak ada yang bisa menemukannya dari n.
# ---------------------------------------------------------------------------
print(7 * 23 % 40, 7 * -17 % 40, -17 % 40)              # 1 1 23
n, e, d = 5 * 11, 7, 23                                             # (5 - 1) * (11 - 1) == 40
print(9 ** e % n, (9 ** e % n) ** d % n)                # 4 9


# ---------------------------------------------------------------------------
# 8. Groups: equivalence relations
# EN: "is in the same class as" is reflexive, symmetric and transitive. Such a relation always cuts the set
#     into groups without overlap. To find them: begin with one item, add its friends, the friends of the
#     friends, ... A for loop over a list also visits items that you append during the loop. Remember in a set
#     who was seen: `in` on a set is fast, on a list it is slow.
# ID: "satu kelas dengan" bersifat refleksif, simetris, dan transitif. Relasi seperti itu selalu membagi
#     himpunannya menjadi kelompok-kelompok yang tidak tumpang tindih. Untuk menemukannya: mulai dari satu
#     anggota, tambahkan temannya, teman dari temannya, ... Loop for atas list juga mengunjungi item yang kamu
#     append selama loop. Ingat siapa yang sudah dilihat di sebuah set: `in` pada set cepat, pada list lambat.
# ---------------------------------------------------------------------------
friends = {1: [2], 2: [1, 5], 3: [], 5: [2]}
group = [1]
for member in group:
    for friend in friends[member]:
        if friend not in group:
            group.append(friend)
print(group)                                            # [1, 2, 5]


# ---------------------------------------------------------------------------
# 9. Orders: permutations
# EN: 3 items have 3 * 2 * 1 = 6 orders, math.factorial(3). Sorted like in a dictionary, the first 2 (= 2!)
#     begin with the smallest item, the next 2 with the second one. So order number 4 begins with item number
#     4 // 2 = 2, and inside this block it is number 4 % 2 = 0. divmod(4, 2) returns both.
# ID: 3 item punya 3 * 2 * 1 = 6 urutan, math.factorial(3). Diurutkan seperti di kamus, 2 (= 2!) yang pertama
#     diawali item terkecil, 2 berikutnya item kedua. Jadi urutan nomor 4 diawali item nomor 4 // 2 = 2, dan
#     di dalam blok itu ia nomor 4 % 2 = 0. divmod(4, 2) mengembalikan keduanya.
# ---------------------------------------------------------------------------
print(["".join(order) for order in permutations("abc")])  # ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
print(math.factorial(3), divmod(4, math.factorial(2)))  # 6 (2, 0)


# ---------------------------------------------------------------------------
# 10. Coloring a graph
# EN: Neighbors need different colors: countries on a map, exams with the same students, radio stations that
#     disturb each other. Always taking the first free color isn't the best way, the order decides. To be
#     sure, try all possibilities, but step back as soon as one can't work (backtracking). Is 1 color enough?
#     2? 3? The first yes is the answer.
# ID: Tetangga butuh warna berbeda: negara di peta, ujian dengan mahasiswa yang sama, stasiun radio yang
#     saling mengganggu. Selalu mengambil warna bebas pertama bukan cara terbaik, urutannya menentukan. Supaya
#     pasti, coba semua kemungkinan, tapi mundur begitu satu langkah tidak bisa berhasil (backtracking).
#     Apakah 1 warna cukup? 2? 3? "Ya" yang pertama adalah jawabannya.
# ---------------------------------------------------------------------------
row = {"a": ["b"], "b": ["a", "c"], "c": ["b", "d"], "d": ["c"]}
for order in ("abcd", "adbc"):
    colors = {}
    for name in order:
        used = {colors.get(other) for other in row[name]}
        colors[name] = next(color for color in range(9) if color not in used)
    print(order, colors)
    # abcd {'a': 0, 'b': 1, 'c': 0, 'd': 1}
    # adbc {'a': 0, 'd': 0, 'b': 1, 'c': 2}


# ---------------------------------------------------------------------------
# 11. Clauses: puzzles as logic
# EN: Every logic puzzle can be written as a list of clauses: "a or not c" and "b or c" and ... Give the
#     variables numbers, and write -3 for "not 3": [[1, -3], [2, 3]]. Two tricks make the search fast. A
#     clause with only ONE possibility left must be true, so you know a value for free. And a known value
#     makes other clauses shorter or removes them, which often leads to the next free value. If a clause
#     becomes empty, nothing can make it true: step back.
# ID: Setiap teka-teki logika bisa ditulis sebagai list klausa: "a atau bukan c" dan "b atau c" dan ... Beri
#     nomor pada variabelnya, dan tulis -3 untuk "bukan 3": [[1, -3], [2, 3]]. Dua trik membuat pencariannya
#     cepat. Klausa yang hanya punya SATU kemungkinan tersisa harus benar, jadi kamu mendapat satu nilai
#     gratis. Dan nilai yang sudah diketahui memendekkan klausa lain atau menghapusnya, yang sering
#     menghasilkan nilai gratis berikutnya. Kalau sebuah klausa menjadi kosong, tidak ada yang bisa membuatnya
#     benar: mundur.
# ---------------------------------------------------------------------------
clauses, known = [[1, -3], [2, 3], [-1]], -1                        # [-1] has one possibility / [-1] punya satu kemungkinan
print([[number for number in clause if number != -known] for clause in clauses if known not in clause])  # [[-3], [2, 3]]


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - "It worked for 1, 2, 3 and 10, so it is always true." No number of examples is a proof, but one
#     counterexample ends the discussion.
#     - Reading "if a, then b" backwards. "If it rains, the street is wet" doesn't mean that a wet street
#       proves the rain.
#     - Calculating base ** exponent first and % afterwards. The number in the middle doesn't fit into any computer.
#     - Using your own encryption in a real program. The math is right, but there are many traps around it.
# ID: - "Berhasil untuk 1, 2, 3, dan 10, jadi selalu benar." Contoh sebanyak apa pun bukan bukti, tapi satu
#     counterexample mengakhiri diskusi.
#     - Membaca "jika a, maka b" secara terbalik. "Jika hujan, jalannya basah" tidak berarti jalan yang basah
#       membuktikan hujan.
#     - Menghitung base ** exponent dulu, baru %. Angka di tengahnya tidak muat di komputer mana pun.
#     - Memakai enkripsi buatan sendiri di program sungguhan. Matematikanya benar, tapi ada banyak jebakan di
#       sekitarnya.
# ---------------------------------------------------------------------------
