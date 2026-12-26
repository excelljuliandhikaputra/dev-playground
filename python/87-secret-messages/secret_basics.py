"""
Topic 87 - Secret Messages
Topik 87 - Pesan Rahasia
========================================
EN: Topics covered in this lesson file. Read it before secret_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum secret_exercises_unsolved.py.

    1. Why break codes?                   | Kenapa membongkar sandi?
    2. Moving letters                     | Menggeser huruf
    3. The language gives it away         | Bahasanya membocorkan
    4. A promise in an envelope           | Janji di dalam amplop
    5. A key with several letters         | Kunci dengan beberapa huruf
    6. The perfect secret                 | Rahasia yang sempurna
    7. A secret in public                 | Rahasia di depan umum
    8. Six digits every 30 seconds        | Enam digit setiap 30 detik
    9. Bad luck                           | Keacakan yang buruk
   10. Sharing a secret                   | Membagi sebuah rahasia
   11. Finding the length of the key      | Menemukan panjang kunci
   12. Common mistakes                    | Kesalahan umum

Run this file:  python secret_basics.py
EN: You need Topics 01 to 12. Topic 47 (bits and bytes) helps with Exercises 5 and 7, Topic 55 (discrete math)
    with Exercises 6, 8, and 9. Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12. Topik 47 (bit dan byte) membantu untuk Soal 5 dan 7, Topik 55 (matematika
    diskrit) untuk Soal 6, 8, dan 9. Tidak ada yang perlu diinstal.
"""

import base64
import hashlib
import hmac
import random


# ---------------------------------------------------------------------------
# 1. Why break codes?
# EN: You only understand why modern encryption is built as it is when you have broken an old one. All codes
#     that you break here are hundreds of years old. The rule for real projects: never invent your own
#     encryption, use a well-tested library. Everybody can make a code that they can't break themselves; that
#     says nothing about others.
# ID: Kamu baru mengerti kenapa enkripsi modern dibuat seperti sekarang setelah membongkar yang lama. Semua
#     sandi yang kamu bongkar di sini berumur ratusan tahun. Aturan untuk proyek nyata: jangan pernah
#     menciptakan enkripsi sendiri, pakai library yang sudah teruji. Semua orang bisa membuat sandi yang tidak
#     bisa ia bongkar sendiri; itu tidak berarti apa-apa untuk orang lain.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Moving letters
# EN: Give each letter a number from 0 to 25, add the shift, take % 26, and turn it back into a letter. % 26
#     also does the right thing with negative numbers in Python. isupper() tells whether it was a capital
#     letter.
# ID: Beri setiap huruf nomor dari 0 sampai 25, tambahkan shift, ambil % 26, dan ubah kembali menjadi huruf.
#     Di Python, % 26 juga benar untuk angka negatif. isupper() memberi tahu apakah itu huruf besar.
# ---------------------------------------------------------------------------
alphabet = "abcdefghijklmnopqrstuvwxyz"
print(alphabet.index("y"), (24 + 5) % 26, alphabet[(24 + 5) % 26], (1 - 3) % 26, "K".isupper())  # 24 3 d 24 True


# ---------------------------------------------------------------------------
# 3. The language gives it away
# EN: In Indonesian, almost every fifth letter is an a, and there is hardly any q or x. A code that only moves
#     the letters can't hide this. So give each try points for its frequent letters: the right one looks like
#     a language, the wrong ones like rubbish. max with key returns the first one with the most points.
# ID: Dalam bahasa Indonesia, hampir setiap huruf kelima adalah a, dan hampir tidak ada q atau x. Sandi yang
#     hanya menggeser huruf tidak bisa menyembunyikan ini. Jadi beri setiap percobaan poin untuk huruf-huruf
#     yang sering muncul: yang benar terlihat seperti bahasa, yang salah seperti sampah. max dengan key
#     mengembalikan yang pertama dengan poin terbanyak.
# ---------------------------------------------------------------------------
points = {"a": 191, "i": 77, "q": 1, "z": 1}
print({text: sum(points[letter] for letter in text) for text in ("aia", "qiz")}, max(range(4), key=lambda number: [5, 9, 9, 2][number]))  # {'aia': 459, 'qiz': 79} 1


# ---------------------------------------------------------------------------
# 4. A promise in an envelope (commitment)
# EN: Send the hash first, and the content later. Nobody can read the content from the hash, and you can't
#     find another content with the same hash. The salt is important: without it there are only two possible
#     hashes, "heads" and "tails", and the other one could simply try both.
# ID: Kirim hash-nya dulu, dan isinya nanti. Tidak ada yang bisa membaca isinya dari hash, dan kamu tidak bisa
#     menemukan isi lain dengan hash yang sama. Salt-nya penting: tanpa itu hanya ada dua hash yang mungkin,
#     "heads" dan "tails", dan pihak lain bisa langsung mencoba keduanya.
# ---------------------------------------------------------------------------
promise = hashlib.sha256("heads:k7Qz".encode("utf-8")).hexdigest()
print(promise[:16], len(promise), promise == hashlib.sha256(b"tails:k7Qz").hexdigest())  # 2efb4125da14658d 64 False


