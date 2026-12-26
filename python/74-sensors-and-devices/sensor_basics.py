"""
Topic 74 - Sensors and Small Devices
Topik 74 - Sensor dan Perangkat Kecil
======================================
EN: Topics covered in this lesson file. Read it before sensor_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum sensor_exercises_unsolved.py.

    1. Small computers everywhere         | Komputer kecil di mana-mana
    2. From voltage to a number           | Dari tegangan ke angka
    3. A button is not a perfect button   | Tombol bukan tombol yang sempurna
    4. Counting every milliampere         | Menghitung setiap miliampere
    5. Two limits instead of one          | Dua batas, bukan satu
    6. Wrong values                       | Nilai yang salah
    7. Who gets which message?            | Siapa mendapat pesan yang mana?
    8. The sensor or your guess?          | Sensornya atau perkiraanmu?
    9. Hold the temperature               | Menjaga suhu
   10. Finding peaks                      | Menemukan puncak
   11. Doing things together              | Mengerjakan semuanya sekaligus
   12. Common mistakes                    | Kesalahan umum

Run this file:  python sensor_basics.py
EN: You need Topic 10 (classes) and Topic 12 (intermediate Python). It goes well with a course about the
    Internet of Things (IoT), embedded systems, or robots. You don't have to buy anything. If you have a board
    like the ESP32 or the Raspberry Pi Pico later, you can use most of these functions with MicroPython.
ID: Kamu butuh Topik 10 (class) dan Topik 12 (Python menengah). Cocok sebagai teman kuliah Internet of Things
    (IoT), sistem tertanam, atau robotika. Kamu tidak perlu membeli apa pun. Kalau nanti kamu punya board
    seperti ESP32 atau Raspberry Pi Pico, sebagian besar fungsi ini bisa dipakai dengan MicroPython.
"""


# ---------------------------------------------------------------------------
# 1. Small computers everywhere
# EN: A washing machine, a door lock, a weather station: each has a computer that is smaller than a coin. It
#     has perhaps 200 kB of memory, no screen, and a battery that nobody wants to change. Its program is
#     always the same loop: read the sensors, decide, switch something on or off, send a message, sleep.
# ID: Mesin cuci, kunci pintu, stasiun cuaca: masing-masing punya komputer yang lebih kecil dari koin.
#     Memorinya mungkin 200 kB, tanpa layar, dan dengan baterai yang tidak ingin diganti siapa pun. Programnya
#     selalu loop yang sama: baca sensor, putuskan, nyalakan atau matikan sesuatu, kirim pesan, tidur.
# ---------------------------------------------------------------------------
readings = [31, 34, 29]
for value in readings:
    print(value, "fan on / kipas menyala" if value > 30 else "fan off / kipas mati")
    # 31 fan on / kipas menyala
    # 34 fan on / kipas menyala
    # 29 fan off / kipas mati


# ---------------------------------------------------------------------------
# 2. From voltage to a number (ADC)
# EN: A sensor gives a voltage, and a small part called ADC turns it into a whole number. With 10 bits, there
#     are 1024 numbers, from 0 to 1023. More bits mean smaller steps, not a better sensor.
# ID: Sensor memberi tegangan, dan bagian kecil bernama ADC mengubahnya menjadi bilangan bulat. Dengan 10 bit,
#     ada 1024 angka, dari 0 sampai 1023. Lebih banyak bit berarti langkah yang lebih kecil, bukan sensor yang
#     lebih baik.
# ---------------------------------------------------------------------------
for bits in (8, 10, 12):
    print(bits, "bits:", 2 ** bits, "numbers / angka, one step / satu langkah =", round(100 / (2 ** bits - 1), 3), "%")
    # 8 bits: 256 numbers / angka, one step / satu langkah = 0.392 %
    # 10 bits: 1024 numbers / angka, one step / satu langkah = 0.098 %
    # 12 bits: 4096 numbers / angka, one step / satu langkah = 0.024 %


# ---------------------------------------------------------------------------
# 3. A button is not a perfect button
# EN: Inside of a button, two pieces of metal hit each other and bounce back, for 5 to 20 milliseconds. The
#     computer is fast enough to see every bounce. So wait until the new value stays the same for a while.
#     This costs a few milliseconds, and nobody notices.
# ID: Di dalam tombol, dua keping logam saling membentur dan memantul, selama 5 sampai 20 milidetik.
#     Komputernya cukup cepat untuk melihat setiap pantulan. Jadi tunggu sampai nilai barunya tetap sama
#     selama beberapa saat. Ini butuh beberapa milidetik, dan tidak ada yang menyadarinya.
# ---------------------------------------------------------------------------
signal = [0, 1, 0, 1, 1, 1]
print("changes / perubahan:", sum(a != b for a, b in zip(signal, signal[1:])))  # changes / perubahan: 3


