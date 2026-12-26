"""
Topic 85 - Programs That Make Art
Topik 85 - Program yang Membuat Karya
========================================
EN: Topics covered in this lesson file. Read it before art_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum art_exercises_unsolved.py.

    1. Rules plus luck                    | Aturan ditambah keberuntungan
    2. Around the circle                  | Mengelilingi lingkaran
    3. Even spacing                       | Jarak yang rata
    4. Mirrors                            | Cermin
    5. Replace everything at once         | Ganti semuanya sekaligus
    6. The turtle                         | Kura-kura
    7. Onto the page (SVG)                | Ke halaman (SVG)
    8. What comes next?                   | Apa yang muncul berikutnya?
    9. Texts with gaps                    | Teks dengan celah
   10. Smooth luck (noise)                | Keberuntungan yang halus (noise)
   11. Mazes                              | Labirin
   12. Common mistakes                    | Kesalahan umum

Run this file:  python art_basics.py
EN: You need Topics 01 to 10. Topic 39 (regular expressions) helps with Exercise 8, and Topic 24 (algorithms)
    with the maze. Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 10. Topik 39 (regular expression) membantu untuk Soal 8, dan Topik 24
    (algoritma) untuk labirin. Tidak ada yang perlu diinstal.
"""

import math
import random
import re


# ---------------------------------------------------------------------------
# 1. Rules plus luck
# EN: Games make whole worlds without storing them: a few rules and one number (the seed) are enough. The same
#     seed gives the same world, another seed another one. So write rng = random.Random(seed) and use only
#     rng, never random directly; otherwise you can't get a beautiful picture back.
# ID: Game membuat dunia yang utuh tanpa menyimpannya: beberapa aturan dan satu angka (seed) sudah cukup. Seed
#     yang sama memberi dunia yang sama, seed lain memberi dunia lain. Jadi tulis rng = random.Random(seed)
#     dan pakai hanya rng, jangan pernah random langsung; kalau tidak, kamu tidak bisa mendapatkan kembali
#     gambar yang indah.
# ---------------------------------------------------------------------------
one, two = random.Random(7), random.Random(7)
print([one.randrange(10) for _ in range(5)] == [two.randrange(10) for _ in range(5)])  # True


# ---------------------------------------------------------------------------
# 2. Around the circle
# EN: On a clock, 4 hours after 10 it is 2: the rest of a division brings you back to the beginning. With %
#     you never leave the circle. The corner of a star is a point on a circle: x = cos(angle), y = sin(angle),
#     and a full turn is 2 * pi.
# ID: Di jam dinding, 4 jam setelah pukul 10 adalah pukul 2: sisa pembagian membawamu kembali ke awal. Dengan
#     % kamu tidak pernah keluar dari lingkaran. Sudut sebuah bintang adalah titik di lingkaran: x =
#     cos(sudut), y = sin(sudut), dan satu putaran penuh adalah 2 * pi.
# ---------------------------------------------------------------------------
print((10 + 4) % 12, [(corner + 3) % 8 for corner in range(8)])  # 2 [3, 4, 5, 6, 7, 0, 1, 2]
print(round(math.cos(math.radians(90)), 3), round(math.sin(math.radians(90)), 3))  # 0.0 1.0


# ---------------------------------------------------------------------------
# 3. Even spacing
# EN: 3 beats in 8 steps: 8 / 3 = 2.67 steps from beat to beat. There are no half steps, so round. math.ceil
#     always rounds up. The result, x..x..x., can be heard in music from Cuba to Ghana.
# ID: 3 ketukan di 8 langkah: 8 / 3 = 2,67 langkah dari ketukan ke ketukan. Tidak ada setengah langkah, jadi
#     bulatkan. math.ceil selalu membulatkan ke atas. Hasilnya, x..x..x., bisa didengar di musik dari Kuba
#     sampai Ghana.
# ---------------------------------------------------------------------------
print([beat * 8 / 3 for beat in range(3)], math.ceil(2.1), math.ceil(2.0))  # [0.0, 2.6666666666666665, 5.333333333333333] 3 2


# ---------------------------------------------------------------------------
# 4. Mirrors
# EN: [::-1] turns a text or a list around. A picture plus its mirror image looks designed, even if the
#     picture was pure luck. Many batik patterns are symmetrical in this way.
# ID: [::-1] membalik teks atau list. Sebuah gambar ditambah bayangan cerminnya terlihat seperti dirancang,
#     walaupun gambarnya murni kebetulan. Banyak motif batik simetris dengan cara ini.
# ---------------------------------------------------------------------------
print("/o." + "/o."[::-1], ["top", "middle"][::-1])     # /o..o/ ['middle', 'top']


