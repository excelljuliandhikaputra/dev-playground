"""
Topic 86 - A Computer Inside the Computer
Topik 86 - Komputer di Dalam Komputer
========================================
EN: Topics covered in this lesson file. Read it before machine_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum machine_exercises_unsolved.py.

    1. What Python does with your code    | Apa yang dilakukan Python dengan kodemu
    2. The stack                          | Stack (tumpukan)
    3. Instructions are data              | Instruksi adalah data
    4. Checking without running           | Memeriksa tanpa menjalankan
    5. Jumps and labels                   | Jump dan label
    6. The machine is a loop              | Mesinnya adalah sebuah loop
    7. A compiler for calculations        | Compiler untuk perhitungan
    8. if and while become jumps          | if dan while menjadi jump
    9. The optimizer                      | Optimizer
   10. Functions need a second stack      | Fungsi butuh stack kedua
   11. Taking out the trash               | Membuang sampah
   12. Common mistakes                    | Kesalahan umum

Run this file:  python machine_basics.py
EN: You need Topics 01 to 12. Topic 50 (your own language) is a good neighbor, but not necessary. Nothing has
    to be installed.
ID: Kamu butuh Topik 01 sampai 12. Topik 50 (bahasa sendiri) cocok sebagai pendamping, tapi tidak wajib. Tidak
    ada yang perlu diinstal.
"""

import dis


# ---------------------------------------------------------------------------
# 1. What Python does with your code
# EN: The processor doesn't understand Python. So Python first translates your file into simple instructions
#     (bytecode), and then a program, the virtual machine, does them one after the other. You have seen the
#     result: the files in __pycache__. Java and C# work in the same way. In this topic you build such a
#     machine and a translator for it. The module dis shows the real instructions.
# ID: Prosesor tidak mengerti Python. Jadi Python pertama-tama menerjemahkan file-mu menjadi instruksi
#     sederhana (bytecode), lalu sebuah program, mesin virtual, mengerjakannya satu per satu. Kamu pernah
#     melihat hasilnya: file di __pycache__. Java dan C# bekerja dengan cara yang sama. Di topik ini kamu
#     membuat mesin seperti itu dan penerjemah untuknya. Modul dis menampilkan instruksi yang sebenarnya.
# ---------------------------------------------------------------------------
def add_tax(price):
    return price + 5


steps = [(step.opname, step.argrepr) for step in dis.get_instructions(add_tax)]
print(any(name.startswith("LOAD") for name, value in steps), steps[-1][0].startswith("RETURN"))  # True True


# ---------------------------------------------------------------------------
# 2. The stack
# EN: Think of a pile of plates: you only put on top and only take from the top. append and pop of a list do
#     exactly this. To calculate 10 - 4: push 10, push 4, take two, put one back. The number on top is the
#     RIGHT one, so take it first: this matters for minus and less.
# ID: Bayangkan tumpukan piring: kamu hanya meletakkan di atas dan hanya mengambil dari atas. append dan pop
#     dari list melakukan persis ini. Untuk menghitung 10 - 4: push 10, push 4, ambil dua, letakkan satu.
#     Angka paling atas adalah yang KANAN, jadi ambil itu dulu: ini penting untuk minus dan less.
# ---------------------------------------------------------------------------
stack = []
stack.append(10)
stack.append(4)
above = stack.pop()
below = stack.pop()
stack.append(below - above)
print(stack)                                            # [6]


# ---------------------------------------------------------------------------
# 3. Instructions are data
# EN: A program is just a list of tuples. That is the great idea behind every computer: programs can read,
#     check, change, and write other programs. name, *rest = instruction takes the first part, and rest is a
#     list with everything else, maybe an empty one.
# ID: Program hanyalah list berisi tuple. Itulah ide besar di balik setiap komputer: program bisa membaca,
#     memeriksa, mengubah, dan menulis program lain. name, *rest = instruction mengambil bagian pertama, dan
#     rest adalah list berisi semua sisanya, mungkin kosong.
# ---------------------------------------------------------------------------
for instruction in [("push", 5), ("print",)]:
    name, *rest = instruction
    print(name, rest)
    # push [5]
    # print []
print("push -3  # comment".split("#")[0].split(), "-3".lstrip("-").isdigit(), "x3".isdigit())  # ['push', '-3'] True False


