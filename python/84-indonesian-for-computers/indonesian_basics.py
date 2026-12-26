"""
Topic 84 - Indonesian for Computers
Topik 84 - Bahasa Indonesia untuk Komputer
========================================
EN: Topics covered in this lesson file. Read it before indonesian_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum indonesian_exercises_unsolved.py.

    1. Why your own language?             | Kenapa bahasamu sendiri?
    2. Replace with a function            | Mengganti dengan fungsi
    3. di, ke, and di-                    | di, ke, dan di-
    4. How people write money             | Cara orang menulis uang
    5. Where does a sentence end?         | Di mana kalimat berakhir?
    6. Sounds, not letters                | Bunyi, bukan huruf
    7. Numbers as words                   | Angka sebagai kata
    8. And back again                     | Dan kembali lagi
    9. The prefix that eats letters       | Awalan yang memakan huruf
   10. Back to the root                   | Kembali ke kata dasar
   11. Which language is this?            | Bahasa apa ini?
   12. Common mistakes                    | Kesalahan umum

Run this file:  python indonesian_basics.py
EN: You need Topic 39 (regular expressions). It helps with Topic 33 (sentiment reader) and Topic 68 (search
    engine). The rules here are simplified: a real language always has exceptions.
ID: Kamu butuh Topik 39 (regular expression). Ini membantu untuk Topik 33 (pembaca sentimen) dan Topik 68
    (mesin pencari). Aturan di sini disederhanakan: bahasa yang sebenarnya selalu punya pengecualian.
"""

import re


# ---------------------------------------------------------------------------
# 1. Why your own language?
# EN: Most tools for texts were made for English first. An English program doesn't know that "membacakan",
#     "dibaca", and "pembaca" belong to "baca", or that "anak2" means "anak-anak". If your program understands
#     this, a search finds more, and a sentiment model needs fewer examples. And you have an advantage here:
#     you hear at once when a result is wrong.
# ID: Kebanyakan alat untuk teks awalnya dibuat untuk bahasa Inggris. Program bahasa Inggris tidak tahu bahwa
#     "membacakan", "dibaca", dan "pembaca" berasal dari "baca", atau bahwa "anak2" berarti "anak-anak". Kalau
#     programmu memahami ini, pencarian menemukan lebih banyak, dan model sentimen butuh lebih sedikit contoh.
#     Dan di sini kamu punya kelebihan: kamu langsung tahu kalau hasilnya salah.
# ---------------------------------------------------------------------------
print([word for word in ("membacakan", "dibaca", "pembaca", "bacaan", "tulisan") if "baca" in word])  # ['membacakan', 'dibaca', 'pembaca', 'bacaan']


# ---------------------------------------------------------------------------
# 2. Replace with a function
# EN: re.sub can get a function instead of a text. The function gets the match and returns what should stand
#     there. found[0] is the whole match, found[1] the first pair of brackets, found[2] the second. \b is the
#     border of a word, {3,} means "at least three".
# ID: re.sub bisa menerima fungsi, bukan teks. Fungsinya menerima match dan mengembalikan apa yang harus ada
#     di sana. found[0] adalah seluruh match, found[1] pasangan kurung pertama, found[2] yang kedua. \b adalah
#     batas kata, {3,} berarti "minimal tiga".
# ---------------------------------------------------------------------------
print(re.sub(r"\b([a-z]{3,})(\d)\b", lambda found: found[1].upper() + "(" + found[2] + ")", "kopi3 ab3 susu2"))  # KOPI(3) ab3 SUSU(2)


# ---------------------------------------------------------------------------
# 3. di, ke, and di-
# EN: "di rumah" (a place: two words), "dimakan" (something is done: one word). One of the most common
#     mistakes in Indonesian! A program can't feel the difference, but it can look into a set of places. If
#     the function returns found[0], nothing changes. The flag re.IGNORECASE also finds "Di" and "DI".
# ID: "di rumah" (tempat: dua kata), "dimakan" (sesuatu dilakukan: satu kata). Salah satu kesalahan paling
#     umum dalam bahasa Indonesia! Program tidak bisa merasakan bedanya, tapi bisa mencari di sebuah set
#     berisi tempat. Kalau fungsinya mengembalikan found[0], tidak ada yang berubah. Flag re.IGNORECASE juga
#     menemukan "Di" dan "DI".
# ---------------------------------------------------------------------------
print(re.sub(r"\b(se)(\w+)", lambda found: found[0] if found[2] != "orang" else "SATU orang", "Seorang teman sedang makan", flags=re.IGNORECASE))  # SATU orang teman sedang makan


