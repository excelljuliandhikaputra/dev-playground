"""
Topic 83 - Break It First
Topik 83 - Rusakkan Duluan
========================================
EN: Topics covered in this lesson file. Read it before break_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum break_exercises_unsolved.py.

    1. Try to break it                    | Coba merusaknya
    2. Edges                              | Batas
    3. Combinations                       | Kombinasi
    4. Tests that sometimes fail          | Tes yang kadang gagal
    5. A rule instead of examples         | Aturan, bukan contoh
    6. Old against new                    | Lama melawan baru
    7. Make it small                      | Buat jadi kecil
    8. Which tests first?                 | Tes mana dulu?
    9. An app is a map                    | Aplikasi adalah peta
   10. Who tests the tests?               | Siapa yang menguji tesnya?
   11. Common mistakes                    | Kesalahan umum

Run this file:  python break_basics.py
EN: You need Topic 23 (testing). Topic 39 (regular expressions) helps with Exercise 9. Nothing has to be installed.
ID: Kamu butuh Topik 23 (testing). Topik 39 (regular expression) membantu untuk Soal 9. Tidak ada yang perlu diinstal.
"""

import copy
import random
import re
from collections import deque
from itertools import count, product


# ---------------------------------------------------------------------------
# 1. Try to break it
# EN: Whoever writes a program wants it to work, and so they test what works. A good tester thinks the other
#     way round: how can I break this? Every bug that you find is one that your users don't find. This lesson
#     shows how the computer can search for you. By the way: the checker of every exercise in this course was
#     tested like in part 10.
# ID: Siapa pun yang menulis program ingin programnya berfungsi, jadi ia mengetes yang berfungsi. Penguji yang
#     baik berpikir sebaliknya: bagaimana aku bisa merusak ini? Setiap bug yang kamu temukan adalah bug yang
#     tidak ditemukan penggunamu. Materi ini menunjukkan bagaimana komputer bisa mencarinya untukmu.
#     Omong-omong: checker dari soal-soal di kursus ini diuji seperti di bagian 10.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Edges
# EN: A ticket for people from 12 to 65. Testing 30 finds almost nothing. Testing 11, 12, 13 and 64, 65, 66
#     finds "<" instead of "<=". A set removes doubles, and sorted makes a list from it.
# ID: Tiket untuk orang berumur 12 sampai 65. Mengetes 30 hampir tidak menemukan apa-apa. Mengetes 11, 12, 13
#     dan 64, 65, 66 menemukan "<" yang seharusnya "<=". Set membuang yang ganda, dan sorted membuat list
#     darinya.
# ---------------------------------------------------------------------------
def may_ride(age):
    return 12 < age <= 65       # a bug / ada bug


print(may_ride(30), may_ride(12), sorted({3, 1, 3, 2}))  # True False [1, 2, 3]


# ---------------------------------------------------------------------------
# 3. Combinations
# EN: 3 browsers, 2 languages, 2 colors: 3 * 2 * 2 = 12 combinations. product from itertools makes all of
#     them, and *lists hands over every list as its own argument. With 10 settings of 4 values it would be
#     more than a million, so choose the important ones.
# ID: 3 browser, 2 bahasa, 2 warna: 3 * 2 * 2 = 12 kombinasi. product dari itertools membuat semuanya, dan
#     *lists menyerahkan setiap list sebagai argumen sendiri. Dengan 10 pengaturan berisi 4 nilai, jumlahnya
#     lebih dari satu juta, jadi pilih yang penting.
# ---------------------------------------------------------------------------
lists = [["id", "en"], [True, False]]
print(list(product(*lists)), 4 ** 10)                   # [('id', True), ('id', False), ('en', True), ('en', False)] 1048576
print(dict(zip(["language", "dark"], ("id", True))))    # {'language': 'id', 'dark': True}


