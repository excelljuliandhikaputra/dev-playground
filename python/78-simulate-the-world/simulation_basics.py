"""
Topic 78 - Simulate the World
Topik 78 - Simulasi Dunia
========================================
EN: Topics covered in this lesson file. Read it before simulation_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum simulation_exercises_unsolved.py.

    1. Why simulate?                      | Kenapa simulasi?
    2. Luck from a formula                | Kebetulan dari sebuah rumus
    3. Some things are more likely        | Beberapa hal lebih mungkin
    4. One day after the other            | Hari demi hari
    5. Everything at the same time        | Semuanya bersamaan
    6. Queues                             | Antrean
    7. Jump from event to event           | Melompat dari kejadian ke kejadian
    8. The clock only goes forward        | Jam hanya berjalan maju
    9. What happens in the long run?      | Apa yang terjadi dalam jangka panjang?
   10. Everything repeats                 | Semuanya berulang
   11. One run is no answer               | Satu kali jalan bukan jawaban
   12. Common mistakes                    | Kesalahan umum

Run this file:  python simulation_basics.py
EN: You need Topic 12 (intermediate Python). Topic 38 (data structures, heapq) helps with Exercises 5 and 10.
    It goes well with a course about modelling and simulation.
ID: Kamu butuh Topik 12 (Python menengah). Topik 38 (struktur data, heapq) membantu untuk Soal 5 dan 10. Cocok
    sebagai teman kuliah pemodelan dan simulasi.
"""

import heapq
import random
import statistics


# ---------------------------------------------------------------------------
# 1. Why simulate?
# EN: Some questions are too hard for a formula, too expensive, or too dangerous to try out: How many cash
#     desks do we need? What if only half of the people get sick per day? A simulation is a small world with a
#     few rules. It isn't true, but it can be useful: you can try 100 ideas before lunch.
# ID: Beberapa pertanyaan terlalu sulit untuk rumus, terlalu mahal, atau terlalu berbahaya untuk dicoba:
#     Berapa kasir yang kita butuhkan? Bagaimana kalau hanya setengahnya yang sakit per hari? Simulasi adalah
#     dunia kecil dengan beberapa aturan. Simulasi itu tidak benar-benar nyata, tapi bisa berguna: kamu bisa
#     mencoba 100 ide sebelum makan siang.
# ---------------------------------------------------------------------------
water = 100
for hour in range(3):
    water -= water * 0.1      # one rule: 10% is lost every hour / satu aturan: 10% hilang setiap jam
print(round(water, 1))                                  # 72.9


# ---------------------------------------------------------------------------
# 2. Luck from a formula (pseudo-random numbers)
# EN: The computer calculates a new number from the old one, and the results jump around so much that they
#     look like luck. The first number is called the seed. The same seed gives the same "luck": important if
#     you want to find a mistake, or if somebody else should get your result. Never use this for passwords.
# ID: Komputer menghitung angka baru dari angka lama, dan hasilnya melompat-lompat sampai terlihat seperti
#     kebetulan. Angka pertama disebut seed. Seed yang sama memberi "kebetulan" yang sama: penting kalau kamu
#     ingin mencari kesalahan, atau kalau orang lain harus mendapat hasilmu. Jangan pernah memakainya untuk
#     password.
# ---------------------------------------------------------------------------
number, row = 7, []
for _ in range(8):
    number = (number * 21 + 11) % 100
    row.append(number)
print(row)                                              # [58, 29, 20, 31, 62, 13, 84, 75]
print(random.Random(5).randint(1, 100) == random.Random(5).randint(1, 100))  # True


# ---------------------------------------------------------------------------
# 3. Some things are more likely
# EN: Put the parts next to each other on a line: 6 parts "bus", 1 part "train", 3 parts "bike". A lucky
#     number between 0 and 1, times the sum of all parts, is a place on this line. Walk along: is the place
#     inside the first part? If not, subtract this part and look at the next one.
# ID: Letakkan bagian-bagiannya berdampingan di sebuah garis: 6 bagian "bus", 1 bagian "train", 3 bagian
#     "bike". Angka kebetulan antara 0 dan 1, dikali jumlah semua bagian, adalah sebuah tempat di garis ini.
#     Berjalanlah: apakah tempatnya ada di dalam bagian pertama? Kalau tidak, kurangi dengan bagian ini dan
#     lihat yang berikutnya.
# ---------------------------------------------------------------------------
parts = {"bus": 6, "train": 1, "bike": 3}
print(0.65 * sum(parts.values()), "-> not in bus (0 to 6), but in train (6 to 7) / bukan di bus, tapi di train")  # 6.5 -> not in bus (0 to 6), but in train (6 to 7) / bukan di bus, tapi di train


