"""
Topic 41 - Time Series: Data with Dates
Topik 41 - Data Waktu
=======================================
EN: Topics covered in this lesson file. Read it before time_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum time_exercises_unsolved.py.

    1. From text to dates                  | Dari teks ke tanggal
    2. Dates as index                      | Tanggal sebagai index
    3. The parts of a date                 | Bagian-bagian tanggal
    4. Days that aren't there              | Hari yang tidak ada
    5. Groups of time                      | Kelompok waktu
    6. Moving average                      | Rata-rata bergerak
    7. Looking back: shift                 | Melihat ke belakang: shift
    8. Never shuffle time                  | Jangan mengacak waktu
    9. Simple forecasts first              | Ramalan sederhana dulu
   10. Don't look into the future          | Jangan mengintip masa depan
   11. Backtesting                         | Backtesting
   12. Common mistakes                     | Kesalahan umum

Run this file:  python time_basics.py
EN: Needs pandas and NumPy. You need Topic 15 (pandas); sections 8 to 11 also need Topic 20.
ID: Butuh pandas dan NumPy. Kamu butuh Topik 15 (pandas); bagian 8 sampai 11 juga butuh Topik 20.
"""

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# 1. From text to dates
# EN: In a CSV, dates are only text, and text sorts wrongly: "01/02/2026" comes before "31/01/2026".
#     pd.to_datetime makes real dates. Always give the format. 03/04/2026 is 3 April in Indonesia, but
#     4 March in the USA, and without a format pandas has to guess.
# ID: Di CSV, tanggal hanyalah teks, dan urutan teks itu salah: "01/02/2026" muncul sebelum "31/01/2026".
#     pd.to_datetime membuat tanggal sungguhan. Selalu berikan format-nya. 03/04/2026 berarti 3 April di
#     Indonesia, tapi 4 Maret di Amerika, dan tanpa format pandas harus menebak.
#     %d = hari, %m = bulan, %Y = tahun 4 angka, %H:%M = jam dan menit
# ---------------------------------------------------------------------------
texts = pd.Series(["31/01/2026", "01/02/2026"])
print(sorted(texts))                                    # ['01/02/2026', '31/01/2026']
dates = pd.to_datetime(texts, format="%d/%m/%Y")
print(dates.tolist()[0], dates.is_monotonic_increasing)  # 2026-01-31 00:00:00 True
print(pd.to_datetime("03/04/2026", format="%d/%m/%Y").month_name())  # April


# ---------------------------------------------------------------------------
# 2. Dates as index
# EN: A time series is a Series with dates as index. With groupby you can use the dates directly, even if they
#     aren't a column. The result is sorted, and days with several rows are melted together. With .loc you can
#     then write a month or a range as text. Here the END is included.
# ID: Data waktu adalah Series dengan tanggal sebagai index. Di groupby, tanggalnya bisa langsung dipakai, walaupun
#     bukan sebuah kolom. Hasilnya terurut, dan hari dengan beberapa baris dilebur. Setelah itu, di .loc kamu bisa
#     menulis bulan atau rentang sebagai teks. Di sini AKHIRNYA ikut.
# ---------------------------------------------------------------------------
visits = pd.DataFrame({"day": ["02/02/2026", "31/01/2026", "02/02/2026", "05/02/2026"], "guests": [4, 9, 1, 7]})
guests = visits["guests"].groupby(pd.to_datetime(visits["day"], format="%d/%m/%Y")).sum()
print(guests)
# day
# 2026-01-31    9
# 2026-02-02    5
# 2026-02-05    7
# Name: guests, dtype: int64
print(guests.loc["2026-02"].tolist(), guests.loc["2026-01-31":"2026-02-02"].tolist())  # [5, 7] [9, 5]
print(guests.index[0], "|", guests.index[-1] - guests.index[0])  # 2026-01-31 00:00:00 | 5 days 00:00:00


# ---------------------------------------------------------------------------
# 3. The parts of a date
# EN: An index of dates knows its .year, .month, .day and .day_of_week (0 = Monday, 6 = Sunday). A normal column
#     needs .dt in between: df["day"].dt.month. strftime writes a date the way you like.
# ID: Index berisi tanggal tahu .year, .month, .day, dan .day_of_week-nya (0 = Senin, 6 = Minggu). Kolom biasa
#     butuh .dt di tengahnya: df["day"].dt.month. strftime menulis tanggal sesuai keinginanmu.
# ---------------------------------------------------------------------------
print(guests.index.day_of_week.tolist(), guests.index.day_name().tolist())  # [5, 0, 3] ['Saturday', 'Monday', 'Thursday']
print(guests.groupby(guests.index.month).mean().to_dict())  # {1: 9.0, 2: 6.0}
print(guests.index[0].strftime("%d-%m-%Y"), guests.index[0].strftime("%Y/%m"))  # 31-01-2026 2026/01