# ---------------------------------------------------------------------------
# 4. Tests that sometimes fail
# EN: A test that is green today and red tomorrow, without any change, is called flaky. The reasons:
#     randomness, the clock, the internet, the order of the tests. The danger: people get used to it and also
#     ignore a real bug. A function can be handed over like any other value, and a crash is caught with except
#     Exception.
# ID: Tes yang hari ini hijau dan besok merah, tanpa perubahan apa pun, disebut flaky. Penyebabnya: keacakan,
#     jam, internet, urutan tesnya. Bahayanya: orang jadi terbiasa dan juga mengabaikan bug yang nyata. Fungsi
#     bisa diserahkan seperti nilai lainnya, dan crash ditangkap dengan except Exception.
# ---------------------------------------------------------------------------
rng = random.Random(5)          # the same seed gives the same "luck" / seed yang sama memberi "keberuntungan" yang sama
print([rng.random() < 0.8 for _ in range(6)])           # [True, True, True, False, True, False]


# ---------------------------------------------------------------------------
# 5. A rule instead of examples (property-based testing)
# EN: Examples only test what you have thought of. A rule is true for EVERY input: a sorted list has the same
#     items, and every item is at least as large as the one before. So let the computer invent thousands of
#     inputs and check the rule. count() counts forever, and a loop that stops at the first problem doesn't
#     mind. Give the function a copy: a bad function may change the input, and then you would show the wrong
#     one. For real projects there is the package Hypothesis, which works in this way.
# ID: Contoh hanya mengetes yang sudah kamu pikirkan. Sebuah aturan berlaku untuk SETIAP input: list yang
#     sudah diurutkan punya item yang sama, dan setiap item minimal sebesar yang sebelumnya. Jadi biarkan
#     komputer mengarang ribuan input dan memeriksa aturannya. count() menghitung tanpa akhir, dan loop yang
#     berhenti di masalah pertama tidak keberatan. Beri fungsinya salinan: fungsi yang buruk mungkin mengubah
#     input-nya, dan kamu akan menampilkan yang salah. Untuk proyek nyata ada paket Hypothesis yang bekerja
#     dengan cara ini.
# ---------------------------------------------------------------------------
for number in count():
    if round(number / 2) * 2 < number:      # is half, rounded, always enough? / apakah setengah yang dibulatkan selalu cukup?
        print("counterexample / contoh lawan:", number)  # counterexample / contoh lawan: 1
        break
original = [[1], [2]]
twin = copy.deepcopy(original)
twin[0].append(9)
print(original, twin)                                   # [[1], [2]] [[1, 9], [2]]


# ---------------------------------------------------------------------------
# 6. Old against new
# EN: You make a function faster or tidier. The old version knows all the right answers, so use it as the
#     test. Compare the errors too: type(error).__name__ gives the name of the error as a text.
# ID: Kamu membuat sebuah fungsi lebih cepat atau lebih rapi. Versi lamanya tahu semua jawaban yang benar,
#     jadi pakai itu sebagai tesnya. Bandingkan juga error-nya: type(error).__name__ memberi nama error-nya
#     sebagai teks.
# ---------------------------------------------------------------------------
try:
    int("x")
except Exception as error:
    print(type(error).__name__)                         # ValueError


# ---------------------------------------------------------------------------
# 7. Make it small (shrinking)
# EN: The computer found a list with 50 numbers that crashes your program. Which of them is the reason? Leave
#     out one item. Still broken? Then it wasn't important, and it stays out. Otherwise put it back and try
#     the next one. After every success start again from the beginning: an item that was important before may
#     not be important any more.
# ID: Komputer menemukan list berisi 50 angka yang membuat programmu crash. Yang mana penyebabnya? Buang satu
#     item. Masih rusak? Berarti item itu tidak penting, dan tetap dibuang. Kalau tidak, kembalikan dan coba
#     yang berikutnya. Setelah setiap keberhasilan, mulai lagi dari awal: item yang tadinya penting mungkin
#     tidak penting lagi.
# ---------------------------------------------------------------------------
items = ["a", "b", "c", "d"]
print([items[:place] + items[place + 1:] for place in range(len(items))])  # [['b', 'c', 'd'], ['a', 'c', 'd'], ['a', 'b', 'd'], ['a', 'b', 'c']]


