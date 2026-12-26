"""
Topic 89 - How a Browser Thinks
Topik 89 - Cara Browser Berpikir
========================================
EN: Topics covered in this lesson file. Read it before browser_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum browser_exercises_unsolved.py.

    1. From text to pixels                | Dari teks ke piksel
    2. Which rule wins?                   | Aturan mana yang menang?
    3. Lines                              | Baris
    4. Margins that disappear             | Margin yang menghilang
    5. Addresses                          | Alamat
    6. Tags                               | Tag
    7. The tree                           | Tree
    8. The cascade                        | Cascade
    9. The box                            | Kotak
   10. Flex                               | Flex
   11. Selectors from right to left       | Selector dari kanan ke kiri
   12. Common mistakes                    | Kesalahan umum

Run this file:  python browser_basics.py
EN: You need Topics 01 to 12, and Topic 39 (regular expressions). It helps if you have seen some HTML and CSS
    (Topic 29, or JavaScript 04). Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 39 (regular expression). Akan membantu kalau kamu pernah melihat
    HTML dan CSS (Topik 29, atau JavaScript 04). Tidak ada yang perlu diinstal.
"""

import re


# ---------------------------------------------------------------------------
# 1. From text to pixels
# EN: A browser gets only text from the server. It does these steps: cut the text into tags, build a tree (the
#     DOM), find the CSS rules for every element, let the rules fight (cascade), calculate the place and size
#     of every box (layout), and paint. If your page looks wrong, exactly one of these steps did something
#     that you didn't expect. This topic builds each of them in a small form. The right answers in the checker
#     come from a real browser.
# ID: Browser hanya mendapat teks dari server. Ia melakukan langkah-langkah ini: memotong teksnya menjadi tag,
#     membangun tree (DOM), mencari aturan CSS untuk setiap elemen, mengadu aturan-aturannya (cascade),
#     menghitung tempat dan ukuran setiap kotak (layout), lalu menggambar. Kalau halamanmu terlihat salah,
#     tepat satu dari langkah ini melakukan sesuatu yang tidak kamu duga. Topik ini membuat masing-masing
#     dalam bentuk kecil. Jawaban benar di checker berasal dari browser sungguhan.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Which rule wins?
# EN: Specificity is three numbers: ids, classes, tags. Python compares tuples from left to right, exactly as
#     CSS does: one id beats a hundred classes. If all three are equal, the later rule wins. With re.findall
#     you can count: #[\w-]+ is a # and then letters, digits, _ or -. (?:...) only groups, it doesn't change
#     what findall returns.
# ID: Specificity adalah tiga angka: id, class, tag. Python membandingkan tuple dari kiri ke kanan, persis
#     seperti CSS: satu id mengalahkan seratus class. Kalau ketiganya sama, aturan yang lebih belakang menang.
#     Dengan re.findall kamu bisa menghitung: #[\w-]+ adalah # lalu huruf, angka, _ atau -. (?:...) hanya
#     mengelompokkan, tidak mengubah hasil findall.
# ---------------------------------------------------------------------------
print((1, 0, 0) > (0, 100, 3), (0, 1, 2) > (0, 1, 1), re.findall(r"\.[\w-]+", "li.item a.big-one"))  # True True ['.item', '.big-one']
print(re.findall(r"(?:^| )([a-z]\w*)", "li.item a.big-one h1"))  # ['li', 'a', 'h1']


# ---------------------------------------------------------------------------
# 3. Lines
# EN: The browser is greedy: a word goes on this line if it still fits, otherwise a new line begins. The space
#     only counts between two words. A very long word doesn't fit anywhere, so it sticks out: that is why some
#     pages can suddenly be scrolled sideways on a phone.
# ID: Browser bersikap serakah: sebuah kata masuk ke baris ini kalau masih muat, kalau tidak baris baru
#     dimulai. Spasi hanya dihitung di antara dua kata. Kata yang sangat panjang tidak muat di mana pun, jadi
#     ia menonjol keluar: karena itu beberapa halaman tiba-tiba bisa digeser ke samping di ponsel.
# ---------------------------------------------------------------------------
used, width, space = 70, 100, 5
print([word for word in (20, 25, 30) if used + space + word <= width])  # [20, 25]


