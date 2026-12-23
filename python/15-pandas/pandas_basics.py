"""
Topic 15 - pandas
Topik 15 - pandas
=================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Why pandas? The Series               | Kenapa pandas? Series
    2. DataFrame: a table from a dict       | DataFrame: tabel dari dict
    3. Reading a CSV and a first look       | Membaca CSV dan melihat isinya
    4. Selecting columns and rows           | Memilih kolom dan baris
    5. Filtering rows                       | Menyaring baris
    6. Missing values                       | Nilai yang hilang (missing value)
    7. New columns and sorting              | Kolom baru dan mengurutkan
    8. Counting and grouping                | Menghitung dan mengelompokkan
    9. Merging tables and saving a CSV      | Menggabung tabel dan menyimpan CSV
   10. Common mistakes, pandas versions     | Kesalahan umum, versi pandas

Run this file:  python pandas_basics.py
EN: pandas must be installed first:  python -m pip install pandas
    The file reads grades.csv and students.csv (same folder) and creates
    output_report.csv. The output_ file can be deleted.
ID: pandas harus diinstal dulu:  python -m pip install pandas
    File ini membaca grades.csv dan students.csv (folder yang sama) dan
    membuat output_report.csv. File output_ boleh dihapus.
"""

# EN: pandas is not part of Python itself, so first check that it is
#     installed. "as pd" is the short name everybody uses (like np for NumPy).
# ID: pandas bukan bawaan Python, jadi cek dulu apakah sudah terinstal.
#     "as pd" adalah nama pendek yang dipakai semua orang (seperti np untuk NumPy).
try:
    import pandas as pd
except ModuleNotFoundError:
    print("pandas is not installed. Run: python -m pip install pandas")
    print("pandas belum terinstal. Jalankan: python -m pip install pandas")
    raise SystemExit

import numpy as np                      # installed together with pandas / ikut terinstal bersama pandas
from pathlib import Path

# EN: Show up to 20 columns side by side, in lines up to 120 characters.
#     Without these two lines a wide table can be cut ("...") or wrapped,
#     depending on the size of your terminal. Accept them for now.
# ID: Tampilkan sampai 20 kolom berdampingan, dengan baris sampai 120 karakter.
#     Tanpa dua baris ini, tabel yang lebar bisa terpotong ("...") atau
#     terlipat, tergantung ukuran terminal-mu. Terima saja dulu.
pd.set_option("display.max_columns", 20)
pd.set_option("display.width", 120)


# ---------------------------------------------------------------------------
# 1. Why pandas? The Series
# EN: NumPy (Topic 14) is great for numbers, but real data is usually a
#     TABLE: names, cities and scores mixed together, with some values
#     missing. pandas is built on top of NumPy for exactly that kind of data.
#     In AI/ML work, pandas is how you load and clean a dataset before you
#     train a model on it.
#     A SERIES is ONE column: values plus labels (the INDEX). It is like a
#     NumPy array with names, and math still works on all values at once.
# ID: NumPy (Topik 14) hebat untuk angka, tapi data sungguhan biasanya berupa
#     TABEL: nama, kota, dan nilai bercampur, dan sebagian nilainya hilang.
#     pandas dibangun di atas NumPy khusus untuk data seperti itu.
#     Di dunia AI/ML, pandas dipakai untuk memuat dan membersihkan dataset
#     sebelum kamu melatih model dengannya.
#     SERIES adalah SATU kolom: nilai-nilai plus label (INDEX). Mirip array
#     NumPy yang punya nama, dan operasi matematika tetap berlaku untuk semua
#     nilai sekaligus.
# ---------------------------------------------------------------------------
scores = pd.Series([88, 72, 95, 45], index=["Ani", "Budi", "Citra", "Dimas"])
print(scores)
# Ani      88
# Budi     72
# Citra    95
# Dimas    45
# dtype: int64

print(scores["Citra"])                  # 95    (by label / lewat label)
print(scores.mean())                    # 75.0
print((scores + 5).tolist())            # [93, 77, 100, 50]  (no loop needed / tanpa loop)
print(scores[scores >= 65].tolist())    # [88, 72, 95]       (boolean mask, like NumPy)
print(scores.index.tolist())            # ['Ani', 'Budi', 'Citra', 'Dimas']

