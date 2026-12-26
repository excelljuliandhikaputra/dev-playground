"""
Topic 14 - NumPy Exercises (UNSOLVED)
Topik 14 - Latihan NumPy (BELUM DIKERJAKAN)
============================================
EN - How to use:
    1. Install NumPy once:  python -m pip install numpy
    2. Replace every `pass` with your own code.
    3. Run:  python numpy_exercises_unsolved.py
    4. The checker at the bottom calls your functions with several arrays
       (other values AND other shapes) and compares the results with
       np.array_equal / np.allclose. It also checks the shape of the result.
       [TODO] = not started, [FAIL] = wrong answer, [PASS] = correct,
       [RULE] = right answer, but you used a loop or the required tool (np.where...) is missing

ID - Cara pakai:
    1. Instal NumPy sekali:  python -m pip install numpy
    2. Ganti setiap `pass` dengan kodemu sendiri.
    3. Jalankan:  python numpy_exercises_unsolved.py
    4. Checker di bagian bawah memanggil fungsimu dengan beberapa array
       (nilai DAN shape yang berbeda) lalu membandingkan hasilnya dengan
       np.array_equal / np.allclose. Shape hasilnya juga dicek.
       [TODO] = belum dikerjakan, [FAIL] = jawaban salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi kamu memakai loop atau alat yang diwajibkan (np.where...) tidak dipakai

Rules / Aturan:
    - Only use Topic 01-14 material.
      Hanya pakai materi Topik 01-14.
    - NO LOOPS: every answer must be VECTORIZED. A `for` or `while` in a
      function (also inside a list comprehension) gives [RULE].
      Let NumPy do the looping for you.
      TANPA LOOP: setiap jawaban harus VECTORIZED. `for` atau `while` di
      dalam fungsi (termasuk di dalam list comprehension) memberi [RULE].
      Biarkan NumPy yang melakukan perulangannya.
    - Return a NumPy array when the task says "array", and a Python list
      when it says "list". The shape must be right too: (5,) is not (5, 1).
      Kembalikan array NumPy kalau soalnya bilang "array", dan list Python
      kalau bilang "list". Shape-nya juga harus benar: (5,) bukan (5, 1).
    - Don't change the arrays you receive: build a NEW array
      (new_scores = scores + bonus, not scores += bonus).
      Jangan ubah array yang kamu terima: buat array BARU
      (new_scores = scores + bonus, bukan scores += bonus).
    - Don't rename the functions or parameters. Functions RETURN their
      results (no print inside them).
      Jangan ganti nama fungsi atau parameter. Fungsi me-RETURN hasilnya
      (jangan print di dalamnya).
    - NO HARDCODING: always calculate from the parameters.
      JANGAN HARDCODE: selalu hitung dari parameternya.
    - Only edit the function bodies. Do not change the checker.
      Ubah hanya isi fungsi. Jangan ubah bagian checker.

Reading the examples / Cara membaca contoh:
    EN: array([...]) in the examples means a NumPy array. print() shows the
        same array as [...] without commas. NumPy may also add dtype=...
        when it shows an array of text; that's normal.
    ID: array([...]) di contoh artinya array NumPy. print() menampilkan array
        yang sama sebagai [...] tanpa koma. NumPy juga bisa menambahkan
        dtype=... saat menampilkan array berisi teks; itu normal.

Self-check / Cek sendiri:
    The checker uses its own arrays with other values and shapes, so a
    hardcoded answer fails. You can also try your functions on the GIVEN
    data below and print the results at the very bottom of the file, e.g.
        print(course_report(SCORES))
    Checker memakai array miliknya sendiri dengan nilai dan shape lain, jadi
    jawaban hardcode pasti gagal. Kamu juga bisa mencoba fungsimu dengan DATA
    yang disediakan di bawah lalu mencetak hasilnya di paling bawah file,
    misalnya print(course_report(SCORES)).
"""

try:
    import numpy as np
except ModuleNotFoundError:
    print("NumPy is not installed. Run: python -m pip install numpy")
    print("NumPy belum terinstal. Jalankan: python -m pip install numpy")
    raise SystemExit


# ---------------------------------------------------------------------------
# GIVEN DATA / DATA YANG DISEDIAKAN
# EN: The examples in the docstrings use these arrays. Don't change them.
#     The checker also uses other arrays of its own.
# ID: Contoh di docstring memakai array-array ini. Jangan diubah.
#     Checker juga memakai array lain miliknya sendiri.
# ---------------------------------------------------------------------------
NAMES = np.array(["Ani Wijaya", "Budi Santoso", "Citra Lestari", "Dimas Pratama", "Eka Putri"])
COURSES = ["Algorithms", "Discrete Mathematics", "English", "Pancasila"]
CREDITS = np.array([3, 3, 2, 2])                # SKS, same order as COURSES / urutannya sama dengan COURSES

SCORES = np.array([                             # rows = students (NAMES), columns = COURSES
    [88, 92, 85, 90],                           # Ani Wijaya
    [72, 65, 80, 78],                           # Budi Santoso
    [95, 58, 90, 88],                           # Citra Lestari
    [45, 52, 60, 70],                           # Dimas Pratama
    [80, 77, 68, 85],                           # Eka Putri
])

