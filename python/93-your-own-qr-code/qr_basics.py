"""
Topic 93 - Your Own QR Code
Topik 93 - QR Code Buatanmu Sendiri
========================================
EN: Topics covered in this lesson file. Read it before qr_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum qr_exercises_unsolved.py.

    1. What is in the square?             | Apa isi persegi itu?
    2. Which size?                        | Ukuran yang mana?
    3. From text to numbers               | Dari teks ke angka
    4. Arithmetic in one byte             | Berhitung di dalam satu byte
    5. Why a scratched code still works   | Kenapa kode yang tergores tetap terbaca
    6. Long division                      | Pembagian bersusun
    7. The eyes                           | Matanya
    8. The way of the bits                | Jalannya bit
    9. The mask                           | Mask
   10. Choosing the best one              | Memilih yang terbaik
   11. The label, and strangers' codes    | Labelnya, dan kode dari orang asing
   12. Common mistakes                    | Kesalahan umum

Run this file:  python qr_basics.py
EN: You need Topics 01 to 12, and Topic 47 (bits and bytes). Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 47 (bit dan byte). Tidak ada yang perlu diinstal.
"""


# ---------------------------------------------------------------------------
# 1. What is in the square?
# EN: A QR code is a text, written with black and white cells. Some cells are always the same: three large
#     eyes, so that the camera finds the code and knows what is up, a small target against distortion, and two
#     dotted lines for counting the cells. A few cells are a label. Everything else is data. In this topic you
#     build one that your phone can really read.
# ID: QR code adalah teks yang ditulis dengan sel hitam dan putih. Sebagian sel selalu sama: tiga mata besar,
#     supaya kamera menemukan kodenya dan tahu mana atasnya, satu sasaran kecil untuk melawan distorsi, dan
#     dua garis putus-putus untuk menghitung sel. Beberapa sel adalah label. Sisanya adalah data. Di topik ini
#     kamu membuat QR code yang benar-benar bisa dibaca ponselmu.
# ---------------------------------------------------------------------------
eye = ["#######", "#     #", "# ### #", "# ### #", "# ### #", "#     #", "#######"]
print("\n".join(eye))


# ---------------------------------------------------------------------------
# 2. Which size?
# EN: There are 40 sizes, called versions. Version 1 has 21 x 21 cells, and each further version has 4 more.
#     We use versions 1 to 5. What counts is the number of bytes, not of letters: an emoji needs four of them
#     (Topic 47).
# ID: Ada 40 ukuran, disebut versi. Versi 1 punya 21 x 21 sel, dan setiap versi berikutnya punya 4 lebih
#     banyak. Kita memakai versi 1 sampai 5. Yang dihitung adalah jumlah byte, bukan huruf: satu emoji butuh
#     empat byte (Topik 47).
# ---------------------------------------------------------------------------
print([17 + 4 * version for version in range(1, 6)], len("kopi ☕"), len("kopi ☕".encode("utf-8")))  # [21, 25, 29, 33, 37] 6 8


# ---------------------------------------------------------------------------
# 3. From text to numbers
# EN: First comes a sign for the kind of data (0100 = bytes), then the length, then the text. These 4 + 8 bits
#     push everything half a byte to the right, so it's easiest to build one long text of bits and to cut it
#     afterwards. Empty space is filled with 236 and 17 in turn: their bits look mixed.
# ID: Pertama datang tanda untuk jenis datanya (0100 = byte), lalu panjangnya, lalu teksnya. 4 + 8 bit ini
#     menggeser semuanya setengah byte ke kanan, jadi paling mudah membangun satu teks bit yang panjang lalu
#     memotongnya. Tempat kosong diisi 236 dan 17 bergantian: bit-bitnya terlihat bercampur.
# ---------------------------------------------------------------------------
bits = "0100" + f"{2:08b}" + "0000"
print(bits, [int(bits[place:place + 8], 2) for place in range(0, len(bits), 8)], f"{236:08b} {17:08b}")  # 0100000000100000 [64, 32] 11101100 00010001


