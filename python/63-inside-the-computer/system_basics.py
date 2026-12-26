"""
Topic 63 - Inside the Computer
Topik 63 - Isi Komputer
==============================
EN: Topics covered in this lesson file. Read it before system_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum system_exercises_unsolved.py.

    1. Every program has its own memory    | Setiap program punya memori sendiri
    2. The memory is full                  | Memorinya penuh
    3. Holes in the memory                 | Lubang di memori
    4. Files are chains of blocks          | File adalah rantai blok
    5. The slow arm of the disk            | Lengan disk yang lambat
    6. XOR brings a dead disk back         | XOR menghidupkan disk yang mati
    7. Bits that check other bits          | Bit yang memeriksa bit lain
    8. Everybody waits, nobody finishes    | Semua menunggu, tidak ada yang selesai
    9. When the power goes out             | Saat listrik padam
   10. Common mistakes                     | Kesalahan umum

Run this file:  python system_basics.py
EN: You need Topic 12, and part 1 of Topic 47 (binary numbers, ^). It goes well with a course about operating
    systems, together with Topic 49.
ID: Kamu butuh Topik 12, dan bagian 1 dari Topik 47 (bilangan biner, ^). Cocok sebagai teman kuliah Sistem
    Operasi, bersama Topik 49.
"""


# ---------------------------------------------------------------------------
# 1. Every program has its own memory (paging)
# EN: Two programs can both write to "address 5" without disturbing each other. The computer translates every
#     address: it cuts the memory into pages of the same size (often 4096 bytes), and a table says in which
#     real frame each page is. divmod gives the page and the place inside it at once. The place inside the
#     page stays the same. If the page isn't in the table, the operating system loads it from the disk: a page
#     fault.
# ID: Dua program bisa sama-sama menulis ke "alamat 5" tanpa saling mengganggu. Komputer menerjemahkan setiap
#     alamat: memorinya dipotong menjadi page yang sama besar (sering 4096 byte), dan sebuah table mengatakan
#     di frame asli mana setiap page berada. divmod memberi page dan tempat di dalamnya sekaligus. Tempat di
#     dalam page tetap sama. Kalau page-nya tidak ada di table, sistem operasi memuatnya dari disk: page
#     fault.
# ---------------------------------------------------------------------------
page, place = divmod(2350, 1000)
table = {0: 4, 2: 0}
print(page, place, "real address / alamat asli:", table[page] * 1000 + place)  # 2 350 real address / alamat asli: 350
print(table.get(1), table.get(2))                                    # frame 0 is a real frame, None means missing / frame 0 adalah frame sungguhan, None berarti tidak ada


# ---------------------------------------------------------------------------
# 2. The memory is full
# EN: Loading from the disk is thousands of times slower than reading the memory. So it matters which page has
#     to go. FIFO: the one that came first. LRU: the one that wasn't used for the longest time. The best rule
#     would be: the one that is needed again latest, but nobody knows the future. You can still calculate it
#     afterwards and use it as a ruler for the others.
# ID: Memuat dari disk ribuan kali lebih lambat daripada membaca memori. Jadi penting page mana yang harus
#     pergi. FIFO: yang datang paling dulu. LRU: yang paling lama tidak dipakai. Aturan terbaik adalah: yang
#     dibutuhkan lagi paling lama dari sekarang, tapi tidak ada yang tahu masa depan. Kamu tetap bisa
#     menghitungnya setelah semuanya selesai dan memakainya sebagai penggaris untuk aturan lain.
# ---------------------------------------------------------------------------
memory = ["A", "B", "C"]                                             # A was loaded first / A dimuat paling dulu
memory = (memory + ["D"])[-3:]                                       # room for 3: the last three stay / tempat untuk 3: tiga terakhir tetap
print(memory)                                           # ['B', 'C', 'D']
future = ["B", "D", "B", "C"]
print({page: future.index(page) for page in ("B", "C", "D")})        # C is needed again latest / C dibutuhkan lagi paling lama


