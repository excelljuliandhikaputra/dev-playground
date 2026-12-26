"""
Topic 53 - Messy Data
Topik 53 - Data yang Berantakan
===============================
EN: Topics covered in this lesson file. Read it before messy_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum messy_exercises_unsolved.py.

    1. Look first, then clean              | Lihat dulu, baru bersihkan
    2. Texts in a column: .str             | Teks di sebuah kolom: .str
    3. Texts that should be numbers        | Teks yang seharusnya angka
    4. Nearly the same: typos              | Hampir sama: salah ketik
    5. Dates                               | Tanggal
    6. One cell, three pieces: extract     | Satu sel, tiga informasi: extract
    7. From wide to long: melt             | Dari lebar ke panjang: melt
    8. Many tables, one table: concat      | Banyak tabel, satu tabel: concat
    9. Missing values, group by group      | Nilai kosong, per kelompok
   10. Double people                       | Orang yang tercatat dua kali
   11. Files from Excel                    | File dari Excel
   12. Common mistakes                     | Kesalahan umum

Run this file:  python messy_basics.py
EN: You need Topic 15 (pandas) and the regular expressions of Topic 39.
ID: Kamu butuh Topik 15 (pandas) dan regular expression dari Topik 39.
"""

import difflib
import io

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# 1. Look first, then clean
# EN: Data typed by people has typos, three ways to write a date, and a total row at the bottom. Look at it
#     before you change anything: dtypes, value_counts, and the strangest values. Never change the original
#     file, and write down what you changed.
# ID: Data yang diketik manusia berisi salah ketik, tiga cara menulis tanggal, dan baris total di bawah. Lihat
#     dulu sebelum mengubah apa pun: dtypes, value_counts, dan nilai yang paling aneh. Jangan pernah mengubah
#     file aslinya, dan catat apa yang kamu ubah.
# ---------------------------------------------------------------------------
cities = pd.Series(["Malang", "malang ", "MALANG", "Batu"])
print(cities.value_counts().to_dict())                  # {'Malang': 1, 'malang ': 1, 'MALANG': 1, 'Batu': 1}


# ---------------------------------------------------------------------------
# 2. Texts in a column: .str
# EN: .str uses a text method on every value of a Series, and missing values stay missing. For your own
#     function use .map(function): it calls the function once per value, also for missing ones.
# ID: .str memakai method teks untuk setiap nilai di Series, dan nilai kosong tetap kosong. Untuk fungsimu
#     sendiri pakai .map(fungsi): fungsinya dipanggil sekali per nilai, juga untuk yang kosong.
# ---------------------------------------------------------------------------
print(cities.str.strip().str.title().value_counts().to_dict())  # {'Malang': 3, 'Batu': 1}
print(cities.map(len).tolist())                         # [6, 7, 6, 4]
print(pd.Series(["Total", None, "Ani"]).str.lower().str.startswith("total").fillna(False).tolist())  # [True, False, False]


# ---------------------------------------------------------------------------
# 3. Texts that should be numbers
# EN: pd.to_numeric turns texts into numbers. errors="coerce" turns everything impossible into NaN instead of
#     crashing. Careful: in Indonesia "1.500" means one thousand five hundred, but Python reads 1.5! For such
#     texts write your own function: remove the dots, turn the comma into a dot, then float.
# ID: pd.to_numeric mengubah teks menjadi angka. errors="coerce" mengubah semua yang mustahil menjadi NaN,
#     bukan crash. Hati-hati: di Indonesia "1.500" berarti seribu lima ratus, tapi Python membacanya 1.5!
#     Untuk teks seperti itu, tulis fungsimu sendiri: hapus titiknya, ubah koma menjadi titik, lalu float.
# ---------------------------------------------------------------------------
print(pd.to_numeric(pd.Series(["12", "x", None]), errors="coerce").tolist())  # [12.0, nan, nan]
print(float("1.500"), float("1.500,25".replace(".", "").replace(",", ".")))  # 1.5 1500.25


# ---------------------------------------------------------------------------
# 4. Nearly the same: typos
# EN: difflib.get_close_matches(word, choices, n=1, cutoff=0.75) returns a list with the most similar choice,
#     or an empty list. The cutoff goes from 0 to 1. Too low and Batu becomes Bandung, too high and nothing is
#     found. It sees capital letters as different, so compare lower-case texts and translate back with a dict.
# ID: difflib.get_close_matches(word, choices, n=1, cutoff=0.75) mengembalikan list berisi pilihan yang paling
#     mirip, atau list kosong. Cutoff-nya dari 0 sampai 1. Terlalu rendah, Batu menjadi Bandung; terlalu
#     tinggi, tidak ada yang ditemukan. Huruf besar dianggap berbeda, jadi bandingkan teks huruf kecil, lalu
#     terjemahkan kembali dengan dict.
# ---------------------------------------------------------------------------
print(difflib.get_close_matches("surabya", ["surabaya", "malang"], n=1, cutoff=0.75), difflib.get_close_matches("paris", ["surabaya", "malang"], n=1, cutoff=0.75))  # ['surabaya'] []


