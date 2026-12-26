"""
Topic 82 - Time Is Complicated
Topik 82 - Waktu Itu Rumit
========================================
EN: Topics covered in this lesson file. Read it before time_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum time_exercises_unsolved.py.

    1. Why time makes bugs                | Kenapa waktu membuat bug
    2. date, datetime, timedelta          | date, datetime, timedelta
    3. Months are not equal               | Bulan tidak sama panjang
    4. Comparing like a calendar          | Membandingkan seperti kalender
    5. Every day is a number              | Setiap hari adalah angka
    6. Two cycles at once                 | Dua siklus sekaligus
    7. One moment, many clocks            | Satu saat, banyak jam
    8. Zones with a name                  | Zona dengan nama
    9. Working days                       | Hari kerja
   10. The second Tuesday                 | Selasa kedua
   11. Gaps between appointments          | Celah di antara janji
   12. Common mistakes                    | Kesalahan umum

Run this file:  python time_basics.py
EN: You need Topic 12 (intermediate Python). Nothing has to be installed.
ID: Kamu butuh Topik 12 (Python menengah). Tidak ada yang perlu diinstal.
"""

from datetime import date, datetime, timedelta, timezone


# ---------------------------------------------------------------------------
# 1. Why time makes bugs
# EN: A minute has 60 seconds, a day 24 hours, a month 28 to 31 days, a year 365 or 366. At the same moment it
#     is Saturday in Surabaya and still Friday in New York. "One month later" has no clear answer on 31
#     January. Almost every app with dates had a bug because of this at some time. The rules aren't difficult,
#     but you have to know them.
# ID: Satu menit punya 60 detik, satu hari 24 jam, satu bulan 28 sampai 31 hari, satu tahun 365 atau 366. Pada
#     saat yang sama, di Surabaya sudah Sabtu dan di New York masih Jumat. "Satu bulan kemudian" tidak punya
#     jawaban yang jelas pada 31 Januari. Hampir setiap aplikasi dengan tanggal pernah punya bug karena ini.
#     Aturannya tidak sulit, tapi kamu harus mengetahuinya.
# ---------------------------------------------------------------------------
print(60 * 60 * 24, "seconds per day / detik per hari")  # 86400 seconds per day / detik per hari


# ---------------------------------------------------------------------------
# 2. date, datetime, timedelta
# EN: date is a day, datetime is a day with a time, and timedelta is a length of time. date minus date gives a
#     timedelta, and .days is a whole number. weekday() counts from 0 = Monday to 6 = Sunday. isoformat()
#     writes "year-month-day", and fromisoformat() reads it. In this form, texts are even in the right order
#     when you sort them.
# ID: date adalah sebuah hari, datetime adalah hari dengan jam, dan timedelta adalah lama waktu. date
#     dikurangi date memberi timedelta, dan .days adalah bilangan bulat. weekday() menghitung dari 0 = Senin
#     sampai 6 = Minggu. isoformat() menulis "tahun-bulan-tanggal", dan fromisoformat() membacanya. Dalam
#     bentuk ini, teksnya bahkan urut dengan benar saat disortir.
# ---------------------------------------------------------------------------
day = date(2026, 12, 26)
print(day + timedelta(days=10), (date(2027, 1, 1) - day).days, day.weekday(), day.year, day.month, day.day)  # 2027-01-05 6 5 2026 12 26
print(date.fromisoformat("2026-02-03"), sorted(["2026-10-01", "2026-09-30"]))  # 2026-02-03 ['2026-09-30', '2026-10-01']


# ---------------------------------------------------------------------------
# 3. Months are not equal
# EN: Leap years: 2024 yes (divisible by 4), 1900 no (divisible by 100), 2000 yes (divisible by 400). To add
#     months, don't add 30 days. Number the months without gaps: year * 12 + month - 1. Add, and split again
#     with divmod(..., 12). Then the day: if 31 is too large for the new month, take its last day.
# ID: Tahun kabisat: 2024 ya (habis dibagi 4), 1900 tidak (habis dibagi 100), 2000 ya (habis dibagi 400).
#     Untuk menambah bulan, jangan menambah 30 hari. Beri nomor pada bulan tanpa celah: tahun * 12 + bulan -
#     1. Tambahkan, lalu pisahkan lagi dengan divmod(..., 12). Lalu tanggalnya: kalau 31 terlalu besar untuk
#     bulan yang baru, ambil hari terakhirnya.
# ---------------------------------------------------------------------------
number = 2026 * 12 + 11 - 1 + 3          # November 2026 + 3 months / bulan
print(divmod(number, 12), "-> month / bulan", number % 12 + 1)  # (2027, 1) -> month / bulan 2
print(divmod(-1, 12), "(also works backwards / juga bisa mundur)")  # (-1, 11) (also works backwards / juga bisa mundur)