# ---------------------------------------------------------------------------
# 8. Which tests first?
# EN: Coverage tells which lines of the program a test runs. A line that no test runs can hide any bug. If you
#     don't have time for all tests, begin with the one that covers the most, then the one that adds the most
#     new lines. new = lines - done removes what is already covered.
# ID: Coverage memberi tahu baris mana dari program yang dijalankan sebuah tes. Baris yang tidak dijalankan
#     tes mana pun bisa menyembunyikan bug apa saja. Kalau kamu tidak punya waktu untuk semua tes, mulai
#     dengan yang mencakup paling banyak, lalu yang menambah baris baru paling banyak. new = lines - done
#     membuang yang sudah tercakup.
# ---------------------------------------------------------------------------
print({1, 2, 3, 4} - {1, 2}, len({1, 5} - {1, 5}), {1} | {2})  # {3, 4} 0 {1, 2}


# ---------------------------------------------------------------------------
# 9. An app is a map (model checking)
# EN: "Basket empty, not paid" is one state. Every button leads to another state. So an app is a map, and the
#     question "can the user pay for an empty basket?" is a search for a way. Breadth-first search (Topic 24)
#     finds the shortest one: look at all states that are one click away, then two clicks, and so on. Remember
#     for every state where you came from, and then walk back.
# ID: "Keranjang kosong, belum bayar" adalah satu state. Setiap tombol membawa ke state lain. Jadi sebuah
#     aplikasi adalah peta, dan pertanyaan "bisakah pengguna membayar keranjang kosong?" adalah pencarian
#     jalan. Breadth-first search (Topik 24) menemukan yang terpendek: lihat semua state yang berjarak satu
#     klik, lalu dua klik, dan seterusnya. Ingat untuk setiap state dari mana kamu datang, lalu berjalan
#     mundur.
# ---------------------------------------------------------------------------
before = {"home": None, "basket": ("home", "add"), "paid": ("basket", "pay")}
state, way = "paid", []
while before[state]:
    state, button = before[state]
    way.append(button)
print(way[::-1], deque(["first", "second"]).popleft())  # ['add', 'pay'] first


# ---------------------------------------------------------------------------
# 10. Who tests the tests? (mutation testing)
# EN: All tests are green. Is the program good, or are the tests blind? Put a small bug into the program on
#     purpose, for example < instead of <=, and run the tests. If they stay green, a test is missing.
#     re.finditer finds all places, and .start() and .end() tell where they are. exec(code, space) runs a text
#     as Python code and puts its functions into the dictionary space. Never do this with a text from somebody
#     else.
# ID: Semua tes hijau. Programnya bagus, atau tesnya buta? Masukkan bug kecil ke programnya dengan sengaja,
#     misalnya < padahal seharusnya <=, lalu jalankan tesnya. Kalau tetap hijau, ada tes yang kurang.
#     re.finditer menemukan semua tempatnya, dan .start() dan .end() memberi tahu di mana. exec(code, space)
#     menjalankan sebuah teks sebagai kode Python dan memasukkan fungsi-fungsinya ke dictionary space. Jangan
#     pernah lakukan ini dengan teks dari orang lain.
# ---------------------------------------------------------------------------
code = "def small(n):\n    return n < 5\n"
place = next(re.finditer("<", code))
space = {}
exec(code[:place.start()] + "<=" + code[place.end():], space)
print(place.start(), space["small"](3), space["small"](5), "| [<>=!]= :", re.findall(r"[<>=!]=|[<>]", "a = b <= c > d"))  # 27 True True | [<>=!]= : ['<=', '>']


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Testing only what you know works.
#     - Random tests without a seed: tomorrow you can't repeat the bug.
#     - "except: pass" in a test: it also hides real problems.
#     - Believing 100 % coverage means "no bugs". It only means that every line has run.
#     - Fixing a bug without writing a test for it. It will come back.
# ID: - Hanya mengetes yang kamu tahu berfungsi.
#     - Tes acak tanpa seed: besok kamu tidak bisa mengulang bug-nya.
#     - "except: pass" di dalam tes: itu juga menyembunyikan masalah yang nyata.
#     - Percaya bahwa coverage 100 % berarti "tidak ada bug". Itu hanya berarti setiap baris sudah dijalankan.
#     - Memperbaiki bug tanpa menulis tes untuknya. Bug itu akan kembali.
# ---------------------------------------------------------------------------
