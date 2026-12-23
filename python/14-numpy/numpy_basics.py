"""
Topic 14 - NumPy
Topik 14 - NumPy
================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Why NumPy? From list to array        | Kenapa NumPy? Dari list ke array
    2. dtype, astype() and tolist()         | dtype, astype() dan tolist()
    3. 2D arrays: shape, reshape, .T        | Array 2D: shape, reshape, .T
    4. Ready-made arrays and random numbers | Array siap pakai dan angka acak
    5. Indexing and slicing (1D and 2D)     | Indexing dan slicing (1D dan 2D)
    6. Vectorized math and broadcasting     | Operasi vektor dan broadcasting
    7. Comparisons, masks and np.where      | Perbandingan, mask dan np.where
    8. Statistics with axis=, sorting       | Statistik dengan axis=, pengurutan
    9. Dot product and @ (Aljabar Linier)   | Perkalian dot dan @ (Aljabar Linier)
   10. Common mistakes, Python vs Java      | Kesalahan umum, Python vs Java

Run this file:  python numpy_basics.py
EN: NumPy is not part of Python itself. Install it once first (see README.md):
        python -m pip install numpy
ID: NumPy bukan bawaan Python. Instal sekali dulu (lihat README.md):
        python -m pip install numpy
"""

# EN: numpy is an extra package (installed with pip), not part of Python.
#     `import numpy as np` gives it the short name np that everyone uses.
#     If it is not installed, we print a friendly message and stop the
#     program quietly (raise SystemExit) instead of showing a long error.
# ID: numpy adalah paket tambahan (diinstal dengan pip), bukan bawaan Python.
#     `import numpy as np` memberinya nama pendek np yang dipakai semua orang.
#     Kalau belum terinstal, kita cetak pesan yang jelas lalu program berhenti
#     dengan tenang (raise SystemExit), bukan menampilkan error panjang.
try:
    import numpy as np
except ModuleNotFoundError:
    print("NumPy is not installed. Run: python -m pip install numpy")
    print("NumPy belum terinstal. Jalankan: python -m pip install numpy")
    raise SystemExit


# ---------------------------------------------------------------------------
# 1. Why NumPy? From list to array
# EN: A Python list can hold anything, but doing math on it needs a loop:
#     to add 5 to every score you write a for loop or a comprehension.
#     A NumPy ARRAY holds numbers of ONE type and does the math on all of
#     them at once: scores + 5. This is called VECTORIZED code. It is
#     shorter, and much faster on big data, because the loop runs inside
#     NumPy (written in C) instead of in Python.
#     np.array(list) turns a list into an array. print() shows an array
#     with spaces and without commas: [88 92 85 90]
#     AI/ML: a dataset is a 2D array (rows = examples, columns = features),
#     and pandas, scikit-learn and PyTorch are all built on NumPy arrays.
# ID: List Python bisa menampung apa saja, tapi menghitung dengannya butuh
#     loop: untuk menambah 5 ke setiap nilai, kamu menulis for loop atau
#     comprehension. ARRAY NumPy menampung angka dengan SATU tipe dan
#     menghitung semuanya sekaligus: scores + 5. Ini disebut kode VECTORIZED.
#     Lebih pendek, dan jauh lebih cepat untuk data besar, karena loop-nya
#     berjalan di dalam NumPy (ditulis dengan bahasa C), bukan di Python.
#     np.array(list) mengubah list menjadi array. print() menampilkan array
#     dengan spasi dan tanpa koma: [88 92 85 90]
#     AI/ML: dataset adalah array 2D (baris = contoh data, kolom = fitur),
#     dan pandas, scikit-learn, serta PyTorch semuanya dibangun di atas array NumPy.
# ---------------------------------------------------------------------------
score_list = [88, 92, 85, 90]
curved_list = [score + 5 for score in score_list]   # list: needs a loop / list: butuh loop
print(curved_list)                      # [93, 97, 90, 95]

scores = np.array(score_list)           # list -> array
print(scores)                           # [88 92 85 90]
print(scores + 5)                       # [93 97 90 95]   (no loop / tanpa loop)
print(type(scores))                     # <class 'numpy.ndarray'>