# ---------------------------------------------------------------------------
# 4. Margins that disappear
# EN: A paragraph with 20 below and a heading with 30 above: the distance is 30, not 50. This is called margin
#     collapsing, and it only happens above and below, not left and right, and not in flex. With negative
#     margins, you add the largest positive and the smallest negative one.
# ID: Paragraf dengan 20 di bawah dan judul dengan 30 di atas: jaraknya 30, bukan 50. Ini disebut margin
#     collapsing, dan hanya terjadi di atas dan bawah, tidak di kiri dan kanan, dan tidak di flex. Dengan
#     margin negatif, kamu menjumlahkan yang positif terbesar dan yang negatif terkecil.
# ---------------------------------------------------------------------------
for below, above in [(20, 30), (-10, -4), (30, -12)]:
    print(max(0, below, above) + min(0, below, above), end="  ")
print()


# ---------------------------------------------------------------------------
# 5. Addresses
# EN: https://kampus.id/a/b.html?x=1#top has parts: scheme, server, path, query (after ?), and fragment (after
#     #). A link like "../c.html" is relative: it begins in the folder of the page. That's why a page that
#     works in one folder loses its pictures when you move it. Think of the path as a list of folders: ".."
#     removes the last one. rfind finds the last place of something.
# ID: https://kampus.id/a/b.html?x=1#top punya bagian: scheme, server, path, query (setelah ?), dan fragment
#     (setelah #). Link seperti "../c.html" bersifat relatif: mulainya dari folder halaman itu. Karena itu
#     halaman yang berfungsi di satu folder kehilangan gambarnya saat dipindahkan. Bayangkan path sebagai list
#     folder: ".." menghapus yang terakhir. rfind mencari tempat terakhir dari sesuatu.
# ---------------------------------------------------------------------------
path = "/a/b/c.html"
folder = path[:path.rfind("/") + 1]
print(folder, (folder + "../d.html").split("/"), re.split(r"[?#]", "x.html?a=1#b")[0], re.match(r"[^?#]*", "y.html#z")[0])  # /a/b/ ['', 'a', 'b', '..', 'd.html'] x.html y.html


# ---------------------------------------------------------------------------
# 6. Tags
# EN: One regular expression can find the next piece, whatever it is: "a comment | a tag | a text". findall
#     gives one tuple per piece, and the groups that weren't used are empty. .*? takes as little as possible,
#     and re.DOTALL lets the dot also stand for a line break. Inside a tag, a > in quotes doesn't end it. This
#     is enough for tidy pages; the HTML standard has a whole chapter of rules for untidy ones.
# ID: Satu regular expression bisa menemukan potongan berikutnya, apa pun itu: "komentar | tag | teks".
#     findall memberi satu tuple per potongan, dan grup yang tidak dipakai kosong. .*? mengambil sesedikit
#     mungkin, dan re.DOTALL membuat titik juga berarti baris baru. Di dalam tag, > di dalam tanda kutip tidak
#     mengakhirinya. Ini cukup untuk halaman yang rapi; standar HTML punya satu bab penuh aturan untuk yang
#     tidak rapi.
# ---------------------------------------------------------------------------
print(re.findall(r"(\(.*?\))|(\w+)", "one (two three) four", re.DOTALL))  # [('', 'one'), ('(two three)', ''), ('', 'four')]
print(dict(re.findall(r'([a-z-]+)(?:="([^"]*)")?', ' href="x.html" hidden')))  # {'href': 'x.html', 'hidden': ''}


# ---------------------------------------------------------------------------
# 7. The tree
# EN: Keep a list with the elements that are open at the moment, from the outside to the inside. A new element
#     goes into the last one, and becomes the last one itself. A closing tag removes elements from the end.
#     (name, []) is a tuple, but the list in it can still grow.
# ID: Simpan list berisi elemen yang sedang terbuka, dari luar ke dalam. Elemen baru masuk ke yang terakhir,
#     lalu ia sendiri menjadi yang terakhir. Tag penutup menghapus elemen dari ujungnya. (name, []) adalah
#     tuple, tapi list di dalamnya masih bisa bertambah.
# ---------------------------------------------------------------------------
page = ("page", [])
paragraph = ("p", [])
page[1].append(paragraph)
paragraph[1].append("Hi")       # also visible in page / juga terlihat di page
print(page)                                             # ('page', [('p', ['Hi'])])


# ---------------------------------------------------------------------------
# 8. The cascade
# EN: For each property separately: !important, then specificity, then the later one. Put these three into one
#     tuple, and the largest tuple wins. If a CSS rule "doesn't work", look into the developer tools (F12):
#     the loser is crossed out there, and above it you see who won. More !important makes it worse, because
#     then only another !important helps.
# ID: Untuk setiap property secara terpisah: !important, lalu specificity, lalu yang lebih belakang. Masukkan
#     ketiganya ke satu tuple, dan tuple terbesar menang. Kalau sebuah aturan CSS "tidak berfungsi", lihat di
#     developer tools (F12): yang kalah dicoret di sana, dan di atasnya kamu melihat siapa yang menang.
#     Menambah !important memperburuk keadaan, karena setelah itu hanya !important lain yang membantu.
# ---------------------------------------------------------------------------
print(max([(False, (0, 1, 0), 0, "red"), (False, (0, 0, 1), 1, "blue"), (True, (0, 0, 1), 2, "green")])[-1], "red !important".removesuffix(" !important"))  # green red