# ---------------------------------------------------------------------------
# 3. Holes in the memory
# EN: Programs come and go, and holes stay behind. A hole can be too small although there is enough room in
#     total (fragmentation). First fit: go through the used pieces from the lowest to the highest, and look at
#     the gap before each one. If you calculate the gaps from the used pieces, neighboring holes join by
#     themselves.
# ID: Program datang dan pergi, dan lubangnya tertinggal. Sebuah lubang bisa terlalu kecil walaupun total
#     tempatnya cukup (fragmentasi). First fit: lewati potongan yang terpakai dari yang terendah ke tertinggi,
#     dan lihat celah sebelum masing-masing. Kalau kamu menghitung celah dari potongan yang terpakai, lubang
#     yang bersebelahan bergabung dengan sendirinya.
# ---------------------------------------------------------------------------
used, free_from = [(2, 5), (9, 10)], 0                               # (first place, first place after it) / (tempat pertama, tempat pertama setelahnya)
for begin, end in used + [(12, 12)]:                                 # the end of the memory as a last piece / akhir memori sebagai potongan terakhir
    print(f"hole / lubang: {free_from} to {begin}, {begin - free_from} places")
    free_from = end


# ---------------------------------------------------------------------------
# 4. Files are chains of blocks
# EN: A disk stores blocks of the same size. A long file rarely finds enough blocks side by side, so a table
#     remembers for each block which one comes next. If the table is damaged, a chain can run in a circle:
#     remember the blocks that you have already seen.
# ID: Disk menyimpan blok yang sama besar. File panjang jarang menemukan cukup blok yang berdampingan, jadi
#     sebuah table mengingat untuk setiap blok, blok mana yang berikutnya. Kalau table-nya rusak, rantainya
#     bisa berputar-putar: ingat blok yang sudah kamu lihat.
# ---------------------------------------------------------------------------
following, number, way = [3, -1, 0, 1], 2, []
while number != -1:
    way.append(number)
    number = following[number]
print(way)                                              # [2, 0, 3, 1]


# ---------------------------------------------------------------------------
# 5. The slow arm of the disk
# EN: A hard disk has an arm that must move to the right track. Serving the requests in the order in which
#     they came makes it jump back and forth. Like an elevator, it is better to go in one direction first,
#     take everybody on the way, and then turn around. An SSD has no arm, so it doesn't need this.
# ID: Hard disk punya lengan yang harus bergerak ke track yang tepat. Melayani permintaan sesuai urutan
#     datangnya membuat lengannya melompat bolak-balik. Seperti lift, lebih baik bergerak ke satu arah dulu,
#     melayani semua yang dilewati, lalu berbalik. SSD tidak punya lengan, jadi tidak membutuhkannya.
# ---------------------------------------------------------------------------
for order in ([80, 10, 90, 20], [80, 90, 20, 10]):
    print(order, sum(abs(a - b) for a, b in zip([50] + order, order)))


# ---------------------------------------------------------------------------
# 6. XOR brings a dead disk back
# EN: ^ compares bits: different gives 1, equal gives 0. The important part: a ^ b ^ b is a again. So save the
#     XOR of all disks on one more disk. If any one disk dies, the XOR of all the others is exactly what was
#     on it. If you go through a bytes object, you get numbers from 0 to 255, and bytes(...) makes a bytes
#     object from such numbers.
# ID: ^ membandingkan bit: berbeda menghasilkan 1, sama menghasilkan 0. Yang penting: a ^ b ^ b kembali
#     menjadi a. Jadi simpan XOR dari semua disk di satu disk tambahan. Kalau salah satu disk mati, XOR dari
#     semua yang lain persis sama dengan isinya. Kalau kamu melewati objek bytes, kamu mendapat angka 0 sampai
#     255, dan bytes(...) membuat objek bytes dari angka seperti itu.
# ---------------------------------------------------------------------------
print(12 ^ 10, 12 ^ 10 ^ 10)                            # 6 12
first, second = b"kucing", b"anjing"
extra = bytes(a ^ b for a, b in zip(first, second))
print(bytes(a ^ b for a, b in zip(first, extra)))       # b'anjing'


