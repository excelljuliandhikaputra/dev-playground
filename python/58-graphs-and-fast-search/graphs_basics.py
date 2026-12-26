"""
Topic 58 - Graphs and Fast Search
Topik 58 - Graf dan Pencarian Cepat
===================================
EN: Topics covered in this lesson file. Read it before graphs_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum graphs_exercises_unsolved.py.

    1. An order that works                 | Urutan yang bisa dijalani
    2. Teams with a boss: union-find       | Tim dengan ketua: union-find
    3. The cheapest network                | Jaringan termurah
    4. Sorted words are neighbors          | Kata terurut saling bertetangga
    5. Never compare twice: KMP            | Jangan membandingkan dua kali: KMP
    6. Sums of blocks: the Fenwick tree    | Jumlah per blok: Fenwick tree
    7. What was used last? LRU             | Apa yang terakhir dipakai? LRU
    8. The critical path                   | Jalur kritis
    9. Sharing out jobs: matching          | Membagi pekerjaan: matching
   10. Water through pipes: flow           | Air melalui pipa: flow
   11. Common mistakes                     | Kesalahan umum

Run this file:  python graphs_basics.py
EN: You need Topic 12. Topic 38 (heap, graph) helps. It goes well with courses about data structures, graphs,
    and project management.
ID: Kamu butuh Topik 12. Topik 38 (heap, graf) membantu. Cocok sebagai teman kuliah Struktur Data, Graf, dan
    Manajemen Proyek.
"""

import bisect
import heapq


# ---------------------------------------------------------------------------
# 1. An order that works (topological sort)
# EN: Count for every course how many others it still waits for. The ones with 0 are ready. Take one, and
#     cross it off from all courses that waited for it: some of them are ready now. If nothing is ready but
#     courses are left, they wait for each other in a circle. A heap always gives you the smallest ready item:
#     heappush puts in, heappop takes out the smallest.
# ID: Hitung untuk setiap mata kuliah berapa mata kuliah lain yang masih ditunggunya. Yang bernilai 0 sudah
#     siap. Ambil satu, lalu coret dari semua yang menunggunya: beberapa di antaranya sekarang siap. Kalau
#     tidak ada yang siap tapi masih ada sisa, mereka saling menunggu dalam lingkaran. Heap selalu memberimu
#     item siap yang terkecil: heappush memasukkan, heappop mengeluarkan yang terkecil.
# ---------------------------------------------------------------------------
waiting = {"shoes": 1, "socks": 0, "hat": 0}                         # shoes wait for socks / sepatu menunggu kaus kaki
opens = {"socks": ["shoes"]}
ready, order = ["hat", "socks"], []
while ready:
    item = heapq.heappop(ready)
    order.append(item)
    for after in opens.get(item, []):
        waiting[after] -= 1
        if waiting[after] == 0:
            heapq.heappush(ready, after)
print(order)                                            # ['hat', 'socks', 'shoes']


# ---------------------------------------------------------------------------
# 2. Teams with a boss (union-find)
# EN: Every person points to a boss, and that one maybe to another boss. The one at the top has no boss: that
#     is the name of the team. Two people are in the same team if they have the same top boss. To join two
#     teams, one top boss gets the other one as a boss: a single change, no matter how big the teams are. Two
#     tricks keep the ways short. The boss of the bigger team stays on top, and on the way up, everybody gets
#     a boss who is further up.
# ID: Setiap orang menunjuk ke seorang ketua, dan ketua itu mungkin menunjuk ke ketua lain. Yang paling atas
#     tidak punya ketua: itulah nama timnya. Dua orang satu tim kalau ketua teratasnya sama. Untuk
#     menggabungkan dua tim, satu ketua teratas mendapat ketua teratas lainnya: satu perubahan saja, sebesar
#     apa pun timnya. Dua trik membuat jalannya tetap pendek. Ketua tim yang lebih besar tetap di atas, dan
#     dalam perjalanan ke atas, setiap orang mendapat ketua yang lebih tinggi.
# ---------------------------------------------------------------------------
boss = {"Ani": "Budi", "Budi": "Citra", "Dedi": "Citra"}