# ---------------------------------------------------------------------------
# 4. Checking without running
# EN: Before Java starts a program, a verifier checks it: is there always enough on the stack? For this you
#     don't need the numbers, only how many there are. push makes the stack one higher, add makes it one lower
#     (takes 2, puts 1).
# ID: Sebelum Java memulai sebuah program, verifier memeriksanya: apakah isi stack selalu cukup? Untuk ini
#     kamu tidak butuh angkanya, hanya jumlahnya. push membuat stack satu lebih tinggi, add membuatnya satu
#     lebih rendah (mengambil 2, meletakkan 1).
# ---------------------------------------------------------------------------
height, heights = 0, []
for change in (1, 1, -1, 1, -1):
    height += change
    heights.append(height)
print(heights, max(heights))                            # [1, 2, 1, 2, 1] 2


# ---------------------------------------------------------------------------
# 5. Jumps and labels
# EN: "Go on with instruction 7" is all that a machine needs for if and while. But if you add a line, all
#     numbers change. So people write names (labels), and a program puts in the numbers. It goes through the
#     code twice: first it only notes the places, because a jump can lead to a label that comes later.
# ID: "Lanjutkan dengan instruksi 7" adalah semua yang dibutuhkan mesin untuk if dan while. Tapi kalau kamu
#     menambah satu baris, semua nomornya berubah. Jadi orang menulis nama (label), dan sebuah program
#     memasukkan nomornya. Ia menelusuri kodenya dua kali: pertama hanya mencatat tempatnya, karena jump bisa
#     menuju label yang muncul belakangan.
# ---------------------------------------------------------------------------
lines, places, real = ["start:", "a", "b", "end:"], {}, []
for line in lines:
    if line.endswith(":"):
        places[line[:-1]] = len(real)
    else:
        real.append(line)
print(places, real)                                     # {'start': 0, 'end': 2} ['a', 'b']


# ---------------------------------------------------------------------------
# 6. The machine is a loop
# EN: Take the instruction at `place`, make place one larger, do the instruction, repeat. A jump simply
#     changes place. Every processor works like this, billions of times per second. And a program can run
#     forever, so a careful machine counts its steps. (No program can tell in advance for every other program
#     whether it will end: that is the famous halting problem.)
# ID: Ambil instruksi di `place`, tambah place dengan satu, kerjakan instruksinya, ulangi. Jump hanya mengubah
#     place. Setiap prosesor bekerja seperti ini, miliaran kali per detik. Dan sebuah program bisa berjalan
#     selamanya, jadi mesin yang hati-hati menghitung langkahnya. (Tidak ada program yang bisa mengetahui
#     sebelumnya untuk setiap program lain apakah ia akan selesai: itulah halting problem yang terkenal.)
# ---------------------------------------------------------------------------
toy, place, seen = ["a", "b", 1], 0, []      # a number means: jump there / angka berarti: lompat ke sana
for _ in range(7):
    seen.append(place)
    place = toy[place] if isinstance(toy[place], int) else place + 1
print(seen)                                             # [0, 1, 2, 1, 2, 1, 2]


# ---------------------------------------------------------------------------
# 7. A compiler for calculations
# EN: ("+", 1, ("*", 2, 3)) is a tree: 1 + 2 * 3. How do you put its result on the stack? First the left side,
#     then the right side, then the sign. And how do you do the right side? In the same way. A function that
#     calls itself does this in three lines.
# ID: ("+", 1, ("*", 2, 3)) adalah sebuah tree: 1 + 2 * 3. Bagaimana cara meletakkan hasilnya di stack?
#     Pertama sisi kiri, lalu sisi kanan, lalu tandanya. Dan bagaimana dengan sisi kanannya? Dengan cara yang
#     sama. Fungsi yang memanggil dirinya sendiri melakukan ini dalam tiga baris.
# ---------------------------------------------------------------------------
def order(tree):
    if isinstance(tree, tuple):
        return order(tree[1]) + order(tree[2]) + [tree[0]]
    return [tree]


print(order(("+", 1, ("*", 2, 3))))                     # [1, 2, 3, '*', '+']


# ---------------------------------------------------------------------------
# 8. if and while become jumps
# EN:   while test: body                 if test: body, else: other
#           0  test                          0  test
#           1  jump_if_zero 4                1  jump_if_zero 4
#           2  body                          2  body
#           3  jump 0                        3  jump 5
#           4  (after the loop)              4  other
#                                            5  (after the if)
#     The difficulty: you need the number 4 before you know how long the body is. So translate the body first,
#     and then calculate the number from its length. And a body inside a body doesn't begin at 0, so tell the
#     function where its first instruction will be.
# ID: Kesulitannya: kamu butuh nomor 4 sebelum tahu seberapa panjang isinya (body). Jadi terjemahkan isinya
#     dulu, lalu hitung nomornya dari panjangnya. Dan isi di dalam isi tidak mulai dari 0, jadi beri tahu
#     fungsinya di mana instruksi pertamanya nanti.
# ---------------------------------------------------------------------------
test, body, start = ["t1", "t2"], ["b1", "b2", "b3"], 10
after = start + len(test) + 1 + len(body) + 1
print(after, test + [("jump_if_zero", after)] + body + [("jump", start)])  # 17 ['t1', 't2', ('jump_if_zero', 17), 'b1', 'b2', 'b3', ('jump', 10)]


