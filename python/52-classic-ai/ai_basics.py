"""
Topic 52 - Classic AI
Topik 52 - Kecerdasan Buatan Klasik
===================================
EN: Topics covered in this lesson file. Read it before ai_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum ai_exercises_unsolved.py.

    1. AI without training data            | AI tanpa data latih
    2. A guess that helps: heuristics      | Tebakan yang membantu: heuristik
    3. A little bit true: fuzzy logic      | Sedikit benar: logika fuzzy
    4. If this, then that: expert systems  | Jika ini, maka itu: sistem pakar
    5. How sure? Certainty factors         | Seberapa yakin? Certainty factor
    6. From degrees to a decision          | Dari derajat ke keputusan
    7. A*: search with a compass           | A*: mencari dengan kompas
    8. Minimax: the other one is clever    | Minimax: lawan juga pintar
    9. Alpha-beta: skip bad moves          | Alpha-beta: lewati langkah buruk
   10. Evolution: genetic algorithms       | Evolusi: algoritma genetika
   11. Rewards: Q-learning                 | Hadiah: Q-learning
   12. Common mistakes                     | Kesalahan umum

Run this file:  python ai_basics.py
EN: You need Topic 24 (recursion) and Topic 38 (heap, Dijkstra). Sections 3-6 only need Topic 12.
ID: Kamu butuh Topik 24 (rekursi) dan Topik 38 (heap, Dijkstra). Bagian 3-6 hanya butuh Topik 12.
"""

import heapq
import random


# ---------------------------------------------------------------------------
# 1. AI without training data
# EN: Before neural networks, "artificial intelligence" meant: write down what an expert knows, or let the
#     computer try out possibilities in a clever order. Your navigation app, chess programs and many control
#     systems still work like this. You can explain every answer, and you don't need thousands of examples.
# ID: Sebelum ada neural network, "kecerdasan buatan" berarti: tuliskan yang diketahui seorang pakar, atau
#     biarkan komputer mencoba kemungkinan dengan urutan yang cerdas. Aplikasi navigasi, program catur, dan
#     banyak sistem kendali masih bekerja seperti ini. Setiap jawabannya bisa dijelaskan, dan kamu tidak butuh
#     ribuan contoh.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. A guess that helps: heuristics
# EN: How far is it to the goal? You don't know exactly, but "3 rows and 2 columns away" means at least 5
#     steps. Such a quick guess is called a heuristic. For A* it must never be too high, otherwise the search
#     may throw away the best way.
# ID: Seberapa jauh ke tujuan? Kamu tidak tahu persis, tapi "beda 3 baris dan 2 kolom" berarti minimal 5
#     langkah. Tebakan cepat seperti ini disebut heuristik. Untuk A*, tebakannya tidak boleh terlalu tinggi,
#     karena pencariannya bisa membuang jalan terbaik.
# ---------------------------------------------------------------------------
me, goal = (1, 1), (4, 3)
print(abs(me[0] - goal[0]) + abs(me[1] - goal[1]))      # 5


# ---------------------------------------------------------------------------
# 3. A little bit true: fuzzy logic
# EN: Is 24.9 degrees "warm" and 25.0 degrees "hot"? People don't think like that. In fuzzy logic a sentence
#     can be 0.3 true. On a rising line you calculate it with: how far am I already, divided by how long is
#     the whole way.
# ID: Apakah 24.9 derajat itu "hangat" dan 25.0 derajat itu "panas"? Manusia tidak berpikir seperti itu. Di
#     logika fuzzy, sebuah kalimat bisa benar sebesar 0.3. Pada garis yang naik, hitungannya: sudah sejauh
#     mana, dibagi panjang seluruh jalannya.
# ---------------------------------------------------------------------------
cold_until, warm_from = 18, 24
for x in (18, 19.5, 24):
    print(x, (x - cold_until) / (warm_from - cold_until))
    # 18 0.0
    # 19.5 0.25
    # 24 1.0