ATTENDANCE = np.array([                         # 1 = present / hadir, 0 = absent / tidak hadir
    [1, 1, 1, 1, 1, 1, 1, 1],                   # Ani Wijaya     8 of 8 = 100.0%
    [1, 0, 1, 1, 0, 1, 1, 1],                   # Budi Santoso   6 of 8 =  75.0%
    [1, 1, 1, 1, 1, 0, 1, 1],                   # Citra Lestari  7 of 8 =  87.5%
    [0, 1, 0, 1, 0, 1, 0, 1],                   # Dimas Pratama  4 of 8 =  50.0%
    [1, 1, 0, 1, 1, 0, 0, 1],                   # Eka Putri      5 of 8 =  62.5%
])

PRICES = np.array([15000, 5000, 120000, 8000])  # Notebook, Pen, Backpack, Highlighter
QUANTITIES = np.array([2, 3, 1, 4])             # how many of each / berapa banyak tiap barang

STUDY = np.array([                              # hours of study per week, attendance %, final score
    [10, 100, 88],                              # jam belajar per minggu, kehadiran %, nilai akhir
    [4, 75, 65],
    [8, 88, 80],
    [2, 50, 45],
])


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def describe(arr):
    """
    Exercise 1 / Soal 1: Shape, ndim and size.
    EN: Return THREE values as a tuple: (shape, ndim, size) of the array.
        It must work for 1D, 2D and even 3D arrays.
    ID: Kembalikan TIGA nilai sebagai tuple: (shape, ndim, size) dari array-nya.
        Harus bisa untuk array 1D, 2D, bahkan 3D.
    Examples / Contoh:
        describe(SCORES)                -> ((5, 4), 2, 20)
        describe(PRICES)                -> ((4,), 1, 4)
        describe(np.zeros((2, 3, 4)))   -> ((2, 3, 4), 3, 24)
    """
    pass


def to_table(text, columns):
    """
    Exercise 2 / Soal 2: From one line of text to a table of numbers.
    EN: An old campus system exported all scores in ONE line of text,
        separated by commas, `columns` scores per student:
            "88,92,85,90,72,65,80,78"
        Return a 2D FLOAT array with `columns` columns (one row per student).
        Steps: split the text (Topic 07) -> np.array(...) -> .astype(float)
               -> .reshape(...)   (tip: -1 lets NumPy work out the rows)
        The number of values is always a multiple of `columns`.
    ID: Sistem kampus lama mengekspor semua nilai dalam SATU baris teks,
        dipisahkan koma, `columns` nilai per mahasiswa:
            "88,92,85,90,72,65,80,78"
        Kembalikan array 2D bertipe FLOAT dengan `columns` kolom (satu baris
        per mahasiswa).
        Langkah: split teksnya (Topik 07) -> np.array(...) -> .astype(float)
                 -> .reshape(...)   (tips: -1 membuat NumPy menghitung jumlah barisnya)
        Jumlah nilainya selalu kelipatan `columns`.
    Examples / Contoh:
        to_table("88,92,85,90,72,65,80,78", 4)
            -> array([[88., 92., 85., 90.],
                      [72., 65., 80., 78.]])
        to_table("88,92,85,90,72,65,80,78", 2).shape   -> (4, 2)
        to_table("79.5,81,64.5", 1)
            -> array([[79.5],
                      [81. ],
                      [64.5]])
    """
    pass


