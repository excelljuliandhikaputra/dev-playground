"""
Topic 60 - Learning by Trial
Topik 60 - Belajar dari Percobaan
=================================
EN: Topics covered in this lesson file. Read it before trial_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum trial_exercises_unsolved.py.

    1. No teacher, only rewards            | Tanpa guru, hanya reward
    2. A world of texts                    | Dunia dari teks
    3. Sooner is better: discount          | Lebih cepat lebih baik: discount
    4. Explore or exploit                  | Mencoba yang baru atau memakai yang sudah tahu
    5. Q-learning                          | Q-learning
    6. Thinking instead of trying          | Berpikir, bukan mencoba
    7. When the world is not reliable      | Kalau dunianya tidak bisa diandalkan
    8. Games for two                       | Permainan untuk dua orang
    9. Monte Carlo                         | Monte Carlo
   10. Common mistakes                     | Kesalahan umum

Run this file:  python trial_basics.py
EN: You need Topic 12. Topic 46 (probability) helps in Exercise 8. This kind of learning is called
    reinforcement learning. It goes well with a course about artificial intelligence.
ID: Kamu butuh Topik 12. Topik 46 (peluang) membantu di Soal 8. Cara belajar ini disebut reinforcement
    learning. Cocok sebagai teman kuliah Kecerdasan Buatan.
"""

import random


# ---------------------------------------------------------------------------
# 1. No teacher, only rewards
# EN: In Topic 21, the data contained the right answers. Here nobody knows them. A program does something, the
#     world changes, and sometimes there is a reward, good or bad. Often it comes much later than the action
#     that caused it. The program must find out by itself which actions were good. This is how programs
#     learned to play chess and Go, and how robots learn to walk.
# ID: Di Topik 21, datanya berisi jawaban yang benar. Di sini tidak ada yang mengetahuinya. Sebuah program
#     melakukan sesuatu, dunianya berubah, dan kadang ada reward, baik atau buruk. Sering kali reward itu
#     datang jauh setelah aksi yang menyebabkannya. Programnya harus mencari tahu sendiri aksi mana yang
#     bagus. Begitulah program belajar bermain catur dan Go, dan begitulah robot belajar berjalan.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. A world of texts
# EN: world[row][column] is one letter. Every action is a small change of row and column. Check the new place
#     BEFORE you read it: world[-1] doesn't crash, it is the last row.
# ID: world[baris][kolom] adalah satu huruf. Setiap aksi adalah perubahan kecil pada baris dan kolom. Periksa
#     tempat barunya SEBELUM membacanya: world[-1] tidak crash, itu baris terakhir.
# ---------------------------------------------------------------------------
world = ["S.#G",
         "...."]
row, column = 0, 1
down, right = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}["R"]
print((row + down, column + right), world[row + down][column + right])  # (0, 2) #
print(world[-1], "S" in world[0], world[0].index("S"))  # .... True 0


# ---------------------------------------------------------------------------
# 3. Sooner is better (discount)
# EN: 10 points today are better than 10 points in a year. So a reward that comes n steps later is multiplied
#     by discount ** n, for example 0.9 ** n. The program then prefers short ways. With the discount 0 it only
#     looks at the next reward, near 1 it plans far ahead.
# ID: 10 poin hari ini lebih baik daripada 10 poin tahun depan. Jadi reward yang datang n langkah kemudian
#     dikalikan discount ** n, misalnya 0.9 ** n. Programnya lalu lebih suka jalan yang pendek. Dengan
#     discount 0 ia hanya melihat reward berikutnya, mendekati 1 ia berencana jauh ke depan.
# ---------------------------------------------------------------------------
for steps in (1, 5, 20):
    print(steps, round(10 * 0.9 ** steps, 2))


