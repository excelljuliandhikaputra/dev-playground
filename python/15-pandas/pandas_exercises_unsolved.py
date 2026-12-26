"""
Topic 15 - pandas Exercises (UNSOLVED)
Topik 15 - Latihan pandas (BELUM DIKERJAKAN)
=============================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python pandas_exercises_unsolved.py
    3. The checker at the bottom calls every function with grades.csv AND
       with its own small tables (table_a, table_b, ...), and compares what
       you return.
       [TODO] = not started, [FAIL] = wrong answer, [PASS] = correct,
       [RULE] = right answer, but you used a loop (for / while / iterrows)
                or the required tool (np.where, groupby...) is missing

ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python pandas_exercises_unsolved.py
    3. Checker di bagian bawah memanggil setiap fungsi dengan grades.csv DAN
       dengan tabel-tabel kecil buatannya sendiri (table_a, table_b, ...),
       lalu membandingkan hasil yang kamu kembalikan.
       [TODO] = belum dikerjakan, [FAIL] = jawaban salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi kamu memakai loop (for / while / iterrows)
                atau alat yang diwajibkan (np.where, groupby...) tidak dipakai

Files / File:
    EN: grades.csv and students.csv must be in the SAME folder as this file.
        Exercise 10 and the checker write files whose names start with
        output_ into this folder. They are temporary; delete them any time.
    ID: grades.csv dan students.csv harus ada di folder yang SAMA dengan file
        ini. Soal 10 dan checker menulis file yang namanya diawali output_ ke
        folder ini. File itu sementara; boleh dihapus kapan saja.

Rules / Aturan:
    - Only use Topic 01-15 material. pandas must be installed:
      python -m pip install pandas
      Hanya pakai materi Topik 01-15. pandas harus sudah terinstal.
    - NO LOOPS inside the functions: no `for`, no `while`, no `iterrows`.
      Work on whole columns (that is the whole point of pandas).
      TANPA LOOP di dalam fungsi: tidak boleh `for`, `while`, `iterrows`.
      Olah seluruh kolom sekaligus (itulah gunanya pandas).
    - Never change the DataFrame you receive. To add or change columns,
      work on a copy: result = df.copy()
      Jangan pernah mengubah DataFrame yang kamu terima. Untuk menambah atau
      mengubah kolom, kerjakan di salinannya: result = df.copy()
    - Functions RETURN their results (no print inside them).
      Fungsi me-RETURN hasilnya (jangan print di dalamnya).
    - NO HARDCODING: always use the parameters (df, course, courses...),
      never names or numbers typed from grades.csv, and not the global
      COURSES list inside a function.
      JANGAN HARDCODE: selalu pakai parameternya (df, course, courses...),
      jangan mengetik nama atau angka dari grades.csv, dan jangan memakai
      list global COURSES di dalam fungsi.
    - Don't rename the functions or parameters. Only edit the function
      bodies. Do not change the checker.
      Jangan ganti nama fungsi atau parameter. Ubah hanya isi fungsi.
      Jangan ubah bagian checker.

Self-check / Cek sendiri:
    The checker also uses its own tables with other students, cities and
    even other course columns, so a hardcoded answer fails. You can also
    print your results at the very bottom of the file (below the checker),
    e.g.  print(add_average_and_status(grades, COURSES))
    Checker juga memakai tabel sendiri dengan mahasiswa, kota, bahkan kolom
    mata kuliah yang berbeda, jadi jawaban hardcode pasti gagal. Kamu juga
    bisa mencetak hasilmu di paling bawah file (di bawah checker), misalnya
    print(add_average_and_status(grades, COURSES)).
"""

try:
    import pandas as pd
except ModuleNotFoundError:
    print("pandas is not installed. Run: python -m pip install pandas")
    print("pandas belum terinstal. Jalankan: python -m pip install pandas")
    raise SystemExit

import numpy as np
from pathlib import Path

pd.set_option("display.max_columns", 20)    # show the whole table / tampilkan seluruh tabel
pd.set_option("display.width", 120)

HERE = Path(__file__).parent                # the folder this file is in / folder tempat file ini berada
GRADES_FILE = HERE / "grades.csv"           # 14 students, 3 missing scores / 14 mahasiswa, 3 nilai hilang
STUDENTS_FILE = HERE / "students.csv"       # program + advisor per student_id / program + dosen wali

COURSES = ["algorithms", "discrete_math", "english", "pancasila"]
grades = pd.read_csv(GRADES_FILE)           # used in the examples / dipakai di contoh
students = pd.read_csv(STUDENTS_FILE)


# ---------------------------------------------------------------------------
# GIVEN HELPERS - already finished, use them / SUDAH JADI, tinggal dipakai
# ---------------------------------------------------------------------------

def score_to_grade(score):
    """
    EN: UNAIR letter grade of one score (a number, not NaN).
    ID: Huruf mutu UNAIR dari satu nilai (angka, bukan NaN).
        score_to_grade(88) -> "A"      score_to_grade(72.5) -> "BC"
    """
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


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def make_course_table(courses, credits):
    """
    Exercise 1 / Soal 1: Build a DataFrame from two lists.
    EN: `courses` is a list of course names and `credits` a list with their
        credits (same length). Return a DataFrame with these three columns,
        in this order:
            "course"   the course names
            "credits"  the credits
            "minutes"  class minutes per week = credits * 50
                       (in Indonesia, 1 SKS = 50 minutes of class a week)
        Calculate "minutes" on the whole column, not with a loop.
    ID: `courses` adalah list nama mata kuliah dan `credits` list SKS-nya
        (panjangnya sama). Kembalikan DataFrame dengan tiga kolom ini,
        dengan urutan ini:
            "course"   nama mata kuliah
            "credits"  jumlah SKS
            "minutes"  menit kuliah per minggu = credits * 50
                       (di Indonesia, 1 SKS = 50 menit kuliah per minggu)
        Hitung "minutes" pada seluruh kolom, bukan dengan loop.
    Examples / Contoh:
        make_course_table(["Algorithms", "English", "Pancasila"], [3, 2, 2])
            ->        course  credits  minutes
               0  Algorithms        3      150
               1     English        2      100
               2   Pancasila        2      100
    """
    pass