# ---------------------------------------------------------------------------
# 4. Days that aren't there
# EN: On 1, 3 and 4 February nobody came, so there are no rows. The mean is too high, and "7 rows back" isn't "one
#     week back". asfreq("D") gives every day a row. Think about what an empty day MEANS: closed or nobody there is 0,
#     a broken sensor is NaN (unknown).
#     pd.date_range makes a list of dates. pd.Timedelta is an amount of time that you can add.
# ID: Pada 1, 3, dan 4 Februari tidak ada yang datang, jadi tidak ada barisnya. Rata-ratanya terlalu tinggi, dan "7
#     baris ke belakang" bukan "seminggu yang lalu". asfreq("D") memberi setiap hari sebuah baris. Pikirkan ARTI hari
#     yang kosong: tutup atau tidak ada tamu berarti 0, sensor rusak berarti NaN (tidak diketahui).
#     pd.date_range membuat deretan tanggal. pd.Timedelta adalah lama waktu yang bisa ditambahkan.
# ---------------------------------------------------------------------------
print(guests.mean(), "->", guests.asfreq("D", fill_value=0).mean())  # 7.0 -> 3.5
print(guests.asfreq("D").tolist())                      # [9.0, nan, 5.0, nan, nan, 7.0]
print(guests.asfreq("D", fill_value=0).tolist())        # [9, 0, 5, 0, 0, 7]
start = pd.Timestamp("2026-02-27") + pd.Timedelta(days=1)
print([day.strftime("%d %b") for day in pd.date_range(start, periods=3)])  # ['28 Feb', '01 Mar', '02 Mar']


# ---------------------------------------------------------------------------
# 5. Groups of time
# EN: resample is a groupby for time: "MS" = months (named after their first day), "W" = weeks (named after their
#     last day, a Sunday), "h" = hours. Unlike groupby, it also shows groups without any rows.
# ID: resample adalah groupby untuk waktu: "MS" = bulan (dinamai hari pertamanya), "W" = minggu (dinamai hari
#     terakhirnya, hari Minggu), "h" = jam. Berbeda dengan groupby, kelompok tanpa baris juga ditampilkan.
# ---------------------------------------------------------------------------
sparse = pd.Series([5, 6, 2], index=pd.to_datetime(["2026-01-30", "2026-01-31", "2026-03-02"]))
print(sparse.resample("MS").sum())
# 2026-01-01    11
# 2026-02-01     0
# 2026-03-01     2
# Freq: MS, dtype: int64
print(sparse.groupby(sparse.index.month).sum().to_dict(), "<- February is missing / Februari hilang")  # {1: 11, 3: 2} <- February is missing / Februari hilang
print(sparse.resample("W").sum().head(2))
# 2026-02-01    11
# 2026-02-08     0
# Freq: W-SUN, dtype: int64


# ---------------------------------------------------------------------------
# 6. Moving average
# EN: rolling(3).mean() gives every day the average of itself and the 2 days before. Noise gets smaller, but the line
#     also reacts later. For data with a weekly pattern, use 7: then every window has each weekday once.
# ID: rolling(3).mean() memberi setiap hari rata-rata dari hari itu dan 2 hari sebelumnya. Noise mengecil, tapi
#     garisnya juga bereaksi lebih lambat. Untuk data dengan pola mingguan, pakai 7: maka setiap jendela berisi setiap
#     hari dalam seminggu tepat satu kali.
# ---------------------------------------------------------------------------
steps = pd.Series([3, 9, 6, 30, 6], index=pd.date_range("2026-04-01", periods=5))
print(steps.rolling(3).mean().tolist())                 # [nan, nan, 6.0, 15.0, 14.0]
print(steps.rolling(3).mean().dropna().tolist())        # [6.0, 15.0, 14.0]


# ---------------------------------------------------------------------------
# 7. Looking back: shift
# EN: shift(1) moves all values one row down, so every day sees the value of yesterday. That makes comparing easy, and
#     no loop is needed. A condition in [ ] keeps only the rows you want.
# ID: shift(1) menggeser semua nilai satu baris ke bawah, jadi setiap hari melihat nilai kemarin.
#     Membandingkan menjadi mudah, tanpa loop. Syarat di dalam [ ] hanya mempertahankan baris yang kamu mau.
# ---------------------------------------------------------------------------
print(steps.shift(1).tolist())                          # [nan, 3.0, 9.0, 6.0, 30.0]
print((steps - steps.shift(1)).tolist())                # [nan, 6.0, -3.0, 24.0, -24.0]
higher = steps > steps.shift(1)
print(steps[higher].tolist())                           # [9, 30]


# ---------------------------------------------------------------------------
# 8. Never shuffle time
# EN: train_test_split from Topic 20 picks random rows. With time that is cheating: the model would learn from
#     Tuesday and Thursday, and then "predict" Wednesday. In real life you only know the past. So: the oldest part is
#     for training, the newest part for testing. iloc cuts by position.
# ID: train_test_split dari Topik 20 memilih baris secara acak. Untuk data waktu itu curang: modelnya belajar dari
#     Selasa dan Kamis, lalu "meramal" Rabu. Di dunia nyata kamu hanya tahu masa lalu. Jadi: bagian terlama untuk
#     training, bagian terbaru untuk ujian. iloc memotong menurut posisi.
# ---------------------------------------------------------------------------
past, future = steps.iloc[:3], steps.iloc[3:]
print(past.tolist(), future.tolist())                   # [3, 9, 6] [30, 6]