# ---------------------------------------------------------------------------
# 5. A key with several letters (Vigenere)
# EN: If every letter gets another shift, the frequent a becomes a different letter each time. For 300 years
#     this was called "the unbreakable code". number % len(key) goes through the key again and again. Be
#     careful with spaces and commas: they stay as they are and don't use up a letter of the key.
# ID: Kalau setiap huruf mendapat shift yang berbeda, huruf a yang sering muncul setiap kali menjadi huruf
#     lain. Selama 300 tahun ini disebut "sandi yang tidak bisa dibongkar". number % len(key) menelusuri
#     kuncinya berulang kali. Hati-hati dengan spasi dan koma: keduanya tetap seperti semula dan tidak
#     menghabiskan huruf kunci.
# ---------------------------------------------------------------------------
key = "abc"
print([key[number % len(key)] for number in range(7)])  # ['a', 'b', 'c', 'a', 'b', 'c', 'a']


# ---------------------------------------------------------------------------
# 6. The perfect secret
# EN: A random key as long as the message, used once: then every message of this length is equally possible,
#     and nobody can find the right one, not even with all computers of the world. But use the key twice, and
#     it cancels out: (a ^ k) ^ (b ^ k) is a ^ b. That is how secret services read messages in the 1940s.
# ID: Kunci acak sepanjang pesannya, dipakai sekali: maka setiap pesan dengan panjang ini sama mungkinnya, dan
#     tidak ada yang bisa menemukan yang benar, bahkan dengan semua komputer di dunia. Tapi pakai kuncinya dua
#     kali, dan kuncinya saling menghapus: (a ^ k) ^ (b ^ k) adalah a ^ b. Begitulah dinas rahasia membaca
#     pesan di tahun 1940-an.
# ---------------------------------------------------------------------------
a, b, k = 65, 90, 201
print((a ^ k) ^ (b ^ k) == a ^ b, bytes([72, 105]), list(b"Hi"), bytes(one ^ 1 for one in b"Hi"))  # True b'Hi' [72, 105] b'Ih'


# ---------------------------------------------------------------------------
# 7. A secret in public (Diffie-Hellman)
# EN: Two people have never met, and everybody can read what they send. How can they agree on a secret? Powers
#     with a rest are easy to calculate, but nobody knows a fast way back. Your browser does this (in a modern
#     form) every time it opens a page with https. pow(base, power, size) keeps the numbers small the whole
#     time; base ** power % size would first need a number with more digits than there are atoms.
#     Diffie-Hellman alone doesn't tell you WHO is on the other side: that is what certificates are for.
# ID: Dua orang belum pernah bertemu, dan semua orang bisa membaca apa yang mereka kirim. Bagaimana mereka
#     bisa menyepakati sebuah rahasia? Pangkat dengan sisa bagi mudah dihitung, tapi tidak ada yang tahu cara
#     cepat untuk membalikkannya. Browser-mu melakukan ini (dalam bentuk modern) setiap kali membuka halaman
#     dengan https. pow(base, power, size) menjaga angkanya tetap kecil sepanjang waktu; base ** power % size
#     pertama-tama butuh angka dengan digit lebih banyak dari jumlah atom. Diffie-Hellman saja tidak memberi
#     tahu SIAPA yang ada di sisi lain: untuk itulah ada sertifikat.
# ---------------------------------------------------------------------------
print(pow(5, 6, 23), 5 ** 6 % 23, pow(pow(5, 6, 23), 15, 23) == pow(pow(5, 15, 23), 6, 23))  # 8 8 True