# ---------------------------------------------------------------------------
# 4. Arithmetic in one byte
# EN: The next step needs an arithmetic in which every result fits into one byte and in which you can always
#     divide. Plus is ^ (so plus and minus are the same!). Doubling is normal, but if the result is larger
#     than 255, ^ 285 brings it back. Every multiplication is made of doubling and adding: 5 times a is a + 4
#     times a, because 5 is 101 in bits.
# ID: Langkah berikutnya butuh aritmetika yang setiap hasilnya muat di satu byte dan yang selalu bisa membagi.
#     Tambah adalah ^ (jadi tambah dan kurang itu sama!). Menggandakan itu biasa, tapi kalau hasilnya lebih
#     besar dari 255, ^ 285 mengembalikannya. Setiap perkalian tersusun dari menggandakan dan menambah: 5 kali
#     a adalah a + 4 kali a, karena 5 adalah 101 dalam bit.
# ---------------------------------------------------------------------------
number = 100
for _ in range(3):
    number = number * 2
    if number > 255:
        number ^= 285
    print(number)
    # 200
    # 141
    # 7
print(5 & 1, 5 >> 1, 7 ^ 7)                             # 1 2 0


# ---------------------------------------------------------------------------
# 5. Why a scratched code still works
# EN: A simple trick first: add one number at the end so that the sum can be divided by 10. If one digit is
#     wrong, you notice. The check numbers of a QR code can do more: with them, the reader not only notices
#     mistakes but also finds the place and repairs them. We use the lowest level, which survives damage of
#     about 7 % of the code; the highest level survives about 30 %. That is why there can be a logo in the
#     middle. The same idea (Reed-Solomon) also protects CDs.
# ID: Trik sederhana dulu: tambahkan satu angka di akhir supaya jumlahnya habis dibagi 10. Kalau satu digit
#     salah, kamu tahu. Angka pemeriksa di QR code bisa lebih dari itu: dengannya, pembaca tidak hanya tahu
#     ada kesalahan, tapi juga menemukan tempatnya dan memperbaikinya. Kita memakai tingkat terendah, yang
#     tahan kerusakan sekitar 7 % dari kodenya; tingkat tertinggi tahan sekitar 30 %. Karena itu boleh ada
#     logo di tengahnya. Ide yang sama (Reed-Solomon) juga melindungi CD.
# ---------------------------------------------------------------------------
digits = [4, 7, 1]
print(digits + [-sum(digits) % 10], sum([4, 7, 1, 8]) % 10, sum([4, 9, 1, 8]) % 10)  # [4, 7, 1, 8] 0 2


# ---------------------------------------------------------------------------
# 6. Long division
# EN: The numbers of the text are divided by a list of numbers that everybody knows, and the rest is written
#     behind them. It works like long division at school, without carrying: look at the first number, take
#     away that many times the divisor, move one place to the right. Here it is with normal numbers and the
#     divisor [1, 3, 2].
# ID: Angka-angka teksnya dibagi dengan sebuah list angka yang diketahui semua orang, dan sisanya ditulis di
#     belakangnya. Caranya seperti pembagian bersusun di sekolah, tanpa menyimpan: lihat angka pertama, ambil
#     pembaginya sebanyak itu, geser satu tempat ke kanan. Ini contohnya dengan angka biasa dan pembagi [1, 3,
#     2].
# ---------------------------------------------------------------------------
rest = [2, 5, 0, 0]
for place in range(2):
    first = rest[place]
    for step, factor in enumerate([1, 3, 2]):
        rest[place + step] -= first * factor
    print(rest)
    # [0, -1, -4, 0]
    # [0, 0, -1, 2]


# ---------------------------------------------------------------------------
# 7. The eyes
# EN: A square ring around a middle has a simple formula: the distance is the larger one of the two steps,
#     max(abs(rows), abs(columns)). Every cell with the same distance has the same colour. The outermost white
#     ring of an eye doesn't fit into the grid completely, so be careful with places outside of it: grid[-1]
#     is no error in Python, but the last row.
# ID: Cincin persegi di sekeliling sebuah titik tengah punya rumus sederhana: jaraknya adalah yang terbesar
#     dari kedua langkah, max(abs(baris), abs(kolom)). Setiap sel dengan jarak yang sama punya warna yang
#     sama. Cincin putih terluar dari sebuah mata tidak muat seluruhnya di grid, jadi hati-hati dengan tempat
#     di luarnya: grid[-1] bukan error di Python, tapi baris terakhir.
# ---------------------------------------------------------------------------
for row in range(5):
    print([max(abs(row - 2), abs(column - 2)) for column in range(5)])


