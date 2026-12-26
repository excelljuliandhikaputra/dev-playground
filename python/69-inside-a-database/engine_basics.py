"""
Topic 69 - Inside a Database
Topik 69 - Isi Dalam Database
=============================
EN: Topics covered in this lesson file. Read it before engine_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum engine_exercises_unsolved.py.

    1. Rows are bytes                     | Baris adalah byte
    2. Don't read what you don't need     | Jangan membaca yang tidak perlu
    3. Joining two tables                 | Menggabungkan dua tabel
    4. Columns instead of rows            | Kolom, bukan baris
    5. "Surely not" or "maybe"            | "Pasti tidak" atau "mungkin"
    6. More data than memory              | Data lebih besar dari memori
    7. Never change a file                | Jangan pernah mengubah file
    8. Many people at the same time       | Banyak orang bersamaan
    9. The tree behind an index           | Pohon di balik index
   10. The best plan                      | Rencana terbaik
   11. Common mistakes                    | Kesalahan umum

Run this file:  python engine_basics.py
EN: You need Topic 24 (algorithms) and Topic 34 (database design). It goes well with the second course about
    databases.
ID: Kamu butuh Topik 24 (algoritma) dan Topik 34 (desain database). Cocok sebagai teman kuliah Basis Data lanjutan.
"""

import heapq
import itertools
import sqlite3


# ---------------------------------------------------------------------------
# 1. Rows are bytes
# EN: A database file consists of pages, often 4096 bytes. If every row has the same length, row 5 begins at 5
#     * length, and nobody has to read rows 0 to 4. int.from_bytes turns bytes into a number, "big" means: the
#     biggest part first.
# ID: File database terdiri dari halaman, sering 4096 byte. Kalau setiap baris sama panjangnya, baris 5 mulai
#     di 5 * panjang, dan tidak ada yang perlu membaca baris 0 sampai 4. int.from_bytes mengubah byte menjadi
#     angka, "big" berarti: bagian terbesar dulu.
# ---------------------------------------------------------------------------
print(int.from_bytes(bytes([1, 4]), "big"), 1 * 256 + 4)  # 260 260
print(b"Eka\0\0\0".rstrip(b"\0").decode("utf-8"), b"abc"[5:9])  # Eka b''


# ---------------------------------------------------------------------------
# 2. Don't read what you don't need
# EN: The disk is slow, so the best trick is always to read less. If a page contains only values from 10 to
#     20, nobody has to open it to look for 35. Two ranges touch if each one begins before the other one ends.
# ID: Disk itu lambat, jadi trik terbaik selalu membaca lebih sedikit. Kalau sebuah halaman hanya berisi nilai
#     10 sampai 20, tidak ada yang perlu membukanya untuk mencari 35. Dua rentang bersentuhan kalau
#     masing-masing mulai sebelum yang lain berakhir.
# ---------------------------------------------------------------------------
for smallest, largest in ((10, 20), (30, 40)):
    print((smallest, largest), "35 to 50 / 35 sampai 50:", smallest <= 50 and largest >= 35)


# ---------------------------------------------------------------------------
# 3. Joining two tables
# EN: Comparing every row with every row: 100000 * 100000 steps. Better put one table into a dict (key -> list
#     of values), then every row of the other table needs only one look. This is a hash join. NULL (None) is
#     never equal to anything, not even to NULL.
# ID: Membandingkan setiap baris dengan setiap baris: 100000 * 100000 langkah. Lebih baik masukkan satu tabel
#     ke sebuah dict (key -> list nilai), lalu setiap baris tabel lain hanya butuh satu kali lihat. Ini
#     disebut hash join. NULL (None) tidak pernah sama dengan apa pun, bahkan dengan NULL.
# ---------------------------------------------------------------------------
conn = sqlite3.connect(":memory:")
print(conn.execute("SELECT NULL = NULL, 1 = 1").fetchone())  # (None, 1)
rows = {}
for key, value in ((1, "SQL"), (2, "Web"), (1, "Math")):
    rows.setdefault(key, []).append(value)
print(rows)                                             # {1: ['SQL', 'Math'], 2: ['Web']}