print(score_list * 2)                   # [88, 92, 85, 90, 88, 92, 85, 90]  (list: repeated / list: diulang)
print(scores * 2)                       # [176 184 170 180]                 (array: math / array: dikali)


# ---------------------------------------------------------------------------
# 2. dtype, astype() and tolist()
# EN: All items of an array share ONE data type, stored in arr.dtype:
#       int64     whole numbers  (Windows with NumPy 1.x shows int32)
#       float64   decimal numbers
#       bool      True / False
#       <U4       text of up to 4 characters (U = Unicode)
#     If you mix ints and floats, everything becomes float.
#     .astype(type) makes a NEW array with another type. Text from a CSV
#     file ("85") must become numbers before you can calculate with it.
#     astype(int) CUTS the decimals (79.5 -> 79); it does not round.
#     .tolist() turns an array back into a normal Python list with normal
#     Python numbers (for printing, json, or code that expects a list).
# ID: Semua item dalam array memakai SATU tipe data, tersimpan di arr.dtype:
#       int64     bilangan bulat  (Windows dengan NumPy 1.x menampilkan int32)
#       float64   bilangan desimal
#       bool      True / False
#       <U4       teks paling panjang 4 karakter (U = Unicode)
#     Kalau int dan float dicampur, semuanya menjadi float.
#     .astype(tipe) membuat array BARU dengan tipe lain. Teks dari file CSV
#     ("85") harus diubah menjadi angka dulu sebelum bisa dihitung.
#     astype(int) MEMOTONG desimalnya (79.5 -> 79); bukan membulatkan.
#     .tolist() mengubah array kembali menjadi list Python biasa berisi angka
#     Python biasa (untuk dicetak, json, atau kode yang butuh list).
# ---------------------------------------------------------------------------
print(np.array([88, 92]).dtype)         # int64   (Windows + NumPy 1.x: int32)
print(np.array([88, 79.5]).dtype)       # float64
print(np.array([88, 79.5]))             # [88.  79.5]   (88 became 88. / 88 menjadi 88.)
print(np.array([True, False]).dtype)    # bool

text_scores = np.array(["85", "79.5", "90"])    # e.g. read from a CSV file / misal dibaca dari file CSV
print(text_scores.dtype)                # <U4
number_scores = text_scores.astype(float)
print(number_scores)                    # [85.  79.5 90. ]
print(number_scores.sum())              # 254.5
print(number_scores.astype(int))        # [85 79 90]   (79.5 -> 79: cut, not rounded / dipotong, bukan dibulatkan)

back_to_list = number_scores.tolist()
print(back_to_list)                     # [85.0, 79.5, 90.0]
print(type(back_to_list))               # <class 'list'>

# EN: One number taken out of an array is a NumPy number (np.float64,
#     np.int64). print() shows it normally, but NumPy 2 shows it as
#     np.float64(254.5) inside a list or in the Python shell. It is the same
#     number. float() / int() / .tolist() turn it into a plain Python number.
# ID: Satu angka yang diambil dari array adalah angka NumPy (np.float64,
#     np.int64). print() menampilkannya biasa saja, tapi NumPy 2 menampilkannya
#     sebagai np.float64(254.5) di dalam list atau di Python shell. Angkanya
#     sama. float() / int() / .tolist() mengubahnya menjadi angka Python biasa.
total = number_scores.sum()
print(total)                            # 254.5
print([float(total)])                   # [254.5]
# print([total])                        -> NumPy 2: [np.float64(254.5)]   NumPy 1.x: [254.5]