# ---------------------------------------------------------------------------
# 8. The way of the bits
# EN: The bits begin at the bottom right and climb up in a strip that is two cells wide, then come down in the
#     next strip, and so on. Cells that are already used are skipped. Column 6 is a dotted line, so the strips
#     jump over it.
# ID: Bit-bitnya mulai di kanan bawah dan naik di jalur selebar dua sel, lalu turun di jalur berikutnya, dan
#     seterusnya. Sel yang sudah dipakai dilewati. Kolom 6 adalah garis putus-putus, jadi jalurnya
#     melompatinya.
# ---------------------------------------------------------------------------
print([(row, column) for row in (2, 1, 0) for column in (8, 7)])  # [(2, 8), (2, 7), (1, 8), (1, 7), (0, 8), (0, 7)]
print([(row, column) for row in (0, 1, 2) for column in (5, 4)])  # [(0, 5), (0, 4), (1, 5), (1, 4), (2, 5), (2, 4)]


# ---------------------------------------------------------------------------
# 9. The mask
# EN: A text with many equal letters would give stripes and large areas, and somewhere there could be a
#     pattern that looks like an eye. So a regular pattern turns some of the data cells around. Doing it twice
#     gives the original back, and exactly that is what the reader does. The standard has eight patterns, we
#     use the first four.
# ID: Teks dengan banyak huruf yang sama akan menghasilkan garis dan area besar, dan di suatu tempat bisa ada
#     pola yang mirip mata. Jadi sebuah pola teratur membalik sebagian sel data. Melakukannya dua kali
#     mengembalikan yang asli, dan persis itulah yang dilakukan pembacanya. Standarnya punya delapan pola,
#     kita memakai empat yang pertama.
# ---------------------------------------------------------------------------
row = [1, 1, 1, 1, 1, 1]
masked = [1 - cell if column % 3 == 0 else cell for column, cell in enumerate(row)]
print(masked, [1 - cell if column % 3 == 0 else cell for column, cell in enumerate(masked)])  # [0, 1, 1, 0, 1, 1] [1, 1, 1, 1, 1, 1]


# ---------------------------------------------------------------------------
# 10. Choosing the best one
# EN: Try every mask, give minus points for everything that is hard to read, and take the one with the fewest.
#     The standard has four rules; we use the two most important ones, long lines and squares of one colour.
#     The reader doesn't care how you chose, it only reads the number of the mask. Columns are easy to get:
#     zip(*grid) turns the grid around.
# ID: Coba setiap mask, beri poin minus untuk semua yang sulit dibaca, dan ambil yang paling sedikit.
#     Standarnya punya empat aturan; kita memakai dua yang paling penting, garis panjang dan persegi satu
#     warna. Pembacanya tidak peduli bagaimana kamu memilih, ia hanya membaca nomor mask-nya. Kolom mudah
#     didapat: zip(*grid) memutar grid-nya.
# ---------------------------------------------------------------------------
grid = [[1, 0], [1, 1]]
print(list(zip(*grid)), min([[3, 3], [1, 0]], key=sum))  # [(1, 1), (0, 1)] [1, 0]


# ---------------------------------------------------------------------------
# 11. The label, and strangers' codes
# EN: Before the reader can read anything, it must know the level and the mask. These 5 bits are so important
#     that they get 10 check bits and are written twice. And now you know everything that is in a QR code: a
#     text. It isn't safe because it looks technical. Somebody can stick their own code over a real one, so
#     look at the address before you open it, and at the name before you pay.
# ID: Sebelum pembacanya bisa membaca apa pun, ia harus tahu tingkat dan mask-nya. 5 bit ini begitu penting
#     sehingga mendapat 10 bit pemeriksa dan ditulis dua kali. Dan sekarang kamu tahu semua isi QR code:
#     sebuah teks. Ia tidak aman hanya karena terlihat teknis. Orang bisa menempelkan kodenya sendiri di atas
#     kode yang asli, jadi lihat alamatnya sebelum membuka, dan namanya sebelum membayar.
# ---------------------------------------------------------------------------
print("".join(str(int(a) ^ int(b)) for a, b in zip("01000", "10101")))  # 11101


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - No white border: the code needs 4 empty cells on every side.
#     - Light cells on a dark ground: not every reader can do that.
#     - Counting letters instead of bytes.
#     - Mixing up row and column: grid[row][column], and the first bit is at the bottom right.
#     - Printing it without scanning it first.
# ID: - Tanpa tepi putih: kodenya butuh 4 sel kosong di setiap sisi.
#     - Sel terang di atas latar gelap: tidak semua pembaca bisa.
#     - Menghitung huruf, bukan byte.
#     - Tertukar antara baris dan kolom: grid[row][column], dan bit pertama ada di kanan bawah.
#     - Mencetaknya tanpa memindainya dulu.
# ---------------------------------------------------------------------------
