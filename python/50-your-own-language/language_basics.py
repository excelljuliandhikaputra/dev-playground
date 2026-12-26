"""
Topic 50 - How a Programming Language Works
Topik 50 - Cara Kerja Sebuah Bahasa Pemrograman
===============================================
EN: Read this before kopi_unsolved.py. The examples are a tiny calculator, so the project stays yours.
ID: Baca ini sebelum kopi_unsolved.py. Contohnya kalkulator kecil, jadi proyeknya tetap milikmu.

    1. Three steps                         | Tiga langkah
    2. Text to tokens                      | Teks ke token
    3. The tree                            | Pohon
    4. A function that reads one thing     | Fungsi yang membaca satu hal
    5. Which sign first?                   | Tanda mana yang lebih dulu?
    6. Walking through the tree            | Berjalan melewati pohon
    7. Functions have their own names      | Fungsi punya nama sendiri
    8. An exception as an exit             | Exception sebagai jalan keluar
    9. Good error messages                 | Pesan error yang baik
   10. Common mistakes                     | Kesalahan umum

Run this file:  python language_basics.py
EN: You need Topic 12 (exceptions, recursion), Topic 26 or 33 (re) and Topic 35 (trees made of tuples or dicts).
ID: Kamu butuh Topik 12 (exception, rekursi), Topik 26 atau 33 (re), dan Topik 35 (pohon dari tuple atau dict).
"""

import re


# ---------------------------------------------------------------------------
# 1. Three steps
# EN: Python reads your file in the same way as the program that you will write:
#         text -> tokens     cut into words, numbers and signs. "12+x" has 3 tokens
#         tokens -> tree     what belongs together? In 1 + 2 * 3, the 2 belongs to the 3
#         tree -> result     walk through the tree and do what it says
#     Every step is small, and each one can be tested alone.
# ID: Python membaca file-mu dengan cara yang sama seperti program yang akan kamu tulis:
#         teks -> token      dipotong menjadi kata, angka, dan tanda. "12+x" punya 3 token
#         token -> pohon     apa yang saling terkait? Di 1 + 2 * 3, angka 2 milik angka 3
#         pohon -> hasil     berjalan melewati pohon dan melakukan yang tertulis
#     Setiap langkahnya kecil, dan masing-masing bisa diuji sendiri.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Text to tokens
# EN: One pattern with a name for every kind: (?P<name>...). The | means "or", and the first one that fits
#     wins. So longer signs come first: == before = .
#         pattern.match(text, place)    looks exactly at this place, or gives None
#         match.lastgroup               the name of the group that fitted
#         match[...], match.end()       the text, and the place behind it
#     A name like "print" fits the pattern for names, so check afterwards whether it is one of your special words.
# ID: Satu pola dengan nama untuk setiap jenis: (?P<nama>...). Tanda | berarti "atau", dan yang pertama cocok
#     menang. Jadi tanda yang lebih panjang ditulis dulu: == sebelum = .
#         pattern.match(text, place)    melihat tepat di posisi ini, atau memberi None
#         match.lastgroup               nama grup yang cocok
#         match[...], match.end()       teksnya, dan posisi di belakangnya
#     Nama seperti "print" cocok dengan pola untuk nama, jadi periksa setelahnya apakah itu salah satu kata khususmu.
# ---------------------------------------------------------------------------
pattern = re.compile(r"(?P<space>\s+)|(?P<number>\d+)|(?P<sign>==|[=+*()])")
match = pattern.match("12 == 5", 3)
print(match.lastgroup, match[match.lastgroup], match.end())  # sign == 5
print(pattern.match("12 ? 5", 3))                       # None


def cut(text):
    tokens, place = [], 0
    while place < len(text):
        match = pattern.match(text, place)
        if match is None:
            raise ValueError(f"I don't understand {text[place]!r}")
        place = match.end()
        if match.lastgroup != "space":
            tokens.append(match[match.lastgroup])
    return tokens


print(cut("2 + 3*(4+ 10)"))                             # ['2', '+', '3', '*', '(', '4', '+', '10', ')']


