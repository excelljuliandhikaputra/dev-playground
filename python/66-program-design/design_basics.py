"""
Topic 66 - Program Design
Topik 66 - Desain Program
=========================
EN: Topics covered in this lesson file. Read it before design_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum design_exercises_unsolved.py.

    1. Programs change                    | Program selalu berubah
    2. A function is a value (strategy)   | Fungsi adalah nilai (strategy)
    3. A table instead of many ifs (state) | Tabel, bukan banyak if (state)
    4. One and many are the same (composite) | Satu dan banyak itu sama (composite)
    5. Ring a bell (observer)             | Membunyikan bel (observer)
    6. The list of commands (registry)    | Daftar perintah (registry)
    7. A step and its opposite (command)  | Langkah dan kebalikannya (command)
    8. Give me what I need (injection)    | Beri aku yang kubutuhkan (injection)
    9. A stand-in (proxy)                 | Pengganti (proxy)
   10. One layer around the other         | Satu lapisan mengelilingi yang lain
   11. Common mistakes                    | Kesalahan umum

Run this file:  python design_basics.py
EN: You need Topic 43 (classes, decorators). Topic 23 (testing) helps. It goes well with a course about
    software design or software engineering.
ID: Kamu butuh Topik 43 (class, decorator). Topik 23 (testing) membantu. Cocok sebagai teman kuliah Rekayasa
    Perangkat Lunak atau Pemrograman Berorientasi Objek.
"""

import inspect


# ---------------------------------------------------------------------------
# 1. Programs change
# EN: The first version of a program is quick to write. The hard part comes later: a new offer, a new command,
#     another mail service. In a good design you add something new, and the old code stays as it is. The
#     famous ways to do this have names, the design patterns. They are useful as words in a team, but use one
#     only when you have the problem that it solves.
# ID: Versi pertama sebuah program cepat ditulis. Bagian sulitnya datang belakangan: penawaran baru, perintah
#     baru, layanan e-mail lain. Dalam desain yang baik, kamu menambahkan sesuatu yang baru, dan kode lama
#     tetap seperti semula. Cara-cara terkenal untuk ini punya nama, yaitu design pattern. Nama itu berguna
#     sebagai kosakata di dalam tim, tapi pakai hanya kalau kamu punya masalah yang dipecahkannya.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. A function is a value (strategy)
# EN: A function without brackets isn't called, it is only a value. You can put it into a list or a dict and
#     call it later. So the part that changes comes from outside, and the code that uses it never needs a new
#     `if`.
# ID: Fungsi tanpa kurung tidak dipanggil, ia hanya sebuah nilai. Kamu bisa memasukkannya ke list atau dict
#     dan memanggilnya nanti. Jadi bagian yang berubah datang dari luar, dan kode yang memakainya tidak pernah
#     butuh `if` baru.
# ---------------------------------------------------------------------------
def shout(text):
    return text.upper() + "!"


styles = [shout, str.title, lambda text: text[::-1]]
print([style("good morning") for style in styles])      # ['GOOD MORNING!', 'Good Morning', 'gninrom doog']


# ---------------------------------------------------------------------------
# 3. A table instead of many ifs (state)
# EN: Many things are always in exactly one state: an order, a game, a door. What is possible depends on the
#     state. Write it as a table (a dict of dicts) and not as a tree of ifs. Then you can see at a glance what
#     is allowed, and everything else is forbidden.
# ID: Banyak hal selalu berada tepat di satu state: pesanan, permainan, pintu. Apa yang mungkin bergantung
#     pada state-nya. Tulis sebagai tabel (dict berisi dict), bukan sebagai pohon if. Maka kamu bisa melihat
#     sekilas apa yang diizinkan, dan yang lain semuanya dilarang.
# ---------------------------------------------------------------------------
door = {"open": {"close": "closed"}, "closed": {"open": "open", "lock": "locked"}, "locked": {"unlock": "closed"}}
print(door["closed"]["lock"], "| from locked / dari locked:", list(door["locked"]))  # locked | from locked / dari locked: ['unlock']
print(door.get("burned", {}))                                        # a state without an entry / state yang tidak ada di tabel


# ---------------------------------------------------------------------------
# 4. One and many are the same (composite)
# EN: A file has a size, and a folder has a size too: the sum of everything in it, also of other folders. If
#     both have the same method, nobody has to ask what it is. The folder calls the method of its parts, and
#     each part knows by itself what to do. (`return self` in a method makes it possible to write several
#     calls in a row.)
# ID: File punya ukuran, dan folder juga punya: jumlah dari semua isinya, termasuk folder lain. Kalau keduanya
#     punya method yang sama, tidak ada yang perlu bertanya apa jenisnya. Folder memanggil method
#     bagian-bagiannya, dan setiap bagian tahu sendiri apa yang harus dilakukan. (`return self` di sebuah
#     method memungkinkan beberapa panggilan ditulis berurutan.)
# ---------------------------------------------------------------------------
class File:
    def __init__(self, kilobytes):
        self.kilobytes = kilobytes

    def size(self):
        return self.kilobytes


