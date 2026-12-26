"""
Topic 68 - Your Own Search Engine
Topik 68 - Mesin Pencari Buatanmu
=================================
EN: Topics covered in this lesson file. Read it before search_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum search_exercises_unsolved.py.

    1. The last pages of a book           | Halaman terakhir sebuah buku
    2. AND, NOT                           | AND, NOT
    3. Words next to each other           | Kata yang bersebelahan
    4. One word, many forms (stemming)    | Satu kata, banyak bentuk (stemming)
    5. Which text fits best? (BM25)       | Teks mana yang paling cocok? (BM25)
    6. A small index                      | Index yang kecil
    7. How good is it?                    | Seberapa bagus?
    8. The order counts (nDCG)            | Urutannya penting (nDCG)
    9. Typing mistakes                    | Salah ketik
   10. A window that moves                | Jendela yang bergeser
   11. Common mistakes                    | Kesalahan umum

Run this file:  python search_basics.py
EN: You need Topic 24 (algorithms). Topic 26 (text classification) helps. It goes well with a course about
    information retrieval.
ID: Kamu butuh Topik 24 (algoritma). Topik 26 (klasifikasi teks) membantu. Cocok sebagai teman kuliah Sistem
    Temu Kembali Informasi.
"""

import math


# ---------------------------------------------------------------------------
# 1. The last pages of a book (inverted index)
# EN: Reading a million texts for every search takes too long. So turn it around once: for every word, save in
#     which texts it is. That is the same as the index at the end of a book. A search is then only a look into
#     a dict. setdefault gives the value of a key, and puts a new one there first if the key is missing.
# ID: Membaca satu juta teks untuk setiap pencarian terlalu lama. Jadi balik sekali saja: untuk setiap kata,
#     simpan di teks mana saja ia ada. Ini sama dengan indeks di akhir buku. Pencarian lalu hanya melihat ke
#     sebuah dict. setdefault memberi nilai sebuah key, dan menaruh yang baru dulu kalau key-nya belum ada.
# ---------------------------------------------------------------------------
pages = {}
for word, page in (("loop", 12), ("list", 15), ("loop", 40)):
    pages.setdefault(word, []).append(page)
print(pages)                                            # {'loop': [12, 40], 'list': [15]}


# ---------------------------------------------------------------------------
# 2. AND, NOT
# EN: With sets, a search for several words is short: & keeps what is in both, - removes what is in the other
#     one. index.get(word, {}) gives an empty dict for an unknown word, so nothing crashes.
# ID: Dengan set, pencarian beberapa kata menjadi singkat: & menyimpan yang ada di keduanya, - menghapus yang
#     ada di yang lain. index.get(word, {}) memberi dict kosong untuk kata yang tidak dikenal, jadi tidak ada
#     yang crash.
# ---------------------------------------------------------------------------
rice, spicy = {"a", "b", "e"}, {"b"}
print(sorted(rice & {"b", "e", "z"}), sorted(rice - spicy))  # ['b', 'e'] ['a', 'e']


# ---------------------------------------------------------------------------
# 3. Words next to each other (phrase search)
# EN: "not good" and "good, not bad" contain almost the same words. For a search in quotation marks you also
#     have to save the positions. If the first word is at position 7, the second one must be at 8, the third
#     one at 9.
# ID: "not good" dan "good, not bad" berisi kata yang hampir sama. Untuk pencarian dengan tanda kutip,
#     posisinya juga harus disimpan. Kalau kata pertama ada di posisi 7, yang kedua harus di 8, yang ketiga di
#     9.
# ---------------------------------------------------------------------------
machine, learning = [3, 7, 20], [8, 15, 21]
print([start for start in machine if start + 1 in learning])  # [7, 20]