# ---------------------------------------------------------------------------
# 3. 2D arrays: shape, reshape, .T
# EN: A list of lists becomes a 2D array: a TABLE with rows and columns.
#     Below: rows = students, columns = courses. Every row must have the
#     same length.
#       .shape   (rows, columns) as a tuple
#       .ndim    number of dimensions (1D, 2D, ...)
#       .size    total number of items
#       len()    number of rows only
#     .reshape(rows, columns) puts the same items into a new shape; the size
#     must stay the same. -1 means "work this number out for me".
#     .flatten() makes one long 1D array. .T (transpose) swaps rows and columns.
#     AI/ML: shape mistakes are the most common bug in ML code, so print
#     .shape often. An image is an array too: a gray photo is a 2D array of
#     pixel brightness (height x width), a color photo is 3D (height x width x 3).
# ID: List berisi list menjadi array 2D: sebuah TABEL dengan baris dan kolom.
#     Di bawah: baris = mahasiswa, kolom = mata kuliah. Setiap baris harus
#     sama panjang.
#       .shape   (baris, kolom) dalam bentuk tuple
#       .ndim    jumlah dimensi (1D, 2D, ...)
#       .size    jumlah seluruh item
#       len()    jumlah baris saja
#     .reshape(baris, kolom) menyusun item yang sama ke bentuk baru; jumlah
#     itemnya harus tetap. -1 artinya "tolong hitungkan angka ini".
#     .flatten() membuat satu array 1D yang panjang. .T (transpose) menukar
#     baris dan kolom.
#     AI/ML: salah shape adalah bug paling sering di kode ML, jadi sering-sering
#     cetak .shape. Gambar juga array: foto abu-abu adalah array 2D berisi
#     kecerahan piksel (tinggi x lebar), foto berwarna adalah 3D (tinggi x lebar x 3).
# ---------------------------------------------------------------------------
course_names = ["Algorithms", "Discrete Mathematics", "English", "Pancasila"]
student_names = np.array(["Ani", "Budi", "Citra", "Dimas", "Eka"])
score_table = np.array([
    [88, 92, 85, 90],                   # Ani
    [72, 65, 80, 78],                   # Budi
    [95, 58, 90, 88],                   # Citra
    [45, 52, 60, 70],                   # Dimas
    [80, 77, 68, 85],                   # Eka
])
print(score_table.shape)                # (5, 4)   (5 students, 4 courses / 5 mahasiswa, 4 mata kuliah)
print(score_table.ndim)                 # 2
print(score_table.size)                 # 20
print(len(score_table))                 # 5
print(scores.shape, scores.ndim)        # (4,) 1   (1D: a tuple with one number / tuple berisi satu angka)

attendance = np.array([1, 1, 0, 1, 1, 1, 1, 0])    # 8 meetings, 1 = present / 8 pertemuan, 1 = hadir
by_month = attendance.reshape(2, 4)                 # 2 months x 4 meetings / 2 bulan x 4 pertemuan
print(by_month)
# [[1 1 0 1]
#  [1 1 1 0]]
print(attendance.reshape(-1, 4).shape)  # (2, 4)   (-1: NumPy works out the 2 / NumPy menghitung angka 2)
print(by_month.flatten())               # [1 1 0 1 1 1 1 0]

two_students = np.array([[88, 92, 85],
                         [72, 65, 80]])
print(two_students.T)
# [[88 72]
#  [92 65]
#  [85 80]]
print(two_students.shape, two_students.T.shape)     # (2, 3) (3, 2)