def course_summary(df, course):
    """
    Exercise 2 / Soal 2: Summary of one course column.
    EN: Return FOUR values as a tuple: (average, highest, lowest, missing)
            average  the mean score of the column, rounded to 2 decimals
            highest  the highest score            lowest  the lowest score
            missing  how many scores are missing (NaN) in that column
        Missing scores are skipped by mean(), max() and min() automatically.
        Tip: return plain Python numbers, e.g. round(float(...), 2), float(...)
        and int(...), so the tuple prints nicely. (Without them NumPy 2 prints
        np.float64(78.77) instead of 78.77. The checker accepts both.)
    ID: Kembalikan EMPAT nilai berupa tuple: (average, highest, lowest, missing)
            average  rata-rata nilai kolom itu, dibulatkan 2 desimal
            highest  nilai tertinggi              lowest  nilai terendah
            missing  berapa nilai yang hilang (NaN) di kolom itu
        Nilai yang hilang otomatis dilewati oleh mean(), max() dan min().
        Tips: kembalikan angka Python biasa, misalnya round(float(...), 2),
        float(...) dan int(...), supaya tuple-nya tercetak rapi. (Tanpa itu
        NumPy 2 mencetak np.float64(78.77), bukan 78.77. Checker menerima keduanya.)
    Examples / Contoh:
        course_summary(grades, "english")      -> (78.77, 95.0, 60.0, 1)
        course_summary(grades, "algorithms")   -> (73.93, 95.0, 45.0, 0)
    """
    pass


def filter_students(df, course, min_score, cities):
    """
    Exercise 3 / Soal 3: Filter with & and isin().
    EN: Return the rows where the score in `course` is >= min_score AND the
        city is one of the names in the list `cities`.
        Keep only the columns "name", "city" and <course>, in that order.
        Keep the rows in their original order. (The index labels may stay as
        they are; the checker ignores the index here.)
    ID: Kembalikan baris yang nilai `course`-nya >= min_score DAN kotanya
        salah satu nama di list `cities`.
        Simpan hanya kolom "name", "city" dan <course>, dengan urutan itu.
        Urutan baris tetap seperti aslinya. (Label index boleh dibiarkan;
        checker tidak memeriksa index di soal ini.)
    Examples / Contoh:
        filter_students(grades, "english", 85, ["Surabaya", "Malang"])
            ->              name      city  english
               0      Ani Wijaya  Surabaya     85.0
               2   Citra Lestari  Surabaya     90.0
               5          Excell  Surabaya     88.0
               8    Hana Safitri  Surabaya     95.0
               11   Kartika Sari    Malang     88.0
    """
    pass