# ---------------------------------------------------------------------------
# 4. Counting every milliampere
# EN: mAh is current times hours: 2000 mAh are 2000 mA for one hour, or 1 mA for 2000 hours. Sending with WiFi
#     needs about 100 to 250 mA, sleeping about 0.01 mA. So the most important question is not "how fast is my
#     program?", but "how much of the time does it sleep?".
# ID: mAh adalah arus kali jam: 2000 mAh berarti 2000 mA selama satu jam, atau 1 mA selama 2000 jam. Mengirim
#     dengan WiFi butuh kira-kira 100 sampai 250 mA, tidur kira-kira 0,01 mA. Jadi pertanyaan terpentingnya
#     bukan "seberapa cepat programku?", tapi "berapa lama ia tidur?".
# ---------------------------------------------------------------------------
average = (200 * 2 + 0 * 38) / 40  # 2 seconds with 200 mA, then 38 seconds asleep / 2 detik dengan 200 mA, lalu tidur 38 detik
print(average, "mA,", 2400 / average / 24, "days / hari")  # 10.0 mA, 10.0 days / hari


# ---------------------------------------------------------------------------
# 5. Two limits instead of one (hysteresis)
# EN: At 20.0 degrees, a sensor says 19.9, 20.1, 19.9, 20.0. With one limit, the heater clicks every time.
#     With two limits, there is a zone between them in which nothing changes. The program has to remember if
#     the heater is on: the temperature alone doesn't say it.
# ID: Pada 20,0 derajat, sensornya berkata 19,9, 20,1, 19,9, 20,0. Dengan satu batas, pemanasnya klik setiap
#     kali. Dengan dua batas, ada zona di antaranya yang tidak mengubah apa-apa. Programnya harus mengingat
#     apakah pemanasnya menyala: suhu saja tidak memberi tahu.
# ---------------------------------------------------------------------------
print([temperature < 20 for temperature in (19.9, 20.1, 19.9, 20.0, 19.8)])  # one limit / satu batas


# ---------------------------------------------------------------------------
# 6. Wrong values
# EN: A bad contact, a spider on the sensor, a radio next to it: single values are completely wrong. The
#     average moves with them, the median doesn't. It needs a few values from the future, so you get it a
#     little later.
# ID: Kontak yang buruk, laba-laba di atas sensor, radio di sebelahnya: beberapa nilai salah total. Rata-rata
#     ikut bergeser, median tidak. Median butuh beberapa nilai dari masa depan, jadi kamu mendapatnya sedikit
#     terlambat.
# ---------------------------------------------------------------------------
near = [22, 850, 21]
print("average / rata-rata", round(sum(near) / 3), " median", sorted(near)[1])  # average / rata-rata 298  median 22
print([10, 20, 30, 40][max(0, 0 - 2):0 + 2 + 1])  # around position 0: a negative start would mean something else / awal negatif berarti hal lain


# ---------------------------------------------------------------------------
# 7. Who gets which message? (MQTT)
# EN: 50 sensors and 10 programs shouldn't all know each other. So everybody only talks to one server, the
#     broker. A sensor sends a message with a topic (publish), a program says which topics it wants
#     (subscribe). The parts of a topic are separated by "/", like folders.
# ID: 50 sensor dan 10 program tidak perlu saling mengenal. Jadi semuanya hanya berbicara dengan satu server,
#     yaitu broker. Sensor mengirim pesan dengan topic (publish), program mengatakan topic mana yang
#     diinginkannya (subscribe). Bagian-bagian topic dipisah dengan "/", seperti folder.
# ---------------------------------------------------------------------------
print("home/kitchen/door".split("/"), "home/".split("/"))  # ['home', 'kitchen', 'door'] ['home', '']


# ---------------------------------------------------------------------------
# 8. The sensor or your guess? (Kalman filter)
# EN: You think it is 20 degrees, the sensor says 30. Whom do you believe? It depends on how sure each of them
#     is. If both are equally unsure, take the middle. After that, you are more sure than before, because you
#     have two sources. While time passes without news, you get less sure again. Phones, planes, and GPS work
#     like this.
# ID: Menurutmu suhunya 20 derajat, sensornya berkata 30. Siapa yang kamu percaya? Tergantung seberapa yakin
#     masing-masing. Kalau keduanya sama ragunya, ambil tengahnya. Setelah itu kamu lebih yakin dari
#     sebelumnya, karena punya dua sumber. Selama waktu berlalu tanpa kabar, kamu menjadi makin ragu lagi.
#     Ponsel, pesawat, dan GPS bekerja seperti ini.
# ---------------------------------------------------------------------------
for my_doubt in (1, 4, 36):
    trust = my_doubt / (my_doubt + 4)
    print("doubt / ragu", my_doubt, "-> trust in the sensor / percaya sensor", trust, "->", 20 + trust * (30 - 20))
    # doubt / ragu 1 -> trust in the sensor / percaya sensor 0.2 -> 22.0
    # doubt / ragu 4 -> trust in the sensor / percaya sensor 0.5 -> 25.0
    # doubt / ragu 36 -> trust in the sensor / percaya sensor 0.9 -> 29.0