# ---------------------------------------------------------------------------
# 4. Ready-made arrays and random numbers
# EN: You don't have to type every item yourself:
#       np.arange(start, stop, step)     like range(), gives an array (stop NOT included)
#       np.linspace(start, stop, count)  `count` evenly spaced numbers (stop IS included)
#       np.zeros(shape) / np.ones(shape) filled with 0. / 1. (floats!)
#       np.full(shape, value)            filled with value
#     shape is one number for 1D, or a tuple (rows, columns) for 2D.
#     dtype=int makes whole numbers instead of floats.
#     Random numbers: first make a GENERATOR with a SEED, then ask it:
#       rng = np.random.default_rng(14)
#       rng.integers(low, high, size=...)   whole numbers, high NOT included
#       rng.random(size)                    decimals from 0 to 1
#     The same seed gives the same "random" numbers on every run and every
#     laptop, so results can be repeated.
#     AI/ML: a seed makes training repeatable, e.g. when a dataset is shuffled.
# ID: Kamu tidak perlu mengetik setiap item sendiri:
#       np.arange(start, stop, step)     seperti range(), hasilnya array (stop TIDAK ikut)
#       np.linspace(start, stop, count)  `count` angka berjarak sama (stop IKUT)
#       np.zeros(shape) / np.ones(shape) berisi 0. / 1. (float!)
#       np.full(shape, value)            berisi value
#     shape berupa satu angka untuk 1D, atau tuple (baris, kolom) untuk 2D.
#     dtype=int membuat bilangan bulat, bukan float.
#     Angka acak: buat GENERATOR dulu dengan sebuah SEED, lalu minta angkanya:
#       rng = np.random.default_rng(14)
#       rng.integers(low, high, size=...)   bilangan bulat, high TIDAK ikut
#       rng.random(size)                    desimal dari 0 sampai 1
#     Seed yang sama menghasilkan angka "acak" yang sama di setiap run dan di
#     setiap laptop, jadi hasilnya bisa diulang.
#     AI/ML: seed membuat proses training bisa diulang, misal saat dataset diacak.
# ---------------------------------------------------------------------------
print(np.arange(1, 9))                  # [1 2 3 4 5 6 7 8]   (meeting numbers / nomor pertemuan)
print(np.arange(0, 100, 25))            # [ 0 25 50 75]
print(np.linspace(0, 100, 5))           # [  0.  25.  50.  75. 100.]
print(np.zeros(3))                      # [0. 0. 0.]
print(np.zeros((2, 3), dtype=int))      # an empty attendance sheet / lembar presensi kosong
# [[0 0 0]
#  [0 0 0]]
print(np.ones(4))                       # [1. 1. 1. 1.]
print(np.full(3, 75))                   # [75 75 75]

rng = np.random.default_rng(14)
print(rng.integers(50, 101, size=5))        # [57 92 83 68 54]   (scores 50-100 / nilai 50-100)
print(rng.integers(50, 101, size=(2, 3)))   # a 2x3 table / tabel 2x3
# [[85 67 93]
#  [67 82 59]]

rng = np.random.default_rng(14)             # the same seed again / seed yang sama lagi
print(rng.integers(50, 101, size=5))        # [57 92 83 68 54]   (same numbers / angkanya sama)
print(np.round(rng.random(3), 2))           # [0.86 0.64 0.55]


# ---------------------------------------------------------------------------
# 5. Indexing and slicing (1D and 2D)
# EN: 1D arrays work like lists: arr[0], arr[-1], arr[1:3], arr[::-1].
#     2D arrays use ONE pair of brackets with a comma: table[row, column]
#       table[2, 0]      row 2, column 0 (one value)
#       table[2]         the whole row 2
#       table[:, 0]      every row, column 0   (":" alone means "all")
#       table[1:3, :2]   rows 1-2, columns 0-1 (a smaller table)
#       table[:, -1]     the last column
#     AI/ML: data[:, :-1] (every column except the last) are the inputs of a
#     model, and data[:, -1] (the last column) is the answer it must learn.
# ID: Array 1D bekerja seperti list: arr[0], arr[-1], arr[1:3], arr[::-1].
#     Array 2D memakai SATU pasang kurung siku dengan koma: table[baris, kolom]
#       table[2, 0]      baris 2, kolom 0 (satu nilai)
#       table[2]         seluruh baris 2
#       table[:, 0]      semua baris, kolom 0   (":" saja artinya "semua")
#       table[1:3, :2]   baris 1-2, kolom 0-1 (tabel yang lebih kecil)
#       table[:, -1]     kolom terakhir
#     AI/ML: data[:, :-1] (semua kolom kecuali yang terakhir) adalah input
#     model, dan data[:, -1] (kolom terakhir) adalah jawaban yang harus ia pelajari.
# ---------------------------------------------------------------------------
prices = np.array([15000, 5000, 120000, 8000, 25000])
print(prices[0], prices[-1])            # 15000 25000
print(prices[1:3])                      # [  5000 120000]
print(prices[::-1])                     # [ 25000   8000 120000   5000  15000]

print(score_table[2, 0])                # 95                 (Citra, Algorithms)
print(score_table[2])                   # [95 58 90 88]      (Citra's row / baris Citra)
print(score_table[:, 0])                # [88 72 95 45 80]   (Algorithms column / kolom Algorithms)
print(score_table[:, -1])               # [90 78 88 70 85]   (Pancasila, the last column / kolom terakhir)
print(score_table[1:3, :2])             # Budi and Citra, first 2 courses / Budi dan Citra, 2 mata kuliah pertama
# [[72 65]
#  [95 58]]
# score_table[2][0]     -> also works, but score_table[2, 0] is the NumPy way
#                          juga bisa, tapi score_table[2, 0] adalah cara NumPy