def top_students(df, course, n):
    """
    Exercise 4 / Soal 4: The n best students of one course.
    EN: Return the n students with the highest score in `course`, highest
        first, with only the columns "name" and <course>.
        - Students without a score in that course (NaN) are left out.
        - Same score? The name that comes first in the alphabet goes first.
        - Fewer than n students? Return all of them.
        Hint: sort_values() accepts a list of columns and a list for ascending.
    ID: Kembalikan n mahasiswa dengan nilai `course` tertinggi, tertinggi
        dulu, hanya dengan kolom "name" dan <course>.
        - Mahasiswa yang tidak punya nilai di mata kuliah itu (NaN) tidak ikut.
        - Nilainya sama? Nama yang lebih dulu menurut abjad ditaruh di depan.
        - Mahasiswanya kurang dari n? Kembalikan semuanya.
        Petunjuk: sort_values() menerima list kolom dan list untuk ascending.
    Examples / Contoh:
        top_students(grades, "english", 4)
            ->              name  english
               8    Hana Safitri     95.0
               2   Citra Lestari     90.0
               5          Excell     88.0
               11   Kartika Sari     88.0      <- same score: E before K / nilai sama: E sebelum K
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def fill_missing(df, courses):
    """
    Exercise 5 / Soal 5: Fill missing scores with the course average.
    EN: `courses` is a list of score columns. Return a COPY of df in which
        every missing score in those columns is replaced by the average of
        ITS OWN column, rounded to 2 decimals. All other values stay the same
        and df itself must not change.
        Hint: df[courses].mean() gives a Series with one average per column,
        and .fillna() accepts such a Series: every column is then filled with
        its own value. Put the result back with  result[courses] = ...
    ID: `courses` adalah list kolom nilai. Kembalikan SALINAN df yang setiap
        nilai hilangnya di kolom-kolom itu diganti dengan rata-rata kolomnya
        SENDIRI, dibulatkan 2 desimal. Nilai lainnya tetap sama dan df
        sendiri tidak boleh berubah.
        Petunjuk: df[courses].mean() memberikan Series berisi satu rata-rata
        per kolom, dan .fillna() bisa menerima Series seperti itu: setiap
        kolom diisi dengan nilainya sendiri. Simpan kembali hasilnya dengan
        result[courses] = ...
    Examples / Contoh:
        filled = fill_missing(grades, COURSES)
        filled.loc[[6, 9, 12], ["name"] + COURSES]
            ->              name  algorithms  discrete_math  english  pancasila
               6   Fajar Nugroho          67             71    76.00      79.75
               9    Indra Kusuma          76             69    78.77      75.00
               12   Lina Marlina          70             74    82.00      79.75
        grades["english"].isna().sum()   -> 1   (grades is unchanged / grades tidak berubah)
    """
    pass


def add_average_and_status(df, courses, passing=65):
    """
    Exercise 6 / Soal 6: New columns with mean(axis=1) and np.where.
    EN: Return a COPY of df with two new columns at the end:
            "average"  the mean of the `courses` columns for every student
                       (one row = one student; missing scores are skipped),
                       rounded to 2 decimals
            "status"   "PASS" if average >= passing, otherwise "FAIL"
                       (use np.where)
    ID: Kembalikan SALINAN df dengan dua kolom baru di bagian akhir:
            "average"  rata-rata kolom-kolom `courses` untuk setiap mahasiswa
                       (satu baris = satu mahasiswa; nilai yang hilang
                       dilewati), dibulatkan 2 desimal
            "status"   "PASS" kalau average >= passing, selain itu "FAIL"
                       (pakai np.where)
    Examples / Contoh:
        result = add_average_and_status(grades, COURSES)
        result[["name", "average", "status"]].head(4)
            ->             name  average status
               0     Ani Wijaya    88.75   PASS
               1   Budi Santoso    73.75   PASS
               2  Citra Lestari    82.75   PASS
               3  Dimas Pratama    56.75   FAIL
        result.loc[result["status"] == "FAIL", "name"].tolist()
            -> ['Dimas Pratama', 'Joko Susilo', 'Rudi Hartono']
    """
    pass


def grade_points(df, column):
    """
    Exercise 7 / Soal 7: map() / apply() with a lambda.
    EN: Return a SERIES with the grade points (4.0, 3.5, ... 0.0) of every
        score in `column`, with the same index as df.
        Use the given helpers: score_to_grade() turns a score into a letter
        and GRADE_POINTS turns a letter into points. With .map() or .apply()
        one lambda can do both steps. You can assume the column has no
        missing values.
    ID: Kembalikan SERIES berisi bobot nilai (4.0, 3.5, ... 0.0) dari setiap
        nilai di `column`, dengan index yang sama seperti df.
        Pakai helper yang sudah ada: score_to_grade() mengubah nilai menjadi
        huruf dan GRADE_POINTS mengubah huruf menjadi bobot. Dengan .map()
        atau .apply(), satu lambda bisa mengerjakan kedua langkah itu. Anggap
        saja kolomnya tidak punya nilai yang hilang.
    Examples / Contoh:
        print(grade_points(grades, "algorithms").head(4))
            ->  0    4.0
                1    2.5
                2    4.0
                3    0.0
                Name: algorithms, dtype: float64
    """
    pass


def city_summary(df, course):
    """
    Exercise 8 / Soal 8: groupby with named aggregation.
    EN: Group the students by "city" and return a DataFrame with ONE row per
        city and these columns, in this order:
            "city"      the city (a normal column: use reset_index())
            "students"  how many students live there (count of "name")
            "average"   the mean score of `course`, rounded to 2 decimals
            "best"      the highest score of `course`
        Missing scores are skipped. The cities are sorted A-Z (groupby does
        that for you).
    ID: Kelompokkan mahasiswa berdasarkan "city" dan kembalikan DataFrame
        dengan SATU baris per kota dan kolom-kolom ini, dengan urutan ini:
            "city"      nama kota (kolom biasa: pakai reset_index())
            "students"  berapa mahasiswa yang tinggal di sana (hitung "name")
            "average"   rata-rata nilai `course`, dibulatkan 2 desimal
            "best"      nilai `course` tertinggi
        Nilai yang hilang dilewati. Kota urut A-Z (groupby melakukannya
        untukmu).
    Examples / Contoh:
        city_summary(grades, "english")
            ->        city  students  average  best
               0    Gresik         2    66.50  68.0
               1    Malang         3    74.67  88.0
               2  Sidoarjo         4    75.67  80.0
               3  Surabaya         5    88.00  95.0
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def program_report(grades_df, students_df, courses):
    """
    Exercise 9 / Soal 9 (Challenge): merge + groupby, a report per program.
    EN: 1. Give every student an average of the `courses` columns, rounded
           to 2 decimals, exactly like Exercise 6.
           Tip: you may call add_average_and_status(grades_df, courses).
        2. INNER merge with students_df on "student_id" (students without a
           program are left out).
        3. Group by "program" and return ONE row per program (A-Z) with the
           columns, in this order:
               "program", "students" (how many), "average" (the mean of the
               students' averages, rounded to 2 decimals), "passed" (how
               many students have an average >= 65)
        Hint: a True/False column can be summed, True counts as 1.
    ID: 1. Beri setiap mahasiswa rata-rata dari kolom-kolom `courses`,
           dibulatkan 2 desimal, persis seperti Soal 6.
           Tips: boleh memanggil add_average_and_status(grades_df, courses).
        2. Lakukan INNER merge dengan students_df lewat "student_id"
           (mahasiswa yang tidak punya program tidak ikut).
        3. Kelompokkan berdasarkan "program" dan kembalikan SATU baris per
           program (A-Z) dengan kolom-kolom ini, dengan urutan ini:
               "program", "students" (berapa orang), "average" (rata-rata dari
               rata-rata mahasiswanya, dibulatkan 2 desimal), "passed" (berapa
               mahasiswa yang rata-ratanya >= 65)
        Petunjuk: kolom True/False bisa dijumlahkan, True dihitung 1.
    Examples / Contoh:
        program_report(grades, students, COURSES)
            ->                program  students  average  passed
               0         Data Science         4    77.31       4
               1          Informatics         5    84.87       5
               2  Information Systems         4    62.27       1
    """
    pass


