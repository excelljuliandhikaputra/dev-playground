"""
Topic 91 - Your Own Spreadsheet
Topik 91 - Spreadsheet Buatan Sendiri
========================================
EN: Topics covered in this lesson file. Read it before sheet_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum sheet_exercises_unsolved.py.

    1. A sheet is a dictionary            | Lembar kerja adalah dictionary
    2. Counting with letters              | Menghitung dengan huruf
    3. What did you type?                 | Apa yang kamu ketik?
    4. Ranges                             | Range
    5. Cutting a formula into pieces      | Memotong rumus menjadi bagian
    6. The $ sign                         | Tanda $
    7. Functions and rounding             | Function dan pembulatan
    8. What does a formula need?          | Apa yang dibutuhkan sebuah rumus?
    9. Strong and weak signs              | Tanda kuat dan lemah
   10. Errors travel                      | Error ikut berpindah
   11. The right order                    | Urutan yang benar
   12. Common mistakes                    | Kesalahan umum

Run this file:  python sheet_basics.py
EN: You need Topics 01 to 12, and Topic 39 (regular expressions). Topic 50 helps for Exercise 9. Nothing has
    to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 39 (regular expression). Topik 50 membantu untuk Soal 9. Tidak
    ada yang perlu diinstal.
"""

import re
from decimal import ROUND_HALF_UP, Decimal


# ---------------------------------------------------------------------------
# 1. A sheet is a dictionary
# EN: Excel looks like a table, but most cells are empty. So a dictionary is enough: the name of the cell is
#     the key, and the value is what somebody typed. A formula is typed text too; the number that you see is
#     calculated from it. Change one cell, and everything that needs it changes: that's the whole idea, and it
#     is why many people use a spreadsheet without noticing that they are programming.
# ID: Excel terlihat seperti tabel, tapi sebagian besar selnya kosong. Jadi sebuah dictionary sudah cukup:
#     nama selnya adalah key, dan nilainya adalah apa yang diketik seseorang. Rumus juga teks yang diketik;
#     angka yang kamu lihat dihitung darinya. Ubah satu sel, dan semua yang membutuhkannya berubah: itulah
#     seluruh idenya, dan karena itu banyak orang memakai spreadsheet tanpa sadar bahwa mereka sedang
#     memprogram.
# ---------------------------------------------------------------------------
sheet = {"A1": "5000", "A2": "3", "A3": "=A1*A2"}
print(sheet["A3"], sheet.get("Z99"))                    # =A1*A2 None


# ---------------------------------------------------------------------------
# 2. Counting with letters
# EN: Columns are numbers with 26 digits, A to Z, but there is no zero: after Z comes AA. So subtract 1 before
#     you divide. chr(65) is "A" and ord("A") is 65. The other way round is like reading a number: everything
#     so far times 26, plus the next letter.
# ID: Kolom adalah angka dengan 26 digit, A sampai Z, tapi tidak ada nol: setelah Z datang AA. Jadi kurangi 1
#     sebelum membagi. chr(65) adalah "A" dan ord("A") adalah 65. Arah sebaliknya seperti membaca angka: semua
#     yang sudah dibaca dikali 26, ditambah huruf berikutnya.
# ---------------------------------------------------------------------------
print(divmod(28 - 1, 26), chr(65 + 1), divmod(1 - 1, 26), chr(65 + 0))  # (1, 1) B (0, 0) A
print((ord("B") - 64) * 26 + (ord("C") - 64))       # BC


# ---------------------------------------------------------------------------
# 3. What did you type?
# EN: A spreadsheet guesses what you mean: 5% becomes 0.05, 007 becomes 7 (bad for phone numbers), and 1-2
#     even becomes a date. An apostrophe at the beginning switches the guessing off. In your program, a
#     regular expression says exactly what a number is, because float() accepts some surprising texts.
#     re.fullmatch wants the whole text to fit.
# ID: Spreadsheet menebak maksudmu: 5% menjadi 0.05, 007 menjadi 7 (buruk untuk nomor telepon), dan 1-2 bahkan
#     menjadi tanggal. Apostrof di awal mematikan tebakan itu. Di programmu, sebuah regular expression
#     mengatakan dengan tepat apa itu angka, karena float() menerima beberapa teks yang mengejutkan.
#     re.fullmatch meminta seluruh teksnya cocok.
# ---------------------------------------------------------------------------
print(float("nan"), float("1_000"), float(" 7 "))       # nan 1000.0 7.0
found = re.fullmatch(r"([0-9]+\.?[0-9]*)(%?)", "12.5%")
print(found.groups(), re.fullmatch(r"[0-9]+", "3 apples"))  # ('12.5', '%') None


