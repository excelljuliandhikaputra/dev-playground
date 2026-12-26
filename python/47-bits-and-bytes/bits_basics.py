"""
Topic 47 - Bits and Bytes
Topik 47 - Bit dan Byte
=======================
EN: Topics covered in this lesson file. Read it before bits_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum bits_exercises_unsolved.py.

    1. Counting with two digits            | Menghitung dengan dua digit
    2. Other bases, and hex                | Basis lain, dan hex
    3. Bits as switches                    | Bit sebagai saklar
    4. Bytes                               | Byte
    5. Negative numbers                    | Bilangan negatif
    6. Why 0.1 + 0.2 is not 0.3            | Kenapa 0.1 + 0.2 bukan 0.3
    7. Text is numbers too                 | Teks juga angka
    8. A file is only a row of bytes       | File hanyalah deretan byte
    9. Saying it shorter                   | Menuliskannya lebih pendek
   10. Common mistakes                     | Kesalahan umum

Run this file:  python bits_basics.py
EN: Only plain Python. You need Topic 12, and Topic 38 (heap) for Exercise 10.
ID: Hanya Python biasa. Kamu butuh Topik 12, dan Topik 38 (heap) untuk Soal 10.
"""

import heapq
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Counting with two digits
# EN: In 352 the places are worth 100, 10 and 1. In binary every place is worth twice as much as the one to
#     its right: ... 8, 4, 2, 1. So 1101 is 8 + 4 + 0 + 1 = 13. Back again: divide by 2 and write down the
#     remainder, until nothing is left. The first remainder is the LAST digit.
# ID: Di 352, nilai tempatnya 100, 10, dan 1. Di biner, setiap tempat bernilai dua kali tempat di sebelah
#     kanannya: ... 8, 4, 2, 1. Jadi 1101 adalah 8 + 4 + 0 + 1 = 13. Sebaliknya: bagi dengan 2 dan catat
#     sisanya, sampai habis. Sisa yang pertama adalah digit TERAKHIR.
# ---------------------------------------------------------------------------
print(8 + 4 + 0 + 1, 0b1101, bin(13), f"{13:08b}")      # 13 13 0b1101 00001101
number = 13
while number > 0:
    print(number, "remainder / sisa", number % 2)
    # 13 remainder / sisa 1
    # 6 remainder / sisa 0
    # 3 remainder / sisa 1
    # 1 remainder / sisa 1
    number //= 2


# ---------------------------------------------------------------------------
# 2. Other bases, and hex
# EN: Binary numbers get long. Hex (base 16) uses the digits 0-9 and a-f (10 to 15), and one hex digit is
#     exactly 4 bits. That is why you see it in colors (#1e90ff), memory addresses and git commits. To read a
#     number in any base, go from left to right: everything so far times the base, plus the new digit. This
#     works for base 10 too.
# ID: Bilangan biner cepat jadi panjang. Hex (basis 16) memakai digit 0-9 dan a-f (10 sampai 15), dan satu
#     digit hex tepat 4 bit. Karena itu kamu melihatnya di warna (#1e90ff), alamat memori, dan commit git.
#     Untuk membaca angka di basis apa pun, jalan dari kiri ke kanan: semua yang sudah ada dikali basisnya,
#     ditambah digit baru. Ini juga berlaku untuk basis 10.
# ---------------------------------------------------------------------------
print(0xff, hex(255), f"{0x1e:08b}")                    # 255 0xff 00011110
total = 0
for digit in "352":
    total = total * 10 + "0123456789".index(digit)
    print(total, end=" ")
print()                                                 # 