def random_scores(students, courses, seed):
    """
    Exercise 3 / Soal 3: Random scores you can repeat.
    EN: Make a generator with np.random.default_rng(seed). Then call its
        integers() method ONCE to make a table of random WHOLE-number scores
        from 50 to 100 (100 included!) with `students` rows and `courses`
        columns (size=...). Remember: the high value of integers() is NOT
        included. The same seed must always give the same table.
    ID: Buat generator dengan np.random.default_rng(seed). Lalu panggil method
        integers() miliknya SEKALI untuk membuat tabel nilai acak berupa
        BILANGAN BULAT dari 50 sampai 100 (100 ikut!) dengan `students` baris
        dan `courses` kolom (size=...). Ingat: nilai high pada integers()
        TIDAK ikut. Seed yang sama harus selalu menghasilkan tabel yang sama.
    Examples / Contoh:
        random_scores(3, 4, 14)
            -> array([[57, 92, 83, 68],
                      [54, 85, 67, 93],
                      [67, 82, 59, 77]])
        random_scores(5, 2, 7).shape   -> (5, 2)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def split_features_label(data):
    """
    Exercise 4 / Soal 4: Inputs and answer (features and label).
    EN: In machine learning a table often has the INPUTS in every column
        except the last one, and the ANSWER the model must learn in the LAST
        column. Return TWO arrays as a tuple: (features, label)
            features = every row, every column except the last   (2D)
            label    = every row, only the last column           (1D)
        Use 2D slicing with a negative index.
    ID: Di machine learning, tabel sering berisi INPUT di semua kolom kecuali
        yang terakhir, dan JAWABAN yang harus dipelajari model di kolom
        TERAKHIR. Kembalikan DUA array sebagai tuple: (features, label)
            features = semua baris, semua kolom kecuali yang terakhir   (2D)
            label    = semua baris, hanya kolom terakhir                (1D)
        Pakai slicing 2D dengan indeks negatif.
    Examples / Contoh:
        STUDY has the columns: hours of study, attendance %, final score
        features, label = split_features_label(STUDY)
        features  -> array([[ 10, 100],
                            [  4,  75],
                            [  8,  88],
                            [  2,  50]])
        label     -> array([88, 65, 80, 45])          shape (4,), not (4, 1)
    """
    pass


def discounted_totals(prices, quantities, percent):
    """
    Exercise 5 / Soal 5: Shopping cart with a discount.
    EN: prices[i] is the price of item i, quantities[i] is how many you buy.
        Return an array with the total of every item AFTER a discount of
        `percent` percent:
            price * quantity * (100 - percent) / 100
        Calculate all items at once (vectorized, no loop).
    ID: prices[i] adalah harga barang i, quantities[i] adalah jumlah yang
        dibeli. Kembalikan array berisi total setiap barang SETELAH diskon
        `percent` persen:
            harga * jumlah * (100 - percent) / 100
        Hitung semua barang sekaligus (vectorized, tanpa loop).
    Examples / Contoh:
        discounted_totals(PRICES, QUANTITIES, 10)
            -> array([ 27000.,  13500., 108000.,  28800.])
        discounted_totals(PRICES, QUANTITIES, 0)
            -> array([ 30000.,  15000., 120000.,  32000.])
    """
    pass


def curve_scores(scores, bonus):
    """
    Exercise 6 / Soal 6: Bonus points, but never above 100.
    EN: scores is a table (rows = students, columns = courses).
        bonus is EITHER one number for every score OR a 1D array with one
        bonus per course (broadcasting handles both the same way).
        Add the bonus, then every score above 100 becomes 100 (np.where).
        Return the NEW table. Don't change `scores` itself.
    ID: scores adalah tabel (baris = mahasiswa, kolom = mata kuliah).
        bonus BISA berupa satu angka untuk semua nilai ATAU array 1D berisi
        satu bonus per mata kuliah (broadcasting menangani keduanya dengan
        cara yang sama). Tambahkan bonusnya, lalu setiap nilai di atas 100
        menjadi 100 (np.where). Kembalikan tabel BARU. Jangan ubah `scores`.
    Examples / Contoh:
        curve_scores(SCORES, 10)
            -> array([[ 98, 100,  95, 100],
                      [ 82,  75,  90,  88],
                      [100,  68, 100,  98],
                      [ 55,  62,  70,  80],
                      [ 90,  87,  78,  95]])
        curve_scores(SCORES, np.array([5, 0, 10, 0]))[2]
            -> array([100,  58, 100,  88])
    """
    pass


def course_report(scores):
    """
    Exercise 7 / Soal 7: A report per course (axis=0).
    EN: scores is a table (rows = students, columns = courses).
        Return THREE arrays as a tuple, each with one value PER COURSE:
            averages  - the average of every course, rounded to 2 decimals (np.round)
            best      - the highest score of every course
            best_row  - the ROW number of the student with that highest
                        score (argmax; on a tie the first row)
        Use axis= in every calculation.
    ID: scores adalah tabel (baris = mahasiswa, kolom = mata kuliah).
        Kembalikan TIGA array sebagai tuple, masing-masing berisi satu nilai
        PER MATA KULIAH:
            averages  - rata-rata setiap mata kuliah, dibulatkan 2 desimal (np.round)
            best      - nilai tertinggi setiap mata kuliah
            best_row  - nomor BARIS mahasiswa dengan nilai tertinggi itu
                        (argmax; kalau sama, baris yang pertama)
        Pakai axis= di setiap perhitungan.
    Examples / Contoh:
        course_report(SCORES)
            -> (array([76. , 68.8, 76.6, 82.2]), array([95, 92, 90, 90]), array([2, 0, 2, 0]))
    """
    pass


def exam_eligible(names, attendance, minimum=75):
    """
    Exercise 8 / Soal 8: Who may take the final exam?
    EN: attendance is a table of 1 (present) and 0 (absent): rows = students,
        columns = meetings. names[i] belongs to row i.
        A student may take the final exam when their attendance percentage
        is AT LEAST `minimum`:
            percentage = number of 1s / number of meetings * 100   (tip: mean)
        Return a NumPy array with the names of those students, in the same
        order as `names` (use a boolean mask). If nobody may take it, the
        array is simply empty.
    ID: attendance adalah tabel berisi 1 (hadir) dan 0 (tidak hadir):
        baris = mahasiswa, kolom = pertemuan. names[i] milik baris i.
        Mahasiswa boleh ikut ujian akhir kalau persentase kehadirannya
        MINIMAL `minimum`:
            persentase = jumlah angka 1 / jumlah pertemuan * 100   (tips: mean)
        Kembalikan array NumPy berisi nama mahasiswa tersebut, urut seperti
        `names` (pakai boolean mask). Kalau tidak ada yang boleh, array-nya
        kosong saja.
    Examples / Contoh:
        exam_eligible(NAMES, ATTENDANCE)
            -> array(['Ani Wijaya', 'Budi Santoso', 'Citra Lestari'])
        exam_eligible(NAMES, ATTENDANCE, 80)
            -> array(['Ani Wijaya', 'Citra Lestari'])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def class_gpa(scores, credits):
    """
    Exercise 9 / Soal 9 (Challenge): The GPA of the whole class with @.
    EN: scores is a table (rows = students, columns = courses), credits has
        the SKS of every course. Return a 1D array with the GPA (IPK) of
        every student, rounded to 2 decimals.
        Step 1: turn every score into UNAIR grade points WITHOUT a loop:
                    >= 85 -> 4.0    >= 80 -> 3.5    >= 75 -> 3.0    >= 70 -> 2.5
                    >= 65 -> 2.0    >= 50 -> 1.0    below 50 -> 0.0
                Tip: start with points = np.zeros(scores.shape), then update
                it with np.where once per grade, from 1.0 (>= 50) up to 4.0 (>= 85).
        Step 2: GPA = (points @ credits) / total credits   <- dot product (Aljabar Linier)
        Step 3: np.round(..., 2)
        Don't change `scores` itself.
    ID: scores adalah tabel (baris = mahasiswa, kolom = mata kuliah), credits
        berisi SKS setiap mata kuliah. Kembalikan array 1D berisi IPK setiap
        mahasiswa, dibulatkan 2 desimal.
        Langkah 1: ubah setiap nilai menjadi bobot nilai UNAIR TANPA loop
                   (skala di atas).
                   Tips: mulai dengan points = np.zeros(scores.shape), lalu
                   perbarui dengan np.where sekali per grade, dari 1.0 (>= 50)
                   naik sampai 4.0 (>= 85).
        Langkah 2: IPK = (points @ credits) / total SKS   <- perkalian dot (Aljabar Linier)
        Langkah 3: np.round(..., 2)
        Jangan ubah `scores`.
    Examples / Contoh:
        class_gpa(SCORES, CREDITS)
            -> array([4.  , 2.65, 3.1 , 1.  , 3.15])
        Citra: A, D, A, A -> (4.0*3 + 1.0*3 + 4.0*2 + 4.0*2) / 10 = 3.1
    """
    pass