# ---------------------------------------------------------------------------
# 4. If this, then that: expert systems
# EN: An expert writes rules: IF no light AND cable ok THEN no power. The program starts with the facts and
#     uses every rule whose conditions are all known. This is called forward chaining. A new fact can wake up
#     a rule that you already passed, so go through the list again until a whole round brings nothing new.
# ID: Seorang pakar menulis aturan: JIKA lampu mati DAN kabel aman MAKA tidak ada listrik. Programnya mulai
#     dari fakta dan memakai setiap aturan yang semua syaratnya diketahui. Ini disebut forward chaining. Fakta
#     baru bisa membangunkan aturan yang sudah kamu lewati, jadi telusuri lagi listnya sampai satu putaran
#     penuh tidak menghasilkan apa pun.
# ---------------------------------------------------------------------------
known = {"rain", "no umbrella"}
print(all(condition in known for condition in ["rain", "no umbrella"]), all(condition in known for condition in ["rain", "cold"]))  # True False


# ---------------------------------------------------------------------------
# 5. How sure? Certainty factors
# EN: Rules are rarely 100% sure. A certainty factor goes from -1 (surely not) to 1 (surely). Evidence = how
#     sure the user is * how much the expert trusts the rule. The second piece of evidence only fills a part
#     of the gap that is still open, so the result never gets above 1. These are not chances: you can't
#     calculate with them like in Topic 46.
# ID: Aturan jarang 100% pasti. Certainty factor bernilai dari -1 (pasti tidak) sampai 1 (pasti). Bukti =
#     seberapa yakin penggunanya * seberapa pakar memercayai aturannya. Bukti kedua hanya mengisi sebagian
#     dari celah yang masih terbuka, jadi hasilnya tidak pernah melebihi 1. Ini bukan peluang: kamu tidak bisa
#     menghitungnya seperti di Topik 46.
# ---------------------------------------------------------------------------
first, second = 0.6, 0.5
print(first + second * (1 - first))                     # 0.8
print(round((0.6 + -0.2) / (1 - min(abs(0.6), abs(-0.2))), 2))  # 0.5


# ---------------------------------------------------------------------------
# 6. From degrees to a decision
# EN: Several rules can be a little bit true at the same time. "warm -> fan 40" is 0.5 true, "hot -> fan 100"
#     is 0.75 true. The answer is the average, and the truer rule counts more. With "and" a rule is only as
#     true as its weakest part, so take the smallest degree. This way with fixed numbers as output is called
#     Sugeno. You may also meet Mamdani and Tsukamoto: they begin in the same way, but the outputs are shapes,
#     too.
# ID: Beberapa aturan bisa sedikit benar pada saat yang sama. "hangat -> kipas 40" benar 0.5, "panas -> kipas
#     100" benar 0.75. Jawabannya adalah rata-rata, dan aturan yang lebih benar lebih berpengaruh. Dengan
#     "dan", sebuah aturan hanya sebenar bagian terlemahnya, jadi ambil derajat terkecil. Cara dengan angka
#     tetap sebagai output ini disebut Sugeno. Kamu mungkin juga bertemu Mamdani dan Tsukamoto: awalnya sama,
#     tapi output-nya juga berupa shape.
# ---------------------------------------------------------------------------
truths, outputs = [0.5, 0.75], [40, 100]
print(sum(t * o for t, o in zip(truths, outputs)) / sum(truths))  # 76.0