def top(person):
    while person in boss:
        person = boss[person]
    return person


print(top("Ani"), top("Dedi"), top("Eka"), top("Ani") == top("Dedi"))  # Citra Citra Eka True


# ---------------------------------------------------------------------------
# 3. The cheapest network (Kruskal)
# EN: Which cables connect all buildings for the lowest price? Go through all cables, cheapest first. Take a
#     cable if it joins two teams that weren't connected yet, otherwise it would only make a circle. With n
#     buildings you always need n - 1 cables. If you find fewer, some buildings can't be reached.
# ID: Kabel mana yang menghubungkan semua gedung dengan harga termurah? Periksa semua kabel, yang termurah
#     dulu. Ambil sebuah kabel kalau ia menggabungkan dua tim yang belum terhubung, kalau tidak, ia hanya
#     membuat lingkaran. Dengan n gedung kamu selalu butuh n - 1 kabel. Kalau dapatnya kurang, ada gedung yang
#     tidak bisa dijangkau.
# ---------------------------------------------------------------------------
print(sorted([(5, "A", "B"), (2, "C", "A"), (2, "B", "C")]))  # [(2, 'B', 'C'), (2, 'C', 'A'), (5, 'A', 'B')]


# ---------------------------------------------------------------------------
# 4. Sorted words are neighbors
# EN: In a dictionary, all words that begin with "ma" stand together. So sort once, find the first place with
#     bisect.bisect_left (it halves the list again and again), and walk to the right as long as the words fit.
#     Another way is a tree with one letter per step, a trie: it also begins at the first letter and never
#     looks at words with another beginning.
# ID: Di kamus, semua kata yang diawali "ma" berdiri berdekatan. Jadi urutkan sekali, cari tempat pertamanya
#     dengan bisect.bisect_left (ia membelah dua list berulang kali), lalu berjalan ke kanan selama katanya
#     cocok. Cara lain adalah pohon dengan satu huruf per langkah, yaitu trie: ia juga mulai dari huruf
#     pertama dan tidak pernah melihat kata dengan awalan lain.
# ---------------------------------------------------------------------------
row = sorted(["tugas", "makan", "main", "kopi", "malam"])
place = bisect.bisect_left(row, "ma")
print(row, place, row[place].startswith("ma"))          # ['kopi', 'main', 'makan', 'malam', 'tugas'] 1 True
print(sorted(["main", "makan", "kopi"], key=lambda word: (-len(word), word)))  # ['makan', 'kopi', 'main']


# ---------------------------------------------------------------------------
# 5. Never compare twice (Knuth-Morris-Pratt)
# EN: You search 1 1 2 and have already seen 1 1, but the next note is 1, not 2. Don't begin again: the last 1
#     can be the beginning of a new try. Prepare a list for the melody: back[i] says how long the longest
#     beginning is that also stands at the END of the first i + 1 notes. After a wrong note, go on with this
#     length. For 1 2 1 2 3 the list is 0 0 1 2 0.
# ID: Kamu mencari 1 1 2 dan sudah melihat 1 1, tapi nada berikutnya 1, bukan 2. Jangan mulai lagi dari awal:
#     angka 1 terakhir bisa menjadi awal percobaan baru. Siapkan sebuah list untuk melodinya: back[i] berisi
#     panjang awalan terpanjang yang juga berdiri di AKHIR dari i + 1 nada pertama. Setelah nada yang salah,
#     lanjutkan dengan panjang ini. Untuk 1 2 1 2 3 list-nya 0 0 1 2 0.
# ---------------------------------------------------------------------------
melody = [1, 2, 1, 2, 3]
for size in range(1, 6):
    begin = melody[:size]
    print(max(long for long in range(size) if begin[:long] == begin[size - long:]), end=" ")
print()