def top_students(names, scores, n):
    """
    Exercise 10 / Soal 10 (Challenge): The top n students.
    EN: Return a Python LIST with the names of the n students with the
        highest AVERAGE score (over all their courses), best first.
        Steps: average per student (axis=1) -> np.argsort -> reverse with
        [::-1] -> keep the first n positions -> use them as an index on
        `names` -> .tolist()
        n is between 1 and the number of students. In the tests no two
        students have the same average.
    ID: Kembalikan LIST Python berisi nama n mahasiswa dengan nilai RATA-RATA
        tertinggi (dari semua mata kuliahnya), yang terbaik lebih dulu.
        Langkah: rata-rata per mahasiswa (axis=1) -> np.argsort -> balik
        dengan [::-1] -> ambil n posisi pertama -> pakai sebagai indeks untuk
        `names` -> .tolist()
        n bernilai 1 sampai jumlah mahasiswa. Di pengujian tidak ada dua
        mahasiswa dengan rata-rata yang sama.
    Examples / Contoh:
        top_students(NAMES, SCORES, 3)   -> ['Ani Wijaya', 'Citra Lestari', 'Eka Putri']
        top_students(NAMES, SCORES, 1)   -> ['Ani Wijaya']
    """
    pass


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
# ---------------------------------------------------------------------------
import ctypes
import faulthandler
import inspect
import io
import os
import sys
import threading
import tokenize
import traceback
import warnings


def _line(error):
    """The line of your own code that crashed, or nothing if it crashed somewhere else."""
    steps = traceback.extract_tb(error.__traceback__)
    mine = [step for step in steps if step.filename == _line.__code__.co_filename and step.lineno < _line.__code__.co_firstlineno]
    return f"\n         line {mine[-1].lineno}: {mine[-1].line}" if mine else ""


class _Endless(BaseException):
    """Stops an answer that runs for too long."""


_SECONDS = [15]
_TOO_LONG = "it took too long and was stopped. Does a loop never end, or is there a shorter way? / terlalu lama, jadi dihentikan. Apakah loop-nya tidak pernah selesai, atau ada cara yang lebih singkat?"


def _last_help(seconds):
    """A single line like 9 ** 9 ** 9 or list(permutations(range(20))) blocks all of Python. Then only this
    ends the program, and prints the line."""
    try:
        faulthandler.dump_traceback_later(seconds, exit=True)
    except (AttributeError, OSError, RuntimeError, ValueError):      # some editors have no real sys.stderr
        pass


def _watch(title):
    """Stop the answer if it runs for too long. The returned event must be set as soon as the answer is finished."""
    thread, finished, seconds = threading.get_ident(), threading.Event(), _SECONDS[0]

    def wait():
        if finished.wait(seconds):
            return
        if {"pdb", "debugpy"} & set(sys.modules):      # in a debugger you may take your time
            faulthandler.cancel_dump_traceback_later()
            return
        _last_help(4)
        _SECONDS[0] = max(0.2, seconds / 10)      # the next exercises may use the same endless function
        ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(thread), ctypes.py_object(_Endless))
        if not finished.wait(3):
            print(f"[FAIL] {title}")
            print("         it can't be stopped. Is there an input() in it, or a loop with a bare `except:`? / tidak bisa dihentikan. Apakah ada input(), atau loop dengan `except:` kosong?", flush=True)
            os._exit(1)

    _last_help(seconds + 1)
    threading.Thread(target=wait, daemon=True).start()
    return finished