def save_full_report(grades_df, students_df, courses, path):
    """
    Exercise 10 / Soal 10 (Challenge): left merge, clean, sort, save, read back.
    EN: 1. LEFT merge students_df into grades_df on "student_id", so every
           student of grades_df stays.
        2. A missing "program" becomes the text "Unknown".
        3. Add "average" (like Exercise 6: rounded to 2 decimals) and "grade"
           (the UNAIR letter of the average: use score_to_grade).
        4. Keep only the columns "student_id", "name", "program", "average",
           "grade" (in that order). Sort by average, highest first; on the
           same average, the name that comes first in the alphabet goes first.
        5. Save it to `path` with to_csv(..., index=False), then read the
           file back with pd.read_csv(path) and return that DataFrame.
    ID: 1. Lakukan LEFT merge students_df ke grades_df lewat "student_id",
           supaya semua mahasiswa di grades_df tetap ada.
        2. "program" yang hilang diganti teks "Unknown".
        3. Tambahkan "average" (seperti Soal 6: dibulatkan 2 desimal) dan
           "grade" (huruf mutu UNAIR dari rata-ratanya: pakai score_to_grade).
        4. Simpan hanya kolom "student_id", "name", "program", "average",
           "grade" (dengan urutan itu). Urutkan berdasarkan average, tertinggi
           dulu; kalau average-nya sama, nama yang lebih dulu menurut abjad
           ditaruh di depan.
        5. Simpan ke `path` dengan to_csv(..., index=False), lalu baca lagi
           file itu dengan pd.read_csv(path) dan kembalikan DataFrame-nya.
    Examples / Contoh:
        report = save_full_report(grades, students, COURSES, HERE / "output_report.csv")
        report.head(5)
            ->    student_id           name       program  average grade
               0         109   Hana Safitri   Informatics    90.25     A
               1         101     Ani Wijaya   Informatics    88.75     A
               2         112   Kartika Sari  Data Science    88.50     A
               3         106         Excell   Informatics    87.25     A
               4         103  Citra Lestari   Informatics    82.75    AB
        report.loc[8, ["name", "program"]].tolist()   -> ['Indra Kusuma', 'Unknown']
    """
    pass


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
# ---------------------------------------------------------------------------
import ctypes
import faulthandler
import inspect
import io
import math
import os
import sys
import textwrap
import threading
import tokenize
import traceback

_FORBIDDEN = ("for", "while", "iterrows")
_SHOW_ROWS = 8
_CHECK_FILE = HERE / "output_check_report.csv"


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


def _code_words(func):
    """Names and keywords used in a function, without comments and strings.
    None if the source code can't be read."""
    try:
        source = textwrap.dedent(inspect.getsource(func))
        words = set()
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.NAME:
                words.add(token.string)
        return words
    except Exception:
        return None


def _plain(value):
    """A NumPy number -> a normal Python number (prints as 78.77, not np.float64(78.77))."""
    if isinstance(value, (np.generic,)):
        return value.item()
    return value


def _is_table(value):
    return isinstance(value, (pd.DataFrame, pd.Series, np.ndarray, list, tuple, dict))


def _missing(value):
    if value is None:
        return True
    if _is_table(value):
        return False
    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


def _is_number(value):
    if isinstance(value, (bool, np.bool_)):
        return False
    return isinstance(value, (int, float, np.integer, np.floating))


def _same_value(expected, got):
    if _is_table(got) or _is_table(expected):
        return False
    if _missing(expected) or _missing(got):
        return _missing(expected) and _missing(got)
    if _is_number(expected) or _is_number(got):
        if not (_is_number(expected) and _is_number(got)):
            return False
        return math.isclose(float(expected), float(got), rel_tol=1e-7, abs_tol=1e-9)
    return bool(expected == got)


def _frame_difference(expected, got):
    if isinstance(got, pd.Series):
        return "expected a DataFrame (a table), got a Series (one column)"
    if not isinstance(got, pd.DataFrame):
        return f"expected a DataFrame, got a {type(got).__name__}"
    expected_columns = expected.columns.tolist()
    got_columns = got.columns.tolist()
    if got_columns != expected_columns:
        text = f"columns: expected {expected_columns}, got {got_columns}"
        if "Unnamed: 0" in got_columns:
            text += " (did you save with index=False?)"
        return text
    if len(got) != len(expected):
        return f"number of rows: expected {len(expected)}, got {len(got)}"
    left = expected.reset_index(drop=True)
    right = got.reset_index(drop=True)
    try:
        pd.testing.assert_frame_equal(left, right, check_dtype=False, check_index_type=False,
                                      check_column_type=False, check_exact=False,
                                      rtol=1e-7, atol=1e-9)
        return None
    except AssertionError as error:
        for column in expected_columns:
            for row in range(len(left)):
                want = left[column].iloc[row]
                have = right[column].iloc[row]
                if not _same_value(want, have):
                    return (f"column {column!r}, row {row}: expected {_plain(want)!r}, "
                            f"got {_plain(have)!r}")
        return str(error).strip().splitlines()[0]


def _series_difference(expected, got):
    if isinstance(got, pd.DataFrame):
        return "expected a Series (one column), got a DataFrame (a table)"
    if not isinstance(got, pd.Series):
        return f"expected a Series, got a {type(got).__name__}"
    if len(got) != len(expected):
        return f"length: expected {len(expected)} values, got {len(got)}"
    if got.index.tolist() != expected.index.tolist():
        return (f"index labels: expected {expected.index.tolist()}, got {got.index.tolist()} "
                "(keep the index of df)")
    try:
        pd.testing.assert_series_equal(expected, got, check_dtype=False, check_names=False,
                                       check_index_type=False, check_exact=False,
                                       rtol=1e-7, atol=1e-9)
        return None
    except AssertionError as error:
        for position in range(len(expected)):
            want = expected.iloc[position]
            have = got.iloc[position]
            if not _same_value(want, have):
                return (f"label {_plain(expected.index[position])!r}: expected {_plain(want)!r}, "
                        f"got {_plain(have)!r}")
        return str(error).strip().splitlines()[0]


