"""
Topic 12 - Intermediate Python
Topik 12 - Python Tingkat Menengah
===================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. List comprehensions                  | List comprehension
    2. Dict, set and nested comprehensions  | Comprehension dict, set dan bersarang
    3. lambda and key= (sorted, min, max)   | lambda dan key= (sorted, min, max)
    4. map, filter, zip, any, all           | map, filter, zip, any, all
    5. *args and **kwargs                   | *args dan **kwargs
    6. Type hints                           | Type hint (petunjuk tipe)
    7. import styles, math and random       | Cara import, math dan random
    8. datetime: working with dates         | datetime: mengolah tanggal
    9. json: saving data as text            | json: menyimpan data sebagai teks
   10. Your own module, __name__, pip, venv | Modul sendiri, __name__, pip, venv

Run this file:  python intermediate_basics.py
EN: It needs campus_tools.py and courses.json (same folder) and creates
    output_demo.json. The output_ file can be deleted.
ID: File ini butuh campus_tools.py dan courses.json (folder yang sama) dan
    membuat output_demo.json. File output_ boleh dihapus.
"""


# ---------------------------------------------------------------------------
# 1. List comprehensions
# EN: A list comprehension builds a new list in ONE line. It is the short
#     form of the "empty list + for loop + append()" recipe from Topic 05:
#         new_list = [EXPRESSION for ITEM in LIST]
#     Read it from the middle: "for every score in scores, take score + 5".
#     Put `if` at the END to keep only some items (a filter).
#     Put `x if condition else y` at the FRONT to choose a value for EVERY
#     item (the conditional expression from Topic 04).
#     You will use comprehensions all the time to clean data before you
#     give it to a machine-learning model.
# ID: List comprehension membuat list baru dalam SATU baris. Ini bentuk
#     singkat dari resep "list kosong + for loop + append()" di Topik 05:
#         list_baru = [EKSPRESI for ITEM in LIST]
#     Bacanya dari tengah: "untuk setiap score di scores, ambil score + 5".
#     Taruh `if` di AKHIR untuk menyaring sebagian item saja (filter).
#     Taruh `x if kondisi else y` di DEPAN untuk memilih nilai bagi SETIAP
#     item (ekspresi kondisional dari Topik 04).
#     Comprehension akan sering kamu pakai untuk membersihkan data sebelum
#     data itu diberikan ke model machine learning.
# ---------------------------------------------------------------------------
scores = [88, 72, 95, 45, 80, 61]

curved = []                             # the Topic 05 way / cara Topik 05
for score in scores:
    curved.append(score + 5)
print(curved)                           # [93, 77, 100, 50, 85, 66]

curved = [score + 5 for score in scores]            # the same in one line / sama, dalam satu baris
print(curved)                           # [93, 77, 100, 50, 85, 66]

passed = [score for score in scores if score >= 65]                 # filter: `if` at the END
print(passed)                           # [88, 72, 95, 80]

labels = ["PASS" if score >= 65 else "FAIL" for score in scores]    # x if c else y at the FRONT
print(labels)                           # ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'FAIL']

raw_names = ["  ani ", "BUDI", "citra  "]
clean_names = [name.strip().title() for name in raw_names]          # string methods work too
print(clean_names)                      # ['Ani', 'Budi', 'Citra']

print(sum([score for score in scores if score >= 65]))  # 335  (total of the passing scores / total nilai yang lulus)
print(len([score for score in scores if score < 65]))   # 2    (how many failed / berapa yang gagal)
print([number * number for number in range(1, 6)])      # [1, 4, 9, 16, 25]

# [score for score in scores if score >= 65 else 0]
#       -> SyntaxError: a filter `if` at the END cannot have `else`.
#          For a value for EVERY item, put it at the FRONT:
#          [score if score >= 65 else 0 for score in scores]
#          `if` penyaring di AKHIR tidak boleh punya `else`. Untuk nilai bagi
#          SETIAP item, taruh di DEPAN: [score if score >= 65 else 0 for score in scores]
# EN: If the logic needs many steps, a normal for loop is easier to read. That's fine.
# ID: Kalau logikanya butuh banyak langkah, for loop biasa lebih mudah dibaca. Itu tidak apa-apa.