# ---------------------------------------------------------------------------
# 5. Replace everything at once (L-systems)
# EN: The biologist Aristid Lindenmayer described the growth of plants with rules for texts. Important: all
#     signs change at the same time. text.replace("A", "AB").replace("B", "A") is wrong, because the second
#     replace also hits the new Bs. Build a new text sign by sign instead. rules.get(sign, sign) returns the
#     sign itself if there is no rule.
# ID: Ahli biologi Aristid Lindenmayer menggambarkan pertumbuhan tanaman dengan aturan untuk teks. Penting:
#     semua tanda berubah pada saat yang sama. text.replace("A", "AB").replace("B", "A") itu salah, karena
#     replace kedua juga mengenai B yang baru. Sebagai gantinya, bangun teks baru tanda demi tanda.
#     rules.get(sign, sign) mengembalikan tandanya sendiri kalau tidak ada aturan.
# ---------------------------------------------------------------------------
rules = {"x": "xo", "o": "x"}
print("xo".replace("x", "xo").replace("o", "x"), "is wrong,", "".join(rules.get(sign, sign) for sign in "xo!"), "is right")  # xxx is wrong, xox! is right


# ---------------------------------------------------------------------------
# 6. The turtle
# EN: A long text of signs becomes a drawing if a turtle walks along it. It only knows its place and its
#     direction in degrees. One step forward: x grows by cos(direction), y by sin(direction). For a branch it
#     remembers where it is (append), and later it jumps back (pop): the last thing remembered comes back
#     first.
# ID: Teks panjang berisi tanda menjadi gambar kalau seekor kura-kura berjalan mengikutinya. Ia hanya tahu
#     tempat dan arahnya dalam derajat. Satu langkah maju: x bertambah cos(arah), y bertambah sin(arah). Untuk
#     sebuah cabang ia mengingat posisinya (append), dan nanti melompat kembali (pop): yang terakhir diingat
#     kembali lebih dulu.
# ---------------------------------------------------------------------------
x, y, direction = 0, 0, 90
for turn in (0, -90, -90):
    direction += turn
    x, y = x + math.cos(math.radians(direction)), y + math.sin(math.radians(direction))
    print((round(x, 3), round(y, 3)), direction)
    # (0.0, 1.0) 90
    # (1.0, 1.0) 0
    # (1.0, 0.0) -90
memory = ["trunk"]
memory.append("branch")
print(memory.pop(), memory)                             # branch ['trunk']


# ---------------------------------------------------------------------------
# 7. Onto the page (SVG)
# EN: An SVG picture is a text: "M0 0L50 80" means "move to 0 0, then draw a line to 50 80". The browser shows
#     it sharp at every size. Two things to know: y goes DOWN, and your picture must fit. So find the smallest
#     and the largest x and y, calculate one scale for both directions (otherwise circles become eggs), and
#     measure from the middle.
# ID: Gambar SVG adalah teks: "M0 0L50 80" berarti "pindah ke 0 0, lalu gambar garis ke 50 80". Browser
#     menampilkannya tajam di setiap ukuran. Dua hal yang perlu diketahui: y ke BAWAH, dan gambarmu harus
#     muat. Jadi cari x dan y terkecil dan terbesar, hitung satu skala untuk kedua arah (kalau tidak,
#     lingkaran jadi telur), dan ukur dari tengah.
# ---------------------------------------------------------------------------
corners = [(2, 1), (6, 1), (6, 9)]
wide, high = max(x for x, y in corners) - min(x for x, y in corners), max(y for x, y in corners) - min(y for x, y in corners)
print(wide, high, "scale / skala:", 100 / max(wide, high), "middle / tengah:", ((2 + 6) / 2, (1 + 9) / 2))  # 4 8 scale / skala: 12.5 middle / tengah: (4.0, 5.0)


# ---------------------------------------------------------------------------
# 8. What comes next? (Markov chains)
# EN: Collect for every word which words came after it. Then begin somewhere and always choose one of them by
#     luck. The result sounds like the original, but means nothing. Repeated followers stay in the list, so
#     frequent ones are chosen more often. A chatbot also predicts the next word, but it looks at thousands of
#     words before it, not only at one (Topic 32). setdefault returns the list of a key and creates it first
#     if it is missing.
# ID: Kumpulkan untuk setiap kata, kata apa saja yang muncul setelahnya. Lalu mulai di suatu tempat dan selalu
#     pilih salah satunya secara acak. Hasilnya terdengar seperti aslinya, tapi tidak berarti apa-apa.
#     Pengikut yang berulang tetap ada di list, jadi yang sering muncul lebih sering dipilih. Chatbot juga
#     menebak kata berikutnya, tapi ia melihat ribuan kata sebelumnya, bukan hanya satu (Topik 32). setdefault
#     mengembalikan list dari sebuah key dan membuatnya dulu kalau belum ada.
# ---------------------------------------------------------------------------
groups = {}
for name in ("Ani", "Budi", "Aji"):
    groups.setdefault(name[0], []).append(name)