# EN: .tolist() turns a Series into a normal Python list (same as NumPy).
# ID: .tolist() mengubah Series menjadi list Python biasa (sama seperti NumPy).


# ---------------------------------------------------------------------------
# 2. DataFrame: a table from a dict
# EN: A DATAFRAME is a whole table: several columns (each one a Series)
#     that share one index, the row labels 0, 1, 2, ...
#     The easiest way to make one is a dict:
#         key = column name, value = list with the values of that column
#     All lists must have the same length.
# ID: DATAFRAME adalah satu tabel utuh: beberapa kolom (masing-masing sebuah
#     Series) yang memakai index yang sama, yaitu label baris 0, 1, 2, ...
#     Cara termudah membuatnya adalah dari dict:
#         key = nama kolom, value = list berisi nilai-nilai kolom itu
#     Semua list harus sama panjang.
# ---------------------------------------------------------------------------
courses = pd.DataFrame({
    "course": ["Algorithms", "Discrete Mathematics", "English", "Pancasila"],
    "credits": [3, 3, 2, 2],
})
print(courses)
#                  course  credits
# 0            Algorithms        3
# 1  Discrete Mathematics        3
# 2               English        2
# 3             Pancasila        2

print(courses.shape)                    # (4, 2)   (rows, columns) / (baris, kolom)
print(courses.columns.tolist())         # ['course', 'credits']
print(courses["credits"].sum())         # 10


# ---------------------------------------------------------------------------
# 3. Reading a CSV and a first look
# EN: pd.read_csv() reads a whole CSV file into a DataFrame in ONE line:
#     the header becomes the column names and numbers become numbers
#     (no int() needed like in Topic 09). Use HERE so the file is found from
#     any terminal folder (same pattern as Topic 09).
#     The first things to do with new data:
#       .shape     rows and columns         .head(n)  the first n rows (default 5)
#       .columns   the column names         .tail(n)  the last n rows
#       .dtypes    the type of each column  .info()   columns, types, missing values
#       .describe() count, mean, min, max... of numbers
# ID: pd.read_csv() membaca seluruh file CSV menjadi DataFrame dalam SATU
#     baris: header menjadi nama kolom dan angka langsung menjadi angka
#     (tidak perlu int() seperti di Topik 09). Pakai HERE supaya file-nya
#     ketemu dari folder terminal mana pun (pola yang sama dengan Topik 09).
#     Hal pertama yang dilakukan pada data baru:
#       .shape     jumlah baris dan kolom   .head(n)  n baris pertama (default 5)
#       .columns   nama-nama kolom          .tail(n)  n baris terakhir
#       .dtypes    tipe setiap kolom        .info()   kolom, tipe, nilai yang hilang
#       .describe() count, mean, min, max... dari kolom angka
# ---------------------------------------------------------------------------
HERE = Path(__file__).parent            # the folder this .py file is in
grades = pd.read_csv(HERE / "grades.csv")

print(grades.shape)                     # (14, 8)
print(grades.columns.tolist())
# ['student_id', 'name', 'entry_year', 'city', 'algorithms', 'discrete_math', 'english', 'pancasila']

print(grades.head(3))
#    student_id           name  entry_year      city  algorithms  discrete_math  english  pancasila
# 0         101     Ani Wijaya        2025  Surabaya          88             92     85.0       90.0
# 1         102   Budi Santoso        2025  Sidoarjo          72             65     80.0       78.0
# 2         103  Citra Lestari        2026  Surabaya          95             58     90.0       88.0

print(grades.tail(2))
#     student_id          name  entry_year      city  algorithms  discrete_math  english  pancasila
# 12         113  Lina Marlina        2025  Surabaya          70             74     82.0        NaN
# 13         114  Rudi Hartono        2025    Gresik          55             60     65.0       58.0