def _difference(expected, got):
    """None if got matches expected, otherwise a short explanation."""
    if got is None:
        return "your function returned None (did you forget `return`?)"
    if isinstance(expected, pd.DataFrame):
        return _frame_difference(expected, got)
    if isinstance(expected, pd.Series):
        return _series_difference(expected, got)
    if isinstance(expected, tuple):
        if not isinstance(got, tuple):
            return f"expected a tuple, got a {type(got).__name__}"
        if len(got) != len(expected):
            return f"expected {len(expected)} values in the tuple, got {len(got)}"
        for position in range(len(expected)):
            if not _same_value(expected[position], got[position]):
                return (f"value {position + 1} of the tuple: expected {expected[position]!r}, "
                        f"got {_plain(got[position])!r}")
        return None
    if not _same_value(expected, got):
        return f"expected {expected!r}, got {_plain(got)!r}"
    return None


def _unchanged(original, before):
    try:
        pd.testing.assert_frame_equal(original, before)
        return True
    except AssertionError:
        return False
    except Exception:
        return True


def _show(value):
    if isinstance(value, pd.DataFrame):
        table = value.reset_index(drop=True)
        text = table.head(_SHOW_ROWS).to_string()
        if len(table) > _SHOW_ROWS:
            text += f"\n... ({len(table)} rows in total)"
        return text
    if isinstance(value, pd.Series):
        text = value.head(_SHOW_ROWS).to_string()
        if len(value) > _SHOW_ROWS:
            text += f"\n... ({len(value)} values in total)"
        return text
    if isinstance(value, tuple):
        return repr(tuple(_plain(item) for item in value))
    return repr(_plain(value))


def _print_value(title, value):
    try:
        text = _show(value)
    except Exception:
        text = repr(value)
    lines = text.splitlines()
    if len(lines) == 1:
        print(f"         {title:<9} {lines[0]}")
        return
    print(f"         {title}")
    for line in lines:
        print(f"             {line}")


class _Tester:
    """Calls your function, compares right away and remembers the FIRST problem."""

    def __init__(self):
        self.problem = None
        self.current = ""

    def fail(self, label, text):
        if self.problem is None:
            self.problem = (label, text, None, None)

    def call(self, label, func, *args):
        """Call func(*args) and check that it did not change a DataFrame it received."""
        self.current = label
        copies = []
        for arg in args:
            copies.append(arg.copy() if isinstance(arg, pd.DataFrame) else None)
        result = func(*args)
        for arg, before in zip(args, copies):
            if before is not None and not _unchanged(arg, before):
                self.fail(label, "your function CHANGED the DataFrame it received. "
                                 "Work on a copy: result = df.copy()")
        return result

    def expect(self, label, expected, got):
        if self.problem is not None:
            return
        try:
            difference = _difference(expected, got)
        except Exception as error:
            difference = f"could not compare your result ({type(error).__name__}: {error})"
        if difference is not None:
            self.problem = (label, difference, expected, got)

    def case(self, label, func, args, expected):
        if self.problem is None:
            self.expect(label, expected, self.call(label, func, *args))


def _run(number, title, func, test, must_use=()):
    if _is_todo(func):
        print(f"[TODO] Exercise {number:>2}: {title}")
        return 0
    tester, finished = _Tester(), _watch(f"Exercise {number:>2}: {title}")
    crash = None
    try:
        test(tester)
    except _Endless as error:
        crash = _TOO_LONG + _line(error)
    except Exception as error:
        message = str(error).strip().splitlines()
        crash = f"{type(error).__name__}: {message[0] if message else ''}{_line(error)}"
    finally:
        finished.set()
        faulthandler.cancel_dump_traceback_later()
    if tester.problem is not None:
        label, problem, expected, got = tester.problem
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         check:    {label}")
        print(f"         problem:  {problem}")
        if expected is not None:
            _print_value("expected:", expected)
            _print_value("got:", got)
        return 0
    if crash is not None:
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         check:    {tester.current}")
        print(f"         crashed:  {crash}")
        return 0
    words = _code_words(func)
    if words is not None:
        for word in _FORBIDDEN:
            if word in words:
                print(f"[RULE] Exercise {number:>2}: {title} - correct, but don't use `{word}` "
                      "here: work on whole columns")
                return 0
        for tool in must_use:
            if tool.split(".")[-1] not in words:
                print(f"[RULE] Exercise {number:>2}: {title} - correct, but you must use `{tool}` here")
                return 0
    print(f"[PASS] Exercise {number:>2}: {title}")
    return 1


# EN: Test tables. grades.csv is read again for every check, so a change
#     made by your own code at the bottom of the file can't affect them.
# ID: Tabel uji. grades.csv dibaca ulang untuk setiap pengecekan, jadi
#     perubahan dari kodemu sendiri di bawah file tidak memengaruhinya.
def _grades():
    return pd.read_csv(GRADES_FILE)


def _students():
    return pd.read_csv(STUDENTS_FILE)


def _table_a():
    """Other students, other cities, other missing scores."""
    return pd.DataFrame({
        "student_id": [201, 202, 203, 204, 205, 206],
        "name": ["Rina", "Sari", "Tono", "Umar", "Vina", "Bayu"],
        "entry_year": [2025, 2026, 2025, 2026, 2025, 2026],
        "city": ["Lamongan", "Surabaya", "Lamongan", "Mojokerto", "Surabaya", "Lamongan"],
        "algorithms": [70, 55, 95, 63, 88, 70],
        "discrete_math": [80, None, 90, 61, 85, 75],
        "english": [65, 72, 95, 40, None, 90],
        "pancasila": [90, 85, 98, 70, 80, 60],
    })


