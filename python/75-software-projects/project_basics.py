"""
Topic 75 - Software Projects
Topik 75 - Proyek Software
============================
EN: Topics covered in this lesson file. Read it before project_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum project_exercises_unsolved.py.

    1. Why projects are late              | Mengapa proyek terlambat
    2. Three guesses                      | Tiga perkiraan
    3. The speed of a team                | Kecepatan sebuah tim
    4. A chart that goes down             | Grafik yang menurun
    5. What a version number says         | Apa kata nomor versi
    6. Comparing versions                 | Membandingkan versi
    7. Start less, finish more            | Mulai lebih sedikit, selesai lebih banyak
    8. People who know things             | Orang yang tahu
    9. Risks                              | Risiko
   10. Playing the project                | Memainkan proyeknya
   11. How git merge thinks               | Cara git merge berpikir
   12. Common mistakes                    | Kesalahan umum

Run this file:  python project_basics.py
EN: You need Topic 12 (intermediate Python), and Topic 36 or 23 helps. It goes well with a course about
    software engineering or project management, and with every group project. The critical path is in Topic
    58.
ID: Kamu butuh Topik 12 (Python menengah), dan Topik 36 atau 23 membantu. Cocok sebagai teman kuliah rekayasa
    perangkat lunak atau manajemen proyek, dan untuk setiap proyek kelompok. Jalur kritis ada di Topik 58.
"""

import itertools
import math
import random
import re


# ---------------------------------------------------------------------------
# 1. Why projects are late
# EN: A task that should take 3 days can take 2 days, or 10. But it can't take minus 4. So there is much more
#     room for "later" than for "earlier". And if one task needs three others, it waits for the slowest of
#     them.
# ID: Tugas yang seharusnya 3 hari bisa selesai dalam 2 hari, atau 10. Tapi tidak bisa minus 4. Jadi ruang
#     untuk "lebih lambat" jauh lebih besar daripada untuk "lebih cepat". Dan kalau satu tugas butuh tiga
#     tugas lain, ia menunggu yang paling lambat.
# ---------------------------------------------------------------------------
print(max(2, 3, 9), "days / hari, because of one slow task / karena satu tugas yang lambat")


# ---------------------------------------------------------------------------
# 2. Three guesses (PERT)
# EN: "3 days" hides what you don't know. "2, probably 3, in the worst case 10" shows it. The likely number
#     counts four times. The uncertainty of a sum is smaller than the sum of the uncertainties, because it is
#     rare that everything goes wrong at once: 3 and 4 give 5, not 7.
# ID: "3 hari" menyembunyikan apa yang tidak kamu tahu. "2, kemungkinan 3, paling buruk 10" menunjukkannya.
#     Angka yang paling mungkin dihitung empat kali. Ketidakpastian sebuah jumlah lebih kecil dari jumlah
#     ketidakpastiannya, karena jarang semuanya salah sekaligus: 3 dan 4 menjadi 5, bukan 7.
# ---------------------------------------------------------------------------
print((2 + 4 * 3 + 10) / 6, math.sqrt(3 ** 2 + 4 ** 2))  # 4.0 5.0


# ---------------------------------------------------------------------------
# 3. The speed of a team (velocity)
# EN: Teams are bad at hours, but good at comparing: this task is about twice as big as that one. So they give
#     points. After a few sprints, you know how many points fit into one sprint. This number belongs to one
#     team: never compare two teams with it.
# ID: Tim buruk dalam memperkirakan jam, tapi baik dalam membandingkan: tugas ini kira-kira dua kali sebesar
#     yang itu. Jadi mereka memberi poin. Setelah beberapa sprint, kamu tahu berapa poin yang muat dalam satu
#     sprint. Angka ini milik satu tim: jangan pernah membandingkan dua tim dengannya.
# ---------------------------------------------------------------------------
finished = [12, 18, 9, 15]
print(finished[-3:], sum(finished[-3:]) / 3, math.ceil(50 / 14))  # the last three, their average, always round up / tiga terakhir, rata-ratanya, selalu bulatkan ke atas


# ---------------------------------------------------------------------------
# 4. A chart that goes down (burndown)
# EN: Every day, draw how much work is left. The line should reach 0 on the last day. If it goes up, somebody
#     added work. This isn't bad, but everybody has to see it, because then something else has to go, or the
#     date has to move.
# ID: Setiap hari, gambar berapa pekerjaan yang tersisa. Garisnya harus mencapai 0 di hari terakhir. Kalau
#     naik, seseorang menambah pekerjaan. Itu tidak buruk, tapi semua orang harus melihatnya, karena berarti
#     hal lain harus dikurangi, atau tanggalnya harus mundur.
# ---------------------------------------------------------------------------
for day, left in enumerate([20, 17, 22, 14, 6], start=1):
    print(day, "#" * left)
    # 1 ####################
    # 2 #################
    # 3 ######################
    # 4 ##############
    # 5 ######