# EN: NaN means "Not a Number": the value is MISSING (an empty cell in the
#     CSV). english and pancasila contain a NaN, and NaN is a float, so the
#     whole column becomes float64: 85 is shown as 85.0.
# ID: NaN artinya "Not a Number": nilainya HILANG (sel kosong di CSV).
#     english dan pancasila berisi NaN, dan NaN bertipe float, jadi seluruh
#     kolom itu menjadi float64: 85 ditampilkan sebagai 85.0.

print(grades.dtypes)
# student_id         int64
# name                 str        <- pandas 2 shows: object
# entry_year         int64
# city                 str        <- pandas 2 shows: object
# algorithms         int64
# discrete_math      int64
# english          float64
# pancasila        float64
# dtype: object

# EN: The output of .dtypes and .info() can look slightly different on
#     your computer: text columns are "object" in pandas 2 and "str" in
#     pandas 3. Both simply mean "text".
# ID: Output .dtypes dan .info() bisa sedikit berbeda di komputermu: kolom
#     teks tertulis "object" di pandas 2 dan "str" di pandas 3. Keduanya
#     artinya sama: "teks".

grades.info()                           # info() prints by itself, no print() needed / mencetak sendiri
# <class 'pandas.DataFrame'>
# RangeIndex: 14 entries, 0 to 13
# Data columns (total 8 columns):
#  #   Column         Non-Null Count  Dtype
# ---  ------         --------------  -----
#  ...
#  6   english        13 non-null     float64     <- 13 of 14: one value is missing
#  7   pancasila      12 non-null     float64     <- 12 of 14: two values are missing
#  ...

print(grades["english"].describe().round(2))
# count    13.00          <- NaN is not counted / NaN tidak dihitung
# mean     78.77
# std      10.63
# min      60.00
# 25%      70.00
# 50%      80.00
# 75%      88.00
# max      95.00
# Name: english, dtype: float64


# ---------------------------------------------------------------------------
# 4. Selecting columns and rows
# EN: df["col"]            -> ONE column, as a Series
#     df[["col1", "col2"]] -> SEVERAL columns, as a new DataFrame
#                             (the outer [ ] selects, the inner [ ] is a list)
#     df.loc[row, col]     -> by LABEL: the index label and the column name
#     df.iloc[row, col]    -> by POSITION: numbers, like list indexes
#     Careful: a loc slice INCLUDES the end label, an iloc slice stops BEFORE
#     the end (like lists).
# ID: df["kolom"]          -> SATU kolom, berupa Series
#     df[["kol1", "kol2"]] -> BEBERAPA kolom, berupa DataFrame baru
#                             ([ ] luar untuk memilih, [ ] dalam adalah list)
#     df.loc[baris, kolom] -> lewat LABEL: label index dan nama kolom
#     df.iloc[baris, kolom]-> lewat POSISI: angka, seperti index list
#     Hati-hati: slice loc TERMASUK label akhirnya, slice iloc berhenti
#     SEBELUM akhirnya (seperti list).
# ---------------------------------------------------------------------------
names = grades["name"]
print(type(names).__name__)             # Series
print(names.head(3).tolist())           # ['Ani Wijaya', 'Budi Santoso', 'Citra Lestari']

small = grades[["name", "city", "algorithms"]]
print(type(small).__name__)             # DataFrame
print(small.head(3))
#             name      city  algorithms
# 0     Ani Wijaya  Surabaya          88
# 1   Budi Santoso  Sidoarjo          72
# 2  Citra Lestari  Surabaya          95

print(grades.loc[5, "name"])            # Excell   (row label 5, column "name")
print(grades.loc[0:2, ["name", "english"]])
#             name  english
# 0     Ani Wijaya     85.0
# 1   Budi Santoso     80.0
# 2  Citra Lestari     90.0       <- label 2 is included / label 2 ikut

print(grades.iloc[0, 1])                # Ani Wijaya   (row position 0, column position 1)
print(grades.iloc[0:2, 0:2])
#    student_id          name
# 0         101    Ani Wijaya
# 1         102  Budi Santoso     <- position 2 is NOT included / posisi 2 TIDAK ikut
print(grades.iloc[-1]["name"])          # Rudi Hartono  (-1 = the last row / baris terakhir)