print(groups, list(zip("abc", "abc"[1:])))              # {'A': ['Ani', 'Aji'], 'B': ['Budi']} [('a', 'b'), ('b', 'c')]


# ---------------------------------------------------------------------------
# 9. Texts with gaps
# EN: "#who# eats #food#" is a sentence with gaps. Fill each gap by luck, and let the new text contain gaps
#     too: three short lists already give hundreds of sentences. re.search finds the first gap, found[1] is
#     its name, and .start() and .end() tell where it is. := gives a value a name in the middle of a condition
#     (Topic 12).
# ID: "#siapa# makan #makanan#" adalah kalimat dengan celah. Isi setiap celah secara acak, dan biarkan teks
#     barunya juga berisi celah: tiga list pendek sudah memberi ratusan kalimat. re.search menemukan celah
#     pertama, found[1] adalah namanya, dan .start() dan .end() memberi tahu di mana. := memberi nama pada
#     sebuah nilai di tengah kondisi (Topik 12).
# ---------------------------------------------------------------------------
text = "I like #fruit# and #color#"
while found := re.search(r"#(\w+)#", text):
    text = text[:found.start()] + found[1].upper() + text[found.end():]
print(text)                                             # I like FRUIT and COLOR


# ---------------------------------------------------------------------------
# 10. Smooth luck (noise)
# EN: Random heights side by side look like a saw, not like a mountain. So choose a random height only at
#     every whole number, and go smoothly from one to the next: 3t² - 2t³ begins flat at 0 and ends flat at 1.
#     Then add the same line again, twice as fine and half as high, and again. Large shapes with small
#     details: that is how games make landscapes and clouds. The idea is from Ken Perlin.
# ID: Tinggi acak yang berdampingan terlihat seperti gergaji, bukan gunung. Jadi pilih tinggi acak hanya di
#     setiap bilangan bulat, dan bergerak halus dari satu ke berikutnya: 3t² - 2t³ mulai datar di 0 dan
#     berakhir datar di 1. Lalu tambahkan garis yang sama lagi, dua kali lebih halus dan setengah lebih
#     rendah, dan lagi. Bentuk besar dengan detail kecil: begitulah game membuat pemandangan dan awan. Idenya
#     dari Ken Perlin.
# ---------------------------------------------------------------------------
print([round(3 * t ** 2 - 2 * t ** 3, 3) for t in (0, 0.1, 0.5, 0.9, 1)], int(2.75), 2.75 % 1)  # [0, 0.028, 0.5, 0.972, 1] 2 0.75


# ---------------------------------------------------------------------------
# 11. Mazes
# EN: Begin with walls everywhere. Stand in a cell, look for a neighbor that you haven't visited, open the
#     door, and go there. If there is none, go back one step and look again. When you are back at the start
#     and nothing is left, every cell can be reached in exactly one way. Remember the way in a list: a
#     function that calls itself fails after about 1,000 calls.
# ID: Mulai dengan dinding di mana-mana. Berdirilah di sebuah sel, cari tetangga yang belum kamu kunjungi,
#     buka pintunya, dan pergi ke sana. Kalau tidak ada, mundur satu langkah dan cari lagi. Saat kamu kembali
#     di awal dan tidak ada yang tersisa, setiap sel bisa dicapai dengan tepat satu cara. Ingat jalannya di
#     sebuah list: fungsi yang memanggil dirinya sendiri gagal setelah sekitar 1.000 panggilan.
# ---------------------------------------------------------------------------
cell, neighbor = (3, 1), (2, 1)
print((min(cell, neighbor), max(cell, neighbor)), [(3 + dx, 1 + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))])  # ((2, 1), (3, 1)) [(4, 1), (2, 1), (3, 2), (3, 0)]


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - No seed: the most beautiful picture is gone forever.
#     - Several replace() one after the other instead of all at once.
#     - Degrees where cos and sin expect radians.
#     - Two different scales for x and y.
#     - Using the style or the texts of a living artist without asking. Your own rules are more interesting anyway.
# ID: - Tanpa seed: gambar yang paling indah hilang selamanya.
#     - Beberapa replace() berurutan, bukan semuanya sekaligus.
#     - Derajat, padahal cos dan sin butuh radian.
#     - Dua skala berbeda untuk x dan y.
#     - Memakai gaya atau teks seniman yang masih hidup tanpa bertanya. Lagi pula, aturanmu sendiri lebih menarik.
# ---------------------------------------------------------------------------