# ---------------------------------------------------------------------------
# 4. Comparing like a calendar
# EN: Python compares tuples from left to right: first the month, then the day. So (3, 13) < (3, 14) asks "was
#     the birthday this year already?" And True counts as 1 in a calculation. Dividing the days by 365.25 is
#     almost right, and almost right is wrong on exactly the day that matters.
# ID: Python membandingkan tuple dari kiri ke kanan: pertama bulannya, lalu tanggalnya. Jadi (3, 13) < (3, 14)
#     bertanya "apakah ulang tahun tahun ini sudah lewat?" Dan True dihitung sebagai 1 dalam perhitungan.
#     Membagi jumlah hari dengan 365,25 itu hampir benar, dan hampir benar itu salah tepat di hari yang
#     penting.
# ---------------------------------------------------------------------------
print((3, 13) < (3, 14), (12, 1) < (3, 14), 2026 - 2005 - ((3, 13) < (3, 14)))  # True False 20


# ---------------------------------------------------------------------------
# 5. Every day is a number
# EN: Computers don't store "26 December 2026" but the number of days since a starting point. Then a
#     difference is a simple minus. How many leap years were there before a year? before // 4 - before // 100
#     + before // 400. Add 365 for every year, the lengths of the months before, and the day.
# ID: Komputer tidak menyimpan "26 Desember 2026" tapi jumlah hari sejak sebuah titik awal. Maka selisihnya
#     cukup dikurangi. Ada berapa tahun kabisat sebelum sebuah tahun? before // 4 - before // 100 + before //
#     400. Tambahkan 365 untuk setiap tahun, panjang bulan-bulan sebelumnya, dan tanggalnya.
# ---------------------------------------------------------------------------
before = 2000 - 1
print(before // 4 - before // 100 + before // 400, "leap years before / tahun kabisat sebelum 2000")  # 484 leap years before / tahun kabisat sebelum 2000


# ---------------------------------------------------------------------------
# 6. Two cycles at once
# EN: % gives the place in a cycle. The Javanese calendar has a cycle of 7 and a cycle of 5 at the same time,
#     so the same pair comes back after 7 * 5 = 35 days. You need one day that you know for sure: 17 August
#     1945 was a Jumat Legi. In Python, % also works for days before that: -1 % 5 is 4.
# ID: % memberi tempat di dalam siklus. Kalender Jawa punya siklus 7 dan siklus 5 sekaligus, jadi pasangan
#     yang sama kembali setelah 7 * 5 = 35 hari. Kamu butuh satu hari yang kamu tahu pasti: 17 Agustus 1945
#     adalah Jumat Legi. Di Python, % juga bisa untuk hari sebelum itu: -1 % 5 adalah 4.
# ---------------------------------------------------------------------------
market = ["Legi", "Pahing", "Pon", "Wage", "Kliwon"]
print([market[number % 5] for number in (0, 1, 5, 7, -1)])  # ['Legi', 'Pahing', 'Legi', 'Pon', 'Kliwon']


# ---------------------------------------------------------------------------
# 7. One moment, many clocks
# EN: UTC is the world's common clock. Surabaya is 7 hours ahead: +07:00. A datetime with a zone is a real
#     moment: you can compare it with others and show it for another place with astimezone. Without a zone it
#     is only what a clock on a wall shows, and mixing both kinds is an error. strftime writes a text: %Y
#     year, %m month, %d day, %H hour, %M minute.
# ID: UTC adalah jam bersama untuk seluruh dunia. Surabaya 7 jam di depannya: +07:00. datetime dengan zona
#     adalah saat yang nyata: kamu bisa membandingkannya dengan yang lain dan menampilkannya untuk tempat lain
#     dengan astimezone. Tanpa zona, itu hanya yang ditunjukkan jam di dinding, dan mencampur keduanya adalah
#     error. strftime menulis teks: %Y tahun, %m bulan, %d tanggal, %H jam, %M menit.
# ---------------------------------------------------------------------------
match = datetime.fromisoformat("2026-12-26T20:00+07:00")
print(match.astimezone(timezone.utc), "|", match.astimezone(timezone(timedelta(hours=-5))).strftime("%d.%m. %H:%M"))  # 2026-12-26 13:00:00+00:00 | 26.12. 08:00
print(match == datetime.fromisoformat("2026-12-26T22:00+09:00"), match.tzinfo, match.isoformat(timespec="minutes"))  # True UTC+07:00 2026-12-26T20:00+07:00
try:
    print(match < datetime(2026, 12, 26, 21, 0))
except TypeError as error:
    print("TypeError:", error)                          # TypeError: can't compare offset-naive and offset-aware datetimes


# ---------------------------------------------------------------------------
# 8. Zones with a name
# EN: Indonesia has three fixed zones: WIB (+7), WITA (+8), and WIT (+9). In many other countries the clock
#     moves by one hour in spring and back in autumn, so "New York" is sometimes -5 and sometimes -4. For
#     this, Python has the module zoneinfo: ZoneInfo("Asia/Jakarta"). On Windows it needs the package tzdata
#     (python -m pip install tzdata). In the exercises you get the hours, so you don't need it. For a program:
#     store moments in UTC, and change them to local time only for showing.
# ID: Indonesia punya tiga zona tetap: WIB (+7), WITA (+8), dan WIT (+9). Di banyak negara lain, jamnya
#     dimajukan satu jam di musim semi dan dimundurkan lagi di musim gugur, jadi "New York" kadang -5 dan
#     kadang -4. Untuk itu, Python punya modul zoneinfo: ZoneInfo("Asia/Jakarta"). Di Windows modul itu butuh
#     paket tzdata (python -m pip install tzdata). Di soal kamu diberi jamnya, jadi kamu tidak membutuhkannya.
#     Untuk sebuah program: simpan saat dalam UTC, dan ubah ke waktu setempat hanya untuk ditampilkan.
# ---------------------------------------------------------------------------
print({name: str(timezone(timedelta(hours=hours))) for name, hours in (("WIB", 7), ("WITA", 8), ("WIT", 9), ("Delhi", 5.5))})  # {'WIB': 'UTC+07:00', 'WITA': 'UTC+08:00', 'WIT': 'UTC+09:00', 'Delhi': 'UTC+05:30'}


# ---------------------------------------------------------------------------
# 9. Working days
# EN: Go forward day by day, and count only the days that count. It is a simple loop, and for a few hundred
#     days it is fast enough. The most common question: does the first day count? Read the rule carefully, and
#     test a start on a Friday, on a weekend, and right before a holiday.
# ID: Maju hari demi hari, dan hitung hanya hari yang dihitung. Ini loop sederhana, dan untuk beberapa ratus
#     hari sudah cukup cepat. Pertanyaan yang paling sering: apakah hari pertama dihitung? Baca aturannya
#     dengan teliti, dan tes awal di hari Jumat, di akhir pekan, dan tepat sebelum hari libur.
# ---------------------------------------------------------------------------
day = date(2026, 12, 24)
for _ in range(4):
    day += timedelta(days=1)
    print(day, "counts / dihitung" if day.weekday() < 5 else "weekend / akhir pekan")
    # 2026-12-25 counts / dihitung
    # 2026-12-26 weekend / akhir pekan
    # 2026-12-27 weekend / akhir pekan
    # 2026-12-28 counts / dihitung


# ---------------------------------------------------------------------------
# 10. The second Tuesday
# EN: Collect all Tuesdays of the month in a list, then take the second one: index 1. The last one is index
#     -1. If the list has only four, there is no fifth: check the length first.
# ID: Kumpulkan semua hari Selasa di bulan itu di sebuah list, lalu ambil yang kedua: index 1. Yang terakhir
#     adalah index -1. Kalau list-nya hanya berisi empat, tidak ada yang kelima: periksa panjangnya dulu.
# ---------------------------------------------------------------------------
tuesdays = [number for number in range(1, 32) if date(2026, 12, number).weekday() == 1]
print(tuesdays, tuesdays[1], tuesdays[-1])              # [1, 8, 15, 22, 29] 8 29


# ---------------------------------------------------------------------------
# 11. Gaps between appointments
# EN: Sort all appointments by their beginning. Remember until when the time is taken so far. If the next
#     appointment begins later than that, there is a gap. Afterwards the time is taken until the LATER one of
#     both ends: a short appointment can lie inside a long one.
# ID: Urutkan semua janji menurut mulainya. Ingat sampai kapan waktunya terpakai sejauh ini. Kalau janji
#     berikutnya mulai setelah itu, ada celah. Setelahnya waktunya terpakai sampai yang LEBIH AKHIR dari kedua
#     selesainya: janji pendek bisa berada di dalam janji panjang.
# ---------------------------------------------------------------------------
taken = 8
for begin, stop in sorted([(13, 14), (9, 12), (10, 11)]):
    if begin > taken:
        print("free / kosong:", taken, "-", begin)
        # free / kosong: 8 - 9
        # free / kosong: 12 - 13
    taken = max(taken, stop)


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - "+ 30 days" for "one month later", and "/ 365" for an age.
#     - Comparing a time with a zone and a time without one.
#     - Storing local times in a database: later nobody knows which place was meant.
#     - Writing 03/04/2026: is that March or April? Write 2026-04-03.
#     - Testing only with today. Test 29 February, 31 December, and a Sunday.
# ID: - "+ 30 hari" untuk "satu bulan kemudian", dan "/ 365" untuk umur.
#     - Membandingkan waktu dengan zona dan waktu tanpa zona.
#     - Menyimpan waktu setempat di database: nanti tidak ada yang tahu tempat mana yang dimaksud.
#     - Menulis 03/04/2026: itu Maret atau April? Tulis 2026-04-03.
#     - Hanya mengetes dengan hari ini. Tes 29 Februari, 31 Desember, dan hari Minggu.
# ---------------------------------------------------------------------------