# ---------------------------------------------------------------------------
# 4. One day after the other
# EN: Many models have a state (how many are healthy, how many are sick) and a rule for one day. Calculate all
#     changes from the old state first, and only then change the state. If you change `healthy` first and then
#     use the new value for the next formula, your world has a different rule than the one you wrote down.
# ID: Banyak model punya keadaan (berapa yang sehat, berapa yang sakit) dan aturan untuk satu hari. Hitung
#     semua perubahan dari keadaan lama dulu, baru ubah keadaannya. Kalau kamu mengubah `healthy` dulu lalu
#     memakai nilai barunya untuk rumus berikutnya, duniamu punya aturan yang berbeda dari yang kamu tulis.
# ---------------------------------------------------------------------------
rabbits, foxes = 100, 20
for month in range(3):
    more_rabbits, more_foxes = rabbits * 0.3 - rabbits * foxes * 0.01, rabbits * foxes * 0.002 - foxes * 0.1
    rabbits, foxes = rabbits + more_rabbits, foxes + more_foxes
    print(month + 1, round(rabbits), round(foxes))
    # 1 110 22
    # 2 119 25
    # 3 125 28


# ---------------------------------------------------------------------------
# 5. Everything at the same time
# EN: In the Game of Life and on a road, all cells and cars move at the same moment. So never change the old
#     world while you still read it: build a new one. For a world without an end, don't store the empty
#     places. A set with the living cells is enough, and a dictionary can count for each place how many
#     neighbors it has.
# ID: Di Game of Life dan di jalan, semua sel dan mobil bergerak pada saat yang sama. Jadi jangan pernah
#     mengubah dunia lama saat kamu masih membacanya: buat yang baru. Untuk dunia tanpa ujung, jangan simpan
#     tempat yang kosong. Set berisi sel yang hidup sudah cukup, dan dictionary bisa menghitung untuk setiap
#     tempat berapa tetangganya.
# ---------------------------------------------------------------------------
line = [1, 0, 0, 1, 0]      # every cell becomes the sum of its two neighbors, in a ring / jumlah dua tetangganya, melingkar
print([line[place - 1] + line[(place + 1) % len(line)] for place in range(len(line))])  # [0, 1, 1, 0, 2]
for place in range(len(line)):
    line[place] = line[place - 1] + line[(place + 1) % len(line)]
print(line, "<- wrong: read and changed at once / salah: dibaca sambil diubah")  # [0, 0, 1, 1, 1] <- wrong: read and changed at once / salah: dibaca sambil diubah


# ---------------------------------------------------------------------------
# 6. Queues
# EN: A customer begins when two things are true: they have arrived, and a desk is free. So the start is the
#     larger of two times: max(arrival, free). With several desks, remember for each one when it gets free.
#     The next customer takes the smallest of these times. A surprise: if the desk is busy 95% of the time,
#     the line gets very long. A little free time isn't a waste.
# ID: Seorang pelanggan dimulai kalau dua hal benar: dia sudah datang, dan ada kasir yang kosong. Jadi
#     mulainya adalah yang lebih besar dari dua waktu: max(arrival, free). Dengan beberapa kasir, ingat untuk
#     masing-masing kapan kasir itu kosong. Pelanggan berikutnya mengambil waktu yang terkecil. Kejutannya:
#     kalau kasir sibuk 95% dari waktunya, antreannya menjadi sangat panjang. Sedikit waktu kosong bukan
#     pemborosan.
# ---------------------------------------------------------------------------
rng = random.Random(1)
for between in (12, 10.6):      # minutes between two customers; each one needs 10 / menit di antara dua pelanggan; masing-masing butuh 10
    time = free = 0
    waits = []
    for _ in range(20000):
        time += rng.expovariate(1 / between)
        begin = max(time, free)
        waits.append(begin - time)
        free = begin + rng.expovariate(1 / 10)
    print(f"busy / sibuk {10 / between:.0%}, waiting / menunggu {statistics.mean(waits):.0f} minutes")
    # busy / sibuk 83%, waiting / menunggu 45 minutes
    # busy / sibuk 94%, waiting / menunggu 109 minutes


# ---------------------------------------------------------------------------
# 7. Jump from event to event
# EN: If something happens only every few hours, don't simulate every second. Put all events into a heap
#     (heapq), sorted by time, take out the earliest one, and jump there. An event can put new events into the
#     heap. A tuple is compared from left to right: first the time, then what comes next.
# ID: Kalau sesuatu hanya terjadi setiap beberapa jam, jangan simulasikan setiap detik. Masukkan semua
#     kejadian ke heap (heapq), diurutkan menurut waktu, ambil yang paling awal, dan lompat ke sana. Sebuah
#     kejadian bisa memasukkan kejadian baru ke heap. Tuple dibandingkan dari kiri ke kanan: pertama waktunya,
#     lalu yang berikutnya.
# ---------------------------------------------------------------------------
events = [(8, "lunch box is ready"), (3, "phone rings")]
heapq.heapify(events)
while events:
    time, what = heapq.heappop(events)
    print(time, what)
    # 3 phone rings
    # 5 call is over
    # 8 lunch box is ready
    if what == "phone rings":
        heapq.heappush(events, (time + 2, "call is over"))