# ---------------------------------------------------------------------------
# 4. Explore or exploit
# EN: You know a good place to eat. Do you go there again, or do you try a new one? If you never try anything
#     new, you never find a better one. If you always do, you never enjoy what you have learned. A simple
#     rule: with a small chance do something random, otherwise the best that you know. max with key returns
#     the first one if several are equal.
# ID: Kamu tahu tempat makan yang enak. Kamu ke sana lagi, atau mencoba yang baru? Kalau tidak pernah mencoba
#     yang baru, kamu tidak pernah menemukan yang lebih baik. Kalau selalu mencoba, kamu tidak pernah
#     menikmati yang sudah kamu pelajari. Aturan sederhana: dengan peluang kecil lakukan sesuatu yang acak,
#     kalau tidak, yang terbaik yang kamu tahu. max dengan key mengembalikan yang pertama kalau ada beberapa
#     yang sama.
# ---------------------------------------------------------------------------
rng = random.Random(4)
print([rng.random() < 0.2 for _ in range(6)])           # [False, True, False, True, True, False]
print(rng.choice("UDLR"), rng.randint(1, 10))           # L 1
known = {"L": 3, "R": 5}
print(max("UDLR", key=lambda action: known.get(action, 0)))  # R


# ---------------------------------------------------------------------------
# 5. Q-learning
# EN: q[place, action] says how good an action is here. After every step you know a bit more: the action gave
#     this reward, and from the new place on, the best that you know is worth so much. That is the goal value.
#     Move the old value a part of the way there: rate 0.5 goes half of the way. At first only the last step
#     before the goal gets a good value. In the next game, the step before that one learns from it, and so the
#     good news moves back to the start, game by game.
# ID: q[tempat, aksi] mengatakan seberapa bagus sebuah aksi di sini. Setelah setiap langkah kamu tahu sedikit
#     lebih banyak: aksi ini memberi reward sekian, dan mulai dari tempat baru, yang terbaik yang kamu tahu
#     bernilai sekian. Itulah nilai targetnya. Geser nilai lama sebagian ke arah sana: rate 0.5 menempuh
#     setengah jalannya. Awalnya hanya langkah terakhir sebelum tujuan yang mendapat nilai bagus. Di permainan
#     berikutnya, langkah sebelumnya belajar dari situ, dan begitulah kabar baiknya merambat mundur ke start,
#     permainan demi permainan.
# ---------------------------------------------------------------------------
old, reward, best_after, rate, discount = 2, -1, 8, 0.5, 0.9
goal = reward + discount * best_after
print(round(goal, 2), round(old + rate * (goal - old), 2))  # 6.2 4.1

# A corridor with 4 places, the goal is at the right end / Lorong dengan 4 tempat, tujuannya di ujung kanan
values = [0, 0, 0]
for game in range(1, 5):
    for place in range(3):
        goal = 10 if place == 2 else -1 + 0.9 * values[place + 1]
        values[place] += 0.5 * (goal - values[place])
    print("game", game, [round(value, 2) for value in values])


# ---------------------------------------------------------------------------
# 6. Thinking instead of trying (value iteration)
# EN: If you know the rules of the world, you don't need to walk at all. The value of a place is the best of
#     its actions: reward + discount * the value of the place behind it. Those values aren't known either, so
#     begin with 0 and calculate all of them again and again. The values change less and less, until they fit
#     together.
# ID: Kalau kamu tahu aturan dunianya, kamu tidak perlu berjalan sama sekali. Nilai sebuah tempat adalah yang
#     terbaik dari aksinya: reward + discount * nilai tempat di baliknya. Nilai-nilai itu juga belum
#     diketahui, jadi mulai dengan 0 dan hitung semuanya berulang kali. Nilainya makin sedikit berubah, sampai
#     semuanya cocok.
# ---------------------------------------------------------------------------
values, rounds = [0, 0, 0], 0
while True:
    old = list(values)
    values = [-1 + 0.9 * old[1], -1 + 0.9 * old[2], 10]
    rounds += 1
    if max(abs(a - b) for a, b in zip(old, values)) <= 1e-9:
        break