def _body(func):
    """The code of a function after its docstring."""
    try:
        return inspect.getsource(func).split('"""')[-1]
    except (OSError, TypeError):
        return ""


def _is_todo(func):
    return _body(func).strip() == "pass"


def _has_loop(func):
    """True if the code uses `for` or `while` (comments and strings don't count)."""
    try:
        source = inspect.getsource(func)
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.NAME and token.string in ("for", "while"):
                return True
    except (OSError, TypeError, SyntaxError, tokenize.TokenError):
        return False
    return False


def _plain(value):
    """A NumPy number becomes a plain Python number: np.int64(3) -> 3."""
    if isinstance(value, np.generic):
        return value.item()
    return value


def _dtype_of(value):
    if not isinstance(value, np.ndarray):
        return type(value).__name__
    kind = value.dtype.kind
    if kind in "iu":
        return "int"
    if kind == "f":
        return "float"
    if kind == "b":
        return "bool"
    if kind in "US":
        return "text"
    return str(value.dtype)


def _same_array(expected, got):
    if not isinstance(got, np.ndarray):
        return False
    if got.shape != expected.shape:
        return False
    wanted = _dtype_of(expected)
    found = _dtype_of(got)
    if wanted == "float":
        if found != "float" and found != "int":
            return False
        return bool(np.allclose(expected, got, rtol=0, atol=0.001))
    if wanted != found:
        return False
    return bool(np.array_equal(expected, got))


def _same(expected, got):
    """Compares numbers, text, tuples, lists and NumPy arrays without crashing."""
    try:
        if isinstance(expected, np.ndarray):
            return _same_array(expected, got)
        if isinstance(got, np.ndarray):
            return False
        if type(expected) == tuple or type(expected) == list:
            if type(got) != type(expected) or len(got) != len(expected):
                return False
            for index in range(len(expected)):
                if not _same(expected[index], got[index]):
                    return False
            return True
        got = _plain(got)
        if type(expected) == float or type(got) == float:
            if type(got) != int and type(got) != float:
                return False
            if type(expected) != int and type(expected) != float:
                return False
            return abs(expected - got) < 0.001
        if type(expected) == int and type(got) != int:
            return False
        return bool(expected == got)
    except Exception:
        return False


def _show(value):
    """Readable text for the expected/got lines (arrays are shown with .tolist())."""
    try:
        if isinstance(value, np.ndarray):
            if _dtype_of(value) == "float":
                return f"array({np.round(value, 4).tolist()})"
            return f"array({value.tolist()})"
        if isinstance(value, np.generic):
            return repr(value.item())
        if type(value) == tuple:
            parts = []
            for item in value:
                parts.append(_show(item))
            if len(parts) == 1:
                return "(" + parts[0] + ",)"
            return "(" + ", ".join(parts) + ")"
        return repr(value)
    except Exception:
        return "(this value cannot be shown)"


def _note(expected, got):
    """A short hint about WHY two values are different (type, shape, dtype)."""
    try:
        if got is None:
            return "your function returned None (did you forget `return`? / lupa `return`?)"
        if isinstance(expected, np.ndarray):
            if not isinstance(got, np.ndarray):
                return f"expected a NumPy array, got `{type(got).__name__}`"
            if got.shape != expected.shape:
                return f"shape: expected {expected.shape}, got {got.shape}"
            wanted = _dtype_of(expected)
            found = _dtype_of(got)
            if wanted != found and not (wanted == "float" and found == "int"):
                return f"dtype: expected {wanted} values, got {found} values"
            return ""
        if isinstance(got, np.ndarray):
            return f"expected `{type(expected).__name__}`, got a NumPy array"
        if type(expected) == tuple or type(expected) == list:
            if type(got) != type(expected):
                return f"expected `{type(expected).__name__}`, got `{type(got).__name__}`"
            if len(got) != len(expected):
                return f"length: expected {len(expected)}, got {len(got)}"
            for index in range(len(expected)):
                if not _same(expected[index], got[index]):
                    inner = _note(expected[index], got[index])
                    if inner == "":
                        return f"value [{index}] is different"
                    return f"value [{index}] is different; {inner}"
        return ""
    except Exception:
        return ""


class _Tester:
    """Compares values right away and remembers the FIRST mismatch."""

    def __init__(self):
        self.problem = None

    def expect(self, label, expected, got):
        if self.problem is None and not _same(expected, got):
            self.problem = (label, _show(expected), _show(got), _note(expected, got))

    def unchanged(self, name, before, after):
        self.expect(f"`{name}` must not change (build a NEW array)", before, after)