# ---------------------------------------------------------------------------
# 5. What a version number says (semantic versioning)
# EN: From 2.4.1 to 2.4.2: only repaired, update without fear. To 2.5.0: something new, the old still works.
#     To 3.0.0: read the notes first, your program may break. If everybody writes commits as "feat: ..." and
#     "fix: ...", a program can choose the number. A regular expression (Topic 37) finds the parts.
# ID: Dari 2.4.1 ke 2.4.2: hanya diperbaiki, perbarui tanpa takut. Ke 2.5.0: ada yang baru, yang lama tetap
#     berfungsi. Ke 3.0.0: baca catatannya dulu, programmu mungkin rusak. Kalau semua orang menulis commit
#     sebagai "feat: ..." dan "fix: ...", sebuah program bisa memilih nomornya. Regular expression (Topik 37)
#     menemukan bagian-bagiannya.
# ---------------------------------------------------------------------------
found = re.match(r"(\w+)(\([^)]*\))?(!?): ", "feat(login)!: new password rules")
print(found[1], found[2], found[3])                     # feat (login) !
print(re.match(r"(\w+)(\([^)]*\))?(!?): ", "Merge branch 'feat'"))  # None


# ---------------------------------------------------------------------------
# 6. Comparing versions
# EN: As texts, "1.10" is older than "1.9", because "1" comes before "9". So turn the parts into numbers.
#     Python compares lists and tuples from left to right, so a list of numbers is a perfect sort key. A
#     number and a text can't be compared: put a 0 or a 1 in front of them, and the comparison never gets that
#     far.
# ID: Sebagai teks, "1.10" lebih lama dari "1.9", karena "1" datang sebelum "9". Jadi ubah bagian-bagiannya
#     menjadi angka. Python membandingkan list dan tuple dari kiri ke kanan, jadi list berisi angka adalah
#     sort key yang sempurna. Angka dan teks tidak bisa dibandingkan: taruh 0 atau 1 di depannya, dan
#     perbandingannya tidak pernah sampai ke sana.
# ---------------------------------------------------------------------------
print("1.10" < "1.9", [1, 10] < [1, 9], [1] < [1, 0])   # True False True
print(sorted([(1, "beta"), (0, 11), (0, 2)]), "2.0.0-rc.1".partition("-"))  # [(0, 2), (0, 11), (1, 'beta')] ('2.0.0', '-', 'rc.1')


# ---------------------------------------------------------------------------
# 7. Start less, finish more (Little's law)
# EN: Ten tasks at 90 percent are worth nothing: nobody can use them. If a team has 12 open tasks and finishes
#     2 per day, a task takes about 6 days. With only 4 open tasks, it takes 2 days, with the same people and
#     the same work. That is why boards have a limit for "in progress".
# ID: Sepuluh tugas yang 90 persen selesai tidak ada nilainya: tidak ada yang bisa memakainya. Kalau sebuah
#     tim punya 12 tugas terbuka dan menyelesaikan 2 per hari, sebuah tugas butuh kira-kira 6 hari. Dengan
#     hanya 4 tugas terbuka, butuh 2 hari, dengan orang dan pekerjaan yang sama. Itulah sebabnya papan tugas
#     punya batas untuk "sedang dikerjakan".
# ---------------------------------------------------------------------------
for open_tasks in (12, 4):
    print(open_tasks, "open / terbuka ->", open_tasks / 2, "days / hari")
    # 12 open / terbuka -> 6.0 days / hari
    # 4 open / terbuka -> 2.0 days / hari


# ---------------------------------------------------------------------------
# 8. People who know things (bus factor)
# EN: If only one person understands a file, the project stops when this person gets sick. Code reviews and
#     working in pairs help. To find the smallest group, just try all groups: first with 0 people, then with
#     1, then with 2. itertools.combinations gives all of them. Taking the person with the most files first is
#     tempting, but not always right.
# ID: Kalau hanya satu orang yang memahami sebuah file, proyeknya berhenti saat orang itu sakit. Code review
#     dan bekerja berpasangan membantu. Untuk menemukan kelompok terkecil, coba saja semua kelompok: dulu
#     dengan 0 orang, lalu 1, lalu 2. itertools.combinations memberi semuanya. Mengambil orang dengan file
#     terbanyak dulu memang menggoda, tapi tidak selalu benar.
# ---------------------------------------------------------------------------
print(list(itertools.combinations(["Ani", "Budi", "Citra"], 2)))  # [('Ani', 'Budi'), ('Ani', 'Citra'), ('Budi', 'Citra')]
print({"Ani"} <= {"Ani", "Budi"}, set() <= {"Budi"})  # is everybody on the left also on the right? / apakah semua yang di kiri juga ada di kanan?