def _table_b():
    """Other course columns, and an index that does not start at 0."""
    return pd.DataFrame({
        "student_id": [301, 302, 303, 304, 305],
        "name": ["Yoga", "Zahra", "Ayu", "Bima", "Dewi"],
        "city": ["Malang", "Malang", "Kediri", "Kediri", "Blitar"],
        "calculus": [81, 64, 77, 92, 58],
        "statistics": [None, 70, 85, 66, 49],
    }, index=[10, 20, 30, 40, 50])


def _students_a():
    return pd.DataFrame({
        "student_id": [299, 201, 202, 203, 205, 206],
        "program": ["Informatics", "Data Science", "Informatics", "Data Science",
                    "Informatics", "Data Science"],
        "advisor": ["Dr. Sari", "Dr. Hendra", "Dr. Sari", "Bu Wulan", "Dr. Sari", "Bu Wulan"],
    })


def _students_b():
    return pd.DataFrame({
        "student_id": [305, 304, 303, 302, 301],
        "program": ["Statistics", "Statistics", "Actuarial", "Statistics", "Actuarial"],
    })


def _table_ties():
    """Three students with the same score, in an order that is not A-Z."""
    return pd.DataFrame({
        "student_id": [1, 2, 3, 4],
        "name": ["Dina", "Andi", "Cahya", "Beni"],
        "city": ["Surabaya", "Surabaya", "Malang", "Malang"],
        "quiz": [80, 80, 90, 80],
    })


def _students_ties():
    return pd.DataFrame({"student_id": [3, 2], "program": ["Data Science", "Informatics"]})


_COURSES_B = ["calculus", "statistics"]


def _with_columns(table, columns):
    """A copy of a test table with some columns replaced or added."""
    table = table.copy()
    for name, values in columns.items():
        table[name] = values
    return table


def _test_make_course_table(t):
    t.case("make_course_table(['Algorithms', 'English', 'Pancasila'], [3, 2, 2])", make_course_table,
           (["Algorithms", "English", "Pancasila"], [3, 2, 2]),
           pd.DataFrame({"course": ["Algorithms", "English", "Pancasila"],
                         "credits": [3, 2, 2], "minutes": [150, 100, 100]}))
    t.case("make_course_table(['Calculus', 'Statistics'], [3, 4])", make_course_table,
           (["Calculus", "Statistics"], [3, 4]),
           pd.DataFrame({"course": ["Calculus", "Statistics"], "credits": [3, 4],
                         "minutes": [150, 200]}))
    t.case("make_course_table(['Database Systems'], [4])", make_course_table,
           (["Database Systems"], [4]),
           pd.DataFrame({"course": ["Database Systems"], "credits": [4], "minutes": [200]}))


def _test_course_summary(t):
    t.case("course_summary(grades, 'english')", course_summary,
           (_grades(), "english"), (78.77, 95.0, 60.0, 1))
    t.case("course_summary(grades, 'algorithms')", course_summary,
           (_grades(), "algorithms"), (73.93, 95.0, 45.0, 0))
    t.case("course_summary(table_a, 'discrete_math')", course_summary,
           (_table_a(), "discrete_math"), (78.2, 90.0, 61.0, 1))
    t.case("course_summary(table_b, 'statistics')", course_summary,
           (_table_b(), "statistics"), (67.5, 85.0, 49.0, 1))


def _test_filter_students(t):
    t.case("filter_students(grades, 'english', 85, ['Surabaya', 'Malang'])", filter_students,
           (_grades(), "english", 85, ["Surabaya", "Malang"]),
           pd.DataFrame({"name": ["Ani Wijaya", "Citra Lestari", "Excell", "Hana Safitri",
                                  "Kartika Sari"],
                         "city": ["Surabaya", "Surabaya", "Surabaya", "Surabaya", "Malang"],
                         "english": [85.0, 90.0, 88.0, 95.0, 88.0]}))
    t.case("filter_students(table_a, 'algorithms', 70, ['Lamongan'])", filter_students,
           (_table_a(), "algorithms", 70, ["Lamongan"]),
           pd.DataFrame({"name": ["Rina", "Tono", "Bayu"],
                         "city": ["Lamongan", "Lamongan", "Lamongan"],
                         "algorithms": [70, 95, 70]}))
    t.case("filter_students(table_b, 'statistics', 60, ['Malang', 'Kediri'])", filter_students,
           (_table_b(), "statistics", 60, ["Malang", "Kediri"]),
           pd.DataFrame({"name": ["Zahra", "Ayu", "Bima"], "city": ["Malang", "Kediri", "Kediri"],
                         "statistics": [70.0, 85.0, 66.0]}))
    t.case("filter_students(grades, 'algorithms', 100, ['Surabaya'])  (nobody)", filter_students,
           (_grades(), "algorithms", 100, ["Surabaya"]),
           pd.DataFrame({"name": [], "city": [], "algorithms": []}))


