"""
Topic 92 - Keep It Running
Topik 92 - Menjaga Tetap Berjalan
========================================
EN: Topics covered in this lesson file. Read it before running_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum running_exercises_unsolved.py.

    1. After the launch                   | Setelah programnya terbit
    2. Reading a log                      | Membaca log
    3. The average lies                   | Rata-rata berbohong
    4. Minute by minute                   | Menit demi menit
    5. One error, 5000 times              | Satu error, 5000 kali
    6. A good alarm                       | Alarm yang baik
    7. Chains and spare parts             | Rantai dan cadangan
    8. What do they have in common?       | Apa persamaannya?
    9. Following one request              | Mengikuti satu permintaan
   10. The fuse                           | Sekring
   11. When it's burning                  | Saat sedang ada masalah
   12. Common mistakes                    | Kesalahan umum

Run this file:  python running_basics.py
EN: You need Topics 01 to 12, and Topic 39 (regular expressions). It helps if you have built a web app (Topic
    29 or 40). Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 39 (regular expression). Akan membantu kalau kamu pernah membuat
    web app (Topik 29 atau 40). Tidak ada yang perlu diinstal.
"""

import re


# ---------------------------------------------------------------------------
# 1. After the launch
# EN: Most of the life of a program begins after it is finished: people use it, and at some point it breaks.
#     The question isn't whether, but whether you notice before your users do. "99.9 % online" sounds perfect,
#     but it still allows 43 minutes a month. Each further 9 is about ten times harder, so choose only as many
#     as you really need.
# ID: Sebagian besar hidup sebuah program dimulai setelah ia selesai: orang memakainya, dan suatu saat ia
#     rusak. Pertanyaannya bukan apakah, tapi apakah kamu tahu sebelum penggunamu tahu. "99.9 % online"
#     terdengar sempurna, tapi masih mengizinkan 43 menit per bulan. Setiap tambahan angka 9 jauh lebih sulit,
#     jadi pilih hanya sebanyak yang benar-benar kamu butuhkan.
# ---------------------------------------------------------------------------
for percent in (99, 99.9, 99.99):
    print(percent, round(30 * 24 * 60 * (100 - percent) / 100, 1), "minutes")


# ---------------------------------------------------------------------------
# 2. Reading a log
# EN: A log is the diary of a program: one line for each event. Web servers have used nearly the same format
#     for decades. Take it apart with one regular expression, and use re.fullmatch: a line that doesn't fit
#     completely is broken, and a wrong number is worse than a missing one. \S+ is anything without spaces,
#     and (?:...) is a group that doesn't show up in groups().
# ID: Log adalah buku harian sebuah program: satu baris untuk setiap kejadian. Web server memakai format yang
#     hampir sama selama puluhan tahun. Bongkar dengan satu regular expression, dan pakai re.fullmatch: baris
#     yang tidak cocok seluruhnya berarti rusak, dan angka yang salah lebih buruk daripada angka yang hilang.
#     \S+ adalah apa pun tanpa spasi, dan (?:...) adalah grup yang tidak muncul di groups().
# ---------------------------------------------------------------------------
pattern = r"(\S+) (\d{3}) (?:\d+|-)"
print(re.fullmatch(pattern, "/menu 200 -").groups(), re.fullmatch(pattern, "/menu 200"))  # ('/menu', '200') None