# ---------------------------------------------------------------------------
# 7. A*: search with a compass
# EN: Dijkstra (Topic 38) spreads in all directions, also away from the goal. A* sorts the waiting places by
#     cost so far + guess  instead of only the cost. Everything else stays the same: take the smallest one
#     from the heap, skip it if it is done, stop when the goal COMES OUT of the heap (not when you see it for
#     the first time: a cheaper way may still come). To know the path, remember for every place where you came
#     from, and walk back.
# ID: Dijkstra (Topik 38) menyebar ke semua arah, juga menjauhi tujuan. A* mengurutkan tempat yang menunggu
#     berdasarkan  biaya sejauh ini + tebakan, bukan hanya biayanya. Sisanya sama: ambil yang terkecil dari
#     heap, lewati kalau sudah selesai, berhenti saat goal KELUAR dari heap (bukan saat pertama kali terlihat:
#     jalan yang lebih murah masih mungkin datang). Untuk tahu jalurnya, ingat dari mana kamu datang di setiap
#     tempat, lalu telusuri mundur.
# ---------------------------------------------------------------------------
waiting = []
for cost, guess, place in ((2, 7, "away from the goal"), (3, 2, "towards the goal")):
    heapq.heappush(waiting, (cost + guess, cost, place))
print(heapq.heappop(waiting))                           # (5, 3, 'towards the goal')
before, path = {"C": "B", "B": "A"}, ["C"]
while path[-1] in before:
    path.append(before[path[-1]])
print(path[::-1])                                       # ['A', 'B', 'C']


# ---------------------------------------------------------------------------
# 8. Minimax: the other one is clever
# EN: In a game you don't decide alone. For every move of yours, assume that the other player gives the best
#     answer. So the value of a board is: the highest value of all boards I can reach, if it is my turn, and
#     the lowest one if it is the other player's turn. A finished board has a fixed value. That is a
#     recursion: ask the same question for every board one move later.
# ID: Di sebuah permainan kamu tidak memutuskan sendirian. Untuk setiap langkahmu, anggap lawan memberi
#     jawaban terbaik. Jadi nilai sebuah papan adalah: nilai tertinggi dari semua papan yang bisa kucapai,
#     kalau giliranku, dan yang terendah kalau giliran lawan. Papan yang sudah selesai punya nilai tetap. Itu
#     rekursi: tanyakan hal yang sama untuk setiap papan satu langkah kemudian.
# ---------------------------------------------------------------------------
after_my_move = {"left": [3, 12, 8], "middle": [2, 4, 6], "right": [14, 5, 2]}      # the answers the other player can choose from / pilihan jawaban lawan
print({move: min(answers) for move, answers in after_my_move.items()})  # {'left': 3, 'middle': 2, 'right': 2}
print(max((min(answers), move) for move, answers in after_my_move.items()))  # (3, 'left')
board = "XX.OO...."
print(board[:2] + "X" + board[3:])                      # XXXOO....


# ---------------------------------------------------------------------------
# 9. Alpha-beta: skip bad moves
# EN: Look at "middle" above. "left" already gives me 3 for sure. The first answer in "middle" is 2, so
#     "middle" is worth 2 or less. I will never choose it, so the 4 and the 6 don't matter. low is what the
#     high player already has for sure, high is what the low player already has for sure. When they meet,
#     stop. The answer stays exactly the same, but a chess program can look about twice as deep.
# ID: Lihat "middle" di atas. "left" sudah pasti memberiku 3. Jawaban pertama di "middle" adalah 2, jadi
#     "middle" bernilai 2 atau kurang. Aku tidak akan pernah memilihnya, jadi angka 4 dan 6 tidak penting. low
#     adalah nilai yang sudah pasti didapat pemain tinggi, high adalah nilai yang sudah pasti didapat pemain
#     rendah. Kalau keduanya bertemu, berhenti. Jawabannya tetap sama persis, tapi program catur bisa melihat
#     kira-kira dua kali lebih dalam.
# ---------------------------------------------------------------------------
low, looked = float("-inf"), 0
for answers in after_my_move.values():
    worst = float("inf")
    for answer in answers:
        looked += 1
        worst = min(worst, answer)
        if low >= worst:
            break
    low = max(low, worst)
print(low, "after looking at", looked, "of 9")          # 3 after looking at 7 of 9


