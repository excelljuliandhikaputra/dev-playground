"""
Topic 56 - Machines and Languages (Automata)
Topik 56 - Mesin dan Bahasa (Automata)
============================================
EN: Topics covered in this lesson file. Read it before automata_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum automata_exercises_unsolved.py.

    1. A machine with states               | Mesin dengan state
    2. A state remembers what matters      | State mengingat yang penting
    3. Two machines side by side           | Dua mesin berdampingan
    4. Machines with choices               | Mesin dengan pilihan
    5. Moves for free                      | Langkah gratis
    6. From choices to no choices          | Dari pilihan ke tanpa pilihan
    7. What these machines can't do        | Yang tidak bisa dilakukan mesin ini
    8. Grammars                            | Tata bahasa
    9. The Turing machine                  | Mesin Turing
   10. The question nobody can answer      | Pertanyaan yang tidak bisa dijawab
   11. States that do the same job         | State yang tugasnya sama
   12. How regular expressions work        | Cara kerja regular expression
   13. Common mistakes                     | Kesalahan umum

Run this file:  python automata_basics.py
EN: You only need Topic 12. It is a good companion for a course about automata and the theory of computation.
    The names from such courses are in brackets.
ID: Kamu hanya butuh Topik 12. Cocok sebagai teman kuliah Teori Bahasa dan Automata. Istilah dari kuliah
    ditulis di dalam kurung.
"""

import re


# ---------------------------------------------------------------------------
# 1. A machine with states (DFA)
# EN: A lamp has two states, off and on, and one button. A machine like this reads a text letter by letter,
#     and every letter leads from one state to the next. At the end it says yes (it stands in an accepting
#     state) or no. All texts with a yes are the "language" of the machine. As a dict, the moves are {(state,
#     letter): next state}.
# ID: Lampu punya dua state, mati dan nyala, dan satu tombol. Mesin seperti ini membaca teks huruf demi huruf,
#     dan setiap huruf membawa dari satu state ke state berikutnya. Di akhir ia menjawab ya (berada di state
#     penerima) atau tidak. Semua teks yang dijawab ya adalah "bahasa" dari mesin itu. Sebagai dict,
#     langkahnya adalah {(state, huruf): state berikutnya}.
# ---------------------------------------------------------------------------
lamp = {"start": "off", "accept": {"on"}, "moves": {("off", "x"): "on", ("on", "x"): "off"}}
state = lamp["start"]
for letter in "xxx":
    state = lamp["moves"][state, letter]
print(state, state in lamp["accept"])                   # on True


# ---------------------------------------------------------------------------
# 2. A state remembers what matters
# EN: The machine has no other memory than its state. So ask: what do I have to know about the text so far?
#     For "is the number even?", one bit is enough. For "divisible by 3?", the remainder is enough: 0, 1 or 2.
#     If a binary number n gets one more digit d, it becomes 2 * n + d. "10" is 2, "101" is 2 * 2 + 1 = 5.
# ID: Mesin ini tidak punya ingatan lain selain state-nya. Jadi tanyakan: apa yang harus kuketahui tentang
#     teks sejauh ini? Untuk "apakah bilangannya genap?", satu bit cukup. Untuk "habis dibagi 3?", sisa
#     baginya cukup: 0, 1, atau 2. Kalau bilangan biner n mendapat satu digit d lagi, ia menjadi 2 * n + d.
#     "10" adalah 2, "101" adalah 2 * 2 + 1 = 5.
# ---------------------------------------------------------------------------
number = 0
for digit in "1011":
    number = 2 * number + int(digit)
    print(number, end=" ")
print(int("1011", 2))