# ---------------------------------------------------------------------------
# 4. How people write money
# EN: "Rp 25.000", "25rb", "1,5 juta": all are prices, and float() understands none of them. In Indonesia the
#     dot separates thousands and the comma comes before decimals, in Python it is the other way round. So
#     first remove the dots, then turn the comma into a dot. re.fullmatch wants the whole text to fit.
#     (?:...)? is a group that may be missing and that isn't counted. And use round, not int: 2.3 * 1,000,000
#     isn't always exact.
# ID: "Rp 25.000", "25rb", "1,5 juta": semuanya harga, dan float() tidak mengerti satu pun. Di Indonesia titik
#     memisahkan ribuan dan koma ada sebelum desimal, di Python sebaliknya. Jadi hapus titiknya dulu, lalu
#     ubah komanya menjadi titik. re.fullmatch ingin seluruh teksnya cocok. (?:...)? adalah kelompok yang
#     boleh tidak ada dan yang tidak dihitung. Dan pakai round, bukan int: 2,3 * 1.000.000 tidak selalu tepat.
# ---------------------------------------------------------------------------
found = re.fullmatch(r"(?:no\.?)?\s*(\d+)\s*(kg|g)?", "no. 12 kg")
print(found[1], found[2], re.fullmatch(r"(\d+)(kg)?", "12")[2], re.fullmatch(r"\d+", "12 x"))  # 12 kg None None
print("1.234,5".replace(".", "").replace(",", "."), 1.005 * 1000, round(1.005 * 1000))  # 1234.5 1004.9999999999999 1005


# ---------------------------------------------------------------------------
# 5. Where does a sentence end?
# EN: "At a dot" is wrong: "Dr. Budi", "No. 5", "3.500 rupiah". Look only at the last sign of a word, and keep
#     a set of abbreviations. text.split() without an argument cuts at every kind of space and also at new
#     lines.
# ID: "Di titik" itu salah: "Dr. Budi", "No. 5", "3.500 rupiah". Lihat hanya tanda terakhir dari sebuah kata,
#     dan simpan set berisi singkatan. text.split() tanpa argumen memotong di setiap jenis spasi dan juga di
#     baris baru.
# ---------------------------------------------------------------------------
print([(word, word[-1] in ".!?") for word in "No. 5  itu\n3.500 rupiah!".split()])  # [('No.', True), ('5', False), ('itu', False), ('3.500', False), ('rupiah!', True)]


# ---------------------------------------------------------------------------
# 6. Sounds, not letters
# EN: "bunga" has five letters but four sounds: b, u, ng, a. In a regular expression, put the long parts
#     first: ng|ny|\w tries "ng" before a single letter. Then every vowel is the heart of one syllable, and
#     you only have to decide where to cut between two vowels.
# ID: "bunga" punya lima huruf tapi empat bunyi: b, u, ng, a. Di regular expression, letakkan bagian yang
#     panjang dulu: ng|ny|\w mencoba "ng" sebelum satu huruf. Lalu setiap vokal adalah inti dari satu suku
#     kata, dan kamu hanya perlu memutuskan di mana memotong di antara dua vokal.
# ---------------------------------------------------------------------------
sounds = re.findall(r"ng|ny|\w", "bunga")
vowels = [place for place, sound in enumerate(sounds) if sound in "aeiou"]
print(sounds, vowels, list(zip(vowels, vowels[1:])))    # ['b', 'u', 'ng', 'a'] [1, 3] [(1, 3)]


# ---------------------------------------------------------------------------
# 7. Numbers as words
# EN: 21,945 is 21 thousand and 945. Say 21, say "ribu", then say the rest: the same question for smaller
#     numbers, so the function calls itself. Begin with the largest unit. Only the small ones have "se-":
#     sepuluh, seratus, seribu, but satu juta.
# ID: 21.945 adalah 21 ribu dan 945. Ucapkan 21, ucapkan "ribu", lalu ucapkan sisanya: pertanyaan yang sama
#     untuk angka yang lebih kecil, jadi fungsinya memanggil dirinya sendiri. Mulai dari satuan terbesar.
#     Hanya yang kecil yang memakai "se-": sepuluh, seratus, seribu, tapi satu juta.
# ---------------------------------------------------------------------------
print(divmod(21945, 1000), divmod(945, 100), divmod(45, 10))  # (21, 945) (9, 45) (4, 5)


# ---------------------------------------------------------------------------
# 8. And back again
# EN: Read from left to right with three boxes: the last digit, the group (0 to 999), and the total. "ratus"
#     puts digit * 100 into the group, "ribu" puts group * 1,000 into the total. First replace "se-" with
#     "satu", then there are no special cases left.
# ID: Baca dari kiri ke kanan dengan tiga kotak: digit terakhir, kelompok (0 sampai 999), dan total. "ratus"
#     memasukkan digit * 100 ke kelompok, "ribu" memasukkan kelompok * 1.000 ke total. Ganti dulu "se-" dengan
#     "satu", maka tidak ada lagi kasus khusus.
# ---------------------------------------------------------------------------
print("seratus sepuluh".replace("seratus", "satu ratus").replace("sepuluh", "satu puluh").split())  # ['satu', 'ratus', 'satu', 'puluh']