# ---------------------------------------------------------------------------
# 9. Simple forecasts first
# EN: Before you train anything, make a guess that costs nothing: "tomorrow is like today", "always the average", or
#     "like the same day last week". Such a guess is called a baseline. Often it is surprisingly good. If your model
#     doesn't beat it, you don't need the model.
#     A DataFrame may mix a single value (used for every row) and a list, if you give it an index.
# ID: Sebelum melatih apa pun, buat tebakan yang gratis: "besok sama seperti hari ini", "selalu rata-ratanya",
#     atau "sama seperti hari yang sama minggu lalu". Tebakan seperti ini disebut baseline. Sering kali
#     hasilnya bagus, di luar dugaan. Kalau modelmu tidak mengalahkannya, kamu tidak butuh model itu.
#     DataFrame boleh mencampur satu nilai (dipakai untuk setiap baris) dan sebuah list, kalau diberi index.
# ---------------------------------------------------------------------------
pattern = [10, 20, 30]
print([pattern[number % 3] for number in range(7)])     # [10, 20, 30, 10, 20, 30, 10]
print(pd.DataFrame({"same": 8, "pattern": [pattern[n % 3] for n in range(2)]}, index=pd.date_range("2026-04-06", periods=2)))
#             same  pattern
# 2026-04-06     8       10
# 2026-04-07     8       20
print(np.abs(future.to_numpy() - np.array([6, 6])).mean())  # 12.0


# ---------------------------------------------------------------------------
# 10. Don't look into the future
# EN: A model for tomorrow may only use what you know today. rolling includes the current day, so as a feature it
#     contains a part of the answer! This mistake is called leakage: wonderful scores at home, useless in real life.
#     First shift(1), then rolling.
# ID: Model untuk besok hanya boleh memakai yang kamu tahu hari ini. rolling menyertakan hari itu sendiri,
#     jadi sebagai fitur ia berisi sebagian jawabannya! Kesalahan ini disebut leakage (kebocoran): skornya
#     luar biasa di rumah, tapi tidak berguna di dunia nyata. shift(1) dulu, baru rolling.
# ---------------------------------------------------------------------------
print(pd.DataFrame({"wrong": steps.rolling(2).mean(), "right": steps.shift(1).rolling(2).mean(), "target": steps}))
#             wrong  right  target
# 2026-04-01    NaN    NaN       3
# 2026-04-02    6.0    NaN       9
# 2026-04-03    7.5    6.0       6
# 2026-04-04   18.0    7.5      30
# 2026-04-05   18.0   18.0       6


# ---------------------------------------------------------------------------
# 11. Backtesting
# EN: One test period may be an easy one. So stand at several days in the past, predict from there, and
#     compare with what really happened. A function can be an argument, so the same backtest can judge every
#     forecast.
# ID: Satu periode uji bisa saja kebetulan mudah. Jadi berdirilah di beberapa hari di masa lalu, ramal dari sana, dan
#     bandingkan dengan yang benar-benar terjadi. Sebuah fungsi bisa menjadi argumen, jadi backtest yang sama bisa
#     menilai semua ramalan.
# ---------------------------------------------------------------------------
def like_today(train, days):
    return [train.iloc[-1]] * days


for now in (2, 3, 4):
    guess = like_today(steps.iloc[:now], 1)
    print("known:", steps.iloc[:now].tolist(), "guess:", guess[0], "real:", steps.iloc[now])
    # known: [3, 9] guess: 9 real: 6
    # known: [3, 9, 6] guess: 6 real: 30
    # known: [3, 9, 6, 30] guess: 30 real: 6


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Dates without a format: day and month are swapped, and nothing crashes.
#     - shift(7) on data with missing days: that isn't last week. First asfreq.
#     - A strange last month: maybe it isn't over yet. Compare whole months only.
#     - Percent change from 0: you get inf. Decide what to do with zeros.
#     - Trees (Topic 35) can't predict higher than anything they have seen. In growing data, that hurts.
#     - Holidays, exams, semester breaks: you know them in advance, but the model doesn't, unless you tell it.
# ID: - Tanggal tanpa format: hari dan bulan tertukar, dan tidak ada yang crash.
#     - shift(7) pada data dengan hari yang hilang: itu bukan minggu lalu. asfreq dulu.
#     - Bulan terakhir yang aneh: mungkin bulannya belum selesai. Bandingkan bulan yang utuh saja.
#     - Perubahan persen dari 0: hasilnya inf. Tentukan sikapmu terhadap nol.
#     - Pohon (Topik 35) tidak bisa meramal lebih tinggi dari yang pernah dilihatnya. Di data yang tumbuh, itu
#       merugikan.
#     - Hari libur, ujian, libur semester: kamu sudah tahu sebelumnya, tapi modelnya tidak, kecuali kamu beri tahu.
# ---------------------------------------------------------------------------