def _test_top_students(t):
    t.case("top_students(grades, 'english', 4)", top_students,
           (_grades(), "english", 4),
           pd.DataFrame({"name": ["Hana Safitri", "Citra Lestari", "Excell", "Kartika Sari"],
                         "english": [95.0, 90.0, 88.0, 88.0]}))
    t.case("top_students(table_a, 'algorithms', 4)  (Bayu and Rina both have 70)", top_students,
           (_table_a(), "algorithms", 4),
           pd.DataFrame({"name": ["Tono", "Vina", "Bayu", "Rina"],
                         "algorithms": [95, 88, 70, 70]}))
    t.case("top_students(table_a, 'english', 10)  (only 5 have a score)", top_students,
           (_table_a(), "english", 10),
           pd.DataFrame({"name": ["Tono", "Bayu", "Sari", "Rina", "Umar"],
                         "english": [95.0, 90.0, 72.0, 65.0, 40.0]}))
    t.case("top_students(table_b, 'statistics', 2)", top_students,
           (_table_b(), "statistics", 2),
           pd.DataFrame({"name": ["Ayu", "Zahra"], "statistics": [85.0, 70.0]}))
    t.case("top_students(table_ties, 'quiz', 3)  (Dina, Andi and Beni all have 80)", top_students,
           (_table_ties(), "quiz", 3),
           pd.DataFrame({"name": ["Cahya", "Andi", "Beni"], "quiz": [90, 80, 80]}))


def _test_fill_missing(t):
    t.case("fill_missing(grades, COURSES)", fill_missing, (_grades(), COURSES),
           _with_columns(_grades(), {
               "english": [85.0, 80.0, 90.0, 60.0, 68.0, 88.0, 76.0, 77.0, 95.0, 78.77, 70.0,
                           88.0, 82.0, 65.0],
               "pancasila": [90.0, 78.0, 88.0, 70.0, 85.0, 82.0, 79.75, 80.0, 92.0, 75.0, 66.0,
                             93.0, 79.75, 58.0]}))
    t.case("fill_missing(table_a, ['discrete_math', 'english'])", fill_missing,
           (_table_a(), ["discrete_math", "english"]),
           _with_columns(_table_a(), {
               "discrete_math": [80.0, 78.2, 90.0, 61.0, 85.0, 75.0],
               "english": [65.0, 72.0, 95.0, 40.0, 72.4, 90.0]}))
    t.case("fill_missing(table_b, ['calculus', 'statistics'])", fill_missing,
           (_table_b(), _COURSES_B),
           _with_columns(_table_b(), {"statistics": [67.5, 70.0, 85.0, 66.0, 49.0]}))


def _test_add_average_and_status(t):
    t.case("add_average_and_status(grades, COURSES)", add_average_and_status,
           (_grades(), COURSES),
           _with_columns(_grades(), {
               "average": [88.75, 73.75, 82.75, 56.75, 77.5, 87.25, 71.33, 69.5, 90.25, 73.33,
                           61.5, 88.5, 75.33, 59.5],
               "status": ["PASS", "PASS", "PASS", "FAIL", "PASS", "PASS", "PASS", "PASS", "PASS",
                          "PASS", "FAIL", "PASS", "PASS", "FAIL"]}))
    t.case("add_average_and_status(table_a, COURSES, 75)", add_average_and_status,
           (_table_a(), COURSES, 75),
           _with_columns(_table_a(), {
               "average": [76.25, 70.67, 94.5, 58.5, 84.33, 73.75],
               "status": ["PASS", "FAIL", "PASS", "FAIL", "PASS", "FAIL"]}))
    t.case("add_average_and_status(table_b, ['calculus', 'statistics'])", add_average_and_status,
           (_table_b(), _COURSES_B),
           _with_columns(_table_b(), {
               "average": [81.0, 67.0, 81.0, 79.0, 53.5],
               "status": ["PASS", "PASS", "PASS", "PASS", "FAIL"]}))
    t.case("add_average_and_status(table_a, COURSES, 73.75)", add_average_and_status,
           (_table_a(), COURSES, 73.75),
           _with_columns(_table_a(), {
               "average": [76.25, 70.67, 94.5, 58.5, 84.33, 73.75],
               "status": ["PASS", "FAIL", "PASS", "FAIL", "PASS", "PASS"]}))


def _test_grade_points(t):
    t.case("grade_points(grades, 'algorithms')", grade_points, (_grades(), "algorithms"),
           pd.Series([4.0, 2.5, 4.0, 0.0, 3.5, 4.0, 2.0, 1.0, 3.5, 3.0, 1.0, 4.0, 2.5, 1.0]))
    t.case("grade_points(table_a, 'pancasila')", grade_points, (_table_a(), "pancasila"),
           pd.Series([4.0, 4.0, 4.0, 2.5, 3.5, 1.0]))
    t.case("grade_points(table_b, 'calculus')  (index 10, 20, 30, 40, 50)", grade_points,
           (_table_b(), "calculus"),
           pd.Series([3.5, 1.0, 3.0, 4.0, 1.0], index=[10, 20, 30, 40, 50]))


def _test_city_summary(t):
    t.case("city_summary(grades, 'english')", city_summary, (_grades(), "english"),
           pd.DataFrame({"city": ["Gresik", "Malang", "Sidoarjo", "Surabaya"],
                         "students": [2, 3, 4, 5], "average": [66.5, 74.67, 75.67, 88.0],
                         "best": [68.0, 88.0, 80.0, 95.0]}))
    t.case("city_summary(table_a, 'algorithms')", city_summary, (_table_a(), "algorithms"),
           pd.DataFrame({"city": ["Lamongan", "Mojokerto", "Surabaya"], "students": [3, 1, 2],
                         "average": [78.33, 63.0, 71.5], "best": [95, 63, 88]}))
    t.case("city_summary(table_b, 'statistics')", city_summary, (_table_b(), "statistics"),
           pd.DataFrame({"city": ["Blitar", "Kediri", "Malang"], "students": [1, 2, 2],
                         "average": [49.0, 75.5, 70.0], "best": [49.0, 85.0, 70.0]}))


