"""
Topic 23 - Testing & Clean Code
Topik 23 - Testing & Kode yang Rapi
===================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. What is a test?                     | Apa itu test?
    2. Edge cases: where bugs live         | Kasus tepi: tempat bug bersembunyi
    3. Testing functions as values         | Fungsi sebagai nilai
    4. Testing that an error is raised     | Menguji bahwa error dilempar
    5. Comparing floats                    | Membandingkan angka desimal
    6. unittest: Python's test tool        | unittest: alat test bawaan Python
    7. Magic numbers -> constants          | Angka ajaib -> konstanta
    8. Labels are data too                 | Label juga data
    9. Guard clauses                       | Guard clause
   10. Refactoring safely                  | Merapikan kode dengan aman
   11. Common mistakes                     | Kesalahan umum

Run this file:  python testing_basics.py
EN: Only plain Python, nothing to install.
ID: Hanya Python biasa, tidak perlu instal apa pun.
"""

import math
import unittest


# ---------------------------------------------------------------------------
# 1. What is a test?
# EN: A test calls your code with an input whose answer you already know, and compares.
#     `assert condition` does nothing when the condition is True and stops the program with
#     an AssertionError when it is False. Every checker you have used is a pile of tests.
# ID: Test memanggil kodemu dengan input yang jawabannya sudah kamu ketahui, lalu
#     membandingkan. `assert kondisi` tidak melakukan apa-apa kalau True dan menghentikan
#     program dengan AssertionError kalau False. Semua checker yang kamu pakai adalah
#     kumpulan test.
# ---------------------------------------------------------------------------
def is_passing(score):
    return score >= 65


assert is_passing(80) == True
assert is_passing(40) == False
print("both tests passed")                              # both tests passed


# ---------------------------------------------------------------------------
# 2. Edge cases: where bugs live
# EN: 80 and 40 are easy. Bugs live at the EDGES. Ask yourself these questions every time:
#         numbers   the border itself, one below, one above, 0, negative, decimals
#         text      "", only spaces, double spaces, spaces around it, UPPER/lower case
#         lists     [], one item, all items equal, the answer is the first or last item
# ID: 80 dan 40 itu mudah. Bug tinggal di TEPI. Tanyakan ini setiap kali:
#         angka     batasnya sendiri, satu di bawah, satu di atas, 0, negatif, desimal
#         teks      "", hanya spasi, spasi ganda, spasi di pinggir, huruf BESAR/kecil
#         list      [], satu item, semua sama, jawabannya item pertama atau terakhir
# ---------------------------------------------------------------------------
def wrong_is_passing(score):
    return score > 65               # bug: > instead of >= / bug: > harusnya >=


for score in (80, 40, 65):
    print(score, is_passing(score), wrong_is_passing(score))
    # 80 True True
    # 40 False False
    # 65 True False
# EN: Only the border, 65, shows the bug. / ID: Hanya batasnya, 65, yang menunjukkan bug.


# ---------------------------------------------------------------------------
# 3. Testing functions as values
# EN: A function is a value: you can give it to another function WITHOUT ( ). So one test
#     can check several versions of the same function. *args unpacks a tuple (Topic 12).
# ID: Fungsi adalah nilai: kamu bisa memberikannya ke fungsi lain TANPA ( ). Jadi satu test
#     bisa memeriksa beberapa versi dari fungsi yang sama. *args membongkar tuple (Topik 12).
# ---------------------------------------------------------------------------
def border_is_right(func):
    return func(65) == True and func(64) == False


print(border_is_right(is_passing), border_is_right(wrong_is_passing))  # True False


def add(a, b):
    return a + b


numbers = (2, 3)
print(add(*numbers))                                    # 5


# ---------------------------------------------------------------------------
# 4. Testing that an error is raised
# EN: Sometimes the RIGHT behaviour is an error. Catch the expected type; any other result
#     means the test failed.
# ID: Kadang perilaku yang BENAR adalah error. Tangkap jenis yang diharapkan; hasil lain
#     berarti test gagal.
# ---------------------------------------------------------------------------
def read_age(text):
    age = int(text)
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return age


for text in ("20", "-3", "abc"):
    try:
        print(text, "->", read_age(text))               # 20 -> 20
    except ValueError as error:
        print(text, "-> ValueError:", error)
        # -3 -> ValueError: Age cannot be negative.
        # abc -> ValueError: invalid literal for int() with base 10: 'abc'


# ---------------------------------------------------------------------------
# 5. Comparing floats
# EN: Computers store decimals approximately. Never compare calculated floats with ==.
# ID: Komputer menyimpan desimal secara kira-kira. Jangan bandingkan hasil hitungan desimal
#     dengan ==.
# ---------------------------------------------------------------------------
print(0.1 + 0.2)                                        # 0.30000000000000004
print(0.1 + 0.2 == 0.3)                                 # False
print(math.isclose(0.1 + 0.2, 0.3))                     # True