# ---------------------------------------------------------------------------
# 3. Two machines side by side (product construction)
# EN: "Has an even number of a AND ends with b": let two small machines read the same text at the same time.
#     Together they are one machine, whose state is a pair. For AND both must say yes, for OR one is enough.
#     For BUT NOT, the first says yes and the second no. To create only the pairs that can happen, begin with
#     the start pair and follow every letter.
# ID: "Jumlah a genap DAN berakhir dengan b": biarkan dua mesin kecil membaca teks yang sama secara bersamaan.
#     Bersama-sama mereka adalah satu mesin yang state-nya berupa pasangan. Untuk DAN keduanya harus menjawab
#     ya, untuk ATAU satu saja cukup. Untuk TAPI BUKAN, yang pertama menjawab ya dan yang kedua tidak. Supaya
#     hanya membuat pasangan yang bisa terjadi, mulai dari pasangan awal lalu ikuti setiap huruf.
# ---------------------------------------------------------------------------
even = {("even", "a"): "odd", ("odd", "a"): "even", ("even", "b"): "even", ("odd", "b"): "odd"}
last = {("other", "a"): "other", ("b", "a"): "other", ("other", "b"): "b", ("b", "b"): "b"}
pair = ("even", "other")
for letter in "aab":
    pair = (even[pair[0], letter], last[pair[1], letter])
print(pair)                                             # ('even', 'b')


# ---------------------------------------------------------------------------
# 4. Machines with choices (NFA)
# EN: "The second letter from the end is a" is hard for a machine that reads from left to right: it doesn't
#     know where the end is. With choices it is easy: at every a, the machine may guess "this is the one". It
#     says yes if ANY guess works. A computer can't guess, but it can stand in all places at once: remember
#     the SET of possible states.
# ID: "Huruf kedua dari belakang adalah a" sulit untuk mesin yang membaca dari kiri ke kanan: ia tidak tahu di
#     mana akhirnya. Dengan pilihan jadi mudah: di setiap a, mesin boleh menebak "inilah hurufnya". Ia
#     menjawab ya kalau ADA tebakan yang berhasil. Komputer tidak bisa menebak, tapi bisa berada di semua
#     tempat sekaligus: ingat SET berisi state yang mungkin.
# ---------------------------------------------------------------------------
moves = {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "a"): {2}, (1, "b"): {2}}      # 2 accepts / 2 menerima
states = {0}
for letter in "bab":
    states = {after for state in states for after in moves.get((state, letter), ())}
    print(letter, states)
    # b {0}
    # a {0, 1}
    # b {0, 2}


# ---------------------------------------------------------------------------
# 5. Moves for free (epsilon moves)
# EN: Some machines may change the state without reading a letter. Then "where can I be?" also contains
#     everything behind the free moves, and behind those. Collect them like the friends of friends: a loop
#     over a list that grows.
# ID: Beberapa mesin boleh berganti state tanpa membaca huruf. Maka "di mana aku bisa berada?" juga mencakup
#     semua yang ada di balik langkah gratis, dan di balik langkah gratis berikutnya. Kumpulkan seperti teman
#     dari teman: loop atas list yang terus bertambah.
# ---------------------------------------------------------------------------
free = {1: {2}, 2: {3}, 5: {1}}
found = [1]
for state in found:
    for after in free.get(state, ()):
        if after not in found:
            found.append(after)
print(found)                                            # [1, 2, 3]


# ---------------------------------------------------------------------------
# 6. From choices to no choices (subset construction)
# EN: A set of places is only a new kind of state. So every machine with choices can be turned into one
#     without: its states are the sets. In Python, a set can't be the key of a dict, but a frozenset can. The
#     price: n states can become 2 ** n sets. So choices make a machine shorter, not stronger.
# ID: Sebuah set berisi tempat hanyalah jenis state yang baru. Jadi setiap mesin dengan pilihan bisa diubah
#     menjadi mesin tanpa pilihan: state-nya adalah set-set itu. Di Python, set tidak bisa menjadi key dict,
#     tapi frozenset bisa. Harganya: n state bisa menjadi 2 ** n set. Jadi pilihan membuat mesin lebih pendek,
#     bukan lebih kuat.
# ---------------------------------------------------------------------------
group = frozenset({0, 1})
table = {(group, "a"): "works"}
print(table[frozenset([1, 0, 1]), "a"], group & {1, 5}, bool(group & {7}))  # works frozenset({1}) False