print(rounds, [round(value, 2) for value in values])    # 4 [6.2, 8.0, 10]


# ---------------------------------------------------------------------------
# 7. When the world is not reliable
# EN: On ice you don't always go where you want. Then an action has several possible results, and you
#     calculate the average, weighted with the probabilities. The best way can change: near a trap, a longer
#     way with more distance is better than the shortest one.
# ID: Di atas es kamu tidak selalu bergerak ke arah yang kamu mau. Maka sebuah aksi punya beberapa hasil yang
#     mungkin, dan kamu menghitung rata-ratanya dengan bobot peluangnya. Jalan terbaiknya bisa berubah: di
#     dekat jebakan, jalan yang lebih panjang tapi lebih jauh darinya lebih baik daripada yang terpendek.
# ---------------------------------------------------------------------------
print(round(0.8 * 10 + 0.1 * -10 + 0.1 * -1, 2))        # 6.9


# ---------------------------------------------------------------------------
# 8. Games for two
# EN: In a game for two, the other player moves next. What is good for them is bad for you, so their best
#     value counts with a minus. With this small change, a program can play against itself and become better,
#     without a single example of a good game.
# ID: Di permainan untuk dua orang, pemain lain jalan berikutnya. Yang bagus untuknya buruk untukmu, jadi
#     nilai terbaiknya dihitung dengan minus. Dengan perubahan kecil ini, sebuah program bisa bermain melawan
#     dirinya sendiri dan menjadi lebih baik, tanpa satu pun contoh permainan yang bagus.
# ---------------------------------------------------------------------------
# 1 stone left, you may take 1 or 2: you take it and win / tersisa 1 batu, boleh ambil 1 atau 2: kamu ambil dan menang
q = {(1, 1): 1}
print("3 stones, take 2:", -q[1, 1])                                 # 1 stone is left for the other one / tersisa 1 batu untuk lawan


# ---------------------------------------------------------------------------
# 9. Monte Carlo
# EN: You can also learn about a move without remembering anything: play the rest of the game many times with
#     random moves, and count how often it ends well. The result is only an estimate. With 100 times more
#     games, it is 10 times more exact (Topic 46). Strong programs combine this with parts 5 and 8.
# ID: Kamu juga bisa menilai sebuah langkah tanpa mengingat apa pun: mainkan sisa permainannya berkali-kali
#     dengan langkah acak, dan hitung seberapa sering hasilnya bagus. Hasilnya hanya perkiraan. Dengan
#     permainan 100 kali lebih banyak, ketelitiannya 10 kali lebih baik (Topik 46). Program yang kuat
#     menggabungkan ini dengan bagian 5 dan 8.
# ---------------------------------------------------------------------------
rng = random.Random(0)
for games in (10, 1000, 100000):
    print(games, sum(rng.randint(1, 6) == 6 for _ in range(games)) / games)


# ---------------------------------------------------------------------------
# 10. Common mistakes
# EN: - Adding the value of the new place although the game is over.
#     - Never exploring: the robot repeats the first way that worked, or never finds one.
#     - Rewards that say something else than you mean. A robot that gets a point for every step will never go
#       to the goal.
#     - Judging the program while it still explores. Set the chance to 0 for the test.
#     - Forgetting the minus when the other player is next.
# ID: - Menambahkan nilai tempat baru padahal permainannya sudah selesai.
#     - Tidak pernah mencoba yang baru: robot mengulang jalan pertama yang berhasil, atau tidak pernah menemukannya.
#     - Reward yang mengatakan hal lain dari maksudmu. Robot yang mendapat poin untuk setiap langkah tidak
#       akan pernah pergi ke tujuan.
#     - Menilai program saat ia masih mencoba-coba. Atur peluangnya ke 0 saat mengetes.
#     - Lupa tanda minus ketika giliran pemain lain.
# ---------------------------------------------------------------------------
