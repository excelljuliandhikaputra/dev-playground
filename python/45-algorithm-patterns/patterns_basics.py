"""
Topic 45 - Algorithm Patterns
Topik 45 - Pola Algoritma
=============================
EN: Topics covered in this lesson file. Read it before patterns_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum patterns_exercises_unsolved.py.

    1. How to begin                        | Cara memulai
    2. A window that slides                | Jendela yang bergeser
    3. Running totals                      | Total berjalan
    4. A window that breathes              | Jendela yang melebar dan menyempit
    5. Greedy: take the best now           | Greedy: ambil yang terbaik sekarang
    6. Choose, try, undo                   | Pilih, coba, batalkan
    7. Don't calculate twice               | Jangan menghitung dua kali
    8. A table from small to large         | Tabel dari kecil ke besar
    9. Finding the way back                | Menemukan jalan kembali
   10. Which pattern?                      | Pola yang mana?
   11. Common mistakes                     | Kesalahan umum

Run this file:  python patterns_basics.py
EN: Only plain Python. You need Topic 24 (algorithms, Big-O, recursion).
ID: Hanya Python biasa. Kamu butuh Topik 24 (algoritma, Big-O, rekursi).
"""


# ---------------------------------------------------------------------------
# 1. How to begin
# EN: Tests for internships ask small puzzles like these. Nobody sees the answer at once. A fixed plan helps:
#         1. Solve a small example by hand. What did you do?
#         2. Write the slow, simple solution first. It is often good enough, and later it checks the fast one.
#         3. Ask: what do I calculate again and again? That is what a pattern saves.
#         4. Test the edges: empty, one element, all equal, impossible.
#     Say your thoughts aloud while you do it. In an interview, the way counts more than the result.
# ID: Tes magang berisi teka-teki kecil seperti ini. Tidak ada yang langsung melihat jawabannya. Rencana yang
#     tetap membantu:
#         1. Selesaikan contoh kecil dengan tangan. Apa yang tadi kamu lakukan?
#         2. Tulis dulu solusi yang lambat dan sederhana. Sering kali sudah cukup, dan nanti bisa memeriksa
#            yang cepat.
#         3. Tanyakan: apa yang kuhitung berulang-ulang? Itulah yang dihemat oleh sebuah pola.
#         4. Uji kasus tepi: kosong, satu elemen, semua sama, tidak mungkin.
#     Ucapkan pikiranmu sambil mengerjakan. Di wawancara, caranya lebih penting daripada hasilnya.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 2. A window that slides
# EN: How many vowels are in every group of 4 neighbouring letters? From one group to the next, only two
#     letters change: one comes in on the right, one goes out on the left. So don't count again. Correct the
#     old answer. That turns O(n * k) into O(n).
# ID: Ada berapa huruf vokal di setiap kelompok 4 huruf yang berurutan? Dari satu kelompok ke berikutnya hanya
#     dua huruf yang berubah: satu masuk di kanan, satu keluar di kiri. Jadi jangan menghitung ulang. Perbaiki
#     jawaban yang lama. Itu mengubah O(n * k) menjadi O(n).
# ---------------------------------------------------------------------------
word, k = "universitas", 4
count = sum(letter in "aiueo" for letter in word[:k])
counts = [count]
for place in range(k, len(word)):
    count += word[place] in "aiueo"
    count -= word[place - k] in "aiueo"
    counts.append(count)
print(counts)                                           # [2, 2, 2, 1, 2, 1, 2, 2]


# ---------------------------------------------------------------------------
# 3. Running totals
# EN: Your savings after every month: 0, 50, 80, 80, 120. How much did you save in months 2 to 4? The balance
#     after month 4 minus the balance after month 1. One subtraction, no matter how long the period is. The 0
#     at the front is important: without it, the periods that begin at the start have nothing to subtract.
# ID: Tabunganmu setelah setiap bulan: 0, 50, 80, 80, 120. Berapa yang kamu tabung di bulan 2 sampai 4? Saldo
#     setelah bulan 4 dikurangi saldo setelah bulan 1. Satu pengurangan, sepanjang apa pun periodenya. Angka 0
#     di depan itu penting: tanpanya, periode yang mulai dari awal tidak punya pengurang.
# ---------------------------------------------------------------------------
saved = [50, 30, 0, 40]
balance = [0]
for amount in saved:
    balance.append(balance[-1] + amount)