# ---------------------------------------------------------------------------
# 9. The prefix that eats letters
# EN: baca becomes MEMbaca, ambil becomes MENGambil, and tulis even loses its t: MENulis. The letters p, t, s,
#     k disappear if a vowel follows. "transfer" keeps its t, because an r follows: mentransfer. Rules with an
#     order are a chain of if: the first one that fits wins.
# ID: baca menjadi MEMbaca, ambil menjadi MENGambil, dan tulis bahkan kehilangan t-nya: MENulis. Huruf p, t,
#     s, k hilang kalau diikuti vokal. "transfer" mempertahankan t-nya, karena diikuti r: mentransfer. Aturan
#     yang punya urutan adalah rangkaian if: yang pertama cocok menang.
# ---------------------------------------------------------------------------
for root in ("tulis", "transfer", "cat"):
    print(root, root[0], root[1] in "aeiou", sum(letter in "aeiou" for letter in root), "vowels / vokal")
    # tulis t True 2 vowels / vokal
    # transfer t False 2 vowels / vokal
    # cat c True 1 vowels / vokal


# ---------------------------------------------------------------------------
# 10. Back to the root (stemming)
# EN: memakan could be me+makan or mem+akan, and both words exist. So collect everything that is possible in a
#     set, and only then look into the dictionary. known[:-len(ending)] cuts an ending off, startswith and
#     endswith test it. reached |= {...} adds new words to the set. In a set comprehension, the right side is
#     finished before the set changes, so this is safe.
# ID: memakan bisa berarti me+makan atau mem+akan, dan kedua kata itu ada. Jadi kumpulkan semua yang mungkin
#     di sebuah set, dan baru setelah itu lihat ke kamus. known[:-len(ending)] memotong akhiran, startswith
#     dan endswith memeriksanya. reached |= {...} menambahkan kata baru ke set. Di set comprehension, sisi
#     kanannya selesai dulu sebelum set-nya berubah, jadi ini aman.
# ---------------------------------------------------------------------------
reached = {"bukunya"}
reached |= {known[:-len(ending)] for known in reached for ending in ("ku", "mu", "nya") if known.endswith(ending)}
print(sorted(reached), reached & {"buku", "bukit"}, "memakan"[2:], "memakan"[3:])  # ['buku', 'bukunya'] {'buku'} makan akan


# ---------------------------------------------------------------------------
# 11. Which language is this?
# EN: You recognize a language without understanding it, by its typical pieces: "ng " and "kan" in Indonesian,
#     "the" and "ing" in English. Pieces of three signs (trigrams) are enough for a surprisingly good guess.
#     Longer samples make it better; with one sentence per language it is only a toy.
# ID: Kamu mengenali sebuah bahasa tanpa memahaminya, dari potongan khasnya: "ng " dan "kan" di bahasa
#     Indonesia, "the" dan "ing" di bahasa Inggris. Potongan berisi tiga tanda (trigram) sudah cukup untuk
#     tebakan yang ternyata bagus. Contoh yang lebih panjang membuatnya lebih baik; dengan satu kalimat per
#     bahasa, ini hanya mainan.
# ---------------------------------------------------------------------------
text = " " + re.sub(r"[^a-z]+", " ", "Makan, yuk!".lower()).strip() + " "
print([text[place:place + 3] for place in range(len(text) - 2)])  # [' ma', 'mak', 'aka', 'kan', 'an ', 'n y', ' yu', 'yuk', 'uk ']


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Using English tools for Indonesian texts without testing them on 20 examples by hand.
#     - Cutting every "di" off: "dinding" and "diri" have no prefix.
#     - float("1.500") is 1.5, and there is no error message.
#     - Throwing away "tidak", because it is on a list of unimportant words. For sentiment it is the most
#       important one.
#     - Trusting a list of rules. Collect the words where it fails: they show you what is missing.
# ID: - Memakai alat bahasa Inggris untuk teks Indonesia tanpa mengetesnya dengan 20 contoh secara manual.
#     - Memotong setiap "di": "dinding" dan "diri" tidak punya awalan.
#     - float("1.500") adalah 1.5, dan tidak ada pesan error.
#     - Membuang "tidak", karena ada di daftar kata yang tidak penting. Untuk sentimen, itu kata yang paling penting.
#     - Percaya pada daftar aturan. Kumpulkan kata-kata yang gagal: kata-kata itu menunjukkan apa yang kurang.
# ---------------------------------------------------------------------------