# ---------------------------------------------------------------------------
# 4. Ranges
# EN: B3:A1 and A1:B3 are the same rectangle. So don't trust the order: take the smallest and the largest row,
#     and the smallest and the largest column.
# ID: B3:A1 dan A1:B3 adalah persegi panjang yang sama. Jadi jangan percaya urutannya: ambil baris terkecil
#     dan terbesar, dan kolom terkecil dan terbesar.
# ---------------------------------------------------------------------------
rows = [3, 1]
print([row for row in range(min(rows), max(rows) + 1)], "B3".split(":"), "B3:A1".split(":"))  # [1, 2, 3] ['B3'] ['B3', 'A1']


# ---------------------------------------------------------------------------
# 5. Cutting a formula into pieces
# EN: One pattern with several possibilities, separated by |. Python tries them from left to right, so the
#     order matters: first texts in quotes, then functions, then ranges, then single cells. (?=\() means "a
#     bracket must follow, but don't take it". finditer goes from match to match, and groups() tells you which
#     possibility it was: all others are None.
# ID: Satu pola dengan beberapa kemungkinan, dipisahkan |. Python mencobanya dari kiri ke kanan, jadi
#     urutannya penting: pertama teks dalam tanda kutip, lalu function, lalu range, lalu satu sel. (?=\()
#     berarti "setelahnya harus ada kurung, tapi jangan diambil". finditer berjalan dari kecocokan ke
#     kecocokan, dan groups() memberi tahu kemungkinan mana yang cocok: yang lainnya None.
# ---------------------------------------------------------------------------
for found in re.finditer(r'"([^"]*)"|([A-Z]+)(?=\()|([A-Z]+[0-9]+)|([^ ])', 'SUM(A1) & "A1"'):
    print(found.groups(), end=" ")
print()


# ---------------------------------------------------------------------------
# 6. The $ sign
# EN: When you copy =A1*B1 one row down, it becomes =A2*B2. That's what you want for a list of prices, but not
#     for the one cell with the tax. $ nails something down: $B$1 stays completely, B$1 keeps the row, $B1
#     keeps the column. In code: re.sub can call a function for every match, and that function returns the new
#     text.
# ID: Saat kamu menyalin =A1*B1 satu baris ke bawah, ia menjadi =A2*B2. Itu yang kamu inginkan untuk daftar
#     harga, tapi tidak untuk satu sel berisi pajak. $ memaku sesuatu: $B$1 tetap seluruhnya, B$1
#     mempertahankan baris, $B1 mempertahankan kolom. Di dalam kode: re.sub bisa memanggil sebuah function
#     untuk setiap kecocokan, dan function itu mengembalikan teks barunya.
# ---------------------------------------------------------------------------
def louder(found):
    return found[1] + str(int(found[2]) + 1)


print(re.sub(r"([a-z]+)([0-9]+)", louder, "tea1 and rice9"))  # tea2 and rice10


# ---------------------------------------------------------------------------
# 7. Functions and rounding
# EN: SUM skips texts, so a price typed as "5000 rupiah" is silently missing from the total. Check with COUNT.
#     Rounding: Python's round takes the even neighbour for a half, spreadsheets go away from zero.
#     Decimal(str(x)) works with the digits that you see, and quantize rounds to a step: Decimal(1).scaleb(-2)
#     is 0.01. In Python, True is also an int, so ask for bool separately.
# ID: SUM melewati teks, jadi harga yang diketik "5000 rupiah" diam-diam hilang dari total. Periksa dengan
#     COUNT. Pembulatan: round milik Python memilih tetangga genap untuk setengah, spreadsheet menjauhi nol.
#     Decimal(str(x)) bekerja dengan digit yang kamu lihat, dan quantize membulatkan ke sebuah langkah:
#     Decimal(1).scaleb(-2) adalah 0.01. Di Python, True juga sebuah int, jadi tanyakan bool secara terpisah.
# ---------------------------------------------------------------------------
print(round(2.5), round(2.675, 2), Decimal("2.675").quantize(Decimal(1).scaleb(-2), ROUND_HALF_UP))  # 2 2.67 2.68
print(float(Decimal("1250").quantize(Decimal(1).scaleb(2), ROUND_HALF_UP)), isinstance(True, int))  # 1300.0 True


# ---------------------------------------------------------------------------
# 8. What does a formula need?
# EN: The names of the cells in a formula are arrows: "to calculate me, you first need these". With all arrows
#     you have a graph, like the one of functions in Topic 90 or the tasks in Topic 58. update adds many
#     things to a set at once.
# ID: Nama sel di dalam rumus adalah panah: "untuk menghitungku, kamu butuh ini dulu". Dengan semua panah kamu
#     punya sebuah graph, seperti graph function di Topik 90 atau tugas di Topik 58. update menambahkan banyak
#     hal ke set sekaligus.
# ---------------------------------------------------------------------------
wanted = {"A1"}
wanted.update(["B1", "B2", "A1"])
print(sorted(wanted), sorted(["A2", "A10"]))            # ['A1', 'B1', 'B2'] ['A10', 'A2']