# ---------------------------------------------------------------------------
# 6. Sums of blocks (Fenwick tree)
# EN: Place 8 stores the sum of the days 1-8, place 12 the days 9-12, place 13 only day 13. So the sum of the
#     days 1-13 is only three numbers: 13, 12, 8. How long is the block of a place? As long as its lowest bit
#     that is 1: place & -place. Subtract it to go to the block before, add it to go to the next bigger block
#     that contains this day. The blocks begin with place 1, not 0. A simpler way with the same idea: one sum
#     per 300 days.
# ID: Tempat 8 menyimpan jumlah hari 1-8, tempat 12 hari 9-12, tempat 13 hanya hari 13. Jadi jumlah hari 1-13
#     hanya tiga angka: 13, 12, 8. Seberapa panjang blok sebuah tempat? Sepanjang bit 1 terendahnya: place &
#     -place. Kurangi untuk pergi ke blok sebelumnya, tambahkan untuk pergi ke blok lebih besar berikutnya
#     yang memuat hari ini. Bloknya mulai dari tempat 1, bukan 0. Cara yang lebih sederhana dengan ide yang
#     sama: satu jumlah per 300 hari.
# ---------------------------------------------------------------------------
print([(place, place & -place) for place in (13, 12, 8)])  # [(13, 1), (12, 4), (8, 8)]
place = 5
while place <= 16:                                                   # all blocks that contain day 5 / semua blok yang memuat hari 5
    print(place, end=" ")
    place += place & -place
print()


# ---------------------------------------------------------------------------
# 7. What was used last? (LRU cache)
# EN: A dict keeps its keys in the order in which they were put in. If you take a key out and put it in again,
#     it moves to the end. So the first key is always the one that nobody has used for the longest time:
#     next(iter(d)) returns it, without a loop. Your computer does the same with memory pages, and your
#     browser with pictures.
# ID: Dict menyimpan key-nya dalam urutan saat dimasukkan. Kalau kamu mengeluarkan sebuah key lalu
#     memasukkannya lagi, ia pindah ke akhir. Jadi key pertama selalu yang paling lama tidak dipakai:
#     next(iter(d)) mengembalikannya, tanpa loop. Komputermu melakukan hal yang sama dengan halaman memori,
#     dan browsermu dengan gambar.
# ---------------------------------------------------------------------------
used = {"a": 1, "b": 2, "c": 3}
used["a"] = used.pop("a")
print(list(used), next(iter(used)))                     # ['b', 'c', 'a'] b


# ---------------------------------------------------------------------------
# 8. The critical path
# EN: A task can begin when all tasks before it are finished: end = days + the latest end of those. Go through
#     the tasks in an order that works (part 1). The biggest end is the length of the project. Now go
#     backward: how late may a task end without delaying the project? The latest allowed end minus the days of
#     a later task is a limit for all tasks before it. If the end and the latest allowed end are the same,
#     there is no spare time: the task is critical.
# ID: Sebuah tugas bisa mulai kalau semua tugas sebelumnya selesai: akhir = hari + akhir paling lambat dari
#     tugas-tugas itu. Lewati tugasnya dalam urutan yang bisa dijalani (bagian 1). Akhir terbesar adalah
#     panjang proyeknya. Sekarang berjalan mundur: selambat apa sebuah tugas boleh selesai tanpa menunda
#     proyek? Akhir paling lambat dari sebuah tugas dikurangi harinya adalah batas untuk semua tugas
#     sebelumnya. Kalau akhir dan akhir paling lambatnya sama, tidak ada waktu cadangan: tugasnya kritis.
# ---------------------------------------------------------------------------
ends = {"buy": 2}
ends["cook"] = 3 + max((ends[other] for other in ["buy"]), default=0)
print(ends, max(ends.values()), max([], default=0))     # {'buy': 2, 'cook': 5} 5 0