# ---------------------------------------------------------------------------
# 8. The clock only goes forward
# EN: A typical mistake: doctor B has been free since 0 o'clock. The first patients arrive at 7. Doctor A
#     takes one of them at 7, and then the program says that doctor B begins at 0, because "B is free since
#     0". So keep one clock for the whole world, and never let it go back: time = max(time, ...).
# ID: Kesalahan yang khas: dokter B sudah kosong sejak jam 0. Pasien pertama datang jam 7. Dokter A mengambil
#     salah satunya pada jam 7, lalu programnya mengatakan dokter B mulai jam 0, karena "B kosong sejak jam
#     0". Jadi simpan satu jam untuk seluruh dunia, dan jangan pernah membiarkannya mundur: time = max(time,
#     ...).
# ---------------------------------------------------------------------------
clock = 7
print(max(clock, 0), max(clock, 9))                     # 7 9


# ---------------------------------------------------------------------------
# 9. What happens in the long run? (Markov chain)
# EN: If tomorrow depends only on today, you don't have to throw dice at all. Work with shares: 60% of the
#     days are here, 40% there. In every step each state gives its share away. After many steps the shares
#     don't change any more, no matter where you began. Google's first ranking of web pages worked like this.
# ID: Kalau besok hanya bergantung pada hari ini, kamu tidak perlu melempar dadu sama sekali. Bekerjalah
#     dengan bagian: 60% dari hari-hari ada di sini, 40% di sana. Di setiap langkah, setiap keadaan memberikan
#     bagiannya. Setelah banyak langkah, bagian-bagiannya tidak berubah lagi, tidak peduli dari mana kamu
#     mulai. Peringkat halaman web pertama dari Google bekerja seperti ini.
# ---------------------------------------------------------------------------
tea, coffee = 1.0, 0.0      # who drinks tea today drinks coffee tomorrow with 30%, the other way round 10% / teh ke kopi 30%, kopi ke teh 10%
for day in range(1, 21):
    tea, coffee = tea * 0.7 + coffee * 0.1, tea * 0.3 + coffee * 0.9
    if day in (1, 5, 20):
        print(day, round(tea, 3), round(coffee, 3))
        # 1 0.7 0.3
        # 5 0.308 0.692
        # 20 0.25 0.75


# ---------------------------------------------------------------------------
# 10. Everything repeats
# EN: Look at the numbers of part 2 again. There are only 100 different ones, so after at most 100 steps an
#     old number has to come back, and then everything is the same as before. A good generator needs a very
#     long time for this. A dictionary "state -> step number" tells you when you were here before.
# ID: Lihat lagi angka-angka di bagian 2. Hanya ada 100 angka yang berbeda, jadi setelah paling banyak 100
#     langkah angka lama harus kembali, lalu semuanya sama seperti sebelumnya. Generator yang baik butuh waktu
#     sangat lama untuk ini. Dictionary "keadaan -> nomor langkah" memberi tahu kapan kamu pernah ada di sini.
# ---------------------------------------------------------------------------
first_seen, number = {}, 7
while number not in first_seen:
    first_seen[number] = len(first_seen)
    number = (number * 25 + 10) % 100
print(first_seen, "then again / lalu lagi", number)     # {7: 0, 85: 1, 35: 2} then again / lalu lagi 85


# ---------------------------------------------------------------------------
# 11. One run is no answer
# EN: With luck in your simulation, every run gives another result. Run it many times with different seeds,
#     and tell how much the results differ. If idea B is better than idea A in only 11 of 20 runs, you know
#     nothing yet (Topic 46). And compare your model with something real before you believe it.
# ID: Dengan kebetulan di simulasimu, setiap jalan memberi hasil yang berbeda. Jalankan berkali-kali dengan
#     seed yang berbeda, dan ceritakan seberapa berbeda hasilnya. Kalau ide B lebih baik dari ide A hanya di
#     11 dari 20 jalan, kamu belum tahu apa-apa (Topik 46). Dan bandingkan modelmu dengan sesuatu yang nyata
#     sebelum kamu mempercayainya.
# ---------------------------------------------------------------------------
results = [sum(random.Random(seed).randint(1, 6) for _ in range(10)) for seed in range(200)]
print(min(results), round(statistics.mean(results), 1), max(results))  # 10 33.3 60


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Changing the world while you still read it.
#     - Rounding in the middle: small errors grow every day.
#     - Forgetting the seed: nobody can repeat your result, not even you.
#     - Believing the third decimal place of a model with five rough guesses in it.
#     - No simple check: the number of people, cars, or pieces must not change by itself.
# ID: - Mengubah dunia saat kamu masih membacanya.
#     - Membulatkan di tengah: kesalahan kecil tumbuh setiap hari.
#     - Lupa seed: tidak ada yang bisa mengulang hasilmu, bahkan kamu sendiri.
#     - Mempercayai angka ketiga di belakang koma dari model yang berisi lima perkiraan kasar.
#     - Tanpa pemeriksaan sederhana: jumlah orang, mobil, atau barang tidak boleh berubah sendiri.
# ---------------------------------------------------------------------------