# ---------------------------------------------------------------------------
# 5. Dates
# EN: 03/04/2026 is the 3rd of April here and the 4th of March in the USA. Always say which format you mean:
#     pd.to_datetime(texts, format="%d/%m/%Y", errors="coerce"). What doesn't fit becomes NaT, the "missing"
#     of dates. For several formats: read the column once per format, and fill the gaps of the first result
#     with the second one: first.fillna(second).
# ID: 03/04/2026 adalah 3 April di sini dan 4 Maret di Amerika. Selalu sebutkan format yang kamu maksud:
#     pd.to_datetime(texts, format="%d/%m/%Y", errors="coerce"). Yang tidak cocok menjadi NaT, "kosong"-nya
#     tanggal. Untuk beberapa format: baca kolomnya sekali per format, lalu isi bagian kosong hasil pertama
#     dengan yang kedua: first.fillna(second).
# ---------------------------------------------------------------------------
texts = pd.Series(["03/04/2026", "2026-04-05", "30/02/2026"])
first = pd.to_datetime(texts, format="%d/%m/%Y", errors="coerce")
second = pd.to_datetime(texts, format="%Y-%m-%d", errors="coerce")
print(first.isna().tolist(), first.fillna(second).dt.strftime("%d %b").tolist())  # [False, True, True] ['03 Apr', '05 Apr', nan]


# ---------------------------------------------------------------------------
# 6. One cell, three pieces: extract
# EN: Series.str.extract(pattern) makes one column per group of a regular expression, and (?P<name>...) gives
#     the column its name. An optional part is (?:...)?  The result contains texts, so turn numbers into
#     numbers afterwards.
# ID: Series.str.extract(pattern) membuat satu kolom per grup regular expression, dan (?P<name>...) memberi
#     nama kolomnya. Bagian yang boleh tidak ada ditulis (?:...)?  Hasilnya berisi teks, jadi ubah angkanya
#     menjadi angka setelah itu.
# ---------------------------------------------------------------------------
rooms = pd.Series(["B12 (30 seats)", "C7"]).str.extract(r"^(?P<building>[A-Z])(?P<room>\d+)\s*(?:\((?P<seats>\d+) seats\))?$")
rooms["seats"] = pd.to_numeric(rooms["seats"]).fillna(0).astype(int)
print(rooms.to_dict("list"))                            # {'building': ['B', 'C'], 'room': ['12', '7'], 'seats': [30, 0]}


# ---------------------------------------------------------------------------
# 7. From wide to long: melt
# EN: One column per month is nice to read, but bad to calculate with. melt keeps the id_vars and turns every
#     other column into rows: one column with the old name (var_name), one with the value (value_name).
#     sort_values(..., kind="stable") keeps the order of equal rows.
# ID: Satu kolom per bulan enak dibaca, tapi sulit dihitung. melt mempertahankan id_vars dan mengubah semua
#     kolom lain menjadi baris: satu kolom berisi nama lamanya (var_name), satu berisi nilainya (value_name).
#     sort_values(..., kind="stable") mempertahankan urutan baris yang sama.
# ---------------------------------------------------------------------------
wide = pd.DataFrame({"name": ["Ani", "Budi"], "quiz": [80, 70], "exam": [90, 60]})
print(wide.melt(id_vars="name", var_name="test", value_name="score").to_string(index=False))
# name test  score
#  Ani quiz     80
# Budi quiz     70
#  Ani exam     90
# Budi exam     60


# ---------------------------------------------------------------------------
# 8. Many tables, one table: concat
# EN: pd.concat puts tables under each other. Columns are matched by name, so rename first. ignore_index=True
#     gives a new index. reindex(columns=[...]) chooses the columns and their order, and creates missing ones
#     with NaN. dict.fromkeys(list) removes doubles and keeps the order.
# ID: pd.concat menumpuk tabel ke bawah. Kolom dicocokkan berdasarkan nama, jadi rename dulu.
#     ignore_index=True memberi index baru. reindex(columns=[...]) memilih kolom dan urutannya, dan membuat
#     kolom yang tidak ada dengan NaN. dict.fromkeys(list) membuang yang dobel dan mempertahankan urutan.
# ---------------------------------------------------------------------------
one, two = pd.DataFrame({"menu": ["Teh"]}), pd.DataFrame({"menu": ["Kopi"], "price": [9]})
print(pd.concat([one, two], ignore_index=True).reindex(columns=["price", "menu"]).to_dict("list"))  # {'price': [nan, 9.0], 'menu': ['Teh', 'Kopi']}
print(list(dict.fromkeys(["b", "a", "b"])))             # ['b', 'a']