# ---------------------------------------------------------------------------
# 9. The optimizer
# EN: 60 * 60 * 24 gives the same result every time. Python calculates it once while translating, and so can
#     you: two pushes and a sign become one push. If you build the new program instruction by instruction, a
#     new push is immediately ready to be used for the next sign. result[-2:] shows the last two parts, also
#     if there are fewer.
# ID: 60 * 60 * 24 memberi hasil yang sama setiap kali. Python menghitungnya sekali saat menerjemahkan, dan
#     kamu juga bisa: dua push dan sebuah tanda menjadi satu push. Kalau kamu membangun program barunya
#     instruksi demi instruksi, push yang baru langsung siap dipakai untuk tanda berikutnya. result[-2:]
#     menampilkan dua bagian terakhir, juga kalau isinya kurang.
# ---------------------------------------------------------------------------
print([1, 2, 3][-2:], [1][-2:], [][-2:])                # [2, 3] [1] []


# ---------------------------------------------------------------------------
# 10. Functions need a second stack
# EN: When a function is over, the machine must go back. Where to? To the place after the call. If functions
#     call each other, there are several such places, and the last one is needed first: a stack again. Each
#     open function also has its own variables. Together this is called a frame. If a function calls itself
#     without end, the frames fill the memory: stack overflow. Python stops earlier, with a RecursionError.
# ID: Saat sebuah fungsi selesai, mesinnya harus kembali. Ke mana? Ke tempat setelah panggilannya. Kalau
#     fungsi saling memanggil, ada beberapa tempat seperti itu, dan yang terakhir dibutuhkan lebih dulu: stack
#     lagi. Setiap fungsi yang terbuka juga punya variabelnya sendiri. Bersama-sama ini disebut frame. Kalau
#     sebuah fungsi memanggil dirinya sendiri tanpa akhir, frame-nya memenuhi memori: stack overflow. Python
#     berhenti lebih awal, dengan RecursionError.
# ---------------------------------------------------------------------------
frames, names, place = [], {"x": 1}, 4
frames.append((place, names))       # call
place, names = 20, {}
names["x"] = 99
place, names = frames.pop()         # return
print(place, names)                                     # 4 {'x': 1}


# ---------------------------------------------------------------------------
# 11. Taking out the trash
# EN: In Python you never say "delete this list". Who does it? An object that no variable can reach any more,
#     not even through other objects, is garbage. So begin with the variables, mark everything that can be
#     reached, and throw away the rest. Counting how many point to an object isn't enough: two lists that
#     contain each other still have one each.
# ID: Di Python kamu tidak pernah berkata "hapus list ini". Siapa yang melakukannya? Objek yang tidak bisa
#     dicapai lagi oleh variabel mana pun, juga tidak lewat objek lain, adalah sampah. Jadi mulai dari
#     variabelnya, tandai semua yang bisa dicapai, dan buang sisanya. Menghitung berapa yang menunjuk ke
#     sebuah objek tidak cukup: dua list yang saling berisi masih punya satu masing-masing.
# ---------------------------------------------------------------------------
first, second = [], []
first.append(second)
second.append(first)
print(first[0] is second, second[0] is first, first[0][0][0] is second)  # True True True


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Taking the numbers in the wrong order: 10 - 4 becomes 4 - 10.
#     - Forgetting to make place larger before a jump or a call.
#     - Jump numbers that are right on their own, but wrong inside another block.
#     - An if without the jump over the else part: then both are done.
#     - Optimizing x + 2 + 3 to x + 5. As a tree this is (x + 2) + 3, and with decimal numbers the result can
#       be different.
# ID: - Mengambil angka dengan urutan salah: 10 - 4 menjadi 4 - 10.
#     - Lupa menambah place sebelum jump atau call.
#     - Nomor jump yang benar kalau berdiri sendiri, tapi salah di dalam blok lain.
#     - if tanpa jump melewati bagian else: akibatnya keduanya dikerjakan.
#     - Mengoptimalkan x + 2 + 3 menjadi x + 5. Sebagai tree ini (x + 2) + 3, dan dengan angka desimal
#       hasilnya bisa berbeda.
# ---------------------------------------------------------------------------