# ---------------------------------------------------------------------------
# 5. Filtering rows
# EN: A comparison on a column gives a Series of True/False (a boolean
#     MASK), just like NumPy. df[mask] keeps only the rows where it is True.
#     Combine conditions with  &  (and),  |  (or),  ~  (not), and put EVERY
#     condition in ( ). Python's `and` / `or` / `not` do NOT work here.
#     .isin(list) is True when the value is one of the list items (like SQL IN).
# ID: Perbandingan pada sebuah kolom menghasilkan Series berisi True/False
#     (MASK boolean), sama seperti NumPy. df[mask] hanya menyimpan baris
#     yang bernilai True.
#     Gabungkan kondisi dengan  &  (dan),  |  (atau),  ~  (bukan), dan taruh
#     SETIAP kondisi di dalam ( ). `and` / `or` / `not` milik Python TIDAK
#     bisa dipakai di sini.
#     .isin(list) bernilai True kalau nilainya salah satu isi list (seperti IN di SQL).
# ---------------------------------------------------------------------------
mask = grades["algorithms"] >= 85
print(mask.head(4).tolist())            # [True, False, True, False]

top_algorithms = grades[mask]
print(top_algorithms[["name", "algorithms"]])
#              name  algorithms
# 0      Ani Wijaya          88
# 2   Citra Lestari          95
# 5          Excell          93
# 11   Kartika Sari          90
# EN: The index labels (0, 2, 5, 11) stay the same as in the full table.
# ID: Label index (0, 2, 5, 11) tetap sama seperti di tabel lengkap.

surabaya_good = grades[(grades["city"] == "Surabaya") & (grades["english"] >= 85)]
print(surabaya_good["name"].tolist())   # ['Ani Wijaya', 'Citra Lestari', 'Excell', 'Hana Safitri']

any_low = grades[(grades["algorithms"] < 60) | (grades["discrete_math"] < 60)]
print(any_low["name"].tolist())
# ['Citra Lestari', 'Dimas Pratama', 'Gita Maharani', 'Joko Susilo', 'Rudi Hartono']

outside_surabaya = grades[~(grades["city"] == "Surabaya")]
print(len(outside_surabaya))            # 9   (same as grades["city"] != "Surabaya")

near_surabaya = grades[grades["city"].isin(["Sidoarjo", "Gresik"])]
print(near_surabaya["name"].tolist())
# ['Budi Santoso', 'Eka Putri', 'Gita Maharani', 'Indra Kusuma', 'Joko Susilo', 'Rudi Hartono']

# EN: loc can take a mask for the rows and a column name at the same time.
# ID: loc bisa menerima mask untuk baris sekaligus nama kolom.
print(grades.loc[grades["entry_year"] == 2026, "name"].tolist())
# ['Citra Lestari', 'Dimas Pratama', 'Excell', 'Gita Maharani', 'Indra Kusuma', 'Kartika Sari']


# ---------------------------------------------------------------------------
# 6. Missing values
# EN: Real data almost always has holes. Find them first:
#       df.isna()          True where a value is missing
#       df.isna().sum()    how many are missing in each column
#     Then choose what to do:
#       df.dropna()                     remove rows that have ANY missing value
#       df.dropna(subset=["english"])   only look at the english column
#       df.fillna(value)                put a value in every hole
#     mean(), sum(), max()... SKIP missing values automatically.
#     These methods return a NEW DataFrame/Series; the original stays the
#     same until you assign the result to a variable.
#     (Most machine learning models refuse NaN, so this is a usual first step.)
# ID: Data sungguhan hampir selalu punya "lubang". Temukan dulu:
#       df.isna()          True di tempat yang nilainya hilang
#       df.isna().sum()    berapa yang hilang di setiap kolom
#     Lalu pilih yang mau dilakukan:
#       df.dropna()                     hapus baris yang punya nilai hilang APA PUN
#       df.dropna(subset=["english"])   hanya melihat kolom english
#       df.fillna(nilai)                isi setiap lubang dengan sebuah nilai
#     mean(), sum(), max()... otomatis MELEWATI nilai yang hilang.
#     Method-method ini mengembalikan DataFrame/Series BARU; aslinya tetap
#     sama sampai hasilnya kamu simpan ke sebuah variabel.
#     (Kebanyakan model machine learning menolak NaN, jadi ini langkah awal yang umum.)
# ---------------------------------------------------------------------------
print(grades.isna().sum())
# student_id       0
# name             0
# entry_year       0
# city             0
# algorithms       0
# discrete_math    0
# english          1
# pancasila        2
# dtype: int64