# ---------------------------------------------------------------------------
# 4. Columns instead of rows
# EN: For "the average of all GPAs", a database only needs one column. So databases for analysis save each
#     column by itself. The values of a column are similar, and similar values can be saved in little space:
#     write a number instead of the text, and "Malang, 5000 times" instead of 5000 texts. itertools.groupby
#     gives you groups of equal neighbors.
# ID: Untuk "rata-rata semua IPK", database hanya butuh satu kolom. Jadi database untuk analisis menyimpan
#     setiap kolom sendiri-sendiri. Nilai di sebuah kolom mirip, dan nilai yang mirip bisa disimpan di ruang
#     kecil: tulis angka sebagai ganti teksnya, dan "Malang, 5000 kali" sebagai ganti 5000 teks.
#     itertools.groupby memberimu kelompok tetangga yang sama.
# ---------------------------------------------------------------------------
print([(letter, len(list(group))) for letter, group in itertools.groupby("aaabcca")])  # [('a', 3), ('b', 1), ('c', 2), ('a', 1)]


# ---------------------------------------------------------------------------
# 5. "Surely not" or "maybe" (Bloom filter)
# EN: Each word switches on a few places. If one place of a word is off, the word was surely never there, and
#     you save a slow look on the disk. If all are on, it is only a maybe. Such a filter needs about 10 bits
#     per word, no matter how long the words are.
# ID: Setiap kata menyalakan beberapa tempat. Kalau satu tempat dari sebuah kata mati, kata itu pasti tidak
#     pernah ada, dan kamu menghemat satu pencarian lambat di disk. Kalau semuanya menyala, itu hanya mungkin.
#     Filter seperti ini butuh kira-kira 10 bit per kata, sepanjang apa pun katanya.
# ---------------------------------------------------------------------------
on = {1, 4, 7} | {2, 4, 9}                                           # two words / dua kata
print({1, 4, 7} <= on, {1, 2, 9} <= on, {1, 3, 4} <= on)  # True True False
print("The second one was never added / Yang kedua tidak pernah ditambahkan")


# ---------------------------------------------------------------------------
# 6. More data than memory (external merge)
# EN: 100 GB have to be sorted with 8 GB of memory. Sort small parts, write each one into a file, then merge
#     the files: the smallest value of all is always at the front of one of them. A heap gives you the
#     smallest one quickly. next(iterator, end) reads one value, and gives `end` if there is none left.
# ID: 100 GB harus diurutkan dengan memori 8 GB. Urutkan bagian-bagian kecil, tulis masing-masing ke sebuah
#     file, lalu gabungkan filenya: nilai terkecil dari semuanya selalu ada di depan salah satunya. Heap
#     memberimu yang terkecil dengan cepat. next(iterator, akhir) membaca satu nilai, dan memberi `akhir`
#     kalau sudah habis.
# ---------------------------------------------------------------------------
heap = []
for entry in ((5, 0), (2, 1), (2, 0)):                               # (value, number of the part) / (nilai, nomor bagian)
    heapq.heappush(heap, entry)
print(heapq.heappop(heap), heapq.heappop(heap))         # (2, 0) (2, 1)
values = iter([7])
print(next(values, "end"), next(values, "end"))         # 7 end


# ---------------------------------------------------------------------------
# 7. Never change a file (LSM tree)
# EN: Writing at many places of a disk is slow, writing one long piece is fast. So collect new values in the
#     memory, and write them as a new sorted file. A newer file wins against an older one. Deleting means
#     writing "deleted", otherwise the old value would come back. From time to time all files are made into
#     one.
# ID: Menulis di banyak tempat di disk itu lambat, menulis satu potongan panjang itu cepat. Jadi kumpulkan
#     nilai baru di memori, lalu tulis sebagai file baru yang terurut. File yang lebih baru menang atas yang
#     lebih tua. Menghapus berarti menulis "dihapus", kalau tidak, nilai lamanya akan muncul lagi. Sesekali
#     semua file dijadikan satu.
# ---------------------------------------------------------------------------
newest = {}
for file in ([("a", 1), ("b", 2)], [("a", None), ("c", 3)]):         # the oldest first / yang tertua dulu
    newest.update(file)
print(newest)                                           # {'a': None, 'b': 2, 'c': 3}