# ---------------------------------------------------------------------------
# 9. Hold the temperature (PID)
# EN: P: far away from the target means much power. But close to it, the power gets too small, and you never
#     arrive. I: add up the error over time; even a small error becomes large if it stays. D: look at how fast
#     the error gets smaller, and brake early. Many devices only need P and I.
# ID: P: jauh dari target berarti tenaga besar. Tapi di dekatnya tenaganya menjadi terlalu kecil, dan kamu
#     tidak pernah sampai. I: jumlahkan error-nya sepanjang waktu; error kecil pun menjadi besar kalau tidak
#     hilang. D: lihat seberapa cepat error-nya mengecil, dan mengerem lebih awal. Banyak perangkat hanya
#     butuh P dan I.
# ---------------------------------------------------------------------------
temperature = 10.0
for minute in range(200):  # only P / hanya P
    power = min(100, max(0, 20 * (21 - temperature)))
    temperature += 0.004 * power - 0.02 * (temperature - 8)
print("target 21, only P stops at / hanya P berhenti di", round(temperature, 1))  # target 21, only P stops at / hanya P berhenti di 18.4


# ---------------------------------------------------------------------------
# 10. Finding peaks
# EN: A step, a heartbeat, a clap: they are all peaks. The simple rule "higher than its neighbors" finds far
#     too many. Two more rules help: it has to be high enough, and there has to be some distance between two
#     peaks. If two are too close, the higher one wins.
# ID: Langkah, detak jantung, tepuk tangan: semuanya adalah puncak. Aturan sederhana "lebih tinggi dari
#     tetangganya" menemukan terlalu banyak. Dua aturan lagi membantu: harus cukup tinggi, dan harus ada jarak
#     di antara dua puncak. Kalau dua puncak terlalu dekat, yang lebih tinggi menang.
# ---------------------------------------------------------------------------
values = [0, 5, 1, 7, 2, 0, 6, 0]
print([n for n in range(1, len(values) - 1) if values[n - 1] < values[n] >= values[n + 1]])  # [1, 3, 6]
print(sorted([3, 1, 6], key=lambda n: -values[n]))  # positions, the highest value first / posisi, nilai tertinggi dulu


# ---------------------------------------------------------------------------
# 11. Doing things together
# EN: Every time a device wakes up, it needs energy just for waking up. So wait with a job as long as you may,
#     and then do everything else that is allowed at this time, too. The job with the earliest end decides
#     when you have to wake up next: this is a greedy algorithm (Topic 45).
# ID: Setiap kali sebuah perangkat bangun, ia butuh energi hanya untuk bangun. Jadi tunda sebuah tugas selama
#     kamu boleh, lalu kerjakan juga semua yang lain yang diizinkan pada saat itu. Tugas dengan batas akhir
#     paling awal menentukan kapan kamu harus bangun berikutnya: ini algoritma greedy (Topik 45).
# ---------------------------------------------------------------------------
jobs = [(8, 12), (1, 9), (2, 5)]
print(sorted(jobs, key=lambda job: job[1]))  # by the latest time / menurut waktu paling lambat


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Trusting every value. Decide what happens if the sensor is broken: a heater has to go off then.
#     - Sending every value. Send only if something has changed, or an average every 10 minutes.
#     - No plan for the time without WiFi. Save the messages and send them later.
#     - The same password in 1000 devices, or a device that never gets updates (Topic 67).
#     - Comparing times of devices whose clocks were never set (Topic 71).
#     - Connecting something to 230 volts without knowing how. Use a finished smart plug.
# ID: - Mempercayai setiap nilai. Tentukan apa yang terjadi kalau sensornya rusak: pemanas harus mati saat itu.
#     - Mengirim setiap nilai. Kirim hanya kalau ada yang berubah, atau rata-rata setiap 10 menit.
#     - Tanpa rencana untuk saat WiFi mati. Simpan pesannya dan kirim nanti.
#     - Password yang sama di 1000 perangkat, atau perangkat yang tidak pernah mendapat update (Topik 67).
#     - Membandingkan waktu dari perangkat yang jamnya tidak pernah diatur (Topik 71).
#     - Menyambungkan sesuatu ke 230 volt tanpa tahu caranya. Pakai colokan pintar yang sudah jadi.
# ---------------------------------------------------------------------------