# ---------------------------------------------------------------------------
# 6. Vectorized math and broadcasting
# EN: + - * / // % ** between an array and a NUMBER work on every item.
#     Between two arrays of the SAME shape they work item by item
#     (first with first, second with second, ...).
#     BROADCASTING: NumPy can also combine a 2D table with a 1D row that has
#     one value per COLUMN. The row is "stretched" down over every row:
#     (5, 4) table + (4,) row -> every student gets the bonus of each course.
#     The shapes must fit: a (5, 4) table + a (3,) row -> ValueError.
#     AI/ML: an image is an array, so making a photo brighter is image + 20,
#     and scaling pixels from 0-255 to 0-1 (done before training) is image / 255.
# ID: + - * / // % ** antara array dan sebuah ANGKA berlaku untuk setiap item.
#     Antara dua array dengan shape yang SAMA, operasinya per item
#     (pertama dengan pertama, kedua dengan kedua, ...).
#     BROADCASTING: NumPy juga bisa menggabungkan tabel 2D dengan baris 1D yang
#     berisi satu nilai per KOLOM. Baris itu "direntangkan" ke setiap baris:
#     tabel (5, 4) + baris (4,) -> setiap mahasiswa mendapat bonus tiap mata kuliah.
#     Shape-nya harus cocok: tabel (5, 4) + baris (3,) -> ValueError.
#     AI/ML: gambar adalah array, jadi mencerahkan foto cukup image + 20, dan
#     mengubah piksel 0-255 menjadi 0-1 (dilakukan sebelum training) cukup image / 255.
# ---------------------------------------------------------------------------
print(prices / 1000)                    # [ 15.   5. 120.   8.  25.]
quantities = np.array([2, 3, 1, 4, 1])
line_totals = prices * quantities       # item by item / per item
print(line_totals)                      # [ 30000  15000 120000  32000  25000]
print(line_totals.sum())                # 222000
print(prices * 0.9)                     # [ 13500.   4500. 108000.   7200.  22500.]   (10% off / diskon 10%)

bonus = np.array([5, 0, 10, 0])         # one bonus per course / satu bonus per mata kuliah
curved_table = score_table + bonus      # (5, 4) + (4,) -> (5, 4)
print(curved_table[:2])                 # first 2 students / 2 mahasiswa pertama
# [[93 92 95 90]
#  [77 65 90 78]]
print(score_table[:2] + 3)              # a number is broadcast to every item / angka di-broadcast ke setiap item
# [[91 95 88 93]
#  [75 68 83 81]]

tiny_image = np.array([[0, 128, 255],
                       [64, 192, 32]])  # a 2x3 gray "photo" / "foto" abu-abu 2x3
print(np.round(tiny_image / 255, 2))
# [[0.   0.5  1.  ]
#  [0.25 0.75 0.13]]


# ---------------------------------------------------------------------------
# 7. Comparisons, masks and np.where
# EN: A comparison on an array gives a BOOLEAN array: True/False per item.
#     Put it inside [ ] as a MASK to keep only the items where it is True:
#         prices[prices < 20000]
#     A mask from one array can filter another array of the same length
#     (e.g. a score column filters the names).
#     True counts as 1 and False as 0, so mask.sum() counts the True items.
#     np.where(condition, value_if_true, value_if_false) builds a NEW array
#     by choosing per item, like `x if c else y` for every item at once.
#     arr[mask] = value also works, but it CHANGES arr itself. np.where leaves
#     the original alone, which is safer inside functions.
# ID: Perbandingan pada array menghasilkan array BOOLEAN: True/False per item.
#     Masukkan ke dalam [ ] sebagai MASK untuk menyisakan item yang True saja:
#         prices[prices < 20000]
#     Mask dari satu array bisa menyaring array lain yang panjangnya sama
#     (misal kolom nilai menyaring daftar nama).
#     True dihitung 1 dan False dihitung 0, jadi mask.sum() menghitung jumlah True.
#     np.where(kondisi, nilai_jika_true, nilai_jika_false) membuat array BARU
#     dengan memilih per item, seperti `x if c else y` untuk semua item sekaligus.
#     arr[mask] = nilai juga bisa, tapi itu MENGUBAH arr itu sendiri. np.where
#     membiarkan array aslinya, jadi lebih aman di dalam fungsi.
# ---------------------------------------------------------------------------
cheap = prices < 20000
print(cheap)                            # [ True  True False  True False]
print(prices[cheap])                    # [15000  5000  8000]
print(prices[prices >= 20000])          # [120000  25000]
print(cheap.sum())                      # 3   (True = 1, False = 0)