def _test_program_report(t):
    t.case("program_report(grades, students, COURSES)", program_report,
           (_grades(), _students(), COURSES),
           pd.DataFrame({"program": ["Data Science", "Informatics", "Information Systems"],
                         "students": [4, 5, 4], "average": [77.31, 84.87, 62.27],
                         "passed": [4, 5, 1]}))
    t.case("program_report(table_a, students_a, COURSES)", program_report,
           (_table_a(), _students_a(), COURSES),
           pd.DataFrame({"program": ["Data Science", "Informatics"], "students": [3, 2],
                         "average": [81.5, 77.5], "passed": [3, 2]}))
    t.case("program_report(table_b, students_b, ['calculus', 'statistics'])", program_report,
           (_table_b(), _students_b(), _COURSES_B),
           pd.DataFrame({"program": ["Actuarial", "Statistics"], "students": [2, 3],
                         "average": [81.0, 66.5], "passed": [2, 2]}))
    exact = _table_b()
    exact[_COURSES_B] = 65
    t.case("program_report(table_b with only 65, students_b, ['calculus', 'statistics'])", program_report,
           (exact, _students_b(), _COURSES_B),
           pd.DataFrame({"program": ["Actuarial", "Statistics"], "students": [2, 3],
                         "average": [65.0, 65.0], "passed": [2, 3]}))


def _test_save_full_report(t):
    cases = [
        ("save_full_report(grades, students, COURSES, path)",
         (_grades(), _students(), COURSES),
         pd.DataFrame({
             "student_id": [109, 101, 112, 106, 103, 105, 113, 102, 110, 107, 108, 111, 114, 104],
             "name": ["Hana Safitri", "Ani Wijaya", "Kartika Sari", "Excell", "Citra Lestari",
                      "Eka Putri", "Lina Marlina", "Budi Santoso", "Indra Kusuma", "Fajar Nugroho",
                      "Gita Maharani", "Joko Susilo", "Rudi Hartono", "Dimas Pratama"],
             "program": ["Informatics", "Informatics", "Data Science", "Informatics", "Informatics",
                         "Data Science", "Informatics", "Data Science", "Unknown",
                         "Information Systems", "Data Science", "Information Systems",
                         "Information Systems", "Information Systems"],
             "average": [90.25, 88.75, 88.5, 87.25, 82.75, 77.5, 75.33, 73.75, 73.33, 71.33, 69.5,
                         61.5, 59.5, 56.75],
             "grade": ["A", "A", "A", "A", "AB", "B", "B", "BC", "BC", "BC", "C", "D", "D", "D"]})),
        ("save_full_report(table_a, students_a, COURSES, path)",
         (_table_a(), _students_a(), COURSES),
         pd.DataFrame({
             "student_id": [203, 205, 201, 206, 202, 204],
             "name": ["Tono", "Vina", "Rina", "Bayu", "Sari", "Umar"],
             "program": ["Data Science", "Informatics", "Data Science", "Data Science",
                         "Informatics", "Unknown"],
             "average": [94.5, 84.33, 76.25, 73.75, 70.67, 58.5],
             "grade": ["A", "AB", "B", "BC", "BC", "D"]})),
        ("save_full_report(table_b, students_b, ['calculus', 'statistics'], path)"
         "  (Ayu and Yoga both have 81.0)",
         (_table_b(), _students_b(), _COURSES_B),
         pd.DataFrame({
             "student_id": [303, 301, 304, 302, 305],
             "name": ["Ayu", "Yoga", "Bima", "Zahra", "Dewi"],
             "program": ["Actuarial", "Actuarial", "Statistics", "Statistics", "Statistics"],
             "average": [81.0, 81.0, 79.0, 67.0, 53.5],
             "grade": ["AB", "AB", "B", "C", "D"]})),
        ("save_full_report(table_ties, students_ties, ['quiz'], path)"
         "  (Dina, Andi and Beni all have 80.0)",
         (_table_ties(), _students_ties(), ["quiz"]),
         pd.DataFrame({
             "student_id": [3, 2, 4, 1],
             "name": ["Cahya", "Andi", "Beni", "Dina"],
             "program": ["Data Science", "Informatics", "Unknown", "Unknown"],
             "average": [90.0, 80.0, 80.0, 80.0],
             "grade": ["A", "AB", "AB", "AB"]})),
    ]
    for label, args, expected in cases:
        if t.problem is not None:
            return
        _CHECK_FILE.unlink(missing_ok=True)
        t.case(label, save_full_report, args + (_CHECK_FILE,), expected)
        if t.problem is None:
            if not _CHECK_FILE.exists():
                t.fail(label, "no CSV file was written to `path`")
            else:
                t.expect(label + "  -> the CSV file itself", expected, pd.read_csv(_CHECK_FILE))


if __name__ == "__main__":
    checks = [
        (1, "make_course_table", make_course_table, _test_make_course_table, ()),
        (2, "course_summary", course_summary, _test_course_summary, ()),
        (3, "filter_students", filter_students, _test_filter_students, ()),
        (4, "top_students", top_students, _test_top_students, ()),
        (5, "fill_missing", fill_missing, _test_fill_missing, ("fillna",)),
        (6, "add_average_and_status", add_average_and_status, _test_add_average_and_status,
         ("np.where",)),
        (7, "grade_points", grade_points, _test_grade_points, ()),
        (8, "city_summary", city_summary, _test_city_summary, ("groupby",)),
        (9, "program_report (challenge)", program_report, _test_program_report,
         ("merge", "groupby")),
        (10, "save_full_report (challenge)", save_full_report, _test_save_full_report,
         ("merge", "to_csv")),
    ]

    print("=" * 45)
    print("  Topic 15 - pandas Exercises")
    print("=" * 45)
    score = 0
    for number, title, func, test, must_use in checks:
        score += _run(number, title, func, test, must_use)
    print("=" * 45)
    print(f"  Score: {score} / {len(checks)}")
    if score == len(checks):
        print("  All exercises passed. Push it to GitHub!")
    print("=" * 45)

    _CHECK_FILE.unlink(missing_ok=True)