print(grades.loc[grades["pancasila"].isna(), "name"].tolist())  # ['Fajar Nugroho', 'Lina Marlina']
print(round(float(grades["english"].mean()), 2))                # 78.77  (13 values, NaN skipped)

complete_rows = grades.dropna()
print(len(complete_rows))                                       # 11
print(len(grades.dropna(subset=["english"])))                   # 13
print(len(grades))                                              # 14  (unchanged / tidak berubah)

zero_filled = grades.fillna({"english": 0, "pancasila": 0})     # a dict: column -> value
print(zero_filled.loc[[6, 9], ["name", "english", "pancasila"]])
#             name  english  pancasila
# 6  Fajar Nugroho     76.0        0.0
# 9   Indra Kusuma      0.0       75.0

english_average = round(float(grades["english"].mean()), 2)
fair = grades.copy()                                            # a separate copy / salinan terpisah
fair["english"] = grades["english"].fillna(english_average)
print(fair.loc[9, "english"])                                   # 78.77
print(int(grades.isna().sum().sum()))                           # 3   (grades still has its NaN)

# EN: For the rest of this file we keep the NaN values: mean() skips them.
# ID: Untuk sisa file ini NaN-nya dibiarkan: mean() melewatinya.


# ---------------------------------------------------------------------------
# 7. New columns and sorting
# EN: df["new"] = ...  adds a column (or replaces it if it already exists).
#     - Math on whole columns, no loop:  df["a"] + df["b"],  df[cols].mean(axis=1)
#       (axis=1 = across each ROW, the same idea as in NumPy)
#     - np.where(condition, value_if_true, value_if_false), from Topic 14
#     - .map(function) or .apply(function) calls the function for EVERY value
#       of a Series (a def function or a lambda). .map() also accepts a dict.
#     df.sort_values("col") sorts the rows; ascending=False = highest first.
#     With a list of columns, the second column breaks ties.
# ID: df["baru"] = ...  menambah kolom (atau menggantinya kalau sudah ada).
#     - Hitungan pada seluruh kolom, tanpa loop:  df["a"] + df["b"],
#       df[cols].mean(axis=1)  (axis=1 = sepanjang setiap BARIS, sama seperti NumPy)
#     - np.where(kondisi, nilai_jika_true, nilai_jika_false), dari Topik 14
#     - .map(fungsi) atau .apply(fungsi) memanggil fungsi itu untuk SETIAP
#       nilai di Series (fungsi def atau lambda). .map() juga menerima dict.
#     df.sort_values("kolom") mengurutkan baris; ascending=False = terbesar dulu.
#     Dengan list kolom, kolom kedua dipakai kalau nilai kolom pertama sama.
# ---------------------------------------------------------------------------
COURSES = ["algorithms", "discrete_math", "english", "pancasila"]

grades["average"] = grades[COURSES].mean(axis=1).round(2)
grades["status"] = np.where(grades["average"] >= 65, "PASS", "FAIL")


def score_to_grade(score):
    """EN: UNAIR letter grade of a score. / ID: Huruf mutu UNAIR dari sebuah nilai."""
    if score >= 85:
        return "A"
    elif score >= 80:
        return "AB"
    elif score >= 75:
        return "B"
    elif score >= 70:
        return "BC"
    elif score >= 65:
        return "C"
    elif score >= 50:
        return "D"
    return "E"


GRADE_POINTS = {"A": 4.0, "AB": 3.5, "B": 3.0, "BC": 2.5, "C": 2.0, "D": 1.0, "E": 0.0}