algorithms = score_table[:, 0]          # [88 72 95 45 80]
passed = algorithms >= 65
print(student_names[passed])            # ['Ani' 'Budi' 'Citra' 'Eka']
print(np.where(passed, "PASS", "FAIL")) # ['PASS' 'PASS' 'PASS' 'FAIL' 'PASS']

curved = score_table + 8
print(curved[2])                        # [103  66  98  96]   (103 is too high / 103 terlalu tinggi)
capped = np.where(curved > 100, 100, curved)    # above 100 -> 100, others stay / di atas 100 -> 100, lainnya tetap
print(capped[2])                        # [100  66  98  96]
print(curved[2])                        # [103  66  98  96]   (the original is unchanged / aslinya tidak berubah)
curved[curved > 100] = 100              # this one changes curved itself / yang ini mengubah curved itu sendiri
print(curved[2])                        # [100  66  98  96]


# ---------------------------------------------------------------------------
# 8. Statistics with axis=, sorting
# EN: .sum() .mean() .min() .max() .std() work on the whole array.
#     (.std() = standard deviation: how spread out the values are.)
#     With axis= they work in ONE direction of a 2D table:
#       axis=0   DOWN the rows       -> one result per COLUMN (per course)
#       axis=1   ACROSS the columns  -> one result per ROW    (per student)
#     Trick: the axis you choose disappears from the shape:
#       (5, 4) with axis=0 -> (4,)        (5, 4) with axis=1 -> (5,)
#     .argmax() / .argmin() give the POSITION (index) of the biggest /
#     smallest value, not the value. On a tie they give the first position.
#     np.round(arr, 2) rounds every item to 2 decimals.
#     np.sort(arr) gives a sorted copy, small to big. np.argsort(arr) gives the
#     POSITIONS in sorted order: use them as an index to sort ANOTHER array
#     (the names) the same way. [::-1] reverses it: big to small.
# ID: .sum() .mean() .min() .max() .std() bekerja pada seluruh array.
#     (.std() = standar deviasi: seberapa menyebar nilai-nilainya.)
#     Dengan axis= mereka bekerja ke SATU arah pada tabel 2D:
#       axis=0   ke BAWAH melewati baris  -> satu hasil per KOLOM (per mata kuliah)
#       axis=1   ke SAMPING melewati kolom -> satu hasil per BARIS (per mahasiswa)
#     Trik: axis yang dipilih hilang dari shape:
#       (5, 4) dengan axis=0 -> (4,)        (5, 4) dengan axis=1 -> (5,)
#     .argmax() / .argmin() memberikan POSISI (indeks) nilai terbesar /
#     terkecil, bukan nilainya. Kalau ada yang sama, diambil posisi pertama.
#     np.round(arr, 2) membulatkan setiap item menjadi 2 angka desimal.
#     np.sort(arr) memberikan salinan yang terurut, kecil ke besar.
#     np.argsort(arr) memberikan POSISI dalam urutan terurut: pakai sebagai
#     indeks untuk mengurutkan array LAIN (daftar nama) dengan cara yang sama.
#     [::-1] membaliknya: besar ke kecil.
# ---------------------------------------------------------------------------
print(score_table.sum())                        # 1518
print(score_table.max(), score_table.min())     # 95 45
print(score_table.mean())                       # 75.9
print(round(float(score_table.std()), 2))       # 13.87