# ---------------------------------------------------------------------------
# 7. What these machines can't do
# EN: "Some a, then exactly as many b": ab, aabb, aaabbb, ... The machine would have to count the a, but with
#     10 states it can only tell 10 situations apart. After 11 letters a, it must have been in one state
#     twice, so it confuses two different numbers. That is why no finite machine, and no real regular
#     expression, can check whether brackets fit together.
# ID: "Beberapa a, lalu tepat sebanyak itu b": ab, aabb, aaabbb, ... Mesinnya harus menghitung a, tapi dengan
#     10 state ia hanya bisa membedakan 10 keadaan. Setelah 11 huruf a, ia pasti pernah berada di satu state
#     dua kali, jadi ia tertukar antara dua jumlah yang berbeda. Karena itu tidak ada mesin berhingga, dan
#     tidak ada regular expression sejati, yang bisa memeriksa apakah tanda kurung berpasangan.
# ---------------------------------------------------------------------------
print([bool(re.fullmatch("a*b*", text)) for text in ("aabb", "aab")])  # [True, True]


# ---------------------------------------------------------------------------
# 8. Grammars (context-free grammars)
# EN: Rules that replace symbols can do it: S -> ab, S -> aSb. Begin with S and replace until no symbol is
#     left: S -> aSb -> aaSbb -> aaabbb. Programming languages are described like this. To list all short
#     words, keep a waiting list, always replace the first symbol, and drop everything that is too long.
# ID: Aturan yang mengganti simbol bisa melakukannya: S -> ab, S -> aSb. Mulai dari S dan ganti sampai tidak
#     ada simbol yang tersisa: S -> aSb -> aaSbb -> aaabbb. Bahasa pemrograman dijelaskan seperti ini. Untuk
#     mendaftar semua kata pendek, simpan daftar tunggu, selalu ganti simbol pertama, dan buang semua yang
#     terlalu panjang.
# ---------------------------------------------------------------------------
text = "S"
for part in ("aSb", "aSb", "ab"):
    place = text.index("S")
    text = text[:place] + part + text[place + 1:]
    print(text, end=" ")
    # aSb
    # aaSbb
    # aaabbb
print()


# ---------------------------------------------------------------------------
# 9. The Turing machine
# EN: Give the machine an endless tape on which it can also WRITE and move in both directions. This tiny idea
#     from 1936 can calculate everything that any computer can calculate, only slower. The tape is endless in
#     both directions, so a list is unpractical. A dict {place: letter} is perfect: every field that nobody
#     has written on is empty.
# ID: Beri mesinnya pita tak berujung yang juga bisa DITULISI, dan izinkan bergerak ke dua arah. Ide kecil
#     dari tahun 1936 ini bisa menghitung semua yang bisa dihitung komputer mana pun, hanya lebih lambat.
#     Pitanya tak berujung di kedua arah, jadi list tidak praktis. Dict {tempat: huruf} cocok: setiap kotak
#     yang belum pernah ditulisi kosong.
# ---------------------------------------------------------------------------
tape = dict(enumerate("abc"))
tape[-1] = "z"
print(tape, tape.get(99, "_"))                          # {0: 'a', 1: 'b', 2: 'c', -1: 'z'} _
print("".join(tape.get(place, "_") for place in range(min(tape), max(tape) + 1)), "__a_b__".strip("_"))  # zabc a_b


# ---------------------------------------------------------------------------
# 10. The question nobody can answer (halting problem)
# EN: Does this program stop one day, or does it run forever? No program can answer this for all programs.
#     Suppose there were a function stops(program). Then write a program that asks stops about itself, and
#     does the opposite. Whatever stops says, it is wrong. That is why the checker of these exercises only
#     waits a few seconds and then gives up.
# ID: Apakah program ini suatu saat berhenti, atau berjalan selamanya? Tidak ada program yang bisa menjawabnya
#     untuk semua program. Misalkan ada fungsi stops(program). Tulis program yang bertanya ke stops tentang
#     dirinya sendiri, lalu melakukan kebalikannya. Apa pun jawaban stops, jawabannya salah. Karena itu
#     checker di latihan ini hanya menunggu beberapa detik lalu menyerah.
# ---------------------------------------------------------------------------
number, steps = 27, 0
while number != 1 and steps < 1000:                                  # nobody has proved that this always stops / belum ada yang membuktikan ini selalu berhenti
    number = number // 2 if number % 2 == 0 else 3 * number + 1
    steps += 1