# ---------------------------------------------------------------------------
# 8. Many people at the same time (serializability)
# EN: Transactions run mixed, but the result must be as if they had run one after the other. Two steps are in
#     conflict if they touch the same item and one of them writes. Every conflict is an arrow: this one before
#     that one. If the arrows form a circle, the mix was wrong, and the database has to stop one of them.
# ID: Transaksi berjalan bercampur, tapi hasilnya harus seolah-olah berjalan satu per satu. Dua langkah
#     berkonflik kalau menyentuh item yang sama dan salah satunya menulis. Setiap konflik adalah panah: yang
#     ini sebelum yang itu. Kalau panah-panahnya membentuk lingkaran, campurannya salah, dan database harus
#     menghentikan salah satunya.
# ---------------------------------------------------------------------------
steps = [("A", "read"), ("B", "write"), ("A", "write")]
for one, two in itertools.combinations(steps, 2):
    if one[0] != two[0] and "write" in (one[1], two[1]):
        print(one[0], "before / sebelum", two[0])
print("A circle! / Lingkaran!")


# ---------------------------------------------------------------------------
# 9. The tree behind an index (B-tree)
# EN: A binary tree with a million keys has 20 levels, so 20 slow looks on the disk. A B-tree puts hundreds of
#     keys into one node, then 3 levels are enough. It only grows at the top: a node that is too full is cut
#     in the middle, and the middle key goes up. So all leaves stay equally deep.
# ID: Pohon biner dengan sejuta key punya 20 tingkat, jadi 20 kali pencarian lambat di disk. B-tree menaruh
#     ratusan key di satu node, lalu 3 tingkat sudah cukup. Ia hanya tumbuh di atas: node yang terlalu penuh
#     dipotong di tengah, dan key tengahnya naik. Jadi semua daun tetap sama dalamnya.
# ---------------------------------------------------------------------------
keys = [10, 20, 30, 40, 50]
middle = len(keys) // 2
print(keys[:middle], "up / naik:", keys[middle], keys[middle + 1:])  # [10, 20] up / naik: 30 [40, 50]
print("35 goes to child / 35 masuk ke anak", sum(key < 35 for key in keys))  # 35 goes to child / 35 masuk ke anak 3


# ---------------------------------------------------------------------------
# 10. The best plan (query planner)
# EN: SQL says what you want, not how to get it. The database compares many plans and takes the cheapest one.
#     The order of the joins can make a query 1000 times faster. For the best way to a set of tables, only the
#     best way to the smaller sets matters (dynamic programming). A set can be written as a number: bit i is 1
#     if table i is in it (Topic 47).
# ID: SQL mengatakan apa yang kamu mau, bukan cara mendapatkannya. Database membandingkan banyak rencana dan
#     mengambil yang termurah. Urutan join bisa membuat query 1000 kali lebih cepat. Untuk cara terbaik menuju
#     sekumpulan tabel, hanya cara terbaik ke kumpulan yang lebih kecil yang penting (dynamic programming).
#     Sebuah kumpulan bisa ditulis sebagai angka: bit i bernilai 1 kalau tabel i ada di dalamnya (Topik 47).
# ---------------------------------------------------------------------------
tables = 0b1011
print([table for table in range(4) if tables >> table & 1], bin(tables ^ 1 << 1))  # [0, 1, 3] 0b1001
conn.execute("CREATE TABLE students(number INTEGER, name TEXT)")
conn.execute("CREATE INDEX by_number ON students(number)")
for question in ("name = 'Ani'", "number = 5"):
    print(question, "->", conn.execute(f"EXPLAIN QUERY PLAN SELECT * FROM students WHERE {question}").fetchone()[-1])
conn.close()


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - An index on every column: reading gets faster, but every INSERT has to change all of them.
#     - Trusting the "maybe" of a Bloom filter. It only saves work when it says no.
#     - Deleting a key only in the newest place: an older file brings it back.
#     - Reading a whole file with list(...) when one value at a time is enough.
#     - Guessing why a query is slow. Ask with EXPLAIN QUERY PLAN: SCAN reads everything, SEARCH uses an index.
# ID: - Index di setiap kolom: membaca jadi lebih cepat, tapi setiap INSERT harus mengubah semuanya.
#     - Mempercayai "mungkin" dari Bloom filter. Ia hanya menghemat kerja saat menjawab tidak.
#     - Menghapus key hanya di tempat terbaru: file yang lebih tua memunculkannya lagi.
#     - Membaca seluruh file dengan list(...) padahal satu nilai setiap kali sudah cukup.
#     - Menebak kenapa sebuah query lambat. Tanyakan dengan EXPLAIN QUERY PLAN: SCAN membaca semuanya, SEARCH
#       memakai index.
# ---------------------------------------------------------------------------