print(score_table.mean(axis=0))                 # [76.  68.8 76.6 82.2]   (per course / per mata kuliah)
print(score_table.max(axis=0))                  # [95 92 90 90]
student_avg = score_table.mean(axis=1)
print(student_avg)                              # [88.75 73.75 82.75 56.75 77.5 ]   (per student / per mahasiswa)
print(student_avg.shape)                        # (5,)

first_three = score_table[:3].mean(axis=0)      # Ani, Budi, Citra only / hanya Ani, Budi, Citra
print(first_three)                              # [85.         71.66666667 85.         85.33333333]
print(np.round(first_three, 2))                 # [85.   71.67 85.   85.33]

best = student_avg.argmax()
print(best, student_names[best])                # 0 Ani
print(student_names[student_avg.argmin()])      # Dimas
print(score_table.argmax(axis=0))               # [2 0 2 0]   (row of the best student per course / baris mahasiswa terbaik per mata kuliah)

print(np.sort(student_avg))                     # [56.75 73.75 77.5  82.75 88.75]
order = np.argsort(student_avg)
print(order)                                    # [3 1 4 2 0]   (Dimas first, Ani last / Dimas pertama, Ani terakhir)
print(student_names[order[::-1]])               # ['Ani' 'Citra' 'Eka' 'Budi' 'Dimas']   (ranking / peringkat)
print(student_names[order[::-1]][:3].tolist())  # ['Ani', 'Citra', 'Eka']   (top 3 as a list / 3 teratas sebagai list)


# ---------------------------------------------------------------------------
# 9. Dot product and @ (Aljabar Linier)
# EN: The DOT PRODUCT multiplies two vectors item by item and adds it all up:
#         [4.0, 1.0, 4.0, 4.0] . [3, 3, 2, 2] = 4*3 + 1*3 + 4*2 + 4*2 = 31.0
#     In NumPy: a @ b (or np.dot(a, b)). It is the same dot product you learn
#     in the Aljabar Linier (Linear Algebra) course, and it is exactly what a
#     GPA weighted by credits (SKS) needs: sum(points * credits) / sum(credits).
#     table @ vector does the dot product for EVERY ROW at once:
#         (3, 4) @ (4,) -> (3,)   one GPA per student
#     matrix @ matrix follows the Aljabar Linier rule (a, b) @ (b, c) -> (a, c):
#     the two inner numbers must be equal. Note: a * b is item by item, NOT
#     the matrix product.
#     AI/ML: a neural network layer is mostly "inputs @ weights"; training a
#     model means searching for good numbers in those weight matrices.
# ID: PERKALIAN DOT (dot product) mengalikan dua vektor per item lalu
#     menjumlahkan semuanya:
#         [4.0, 1.0, 4.0, 4.0] . [3, 3, 2, 2] = 4*3 + 1*3 + 4*2 + 4*2 = 31.0
#     Di NumPy: a @ b (atau np.dot(a, b)). Ini perkalian dot yang sama dengan
#     yang kamu pelajari di mata kuliah Aljabar Linier, dan persis yang
#     dibutuhkan IPK berbobot SKS: jumlah(bobot * sks) / jumlah(sks).
#     tabel @ vektor menghitung perkalian dot untuk SETIAP BARIS sekaligus:
#         (3, 4) @ (4,) -> (3,)   satu IPK per mahasiswa
#     matriks @ matriks mengikuti aturan Aljabar Linier (a, b) @ (b, c) -> (a, c):
#     dua angka di tengah harus sama. Catatan: a * b itu per item, BUKAN
#     perkalian matriks.
#     AI/ML: satu layer neural network sebagian besar adalah "input @ bobot";
#     melatih model artinya mencari angka yang bagus untuk matriks bobot itu.
# ---------------------------------------------------------------------------
credits = np.array([3, 3, 2, 2])                # SKS per course / SKS per mata kuliah
citra_points = np.array([4.0, 1.0, 4.0, 4.0])   # A, D, A, A
print(citra_points @ credits)                   # 31.0
print(np.dot(citra_points, credits))            # 31.0   (the same / sama saja)
print(citra_points @ credits / credits.sum())   # 3.1    (GPA / IPK)