# ---------------------------------------------------------------------------
# 9. Sharing out jobs (bipartite matching)
# EN: Ani takes the lab. Budi can only do the lab. Don't give up: ask Ani whether she can do something else.
#     Maybe she has to ask somebody else, too. This is a function that calls itself. Remember which jobs were
#     already asked for in this round, otherwise people send each other around in a circle.
# ID: Ani mengambil lab. Budi hanya bisa di lab. Jangan menyerah: tanyakan ke Ani apakah ia bisa mengerjakan
#     yang lain. Mungkin ia juga harus bertanya ke orang lain. Ini fungsi yang memanggil dirinya sendiri.
#     Ingat pekerjaan mana yang sudah ditanyakan di putaran ini, kalau tidak, orang-orang saling melempar
#     dalam lingkaran.
# ---------------------------------------------------------------------------
wishes, owner = {"Ani": ["lab", "library"], "Budi": ["lab"]}, {"lab": "Ani"}
other = next(job for job in wishes["Ani"] if job not in owner)       # Ani moves / Ani pindah
owner[other], owner["lab"] = "Ani", "Budi"
print(owner)                                            # {'lab': 'Budi', 'library': 'Ani'}


# ---------------------------------------------------------------------------
# 10. Water through pipes (maximum flow)
# EN: Find a way from the source to the sink where every pipe has free space, and send as much as fits through
#     the narrowest one. Repeat. The trick: after sending 3 liters from a to b, note 3 liters of free space
#     from b to a. A later way may use it. That doesn't send water backward, it only takes back a decision
#     that was wrong. The answer is as big as the narrowest cut through the city: the pipes that you would
#     have to close to stop all water. Traffic, the internet and the jobs of part 9 are the same problem.
# ID: Cari jalan dari source ke sink di mana setiap pipa masih punya ruang, lalu kirim sebanyak yang muat di
#     pipa tersempit. Ulangi. Triknya: setelah mengirim 3 liter dari a ke b, catat 3 liter ruang kosong dari b
#     ke a. Jalan berikutnya boleh memakainya. Itu tidak mengirim air mundur, hanya membatalkan keputusan yang
#     salah. Jawabannya sebesar potongan tersempit di kota: pipa-pipa yang harus kamu tutup untuk menghentikan
#     semua air. Lalu lintas, internet, dan pekerjaan di bagian 9 adalah masalah yang sama.
# ---------------------------------------------------------------------------
free = {("s", "a"): 5, ("a", "t"): 3, ("a", "s"): 0, ("t", "a"): 0}
way = [("s", "a"), ("a", "t")]
most = min(free[step] for step in way)
for a, b in way:
    free[a, b] -= most
    free[b, a] += most
print(most, free)                                       # 3 {('s', 'a'): 2, ('a', 't'): 0, ('a', 's'): 3, ('t', 'a'): 3}


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - `x in list` inside a loop. With 50000 items, that is 50000 * 50000 steps. Use a set or a dict.
#     - list.pop(0) or list.insert(0, x) in a loop: every time, all other items move. Go through a growing
#       list instead.
#     - Recursion that goes 1000 or more steps deep, for example up a long chain of bosses. Use while.
#     - Building the big thing again for every question. Prepare once in __init__, then answer quickly.
#     - Choosing the complicated way for 20 items. Then the simple loop is better.
# ID: - `x in list` di dalam loop. Dengan 50000 item, itu 50000 * 50000 langkah. Pakai set atau dict.
#     - list.pop(0) atau list.insert(0, x) di dalam loop: setiap kali, semua item lain bergeser. Lebih baik
#       lewati list yang terus bertambah.
#     - Rekursi sedalam 1000 langkah atau lebih, misalnya menaiki rantai ketua yang panjang. Pakai while.
#     - Membangun hal besarnya lagi untuk setiap pertanyaan. Siapkan sekali di __init__, lalu jawab dengan cepat.
#     - Memilih cara yang rumit untuk 20 item. Untuk itu loop sederhana lebih baik.
# ---------------------------------------------------------------------------