# ---------------------------------------------------------------------------
# 8. Six digits every 30 seconds (TOTP)
# EN: Your phone and the website both know a secret (it was in the QR code) and what time it is. That is
#     enough: both calculate an HMAC of the number of the current half minute, and take six digits from it.
#     The code works without internet, and somebody who sees it can't use it a minute later. to_bytes and
#     int.from_bytes change between a number and its bytes; "big" = largest byte first. zfill adds zeros at
#     the beginning.
# ID: Ponselmu dan situsnya sama-sama tahu sebuah rahasia (tadi ada di QR code) dan jam berapa sekarang. Itu
#     cukup: keduanya menghitung HMAC dari nomor setengah menit saat ini, dan mengambil enam digit darinya.
#     Kodenya berfungsi tanpa internet, dan orang yang melihatnya tidak bisa memakainya semenit kemudian.
#     to_bytes dan int.from_bytes mengubah antara angka dan byte-nya; "big" = byte terbesar dulu. zfill
#     menambahkan nol di depan.
# ---------------------------------------------------------------------------
print(base64.b32decode("JBSWY3DP"), (258).to_bytes(4, "big"), int.from_bytes(b"\x01\x02", "big"), "42".zfill(6), -10 % 8)  # b'Hello' b'\x00\x00\x01\x02' 258 000042 6
print(len(hmac.new(b"key", b"message", "sha1").digest()), 1_800_000_029 // 30 == 1_800_000_001 // 30)  # 20 True


# ---------------------------------------------------------------------------
# 9. Bad luck
# EN: random is made for games and simulations. Whoever sees enough of its numbers can calculate all the next
#     ones. For passwords, keys, and lotteries there is the module secrets, or random.SystemRandom(), which
#     take their luck from the operating system. pow(x, -1, size) is the number that undoes a multiplication
#     by x (Topic 55).
# ID: random dibuat untuk game dan simulasi. Siapa yang melihat cukup banyak angkanya bisa menghitung semua
#     yang berikutnya. Untuk password, kunci, dan lotre ada modul secrets, atau random.SystemRandom(), yang
#     mengambil keacakannya dari sistem operasi. pow(x, -1, size) adalah angka yang membatalkan perkalian
#     dengan x (Topik 55).
# ---------------------------------------------------------------------------
back = pow(3, -1, 101)
print(back, 3 * back % 101, 12 * back % 101, 1 <= random.SystemRandom().randrange(1, 7) <= 6)  # 34 1 4 True


# ---------------------------------------------------------------------------
# 10. Sharing a secret
# EN: Through two points there is exactly one straight line, but through one point there are endlessly many.
#     So hide the secret as the height of a line at x = 0, and give everybody one point: one person alone
#     knows nothing, two together know everything. With a curve (x ** 2) you need three. Banks and backup
#     systems share their most important keys in this way.
# ID: Melalui dua titik ada tepat satu garis lurus, tapi melalui satu titik ada tak terhingga banyaknya. Jadi
#     sembunyikan rahasianya sebagai tinggi garis di x = 0, dan beri setiap orang satu titik: satu orang
#     sendirian tidak tahu apa-apa, dua orang bersama tahu semuanya. Dengan kurva (x ** 2) kamu butuh tiga.
#     Bank dan sistem backup membagi kunci terpentingnya dengan cara ini.
# ---------------------------------------------------------------------------
def line(x):
    return (2 + 8 * x) % 17


print([(x, line(x)) for x in (1, 2, 3)], "secret / rahasia:", line(0))  # [(1, 10), (2, 1), (3, 9)] secret / rahasia: 2


# ---------------------------------------------------------------------------
# 11. Finding the length of the key
# EN: If the key has 3 letters, then letters 0, 3, 6, ... all have the same shift. text[0::3] takes exactly
#     these. Every such part is a simple Caesar code. For a wrong length the parts are a mix and don't look
#     like a language, not even with their best shift. A longer key always gets a few more points, because it
#     can choose more freely: so don't take the best one, but the shortest that is almost as good as the best
#     one.
# ID: Kalau kuncinya punya 3 huruf, maka huruf 0, 3, 6, ... semuanya punya shift yang sama. text[0::3]
#     mengambil tepat yang ini. Setiap bagian seperti itu adalah sandi Caesar biasa. Untuk panjang yang salah,
#     bagian-bagiannya campuran dan tidak terlihat seperti bahasa, bahkan dengan shift terbaiknya. Kunci yang
#     lebih panjang selalu mendapat sedikit lebih banyak poin, karena bisa memilih lebih bebas: jadi jangan
#     ambil yang terbaik, tapi yang terpendek yang hampir sebagus yang terbaik.
# ---------------------------------------------------------------------------
print(["abcabcab"[start::3] for start in range(3)], next(number for number in (70, 97, 99, 100) if number >= 0.95 * 100))  # ['aaa', 'bbb', 'cc'] 97


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Using your own encryption in a real project.
#     - Using random for passwords or keys.
#     - Using the same key twice where it may only be used once.
#     - Writing a key into the code and pushing it to GitHub (Topic 67).
#     - Trying a code on messages of other people. Practice with your own texts.
# ID: - Memakai enkripsi buatan sendiri di proyek nyata.
#     - Memakai random untuk password atau kunci.
#     - Memakai kunci yang sama dua kali, padahal hanya boleh sekali.
#     - Menulis kunci di dalam kode dan mem-push-nya ke GitHub (Topik 67).
#     - Mencobanya pada pesan orang lain. Berlatihlah dengan teksmu sendiri.
# ---------------------------------------------------------------------------