class Folder:
    def __init__(self, *parts):
        self.parts = parts

    def size(self):
        return sum(part.size() for part in self.parts)


print(Folder(File(5), Folder(File(20), File(1)), Folder()).size())  # 26


# ---------------------------------------------------------------------------
# 5. Ring a bell (observer)
# EN: When a student gets a grade, a mail should go out, a chart should be updated, and tomorrow something
#     else. The part that saves the grade doesn't have to know all this. It keeps a list of functions and
#     calls each of them. Two traps: one broken listener must not stop the others, and a list must not change
#     while a loop goes over it. Loop over a copy: list(...).
# ID: Saat seorang mahasiswa mendapat nilai, e-mail harus dikirim, grafik harus diperbarui, dan besok ada yang
#     lain lagi. Bagian yang menyimpan nilai tidak perlu tahu semua ini. Ia menyimpan list berisi fungsi dan
#     memanggilnya satu per satu. Dua jebakan: satu pendengar yang rusak tidak boleh menghentikan yang lain,
#     dan list tidak boleh berubah saat sebuah loop melewatinya. Pakai salinannya: list(...).
# ---------------------------------------------------------------------------
names = ["Ani", "Budi", "Citra", "Dewi"]
for name in names:
    names.remove(name)
print("without a copy / tanpa salinan:", names)         # without a copy / tanpa salinan: ['Budi', 'Dewi']
names = ["Ani", "Budi", "Citra", "Dewi"]
for name in list(names):
    names.remove(name)
print("with a copy / dengan salinan:", names)           # with a copy / dengan salinan: []


# ---------------------------------------------------------------------------
# 6. The list of commands (registry)
# EN: Flask does it with @app.route("/"), pytest with fixtures: a decorator with a name puts the function into
#     a dict. A new command is only a new function, nothing else in the program changes. A decorator with an
#     argument is a function that returns the real decorator. And that one must return the function, otherwise
#     the name is None afterwards.
# ID: Flask melakukannya dengan @app.route("/"), pytest dengan fixture: decorator dengan nama memasukkan
#     fungsinya ke sebuah dict. Perintah baru hanyalah fungsi baru, tidak ada yang lain di program yang
#     berubah. Decorator dengan argumen adalah fungsi yang mengembalikan decorator yang sebenarnya. Dan yang
#     itu harus mengembalikan fungsinya, kalau tidak, namanya berisi None sesudahnya.
# ---------------------------------------------------------------------------
shapes = {}


def shape(corners):
    def remember(func):
        shapes[corners] = func
        return func
    return remember


@shape(4)
def area_of_square(side):
    return side * side


print(list(shapes), shapes[4](3), area_of_square(5))    # [4] 9 25
first, *others = "copy a.txt b.txt".split()
print(first, others)                                    # copy ['a.txt', 'b.txt']
print(max(*["3", "12", "7"], key=int))                               # * turns a list into arguments / * mengubah list menjadi argumen


# ---------------------------------------------------------------------------
# 7. A step and its opposite (command)
# EN: To undo something, save every step together with the function that takes it back. Two stacks are enough:
#     what was done, and what was undone. Undo moves a step from the first to the second one, redo moves it
#     back. A new step empties the second stack, because the old future doesn't fit anymore.
# ID: Untuk membatalkan sesuatu, simpan setiap langkah bersama fungsi yang mengembalikannya. Dua stack sudah
#     cukup: yang sudah dilakukan, dan yang sudah dibatalkan. Undo memindahkan langkah dari yang pertama ke
#     yang kedua, redo memindahkannya kembali. Langkah baru mengosongkan stack kedua, karena masa depan yang
#     lama tidak cocok lagi.
# ---------------------------------------------------------------------------
light = {"on": False}
steps = [(lambda: light.update(on=True), lambda: light.update(on=False))]
action, reverse = steps[0]
action()
print("after the action / setelah aksinya:", light["on"])  # after the action / setelah aksinya: True
reverse()
print("after its opposite / setelah kebalikannya:", light["on"])  # after its opposite / setelah kebalikannya: False