# ---------------------------------------------------------------------------
# 3. Bits as switches
# EN: One number can hold many yes/no answers, one per bit. The operators look at every bit on its own:
#         a & b   1 where both are 1            is this switch on?       settings & 4
#         a | b   1 where at least one is 1     switch it on             settings | 4
#         a ^ b   1 where they are different    turn it over             settings ^ 4
#     XOR (^) twice with the same number gives the original again. (This is NOT a safe way to keep a secret
#     with a short key!)
# ID: Satu angka bisa menyimpan banyak jawaban ya/tidak, satu per bit. Operatornya melihat setiap bit sendiri-sendiri:
#         a & b   1 kalau keduanya 1            apakah saklarnya menyala?  settings & 4
#         a | b   1 kalau minimal satu 1        nyalakan                   settings | 4
#         a ^ b   1 kalau keduanya berbeda      balikkan                   settings ^ 4
#     XOR (^) dua kali dengan angka yang sama menghasilkan nilai asli. (Dengan key yang pendek, ini BUKAN cara
#     aman menyimpan rahasia!)
# ---------------------------------------------------------------------------
print(f"{0b1100 & 0b1010:04b} {0b1100 | 0b1010:04b} {0b1100 ^ 0b1010:04b}")  # 1000 1110 0110
print(9 & 8, 9 & 4, bool(9 & 8), bool(9 & 4))           # 8 0 True False
print(77 ^ 25, 77 ^ 25 ^ 25)                            # 84 77


# ---------------------------------------------------------------------------
# 4. Bytes
# EN: 8 bits are one byte, so a byte is a number from 0 to 255. In Python, bytes is a row of such numbers. It
#     looks like text with a b in front, but a loop or an index gives numbers. bytes([...]) builds it from
#     numbers, bytes(3) gives three zeros, + joins, * repeats. A slice is bytes again.
# ID: 8 bit adalah satu byte, jadi sebuah byte adalah angka 0 sampai 255. Di Python, bytes adalah deretan
#     angka seperti itu. Tampilannya seperti teks dengan b di depan, tapi loop atau index memberi angka.
#     bytes([...]) membuatnya dari angka, bytes(3) memberi tiga nol, + menyambung, * mengulang. Potongannya
#     (slice) tetap bytes.
# ---------------------------------------------------------------------------
data = b"Hi!"
print(data[0], list(data), data[0:1])                   # 72 [72, 105, 33] b'H'
print(bytes([72, 105]), bytes(3), b"ab" + b"c" * 3)     # b'Hi' b'\x00\x00\x00' b'abccc'


# ---------------------------------------------------------------------------
# 5. Negative numbers
# EN: Memory has no minus sign. With 8 bits, the first place simply counts as -128 instead of 128. All others
#     stay positive. So 11111111 is -128 + 127 = -1. This is two's complement. The largest number is 127, and
#     in many languages (Java, C) 127 + 1 then becomes -128: an overflow. Python's own int grows as needed,
#     but NumPy's int8 has exactly this limit.
# ID: Memori tidak punya tanda minus. Dengan 8 bit, tempat pertama dihitung -128, bukan 128. Yang lain tetap
#     positif. Jadi 11111111 adalah -128 + 127 = -1. Inilah two's complement. Angka terbesarnya 127, dan di
#     banyak bahasa (Java, C) 127 + 1 lalu menjadi -128: overflow. int milik Python membesar sesuai kebutuhan,
#     tapi int8 di NumPy punya batas yang persis ini.
# ---------------------------------------------------------------------------
print((-1).to_bytes(1, "big", signed=True), int.from_bytes(b"\x80", "big", signed=True))  # b'\xff' -128
print(-128 + 64 + 32 + 16 + 8 + 4 + 2 + 1)              # -1


# ---------------------------------------------------------------------------
# 6. Why 0.1 + 0.2 is not 0.3
# EN: After the binary point, the places are worth 1/2, 1/4, 1/8 ... 0.75 fits exactly (1/2 + 1/4). But 0.1
#     never ends in binary, just like 1/3 never ends in decimal. The computer cuts it off after 53 digits, and
#     the small mistakes add up. So never compare floats with ==, and count money in whole rupiah or cents.
# ID: Setelah koma biner, nilai tempatnya 1/2, 1/4, 1/8 ... 0.75 pas (1/2 + 1/4). Tapi 0.1 tidak pernah
#     selesai di biner, sama seperti 1/3 tidak pernah selesai di desimal. Komputer memotongnya setelah 53
#     digit, dan kesalahan kecilnya menumpuk. Jadi jangan bandingkan float dengan ==, dan hitung uang dalam
#     rupiah utuh atau sen.
# ---------------------------------------------------------------------------
print((0.75).as_integer_ratio(), f"{0.1:.20f}")         # (3, 4) 0.10000000000000000555
print(0.1 + 0.2 == 0.3, 0.5 + 0.25 == 0.75, 0.1 + 0.1 + 0.1)  # False True 0.30000000000000004