points_table = np.array([
    [4.0, 4.0, 4.0, 4.0],                       # Ani
    [2.5, 2.0, 3.5, 3.0],                       # Budi
    [4.0, 1.0, 4.0, 4.0],                       # Citra
])
gpa = points_table @ credits / credits.sum()
print(gpa)                                      # [4.   2.65 3.1 ]
print(points_table.shape, credits.shape, gpa.shape)     # (3, 4) (4,) (3,)

matrix_a = np.array([[1, 2],
                     [3, 4]])
matrix_b = np.array([[5, 6],
                     [7, 8]])
print(matrix_a @ matrix_b)                      # matrix product / perkalian matriks
# [[19 22]
#  [43 50]]
print(matrix_a * matrix_b)                      # item by item / per item
# [[ 5 12]
#  [21 32]]


# ---------------------------------------------------------------------------
# 10. Common mistakes, Python vs Java
# EN: The lines below are commented out because they are wrong.
# ID: Baris di bawah dijadikan komentar karena salah.
#
# np.array(88, 92, 85)          -> forgot the [ ]: np.array needs ONE list
#                                  lupa [ ]: np.array butuh SATU list
#                                  TypeError
#
# if scores > 65:               -> ValueError: The truth value of an array with more
#                                  than one element is ambiguous.
#                                  An array has MANY True/False values, so `if` doesn't
#                                  know which one to use. Use a mask or np.where.
#                                  Array punya BANYAK nilai True/False, jadi `if` tidak
#                                  tahu harus memakai yang mana. Pakai mask atau np.where.
#
# (scores >= 65) and (scores < 80)  -> the same ValueError: `and` / `or` / `not` don't
#                                      work on whole arrays (Topic 15 shows & and |)
#                                      ValueError yang sama: `and` / `or` / `not` tidak
#                                      bisa untuk array utuh (Topik 15 membahas & dan |)
#
# np.zeros(2, 3)                -> the shape must be ONE tuple: np.zeros((2, 3))
#                                  shape harus SATU tuple: np.zeros((2, 3))
#
# np.array([1, 2, 3]) + np.array([1, 2])
#                               -> ValueError: operands could not be broadcast together
#                                  with shapes (3,) (2,)   (the shapes don't fit / shape tidak cocok)
#
# scores.astype(int)            -> astype makes a NEW array; keep it:
#                                  astype membuat array BARU; simpan hasilnya:
#                                  scores = scores.astype(int)
#
# row = score_table[0]
# row[0] = 100                  -> this ALSO changes score_table: a slice is a VIEW of the
#                                  same data, not a copy. Use score_table[0].copy() if you
#                                  need a separate array.
#                                  ini JUGA mengubah score_table: slice adalah TAMPILAN dari
#                                  data yang sama, bukan salinan. Pakai score_table[0].copy()
#                                  kalau butuh array terpisah.
#
# def add_bonus(scores):
#     scores += 5               -> += changes the caller's array too!
#     return scores                Write a new one: new_scores = scores + 5
#                                  += ikut mengubah array milik pemanggil!
#                                  Buat yang baru: new_scores = scores + 5
#
# score_table.mean(axis=0)      -> when you wanted one average PER STUDENT: that's axis=1.
#                                  Check the shape of the result: (4,) = per course.
#                                  padahal yang diminta rata-rata PER MAHASISWA: itu axis=1.
#                                  Cek shape hasilnya: (4,) = per mata kuliah.
#
# scores.append(95)             -> AttributeError: arrays have a fixed size (like Java arrays).
#                                  Collect the values in a list first, then np.array(list).
#                                  ukuran array tetap (seperti array Java). Kumpulkan
#                                  nilainya di list dulu, lalu np.array(list).
#
# Python list vs NumPy vs Java:
#   Python list              NumPy array                     Java
#   [88, 92, 85]             np.array([88, 92, 85])          int[] s = {88, 92, 85};
#   mixed types allowed      ONE type (dtype)                ONE type
#   len(lst)                 arr.shape / arr.size            s.length
#   loop to add 5            arr + 5                         for loop
#   list of lists, t[r][c]   2D array, t[r, c], t[:, c]      int[][] t; t[r][c]
#   .append() grows it       fixed size                      fixed size (use ArrayList to grow)
# ---------------------------------------------------------------------------