# ---------------------------------------------------------------------------
# 9. Strong and weak signs
# EN: 1+2*3: the * is stronger. A simple way to calculate this: one function for each strength. The function
#     for + asks the function for * for its values, that one asks the function for ^, and the last one takes a
#     number, a cell, or a bracket. In a bracket, everything begins again with the weakest. A position tells
#     all of them where they are in the list of pieces; nonlocal lets an inner function change a variable of
#     the outer one.
# ID: 1+2*3: tanda * lebih kuat. Cara sederhana untuk menghitungnya: satu function untuk setiap kekuatan.
#     Function untuk + meminta nilainya dari function untuk *, function itu meminta dari function untuk ^, dan
#     yang terakhir mengambil angka, sel, atau kurung. Di dalam kurung, semuanya dimulai lagi dari yang
#     terlemah. Sebuah posisi memberi tahu semuanya sudah sampai mana di list potongannya; nonlocal
#     mengizinkan function dalam mengubah variabel milik function luarnya.
# ---------------------------------------------------------------------------
def add_and_multiply(pieces):
    place = 0

    def product():
        nonlocal place
        value = pieces[place]
        place += 1
        while place < len(pieces) and pieces[place] == "*":
            value *= pieces[place + 1]
            place += 2
        return value

    total = product()
    while place < len(pieces):          # only "+" is left / hanya tersisa "+"
        place += 1
        total += product()
    return total


print(add_and_multiply([1, "+", 2, "*", 3, "+", 4]))    # 11


# ---------------------------------------------------------------------------
# 10. Errors travel
# EN: If a cell can't be calculated, it gets an error as its value, and every formula that uses it gets the
#     same error. So when you see many #DIV/0! in a sheet, look for the first one. IF looks only at the part
#     that it needs, so IF(A3=0,"-",10/A3) is safe. Numbers become texts with format(x, ".15g"): 15 digits
#     hide the small mistakes of the computer.
# ID: Kalau sebuah sel tidak bisa dihitung, ia mendapat error sebagai nilainya, dan setiap rumus yang
#     memakainya mendapat error yang sama. Jadi saat kamu melihat banyak #DIV/0! di sebuah lembar, cari yang
#     pertama. IF hanya melihat bagian yang dibutuhkannya, jadi IF(A3=0,"-",10/A3) aman. Angka menjadi teks
#     dengan format(x, ".15g"): 15 digit menyembunyikan kesalahan kecil milik komputer.
# ---------------------------------------------------------------------------
print(0.1 + 0.2, format(0.1 + 0.2, ".15g"), format(5.0, ".15g"), str(True).upper())  # 0.30000000000000004 0.3 5 TRUE


# ---------------------------------------------------------------------------
# 11. The right order
# EN: Count for every cell how many others it still waits for. Those with 0 are ready: calculate one, and
#     everybody who waited for it waits for one less. This never needs a function that calls itself, so long
#     chains are no problem. At the end, some cells may still be waiting: they wait for each other in a
#     circle.
# ID: Hitung untuk setiap sel, masih menunggu berapa sel lain. Yang 0 sudah siap: hitung satu, dan semua yang
#     menunggunya menunggu satu lebih sedikit. Ini tidak pernah butuh function yang memanggil dirinya sendiri,
#     jadi rantai panjang bukan masalah. Di akhir, mungkin masih ada sel yang menunggu: mereka saling menunggu
#     dalam lingkaran.
# ---------------------------------------------------------------------------
waiting = {"tea": 0, "water": 0, "cup of tea": 2, "egg": 1, "hen": 1}
needed_by = {"tea": ["cup of tea"], "water": ["cup of tea"], "egg": ["hen"], "hen": ["egg"]}
ready, done = [name for name in waiting if waiting[name] == 0], []
while ready:
    name = ready.pop()
    done.append(name)
    for other in needed_by.get(name, []):
        waiting[other] -= 1
        if waiting[other] == 0:
            ready.append(other)
print(done, [name for name in waiting if name not in done])  # ['water', 'tea', 'cup of tea'] ['egg', 'hen']


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Typing a phone number or student number as a number: the zero at the beginning disappears.
#     - Forgetting the $ before copying a formula down.
#     - Writing a number inside a formula (=B2*0.11) instead of in its own cell with a name next to it.
#     - Believing a total without looking whether all cells are numbers.
#     - In Excel with Indonesian settings, you type 2,5 instead of 2.5 and ; between arguments: =ROUND(A1;2).
#       The exercises use the English way.
# ID: - Mengetik nomor telepon atau NIM sebagai angka: nol di depannya hilang.
#     - Lupa $ sebelum menyalin rumus ke bawah.
#     - Menulis angka di dalam rumus (=B2*0.11), bukan di selnya sendiri dengan nama di sebelahnya.
#     - Percaya pada total tanpa melihat apakah semua selnya angka.
#     - Di Excel dengan pengaturan Indonesia, kamu mengetik 2,5 bukan 2.5 dan ; di antara argumen:
#       =ROUND(A1;2). Soal-soalnya memakai cara Inggris.
# ---------------------------------------------------------------------------
