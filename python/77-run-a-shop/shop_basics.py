"""
Topic 77 - Run a Shop
Topik 77 - Menjalankan Toko
========================================
EN: Topics covered in this lesson file. Read it before shop_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum shop_exercises_unsolved.py.

    1. Money is a whole number            | Uang adalah bilangan bulat
    2. A number that checks itself        | Angka yang memeriksa dirinya sendiri
    3. Rounding                           | Pembulatan
    4. Offers                             | Promo
    5. Write everything down twice        | Tulis semuanya dua kali
    6. Which one did I sell?              | Yang mana yang kujual?
    7. How much to order                  | Berapa banyak yang dipesan
    8. Loans                              | Pinjaman
    9. What people write                  | Yang ditulis orang
   10. Which bills make this sum?         | Tagihan mana yang jumlahnya ini?
   11. Costs that you pay only once       | Biaya yang dibayar satu kali
   12. Common mistakes                    | Kesalahan umum

Run this file:  python shop_basics.py
EN: You need Topic 12 (intermediate Python). Topic 41 (patterns for algorithms) helps with the last two
    exercises. It goes well with a course about information systems. The rules here are simple examples, not
    advice about real taxes or loans.
ID: Kamu butuh Topik 12 (Python menengah). Topik 41 (pola algoritma) membantu untuk dua soal terakhir. Cocok
    sebagai teman kuliah sistem informasi. Aturan di sini adalah contoh sederhana, bukan nasihat tentang pajak
    atau pinjaman yang sebenarnya.
"""

import itertools
import math
import re


# ---------------------------------------------------------------------------
# 1. Money is a whole number
# EN: float can't store 0.1 exactly. In a game nobody notices. In a shop, the cash desk doesn't fit in the
#     evening. So count the smallest unit (rupiah, or cents) with int. Use // and %, and never / for an amount
#     that you store.
# ID: float tidak bisa menyimpan 0.1 dengan tepat. Di game tidak ada yang sadar. Di toko, kasirnya tidak cocok
#     di malam hari. Jadi hitung satuan terkecil (rupiah, atau sen) dengan int. Pakai // dan %, dan jangan
#     pernah / untuk jumlah yang kamu simpan.
# ---------------------------------------------------------------------------
print(0.1 + 0.2, 10 + 20)                               # 0.30000000000000004 30
print(10 ** 17 + 5, int((10 ** 17 + 5) / 1))            # 100000000000000005 100000000000000000


# ---------------------------------------------------------------------------
# 2. A number that checks itself (check digit)
# EN: Barcodes, book numbers, and bank cards have one extra digit that is calculated from the others. If you
#     type one digit wrong, the sum doesn't fit any more. The weights 1 and 3 also find most cases where two
#     neighbors were swapped. enumerate tells you the place, and place % 2 tells you which weight.
# ID: Barcode, nomor buku, dan kartu bank punya satu angka tambahan yang dihitung dari angka lainnya. Kalau
#     kamu salah mengetik satu angka, jumlahnya tidak cocok lagi. Bobot 1 dan 3 juga menemukan sebagian besar
#     kasus dua angka bersebelahan yang tertukar. enumerate memberi tahu tempatnya, dan place % 2 memberi tahu
#     bobot yang mana.
# ---------------------------------------------------------------------------
for place, digit in enumerate("4006"):
    print(place, digit, "weight / bobot", [1, 3][place % 2])
    # 0 4 weight / bobot 1
    # 1 0 weight / bobot 3
    # 2 0 weight / bobot 1
    # 3 6 weight / bobot 3
print("12a4".isdigit(), "1234".isdigit())               # False True


