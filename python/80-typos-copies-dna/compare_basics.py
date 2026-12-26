"""
Topic 80 - Typos, Copies, and DNA
Topik 80 - Salah Ketik, Salinan, dan DNA
========================================
EN: Topics covered in this lesson file. Read it before compare_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum compare_exercises_unsolved.py.

    1. One question, many programs        | Satu pertanyaan, banyak program
    2. Letter by letter                   | Huruf demi huruf
    3. A window that moves                | Jendela yang bergerak
    4. The table of small questions       | Tabel berisi pertanyaan kecil
    5. Did you mean ...?                  | Maksudmu ...?
    6. DNA is a text                      | DNA adalah teks
    7. Is this copied?                    | Apakah ini disalin?
    8. What stays?                        | Apa yang tetap?
    9. The way back                       | Jalan kembali
   10. The torn letter                    | Surat yang sobek
   11. Common mistakes                    | Kesalahan umum

Run this file:  python compare_basics.py
EN: You need Topic 12 (intermediate Python). Topic 45 (algorithm patterns) helps with Exercises 4, 8, and 9.
    The DNA here is made up and simple: real biology has many exceptions.
ID: Kamu butuh Topik 12 (Python menengah). Topik 45 (pola algoritma) membantu untuk Soal 4, 8, dan 9. DNA di
    sini rekaan dan sederhana: biologi yang sebenarnya punya banyak pengecualian.
"""

import re


# ---------------------------------------------------------------------------
# 1. One question, many programs
# EN: "How similar are these two texts?" Your phone asks this when you mistype a word, git asks it for every
#     change, a university asks it about your thesis, and a hospital asks it about a virus. The texts are
#     different, but the algorithms are the same.
# ID: "Seberapa mirip kedua teks ini?" Ponselmu menanyakannya saat kamu salah mengetik, git menanyakannya
#     untuk setiap perubahan, universitas menanyakannya tentang skripsimu, dan rumah sakit menanyakannya
#     tentang sebuah virus. Teksnya berbeda, tapi algoritmanya sama.
# ---------------------------------------------------------------------------
print("color" == "colour", len("color"), len("colour"))  # False 5 6


# ---------------------------------------------------------------------------
# 2. Letter by letter
# EN: zip puts the letters of two texts side by side, and x != y is True (1) or False (0), so sum counts the
#     differences. This is fast, but one missing letter at the beginning moves everything, and suddenly
#     nothing fits. str.maketrans makes a table "this letter becomes that one", and translate uses it for the
#     whole text at once.
# ID: zip meletakkan huruf dari dua teks berdampingan, dan x != y bernilai True (1) atau False (0), jadi sum
#     menghitung perbedaannya. Ini cepat, tapi satu huruf yang hilang di awal menggeser semuanya, dan
#     tiba-tiba tidak ada yang cocok. str.maketrans membuat tabel "huruf ini menjadi huruf itu", dan translate
#     memakainya untuk seluruh teks sekaligus.
# ---------------------------------------------------------------------------
print(sum(x != y for x, y in zip("malam", "makan")), sum(x != y for x, y in zip("makan", "akan")))  # 2 4
print("salad".translate(str.maketrans("ad", "um")), "abc"[::-1])  # sulum cba


# ---------------------------------------------------------------------------
# 3. A window that moves
# EN: text[start:start + size] is a window. Move it from the left to the right and compare what you see. How
#     many windows are there? len(text) - size + 1. Forgetting the + 1 is the most common mistake: then the
#     last window is missing.
# ID: text[start:start + size] adalah sebuah jendela. Gerakkan dari kiri ke kanan dan bandingkan yang kamu
#     lihat. Ada berapa jendela? len(text) - size + 1. Lupa + 1 adalah kesalahan yang paling umum: jendela
#     terakhirnya hilang.
# ---------------------------------------------------------------------------
print([("kopi susu"[start:start + 4]) for start in range(len("kopi susu") - 4 + 1)])  # ['kopi', 'opi ', 'pi s', 'i su', ' sus', 'susu']