# ---------------------------------------------------------------------------
# 3. The average lies
# EN: Nine visitors wait 0.1 seconds and one waits 10 seconds. The average is about 1 second, and nobody
#     waited that long. So look at percentiles: sort all values, and p95 is the one that 95 % don't exceed.
#     With n values it stands at place p*n/100, rounded up. Rounding up with whole numbers: -(-a // b).
# ID: Sembilan pengunjung menunggu 0.1 detik dan satu menunggu 10 detik. Rata-ratanya sekitar 1 detik, dan
#     tidak ada yang menunggu selama itu. Jadi lihat persentil: urutkan semua nilai, dan p95 adalah nilai yang
#     tidak dilampaui oleh 95 %. Dengan n nilai, tempatnya di p*n/100, dibulatkan ke atas. Membulatkan ke atas
#     dengan bilangan bulat: -(-a // b).
# ---------------------------------------------------------------------------
waits = [0.1] * 9 + [10]
print(round(sum(waits) / len(waits), 2), sorted(waits)[4], -(-95 * 10 // 100), 0.07 * 100)  # 1.09 0.1 10 7.000000000000001


# ---------------------------------------------------------------------------
# 4. Minute by minute
# EN: Count per minute, and you see the shape of the day. The trap: a minute without requests isn't in your
#     dictionary at all, so the worst minute is invisible. Walk through all minutes from the first to the last
#     and ask with get(minute, 0). It is easiest if a minute is one number: hour * 60 + minute.
# ID: Hitung per menit, dan kamu melihat bentuk harinya. Jebakannya: menit tanpa permintaan sama sekali tidak
#     ada di dictionary-mu, jadi menit terburuk tidak terlihat. Lewati semua menit dari yang pertama sampai
#     terakhir dan tanyakan dengan get(menit, 0). Paling mudah kalau satu menit adalah satu angka: jam * 60 +
#     menit.
# ---------------------------------------------------------------------------
minute = 9 * 60 + 5
print(minute, f"{minute // 60:02}:{minute % 60:02}", {545: 3}.get(546, 0))  # 545 09:05 0


# ---------------------------------------------------------------------------
# 5. One error, 5000 times
# EN: "no user 17" and "no user 99" are the same problem. Replace everything that changes by a sign, then
#     count: maybe 5000 errors are only three problems, and you know where to begin.
# ID: "no user 17" dan "no user 99" adalah masalah yang sama. Ganti semua yang berubah-ubah dengan sebuah
#     tanda, lalu hitung: mungkin 5000 error itu hanya tiga masalah, dan kamu tahu harus mulai dari mana.
# ---------------------------------------------------------------------------
print(re.sub(r"\w*\d\w*", "#", "order a7f took 10.5 seconds"), re.sub(r'"[^"]*"', "*", 'no "a" or "b"'))  # order # took #.# seconds no * or *
print(sorted({"b": 1, "a": 1, "c": 5}.items(), key=lambda pair: (-pair[1], pair[0])))  # [('c', 5), ('a', 1), ('b', 1)]


# ---------------------------------------------------------------------------
# 6. A good alarm
# EN: An alarm that rings every night is switched off, and then nobody hears the real one. So wait until it's
#     bad for several minutes in a row, and only end the alarm when it's good for several minutes in a row.
#     Otherwise it rings on, off, on, off. Ring for what your users feel (errors, waiting), not for every
#     number that looks strange.
# ID: Alarm yang berbunyi setiap malam akan dimatikan, lalu tidak ada yang mendengar alarm sungguhan. Jadi
#     tunggu sampai keadaannya buruk beberapa menit berturut-turut, dan akhiri alarm hanya setelah keadaannya
#     baik beberapa menit berturut-turut. Kalau tidak, ia berbunyi, mati, berbunyi, mati. Bunyikan untuk yang
#     dirasakan penggunamu (error, menunggu), bukan untuk setiap angka yang terlihat aneh.
# ---------------------------------------------------------------------------
in_a_row, longest = 0, 0
for bad in (True, True, False, True, True, True):
    in_a_row = in_a_row + 1 if bad else 0
    longest = max(longest, in_a_row)
print(longest)                                          # 3


# ---------------------------------------------------------------------------
# 7. Chains and spare parts
# EN: If you need ten parts and each works 99 % of the time, everything works only about 90 % of the time:
#     multiply. A second copy helps a lot, because both must break at the same time: 1 - 0.01 * 0.01. But this
#     is only true if they break independently. Two servers on the same power cable are one server.
# ID: Kalau kamu butuh sepuluh bagian dan masing-masing berfungsi 99 % dari waktu, semuanya hanya berfungsi
#     sekitar 90 % dari waktu: kalikan. Salinan kedua sangat membantu, karena keduanya harus rusak pada saat
#     yang sama: 1 - 0.01 * 0.01. Tapi ini hanya benar kalau mereka rusak tanpa saling memengaruhi. Dua server
#     di kabel listrik yang sama adalah satu server.
# ---------------------------------------------------------------------------
print(round(0.99 ** 10, 3), round(1 - 0.01 * 0.01, 4))  # 0.904 0.9999


# ---------------------------------------------------------------------------
# 8. What do they have in common?
# EN: "80 % of the errors come from phones" means nothing if 80 % of all visitors use phones. Compare shares:
#     how many of the phone requests fail, and how many of the others? The largest difference is your first
#     suspect. It is a suspect, not a proof: maybe the new version was only given to phones.
# ID: "80 % error berasal dari ponsel" tidak berarti apa-apa kalau 80 % dari semua pengunjung memakai ponsel.
#     Bandingkan bagiannya: berapa dari permintaan ponsel yang gagal, dan berapa dari yang lain? Selisih
#     terbesar adalah tersangka pertamamu. Ia tersangka, bukan bukti: mungkin versi barunya hanya diberikan ke
#     ponsel.
# ---------------------------------------------------------------------------
phones, others = [True] * 8 + [False] * 72, [True] * 2 + [False] * 18       # True = failed / gagal
print(sum(phones) / 10, sum(phones) / len(phones), sum(others) / len(others))  # 0.8 0.1 0.1


# ---------------------------------------------------------------------------
# 9. Following one request
# EN: One click can start ten things: login, database, pictures. A trace writes down when each of them began
#     and ended. The outer one always looks slow, because it waits for the others. So ask for its own time:
#     its length without the time in which a child was running. Children can overlap, so sort them by their
#     start and remember how far you have already counted.
# ID: Satu klik bisa memulai sepuluh hal: login, database, gambar. Sebuah trace mencatat kapan masing-masing
#     mulai dan berakhir. Yang terluar selalu terlihat lambat, karena ia menunggu yang lain. Jadi tanyakan
#     waktu sendirinya: panjangnya tanpa waktu saat seorang anak sedang berjalan. Anak-anak bisa bertumpuk,
#     jadi urutkan menurut mulainya dan ingat sampai mana kamu sudah menghitung.
# ---------------------------------------------------------------------------
covered, reached = 0, 0
for start, end in sorted([(30, 60), (10, 40)]):
    start = max(start, reached)
    covered += max(0, end - start)
    reached = max(reached, end)
print(covered)                                          # 50


# ---------------------------------------------------------------------------
# 10. The fuse
# EN: If a server doesn't answer, impatient programs ask again and again, and it never recovers. A circuit
#     breaker has three states: closed (everything passes), open (nothing passes, answer at once "not now"),
#     and after a pause one single test. Waiting longer after every failure (Topic 54) is the little brother
#     of this idea.
# ID: Kalau sebuah server tidak menjawab, program yang tidak sabar bertanya lagi dan lagi, dan ia tidak pernah
#     pulih. Circuit breaker punya tiga keadaan: tertutup (semuanya lewat), terbuka (tidak ada yang lewat,
#     langsung jawab "jangan sekarang"), dan setelah jeda satu percobaan saja. Menunggu makin lama setelah
#     setiap kegagalan (Topik 54) adalah adik dari ide ini.
# ---------------------------------------------------------------------------
opened, pause = 100, 30
print([(time, "blocked" if time < opened + pause else "test") for time in (110, 129, 130)])  # [(110, 'blocked'), (129, 'blocked'), (130, 'test')]


# ---------------------------------------------------------------------------
# 11. When it's burning
# EN: First stop the damage, then understand. Usually the last change is the reason, so go back to the last
#     version that worked (git revert, Topic 37). Write down what you do and when. Afterwards, write one page:
#     what happened, how did we notice, what will prevent it next time? Don't write who is guilty: people who
#     are afraid hide mistakes, and hidden mistakes come back.
# ID: Pertama hentikan kerusakannya, baru pahami. Biasanya perubahan terakhir adalah penyebabnya, jadi kembali
#     ke versi terakhir yang berfungsi (git revert, Topik 37). Catat apa yang kamu lakukan dan kapan.
#     Setelahnya, tulis satu halaman: apa yang terjadi, bagaimana kita mengetahuinya, apa yang akan
#     mencegahnya lain kali? Jangan tulis siapa yang bersalah: orang yang takut menyembunyikan kesalahan, dan
#     kesalahan yang disembunyikan akan kembali.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Looking only at the average waiting time.
#     - No data looks like no problem: count the silent minutes too.
#     - Writing passwords or whole messages of users into the log.
#     - An alarm without a sentence that says what to do.
#     - Backups that nobody has ever tried to restore.
# ID: - Hanya melihat rata-rata waktu tunggu.
#     - Tidak ada data terlihat seperti tidak ada masalah: hitung juga menit yang sunyi.
#     - Menulis password atau seluruh pesan pengguna ke dalam log.
#     - Alarm tanpa kalimat yang mengatakan apa yang harus dilakukan.
#     - Backup yang tidak pernah dicoba untuk dipulihkan.
# ---------------------------------------------------------------------------