grades["grade"] = grades["average"].map(score_to_grade)       # a def function / fungsi def
grades["points"] = grades["grade"].map(GRADE_POINTS)          # a dict: "A" -> 4.0
grades["first_name"] = grades["name"].map(lambda full_name: full_name.split()[0])
grades["algo_bonus"] = grades["algorithms"].apply(lambda score: min(score + 5, 100))

print(grades[["first_name", "average", "status", "grade", "points", "algo_bonus"]].head(4))
#   first_name  average status grade  points  algo_bonus
# 0        Ani    88.75   PASS     A     4.0          93
# 1       Budi    73.75   PASS    BC     2.5          77
# 2      Citra    82.75   PASS    AB     3.5         100
# 3      Dimas    56.75   FAIL     D     1.0          50

ranking = grades.sort_values("average", ascending=False)
print(ranking[["name", "city", "average", "grade"]].head(5).to_string(index=False))
#          name     city  average grade
#  Hana Safitri Surabaya    90.25     A
#    Ani Wijaya Surabaya    88.75     A
#  Kartika Sari   Malang    88.50     A
#        Excell Surabaya    87.25     A
# Citra Lestari Surabaya    82.75    AB
# EN: .to_string(index=False) prints the table without the index labels.
# ID: .to_string(index=False) mencetak tabel tanpa label index.

city_then_average = grades.sort_values(["city", "average"], ascending=[True, False])
print(city_then_average[["city", "name", "average"]].head(5).to_string(index=False))
#   city          name  average
# Gresik     Eka Putri    77.50
# Gresik  Rudi Hartono    59.50
# Malang  Kartika Sari    88.50
# Malang Fajar Nugroho    71.33
# Malang Dimas Pratama    56.75

# EN: Filtered first, then adding a column? Take a .copy() of the filtered
#     rows, so pandas knows it is a separate table (see section 10).
# ID: Menyaring dulu, lalu menambah kolom? Ambil .copy() dari baris hasil
#     saringan, supaya pandas tahu itu tabel terpisah (lihat bagian 10).
passed = grades[grades["status"] == "PASS"].copy()
passed["honors"] = passed["average"] >= 85
print(len(grades), len(passed))                         # 14 11
print(passed.loc[passed["honors"], "name"].tolist())
# ['Ani Wijaya', 'Excell', 'Hana Safitri', 'Kartika Sari']


# ---------------------------------------------------------------------------
# 8. Counting and grouping
# EN: .value_counts() counts how often each value appears (highest first).
#     .groupby("col") splits the table into groups with the same value,
#     calculates something for each group, and puts the results together.
#     It is the pandas version of SQL GROUP BY from Topic 13:
#         SELECT city, AVG(average) FROM grades GROUP BY city
#         grades.groupby("city")["average"].mean()
#     .agg() calculates several things at once. With NAMED aggregation you
#     choose the name of every result column:  new_name=("column", "how")
#     The group values become the index; .reset_index() turns them back into
#     a normal column. .rename(columns={"old": "new"}) renames columns.
# ID: .value_counts() menghitung berapa kali setiap nilai muncul (terbanyak dulu).
#     .groupby("kolom") membagi tabel menjadi kelompok yang nilainya sama,
#     menghitung sesuatu untuk setiap kelompok, lalu menggabungkan hasilnya.
#     Ini versi pandas dari GROUP BY di SQL (Topik 13):
#         SELECT city, AVG(average) FROM grades GROUP BY city
#         grades.groupby("city")["average"].mean()
#     .agg() menghitung beberapa hal sekaligus. Dengan NAMED aggregation kamu
#     menentukan nama setiap kolom hasil:  nama_baru=("kolom", "cara")
#     Nilai kelompok menjadi index; .reset_index() mengubahnya kembali menjadi
#     kolom biasa. .rename(columns={"lama": "baru"}) mengganti nama kolom.
# ---------------------------------------------------------------------------
print(grades["city"].value_counts())
# city
# Surabaya    5
# Sidoarjo    4
# Malang      3
# Gresik      2
# Name: count, dtype: int64