print(balance, "months 2-4:", balance[4] - balance[1])  # [0, 50, 80, 80, 120] months 2-4: 70


# ---------------------------------------------------------------------------
# 4. A window that breathes
# EN: What is the shortest run of days on which you read at least 60 pages together? The right side moves on
#     by one day each time. As long as the condition holds, the left side may follow. Both sides only go
#     forward, so it is O(n), although there is a loop in a loop.
# ID: Berapa deretan hari terpendek yang totalnya minimal 60 halaman? Sisi kanan maju satu hari setiap kali.
#     Selama syaratnya terpenuhi, sisi kiri boleh menyusul. Kedua sisi hanya bergerak maju, jadi ini O(n),
#     walaupun ada loop di dalam loop.
# ---------------------------------------------------------------------------
pages = [10, 20, 30, 5, 40, 25, 10]
start, total, shortest = 0, 0, None
for end, number in enumerate(pages):
    total += number
    while total >= 60:
        length = end - start + 1
        if shortest is None or length < shortest:
            shortest = length
        total -= pages[start]
        start += 1
print(shortest, "days / hari")                          # 2 days / hari


# ---------------------------------------------------------------------------
# 5. Greedy: take the best now
# EN: As many parcels as possible in a van that carries 20 kg: always take the lightest one. Greedy means:
#     decide once, never look back. It is short and fast, but only right if you can explain why a different
#     first choice is never better. Here: swapping the lightest for a heavier one never gives you more room.
#     Often the trick is to find the right order to sort by. And here it fails: 14 rupiah with coins of 10, 7
#     and 1. The biggest first gives 10 + 1 + 1 + 1 + 1, but 7 + 7 is better.
# ID: Sebanyak mungkin paket di mobil yang sanggup membawa 20 kg: selalu ambil yang paling ringan. Greedy
#     berarti: putuskan sekali, tidak pernah menengok ke belakang. Singkat dan cepat, tapi hanya benar kalau
#     kamu bisa menjelaskan mengapa pilihan pertama yang lain tidak pernah lebih baik. Di sini: menukar yang
#     paling ringan dengan yang lebih berat tidak pernah memberi ruang lebih. Sering kali triknya adalah
#     menemukan urutan sort yang tepat.
#     Dan di sini ia gagal: 14 rupiah dengan koin 10, 7, dan 1. Terbesar dulu memberi 10 + 1 + 1 + 1 + 1,
#     padahal 7 + 7 lebih baik.
# ---------------------------------------------------------------------------
room, packed = 20, []
for weight in sorted([9, 4, 12, 3, 6]):
    if weight <= room:
        packed.append(weight)
        room -= weight
print(packed)                                           # [3, 4, 6]


# ---------------------------------------------------------------------------
# 6. Choose, try, undo
# EN: Backtracking tries all possibilities, but gives up early when something can't work any more. Every call
#     handles ONE decision and leaves the rest to the next call. First example: take a letter or leave it.
#     Second: put 4 queens on a 4 x 4 board so that no two are in the same column or on the same diagonal.
#     After a failed try, take the choice back (pop). `return True` stops at the first solution.
# ID: Backtracking mencoba semua kemungkinan, tapi menyerah lebih awal kalau sesuatu sudah tidak mungkin.
#     Setiap pemanggilan mengurus SATU keputusan dan menyerahkan sisanya ke pemanggilan berikutnya. Contoh
#     pertama: ambil sebuah huruf atau lewati. Kedua: letakkan 4 ratu di papan 4 x 4 sehingga tidak ada dua
#     yang sekolom atau sediagonal. Setelah percobaan gagal, batalkan pilihannya (pop). `return True` berhenti
#     di solusi pertama.
# ---------------------------------------------------------------------------
groups = []


def take_or_leave(place, chosen):
    if place == 3:
        groups.append(chosen)
        return
    take_or_leave(place + 1, chosen + "abc"[place])
    take_or_leave(place + 1, chosen)