# ---------------------------------------------------------------------------
# 9. Missing values, group by group
# EN: A missing rent in Malang is probably close to other rents in Malang.
#     groupby(...)[column].transform("median") returns one value per ROW, not per group, so it fits directly
#     into fillna. The median doesn't care about one crazy value, the average does.
# ID: Harga sewa yang kosong di Malang mungkin dekat dengan harga sewa lain di Malang.
#     groupby(...)[column].transform("median") mengembalikan satu nilai per BARIS, bukan per kelompok, jadi
#     langsung cocok untuk fillna. Median tidak terpengaruh satu nilai gila, rata-rata terpengaruh.
# ---------------------------------------------------------------------------
rent = pd.DataFrame({"city": ["A", "A", "A", "B"], "rent": [500, np.nan, 700, 90]})
print(rent.groupby("city")["rent"].transform("median").tolist())  # [600.0, 600.0, 600.0, 90.0]
print(rent["rent"].fillna(rent.groupby("city")["rent"].transform("median")).tolist())  # [500.0, 600.0, 700.0, 90.0]


# ---------------------------------------------------------------------------
# 10. Double people
# EN: drop_duplicates only finds rows that are exactly the same. So make a clean key first: lower case, single
#     spaces. groupby(key).first() takes for every column the first value that ISN'T missing, so the order of
#     the rows decides. argsort returns the positions that would sort an array, and iloc takes rows by
#     position. sort=False keeps the order in which the groups appear.
# ID: drop_duplicates hanya menemukan baris yang persis sama. Jadi buat dulu kunci yang bersih: huruf kecil,
#     spasi tunggal. groupby(key).first() mengambil nilai pertama yang TIDAK kosong untuk setiap kolom, jadi
#     urutan barisnya menentukan. argsort mengembalikan posisi yang akan mengurutkan sebuah array, dan iloc
#     mengambil baris berdasarkan posisi. sort=False mempertahankan urutan kemunculan kelompoknya.
# ---------------------------------------------------------------------------
print(" ".join("  Budi   SANTOSO ".lower().split()))    # budi santoso
double = pd.DataFrame({"key": ["budi", "budi"], "phone": [None, "0812"], "city": ["Batu", "Malang"]})
print(double.groupby("key").first().to_dict("list"))    # {'phone': ['0812'], 'city': ['Batu']}
print(double.isna().sum(axis=1).tolist(), np.array([3, 1, 2]).argsort(kind="stable").tolist())  # [1, 0] [1, 2, 0]


# ---------------------------------------------------------------------------
# 11. Files from Excel
# EN: Excel in Indonesia writes ; between the cells, because the comma is already used for decimals. It likes
#     title lines above the header, and old files are saved as cp1252 instead of utf-8 (then "é" crashes with
#     a UnicodeDecodeError). "utf-8-sig" also removes an invisible mark at the beginning that Excel writes.
#     Read everything as text first (dtype=str), otherwise the code 007 becomes 7. skiprows jumps over the
#     title. Path(path).read_text(encoding=...) gives you the whole file as one text, so you can look for the
#     header first. next(... for ... in ... if ...) returns the first match of a generator expression.
# ID: Excel di Indonesia menulis ; di antara sel, karena koma sudah dipakai untuk desimal. Ia suka baris judul
#     di atas header, dan file lama disimpan sebagai cp1252, bukan utf-8 (akibatnya "é" crash dengan
#     UnicodeDecodeError). "utf-8-sig" juga membuang tanda tak terlihat di awal file yang ditulis Excel. Baca
#     semuanya sebagai teks dulu (dtype=str), kalau tidak, kode 007 menjadi 7. skiprows melewati judulnya.
#     Path(path).read_text(encoding=...) memberimu seluruh file sebagai satu teks, jadi kamu bisa mencari
#     header-nya dulu. next(... for ... in ... if ...) mengembalikan yang pertama cocok dari sebuah generator
#     expression.
# ---------------------------------------------------------------------------
export = "Laporan Desember\n\ncode;name\n007;Ani\n;\n"
print(pd.read_csv(io.StringIO(export), sep=";", skiprows=2, dtype=str).dropna(how="all").to_dict("list"))  # {'code': ['007'], 'name': ['Ani']}
print(next(number for number, line in enumerate(export.split("\n")) if ";" in line))  # 2
try:
    "Café".encode("cp1252").decode("utf-8")
except UnicodeDecodeError as error:
    print(type(error).__name__)                         # UnicodeDecodeError


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - float("1.500") without thinking. No error, but the number is a thousand times too small.
#     - Letting pandas guess the date format. 03/04 silently becomes the wrong month.
#     - Filling a missing price with 0. Then every average is wrong. Missing is honest, 0 is a lie.
#     - Repairing strange values without telling anybody. Make a list and ask the person who knows the data.
#     - Cleaning by hand in Excel. Next month the new file arrives, and you begin again.
# ID: - float("1.500") tanpa berpikir. Tidak ada error, tapi angkanya seribu kali terlalu kecil.
#     - Membiarkan pandas menebak format tanggal. 03/04 diam-diam menjadi bulan yang salah.
#     - Mengisi harga yang kosong dengan 0. Semua rata-ratanya jadi salah. Kosong itu jujur, 0 itu bohong.
#     - Memperbaiki nilai aneh tanpa memberi tahu siapa pun. Buat daftarnya dan tanya orang yang paham datanya.
#     - Membersihkan manual di Excel. Bulan depan file barunya datang, dan kamu mulai dari awal lagi.
# ---------------------------------------------------------------------------
