"""
Topic 36 - Debugging: Finding Mistakes Step by Step
Topik 36 - Debugging: Mencari Kesalahan Langkah demi Langkah
============================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Read an error from the bottom        | Baca error dari bawah
    2. What the common errors tell you      | Arti error yang umum
    3. No error, but a wrong answer         | Tidak ada error, tapi jawabannya salah
    4. The smallest input that goes wrong   | Input terkecil yang salah
    5. Look inside: print(f"{x=}")          | Melihat ke dalam: print(f"{x=}")
    6. Cut the search in half               | Membagi dua pencarian
    7. The five classic beginner bugs       | Lima bug klasik pemula
    8. assert: say what must be true        | assert: menulis apa yang harus benar
    9. The VS Code debugger                 | Debugger di VS Code
   10. A plan for every bug                 | Rencana untuk setiap bug

Run this file:  python debugging_basics.py
EN: You need Topics 01-11. Section 6 also uses comprehensions (Topic 12).
ID: Kamu butuh Topik 01-11. Bagian 6 juga memakai comprehension (Topik 12).
"""

# ---------------------------------------------------------------------------
# 1. Read an error from the bottom
# EN: This program crashes. The error text is long, but you need only two parts of it.
# ID: Program ini crash. Teks error-nya panjang, tapi kamu hanya butuh dua bagian.
#
#     4       result = result + price
#     9       print(name, "pays", total(prices))
#    13   show_bill("Budi", [8000, "3000"])
#
#     Traceback (most recent call last):
#       File "shop.py", line 13, in <module>
#         show_bill("Budi", [8000, "3000"])
#       File "shop.py", line 9, in show_bill
#         print(name, "pays", total(prices))
#       File "shop.py", line 4, in total
#         result = result + price
#     TypeError: unsupported operand type(s) for +: 'int' and 'str'
#
# EN: 1. The LAST line says WHAT happened: a number + a text.
#     2. The last "File ..., line 4" says WHERE it happened.
#     3. Above it you see who called it: line 9, and before that line 13. The mistake can be there: line 4 is
#        fine, but line 13 sends the text "3000". An error shows where Python stopped, not always the cause.
# ID: 1. Baris TERAKHIR mengatakan APA yang terjadi: angka + teks.
#     2. "File ..., line 4" yang terakhir mengatakan DI MANA terjadinya.
#     3. Di atasnya terlihat siapa yang memanggil: baris 9, dan sebelumnya baris 13. Kesalahannya bisa ada di
#        sana: baris 4 baik-baik saja, tapi baris 13 mengirim teks "3000". Error menunjukkan tempat Python
#        berhenti, belum tentu penyebabnya.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. What the common errors tell you
# EN: The name of the error already tells you where to look.
# ID: Nama error-nya sudah memberi tahu kamu harus mencari di mana.
#
#     SyntaxError         Python can't read the line. Look at this line AND the one above: ( [ " or :
#                         Python tidak bisa membaca barisnya. Lihat baris ini DAN baris di atasnya: ( [ " atau :
#     IndentationError    wrong number of spaces / jumlah spasi salah
#     NameError           a typo, or the variable doesn't exist yet / salah ketik, atau variabelnya belum ada
#     TypeError           the wrong kind of value: text + number, or None / jenis nilai yang salah
#     ValueError          the right type, but an impossible value: int("abc") / tipenya benar, nilainya mustahil
#     IndexError          the list is shorter than you think / list-nya lebih pendek dari dugaanmu
#     KeyError            this key isn't in the dict / key ini tidak ada di dict
#     AttributeError      this object doesn't have that method. Often the value is None.
#                         objek ini tidak punya method itu. Sering kali nilainya None.
#     ZeroDivisionError   often an empty list: sum(x) / len(x) / sering kali list kosong
#     FileNotFoundError   wrong name, or the terminal is in another folder / nama salah, atau terminal di folder lain
# ---------------------------------------------------------------------------
for action in ("int('7.5')", "[1, 2][2]", "{'ani': 1}['budi']", "'total: ' + 5", "None.append(3)"):
    try:
        eval(action)                    # runs a piece of text as code, only for this demo / hanya untuk demo ini
    except Exception as error:
        print(f"{action:<20} {type(error).__name__}: {error}")
        # int('7.5')           ValueError: invalid literal for int() with base 10: '7.5'
        # [1, 2][2]            IndexError: list index out of range
        # {'ani': 1}['budi']   KeyError: 'budi'
        # 'total: ' + 5        TypeError: can only concatenate str (not "int") to str
        # None.append(3)       AttributeError: 'NoneType' object has no attribute 'append'