# ---------------------------------------------------------------------------
# 3. The tree
# EN: A tuple whose first part says what it is. Its other parts can be trees again. 1 + 2 * 3 and (1 + 2) * 3
#     have the same numbers, but different trees. After this step, brackets are not needed anymore: the tree
#     already says what comes first.
# ID: Sebuah tuple yang bagian pertamanya menyebut jenisnya. Bagian lainnya bisa berupa pohon lagi. 1 + 2 * 3
#     dan (1 + 2) * 3 punya angka yang sama, tapi pohon yang berbeda. Setelah langkah ini, kurung tidak
#     dibutuhkan lagi: pohonnya sudah menyebut mana yang lebih dulu.
#
#          +                *
#         / \              / \
#        1   *            +   3
#           / \          / \
#          2   3        1   2
# ---------------------------------------------------------------------------
first = ("op", "+", 1, ("op", "*", 2, 3))
second = ("op", "*", ("op", "+", 1, 2), 3)


# ---------------------------------------------------------------------------
# 4. A function that reads one thing
# EN: Every rule of the language becomes one function. It looks at the next token, takes what belongs to it,
#     and returns a tree. What comes after it is not its business: it stays there for the caller. look() only
#     looks, take() goes one further. Functions may call each other in a circle: a bracket contains a whole
#     calculation, and a calculation contains brackets. That is recursion, and it ends because every step
#     takes at least one token.
# ID: Setiap aturan bahasa menjadi satu fungsi. Ia melihat token berikutnya, mengambil yang menjadi miliknya,
#     dan mengembalikan pohon. Yang ada setelahnya bukan urusannya: tetap di sana untuk pemanggilnya. look()
#     hanya melihat, take() maju satu langkah. Fungsi boleh saling memanggil dalam lingkaran: kurung berisi
#     seluruh perhitungan, dan perhitungan berisi kurung. Itulah rekursi, dan ia berhenti karena setiap
#     langkah mengambil paling sedikit satu token.
# ---------------------------------------------------------------------------
class Tokens:
    def __init__(self, tokens):
        self.tokens, self.place = tokens, 0

    def look(self):
        return self.tokens[self.place] if self.place < len(self.tokens) else ""

    def take(self):
        self.place += 1
        return self.tokens[self.place - 1]


# ---------------------------------------------------------------------------
# 5. Which sign first?
# EN: One function per level. The weakest sign is at the top: a sum is made of products, and a product is made
#     of single things. So read_sum asks read_product for its parts, and gets 2 * 3 back as ONE finished tree.
#     Nobody has to compare signs.
#     The loop puts everything that it has so far on the left side. That gives 10 - 3 - 2 = (10 - 3) - 2,
#     which is what we want.
# ID: Satu fungsi per tingkat. Tanda yang paling lemah ada di atas: penjumlahan terdiri dari perkalian, dan
#     perkalian terdiri dari hal tunggal. Jadi read_sum meminta bagiannya kepada read_product, dan menerima 2
#     * 3 sebagai SATU pohon yang sudah jadi. Tidak ada yang perlu membandingkan tanda. Loop-nya menaruh semua
#     yang sudah didapat di sisi kiri. Itu memberi 10 - 3 - 2 = (10 - 3) - 2, seperti yang kita mau.
# ---------------------------------------------------------------------------
def read_single(tokens):
    if tokens.look() == "(":
        tokens.take()
        tree = read_sum(tokens)
        tokens.take()                          # EN: the ")" / ID: tanda ")"
        return tree
    return int(tokens.take())


def read_product(tokens):
    tree = read_single(tokens)
    while tokens.look() == "*":
        tree = ("op", tokens.take(), tree, read_single(tokens))
    return tree


def read_sum(tokens):
    tree = read_product(tokens)
    while tokens.look() == "+":
        tree = ("op", tokens.take(), tree, read_product(tokens))
    return tree


print(read_sum(Tokens(cut("1 + 2 * 3"))) == first, read_sum(Tokens(cut("(1 + 2) * 3"))) == second)  # True True
print(read_sum(Tokens(cut("1 + 2 + 3"))))               # ('op', '+', ('op', '+', 1, 2), 3)


# ---------------------------------------------------------------------------
# 6. Walking through the tree
# EN: The same trick again: first the values of both sides, then this one. In the project, commands work
#     alike: an "if" runs one of two lists, a "while" runs its list again and again. A dict with lambdas saves
#     a long chain of if for the signs.
# ID: Trik yang sama lagi: nilai kedua sisinya dulu, lalu yang ini. Di proyek, perintah bekerja serupa: "if"
#     menjalankan salah satu dari dua list, "while" menjalankan list-nya berulang-ulang. Dict berisi lambda
#     menghemat rantai if yang panjang untuk tanda-tandanya.
# ---------------------------------------------------------------------------
ACTIONS = {"+": lambda a, b: a + b, "*": lambda a, b: a * b}