# ---------------------------------------------------------------------------
# 9. The box
# EN: width is only the content. Padding and border are added outside, so two boxes with width: 50% and a
#     border don't fit next to each other. box-sizing: border-box changes this, and most projects switch it on
#     for everything. A box with "auto" on the left and right stands in the middle, but only if it has a
#     width: without one it already fills everything.
# ID: width hanyalah isinya. Padding dan border ditambahkan di luarnya, jadi dua kotak dengan width: 50% dan
#     border tidak muat berdampingan. box-sizing: border-box mengubah ini, dan kebanyakan proyek menyalakannya
#     untuk semuanya. Kotak dengan "auto" di kiri dan kanan berdiri di tengah, tapi hanya kalau punya width:
#     tanpa itu ia sudah memenuhi semuanya.
# ---------------------------------------------------------------------------
parent, whole = 500, 200 + 2 * 10
print((parent - whole) / 2, 500 * float("12.5%".removesuffix("%")) / 100, [40, "auto"].count("auto"))  # 140.0 62.5 1


# ---------------------------------------------------------------------------
# 10. Flex
# EN: flex: 1 1 100px means grow 1, shrink 1, basis 100px. First everybody gets the basis, and only what is
#     LEFT is shared. So a box with grow 3 isn't three times as wide as one with grow 1. Large boxes give back
#     more when there isn't enough space, because shrink is multiplied by the basis.
# ID: flex: 1 1 100px berarti grow 1, shrink 1, basis 100px. Pertama semua mendapat basis-nya, dan hanya yang
#     TERSISA yang dibagi. Jadi kotak dengan grow 3 tidak tiga kali lebih lebar dari yang grow 1. Kotak besar
#     mengembalikan lebih banyak saat tempatnya tidak cukup, karena shrink dikalikan dengan basis.
# ---------------------------------------------------------------------------
left = 600 - 100 - 100
print([100 + left * grow / 4 for grow in (1, 3)])       # [200.0, 400.0]


# ---------------------------------------------------------------------------
# 11. Selectors from right to left
# EN: "nav li a" is read from the right: is this an a? Is there a li somewhere above? And above that one a
#     nav? Usually you can take the nearest li, but not with ">": in ".x > p span" the nearest p can be the
#     wrong one, while one further up is right. So try all, and use any: one way that works is enough. A
#     function that calls itself with one part less does this.
# ID: "nav li a" dibaca dari kanan: apakah ini a? Apakah ada li di suatu tempat di atasnya? Dan di atasnya
#     lagi ada nav? Biasanya kamu bisa mengambil li terdekat, tapi tidak dengan ">": di ".x > p span", p
#     terdekat bisa salah, sementara yang lebih atas benar. Jadi coba semuanya, dan pakai any: satu jalan yang
#     berhasil sudah cukup. Fungsi yang memanggil dirinya sendiri dengan satu bagian lebih sedikit melakukan
#     ini.
# ---------------------------------------------------------------------------
print("nav > li a".split(), re.findall(r"[.#]?[\w-]+|\*", "li.item#top"), any(number > 3 for number in (1, 5)), any([]))  # ['nav', '>', 'li', 'a'] ['li', '.item', '#top'] True False


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Adding more !important instead of looking who wins.
#     - Forgetting that padding and border come on top of the width.
#     - Writing margin: auto on a box without a width.
#     - Links that begin with / in a page that isn't at the top of the server.
#     - Forgetting a closing tag: the browser doesn't complain, it only builds another tree.
# ID: - Menambah !important alih-alih melihat siapa yang menang.
#     - Lupa bahwa padding dan border ditambahkan di luar width.
#     - Menulis margin: auto di kotak tanpa width.
#     - Link yang diawali / di halaman yang tidak ada di bagian teratas server.
#     - Lupa tag penutup: browser tidak protes, ia hanya membangun tree yang lain.
# EN: The --open demo uses extend: it adds all elements of another list, where append would add the list as
#     one element.
# ID: Demo --open memakai extend: ia menambahkan semua elemen dari list lain, sedangkan append akan
#     menambahkan list-nya sebagai satu elemen.
# ---------------------------------------------------------------------------
words = ["one"]
words.extend(["two", "three"])
print(words)                                            # ['one', 'two', 'three']