# ---------------------------------------------------------------------------
# 2. Dict, set and nested comprehensions
# EN: The same idea works for other collections:
#       dict:  {KEY: VALUE for ITEM in ...}    -> a dictionary
#       set:   {VALUE for ITEM in ...}         -> a set (unique values, no order)
#     .items() gives the key AND the value of a dict (Topic 05).
#     A comprehension can sit INSIDE another one. That is how you build or
#     change a 2D list (a table = a list of rows):
#       [[... for score in row] for row in table]
#     The outer part goes over the rows, the inner part over one row.
# ID: Ide yang sama berlaku untuk koleksi lain:
#       dict:  {KEY: VALUE for ITEM in ...}    -> dictionary
#       set:   {VALUE for ITEM in ...}         -> set (nilai unik, tanpa urutan)
#     .items() memberi key DAN value dari dict (Topik 05).
#     Sebuah comprehension bisa berada DI DALAM comprehension lain. Begitulah
#     cara membuat atau mengubah list 2D (tabel = list berisi baris):
#       [[... for score in row] for row in table]
#     Bagian luar mengulang setiap baris, bagian dalam mengulang isi satu baris.
# ---------------------------------------------------------------------------
course_names = ["Algorithms", "English", "Pancasila"]
name_lengths = {course: len(course) for course in course_names}
print(name_lengths)                     # {'Algorithms': 10, 'English': 7, 'Pancasila': 9}