def _run(number, title, func, test, rules=()):
    if _is_todo(func):
        print(f"[TODO] Exercise {number:>2}: {title}")
        return 0
    tester, finished = _Tester(), _watch(f"Exercise {number:>2}: {title}")
    crash = None
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            with np.errstate(all="ignore"):
                test(tester)
    except _Endless as error:
        crash = _TOO_LONG + _line(error)
    except Exception as error:
        crash = f"{type(error).__name__}: {error}{_line(error)}"
    finally:
        finished.set()
        faulthandler.cancel_dump_traceback_later()
    if tester.problem is not None:
        label, expected, got, note = tester.problem
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         check:    {label}")
        print(f"         expected: {expected}")
        print(f"         got:      {got}")
        if str(got) == "None" and str(expected) != "None":
            print("         Did you forget `return`? / Lupa `return`?")
        if note != "":
            print(f"         note:     {note}")
        return 0
    if crash is not None:
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         crashed:  {crash}")
        if "truth value" in crash:
            print("         hint:     `if` / `and` / `or` can't handle a whole array; use a mask or np.where")
        return 0
    if _has_loop(func):
        print(f"[RULE] Exercise {number:>2}: {title} - correct, but {func.__name__} "
              f"must not use a `for` or `while` loop (let NumPy do it)")
        return 0
    code = _body(func)
    for rule in rules:
        options = rule if type(rule) == tuple else (rule,)
        found = False
        for option in options:
            if option in code:
                found = True
        if not found:
            wanted = " or ".join(f"`{option}`" for option in options)
            print(f"[RULE] Exercise {number:>2}: {title} - correct, but {func.__name__} must use {wanted}")
            return 0
    print(f"[PASS] Exercise {number:>2}: {title}")
    return 1


# EN: The checker's own copies of the data (fresh arrays for every test).
# ID: Salinan data milik checker (array baru untuk setiap pengujian).
_NAMES = ["Ani Wijaya", "Budi Santoso", "Citra Lestari", "Dimas Pratama", "Eka Putri"]
_SCORES = [[88, 92, 85, 90], [72, 65, 80, 78], [95, 58, 90, 88], [45, 52, 60, 70], [80, 77, 68, 85]]
_ATTENDANCE = [[1, 1, 1, 1, 1, 1, 1, 1], [1, 0, 1, 1, 0, 1, 1, 1], [1, 1, 1, 1, 1, 0, 1, 1],
               [0, 1, 0, 1, 0, 1, 0, 1], [1, 1, 0, 1, 1, 0, 0, 1]]
_STUDY = [[10, 100, 88], [4, 75, 65], [8, 88, 80], [2, 50, 45]]


def _test_describe(t):
    t.expect("describe(SCORES)", ((5, 4), 2, 20), describe(np.array(_SCORES)))
    t.expect("describe(np.array([15000, 5000, 120000, 8000]))", ((4,), 1, 4),
             describe(np.array([15000, 5000, 120000, 8000])))
    t.expect("describe(np.zeros((2, 6)))", ((2, 6), 2, 12), describe(np.zeros((2, 6))))
    t.expect("describe(np.arange(24).reshape(2, 3, 4))", ((2, 3, 4), 3, 24),
             describe(np.arange(24).reshape(2, 3, 4)))
    t.expect("describe(np.array([[7]]))", ((1, 1), 2, 1), describe(np.array([[7]])))
    t.expect("describe(np.array([79.5]))", ((1,), 1, 1), describe(np.array([79.5])))


def _test_to_table(t):
    line = "88,92,85,90,72,65,80,78"
    result = to_table(line, 4)
    t.expect(f'to_table("{line}", 4)',
             np.array([[88.0, 92.0, 85.0, 90.0], [72.0, 65.0, 80.0, 78.0]]), result)
    t.expect(f'to_table("{line}", 4) must be a FLOAT array', "float", _dtype_of(result))
    t.expect(f'to_table("{line}", 2)',
             np.array([[88.0, 92.0], [85.0, 90.0], [72.0, 65.0], [80.0, 78.0]]), to_table(line, 2))
    t.expect(f'to_table("{line}", 8)',
             np.array([[88.0, 92.0, 85.0, 90.0, 72.0, 65.0, 80.0, 78.0]]), to_table(line, 8))
    t.expect('to_table("79.5,81,64.5", 1)', np.array([[79.5], [81.0], [64.5]]),
             to_table("79.5,81,64.5", 1))
    t.expect('to_table("100,0,55,45,70,30", 3)', np.array([[100.0, 0.0, 55.0], [45.0, 70.0, 30.0]]),
             to_table("100,0,55,45,70,30", 3))


def _test_random_scores(t):
    for students, courses, seed in [(3, 4, 14), (5, 2, 7), (1, 6, 2026), (4, 4, 1)]:
        expected = np.random.default_rng(seed).integers(50, 101, size=(students, courses))
        t.expect(f"random_scores({students}, {courses}, {seed})", expected,
                 random_scores(students, courses, seed))
    t.expect("random_scores(3, 4, 14) twice gives the same table", random_scores(3, 4, 14),
             random_scores(3, 4, 14))
    big = random_scores(60, 10, 5)
    t.expect("random_scores(60, 10, 5).shape", (60, 10), big.shape)
    t.expect("lowest score of random_scores(60, 10, 5) is at least 50", True, bool(big.min() >= 50))
    t.expect("highest score of random_scores(60, 10, 5) is 100 (100 included)", 100, int(big.max()))