# ---------------------------------------------------------------------------
# 3. No error, but a wrong answer
# EN: The harder kind. Python does exactly what you wrote, and that isn't what you meant. So first write down what
#     you EXPECT for one small input, by hand, and only then compare.
# ID: Jenis yang lebih sulit. Python melakukan persis apa yang kamu tulis, dan itu bukan yang kamu maksud. Jadi
#     tulis dulu apa yang kamu HARAPKAN untuk satu input kecil, hitung dengan tangan, baru bandingkan.
# ---------------------------------------------------------------------------
def longest_streak(days):
    """How many "yes" in a row at most? / Berapa "yes" berturut-turut paling banyak?"""
    best = streak = 0
    for day in days:
        if day == "yes":
            streak += 1
        else:
            best = max(best, streak)
            streak = 0
    return best


print(longest_streak(["yes", "yes", "no", "yes"]))      # 2
print(longest_streak(["yes", "no", "yes", "yes", "yes"]))  # 1
# EN: Expected 2 and 3. The second one is wrong. / ID: Harapannya 2 dan 3. Yang kedua salah.


# ---------------------------------------------------------------------------
# 4. The smallest input that goes wrong
# EN: Take things away until the mistake disappears, then go one step back. A bug in a list of 1 is much easier to
#     find than a bug in a list of 500. Always try: an empty list, one element, and the special element at the
#     beginning or at the end.
# ID: Buang sedikit demi sedikit sampai kesalahannya hilang, lalu mundur satu langkah. Bug di list berisi 1 jauh lebih
#     mudah ditemukan daripada bug di list berisi 500. Selalu coba: list kosong, satu elemen, dan elemen yang istimewa
#     di awal atau di akhir.
# ---------------------------------------------------------------------------
for days in (["yes", "yes", "yes"], ["yes"], ["yes", "no"]):
    print(days, "->", longest_streak(days))
    # ['yes', 'yes', 'yes'] -> 0
    # ['yes'] -> 0
    # ['yes', 'no'] -> 1
# EN: ["yes"] gives 0, ["yes", "no"] gives 1. So it goes wrong when the streak runs until the END.
# ID: ["yes"] memberi 0, ["yes", "no"] memberi 1. Jadi salahnya terjadi kalau deretannya berlangsung sampai AKHIR.


# ---------------------------------------------------------------------------
# 5. Look inside: print(f"{x=}")
# EN: f"{x=}" prints the name AND the value. Put it inside the loop and compare every step with your own calculation.
#     Use repr or {x=} for text: it also shows quotes, spaces and \n.
# ID: f"{x=}" mencetak nama DAN nilainya. Taruh di dalam loop lalu bandingkan setiap langkah dengan hitunganmu.
#     {x=} juga menampilkan tanda kutip, spasi, dan \n pada teks.
# ---------------------------------------------------------------------------
best = streak = 0
for day in ["yes", "yes"]:
    if day == "yes":
        streak += 1
    print(f"{day=} {streak=} {best=}")
    # day='yes' streak=1 best=0
    # day='yes' streak=2 best=0
city = "Surabaya \n"
print(f"{city=}", city == "Surabaya")                   # city='Surabaya \n' False
# EN: streak goes up, best stays 0: after the loop nobody compares them. The fix is one line:
#         return max(best, streak)
# ID: streak naik, best tetap 0: setelah loop selesai tidak ada yang membandingkannya. Perbaikannya satu baris:
#         return max(best, streak)


# ---------------------------------------------------------------------------
# 6. Cut the search in half
# EN: A long program with a wrong result: check the value in the MIDDLE. Is it right? Then the bug is in the second
#     half. Wrong? Then it is in the first half. 1000 lines need only about 10 checks (like binary search).
# ID: Program panjang dengan hasil yang salah: periksa nilainya di TENGAH. Benar? Berarti bug-nya di paruh kedua.
#     Salah? Berarti di paruh pertama. 1000 baris hanya butuh sekitar 10 pemeriksaan (seperti binary search).
# ---------------------------------------------------------------------------
text = "ani:80;budi:;citra:90"
parts = text.split(";")
print(f"{parts=}")                                      # parts=['ani:80', 'budi:', 'citra:90']
filled = [part for part in parts if part.split(":")[1]]
print(f"{filled=}")                                     # filled=['ani:80', 'citra:90']
marks = [int(part.split(":")[1]) for part in filled]
print(f"{marks=}", sum(marks) / len(marks))             # marks=[80, 90] 85.0