# ---------------------------------------------------------------------------
# 9. Risks
# EN: You can't protect yourself against everything. So multiply: how likely is it, and how expensive? A rare
#     catastrophe can be worse than a daily small problem. Then ask what it costs to make it less likely. Most
#     risks stay, and that is fine, if you decided it and didn't forget it.
# ID: Kamu tidak bisa melindungi diri dari semuanya. Jadi kalikan: seberapa mungkin, dan seberapa mahal?
#     Bencana yang jarang bisa lebih buruk dari masalah kecil setiap hari. Lalu tanyakan berapa biaya untuk
#     membuatnya lebih jarang. Sebagian besar risiko tetap ada, dan itu tidak apa-apa, asalkan kamu
#     memutuskannya dan bukan melupakannya.
# ---------------------------------------------------------------------------
print("rare / jarang:", 2 * 10000 / 100, " often / sering:", 90 * 100 / 100)  # rare / jarang: 200.0  often / sering: 90.0


# ---------------------------------------------------------------------------
# 10. Playing the project (Monte Carlo)
# EN: With many tasks that wait for each other, there is no easy formula. So let the computer do the project
#     thousands of times, each time with random durations, and count. random.triangular(low, high, mode) gives
#     a random number between low and high that is often near mode. Mind the order: the likely number is the
#     last one.
# ID: Dengan banyak tugas yang saling menunggu, tidak ada rumus yang mudah. Jadi biarkan komputer mengerjakan
#     proyeknya ribuan kali, setiap kali dengan durasi acak, lalu hitung. random.triangular(low, high, mode)
#     memberi angka acak di antara low dan high yang sering dekat dengan mode. Perhatikan urutannya: angka
#     yang paling mungkin ada di akhir.
# ---------------------------------------------------------------------------
random.seed(1)
late = sum(max(random.triangular(2, 10, 3), random.triangular(2, 10, 3)) > 5 for _ in range(10000))
print("two tasks at the same time, both probably 3 days. Longer than 5 days: / dua tugas bersamaan, masing-masing mungkin 3 hari. Lebih dari 5 hari:", round(late / 100), "%")  # two tasks at the same time, both probably 3 days. Longer than 5 days: / dua tugas bersamaan, masing-masing mungkin 3 hari. Lebih dari 5 hari: 69 %


# ---------------------------------------------------------------------------
# 11. How git merge thinks
# EN: Git doesn't only compare your file with mine. It also looks at the last version that we both had (the
#     base). Only so it knows who changed something. If only one of us changed a place, git takes this change.
#     If both changed the same place, git can't know what is right and asks: this is a conflict. It isn't an
#     error, and nothing is lost.
# ID: Git tidak hanya membandingkan file-mu dengan file-ku. Git juga melihat versi terakhir yang sama-sama
#     kita punya (base). Hanya dengan begitu git tahu siapa yang mengubah sesuatu. Kalau hanya satu dari kita
#     yang mengubah sebuah tempat, git mengambil perubahan itu. Kalau keduanya mengubah tempat yang sama, git
#     tidak bisa tahu mana yang benar dan bertanya: inilah conflict. Itu bukan error, dan tidak ada yang
#     hilang.
# ---------------------------------------------------------------------------
base, mine = ["a", "b", "c"], ["a", "B", "c"]
place = mine.index("c")  # where is the next fixed point? / di mana titik tetap berikutnya?
print(mine[1:place], "was / dulunya", base[1:base.index("c")])  # ['B'] was / dulunya ['b']


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Promising the likely date. Promise a date that you reach in 8 or 9 of 10 cases.
#     - Adding more people to a late project. They have to learn first, and somebody has to teach them.
#     - One huge commit on the last evening. Merge small pieces every day, and conflicts stay small.
#     - Deleting one side of a conflict without reading it.
#     - Everybody works on "their part", and the parts meet for the first time on the last day.
#     - Changing a function that others use, and calling the version 1.4.3.
# ID: - Menjanjikan tanggal yang paling mungkin. Janjikan tanggal yang tercapai dalam 8 atau 9 dari 10 kasus.
#     - Menambah orang ke proyek yang terlambat. Mereka harus belajar dulu, dan seseorang harus mengajari mereka.
#     - Satu commit raksasa di malam terakhir. Gabungkan potongan kecil setiap hari, dan conflict-nya tetap kecil.
#     - Menghapus satu sisi conflict tanpa membacanya.
#     - Semua orang mengerjakan "bagiannya", dan bagian-bagian itu baru bertemu di hari terakhir.
#     - Mengubah fungsi yang dipakai orang lain, lalu menamai versinya 1.4.3.
# ---------------------------------------------------------------------------