# ---------------------------------------------------------------------------
# 6. unittest: Python's test tool
# EN: Real projects keep tests in classes. The class inherits from unittest.TestCase
#     (Topic 10), every method whose name starts with test_ is one test:
#         self.assertEqual(got, expected)         they must be equal
#         self.assertAlmostEqual(got, expected)   the same for floats
#         with self.assertRaises(ValueError):     the block must raise it
#     Normally you put `unittest.main()` at the bottom of a test file and run it. Here we
#     run the class by hand, so the lesson can continue.
# ID: Proyek sungguhan menyimpan test di dalam class. Class-nya mewarisi unittest.TestCase
#     (Topik 10), dan setiap method yang namanya diawali test_ adalah satu test (lihat di
#     atas). Biasanya kamu menulis `unittest.main()` di paling bawah file test lalu
#     menjalankannya. Di sini class-nya dijalankan manual supaya materi bisa berlanjut.
# ---------------------------------------------------------------------------
class TestReadAge(unittest.TestCase):
    def test_normal_age(self):
        self.assertEqual(read_age("20"), 20)

    def test_zero_is_allowed(self):
        self.assertEqual(read_age("0"), 0)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            read_age("-3")


result = unittest.TestResult()
unittest.defaultTestLoader.loadTestsFromTestCase(TestReadAge).run(result)
print(result.testsRun, "tests, failures:", len(result.failures), "errors:", len(result.errors))  # 3 tests, failures: 0 errors: 0
# EN: failure = a wrong answer, error = the code crashed.
# ID: failure = jawabannya salah, error = kodenya crash.


# ---------------------------------------------------------------------------
# 7. Magic numbers -> constants
# EN: What does 0.9 mean below? And if the discount changes, how many places must you edit?
#     Give the number a NAME, in CAPITALS, at the top of the file.
# ID: Apa arti 0.9 di bawah ini? Dan kalau diskonnya berubah, berapa tempat yang harus kamu
#     ubah? Beri angka itu NAMA, dengan HURUF BESAR, di bagian atas file.
# ---------------------------------------------------------------------------
def total_before(price, amount):
    if price * amount >= 50000:
        return price * amount * 0.9
    return price * amount


DISCOUNT_LIMIT = 50000
DISCOUNT = 0.10


def total_after(price, amount):
    total = price * amount
    if total >= DISCOUNT_LIMIT:
        total = total * (1 - DISCOUNT)
    return total


print(total_before(20000, 3), total_after(20000, 3))    # 54000.0 54000.0


# ---------------------------------------------------------------------------
# 8. Labels are data too
# EN: Hardcoding is not only about results. A text that MENTIONS a value must get it from the
#     variable too, otherwise the text lies as soon as the data changes.
# ID: Hardcode bukan hanya soal angka hasil. Teks yang MENYEBUT sebuah nilai juga harus
#     mengambilnya dari variabel. Kalau tidak, teksnya berbohong begitu datanya berubah.
# ---------------------------------------------------------------------------
students = ["Ani", "Budi", "Citra"]
fee = 25000
print(f"For 2 students: {len(students) * fee}")         # For 2 students: 75000
print(f"For {len(students)} students: {len(students) * fee}")  # For 3 students: 75000


# ---------------------------------------------------------------------------
# 9. Guard clauses
# EN: Handle the strange cases first and return. The normal case then needs no nesting.
# ID: Tangani kasus aneh lebih dulu lalu return. Kasus normal jadi tidak perlu bertingkat.
# ---------------------------------------------------------------------------
def first_word(text):
    words = text.split()            # split() without argument ignores ALL extra spaces
    if not words:
        return ""
    return words[0]


print([first_word("  hello  world "), first_word("   "), first_word("")])  # ['hello', '', '']
print("a  b".split(" "), "a  b".split())                # ['a', '', 'b'] ['a', 'b']
# EN: split(" ") makes an empty piece for a double space, split() doesn't.
# ID: split(" ") membuat potongan kosong untuk spasi ganda, split() tidak.


# ---------------------------------------------------------------------------
# 10. Refactoring safely
# EN: Refactoring = making code cleaner WITHOUT changing what it does. The recipe:
#         1. write tests (or save the old version)   2. change one small thing
#         3. run the tests                           4. repeat
# ID: Refactoring = merapikan kode TANPA mengubah hasilnya. Resepnya:
#         1. tulis test (atau simpan versi lama)     2. ubah satu hal kecil
#         3. jalankan test                           4. ulangi
# ---------------------------------------------------------------------------
same = all(math.isclose(total_before(price, amount), total_after(price, amount))
           for price in (0, 999, 25000, 50000) for amount in (0, 1, 2, 3))
print("old and new agree:", same)                       # old and new agree: True


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
#
# only testing easy inputs              -> the test passes and the bug stays.
#                                          test lolos, bug tetap ada.
# func() instead of func                -> you pass the RESULT, not the function.
#                                          yang diberikan HASILNYA, bukan fungsinya.
# except: without a type                -> hides every bug, also typos.
#                                          menyembunyikan semua bug, termasuk salah ketik.
# a test method without test_           -> unittest silently skips it.
#                                          unittest melewatkannya diam-diam.
# changing code and tests together      -> you no longer know which one is wrong.
#                                          kamu tidak tahu lagi mana yang salah.
# ---------------------------------------------------------------------------