# ---------------------------------------------------------------------------
# 8. Give me what I need (dependency injection)
# EN: A function that calls date.today() or sends a mail by itself is hard to test: tomorrow the result is
#     different, and every test sends a real mail. Let it take these things as arguments. The real program
#     gives the real ones, the test gives fakes: a fixed date, and a function that only writes into a list
#     what it should have sent (a spy).
# ID: Fungsi yang memanggil date.today() atau mengirim e-mail sendiri sulit diuji: besok hasilnya berbeda, dan
#     setiap tes mengirim e-mail sungguhan. Biarkan ia menerima hal-hal itu sebagai argumen. Program yang
#     sebenarnya memberi yang asli, tesnya memberi tiruan: tanggal yang tetap, dan fungsi yang hanya mencatat
#     ke list apa yang seharusnya dikirim (disebut spy).
# ---------------------------------------------------------------------------
def welcome(student, hour, send):
    send(student, "Good morning" if hour < 12 else "Good afternoon")


sent = []
welcome("Ani", 9, lambda person, text: sent.append((person, text)))  # a test without any mail / tes tanpa e-mail
print(sent)                                             # [('Ani', 'Good morning')]


# ---------------------------------------------------------------------------
# 9. A stand-in (proxy)
# EN: A proxy looks like the real thing from outside, but does something in between: it remembers answers,
#     checks permissions, counts calls. A saved answer gets old, so save the time together with it. And think
#     about what should happen if the real thing is broken: an old weather report is often better than none.
# ID: Proxy terlihat seperti yang asli dari luar, tapi melakukan sesuatu di tengahnya: mengingat jawaban,
#     memeriksa izin, menghitung panggilan. Jawaban yang disimpan akan menjadi tua, jadi simpan waktunya
#     bersama jawabannya. Dan pikirkan apa yang harus terjadi kalau yang asli rusak: ramalan cuaca lama sering
#     lebih baik daripada tidak ada.
# ---------------------------------------------------------------------------
saved = {"Surabaya": (100, "sunny")}                                 # when, what / kapan, apa
moment, answer = saved["Surabaya"]
for now in (105, 160):
    print(now, "still fresh / masih baru" if now - moment < 60 else "too old / terlalu tua")


# ---------------------------------------------------------------------------
# 10. One layer around the other (middleware, container)
# EN: A function can make a new function that calls an old one. If you do this several times, you get layers
#     like an onion: the request goes in through all of them, and the answer comes out again in the opposite
#     order. The second idea of this part: inspect.signature tells you what a function needs. A container uses
#     it to build things in the right order.
# ID: Sebuah fungsi bisa membuat fungsi baru yang memanggil fungsi lama. Kalau dilakukan beberapa kali, kamu
#     mendapat lapisan seperti bawang: request-nya masuk melewati semuanya, dan jawabannya keluar lagi dalam
#     urutan terbalik. Ide kedua di bagian ini: inspect.signature memberi tahu apa yang dibutuhkan sebuah
#     fungsi. Container memakainya untuk membuat semuanya dalam urutan yang benar.
# ---------------------------------------------------------------------------
def brackets(inner):
    return lambda text: "(" + inner(text) + ")"


def stars(inner):
    return lambda text: "*" + inner(text) + "*"


print(brackets(stars(str.upper))("hi"))                 # (*HI*)
print(list(inspect.signature(lambda database, mail: None).parameters))  # ['database', 'mail']


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - A list directly in the class instead of in __init__: then all objects share it. Look at the example below.
#     - Functions made in a loop all see the LAST value of the loop variable. Give it to a function first, or
#       use lambda n=n: ...
#     - `except Exception: pass`: the error is gone, and nobody will ever know. Return it, log it, or let it through.
#     - Catching too much: a broken network is normal, a TypeError is a bug.
#     - A pattern without a problem. Three lines with an `if` are better than three classes.
# ID: - List langsung di dalam class, bukan di __init__: maka semua objek memakainya bersama. Lihat contoh di bawah.
#     - Fungsi yang dibuat di dalam loop semuanya melihat nilai TERAKHIR dari variabel loop. Berikan dulu ke
#       sebuah fungsi, atau pakai lambda n=n: ...
#     - `except Exception: pass`: error-nya hilang, dan tidak ada yang akan tahu. Kembalikan, catat, atau
#       biarkan lewat.
#     - Menangkap terlalu banyak: jaringan rusak itu biasa, TypeError adalah bug.
#     - Pattern tanpa masalah. Tiga baris dengan `if` lebih baik daripada tiga class.
# ---------------------------------------------------------------------------
class Basket:
    things = []                                                      # wrong: one list for all baskets / salah: satu list untuk semua keranjang


mine, yours = Basket(), Basket()
mine.things.append("my apple")
print("in your basket / di keranjangmu:", yours.things)  # in your basket / di keranjangmu: ['my apple']
print([func() for func in [lambda: n for n in range(3)]], [func() for func in [lambda n=n: n for n in range(3)]])  # [2, 2, 2] [0, 1, 2]