print(steps)                                            # 111


# ---------------------------------------------------------------------------
# 11. States that do the same job (minimization)
# EN: Two states do the same job if no text can show a difference between them. Begin with two groups:
#     accepting or not. If two states of a group go into different groups with the same letter, they are
#     different: split. Repeat until nothing changes. A state's "behavior" is a tuple: its own group, and the
#     group behind every letter. Equal tuples, equal group.
# ID: Dua state tugasnya sama kalau tidak ada teks yang bisa menunjukkan perbedaannya. Mulai dari dua
#     kelompok: penerima atau bukan. Kalau dua state dalam satu kelompok menuju kelompok berbeda dengan huruf
#     yang sama, mereka berbeda: pecah. Ulangi sampai tidak ada yang berubah. "Perilaku" sebuah state adalah
#     tuple: kelompoknya sendiri, dan kelompok di balik setiap huruf. Tuple yang sama, kelompok yang sama.
# ---------------------------------------------------------------------------
behavior = {"p": (0, 1), "q": (0, 1), "r": (1, 0)}
numbers = {kind: number for number, kind in enumerate(dict.fromkeys(behavior.values()))}
print(numbers, {state: numbers[kind] for state, kind in behavior.items()})  # {(0, 1): 0, (1, 0): 1} {'p': 0, 'q': 0, 'r': 1}


# ---------------------------------------------------------------------------
# 12. How regular expressions work
# EN: Every pattern can be turned into a machine with choices. Reading it needs the same trick as Topic 50:
#     one function for "|" (the weakest), which reads rows of parts, and calls itself for a bracket. Matching
#     then works with sets of places: after a letter, every place moves by one. After "|", collect the places
#     of both sides. For "*", repeat until no new place appears. Python's re tries the ways one after the
#     other instead. That is why patterns like (a*)*b can take forever, while your sets never do.
# ID: Setiap pola bisa diubah menjadi mesin dengan pilihan. Membacanya butuh trik yang sama seperti Topik 50:
#     satu fungsi untuk "|" (yang paling lemah), yang membaca deretan bagian, dan memanggil dirinya sendiri
#     untuk tanda kurung. Pencocokannya lalu memakai set berisi tempat: setelah satu huruf, setiap tempat maju
#     satu. Setelah "|", kumpulkan tempat dari kedua sisi. Untuk "*", ulangi sampai tidak ada tempat baru. re
#     milik Python mencoba jalannya satu per satu. Karena itu pola seperti (a*)*b bisa berjalan sangat lama,
#     sedangkan set buatanmu tidak pernah.
# ---------------------------------------------------------------------------
text, spots = "aab", {0}
found = new = spots
while new:                                                           # a* from place 0 / a* dari tempat 0
    new = {spot + 1 for spot in new if spot < len(text) and text[spot] == "a"} - found
    found = found | new
print(found)                                            # {0, 1, 2}


# ---------------------------------------------------------------------------
# 13. Common mistakes
# EN: - Accepting as soon as an accepting state appears. Only the state after the LAST letter counts.
#     - Forgetting the empty text. A machine accepts it exactly if its start state accepts.
#     - Forgetting the free moves after the last letter.
#     - Thinking that a machine with choices picks one at random. It says yes if any way works.
#     - Checking HTML or brackets of any depth with a regular expression. Use a parser (Topic 50).
# ID: - Menerima begitu state penerima muncul. Yang dihitung hanya state setelah huruf TERAKHIR.
#     - Lupa teks kosong. Mesin menerimanya tepat kalau state awalnya adalah penerima.
#     - Lupa langkah gratis setelah huruf terakhir.
#     - Mengira mesin dengan pilihan memilih secara acak. Ia menjawab ya kalau ada jalan yang berhasil.
#     - Memeriksa HTML atau tanda kurung sedalam apa pun dengan regular expression. Pakai parser (Topik 50).
# ---------------------------------------------------------------------------