prices = {"Notebook": 15000, "Pen": 5000, "Backpack": 120000}
sale_prices = {item: price * 90 // 100 for item, price in prices.items()}
print(sale_prices)                      # {'Notebook': 13500, 'Pen': 4500, 'Backpack': 108000}
cheap_items = {item: price for item, price in prices.items() if price < 20000}
print(cheap_items)                      # {'Notebook': 15000, 'Pen': 5000}

typed_cities = ["Surabaya", "surabaya ", "Malang", "SURABAYA", "Sidoarjo"]
cities = {city.strip().title() for city in typed_cities}
print(len(cities))                      # 3
print(sorted(cities))                   # ['Malang', 'Sidoarjo', 'Surabaya']  (sorted(): a set has no order)

score_table = [
    [88, 92, 85],       # Ani:   Algorithms, English, Pancasila
    [72, 65, 80],       # Budi
    [95, 58, 90],       # Citra
]
bonus_table = [[score + 2 for score in row] for row in score_table]
print(bonus_table)                      # [[90, 94, 87], [74, 67, 82], [97, 60, 92]]
row_totals = [sum(row) for row in score_table]
print(row_totals)                       # [265, 217, 243]
empty_grid = [[0 for column in range(3)] for row in range(2)]
print(empty_grid)                       # [[0, 0, 0], [0, 0, 0]]

# empty = {}            -> this is an empty DICT, not a set. An empty set is set().
#                          ini DICT kosong, bukan set. Set kosong ditulis set().
# {item: price for item in prices}
#                       -> NameError: name 'price' is not defined.
#                          Loop over prices.items() to get the key AND the value.
#                          Pakai prices.items() supaya dapat key DAN value-nya.


# ---------------------------------------------------------------------------
# 3. lambda and key= (sorted, min, max)
# EN: lambda makes a tiny function without a name, in one line:
#         lambda PARAMETERS: EXPRESSION
#     The result of the expression is returned automatically (no `return`).
#     Its favourite job: telling sorted(), min() and max() WHAT to compare,
#     with key=. sorted() calls the key function on every item and sorts by
#     the results. reverse=True sorts from high to low.
#     A TUPLE key sorts by the first value, and on a tie by the second one:
#         key=lambda s: (-s["score"], s["name"])  -> score high to low, then name A-Z
#     (the minus sign turns "high to low" into "low to high" for numbers).
#     On a tie, sorted() keeps the original order of the items.
#     sorted() always makes a NEW list; the old list does not change.
#     You will see the same idea in pandas (Topic 15): .apply(lambda ...).
# ID: lambda membuat fungsi kecil tanpa nama, dalam satu baris:
#         lambda PARAMETER: EKSPRESI
#     Hasil ekspresinya otomatis di-return (tanpa `return`).
#     Tugas favoritnya: memberi tahu sorted(), min() dan max() APA yang
#     dibandingkan, lewat key=. sorted() memanggil fungsi key untuk setiap
#     item lalu mengurutkan berdasarkan hasilnya. reverse=True mengurutkan
#     dari besar ke kecil.
#     Key berupa TUPLE mengurutkan berdasarkan nilai pertama, dan kalau sama,
#     berdasarkan nilai kedua:
#         key=lambda s: (-s["score"], s["name"])  -> nilai besar ke kecil, lalu nama A-Z
#     (tanda minus mengubah "besar ke kecil" menjadi "kecil ke besar" untuk angka).
#     Kalau nilainya sama, sorted() mempertahankan urutan aslinya.
#     sorted() selalu membuat list BARU; list lamanya tidak berubah.
#     Ide yang sama akan kamu temui di pandas (Topik 15): .apply(lambda ...).
# ---------------------------------------------------------------------------
def add_five(score):
    return score + 5


add_five_lambda = lambda score: score + 5       # the same function as a lambda / fungsi yang sama sebagai lambda
print(add_five(80), add_five_lambda(80))        # 85 85
# EN: Giving a lambda a name like this is only for the demo. For a named function, use def.
# ID: Memberi nama pada lambda seperti ini hanya untuk contoh. Untuk fungsi bernama, pakai def.

students = [
    {"name": "Eka", "score": 72},
    {"name": "Ani", "score": 88},
    {"name": "Budi", "score": 72},
    {"name": "Citra", "score": 95},
]
by_name = sorted(students, key=lambda student: student["name"])
print([student["name"] for student in by_name])     # ['Ani', 'Budi', 'Citra', 'Eka']

by_score = sorted(students, key=lambda student: student["score"], reverse=True)
print([student["name"] for student in by_score])    # ['Citra', 'Ani', 'Eka', 'Budi']
#                                       (Eka stays before Budi: a tie keeps the old order / kalau sama, urutan
#                                       lama dipertahankan)

ranking = sorted(students, key=lambda student: (-student["score"], student["name"]))
print([student["name"] for student in ranking])     # ['Citra', 'Ani', 'Budi', 'Eka']
#                                       (tuple key: on a tie, name A-Z / key tuple: kalau sama, nama A-Z)

best = max(students, key=lambda student: student["score"])
print(best)                             # {'name': 'Citra', 'score': 95}  (the whole dict / seluruh dict-nya)
weakest = min(students, key=lambda student: student["score"])
print(weakest["name"])                  # Eka  (on a tie, the first one / kalau sama, yang pertama)

print(sorted(course_names, key=len))    # ['English', 'Pancasila', 'Algorithms']
#                                       (any one-parameter function works as key / fungsi apa pun dengan satu
#                                       parameter bisa jadi key)

# sorted(students)          -> TypeError: '<' not supported between instances of 'dict' and 'dict'
#                              Python doesn't know HOW to compare two dicts: give key=
#                              Python tidak tahu CARA membandingkan dua dict: berikan key=
# sorted(students, key=student["score"])
#                           -> NameError: name 'student' is not defined.
#                              Write key=lambda student: student["score"]
# ranked = students.sort(key=lambda student: student["score"])
#                           -> ranked is None: .sort() changes the ORIGINAL list and returns None.
#                              Use sorted() when you want a new list.
#                              ranked berisi None: .sort() mengubah list ASLI dan mengembalikan None.
#                              Pakai sorted() kalau mau list baru.


# ---------------------------------------------------------------------------
# 4. map, filter, zip, any, all
# EN: map(function, list)     -> applies the function to every item
#     filter(function, list)  -> keeps the items where the function gives True
#     Both give a "lazy" object: wrap them in list() to see the items.
#     A comprehension does the same job and is usually easier to read, so
#     prefer comprehensions. You only need to recognise map/filter when you
#     see them in other people's code.
#     zip(list_a, list_b) pairs the items: first with first, second with
#     second, ... It stops at the SHORTER list.
#     any(list) -> True if AT LEAST ONE value is True
#     all(list) -> True if EVERY value is True
# ID: map(fungsi, list)       -> menjalankan fungsi pada setiap item
#     filter(fungsi, list)    -> menyimpan item yang membuat fungsinya bernilai True
#     Keduanya memberi objek "malas" (lazy): bungkus dengan list() untuk
#     melihat isinya. Comprehension melakukan hal yang sama dan biasanya
#     lebih mudah dibaca, jadi utamakan comprehension. Kamu cukup bisa
#     mengenali map/filter saat melihatnya di kode orang lain.
#     zip(list_a, list_b) memasangkan item: pertama dengan pertama, kedua
#     dengan kedua, ... Berhenti di list yang LEBIH PENDEK.
#     any(list) -> True kalau MINIMAL SATU nilai True
#     all(list) -> True kalau SEMUA nilai True
# ---------------------------------------------------------------------------
price_texts = ["15000", "5000", "120000"]
price_numbers = list(map(int, price_texts))
print(price_numbers)                                # [15000, 5000, 120000]
print([int(text) for text in price_texts])          # [15000, 5000, 120000]  (the same as a comprehension)

expensive = list(filter(lambda price: price > 10000, price_numbers))
print(expensive)                                    # [15000, 120000]
print([price for price in price_numbers if price > 10000])  # [15000, 120000]

names = ["Ani", "Budi", "Citra"]
name_scores = [88, 72, 95]
for name, score in zip(names, name_scores):
    print(f"{name}: {score}")
# Ani: 88
# Budi: 72
# Citra: 95
print(list(zip(names, name_scores)))    # [('Ani', 88), ('Budi', 72), ('Citra', 95)]
print(dict(zip(names, name_scores)))    # {'Ani': 88, 'Budi': 72, 'Citra': 95}
print({name: score >= 75 for name, score in zip(names, name_scores)})
# {'Ani': True, 'Budi': False, 'Citra': True}
print(list(zip(["Ani", "Budi"], [88, 72, 95])))     # [('Ani', 88), ('Budi', 72)]  (95 is dropped / 95 dibuang)

print(all([score >= 65 for score in name_scores]))  # True   (everyone passed / semua lulus)
print(any([score >= 90 for score in name_scores]))  # True   (Citra has 95)
print(any([score < 50 for score in name_scores]))   # False  (nobody below 50 / tidak ada yang di bawah 50)
print(all([]), any([]))                 # True False  (careful with empty lists / hati-hati dengan list kosong)
# EN: You will also see them without [ ]: any(score >= 90 for score in name_scores)
#     Same answer; it stops as soon as the answer is known.
# ID: Kamu juga akan melihatnya tanpa [ ]: any(score >= 90 for score in name_scores)
#     Jawabannya sama; berhenti begitu jawabannya sudah pasti.

# print(map(int, price_texts))  -> <map object at 0x...>, not the numbers. Use list(map(...)).
#                                  bukan angkanya. Pakai list(map(...)).


# ---------------------------------------------------------------------------
# 5. *args and **kwargs
# EN: *name   collects ANY NUMBER of extra positional arguments into a TUPLE.
#     **name  collects ANY NUMBER of extra keyword arguments (key=value)
#             into a DICT.
#     The names args / kwargs are only a habit; the * and ** do the work.
#     Order in the def line: normal parameters, then *args, then **kwargs.
#     When CALLING a function, * and ** do the opposite: * unpacks a list
#     into separate arguments, ** unpacks a dict into key=value arguments.
#     Machine-learning libraries use this a lot, e.g. Model(**settings).
# ID: *nama   mengumpulkan argumen posisi tambahan BERAPA PUN ke dalam TUPLE.
#     **nama  mengumpulkan argumen keyword tambahan (key=value) BERAPA PUN
#             ke dalam DICT.
#     Nama args / kwargs hanya kebiasaan; yang bekerja adalah * dan **.
#     Urutan di baris def: parameter biasa, lalu *args, lalu **kwargs.
#     Saat MEMANGGIL fungsi, * dan ** bekerja sebaliknya: * membongkar list
#     menjadi argumen terpisah, ** membongkar dict menjadi argumen key=value.
#     Library machine learning sering memakainya, misalnya Model(**settings).
# ---------------------------------------------------------------------------
def total_credits(*credits):
    print(credits)
    return sum(credits)


print(total_credits(3, 3, 2))
# (3, 3, 2)
# 8
print(total_credits())
# ()
# 0


def make_profile(name, **details):
    print(details)
    parts = [f"{key}={value}" for key, value in details.items()]
    details_text = ", ".join(parts)
    return f"{name} ({details_text})"


print(make_profile("Excell", faculty="Vocational Studies", semester=1))
# {'faculty': 'Vocational Studies', 'semester': 1}
# Excell (faculty=Vocational Studies, semester=1)


def order_summary(customer, *items, **options):
    note = options.get("note", "-")
    return f"{customer}: {len(items)} items {items}, note: {note}"


print(order_summary("Ani", "Notebook", "Pen", note="gift wrap"))
# Ani: 2 items ('Notebook', 'Pen'), note: gift wrap
print(order_summary("Budi", "Backpack", "Pen", "Notebook"))
# Budi: 3 items ('Backpack', 'Pen', 'Notebook'), note: -

semester_credits = [3, 3, 2, 2]
print(total_credits(*semester_credits))     # the same as total_credits(3, 3, 2, 2)
# (3, 3, 2, 2)
# 10
print(*names)                               # Ani Budi Citra  (the same as print("Ani", "Budi", "Citra"))
print_style = {"sep": " | ", "end": "\n"}
print(*names, **print_style)                # Ani | Budi | Citra  (the same as sep=" | ", end="\n")

# def make_profile(**details, name):    -> SyntaxError: **kwargs must come LAST
#                                          **kwargs harus berada PALING AKHIR
# make_profile("Excell", "Vocational Studies")
#     -> TypeError: make_profile() takes 1 positional argument but 2 were given
#        **details only collects key=value arguments / **details hanya mengumpulkan argumen key=value


# ---------------------------------------------------------------------------
# 6. Type hints
# EN: A type hint writes down WHICH type a parameter, a variable or the
#     return value should have:
#         def average(scores: list[float]) -> float:
#     "scores should be a list of floats, and the function returns a float".
#     Common hints: int, float, str, bool, list[int], dict[str, float].
#     A class can be a hint too, e.g. date (Section 8) or Path (Topic 09).
#     IMPORTANT: Python does NOT check hints while the program runs. They are
#     notes for humans and for VS Code, which uses them for autocomplete and
#     warnings. (Java is different: types are required and the compiler
#     checks them.)
# ID: Type hint menuliskan tipe APA yang seharusnya dimiliki sebuah
#     parameter, variabel, atau nilai kembalian:
#         def average(scores: list[float]) -> float:
#     "scores seharusnya list berisi float, dan fungsinya mengembalikan float".
#     Hint yang umum: int, float, str, bool, list[int], dict[str, float].
#     Class juga bisa jadi hint, misalnya date (Bagian 8) atau Path (Topik 09).
#     PENTING: Python TIDAK mengecek hint saat program berjalan. Hint adalah
#     catatan untuk manusia dan untuk VS Code, yang memakainya untuk
#     autocomplete dan peringatan. (Java berbeda: tipe wajib ditulis dan
#     dicek oleh compiler.)
# ---------------------------------------------------------------------------
def average(scores: list[float]) -> float:
    if len(scores) == 0:
        return 0.0
    return sum(scores) / len(scores)


def is_passing(score: float, passing: int = 65) -> bool:
    return score >= passing


def describe_course(name: str, credits: int) -> str:
    return f"{name} ({credits} credits)"


course_credits: dict[str, int] = {"Algorithms": 3, "English": 2}

print(average([88, 72, 95]))            # 85.0
print(is_passing(64.5))                 # False
print(describe_course("Pancasila", 2))  # Pancasila (2 credits)
print(course_credits["Algorithms"])     # 3
print(describe_course("Calculus", "three"))     # Calculus (three credits)
#                                       (wrong type, but NO error: hints are not checked)
#                                       (tipenya salah, tapi TIDAK error: hint tidak dicek)


# ---------------------------------------------------------------------------
# 7. import styles, math and random
# EN: Python comes with a big STANDARD LIBRARY: modules you can import
#     without installing anything. Three ways to import:
#       import math              -> use the prefix: math.sqrt(16)
#       from math import sqrt    -> only that name, no prefix: sqrt(16)
#       import math as m         -> a short nickname: m.sqrt(16)
#     "import x as y" is how you will import numpy and pandas later:
#       import numpy as np        import pandas as pd
#     Normally ALL imports go at the TOP of a file. In this lesson file each
#     import sits in the section that explains it.
#     random gives "random" numbers. random.seed(n) makes them REPEATABLE:
#     the same seed gives the same numbers on every run. ML code sets a seed
#     so an experiment can be repeated with exactly the same result.
# ID: Python punya STANDARD LIBRARY yang besar: modul yang bisa di-import
#     tanpa menginstal apa pun. Tiga cara import:
#       import math              -> pakai awalan: math.sqrt(16)
#       from math import sqrt    -> hanya nama itu, tanpa awalan: sqrt(16)
#       import math as m         -> nama panggilan pendek: m.sqrt(16)
#     "import x as y" adalah cara kamu meng-import numpy dan pandas nanti:
#       import numpy as np        import pandas as pd
#     Biasanya SEMUA import ditulis di ATAS file. Di file pelajaran ini,
#     setiap import ditaruh di bagian yang menjelaskannya.
#     random memberi angka "acak". random.seed(n) membuatnya BISA DIULANG:
#     seed yang sama memberi angka yang sama setiap kali dijalankan. Kode ML
#     memakai seed supaya eksperimen bisa diulang dengan hasil yang persis sama.
# ---------------------------------------------------------------------------
import math
from math import sqrt
import math as m

print(math.sqrt(81))                    # 9.0
print(sqrt(16))                         # 4.0
print(m.pi)                             # 3.141592653589793
print(math.ceil(4.1), math.floor(4.9))  # 5 4  (round up / round down; bulatkan ke atas / ke bawah)
print(math.ceil(130 / 40))              # 4    (130 students, 40 seats per room -> 4 rooms)
print(round(math.pi, 2))                # 3.14

import random

team = ["Ani", "Budi", "Citra", "Dimas", "Eka"]
random.seed(42)
print(random.randint(1, 100))           # 82   (a whole number from 1 to 100, both included)
print(random.randint(1, 100))           # 15
print(random.choice(team))              # Ani  (one item / satu item)
quiz_order = team[:]                    # a copy: a slice of everything / salinan: slice dari semuanya
random.shuffle(quiz_order)              # mixes the list itself, returns None / mengacak list itu sendiri
print(quiz_order)                       # ['Dimas', 'Eka', 'Ani', 'Budi', 'Citra']
print(random.sample(team, 2))           # ['Ani', 'Eka']  (2 different items / 2 item berbeda)
print(team)                             # ['Ani', 'Budi', 'Citra', 'Dimas', 'Eka']  (the original is unchanged / aslinya tidak berubah)

random.seed(42)                         # the same seed again... / seed yang sama lagi...
print(random.randint(1, 100))           # 82   (...gives the same numbers / ...memberi angka yang sama)

# EN: Never name your OWN file random.py, math.py or json.py. `import random`
#     would then load YOUR file instead of Python's module, and you get odd
#     errors like: AttributeError: module 'random' has no attribute 'seed'
# ID: Jangan pernah memberi nama file-MU random.py, math.py atau json.py.
#     `import random` akan memuat file-MU, bukan modul Python, lalu muncul
#     error aneh seperti: AttributeError: module 'random' has no attribute 'seed'
# sqrt(25)  with only `import math`      -> NameError: write math.sqrt(25)
# quiz_order = random.shuffle(team)      -> quiz_order is None: shuffle() changes the list itself
#                                           quiz_order berisi None: shuffle() mengubah list itu sendiri


# ---------------------------------------------------------------------------
# 8. datetime: working with dates
# EN: from datetime import date   gives you the `date` class.
#       date(2026, 12, 21)    -> one day: (year, month, day)
#       date.today()          -> today's date on your computer
#       later - earlier       -> the difference; .days gives it as a number of days
#       < > ==                -> compare dates (earlier < later)
#       .strftime("...")      -> the date as text, in the format you choose:
#           %d day 01-31    %m month 01-12    %Y year 2026
#           %A weekday name    %B month name    (English names)
# ID: from datetime import date   memberi class `date`.
#       date(2026, 12, 21)    -> satu hari: (tahun, bulan, tanggal)
#       date.today()          -> tanggal hari ini di komputermu
#       nanti - sebelumnya    -> selisihnya; .days memberikannya sebagai jumlah hari
#       < > ==                -> membandingkan tanggal (lebih awal < lebih akhir)
#       .strftime("...")      -> tanggal sebagai teks, dengan format pilihanmu:
#           %d tanggal 01-31    %m bulan 01-12    %Y tahun 2026
#           %A nama hari    %B nama bulan    (dalam bahasa Inggris)
# ---------------------------------------------------------------------------
from datetime import date

exam_day = date(2026, 12, 21)
semester_start = date(2026, 9, 1)
print(exam_day)                         # 2026-12-21
print(exam_day.year, exam_day.month, exam_day.day)  # 2026 12 21
print((exam_day - semester_start).days) # 111
print(exam_day > semester_start)        # True
print(exam_day.strftime("%d/%m/%Y"))    # 21/12/2026
print(exam_day.strftime("%A, %d %B %Y"))    # Monday, 21 December 2026

today = date.today()
print(today)                            # today's date, e.g. 2026-12-16 (changes every day / berubah setiap hari)
print(f"{(exam_day - today).days} days until the exam")
#                                       (depends on today; negative after the exam / tergantung hari ini;
#                                       negatif setelah ujian)

due_text = "2026-12-25"                 # dates often arrive as text / tanggal sering datang sebagai teks
year, month, day = [int(part) for part in due_text.split("-")]
due_day = date(year, month, day)
print(due_day.strftime("%d/%m/%Y"))     # 25/12/2026
print((due_day - exam_day).days)        # 4

# date(2026, 09, 01)        -> SyntaxError: a number can't start with 0. Write date(2026, 9, 1)
#                              angka tidak boleh diawali 0. Tulis date(2026, 9, 1)
# date(2026, 2, 30)         -> ValueError: day is out of range for month
# print(exam_day - semester_start)
#                           -> 111 days, 0:00:00 (a "timedelta", not a number). Add .days
#                              (sebuah "timedelta", bukan angka). Tambahkan .days


# ---------------------------------------------------------------------------
# 9. json: saving data as text
# EN: JSON is a text format for data. It looks almost like Python dicts and
#     lists, and nearly every program and website can read it. Datasets,
#     settings files and web APIs (AI APIs too) often use JSON.
#       json.dumps(data)        -> Python data -> JSON TEXT (a str)
#       json.loads(text)        -> JSON text   -> Python data
#       json.dump(data, file)   -> write Python data into an open file
#       json.load(file)         -> read a JSON file into Python data
#     (the "s" in dumps / loads means "string")
#     indent=2 makes the text easy to read: one item per line.
#     Differences: JSON writes true / false / null (Python: True / False /
#     None), uses only double quotes, and dict keys are ALWAYS text.
# ID: JSON adalah format teks untuk data. Bentuknya hampir sama dengan dict
#     dan list Python, dan hampir semua program dan website bisa membacanya.
#     Dataset, file pengaturan, dan web API (termasuk API AI) sering memakai JSON.
#       json.dumps(data)        -> data Python -> TEKS JSON (str)
#       json.loads(teks)        -> teks JSON   -> data Python
#       json.dump(data, file)   -> menulis data Python ke file yang terbuka
#       json.load(file)         -> membaca file JSON menjadi data Python
#     (huruf "s" di dumps / loads artinya "string")
#     indent=2 membuat teksnya mudah dibaca: satu item per baris.
#     Perbedaannya: JSON menulis true / false / null (Python: True / False /
#     None), hanya memakai tanda kutip ganda, dan key dict SELALU berupa teks.
# ---------------------------------------------------------------------------
import json
from pathlib import Path

HERE = Path(__file__).parent            # the folder this .py file is in (Topic 09)

profile = {"name": "Excell", "campus": "UNAIR", "semester": 1,
           "courses": ["Algorithms", "English"], "active": True, "gpa": None}
profile_text = json.dumps(profile)
print(profile_text)
# {"name": "Excell", "campus": "UNAIR", "semester": 1, "courses": ["Algorithms", "English"], "active": true,
# "gpa": null}
print(type(profile_text))               # <class 'str'>
print(json.dumps({"name": "Ani", "semester": 2}, indent=2))
# {
#   "name": "Ani",
#   "semester": 2
# }

profile_back = json.loads(profile_text)
print(profile_back["courses"][0], profile_back["active"])  # Algorithms True
print(json.loads(json.dumps({1: "first"})))                 # {'1': 'first'}  (the key became text / key-nya jadi teks)

with open(HERE / "courses.json") as file:
    data = json.load(file)

print(type(data))                       # <class 'dict'>
print(data["student"], data["semester"])    # Excell 1
print(len(data["courses"]))             # 5
print(data["courses"][0])               # {'name': 'Algorithms', 'credits': 3, 'score': 88}
print(sum([course["credits"] for course in data["courses"]]))   # 13
top_course = max(data["courses"], key=lambda course: course["score"])
print(top_course["name"])               # English

course_scores = [course["score"] for course in data["courses"]]
summary = {
    "student": data["student"],
    "average": round(sum(course_scores) / len(course_scores), 2),
    "passed": [course["name"] for course in data["courses"] if course["score"] >= 65],
}
demo_file = HERE / "output_demo.json"
with open(demo_file, "w") as file:
    json.dump(summary, file, indent=2)
print(f"Saved {demo_file.name}")        # Saved output_demo.json

with open(demo_file) as file:
    print(file.read())
# {
#   "student": "Excell",
#   "average": 80.0,
#   "passed": [
#     "Algorithms",
#     "Discrete Mathematics",
#     "English",
#     "Pancasila"
#   ]
# }

# json.dump(summary)        -> TypeError: dump() missing 1 required positional argument: 'fp'
#                              dump() needs the file too. json.dumps(summary) gives text instead.
#                              dump() juga butuh file-nya. json.dumps(summary) memberi teks.
# file.write(summary)       -> TypeError: write() argument must be str, not dict. Use json.dump()
# json.loads("{'name': 'Ani'}")
#                           -> JSONDecodeError: JSON needs "double quotes", not 'single quotes'
#                              JSON butuh "kutip ganda", bukan 'kutip tunggal'


# ---------------------------------------------------------------------------
# 10. Your own module, __name__, pip and venv
# EN: Every .py file is a module. campus_tools.py is in the same folder, so
#     you can import it just like math or json (write the name without .py).
#     Python first looks in the folder of the script you RUN, so this works
#     no matter which folder your terminal is in.
#     After the first import, Python creates a __pycache__ folder with a
#     ready-to-run copy of campus_tools (it starts faster next time). You can
#     delete it any time; .gitignore already makes Git skip it.
#     `import campus_tools` keeps the names apart: campus_tools.is_passing is
#     not the same function as our own is_passing from Section 6.
#
#     __name__ is a special variable: it is "__main__" in the file you RUN,
#     and the module's name ("campus_tools") in a file that is IMPORTED.
#     So code under  if __name__ == "__main__":  only runs when you start
#     that file directly. That's why the import below prints nothing, but
#     `python campus_tools.py` shows a demo.
# ID: Setiap file .py adalah modul. campus_tools.py ada di folder yang sama,
#     jadi bisa di-import seperti math atau json (tulis namanya tanpa .py).
#     Python mencari dulu di folder script yang kamu JALANKAN, jadi ini tetap
#     jalan dari folder mana pun terminal-mu berada.
#     Setelah import pertama, Python membuat folder __pycache__ berisi salinan
#     campus_tools yang siap jalan (supaya lain kali lebih cepat). Folder itu
#     boleh dihapus kapan saja; .gitignore sudah membuat Git mengabaikannya.
#     `import campus_tools` memisahkan nama-namanya: campus_tools.is_passing
#     bukan fungsi yang sama dengan is_passing buatan kita di Bagian 6.
#
#     __name__ adalah variabel khusus: isinya "__main__" di file yang kamu
#     JALANKAN, dan nama modulnya ("campus_tools") di file yang DI-IMPORT.
#     Jadi kode di bawah  if __name__ == "__main__":  hanya jalan kalau file
#     itu dijalankan langsung. Karena itu import di bawah tidak mencetak apa
#     pun, sedangkan `python campus_tools.py` menampilkan demo.
# ---------------------------------------------------------------------------
from campus_tools import score_to_grade, grade_points
import campus_tools

print(score_to_grade(88), grade_points("AB"))           # A 3.5
print(campus_tools.CAMPUS, campus_tools.PASSING_SCORE)  # UNAIR 65
print(campus_tools.is_passing(62), is_passing(62, 60))  # False True  (theirs vs ours / milik modul vs milik kita)

grades = {course["name"]: score_to_grade(course["score"]) for course in data["courses"]}
print(grades)
# {'Algorithms': 'A', 'Discrete Mathematics': 'B', 'English': 'A', 'Pancasila': 'AB', 'Calculus': 'D'}
points = sum([grade_points(score_to_grade(course["score"])) * course["credits"] for course in data["courses"]])
credits_taken = sum([course["credits"] for course in data["courses"]])
print(f"GPA: {points / credits_taken:.2f}")             # GPA: 3.00

print(__name__)                         # __main__
print(campus_tools.__name__)            # campus_tools

# from campus_tools import score_to_grade   (with campus_tools.py in ANOTHER folder)
#                           -> ModuleNotFoundError: No module named 'campus_tools'
#                              Keep your module next to the script that imports it.
#                              Simpan modulmu di samping script yang meng-import-nya.
# import campus_tools.py    -> ModuleNotFoundError: write the name WITHOUT .py
#                              tulis namanya TANPA .py

# EN: pip and virtual environments (only read this, nothing is installed here).
#     pip downloads and installs EXTRA packages that are not in the standard
#     library (numpy, pandas, scikit-learn, ...). A virtual environment
#     (venv) is a private folder of packages for ONE project, so two projects
#     never fight over package versions. Type these in the TERMINAL, not in
#     a .py file:
# ID: pip dan virtual environment (cukup dibaca, tidak ada yang diinstal di sini).
#     pip mengunduh dan menginstal paket TAMBAHAN yang tidak ada di standard
#     library (numpy, pandas, scikit-learn, ...). Virtual environment (venv)
#     adalah folder paket pribadi untuk SATU proyek, supaya dua proyek tidak
#     berebut versi paket. Ketik perintah ini di TERMINAL, bukan di file .py:
#
#   python -m venv .venv                        create a venv in the folder .venv / membuat venv di folder .venv
#   .venv\Scripts\activate                      turn it on (Windows) / menyalakannya (Windows)
#   source .venv/bin/activate                   turn it on (Mac / Linux) / menyalakannya (Mac / Linux)
#   python -m pip install numpy                 install a package / menginstal paket
#   python -m pip list                          show installed packages / menampilkan paket yang terinstal
#   python -m pip freeze > requirements.txt     save the package list / menyimpan daftar paket
#   python -m pip install -r requirements.txt   install everything from that list / menginstal semua dari daftar itu
#   deactivate                                  turn the venv off / mematikan venv
#
# EN: `python -m pip` makes sure pip installs into the SAME Python that runs your code.
# ID: `python -m pip` memastikan pip menginstal ke Python yang SAMA dengan yang menjalankan kodemu.
# pip install numpy   typed inside a .py file or after >>>
#                           -> SyntaxError: pip is a TERMINAL command, not Python code
#                              pip adalah perintah TERMINAL, bukan kode Python
#
# Python vs Java:
#   Python                                    Java
#   [s * 2 for s in scores]                   scores.stream().map(s -> s * 2).toList()
#   lambda s: s["score"]                      s -> s.getScore()
#   def total(*credits):                      static int total(int... credits)
#   def average(scores: list[float]) -> float static double average(List<Double> scores)
#       (hints are optional, not checked)         (types are required and checked)
#   from math import sqrt                     import java.util.Scanner;
#   if __name__ == "__main__":                public static void main(String[] args)
# ---------------------------------------------------------------------------