def _test_split(t):
    study = np.array(_STUDY)
    t.expect("split_features_label(STUDY)",
             (np.array([[10, 100], [4, 75], [8, 88], [2, 50]]), np.array([88, 65, 80, 45])),
             split_features_label(study))
    t.unchanged("data", np.array(_STUDY), study)
    t.expect("split_features_label(SCORES)",
             (np.array([[88, 92, 85], [72, 65, 80], [95, 58, 90], [45, 52, 60], [80, 77, 68]]),
              np.array([90, 78, 88, 70, 85])),
             split_features_label(np.array(_SCORES)))
    t.expect("split_features_label(np.array([[1, 2], [3, 4]]))",
             (np.array([[1], [3]]), np.array([2, 4])),
             split_features_label(np.array([[1, 2], [3, 4]])))
    t.expect("split_features_label(np.array([[0.5, 1.5, 2.5, 3.5, 1.0]]))",
             (np.array([[0.5, 1.5, 2.5, 3.5]]), np.array([1.0])),
             split_features_label(np.array([[0.5, 1.5, 2.5, 3.5, 1.0]])))


def _test_discounted(t):
    prices = np.array([15000, 5000, 120000, 8000])
    quantities = np.array([2, 3, 1, 4])
    t.expect("discounted_totals(PRICES, QUANTITIES, 10)",
             np.array([27000.0, 13500.0, 108000.0, 28800.0]), discounted_totals(prices, quantities, 10))
    t.unchanged("prices", np.array([15000, 5000, 120000, 8000]), prices)
    t.unchanged("quantities", np.array([2, 3, 1, 4]), quantities)
    t.expect("discounted_totals(PRICES, QUANTITIES, 0)",
             np.array([30000.0, 15000.0, 120000.0, 32000.0]), discounted_totals(prices, quantities, 0))
    t.expect("discounted_totals(np.array([10000, 2500]), np.array([1, 4]), 50)",
             np.array([5000.0, 5000.0]), discounted_totals(np.array([10000, 2500]), np.array([1, 4]), 50))
    t.expect("discounted_totals(np.array([999]), np.array([1]), 10)",
             np.array([899.1]), discounted_totals(np.array([999]), np.array([1]), 10))
    t.expect("discounted_totals(np.array([20000, 15000, 3000]), np.array([1, 2, 10]), 15)",
             np.array([17000.0, 25500.0, 25500.0]),
             discounted_totals(np.array([20000, 15000, 3000]), np.array([1, 2, 10]), 15))


def _test_curve(t):
    scores = np.array(_SCORES)
    t.expect("curve_scores(SCORES, 10)",
             np.array([[98, 100, 95, 100], [82, 75, 90, 88], [100, 68, 100, 98],
                       [55, 62, 70, 80], [90, 87, 78, 95]]),
             curve_scores(scores, 10))
    t.unchanged("scores", np.array(_SCORES), scores)
    t.expect("curve_scores(SCORES, np.array([5, 0, 10, 0]))",
             np.array([[93, 92, 95, 90], [77, 65, 90, 78], [100, 58, 100, 88],
                       [50, 52, 70, 70], [85, 77, 78, 85]]),
             curve_scores(scores, np.array([5, 0, 10, 0])))
    t.unchanged("scores", np.array(_SCORES), scores)
    small = np.array([[95, 60, 99], [40, 88, 70]])
    t.expect("curve_scores(np.array([[95, 60, 99], [40, 88, 70]]), np.array([3, 0, 5]))",
             np.array([[98, 60, 100], [43, 88, 75]]), curve_scores(small, np.array([3, 0, 5])))
    t.unchanged("scores", np.array([[95, 60, 99], [40, 88, 70]]), small)
    t.expect("curve_scores(np.array([[98, 60]]), 2.5)", np.array([[100.0, 62.5]]),
             curve_scores(np.array([[98, 60]]), 2.5))
    t.expect("curve_scores(np.array([[50, 70, 90, 100]]), 0)", np.array([[50, 70, 90, 100]]),
             curve_scores(np.array([[50, 70, 90, 100]]), 0))


def _test_course_report(t):
    t.expect("course_report(SCORES)",
             (np.array([76.0, 68.8, 76.6, 82.2]), np.array([95, 92, 90, 90]), np.array([2, 0, 2, 0])),
             course_report(np.array(_SCORES)))
    t.expect("course_report(np.array([[70, 81, 90], [65, 80, 90], [91, 79, 59]]))",
             (np.array([75.33, 80.0, 79.67]), np.array([91, 81, 90]), np.array([2, 0, 0])),
             course_report(np.array([[70, 81, 90], [65, 80, 90], [91, 79, 59]])))
    t.expect("course_report(np.array([[60, 75, 88, 90, 51], [62, 74, 88, 95, 50]]))",
             (np.array([61.0, 74.5, 88.0, 92.5, 50.5]), np.array([62, 75, 88, 95, 51]),
              np.array([1, 0, 0, 1, 0])),
             course_report(np.array([[60, 75, 88, 90, 51], [62, 74, 88, 95, 50]])))
    t.expect("course_report(np.array([[80], [85], [79], [85]]))",
             (np.array([82.25]), np.array([85]), np.array([1])),
             course_report(np.array([[80], [85], [79], [85]])))