# ---------------------------------------------------------------------------
# 3. Rounding
# EN: round(2.5) is 2 and round(3.5) is 4: Python rounds .5 to the even number. In a shop, people expect .5 to
#     go up. With whole numbers there is a trick: add half of the divisor before //. And round only once, at
#     the end: three small roundings can add up to a wrong receipt.
# ID: round(2.5) adalah 2 dan round(3.5) adalah 4: Python membulatkan ,5 ke angka genap. Di toko, orang
#     mengharapkan ,5 naik. Dengan bilangan bulat ada triknya: tambahkan setengah dari pembagi sebelum //. Dan
#     bulatkan hanya satu kali, di akhir: tiga pembulatan kecil bisa menghasilkan struk yang salah.
# ---------------------------------------------------------------------------
print(round(2.5), round(3.5))                           # 2 4
print([(number + 5) // 10 for number in (24, 25, 34, 35)])  # [2, 3, 3, 4]
print(sum(round(price * 0.1) for price in (14, 14, 14)), round(42 * 0.1))  # 3 4


# ---------------------------------------------------------------------------
# 4. Offers
# EN: "Buy 3, get 2 free" makes groups of 5. Count the full groups with //, and look at the rest with %. In
#     the rest, you first pay, and only what goes beyond 3 is free. Write down a small table for 0 to 6 pieces
#     before you write the formula.
# ID: "Beli 3, gratis 2" membuat kelompok berisi 5. Hitung kelompok penuh dengan //, dan lihat sisanya dengan
#     %. Di sisanya, kamu membayar dulu, dan hanya yang lebih dari 3 yang gratis. Tulis tabel kecil untuk 0
#     sampai 6 buah sebelum kamu menulis rumusnya.
# ---------------------------------------------------------------------------
print([(count, count // 5, count % 5) for count in (3, 4, 5, 6, 12)])  # [(3, 0, 3), (4, 0, 4), (5, 1, 0), (6, 1, 1), (12, 2, 2)]


# ---------------------------------------------------------------------------
# 5. Write everything down twice (double-entry bookkeeping)
# EN: Every amount goes to one account and comes from another one. You buy goods with cash: goods +3000, cash
#     -3000. The sum of all accounts is always 0. If it isn't, somebody made a mistake, and you know it the
#     same evening. That is why banks and shops have done it this way for 500 years.
# ID: Setiap jumlah pergi ke satu akun dan berasal dari akun lain. Kamu membeli barang dengan kas: goods
#     +3000, cash -3000. Jumlah semua akun selalu 0. Kalau tidak, ada yang membuat kesalahan, dan kamu tahu di
#     malam yang sama. Itulah sebabnya bank dan toko sudah melakukannya selama 500 tahun.
# ---------------------------------------------------------------------------
books = {"cash": 0, "goods": 0, "owner": 0}
for to, source, amount in [("cash", "owner", 10000), ("goods", "cash", 3000)]:
    books[to] += amount
    books[source] -= amount
print(books, sum(books.values()))                       # {'cash': 7000, 'goods': 3000, 'owner': -10000} 0


# ---------------------------------------------------------------------------
# 6. Which one did I sell? (first in, first out)
# EN: You bought 10 bags for 100 each and 10 bags for 120 each. You sell 12 for 150 each. What is your profit?
#     It depends on which bags you sold! The usual rule: the oldest first. Keep a list of [count, price]. Take
#     from the first entry until it is empty, then remove it.
# ID: Kamu membeli 10 karung seharga 100 dan 10 karung seharga 120. Kamu menjual 12 seharga 150. Berapa
#     keuntunganmu? Tergantung karung mana yang kamu jual! Aturan yang biasa: yang paling lama dulu. Simpan
#     list berisi [count, price]. Ambil dari isi pertama sampai habis, lalu hapus.
# ---------------------------------------------------------------------------
print("oldest first / yang lama dulu:", 12 * 150 - (10 * 100 + 2 * 120))  # oldest first / yang lama dulu: 560
print("newest first / yang baru dulu:", 12 * 150 - (10 * 120 + 2 * 100))  # newest first / yang baru dulu: 400


# ---------------------------------------------------------------------------
# 7. How much to order
# EN: Order often, and you pay for the truck again and again. Order a lot, and your room is full of things
#     that cost money. The sum of both costs looks like a valley. Its lowest point is where both costs are
#     equal. math.isqrt(n) is the root of a whole number, rounded down.
# ID: Pesan sering, dan kamu membayar truk berulang kali. Pesan banyak, dan ruanganmu penuh barang yang
#     menghabiskan uang. Jumlah kedua biaya itu berbentuk seperti lembah. Titik terendahnya ada di tempat
#     kedua biaya itu sama. math.isqrt(n) adalah akar sebuah bilangan bulat, dibulatkan ke bawah.
# ---------------------------------------------------------------------------
for size in (50, 100, 200, 400):
    truck, room = 600 / size * 100, size / 2 * 3
    print(f"{size:>4}  truck {truck:>6.0f}  room {room:>4.0f}  together {truck + room:>6.0f}")
    #   50  truck   1200  room   75  together   1275
    #  100  truck    600  room  150  together    750
    #  200  truck    300  room  300  together    600
    #  400  truck    150  room  600  together    750
print(math.isqrt(50), math.sqrt(50))                    # 7 7.0710678118654755


# ---------------------------------------------------------------------------
# 8. Loans
# EN: There are two kinds of "1.5% per month". Effective: 1.5% of what you still owe, so the interest gets
#     smaller. Flat: 1.5% of the whole loan every month, even if you have paid back nearly everything. The
#     same number, but flat costs much more. Always ask how much you pay altogether.
# ID: Ada dua jenis "1,5% per bulan". Efektif: 1,5% dari sisa utangmu, jadi bunganya makin kecil. Flat: 1,5%
#     dari seluruh pinjaman setiap bulan, bahkan kalau kamu sudah mengembalikan hampir semuanya. Angkanya
#     sama, tapi flat jauh lebih mahal. Selalu tanyakan berapa yang kamu bayar seluruhnya.
# ---------------------------------------------------------------------------
loan, months = 1200000, 12
print("flat:     ", loan * 15 // 1000 * months)         # flat:      216000
print("effective:", sum((loan - paid * loan // months) * 15 // 1000 for paid in range(months)))  # effective: 117000


# ---------------------------------------------------------------------------
# 9. What people write (reconciliation)
# EN: The bank gives you a text that a person typed. A pattern finds the important part. [ -]? means: maybe
#     one space or minus. (\d+) remembers the number, and found[1] gives it back. re.IGNORECASE makes capital
#     letters unimportant. int("0012") removes the zeros, so different ways of writing become equal.
# ID: Bank memberimu teks yang diketik oleh orang. Sebuah pola menemukan bagian yang penting. [ -]? berarti:
#     mungkin satu spasi atau minus. (\d+) mengingat angkanya, dan found[1] memberikannya kembali.
#     re.IGNORECASE membuat huruf besar tidak penting. int("0012") membuang nolnya, jadi cara penulisan yang
#     berbeda menjadi sama.
# ---------------------------------------------------------------------------
for text in ("Room 7 please", "ROOM-007", "roommate"):
    found = re.search(r"room[ -]?(\d+)", text, re.IGNORECASE)
    print(text, "->", int(found[1]) if found else None)
    # Room 7 please -> 7
    # ROOM-007 -> 7
    # roommate -> None


# ---------------------------------------------------------------------------
# 10. Which bills make this sum? (subset sum)
# EN: 120 bills have 2 ** 120 groups: impossible to try them all. But there are only a few different sums!
#     Keep a dictionary: sum -> the best way to reach it. Take one bill after the other, and make new sums
#     from all old ones. Important: don't use the sums that you made with this bill for the same bill again.
# ID: 120 tagihan punya 2 ** 120 kelompok: tidak mungkin mencoba semuanya. Tapi hanya ada sedikit jumlah yang
#     berbeda! Simpan dictionary: jumlah -> cara terbaik untuk mencapainya. Ambil tagihan satu per satu, dan
#     buat jumlah baru dari semua jumlah lama. Penting: jangan memakai jumlah yang kamu buat dengan tagihan
#     ini untuk tagihan yang sama lagi.
# ---------------------------------------------------------------------------
print(len(str(2 ** 120)), "digits / angka")             # 37 digits / angka
sums = {0}
for coin in (5, 5, 20):
    sums = sums | {old + coin for old in sums}
    print(coin, sorted(sums))
    # 5 [0, 5]
    # 5 [0, 5, 10]
    # 20 [0, 5, 10, 20, 25, 30]


# ---------------------------------------------------------------------------
# 11. Costs that you pay only once
# EN: The delivery costs the same for one bag and for 100. So the cheapest price for each product alone can be
#     the wrong answer. With few suppliers, try every group of them: itertools.combinations gives all groups
#     of one size. For a fixed group, the rest is easy: buy every product where it is cheapest in this group.
# ID: Pengiriman harganya sama untuk satu karung dan untuk 100. Jadi harga termurah untuk setiap produk
#     sendiri-sendiri bisa menjadi jawaban yang salah. Dengan sedikit pemasok, coba setiap kelompok:
#     itertools.combinations memberi semua kelompok dengan satu ukuran. Untuk kelompok yang sudah tetap,
#     sisanya mudah: beli setiap produk di tempat yang termurah di kelompok ini.
# ---------------------------------------------------------------------------
print(list(itertools.combinations("ABC", 2)))           # [('A', 'B'), ('A', 'C'), ('B', 'C')]
print(sum(math.comb(12, size) for size in range(13)), "groups / kelompok")  # 4096 groups / kelompok


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - float for money, or round() where people expect .5 to go up.
#     - Rounding every line of the receipt and the sum, too.
#     - Changing a price in the database: old receipts change, too. Store the price in the receipt.
#     - Deleting a wrong entry. In real books you write a second entry that takes it back, so everybody can
#       see what happened.
#     - A tax rate or a discount as a number in the middle of the code. Make it a parameter: it will change.
# ID: - float untuk uang, atau round() padahal orang mengharapkan ,5 naik.
#     - Membulatkan setiap baris struk dan juga jumlahnya.
#     - Mengubah harga di database: struk lama ikut berubah. Simpan harganya di struk.
#     - Menghapus catatan yang salah. Di pembukuan sungguhan, kamu menulis catatan kedua yang membatalkannya,
#       supaya semua orang bisa melihat apa yang terjadi.
#     - Tarif pajak atau diskon sebagai angka di tengah kode. Jadikan parameter: nilainya akan berubah.
# ---------------------------------------------------------------------------