take_or_leave(0, "")
print(groups)                                           # ['abc', 'ab', 'ac', 'a', 'bc', 'b', 'c', '']

queens = []


def place_queen(row):
    if row == 4:
        return True
    for column in range(4):
        if all(column != other and abs(column - other) != row - line for line, other in enumerate(queens)):
            queens.append(column)
            if place_queen(row + 1):
                return True
            queens.pop()
    return False


print(place_queen(0), queens)                           # True [1, 3, 0, 2]


# ---------------------------------------------------------------------------
# 7. Don't calculate twice
# EN: You climb stairs, one or two steps at a time. In how many ways can you climb 30 stairs? ways(30) =
#     ways(29) + ways(28), but ways(28) is also inside ways(29), and so on: more than a million calls for 30
#     stairs. Save every answer in a dict, and each one is calculated only once. This is called memoization.
# ID: Kamu naik tangga, satu atau dua anak tangga sekali melangkah. Ada berapa cara menaiki 30 anak tangga?
#     ways(30) = ways(29) + ways(28), tapi ways(28) juga ada di dalam ways(29), dan seterusnya: lebih dari
#     sejuta pemanggilan untuk 30 anak tangga. Simpan setiap jawaban di dict, dan masing-masing hanya dihitung
#     sekali. Ini disebut memoization.
# ---------------------------------------------------------------------------
calls, known = 0, {}


def slow_ways(stairs):
    global calls
    calls += 1
    return 1 if stairs <= 1 else slow_ways(stairs - 1) + slow_ways(stairs - 2)


def ways(stairs):
    if stairs <= 1:
        return 1
    if stairs not in known:
        known[stairs] = ways(stairs - 1) + ways(stairs - 2)
    return known[stairs]


print(slow_ways(20), "with", calls, "calls")            # 10946 with 21891 calls
print(ways(30), "with", len(known), "saved answers")    # 1346269 with 29 saved answers


# ---------------------------------------------------------------------------
# 8. A table from small to large
# EN: The same idea without recursion: start with the smallest question, and build every next answer from the
#     ones you already have. This is dynamic programming (DP). Three questions to ask: What does one place in
#     the table MEAN? What is the smallest case? How does a place follow from earlier ones?
#     Example: every stair costs something, and you may skip one. best[i] = the cheapest way to stand on stair i.
#     Second example: with lengths of 3 and 5, which totals can you make? If something may be used only ONCE,
#     go through the table from
#     large to small. Then a place never sees a value that already used the same thing.
# ID: Ide yang sama tanpa rekursi: mulai dari pertanyaan terkecil, dan bangun setiap jawaban berikutnya dari
#     yang sudah ada. Ini dynamic programming (DP). Tiga pertanyaan: Apa ARTI satu tempat di tabel? Apa kasus
#     terkecilnya? Bagaimana sebuah tempat didapat dari yang sebelumnya? Contoh: setiap anak tangga ada
#     biayanya, dan kamu boleh melewati satu. best[i] = cara termurah untuk berdiri di anak tangga i. Contoh
#     kedua: dengan panjang 3 dan 5, total mana yang bisa dibuat? Kalau sesuatu hanya boleh dipakai SEKALI,
#     telusuri tabelnya dari besar ke kecil. Dengan begitu sebuah tempat tidak pernah melihat nilai yang sudah
#     memakai benda yang sama.
# ---------------------------------------------------------------------------
cost = [4, 1, 7, 2, 9, 3]
best = [cost[0], cost[1]]
for place in range(2, len(cost)):
    best.append(cost[place] + min(best[place - 1], best[place - 2]))
print(best)                                             # [4, 1, 8, 3, 12, 6]

many, once = [True] + [False] * 12, [True] + [False] * 12
for piece in (3, 5):
    for total in range(piece, 13):
        many[total] = many[total] or many[total - piece]
    for total in range(12, piece - 1, -1):
        once[total] = once[total] or once[total - piece]
print([total for total in range(13) if many[total]], "as often as you like / sesering apa pun")  # [0, 3, 5, 6, 8, 9, 10, 11, 12] as often as you like / sesering apa pun
print([total for total in range(13) if once[total]], "each one once / masing-masing sekali")  # [0, 3, 5, 8] each one once / masing-masing sekali