# ---------------------------------------------------------------------------
# 4. The table of small questions (dynamic programming)
# EN: From "tea" to "ten": how many steps? Ask the same question for all beginnings of both texts and write
#     the answers into a table. The first row and column are easy: from "" to "ten" you need 3 letters. Every
#     other field looks at three neighbors: above + 1 (delete a letter), left + 1 (insert one), diagonal + 0
#     or 1 (keep or change one). The smallest wins. The answer is at the bottom right.
# ID: Dari "tea" ke "ten": berapa langkah? Tanyakan pertanyaan yang sama untuk semua awal dari kedua teks dan
#     tulis jawabannya di sebuah tabel. Baris dan kolom pertama mudah: dari "" ke "ten" kamu butuh 3 huruf.
#     Setiap kotak lain melihat tiga tetangga: atas + 1 (menghapus huruf), kiri + 1 (menyisipkan huruf),
#     diagonal + 0 atau 1 (membiarkan atau mengganti). Yang terkecil menang. Jawabannya ada di kanan bawah.
# ---------------------------------------------------------------------------
print("""        t  e  n
     0  1  2  3
  t  1  0  1  2
  e  2  1  0  1
  a  3  2  1  1  <- the answer / jawabannya""")


# ---------------------------------------------------------------------------
# 5. Did you mean ...?
# EN: A spelling checker compares your word with all known words and takes the nearest one. Often several are
#     equally near. Then the word that people use more often is the better guess. min with a tuple does all of
#     this at once: first the distance, then minus the frequency, then the alphabet.
# ID: Pemeriksa ejaan membandingkan katamu dengan semua kata yang dikenal dan mengambil yang terdekat. Sering
#     kali beberapa kata sama dekatnya. Maka kata yang lebih sering dipakai orang adalah tebakan yang lebih
#     baik. min dengan tuple melakukan semuanya sekaligus: pertama jaraknya, lalu minus frekuensinya, lalu
#     alfabetnya.
# ---------------------------------------------------------------------------
print(min([(1, -40, "topi"), (1, -50, "kopi"), (2, -99, "saya")]))  # (1, -50, 'kopi')


# ---------------------------------------------------------------------------
# 6. DNA is a text
# EN: DNA is a very long text with only four letters: A, C, G, T. A cell reads it in groups of three. Each
#     group stands for one building block of a protein, and three of the 64 groups mean "stop". If one letter
#     is missing, all groups after it are different: the same effect as in part 2.
# ID: DNA adalah teks yang sangat panjang dengan hanya empat huruf: A, C, G, T. Sel membacanya dalam kelompok
#     berisi tiga. Setiap kelompok berarti satu bahan penyusun protein, dan tiga dari 64 kelompok berarti
#     "berhenti". Kalau satu huruf hilang, semua kelompok setelahnya berbeda: efek yang sama seperti di bagian
#     2.
# ---------------------------------------------------------------------------
print([("THECATATE"[place:place + 3]) for place in range(0, 9, 3)], [("HECATATE"[place:place + 3]) for place in range(0, 8, 3)])  # ['THE', 'CAT', 'ATE'] ['HEC', 'ATA', 'TE']
print("xxATGxx".find("ATG"), "xxx".find("ATG"))         # 2 -1


# ---------------------------------------------------------------------------
# 7. Is this copied? (shingles)
# EN: Single words say nothing: everybody writes "the" and "is". But three or more words in the same order are
#     rarely an accident. Cut both texts into such pieces, put them into sets, and compare: pieces in both /
#     pieces in at least one. 1 means the same pieces, 0 means nothing in common. A high number is a reason to
#     look, not a proof.
# ID: Kata tunggal tidak mengatakan apa-apa: semua orang menulis "yang" dan "adalah". Tapi tiga kata atau
#     lebih dengan urutan yang sama jarang kebetulan. Potong kedua teks menjadi potongan seperti itu, masukkan
#     ke set, dan bandingkan: potongan di keduanya / potongan di minimal satu. 1 berarti potongannya sama, 0
#     berarti tidak ada yang sama. Angka yang tinggi adalah alasan untuk memeriksa, bukan bukti.
# ---------------------------------------------------------------------------
print(re.findall(r"\w+", "Tea, please: 2 cups!".lower()))  # ['tea', 'please', '2', 'cups']
a, b = {("green", "tea"), ("tea", "is")}, {("green", "tea"), ("tea", "was"), ("was", "hot")}
print(a & b, len(a & b), "/", len(a | b))               # {('green', 'tea')} 1 / 4