def value_of(tree):
    if isinstance(tree, int):
        return tree
    kind, sign, left, right = tree
    return ACTIONS[sign](value_of(left), value_of(right))


print(value_of(first), value_of(second))                # 7 9


# ---------------------------------------------------------------------------
# 7. Functions have their own names
# EN: A function gets a copy of the names plus its parameters. a | b makes a new dict, and b wins if both have
#     a name. So a change inside doesn't reach the outside, and every call has its own n. That is why a
#     function can call itself.
# ID: Fungsi mendapat salinan nama-nama ditambah parameternya. a | b membuat dict baru, dan b menang kalau
#     keduanya punya nama yang sama. Jadi perubahan di dalam tidak sampai ke luar, dan setiap panggilan punya
#     n sendiri. Karena itu sebuah fungsi bisa memanggil dirinya sendiri.
# ---------------------------------------------------------------------------
outside = {"price": 500, "n": 1}
inside = outside | dict(zip(["n"], [8]))
inside["price"] = 0
print(outside, inside)                                  # {'price': 500, 'n': 1} {'price': 0, 'n': 8}


# ---------------------------------------------------------------------------
# 8. An exception as an exit
# EN: `return` can stand deep inside: in an if, in a loop, in another if. It must stop all of them at once. An
#     exception does exactly that: it falls through all calls until somebody catches it, and it can carry a
#     value. Here it isn't an error, only the fastest way out.
# ID: `return` bisa berada jauh di dalam: di dalam if, di dalam loop, di dalam if lain. Ia harus menghentikan
#     semuanya sekaligus. Exception melakukan persis itu: ia jatuh melewati semua panggilan sampai ada yang
#     menangkapnya, dan ia bisa membawa nilai. Di sini ia bukan error, hanya jalan keluar tercepat.
# ---------------------------------------------------------------------------
class Found(Exception):
    def __init__(self, value):
        self.value = value


def search(box):
    for thing in box:
        if isinstance(thing, list):
            search(thing)
        elif thing > 10:
            raise Found(thing)


try:
    search([1, [2, [3, 40], 50]])
except Found as result:
    print("found:", result.value)                       # found: 40


# ---------------------------------------------------------------------------
# 9. Good error messages
# EN: Whoever uses your language never wants to see a Python error. So check first and raise your own error,
#     with the line and with what you found. {value!r} shows the quotes too, so an empty text doesn't look
#     like nothing. And (4.0).is_integer() tells you that a float can be shown without ".0".
# ID: Orang yang memakai bahasamu tidak pernah mau melihat error Python. Jadi periksa dulu dan raise error-mu
#     sendiri, dengan nomor baris dan apa yang ketemu. {value!r} juga menampilkan tanda kutipnya, jadi teks
#     kosong tidak terlihat seperti tidak ada. Dan (4.0).is_integer() memberi tahu bahwa sebuah float bisa
#     ditampilkan tanpa ".0".
# ---------------------------------------------------------------------------
try:
    cut("1 + ?")
except ValueError as error:
    print("line 1:", error)                             # line 1: I don't understand '?'
print((4.0).is_integer(), (3.5).is_integer(), int(4.0))  # True False 4


# ---------------------------------------------------------------------------
# 10. Common mistakes
# EN: - Looking without taking: the loop sees the same token forever.
#     - Taking too much: a function also takes the token behind its part, and the caller misses it.
#     - = before == in the pattern: then "==" becomes two tokens.
#     - Reading a - b - c from the right: 10 - 3 - 2 becomes 9.
#     - Using eval: then you have written no language, and a foreign program could do everything on your computer.
# ID: - Melihat tanpa mengambil: loop-nya melihat token yang sama selamanya.
#     - Mengambil terlalu banyak: sebuah fungsi ikut mengambil token di belakang bagiannya, lalu pemanggilnya
#       kehilangan token itu.
#     - = sebelum == di dalam pola: "==" lalu menjadi dua token.
#     - Membaca a - b - c dari kanan: 10 - 3 - 2 menjadi 9.
#     - Memakai eval: kamu tidak menulis bahasa apa pun, dan program orang lain bisa melakukan segalanya di
#       komputermu.
# ---------------------------------------------------------------------------