# ---------------------------------------------------------------------------
# 7. Bits that check other bits (Hamming)
# EN: One additional bit that makes the number of ones even (parity) tells you THAT one bit is wrong, but not
#     which one. Richard Hamming put check bits at the places 1, 2 and 4, chosen so that the XOR of the
#     numbers of all places with a 1 is 0. If one bit changes, the XOR becomes exactly the number of this
#     place, no matter whether it was a 0 or a 1. Computer memory for servers and QR codes use ideas like
#     this.
# ID: Satu bit tambahan yang membuat jumlah angka satu menjadi genap (parity) memberi tahu BAHWA ada satu bit
#     yang salah, tapi bukan yang mana. Richard Hamming menaruh bit pemeriksa di tempat 1, 2, dan 4, dipilih
#     sehingga XOR dari nomor semua tempat yang berisi 1 adalah 0. Kalau satu bit berubah, XOR-nya menjadi
#     persis nomor tempat itu, entah tadinya 0 atau 1. Memori komputer untuk server dan QR code memakai ide
#     seperti ini.
# ---------------------------------------------------------------------------
for bits in ([1, 1, 1, 0, 0, 0, 0], [1, 1, 1, 0, 0, 1, 0]):
    places = [place for place, bit in enumerate(bits, start=1) if bit == 1]
    total = 0
    for place in places:
        total ^= place
    print(bits, places, "->", total)


# ---------------------------------------------------------------------------
# 8. Everybody waits, nobody finishes (deadlock)
# EN: Ani has the printer and waits for the camera, Budi has the camera and waits for the printer: a deadlock
#     (Topic 49). The banker's algorithm looks ahead: is there still an order in which everybody can finish?
#     Look for anybody who can finish with what is free now. They give everything back, so there is never less
#     than before. That is why it doesn't matter whom you take first.
# ID: Ani memegang printer dan menunggu kamera, Budi memegang kamera dan menunggu printer: deadlock (Topik
#     49). Banker's algorithm melihat ke depan: apakah masih ada urutan di mana semuanya bisa selesai? Cari
#     siapa saja yang bisa selesai dengan yang bebas sekarang. Ia mengembalikan semuanya, jadi yang bebas
#     tidak pernah lebih sedikit dari sebelumnya. Karena itu tidak masalah siapa yang kamu ambil lebih dulu.
# ---------------------------------------------------------------------------
free, wants = [1, 2], [1, 0]
print(all(want <= there for want, there in zip(wants, free)))  # True
print([there + back for there, back in zip(free, [0, 3])])  # [1, 5]


# ---------------------------------------------------------------------------
# 9. When the power goes out
# EN: Sending money means two changes. If the power goes out between them, the money is gone. So a database
#     writes its plan into a journal first (write-ahead log). After the restart it reads the journal: what
#     belongs to a finished job is done again, from front to back. What belongs to an unfinished job is
#     undone, from back to front, because the oldest "old" value is the right one. Doing something again that
#     was already done does no harm: x = 5 twice is still 5.
# ID: Mengirim uang berarti dua perubahan. Kalau listrik padam di antaranya, uangnya hilang. Jadi database
#     menulis rencananya ke jurnal dulu (write-ahead log). Setelah menyala lagi, ia membaca jurnalnya: yang
#     termasuk job yang selesai dikerjakan ulang, dari depan ke belakang. Yang termasuk job yang belum selesai
#     dibatalkan, dari belakang ke depan, karena nilai "old" yang paling awal adalah yang benar. Mengerjakan
#     ulang sesuatu yang sudah dikerjakan tidak berbahaya: x = 5 dua kali tetap 5.
# ---------------------------------------------------------------------------
disk, steps = {"x": 3}, [("x", 1, 2), ("x", 2, 3)]                   # (key, old, new)
for key, old, new in reversed(steps):
    disk[key] = old
    print(disk)


# ---------------------------------------------------------------------------
# 10. Common mistakes
# EN: - `if table.get(page):` treats frame 0 like a missing page. Ask `if page in table:`.
#     - Moving a page to the back when it is used. That is LRU, not FIFO.
#     - Following a chain without remembering where you were. On a damaged disk it never ends.
#     - Thinking that RAID is a backup. A deleted file is deleted on all disks.
#     - Undoing from front to back. Then a value from the middle stays.
#     - Changing the lists you received: copy `free` before you calculate with it.
# ID: - `if table.get(page):` menganggap frame 0 seperti page yang tidak ada. Tanyakan `if page in table:`.
#     - Memindahkan page ke belakang saat dipakai. Itu LRU, bukan FIFO.
#     - Mengikuti rantai tanpa mengingat di mana kamu tadi. Di disk yang rusak, itu tidak pernah berakhir.
#     - Mengira RAID adalah backup. File yang dihapus akan terhapus di semua disk.
#     - Membatalkan dari depan ke belakang. Maka nilai dari tengah yang tertinggal.
#     - Mengubah list yang kamu terima: salin `free` sebelum menghitung dengannya.
# ---------------------------------------------------------------------------