print(grades["status"].value_counts().tolist())         # [11, 3]  (PASS, FAIL)

city_average = grades.groupby("city")["average"].mean().round(2)
print(city_average)
# city
# Gresik      68.50
# Malang      72.19
# Sidoarjo    69.52
# Surabaya    84.87
# Name: average, dtype: float64
print(city_average["Malang"])                           # 72.19

city_stats = grades.groupby("city")["average"].agg(["count", "mean", "max"]).round(2)
print(city_stats)
#           count   mean    max
# city
# Gresik        2  68.50  77.50
# Malang        3  72.19  88.50
# Sidoarjo      4  69.52  73.75
# Surabaya      5  84.87  90.25

city_report = grades.groupby("city").agg(
    students=("name", "count"),
    avg_score=("average", "mean"),
    passed=("status", lambda statuses: (statuses == "PASS").sum()),
).round(2)
print(city_report)
#           students  avg_score  passed
# city
# Gresik           2      68.50       1
# Malang           3      72.19       2
# Sidoarjo         4      69.52       3
# Surabaya         5      84.87       5

city_table = city_report.reset_index()
city_table = city_table.rename(columns={"avg_score": "average"})
print(city_table)
#        city  students  average  passed
# 0    Gresik         2    68.50       1
# 1    Malang         3    72.19       2
# 2  Sidoarjo         4    69.52       3
# 3  Surabaya         5    84.87       5


# ---------------------------------------------------------------------------
# 9. Merging tables and saving a CSV
# EN: Data often lives in several tables. students.csv has extra info per
#     student_id. df.merge(other, on="key", how=...) joins two tables on a
#     shared column, like SQL JOIN in Topic 13:
#       how="inner"  only rows whose key is in BOTH tables   (INNER JOIN)
#       how="left"   every row of the LEFT table; no match -> NaN  (LEFT JOIN)
#     df.to_csv(path, index=False) saves a DataFrame as a CSV file.
#     index=False: don't write the index labels as an extra column.
# ID: Data sering tersimpan di beberapa tabel. students.csv berisi info
#     tambahan per student_id. df.merge(lain, on="key", how=...) menggabung
#     dua tabel lewat kolom yang sama, seperti JOIN di SQL (Topik 13):
#       how="inner"  hanya baris yang key-nya ada di KEDUA tabel  (INNER JOIN)
#       how="left"   semua baris tabel KIRI; tidak cocok -> NaN   (LEFT JOIN)
#     df.to_csv(path, index=False) menyimpan DataFrame sebagai file CSV.
#     index=False: label index tidak ditulis sebagai kolom tambahan.
# ---------------------------------------------------------------------------
students = pd.read_csv(HERE / "students.csv")
print(students.shape)                                   # (15, 3)
print(students.head(3))
#    student_id       program     advisor
# 0         101   Informatics    Dr. Sari
# 1         102  Data Science  Dr. Hendra
# 2         103   Informatics    Dr. Sari

inner = grades.merge(students, on="student_id", how="inner")
left = grades.merge(students, on="student_id", how="left")
print(len(inner), len(left))                            # 13 14
# EN: 110 (Indra) has no row in students.csv: inner drops him, left keeps
#     him with NaN. 115 and 116 have no grades, so they are in neither.
# ID: 110 (Indra) tidak punya baris di students.csv: inner membuangnya, left
#     tetap menyimpannya dengan NaN. 115 dan 116 tidak punya nilai, jadi
#     tidak muncul di keduanya.
print(left[["name", "program", "advisor"]].iloc[7:11])
#              name              program     advisor
# 7   Gita Maharani         Data Science  Dr. Hendra
# 8    Hana Safitri          Informatics    Bu Wulan
# 9    Indra Kusuma                  NaN         NaN
# 10    Joko Susilo  Information Systems  Dr. Hendra
print(left.loc[left["program"].isna(), "name"].tolist())   # ['Indra Kusuma']

print(inner.groupby("program")["average"].mean().round(2))
# program
# Data Science           77.31
# Informatics            84.87
# Information Systems    62.27
# Name: average, dtype: float64