# ---------------------------------------------------------------------------
# 8. What stays?
# EN: Two different questions! (1) The longest piece without a gap: if the letters are equal, the diagonal
#     neighbor + 1, otherwise 0, and remember the largest number in the table. (2) The most lines that can
#     stay in the same order, with gaps allowed: equal = diagonal + 1, otherwise the larger one of the two
#     neighbors. `git diff` needs the second one.
# ID: Dua pertanyaan yang berbeda! (1) Potongan terpanjang tanpa celah: kalau hurufnya sama, tetangga diagonal
#     + 1, kalau tidak 0, dan ingat angka terbesar di tabel. (2) Baris terbanyak yang bisa tetap dengan urutan
#     yang sama, celah diperbolehkan: sama = diagonal + 1, kalau tidak yang lebih besar dari dua tetangga.
#     `git diff` butuh yang kedua.
# ---------------------------------------------------------------------------
print("""no gap:   t  a  x  i        gaps allowed:   t  a  x  i
      t   1  0  0  0                    t   1  1  1  1
      o   0  0  0  0                    o   1  1  1  1
      x   0  0  1  0                    x   1  1  2  2
      i   0  0  0  2                    i   1  1  2  3""")


# ---------------------------------------------------------------------------
# 9. The way back
# EN: The table only tells how many lines stay. To know which ones, walk through it once more. If you fill the
#     table from the END to the beginning, you can walk from the beginning: equal lines stay; otherwise go to
#     the neighbor with the larger number. Down means "delete from old", right means "new line". Don't stop
#     when only one of the two lists is finished.
# ID: Tabelnya hanya mengatakan berapa baris yang tetap. Untuk tahu yang mana, berjalanlah melaluinya sekali
#     lagi. Kalau kamu mengisi tabelnya dari AKHIR ke awal, kamu bisa berjalan dari awal: baris yang sama
#     tetap; kalau tidak, pergi ke tetangga dengan angka yang lebih besar. Ke bawah berarti "hapus dari old",
#     ke kanan berarti "baris baru". Jangan berhenti saat baru satu dari kedua list yang habis.
# ---------------------------------------------------------------------------
grid = [[0] * 3 for _ in range(2)]      # one list per row / satu list per baris
grid[0][1] = 7
print(grid, "| wrong / salah:", [[0] * 3] * 2, "is twice the same row / dua kali baris yang sama")  # [[0, 7, 0], [0, 0, 0]] | wrong / salah: [[0, 0, 0], [0, 0, 0]] is twice the same row / dua kali baris yang sama


# ---------------------------------------------------------------------------
# 10. The torn letter
# EN: Many short pieces, and each one overlaps with the next. Comparing each with each: 20,000 * 20,000 = 400
#     million comparisons. Better: a dictionary "beginning -> piece". Then you find the next piece in one
#     step. The first piece is the one whose beginning isn't the end of any other. Collect the parts in a list
#     and join them at the end.
# ID: Banyak potongan pendek, dan masing-masing tumpang tindih dengan yang berikutnya. Membandingkan semuanya:
#     20.000 * 20.000 = 400 juta perbandingan. Lebih baik: dictionary "awal -> potongan". Lalu kamu menemukan
#     potongan berikutnya dalam satu langkah. Potongan pertama adalah yang awalnya bukan akhir dari potongan
#     lain. Kumpulkan bagiannya di sebuah list dan gabungkan di akhir.
# ---------------------------------------------------------------------------
begins = {piece[:2]: piece for piece in ["lamat", "sela", "atpagi"]}
print(begins, "| after / setelah sela:", begins["sela"[-2:]])  # {'la': 'lamat', 'se': 'sela', 'at': 'atpagi'} | after / setelah sela: lamat


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - One window too few: range(len(text) - size) without + 1.
#     - Recursion without memory for the edit distance: two words with 15 letters already take minutes.
#     - [[0] * n] * m: all rows are the same list.
#     - Calling somebody a cheater because of one number. Read both texts yourself.
#     - Forgetting capital letters, spaces, and punctuation before you compare.
# ID: - Satu jendela kurang: range(len(text) - size) tanpa + 1.
#     - Rekursi tanpa ingatan untuk edit distance: dua kata dengan 15 huruf sudah butuh bermenit-menit.
#     - [[0] * n] * m: semua baris adalah list yang sama.
#     - Menyebut seseorang curang karena satu angka. Baca sendiri kedua teksnya.
#     - Lupa huruf besar, spasi, dan tanda baca sebelum membandingkan.
# ---------------------------------------------------------------------------