# ---------------------------------------------------------------------------
# 7. The five classic beginner bugs
# EN: a) The start value stands INSIDE the loop, so it is reset every time.
#     b) `return` stands too far to the right and ends the function in the first round.
#     c) A maximum starts with 0, but all numbers are negative. Start with the first element.
#     d) You remove elements from a list while a loop walks through it. The loop then skips the neighbour.
#     e) Two names for one list (b = a), or a list as a default value: def f(x, marks=[]). Python creates that
#        list only ONCE, and all calls share it. The solution: marks=None, and create the list in the function.
# ID: a) Nilai awalnya ada DI DALAM loop, jadi di-reset setiap kali.
#     b) `return` terlalu menjorok ke kanan dan mengakhiri fungsi di putaran pertama.
#     c) Nilai maksimum dimulai dari 0, padahal semua angkanya negatif. Mulai dari elemen pertama.
#     d) Kamu menghapus elemen dari list yang sedang dilewati loop. Loop-nya lalu melompati tetangganya.
#     e) Dua nama untuk satu list (b = a), atau list sebagai nilai default: def f(x, marks=[]). Python membuat list
#        itu hanya SEKALI, dan semua pemanggilan memakainya bersama. Solusinya: marks=None, lalu buat di dalam fungsi.
# ---------------------------------------------------------------------------
numbers = [1, 1, 5]
for number in numbers:
    if number == 1:
        numbers.remove(number)
print("d)", numbers)                                    # d) [1, 5]


def add_mark(mark, marks=[]):
    marks.append(mark)
    return marks


add_mark(80)
print("e)", add_mark(90))                               # e) [80, 90]
row = [0, 0]
table = [row] * 2                       # two times the SAME row / dua kali baris yang SAMA
table[0][1] = 7
print("e)", table)                                      # e) [[0, 7], [0, 7]]


# ---------------------------------------------------------------------------
# 8. assert: say what must be true
# EN: assert condition, "message" does nothing if the condition is true, and stops with an AssertionError if
#     not. Write one for every bug you fix: then it can't come back without you noticing. (More about this in
#     Topic 23.)
# ID: assert kondisi, "pesan" tidak melakukan apa pun kalau kondisinya benar, dan berhenti dengan AssertionError kalau
#     salah. Tulis satu untuk setiap bug yang kamu perbaiki: maka bug itu tidak bisa kembali tanpa ketahuan. (Lebih
#     lengkap di Topik 23.)
# ---------------------------------------------------------------------------
assert longest_streak(["yes", "no"]) == 1, "one yes, then a no"
try:
    assert longest_streak(["yes"]) == 1, "a streak until the end"
except AssertionError as error:
    print("AssertionError:", error)                     # AssertionError: a streak until the end


# ---------------------------------------------------------------------------
# 9. The VS Code debugger
# EN: Print statements are enough for most bugs. For longer programs, let VS Code stop the program for you:
#     1. Click to the left of a line number: a red dot appears (a breakpoint).
#     2. Press F5 and choose "Python File". The program stops BEFORE that line.
#     3. On the left, under VARIABLES, you see all values.
#     4. F10 = run one line, F11 = go into the function, F5 = continue, Shift+F5 = stop.
# ID: Untuk kebanyakan bug, print sudah cukup. Untuk program yang lebih panjang, biarkan VS Code menghentikannya:
#     1. Klik di sebelah kiri nomor baris: muncul titik merah (breakpoint).
#     2. Tekan F5 lalu pilih "Python File". Programnya berhenti SEBELUM baris itu.
#     3. Di kiri, di bawah VARIABLES, semua nilainya terlihat.
#     4. F10 = jalankan satu baris, F11 = masuk ke fungsinya, F5 = lanjut, Shift+F5 = berhenti.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 10. A plan for every bug / Rencana untuk setiap bug
# EN: 1. Make it go wrong again, with the smallest possible input.
#     2. Write down: expected ..., got ...
#     3. Guess ONE cause, and check it with a print. Don't change the code yet.
#     4. Change ONE thing. Run again. Didn't it help? Undo it before you try the next idea.
#     5. Test the old examples too, and remove your prints.
#     Stuck for 15 minutes? Explain the code aloud, line by line. You often hear the mistake yourself.
# ID: 1. Buat kesalahannya terjadi lagi, dengan input sekecil mungkin.
#     2. Tulis: harapannya ..., hasilnya ...
#     3. Tebak SATU penyebab, lalu periksa dengan print. Jangan ubah kodenya dulu.
#     4. Ubah SATU hal. Jalankan lagi. Tidak membantu? Kembalikan dulu sebelum mencoba ide berikutnya.
#     5. Uji juga contoh-contoh lama, lalu hapus print-mu.
#     Buntu 15 menit? Jelaskan kodenya dengan suara keras, baris demi baris. Sering kali kamu mendengar
#     salahnya sendiri.
# ---------------------------------------------------------------------------