# ---------------------------------------------------------------------------
# 9. Finding the way back
# EN: With two things that change, the table gets rows and columns. Below: from the top left to the bottom
#     right, only right or down, as cheap as possible. The corner of the table tells you the price. For the
#     road itself, walk back from the corner, and ask at every place: where did I come from? Then turn the
#     list around. For two words or two texts it works just the same: one word for the rows, one for the
#     columns.
# ID: Dengan dua hal yang berubah, tabelnya punya baris dan kolom. Di bawah: dari kiri atas ke kanan bawah,
#     hanya ke kanan atau ke bawah, semurah mungkin. Sudut tabelnya memberi tahu harganya. Untuk jalannya
#     sendiri, berjalanlah mundur dari sudut itu, dan tanyakan di setiap tempat: tadi aku datang dari mana?
#     Lalu balik list-nya. Untuk dua kata atau dua teks caranya persis sama: satu kata untuk baris, satu untuk
#     kolom.
# ---------------------------------------------------------------------------
grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
price = [[0] * 3 for _ in range(3)]
for row in range(3):
    for column in range(3):
        earlier = []
        if row > 0:
            earlier.append(price[row - 1][column])
        if column > 0:
            earlier.append(price[row][column - 1])
        price[row][column] = grid[row][column] + min(earlier, default=0)
print(price)                                            # [[1, 4, 5], [2, 7, 6], [6, 8, 7]]

row, column, road = 2, 2, []
while row or column:
    if column == 0 or (row > 0 and price[row - 1][column] <= price[row][column - 1]):
        row -= 1
        road.append("down")
    else:
        column -= 1
        road.append("right")
print(road[::-1])                                       # ['right', 'right', 'down', 'down']


# ---------------------------------------------------------------------------
# 10. Which pattern?
# EN: neighbouring elements, "in a row"                 a window (2, 4)
#     many questions about ranges                        running totals (3)
#     "as many as possible", and sorting seems to help   greedy (5), but look for a counterexample first
#     "all ways", puzzles                                choose, try, undo (6)
#     "the smallest / largest / how many ways"           a table (7, 8, 9)
#     sorted data                                        binary search (Topic 24)
#     the shortest road                                  BFS (Topic 24), Dijkstra (Topic 38)
# ID: elemen yang berurutan, "berturut-turut"            jendela (2, 4)
#     banyak pertanyaan tentang rentang                  total berjalan (3)
#     "sebanyak mungkin", dan sort terasa membantu       greedy (5), tapi cari dulu contoh yang membantahnya
#     "semua cara", teka-teki                            pilih, coba, batalkan (6)
#     "terkecil / terbesar / ada berapa cara"            tabel (7, 8, 9)
#     data yang terurut                                  binary search (Topik 24)
#     jalan terpendek                                    BFS (Topik 24), Dijkstra (Topik 38)
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Looking for the fast solution first. Without a slow one, you can't check it.
#     - [[0] * 3] * 3 makes the SAME row three times. Use [[0] * 3 for _ in range(3)].
#     - Greedy without a reason. Try 10 small random examples against the slow solution.
#     - Backtracking that forgets to undo: the next try starts with rubbish from the last one.
#     - A list that is saved in the results and then changed. Save a copy (or build a new one, as with chosen
#       + letter).
#     - Off by one in tables: the row for "nothing yet" (0) is needed.
# ID: - Mencari solusi cepat dulu. Tanpa yang lambat, kamu tidak bisa memeriksanya.
#     - [[0] * 3] * 3 membuat baris yang SAMA tiga kali. Pakai [[0] * 3 for _ in range(3)].
#     - Greedy tanpa alasan. Coba 10 contoh acak kecil dan bandingkan dengan solusi yang lambat.
#     - Backtracking yang lupa membatalkan: percobaan berikutnya mulai dengan sisa dari yang tadi.
#     - List yang disimpan di hasil lalu diubah. Simpan salinannya (atau buat yang baru, seperti chosen + letter).
#     - Meleset satu di tabel: baris untuk "belum ada apa-apa" (0) itu perlu.
# ---------------------------------------------------------------------------