report = left[["student_id", "name", "program", "average", "grade"]].copy()
report["program"] = report["program"].fillna("Unknown")
report = report.sort_values("average", ascending=False)

report_file = HERE / "output_report.csv"
report.to_csv(report_file, index=False)
print(f"Saved {report_file.name}")                      # Saved output_report.csv

saved = pd.read_csv(report_file)
print(saved.shape)                                      # (14, 5)
print(saved.head(3).to_string(index=False))
#  student_id         name      program  average grade
#         109 Hana Safitri  Informatics    90.25     A
#         101   Ani Wijaya  Informatics    88.75     A
#         112 Kartika Sari Data Science    88.50     A


# ---------------------------------------------------------------------------
# 10. Common mistakes, pandas versions
# EN: The lines below are commented out because they are wrong.
# ID: Baris di bawah dijadikan komentar karena salah.
#
# grades["name", "city"]               -> KeyError: two columns need a LIST inside:
#                                         dua kolom butuh LIST di dalamnya: grades[["name", "city"]]
#
# grades["Name"]                       -> KeyError: 'Name' (column names are case-sensitive)
#                                         (nama kolom membedakan huruf besar/kecil)
#
# grades[grades["city"] == "Surabaya" and grades["english"] > 80]
#                                      -> ValueError: The truth value of a Series is ambiguous.
#                                         Use & | ~ instead of and / or / not
#                                         Pakai & | ~ sebagai ganti and / or / not
#
# grades[grades["city"] == "Surabaya" & grades["english"] > 80]
#                                      -> error: & is calculated BEFORE == and >, so put every
#                                         condition in ( ). / & dihitung SEBELUM == dan >,
#                                         jadi taruh setiap kondisi di dalam ( ).
#
# grades.dropna()                      -> does NOTHING to grades: the new table is thrown away.
#                                         Write / tulis: clean = grades.dropna()
#
# grades.dropna(inplace=True)          -> avoid inplace=True: pandas is moving away from it.
#                                         Assign the result instead: grades = grades.dropna()
#                                         Hindari inplace=True; simpan hasilnya ke variabel.
#
# passed = grades[grades["status"] == "PASS"]
# passed["honors"] = True              -> pandas 2: SettingWithCopyWarning (pandas 3: works).
#                                         Add .copy() after filtering and it works everywhere.
#                                         Tambahkan .copy() setelah menyaring, aman di semua versi.
#
# grades[grades["english"] > 80]["bonus"] = 5
#                                      -> "chained assignment": it does NOT change grades
#                                         (pandas 3 warns about it). One step with loc instead:
#                                         TIDAK mengubah grades. Pakai loc dalam satu langkah:
#                                         grades.loc[grades["english"] > 80, "bonus"] = 5
#
# for index, row in grades.iterrows():
#     ...                              -> works, but slow and long. Think in whole columns:
#                                         grades["average"] = grades[COURSES].mean(axis=1)
#                                         Bisa, tapi lambat dan panjang. Pikirkan per kolom.
#
# Python (pandas) vs SQL (Topic 13):
#   SELECT name, city FROM grades           grades[["name", "city"]]
#   WHERE city = 'Surabaya'                 grades[grades["city"] == "Surabaya"]
#   WHERE city IN ('Sidoarjo', 'Gresik')    grades[grades["city"].isin(["Sidoarjo", "Gresik"])]
#   ORDER BY average DESC                   grades.sort_values("average", ascending=False)
#   GROUP BY city (AVG, COUNT)              grades.groupby("city").agg(...)
#   INNER JOIN / LEFT JOIN ON student_id    grades.merge(students, on="student_id", how="inner" / "left")
#
# Python vs Java:
#   Java has no built-in DataFrame. You would use an ArrayList of objects and
#   loops (Java Topic 06 and 09) or an extra library such as Tablesaw.
#   Java tidak punya DataFrame bawaan. Kamu akan memakai ArrayList berisi objek
#   dan loop (Java Topik 06 dan 09) atau library tambahan seperti Tablesaw.
# ---------------------------------------------------------------------------