# ---------------------------------------------------------------------------
# 4. One word, many forms (stemming)
# EN: Who searches for "tulis" also wants to find "menulis" and "tulisan". So cut off beginnings and endings,
#     but accept the result only if it is a real root word, otherwise "makan" becomes "mak". In Indonesian
#     some beginnings swallow a letter: me + tulis = menulis, me + sapu = menyapu. removeprefix and
#     removesuffix cut only if it fits, and an empty text changes nothing (text[:-0] would be empty!).
# ID: Yang mencari "tulis" juga ingin menemukan "menulis" dan "tulisan". Jadi potong awalan dan akhirannya,
#     tapi terima hasilnya hanya kalau itu kata dasar yang benar, kalau tidak, "makan" menjadi "mak". Di
#     bahasa Indonesia beberapa awalan menelan satu huruf: me + tulis = menulis, me + sapu = menyapu.
#     removeprefix dan removesuffix memotong hanya kalau cocok, dan teks kosong tidak mengubah apa-apa
#     (text[:-0] malah kosong!).
# ---------------------------------------------------------------------------
print("bacaan".removesuffix("an"), "bacaan".removesuffix(""), repr("bacaan"[:-0]), "dibaca".removeprefix("di"))  # baca bacaan '' baca
print("t" + "menulis".removeprefix("men"))              # tulis
print(min(["mak", "makan"], key=lambda root: (-len(root), root), default="-"), min([], default="nothing / kosong"))  # makan nothing / kosong


# ---------------------------------------------------------------------------
# 5. Which text fits best? (BM25)
# EN: Three ideas. A rare word says more than a frequent one ("the" is everywhere). A word that is there 10
#     times is better than once, but not 10 times better. And a long text contains many words just by chance,
#     so it gets a bit less. The formula in Exercise 6 is made of these three ideas, and many real search
#     engines use it.
# ID: Tiga ide. Kata yang jarang lebih berarti daripada yang sering ("yang" ada di mana-mana). Kata yang
#     muncul 10 kali lebih baik daripada sekali, tapi bukan 10 kali lebih baik. Dan teks panjang mengandung
#     banyak kata hanya karena kebetulan, jadi nilainya sedikit dikurangi. Rumus di Soal 6 terdiri dari tiga
#     ide ini, dan banyak mesin pencari sungguhan memakainya.
# ---------------------------------------------------------------------------
for f in (1, 2, 5, 10, 100):
    print(f, "times / kali ->", round(f * 2.2 / (f + 1.2), 2), end=" | ")
print()
for n in (1, 50, 100):
    print(f"in {n} of 100 texts / di {n} dari 100 teks:", round(math.log(1 + (100 - n + 0.5) / (n + 0.5)), 3))