def _test_exam_eligible(t):
    names = np.array(_NAMES)
    attendance = np.array(_ATTENDANCE)
    t.expect("exam_eligible(NAMES, ATTENDANCE)",
             np.array(["Ani Wijaya", "Budi Santoso", "Citra Lestari"]), exam_eligible(names, attendance))
    t.expect("exam_eligible(NAMES, ATTENDANCE, 80)",
             np.array(["Ani Wijaya", "Citra Lestari"]), exam_eligible(names, attendance, 80))
    t.expect("exam_eligible(NAMES, ATTENDANCE, 60)",
             np.array(["Ani Wijaya", "Budi Santoso", "Citra Lestari", "Eka Putri"]),
             exam_eligible(names, attendance, 60))
    t.unchanged("attendance", np.array(_ATTENDANCE), attendance)
    small_names = np.array(["Fajar", "Gita", "Hana"])
    small = np.array([[1, 1, 0], [1, 1, 1], [0, 0, 1]])
    label = 'exam_eligible(np.array(["Fajar", "Gita", "Hana"]), np.array([[1, 1, 0], [1, 1, 1], [0, 0, 1]])'
    t.expect(label + ")", np.array(["Gita"]), exam_eligible(small_names, small))
    t.expect(label + ", 66)", np.array(["Fajar", "Gita"]), exam_eligible(small_names, small, 66))
    t.expect(label + ", 101)  (nobody: an empty array)", np.array([], dtype=str),
             exam_eligible(small_names, small, 101))


def _test_class_gpa(t):
    scores = np.array(_SCORES)
    t.expect("class_gpa(SCORES, CREDITS)", np.array([4.0, 2.65, 3.1, 1.0, 3.15]),
             class_gpa(scores, np.array([3, 3, 2, 2])))
    t.unchanged("scores", np.array(_SCORES), scores)
    border = np.array([[85, 84.5, 49.9], [70, 65, 50], [100, 79.99, 74]])
    t.expect("class_gpa(np.array([[85, 84.5, 49.9], [70, 65, 50], [100, 79.99, 74]]), np.array([2, 3, 1]))",
             np.array([3.08, 2.0, 3.25]), class_gpa(border, np.array([2, 3, 1])))
    t.unchanged("scores", np.array([[85, 84.5, 49.9], [70, 65, 50], [100, 79.99, 74]]), border)
    t.expect("class_gpa(np.array([[80, 75, 64, 0]]), np.array([3, 3, 2, 2]))", np.array([2.15]),
             class_gpa(np.array([[80, 75, 64, 0]]), np.array([3, 3, 2, 2])))
    t.expect("class_gpa(np.array([[40, 100], [69.9, 70]]), np.array([1, 1]))", np.array([2.0, 2.25]),
             class_gpa(np.array([[40, 100], [69.9, 70]]), np.array([1, 1])))


def _test_top_students(t):
    names = np.array(_NAMES)
    scores = np.array(_SCORES)
    t.expect("top_students(NAMES, SCORES, 3)", ["Ani Wijaya", "Citra Lestari", "Eka Putri"],
             top_students(names, scores, 3))
    t.expect("top_students(NAMES, SCORES, 1)", ["Ani Wijaya"], top_students(names, scores, 1))
    t.expect("top_students(NAMES, SCORES, 5)",
             ["Ani Wijaya", "Citra Lestari", "Eka Putri", "Budi Santoso", "Dimas Pratama"],
             top_students(names, scores, 5))
    t.unchanged("names", np.array(_NAMES), names)
    four = np.array(["Fajar", "Gita", "Hana", "Indra"])
    t.expect("top_students(['Fajar', 'Gita', 'Hana', 'Indra'], [[70, 90], [88, 86], [60, 65], [95, 70]], 2)",
             ["Gita", "Indra"],
             top_students(four, np.array([[70, 90], [88, 86], [60, 65], [95, 70]]), 2))
    two = np.array(["Joko", "Kiki"])
    t.expect("top_students(['Joko', 'Kiki'], [[50, 60, 70, 80, 90, 100], [99, 98, 97, 96, 95, 94]], 2)",
             ["Kiki", "Joko"],
             top_students(two, np.array([[50, 60, 70, 80, 90, 100], [99, 98, 97, 96, 95, 94]]), 2))


if __name__ == "__main__":
    checks = [
        (1, "describe: shape, ndim, size", describe, _test_describe, []),
        (2, "to_table: text to a float table", to_table, _test_to_table, [".astype(", "reshape"]),
        (3, "random_scores with a seed", random_scores, _test_random_scores, ["default_rng"]),
        (4, "split_features_label (slicing)", split_features_label, _test_split, []),
        (5, "discounted_totals (vectorized math)", discounted_totals, _test_discounted, []),
        (6, "curve_scores (broadcasting, np.where)", curve_scores, _test_curve, ["np.where"]),
        (7, "course_report (axis=0)", course_report, _test_course_report, ["axis="]),
        (8, "exam_eligible (boolean mask)", exam_eligible, _test_exam_eligible, []),
        (9, "class_gpa with @ (challenge)", class_gpa, _test_class_gpa, ["np.where", ("@", "dot(")]),
        (10, "top_students with argsort (challenge)", top_students, _test_top_students,
         ["argsort", ".tolist()"]),
    ]

    print("=" * 45)
    print("  Topic 14 - NumPy Exercises")
    print("=" * 45)
    score = 0
    for number, title, func, test, rules in checks:
        score += _run(number, title, func, test, rules)
    print("=" * 45)
    print(f"  Score: {score} / {len(checks)}")
    if score == len(checks):
        print("  All exercises passed. Push it to GitHub!")
    print("=" * 45)