# ---------------------------------------------------------------------------
# 7. Text is numbers too
# EN: Every character in the world has a number: ord() shows it, chr() goes back. UTF-8 decides how the number
#     becomes bytes. Small numbers (English letters) need 1 byte, others 2 to 4. The first byte says how many
#     follow: 110xxxxx means two in total, 1110xxxx three, 11110xxx four. Every following byte starts with 10.
#     The x are the bits of the number: code % 64 gives the last 6 of them, code // 64 the rest. Reading with
#     the wrong table gives the famous garbage of the last line. So always write encoding="utf-8" when you
#     open a file.
# ID: Setiap karakter di dunia punya nomor: ord() menampilkannya, chr() mengembalikannya. UTF-8 menentukan
#     bagaimana nomor itu menjadi byte. Nomor kecil (huruf Latin biasa) butuh 1 byte, yang lain 2 sampai 4.
#     Byte pertama memberi tahu jumlahnya: 110xxxxx berarti total dua, 1110xxxx tiga, 11110xxx empat. Setiap
#     byte lanjutan diawali 10. x adalah bit dari nomornya: code % 64 memberi 6 bit terakhir, code // 64
#     sisanya. Membaca dengan tabel yang salah menghasilkan teks kacau seperti di baris terakhir. Jadi selalu
#     tulis encoding="utf-8" saat membuka file.
# ---------------------------------------------------------------------------
print(ord("A"), chr(66), ord("é"), f"{ord('é'):b}")     # 65 B 233 11101001
print([f"{byte:08b}" for byte in "é".encode("utf-8")], 233 // 64, 233 % 64)  # ['11000011', '10101001'] 3 41
print(len("nasi"), len("nasi".encode("utf-8")), len("😀"), len("😀".encode("utf-8")))  # 4 4 1 4
print("café".encode("utf-8").decode("latin-1"))         # cafÃ©


# ---------------------------------------------------------------------------
# 8. A file is only a row of bytes
# EN: The name .png or .pdf means little. Programs look at the first bytes: PNG files start with 137 80 78 71,
#     zip files (and .docx!) with "PK". A number larger than 255 needs several bytes. "little" puts the small
#     part first, "big" the large part. If you mix them up, you read nonsense. path.write_bytes(data) and
#     path.read_bytes() work with raw bytes. Path(__file__).with_name("x.bin") is the file x.bin next to this
#     program.
# ID: Nama .png atau .pdf tidak banyak berarti. Program melihat byte pertamanya: file PNG diawali 137 80 78
#     71, file zip (dan .docx!) diawali "PK". Angka yang lebih besar dari 255 butuh beberapa byte. "little"
#     menaruh bagian kecil di depan, "big" bagian besarnya. Kalau tertukar, hasilnya ngawur.
#     path.write_bytes(data) dan path.read_bytes() bekerja dengan byte mentah.
#     Path(__file__).with_name("x.bin") adalah file x.bin di sebelah program ini.
# ---------------------------------------------------------------------------
print(list((1000).to_bytes(4, "little")), list((1000).to_bytes(4, "big")))  # [232, 3, 0, 0] [0, 0, 3, 232]
print(int.from_bytes(bytes([232, 3, 0, 0]), "little"), int.from_bytes(bytes([232, 3, 0, 0]), "big"))  # 1000 3892510720
file = Path(__file__).with_name("lesson_demo.bin")
file.write_bytes(b"PK" + bytes([1, 2]))
print(file.read_bytes(), file.stat().st_size)           # b'PK\x01\x02' 4
file.unlink()

# EN: Some formats fill every row up until its length can be divided by 4. -length % 4 is exactly the missing number.
# ID: Beberapa format menambah setiap baris sampai panjangnya habis dibagi 4. -length % 4 adalah persis jumlah
#     yang kurang.
print([(length, -length % 4) for length in (3, 4, 6, 9)])  # [(3, 1), (4, 0), (6, 2), (9, 3)]


# ---------------------------------------------------------------------------
# 9. Saying it shorter
# EN: Two old ideas are still inside every zip and png file:
#     - Count repetitions: "aaaaaaab" is "7 a, 1 b". Good for drawings, bad for text: without repetitions it
#       gets LARGER.
#     - Short codes for frequent letters. In "banana", with a = 0, n = 10, b = 11, the text needs 9 bits
#       instead of 48. No code may be the beginning of another, otherwise nobody knows where a letter ends.
#       Huffman finds the best codes: always join the two rarest groups. A heap gives you the smallest item
#       again and again. heapq.heapify(list) turns a list into a heap.
#     Random data can't be compressed at all. If a file is already a zip or a jpg, zipping it again brings nothing.
# ID: Dua ide lama masih ada di setiap file zip dan png:
#     - Hitung pengulangan: "aaaaaaab" adalah "7 a, 1 b". Bagus untuk gambar sederhana, buruk untuk teks:
#       tanpa pengulangan hasilnya LEBIH BESAR.
#     - Kode pendek untuk huruf yang sering muncul. Di "banana", dengan a = 0, n = 10, b = 11, teksnya butuh 9
#       bit, bukan 48. Tidak boleh ada kode yang menjadi awal kode lain, karena nanti tidak ada yang tahu di
#       mana sebuah huruf berakhir. Huffman menemukan kode terbaik: selalu gabungkan dua kelompok yang paling
#       jarang. Heap memberimu item terkecil berulang-ulang. heapq.heapify(list) mengubah list menjadi heap.
#     Data acak tidak bisa dikompres sama sekali. Kalau sebuah file sudah berupa zip atau jpg, men-zip lagi
#     tidak ada gunanya.
# ---------------------------------------------------------------------------
codes = {"a": "0", "n": "10", "b": "11"}
secret = "".join(codes[letter] for letter in "banana")
print(secret, len(secret), "of", len("banana") * 8, "bits")  # 110100100 9 of 48 bits
groups = [(3, "a"), (1, "b"), (2, "n")]
heapq.heapify(groups)
print(heapq.heappop(groups), heapq.heappop(groups))     # (1, 'b') (2, 'n')


# ---------------------------------------------------------------------------
# 10. Common mistakes
# EN: - number & 4 == 4 means number & (4 == 4) in some languages. In Python it works as you hope, but write
#     the brackets anyway.
#     - 2 ^ 3 is XOR (1), not "2 to the power of 3". That is 2 ** 3.
#     - data[0] of bytes is a number, data[0:1] is bytes.
#     - Joining text and bytes: "a" + b"b" is a TypeError. Decide where the border is: decode when you read,
#       encode when you write.
#     - Counting len(text) as the size of the file. Only the encoded bytes tell you the size.
# ID: - number & 4 == 4 berarti number & (4 == 4) di beberapa bahasa. Di Python hasilnya sesuai harapan, tapi
#     tetap tulis tanda kurungnya.
#     - 2 ^ 3 adalah XOR (1), bukan "2 pangkat 3". Pangkat ditulis 2 ** 3.
#     - data[0] dari bytes adalah angka, data[0:1] adalah bytes.
#     - Menyambung teks dan bytes: "a" + b"b" menghasilkan TypeError. Tentukan batasnya: decode saat membaca,
#       encode saat menulis.
#     - Menganggap len(text) sebagai ukuran file. Hanya byte hasil encode yang menunjukkan ukurannya.
# ---------------------------------------------------------------------------
print(2 ^ 3, 2 ** 3, 6 & 4 == 4)                        # 1 8 True