# ---------------------------------------------------------------------------
# 6. A small index
# EN: The word "data" may be in a million texts. Their numbers are big, but the gaps between them are small,
#     and small numbers need fewer bytes. One byte holds 0 to 255. Use 7 bits for the number, and the last one
#     (+ 128) says "there is more". So every gap below 128 needs only one byte.
# ID: Kata "data" mungkin ada di satu juta teks. Nomor-nomornya besar, tapi selisih di antaranya kecil, dan
#     angka kecil butuh lebih sedikit byte. Satu byte menampung 0 sampai 255. Pakai 7 bit untuk angkanya, dan
#     yang terakhir (+ 128) berarti "masih ada lagi". Jadi setiap selisih di bawah 128 hanya butuh satu byte.
# ---------------------------------------------------------------------------
numbers = [1000, 1003, 1010]
print([number - before for before, number in zip([0] + numbers, numbers)])  # [1000, 3, 7]
print(1000 % 128, 1000 // 128, "->", list(bytes([1000 % 128 + 128, 1000 // 128])))  # 104 7 -> [232, 7]


# ---------------------------------------------------------------------------
# 7. How good is it? (precision and recall)
# EN: Precision: how much of what you see is useful? Recall: how much of what is useful do you see? Showing
#     everything gives a perfect recall and a terrible precision. Nobody looks at page 7, so count only the
#     first k results.
# ID: Precision: berapa banyak dari yang kamu lihat yang berguna? Recall: berapa banyak dari yang berguna yang
#     kamu lihat? Menampilkan semuanya memberi recall sempurna dan precision yang buruk. Tidak ada yang
#     melihat halaman 7, jadi hitung hanya k hasil pertama.
# ---------------------------------------------------------------------------
shown, useful = ["a", "x", "b"], {"a", "b", "c", "d"}
print(sum(name in useful for name in shown))                         # True counts as 1 / True dihitung 1


# ---------------------------------------------------------------------------
# 8. The order counts (nDCG)
# EN: The best result should be on top. So points on place 1 count fully, and on later places less and less:
#     divided by log2(place + 1). To compare different searches, divide by the best value that was possible.
#     Then 1 is perfect.
# ID: Hasil terbaik seharusnya di atas. Jadi poin di tempat 1 dihitung penuh, dan di tempat berikutnya makin
#     sedikit: dibagi log2(tempat + 1). Untuk membandingkan pencarian yang berbeda, bagi dengan nilai terbaik
#     yang mungkin. Maka 1 berarti sempurna.
# ---------------------------------------------------------------------------
print([round(1 / math.log2(place + 1), 3) for place in (1, 2, 3, 10)])  # [1.0, 0.631, 0.5, 0.289]


# ---------------------------------------------------------------------------
# 9. Typing mistakes
# EN: Comparing a wrong word with 60000 right ones is slow. Turn it around: a word with 7 letters has only a
#     few hundred words that are one mistake away. Make them all and look which ones exist. Cut the word at
#     every place into left and right, then every mistake is easy to write.
# ID: Membandingkan kata yang salah dengan 60000 kata yang benar itu lambat. Balik caranya: kata dengan 7
#     huruf hanya punya beberapa ratus kata yang berjarak satu kesalahan. Buat semuanya dan lihat mana yang
#     ada. Potong katanya di setiap tempat menjadi kiri dan kanan, lalu setiap kesalahan mudah ditulis.
# ---------------------------------------------------------------------------
word = "nsai"
print([(word[:i], word[i:]) for i in range(len(word) + 1)])  # [('', 'nsai'), ('n', 'sai'), ('ns', 'ai'), ('nsa', 'i'), ('nsai', '')]
left, right = "n", "sai"
print("swapped / ditukar:", left + right[1] + right[0] + right[2:], "| one less / kurang satu:", left + right[1:])  # swapped / ditukar: nasi | one less / kurang satu: nai


# ---------------------------------------------------------------------------
# 10. A window that moves (sliding window)
# EN: For the sum of every 3 neighbors you don't have to add 3 numbers each time: add the one that comes in,
#     subtract the one that goes out. For a window with 3000 words this is a thousand times faster. To know
#     which different words are inside, count them in a dict, and delete a key when its count is 0.
# ID: Untuk jumlah setiap 3 tetangga, kamu tidak perlu menjumlahkan 3 angka setiap kali: tambahkan yang masuk,
#     kurangi yang keluar. Untuk jendela berisi 3000 kata, ini seribu kali lebih cepat. Untuk mengetahui kata
#     berbeda apa saja yang ada di dalamnya, hitung di sebuah dict, dan hapus key-nya kalau jumlahnya 0.
# ---------------------------------------------------------------------------
values, size, total = [4, 1, 7, 2, 9], 3, 0
for place, value in enumerate(values):
    total += value
    if place >= size:
        total -= values[place - size]
    if place >= size - 1:
        print("window from / jendela dari", place - size + 1, "->", total)


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Cutting the texts into words in a different way than the search: then "Rice" is never found.
#     - Changing the index during a search, for example with setdefault.
#     - Judging your search engine with one search that you like. Collect 20 searches with good answers and measure.
#     - Confusing the position in the list (0) with the place (1) in nDCG: log2(1) is 0.
#     - Forgetting that a word can be missing in the index.
# ID: - Memotong teks menjadi kata dengan cara yang berbeda dari pencariannya: maka "Rice" tidak pernah ditemukan.
#     - Mengubah index saat mencari, misalnya dengan setdefault.
#     - Menilai mesin pencarimu dengan satu pencarian yang kamu suka. Kumpulkan 20 pencarian beserta jawaban
#       yang bagus, lalu ukur.
#     - Tertukar antara posisi di list (0) dan tempat (1) di nDCG: log2(1) adalah 0.
#     - Lupa bahwa sebuah kata bisa tidak ada di index.
# ---------------------------------------------------------------------------