# ---------------------------------------------------------------------------
# 10. Evolution: genetic algorithms
# EN: For some problems you can say how good a solution is, but not how to build the best one: a timetable for
#     40 classes, for example. Then start with random solutions, let good ones have children more often
#     (selection), mix two parents (crossover) and change a little at random (mutation). Keep the best ones
#     unchanged (elitism), otherwise you can lose them. You get a good solution, without a promise that it is
#     the best.
# ID: Untuk beberapa masalah kamu bisa menyebut seberapa bagus sebuah solusi, tapi tidak tahu cara membuat
#     yang terbaik: jadwal untuk 40 kelas, misalnya. Mulailah dari solusi acak, biarkan yang bagus lebih
#     sering punya anak (seleksi), campur dua orang tua (crossover), dan ubah sedikit secara acak (mutasi).
#     Simpan yang terbaik tanpa diubah (elitisme), kalau tidak, kamu bisa kehilangannya. Kamu mendapat solusi
#     yang bagus, tanpa janji bahwa itu yang terbaik.
# ---------------------------------------------------------------------------
rng = random.Random(1)
mother, father = "AAAAAA", "bbbbbb"
print("".join(rng.choice(pair) for pair in zip(mother, father)))  # AAbAbb
print(max(rng.sample([3, 9, 4, 1, 7, 5], 3)) >= 4)      # the best of 3 random ones is never one of the two worst / tidak pernah salah satu dari dua yang terburuk  # True


# ---------------------------------------------------------------------------
# 11. Rewards: Q-learning
# EN: A robot tries things and gets rewards. It writes down for every place and action how good this was:
#     Q(place, action). The trick: a step without a reward is good, too, if it leads to a good place. So the
#     target is  reward + 0.9 * the best value of the new place. The 0.9 makes later rewards smaller, so short
#     ways win. After many games the values flow back from the goal to the start. Now and then it must try
#     something random, otherwise it never finds a better way. dict.get(key, 0) gives 0 for everything it
#     doesn't know yet.
# ID: Robot mencoba berbagai hal dan mendapat hadiah. Untuk setiap tempat dan aksi, ia mencatat seberapa bagus
#     hasilnya: Q(tempat, aksi). Kuncinya: langkah tanpa hadiah juga bagus, kalau membawanya ke tempat yang
#     bagus. Jadi targetnya adalah  hadiah + 0.9 * nilai terbaik di tempat baru. Angka 0.9 mengecilkan hadiah
#     yang datang belakangan, jadi jalan pendek menang. Setelah banyak permainan, nilainya mengalir mundur
#     dari tujuan ke awal. Sesekali ia harus mencoba sesuatu yang acak, kalau tidak, ia tidak pernah menemukan
#     jalan yang lebih baik. dict.get(key, 0) memberi 0 untuk semua yang belum dikenal.
# ---------------------------------------------------------------------------
values = {("hall", "right"): 10}
target = 0 + 0.9 * max(values.get(("hall", action), 0) for action in ("left", "right"))
old = values.get(("room", "right"), 0)
values["room", "right"] = old + 0.5 * (target - old)
print(values)                                           # {('hall', 'right'): 10, ('room', 'right'): 4.5}


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - A*: stopping when you SEE the goal. Stop when you take it out of the heap.
#     - A*: a guess that is too high. It gets faster, but the way may not be the cheapest anymore.
#     - Minimax: forgetting that the other player wants the opposite.
#     - Genetic algorithm: a mutation that changes nearly everything. Then it is only guessing.
#     - Q-learning: adding the value of the new place although the game is finished.
#     - Calling a certainty factor of 0.8 "a chance of 80%".
# ID: - A*: berhenti saat goal TERLIHAT. Berhentilah saat goal keluar dari heap.
#     - A*: tebakan yang terlalu tinggi. Memang lebih cepat, tapi jalannya mungkin bukan yang termurah lagi.
#     - Minimax: lupa bahwa lawan menginginkan kebalikannya.
#     - Algoritma genetika: mutasi yang mengubah hampir semuanya. Itu namanya hanya menebak.
#     - Q-learning: menambahkan nilai tempat baru padahal permainannya sudah selesai.
#     - Menyebut certainty factor 0.8 sebagai "peluang 80%".
# ---------------------------------------------------------------------------
