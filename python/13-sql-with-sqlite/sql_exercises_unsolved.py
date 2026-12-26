"""
Topic 13 - SQL with SQLite Exercises (UNSOLVED)
Topik 13 - Latihan SQL dengan SQLite (BELUM DIKERJAKAN)
========================================================
EN - How to use:
    1. Replace every `pass` with your own code. Every function gets `conn`
       (an open campus database) and returns the result of YOUR SQL.
    2. Run:  python sql_exercises_unsolved.py
    3. The checker at the bottom builds a fresh campus database for every
       exercise and checks what your functions return.
       [TODO] = not started, [FAIL] = wrong answer, [PASS] = correct,
       [RULE] = right answer, but a rule is broken (? placeholders,
                no loops, a required SQL keyword...)

ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Setiap fungsi menerima
       `conn` (database kampus yang sudah terbuka) dan mengembalikan hasil
       SQL buatanMU.
    2. Jalankan:  python sql_exercises_unsolved.py
    3. Checker di bagian bawah membuat database kampus yang baru untuk
       setiap soal lalu mengecek nilai yang dikembalikan fungsimu.
       [TODO] = belum dikerjakan, [FAIL] = jawaban salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar (placeholder ?,
                tanpa loop, kata kunci SQL yang diwajibkan...)

Rules / Aturan:
    - Only use Topic 01-13 material.
      Hanya pakai materi Topik 01-13.
    - Values from the parameters go into the SQL with ? placeholders and a
      tuple. Never build SQL with an f-string, .format() or + ([RULE]).
      Nilai dari parameter masuk ke SQL lewat placeholder ? dan sebuah
      tuple. Jangan menyusun SQL dengan f-string, .format() atau + ([RULE]).
    - Exercises with GROUP BY or JOIN: let SQL do the work. No for/while
      loops in those functions ([RULE]).
      Soal dengan GROUP BY atau JOIN: biarkan SQL yang bekerja. Tidak boleh
      ada loop for/while di fungsi-fungsi itu ([RULE]).
    - Use the `conn` you get. Don't connect or close inside a function.
      Changes (UPDATE, INSERT, DELETE) must be saved with conn.commit().
      Pakai `conn` yang diberikan. Jangan connect atau close di dalam
      fungsi. Perubahan (UPDATE, INSERT, DELETE) harus disimpan dengan
      conn.commit().
    - NO HARDCODING: every result must come from a query.
      JANGAN HARDCODE: setiap hasil harus berasal dari query.
    - Only edit the function bodies. Do not change create_campus_db() or
      the checker.
      Ubah hanya isi fungsi. Jangan ubah create_campus_db() maupun checker.

Self-check / Cek sendiri:
    The checker calls every function with different parameters, then
    CHANGES the data (new students, new scores, new courses) and calls it
    again, so a hardcoded answer fails. You can also test a function
    yourself at the very bottom of the file, e.g.
        conn = create_campus_db()
        print(students_from_city(conn, "Surabaya"))
    Checker memanggil setiap fungsi dengan parameter berbeda, lalu MENGUBAH
    datanya (mahasiswa baru, nilai baru, mata kuliah baru) dan memanggilnya
    lagi, jadi jawaban hardcode pasti gagal. Kamu juga bisa mencoba
    fungsimu sendiri di paling bawah file, seperti contoh di atas.
"""

import sqlite3


# ---------------------------------------------------------------------------
# GIVEN - the campus database (do not edit) / database kampus (jangan diubah)
# EN: The same tables and data as in sql_basics.py:
# ID: Tabel dan data yang sama seperti di sql_basics.py:
#
#   students                                      courses
#   id | name           | entry_year | city       id | name                 | credits
#    1 | Ani Wijaya     | 2024       | Surabaya    1 | Algorithms           | 3
#    2 | Budi Santoso   | 2024       | Sidoarjo    2 | Discrete Mathematics | 3
#    3 | Citra Lestari  | 2023       | Malang      3 | English              | 2
#    4 | Dimas Pratama  | 2023       | Surabaya    4 | Pancasila            | 2
#    5 | Eka Putri      | 2025       | Gresik      5 | Calculus             | 3
#    6 | Excell         | 2025       | Surabaya
#    7 | Fajar Nugroho  | 2025       | Sidoarjo
#
#   enrollments (student_id, course_id, score), shown as a grid:
#   EN: "-" = not enrolled (no row), NULL = enrolled, but not graded yet
#   ID: "-" = tidak mengambil (tidak ada baris), NULL = mengambil, tapi belum dinilai
#
#                       Algorithms  Discrete M.  English  Pancasila  Calculus
#                          (1)          (2)        (3)       (4)        (5)
#    1 Ani Wijaya           88           92         85        90         -
#    2 Budi Santoso         72           65         80        78         -
#    3 Citra Lestari        95           58         90         -         -
#    4 Dimas Pratama        45           52         60        70         -
#    5 Eka Putri            80            -         68        85         -
#    6 Excell               93           84         77       NULL        -
#    7 Fajar Nugroho         -            -          -         -         -
#
#   EN: 22 enrollment rows. Fajar has no enrollments, nobody takes Calculus.
#   ID: 22 baris enrollment. Fajar belum mengambil apa pun, Calculus tidak
#       diambil siapa pun.
# ---------------------------------------------------------------------------
def create_campus_db():
    """
    EN: Build the campus database in memory and return the connection.
        The checker calls it again for EVERY exercise, so every exercise
        starts with exactly this data.
    ID: Membuat database kampus di memori lalu mengembalikan koneksinya.
        Checker memanggilnya lagi untuk SETIAP soal, jadi setiap soal
        dimulai dengan data persis seperti ini.
    """
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            entry_year INTEGER NOT NULL,
            city TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE courses (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            credits INTEGER NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE enrollments (
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            score INTEGER
        )
    """)
    student_rows = [
        (1, "Ani Wijaya", 2024, "Surabaya"),
        (2, "Budi Santoso", 2024, "Sidoarjo"),
        (3, "Citra Lestari", 2023, "Malang"),
        (4, "Dimas Pratama", 2023, "Surabaya"),
        (5, "Eka Putri", 2025, "Gresik"),
        (6, "Excell", 2025, "Surabaya"),
        (7, "Fajar Nugroho", 2025, "Sidoarjo"),
    ]
    course_rows = [
        (1, "Algorithms", 3),
        (2, "Discrete Mathematics", 3),
        (3, "English", 2),
        (4, "Pancasila", 2),
        (5, "Calculus", 3),
    ]
    enrollment_rows = [
        (1, 1, 88), (1, 2, 92), (1, 3, 85), (1, 4, 90),
        (2, 1, 72), (2, 2, 65), (2, 3, 80), (2, 4, 78),
        (3, 1, 95), (3, 2, 58), (3, 3, 90),
        (4, 1, 45), (4, 2, 52), (4, 3, 60), (4, 4, 70),
        (5, 1, 80), (5, 3, 68), (5, 4, 85),
        (6, 1, 93), (6, 2, 84), (6, 3, 77), (6, 4, None),
    ]
    cursor.executemany("""
        INSERT INTO students (id, name, entry_year, city)
        VALUES (?, ?, ?, ?)
    """, student_rows)
    cursor.executemany("""
        INSERT INTO courses (id, name, credits)
        VALUES (?, ?, ?)
    """, course_rows)
    cursor.executemany("""
        INSERT INTO enrollments (student_id, course_id, score)
        VALUES (?, ?, ?)
    """, enrollment_rows)
    conn.commit()
    return conn


# ---------------------------------------------------------------------------
# HOW EVERY FUNCTION WORKS / CARA KERJA SETIAP FUNGSI
# EN: The same small recipe every time (Python only sends the SQL and
#     returns the answer; the real work is the SQL):
# ID: Resep kecil yang sama setiap kali (Python hanya mengirim SQL dan
#     mengembalikan jawabannya; pekerjaan utamanya ada di SQL):
#
#     def students_from_city(conn, city):
#         cursor = conn.cursor()
#         sql = """
#             SELECT ...
#             FROM ...
#             WHERE city = ?
#             ORDER BY ...
#         """
#         cursor.execute(sql, (city,))      # (city,) = a tuple with ONE item / tuple berisi SATU item
#         return cursor.fetchall()          # list of tuples / list berisi tuple
#
#     One value instead of a list / Satu nilai, bukan list:
#         return cursor.fetchone()[0]       # fetchone() gives (3,) -> [0] gives 3
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def students_from_city(conn, city):
    """
    Exercise 1 / Soal 1: Students from one city.
    EN: Return the name and entry_year of every student whose city is
        `city`, sorted by name (A-Z). Put the city into the SQL with a ?
        placeholder. Return cursor.fetchall(): a list of tuples
        (name, entry_year).
    ID: Kembalikan name dan entry_year setiap mahasiswa yang city-nya
        `city`, urut berdasarkan name (A-Z). Masukkan kotanya ke SQL lewat
        placeholder ?. Kembalikan cursor.fetchall(): list berisi tuple
        (name, entry_year).
    Examples / Contoh:
        students_from_city(conn, "Surabaya")
            -> [('Ani Wijaya', 2024), ('Dimas Pratama', 2023), ('Excell', 2025)]
        students_from_city(conn, "Jakarta")   -> []
    """
    pass


def count_students(conn, entry_year):
    """
    Exercise 2 / Soal 2: How many students entered in one year?
    EN: Return the number of students whose entry_year is `entry_year`,
        as ONE int. Let SQL count with COUNT(*) (don't count in Python).
        fetchone() gives a tuple like (3,), so take item [0].
    ID: Kembalikan jumlah mahasiswa yang entry_year-nya `entry_year`,
        sebagai SATU int. Biarkan SQL yang menghitung dengan COUNT(*)
        (jangan dihitung di Python). fetchone() memberikan tuple seperti
        (3,), jadi ambil item [0].
    Examples / Contoh:
        count_students(conn, 2025)  -> 3
        count_students(conn, 2030)  -> 0
    """
    pass


def search_students(conn, pattern, first_year, last_year):
    """
    Exercise 3 / Soal 3: Search with LIKE and BETWEEN.
    EN: Return (name, city) of the students whose name matches the LIKE
        `pattern` AND whose entry_year is BETWEEN first_year and last_year
        (both included), sorted by name. The caller gives the whole
        pattern, e.g. "E%" (starts with E) or "%a" (ends with a), so just
        pass it with ?. (In SQLite, LIKE ignores upper/lower case for A-Z.)
    ID: Kembalikan (name, city) mahasiswa yang name-nya cocok dengan pola
        LIKE `pattern` DAN entry_year-nya BETWEEN first_year dan last_year
        (keduanya ikut), urut berdasarkan name. Pemanggil sudah memberikan
        pola lengkapnya, misalnya "E%" (diawali E) atau "%a" (diakhiri a),
        jadi cukup kirim lewat ?. (Di SQLite, LIKE tidak membedakan huruf
        besar/kecil untuk A-Z.)
    Examples / Contoh:
        search_students(conn, "E%", 2023, 2025)
            -> [('Eka Putri', 'Gresik'), ('Excell', 'Surabaya')]
        search_students(conn, "%a", 2023, 2025)
            -> [('Ani Wijaya', 'Surabaya'), ('Dimas Pratama', 'Surabaya')]
        search_students(conn, "E%", 2023, 2024)   -> []
    """
    pass


def update_score(conn, student_id, course_id, new_score):
    """
    Exercise 4 / Soal 4: Change one score.
    EN: Set the score of ONE enrollment (the row with this student_id AND
        this course_id) to new_score, and save it with conn.commit().
        Then SELECT that row again and return it with fetchone(): a tuple
        (student_id, course_id, score), or None if the student is not
        enrolled in that course (then nothing changes).
    ID: Ubah score SATU enrollment (baris dengan student_id INI dan
        course_id INI) menjadi new_score, lalu simpan dengan conn.commit().
        Setelah itu SELECT baris itu lagi dan kembalikan dengan fetchone():
        tuple (student_id, course_id, score), atau None kalau mahasiswa itu
        tidak mengambil mata kuliah tersebut (maka tidak ada yang berubah).
    Examples / Contoh:
        update_score(conn, 6, 4, 81)  -> (6, 4, 81)   (Excell, Pancasila: was NULL / tadinya NULL)
        update_score(conn, 7, 1, 90)  -> None         (no such row / barisnya tidak ada)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def course_stats(conn):
    """
    Exercise 5 / Soal 5: Statistics per course with GROUP BY.
    EN: Use only the enrollments table. Return one row per course_id,
        sorted by course_id:
            (course_id, graded, lowest, highest, average)
        graded   = how many scores are NOT NULL. COUNT(score) skips NULL,
                   COUNT(*) counts every row.
        lowest   = MIN(score), highest = MAX(score)
        average  = AVG(score) rounded to 2 decimals with ROUND(..., 2)
        MIN, MAX and AVG ignore NULL automatically.
    ID: Pakai tabel enrollments saja. Kembalikan satu baris per course_id,
        urut berdasarkan course_id:
            (course_id, graded, lowest, highest, average)
        graded   = berapa nilai yang TIDAK NULL. COUNT(score) melewati NULL,
                   COUNT(*) menghitung semua baris.
        lowest   = MIN(score), highest = MAX(score)
        average  = AVG(score) dibulatkan 2 desimal dengan ROUND(..., 2)
        MIN, MAX dan AVG otomatis mengabaikan NULL.
    Examples / Contoh:
        course_stats(conn)
            -> [(1, 6, 45, 95, 78.83), (2, 5, 52, 92, 70.2),
                (3, 6, 60, 90, 76.67), (4, 4, 70, 90, 80.75)]
    """
    pass


def scores_of_student(conn, name):
    """
    Exercise 6 / Soal 6: All scores of one student with INNER JOIN.
    EN: Return (course name, credits, score) for every course that the
        student called `name` is enrolled in, sorted by course name.
        You need 3 tables: students (the name), enrollments (the score) and
        courses (course name and credits), joined with JOIN ... ON ...
        Both students and courses have a column called `name`, so write
        students.name and courses.name (or use short aliases s and c).
        A NULL score comes back to Python as None.
    ID: Kembalikan (nama mata kuliah, credits, score) untuk setiap mata
        kuliah yang diambil mahasiswa bernama `name`, urut berdasarkan nama
        mata kuliah. Butuh 3 tabel: students (nama), enrollments (nilai) dan
        courses (nama mata kuliah dan credits), digabung dengan JOIN ... ON ...
        Tabel students dan courses sama-sama punya kolom `name`, jadi tulis
        students.name dan courses.name (atau pakai alias pendek s dan c).
        Nilai NULL sampai di Python sebagai None.
    Examples / Contoh:
        scores_of_student(conn, "Excell")
            -> [('Algorithms', 3, 93), ('Discrete Mathematics', 3, 84),
                ('English', 2, 77), ('Pancasila', 2, None)]
        scores_of_student(conn, "Fajar Nugroho")   -> []
    """
    pass


def top_students(conn, minimum, n):
    """
    Exercise 7 / Soal 7: Best students with GROUP BY + HAVING + LIMIT.
    EN: Return (name, average) for the students whose average score is at
        least `minimum`. average = AVG(score) rounded to 2 decimals (NULL
        scores are ignored). Highest average first; the same average ->
        by name A-Z. Return at most n rows.
        Steps: JOIN students and enrollments, GROUP BY the student,
        keep the groups with HAVING, then ORDER BY and LIMIT.
    ID: Kembalikan (name, average) mahasiswa yang rata-rata nilainya
        minimal `minimum`. average = AVG(score) dibulatkan 2 desimal (nilai
        NULL diabaikan). Rata-rata tertinggi di depan; rata-rata sama ->
        urut nama A-Z. Kembalikan paling banyak n baris.
        Langkah: JOIN students dan enrollments, GROUP BY per mahasiswa,
        saring kelompoknya dengan HAVING, lalu ORDER BY dan LIMIT.
    Examples / Contoh:
        top_students(conn, 80, 10)
            -> [('Ani Wijaya', 88.75), ('Excell', 84.67), ('Citra Lestari', 81.0)]
        top_students(conn, 70, 2)
            -> [('Ani Wijaya', 88.75), ('Excell', 84.67)]
    """
    pass


def replace_enrollments(conn, student_id, course_scores):
    """
    Exercise 8 / Soal 8: A new study plan (KRS) with DELETE + executemany.
    EN: The student changed their KRS. Replace ALL their enrollments:
        1. DELETE every enrollment row of student_id.
        2. INSERT the new rows with ONE executemany() call.
           course_scores is a list of (course_id, score) tuples (score may
           be None = not graded yet). Build the rows
           (student_id, course_id, score) first with a list comprehension.
        3. Save with conn.commit().
        4. Return how many enrollments the student has now (COUNT).
    ID: Mahasiswa itu mengganti KRS-nya. Ganti SEMUA enrollment-nya:
        1. DELETE semua baris enrollment milik student_id.
        2. INSERT baris-baris baru dengan SATU panggilan executemany().
           course_scores adalah list berisi tuple (course_id, score) (score
           boleh None = belum dinilai). Susun dulu baris-barisnya
           (student_id, course_id, score) dengan list comprehension.
        3. Simpan dengan conn.commit().
        4. Kembalikan jumlah enrollment mahasiswa itu sekarang (COUNT).
    Examples / Contoh:
        replace_enrollments(conn, 7, [(1, 70), (3, None)])  -> 2
            (Fajar: Algorithms 70, English NULL)
        replace_enrollments(conn, 5, [])                    -> 0
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def grade_report(conn, course_name):
    """
    Exercise 9 / Soal 9 (Challenge): Letter grades with CASE WHEN.
    EN: Return (student name, score, letter) for every student enrolled in
        the course called course_name. Make `letter` in SQL with CASE WHEN,
        on the UNAIR scale:
            NULL -> 'Not graded'   (check this FIRST: score >= 85 is not
                                    true for NULL, so NULL would fall to ELSE)
            >= 85 'A'   >= 80 'AB'   >= 75 'B'   >= 70 'BC'
            >= 65 'C'   >= 50 'D'    otherwise 'E'
        Sort by score (highest first), then by name A-Z.
        (SQLite puts NULL last when sorting with DESC.)
    ID: Kembalikan (nama mahasiswa, score, huruf) untuk setiap mahasiswa
        yang mengambil mata kuliah bernama course_name. Buat `letter` di SQL
        dengan CASE WHEN memakai skala UNAIR di atas. NULL -> 'Not graded'
        (cek ini PALING AWAL: score >= 85 tidak bernilai benar untuk NULL,
        jadi NULL akan jatuh ke ELSE).
        Urutkan berdasarkan score (tertinggi dulu), lalu nama A-Z.
        (SQLite menaruh NULL di akhir saat diurutkan dengan DESC.)
    Examples / Contoh:
        grade_report(conn, "Pancasila")
            -> [('Ani Wijaya', 90, 'A'), ('Eka Putri', 85, 'A'),
                ('Budi Santoso', 78, 'B'), ('Dimas Pratama', 70, 'BC'),
                ('Excell', None, 'Not graded')]
        grade_report(conn, "Calculus")   -> []
    """
    pass


def course_overview(conn):
    """
    Exercise 10 / Soal 10 (Challenge): Every course with LEFT JOIN.
    EN: Return (course name, credits, students, average) for EVERY course,
        also the courses nobody takes:
            students = how many students are enrolled (graded or not)
            average  = ROUND(AVG(score), 2), or None if there is no score
        Sort by students (most first), then by course name A-Z.
        Use courses LEFT JOIN enrollments. Careful: COUNT(*) gives 1 for a
        course without enrollments (LEFT JOIN keeps one row full of NULL),
        but COUNT(enrollments.student_id) gives 0.
    ID: Kembalikan (nama mata kuliah, credits, students, average) untuk
        SEMUA mata kuliah, termasuk yang tidak diambil siapa pun:
            students = berapa mahasiswa yang mengambil (sudah dinilai atau belum)
            average  = ROUND(AVG(score), 2), atau None kalau belum ada nilai
        Urutkan berdasarkan students (terbanyak dulu), lalu nama mata
        kuliah A-Z. Pakai courses LEFT JOIN enrollments. Hati-hati:
        COUNT(*) memberi 1 untuk mata kuliah tanpa enrollment (LEFT JOIN
        menyisakan satu baris berisi NULL), sedangkan
        COUNT(enrollments.student_id) memberi 0.
    Examples / Contoh:
        course_overview(conn)
            -> [('Algorithms', 3, 6, 78.83), ('English', 2, 6, 76.67),
                ('Discrete Mathematics', 3, 5, 70.2), ('Pancasila', 2, 5, 80.75),
                ('Calculus', 3, 0, None)]
    """
    pass


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
# ---------------------------------------------------------------------------
import ctypes
import faulthandler
import inspect
import os
import sys
import re
import threading
import traceback


def _line(error):
    """The line of your own code that crashed, or nothing if it crashed somewhere else."""
    steps = traceback.extract_tb(error.__traceback__)
    mine = [step for step in steps if step.filename == _line.__code__.co_filename and step.lineno < _line.__code__.co_firstlineno]
    return f"\n         line {mine[-1].lineno}: {mine[-1].line}" if mine else ""


class _Endless(BaseException):
    """Stops an answer that runs for too long."""


_SECONDS = [5]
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
    """The code of a function after its docstring, without # comments."""
    try:
        source = inspect.getsource(func)
    except (OSError, TypeError):
        return ""
    if func.__doc__ is not None and '"""' in source:
        start = source.find('"""')
        source = source[source.find('"""', start + 3) + 3:]
    else:
        source = source.split("\n", 1)[-1]
    lines = []
    for line in source.split("\n"):
        lines.append(line.split("#")[0])
    return "\n".join(lines)


def _is_todo(funcs):
    for func in funcs:
        if _body(func).strip() != "pass":
            return False
    return True


def _same(expected, got):
    if type(expected) == list or type(expected) == tuple:
        if type(got) != type(expected) or len(got) != len(expected):
            return False
        for expected_item, got_item in zip(expected, got):
            if not _same(expected_item, got_item):
                return False
        return True
    if type(expected) == float or type(got) == float:
        if type(got) != int and type(got) != float:
            return False
        if type(expected) != int and type(expected) != float:
            return False
        return abs(expected - got) < 0.001
    if type(expected) == int and type(got) != int:
        return False
    return expected == got


class _Tester:
    """Compares values right away and remembers the FIRST mismatch."""

    def __init__(self):
        self.problem = None

    def expect(self, label, expected, got):
        if self.problem is None and not _same(expected, got):
            self.problem = (label, repr(expected), repr(got))


_FSTRING = re.compile(r"(?<![\w])[rR]?[fF][rR]?[\"']")
_PLUS_JOIN = re.compile(r"[\"']\s*\+|\+\s*[\"']|\+\s*str\(")
_LOOP = re.compile(r"\b(for|while)\b")


def _rule_problem(func, rule):
    """None if the rule is kept, otherwise the text for the [RULE] line."""
    code = _body(func)
    if rule == "?":
        if "?" not in code:
            return "must put the values into the SQL with ? placeholders"
        if _FSTRING.search(code) or ".format(" in code or _PLUS_JOIN.search(code):
            return "must not build the SQL with an f-string, .format() or + (use ? and a tuple)"
        return None
    if rule == "no loop":
        if _LOOP.search(code):
            return "must let SQL do the work: no for/while loops here"
        return None
    squeezed = "".join(code.lower().split())
    if rule.lower().replace(" ", "") not in squeezed:
        return f"must use `{rule}`"
    return None


def _packing(expected, got):
    """A hint if only the type is wrong. Both are repr() texts."""
    if got[:1] in ("'", '"') and got[1:-1] == expected:
        return "Right value, but it is text: no str(), no quotes. / Nilainya benar, tapi berupa teks: tanpa str(), tanpa tanda kutip."
    if expected[:1] in ("'", '"') and expected[1:-1] == got:
        return "Right value, but it must be text: str(...) / Nilainya benar, tapi harus berupa teks: str(...)"
    if got[:1] in ("[", "(") or expected[:1] in ("[", "("):
        bare = [text.replace(",)", ")").translate(str.maketrans("", "", "[]()")) for text in (expected, got)]
        if bare[0] == bare[1]:
            return ("Right values, wrong brackets: [ ] is a list, ( ) a tuple, and [0] takes out the first value. / "
                    "Nilainya benar, kurungnya yang salah: [ ] itu list, ( ) itu tuple, dan [0] mengambil nilai pertama.")
    return ""


def _run(number, title, funcs, test, rules=()):
    if _is_todo(funcs):
        print(f"[TODO] Exercise {number:>2}: {title}")
        return 0
    tester, finished = _Tester(), _watch(f"Exercise {number:>2}: {title}")
    crash = None
    try:
        test(tester)
    except _Endless as error:
        crash = _TOO_LONG + _line(error)
    except Exception as error:
        crash = f"{type(error).__name__}: {error}{_line(error)}"
    finally:
        finished.set()
        faulthandler.cancel_dump_traceback_later()
    if tester.problem is not None:
        label, expected, got = tester.problem
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         check:    {label}")
        print(f"         expected: {expected}")
        print(f"         got:      {got}")
        if str(got) == "None" and str(expected) != "None":
            print("         Did you forget `return`? / Lupa `return`?")
        elif _packing(expected, got):
            print(f"         {_packing(expected, got)}")
        return 0
    if crash is not None:
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         crashed:  {crash}")
        return 0
    for func, rule in rules:
        problem = _rule_problem(func, rule)
        if problem is not None:
            print(f"[RULE] Exercise {number:>2}: {title} - correct, but {func.__name__} {problem}")
            return 0
    print(f"[PASS] Exercise {number:>2}: {title}")
    return 1


def _sql(conn, sql, params=()):
    """The checker's own query: changes the data or looks inside the tables."""
    cursor = conn.cursor()
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.commit()
    return rows


def _committed(conn):
    if conn.in_transaction:
        return "NOT committed (call conn.commit())"
    return "committed"


def _add_student(conn, student_id, name, entry_year, city):
    _sql(conn, "INSERT INTO students (id, name, entry_year, city) VALUES (?, ?, ?, ?)",
         (student_id, name, entry_year, city))


def _add_score(conn, student_id, course_id, score):
    _sql(conn, "INSERT INTO enrollments (student_id, course_id, score) VALUES (?, ?, ?)",
         (student_id, course_id, score))


def _set_score(conn, student_id, course_id, score):
    _sql(conn, "UPDATE enrollments SET score = ? WHERE student_id = ? AND course_id = ?",
         (score, student_id, course_id))


def _rows_of(conn, student_id):
    return _sql(conn, "SELECT course_id, score FROM enrollments WHERE student_id = ? "
                      "ORDER BY course_id", (student_id,))


def _total_rows(conn):
    return _sql(conn, "SELECT COUNT(*) FROM enrollments")[0][0]


def _test_from_city(t):
    conn = create_campus_db()
    t.expect("students_from_city(conn, 'Surabaya')",
             [("Ani Wijaya", 2024), ("Dimas Pratama", 2023), ("Excell", 2025)],
             students_from_city(conn, "Surabaya"))
    t.expect("students_from_city(conn, 'Sidoarjo')",
             [("Budi Santoso", 2024), ("Fajar Nugroho", 2025)],
             students_from_city(conn, "Sidoarjo"))
    t.expect("students_from_city(conn, 'Gresik')", [("Eka Putri", 2025)],
             students_from_city(conn, "Gresik"))
    t.expect("students_from_city(conn, 'Jakarta')", [], students_from_city(conn, "Jakarta"))
    _add_student(conn, 8, "Agus Setiawan", 2026, "Surabaya")
    _sql(conn, "UPDATE students SET city = 'Malang' WHERE id = 4")
    t.expect("students_from_city(conn, 'Surabaya') after adding Agus Setiawan "
             "and moving Dimas to Malang",
             [("Agus Setiawan", 2026), ("Ani Wijaya", 2024), ("Excell", 2025)],
             students_from_city(conn, "Surabaya"))
    t.expect("students_from_city(conn, 'Malang') after moving Dimas to Malang",
             [("Citra Lestari", 2023), ("Dimas Pratama", 2023)],
             students_from_city(conn, "Malang"))


def _test_count(t):
    conn = create_campus_db()
    t.expect("count_students(conn, 2025)", 3, count_students(conn, 2025))
    t.expect("count_students(conn, 2024)", 2, count_students(conn, 2024))
    t.expect("count_students(conn, 2023)", 2, count_students(conn, 2023))
    t.expect("count_students(conn, 2030)", 0, count_students(conn, 2030))
    _add_student(conn, 8, "Agus Setiawan", 2026, "Surabaya")
    _add_student(conn, 9, "Hana Safitri", 2026, "Gresik")
    _sql(conn, "DELETE FROM students WHERE id = 7")
    t.expect("count_students(conn, 2026) after adding 2 students of 2026", 2,
             count_students(conn, 2026))
    t.expect("count_students(conn, 2025) after deleting Fajar Nugroho", 2,
             count_students(conn, 2025))


def _test_search(t):
    conn = create_campus_db()
    t.expect("search_students(conn, 'E%', 2023, 2025)",
             [("Eka Putri", "Gresik"), ("Excell", "Surabaya")],
             search_students(conn, "E%", 2023, 2025))
    t.expect("search_students(conn, '%a', 2023, 2025)",
             [("Ani Wijaya", "Surabaya"), ("Dimas Pratama", "Surabaya")],
             search_students(conn, "%a", 2023, 2025))
    t.expect("search_students(conn, 'E%', 2023, 2024)", [],
             search_students(conn, "E%", 2023, 2024))
    t.expect("search_students(conn, '%', 2023, 2024)  (both years included)",
             [("Ani Wijaya", "Surabaya"), ("Budi Santoso", "Sidoarjo"),
              ("Citra Lestari", "Malang"), ("Dimas Pratama", "Surabaya")],
             search_students(conn, "%", 2023, 2024))
    t.expect("search_students(conn, '%i%', 2024, 2024)",
             [("Ani Wijaya", "Surabaya"), ("Budi Santoso", "Sidoarjo")],
             search_students(conn, "%i%", 2024, 2024))
    _add_student(conn, 8, "Eko Prasetyo", 2024, "Gresik")
    t.expect("search_students(conn, 'E%', 2023, 2025) after adding Eko Prasetyo (2024)",
             [("Eka Putri", "Gresik"), ("Eko Prasetyo", "Gresik"), ("Excell", "Surabaya")],
             search_students(conn, "E%", 2023, 2025))
    t.expect("search_students(conn, 'E%', 2024, 2024) after adding Eko Prasetyo",
             [("Eko Prasetyo", "Gresik")], search_students(conn, "E%", 2024, 2024))


def _test_update(t):
    conn = create_campus_db()
    t.expect("update_score(conn, 6, 4, 81)", (6, 4, 81), update_score(conn, 6, 4, 81))
    t.expect("after update_score(conn, 6, 4, 81): saved?", "committed", _committed(conn))
    t.expect("Excell's Pancasila score inside the table", [(81,)],
             _sql(conn, "SELECT score FROM enrollments WHERE student_id = 6 AND course_id = 4"))
    t.expect("Excell's other scores must not change", [(1, 93), (2, 84), (3, 77), (4, 81)],
             _rows_of(conn, 6))
    t.expect("Ani's Pancasila score must not change", [(1, 88), (2, 92), (3, 85), (4, 90)],
             _rows_of(conn, 1))
    t.expect("update_score(conn, 2, 2, 70)", (2, 2, 70), update_score(conn, 2, 2, 70))
    t.expect("Budi's scores after update_score(conn, 2, 2, 70)",
             [(1, 72), (2, 70), (3, 80), (4, 78)], _rows_of(conn, 2))
    t.expect("update_score(conn, 7, 1, 90)  (Fajar is not enrolled)", None,
             update_score(conn, 7, 1, 90))
    t.expect("number of enrollment rows after updating a missing row", 22, _total_rows(conn))
    _add_score(conn, 7, 5, None)
    t.expect("update_score(conn, 7, 5, 66) after enrolling Fajar in Calculus", (7, 5, 66),
             update_score(conn, 7, 5, 66))
    t.expect("after update_score(conn, 7, 5, 66): saved?", "committed", _committed(conn))
    t.expect("Fajar's scores inside the table", [(5, 66)], _rows_of(conn, 7))


def _test_course_stats(t):
    conn = create_campus_db()
    t.expect("course_stats(conn)",
             [(1, 6, 45, 95, 78.83), (2, 5, 52, 92, 70.2),
              (3, 6, 60, 90, 76.67), (4, 4, 70, 90, 80.75)],
             course_stats(conn))
    _set_score(conn, 6, 4, 95)
    _add_score(conn, 7, 1, 40)
    _add_score(conn, 7, 5, None)
    t.expect("course_stats(conn) after Excell's Pancasila = 95, Fajar Algorithms 40, "
             "Fajar Calculus NULL",
             [(1, 7, 40, 95, 73.29), (2, 5, 52, 92, 70.2), (3, 6, 60, 90, 76.67),
              (4, 5, 70, 95, 83.6), (5, 0, None, None, None)],
             course_stats(conn))


def _test_scores_of_student(t):
    conn = create_campus_db()
    t.expect("scores_of_student(conn, 'Excell')",
             [("Algorithms", 3, 93), ("Discrete Mathematics", 3, 84),
              ("English", 2, 77), ("Pancasila", 2, None)],
             scores_of_student(conn, "Excell"))
    t.expect("scores_of_student(conn, 'Citra Lestari')",
             [("Algorithms", 3, 95), ("Discrete Mathematics", 3, 58), ("English", 2, 90)],
             scores_of_student(conn, "Citra Lestari"))
    t.expect("scores_of_student(conn, 'Fajar Nugroho')", [],
             scores_of_student(conn, "Fajar Nugroho"))
    t.expect("scores_of_student(conn, 'Nobody')", [], scores_of_student(conn, "Nobody"))
    _add_score(conn, 7, 5, 81)
    _add_score(conn, 7, 4, 66)
    _sql(conn, "UPDATE courses SET credits = 4 WHERE id = 1")
    t.expect("scores_of_student(conn, 'Fajar Nugroho') after enrolling him in "
             "Calculus (81) and Pancasila (66)",
             [("Calculus", 3, 81), ("Pancasila", 2, 66)],
             scores_of_student(conn, "Fajar Nugroho"))
    t.expect("scores_of_student(conn, 'Excell') after Algorithms becomes 4 credits",
             [("Algorithms", 4, 93), ("Discrete Mathematics", 3, 84),
              ("English", 2, 77), ("Pancasila", 2, None)],
             scores_of_student(conn, "Excell"))


def _test_top_students(t):
    conn = create_campus_db()
    t.expect("top_students(conn, 80, 10)",
             [("Ani Wijaya", 88.75), ("Excell", 84.67), ("Citra Lestari", 81.0)],
             top_students(conn, 80, 10))
    t.expect("top_students(conn, 70, 2)",
             [("Ani Wijaya", 88.75), ("Excell", 84.67)],
             top_students(conn, 70, 2))
    t.expect("top_students(conn, 81, 10)  (81.0 counts as 'at least 81')",
             [("Ani Wijaya", 88.75), ("Excell", 84.67), ("Citra Lestari", 81.0)],
             top_students(conn, 81, 10))
    t.expect("top_students(conn, 0, 10)",
             [("Ani Wijaya", 88.75), ("Excell", 84.67), ("Citra Lestari", 81.0),
              ("Eka Putri", 77.67), ("Budi Santoso", 73.75), ("Dimas Pratama", 56.75)],
             top_students(conn, 0, 10))
    t.expect("top_students(conn, 95, 5)", [], top_students(conn, 95, 5))
    _add_student(conn, 8, "Gita Maharani", 2025, "Malang")
    _add_score(conn, 8, 1, 84)
    _add_score(conn, 8, 3, 78)
    _set_score(conn, 6, 4, 95)
    t.expect("top_students(conn, 80, 10) after Gita (average 81.0) joins and "
             "Excell's Pancasila = 95",
             [("Ani Wijaya", 88.75), ("Excell", 87.25), ("Citra Lestari", 81.0),
              ("Gita Maharani", 81.0)],
             top_students(conn, 80, 10))
    t.expect("top_students(conn, 81, 3) after the changes",
             [("Ani Wijaya", 88.75), ("Excell", 87.25), ("Citra Lestari", 81.0)],
             top_students(conn, 81, 3))


def _test_replace(t):
    conn = create_campus_db()
    t.expect("replace_enrollments(conn, 7, [(1, 70), (3, None)])", 2,
             replace_enrollments(conn, 7, [(1, 70), (3, None)]))
    t.expect("after replace_enrollments(conn, 7, ...): saved?", "committed", _committed(conn))
    t.expect("Fajar's rows inside the table", [(1, 70), (3, None)], _rows_of(conn, 7))
    t.expect("number of enrollment rows (22 + 2)", 24, _total_rows(conn))
    t.expect("replace_enrollments(conn, 3, [(2, 66), (4, 81), (5, 77)])", 3,
             replace_enrollments(conn, 3, [(2, 66), (4, 81), (5, 77)]))
    t.expect("Citra's rows inside the table (the old ones must be gone)",
             [(2, 66), (4, 81), (5, 77)], _rows_of(conn, 3))
    t.expect("Ani's rows must not change", [(1, 88), (2, 92), (3, 85), (4, 90)],
             _rows_of(conn, 1))
    t.expect("replace_enrollments(conn, 5, [])", 0, replace_enrollments(conn, 5, []))
    t.expect("Eka's rows inside the table", [], _rows_of(conn, 5))
    t.expect("number of enrollment rows (24 - 3)", 21, _total_rows(conn))
    _add_student(conn, 8, "Gita Maharani", 2025, "Malang")
    t.expect("replace_enrollments(conn, 8, [(5, 90), (2, 85), (1, None)]) for a new student", 3,
             replace_enrollments(conn, 8, [(5, 90), (2, 85), (1, None)]))
    t.expect("after replace_enrollments(conn, 8, ...): saved?", "committed", _committed(conn))
    t.expect("Gita's rows inside the table", [(1, None), (2, 85), (5, 90)], _rows_of(conn, 8))


def _test_grade_report(t):
    conn = create_campus_db()
    t.expect("grade_report(conn, 'Pancasila')",
             [("Ani Wijaya", 90, "A"), ("Eka Putri", 85, "A"), ("Budi Santoso", 78, "B"),
              ("Dimas Pratama", 70, "BC"), ("Excell", None, "Not graded")],
             grade_report(conn, "Pancasila"))
    t.expect("grade_report(conn, 'Discrete Mathematics')",
             [("Ani Wijaya", 92, "A"), ("Excell", 84, "AB"), ("Budi Santoso", 65, "C"),
              ("Citra Lestari", 58, "D"), ("Dimas Pratama", 52, "D")],
             grade_report(conn, "Discrete Mathematics"))
    t.expect("grade_report(conn, 'Algorithms')",
             [("Citra Lestari", 95, "A"), ("Excell", 93, "A"), ("Ani Wijaya", 88, "A"),
              ("Eka Putri", 80, "AB"), ("Budi Santoso", 72, "BC"), ("Dimas Pratama", 45, "E")],
             grade_report(conn, "Algorithms"))
    t.expect("grade_report(conn, 'Calculus')", [], grade_report(conn, "Calculus"))
    _add_student(conn, 8, "Agus Setiawan", 2026, "Surabaya")
    for student_id, score in [(1, 85), (2, 80), (3, 75), (4, 49), (5, 65),
                              (6, 70), (7, 50), (8, 80)]:
        _add_score(conn, student_id, 5, score)
    t.expect("grade_report(conn, 'Calculus') after adding 8 Calculus scores",
             [("Ani Wijaya", 85, "A"), ("Agus Setiawan", 80, "AB"), ("Budi Santoso", 80, "AB"),
              ("Citra Lestari", 75, "B"), ("Excell", 70, "BC"), ("Eka Putri", 65, "C"),
              ("Fajar Nugroho", 50, "D"), ("Dimas Pratama", 49, "E")],
             grade_report(conn, "Calculus"))
    _set_score(conn, 1, 4, 84)
    _set_score(conn, 2, 4, 79)
    _set_score(conn, 4, 4, 74)
    _set_score(conn, 5, 4, 69)
    t.expect("grade_report(conn, 'Pancasila') after changing 4 scores",
             [("Ani Wijaya", 84, "AB"), ("Budi Santoso", 79, "B"), ("Dimas Pratama", 74, "BC"),
              ("Eka Putri", 69, "C"), ("Excell", None, "Not graded")],
             grade_report(conn, "Pancasila"))


def _test_course_overview(t):
    conn = create_campus_db()
    t.expect("course_overview(conn)",
             [("Algorithms", 3, 6, 78.83), ("English", 2, 6, 76.67),
              ("Discrete Mathematics", 3, 5, 70.2), ("Pancasila", 2, 5, 80.75),
              ("Calculus", 3, 0, None)],
             course_overview(conn))
    _add_score(conn, 7, 5, 81)
    _add_score(conn, 1, 5, None)
    _sql(conn, "INSERT INTO courses (id, name, credits) VALUES (6, 'Statistics', 3)")
    _sql(conn, "INSERT INTO courses (id, name, credits) VALUES (7, 'Data Science', 3)")
    t.expect("course_overview(conn) after 2 Calculus enrollments (81 and NULL) "
             "and 2 new courses",
             [("Algorithms", 3, 6, 78.83), ("English", 2, 6, 76.67),
              ("Discrete Mathematics", 3, 5, 70.2), ("Pancasila", 2, 5, 80.75),
              ("Calculus", 3, 2, 81.0), ("Data Science", 3, 0, None),
              ("Statistics", 3, 0, None)],
             course_overview(conn))


if __name__ == "__main__":
    checks = [
        (1, "students_from_city", [students_from_city], _test_from_city,
         [(students_from_city, "?")]),
        (2, "count_students", [count_students], _test_count,
         [(count_students, "?"), (count_students, "COUNT(")]),
        (3, "search_students", [search_students], _test_search,
         [(search_students, "?")]),
        (4, "update_score", [update_score], _test_update,
         [(update_score, "?")]),
        (5, "course_stats", [course_stats], _test_course_stats,
         [(course_stats, "no loop"), (course_stats, "GROUP BY")]),
        (6, "scores_of_student", [scores_of_student], _test_scores_of_student,
         [(scores_of_student, "?"), (scores_of_student, "no loop"),
          (scores_of_student, "JOIN")]),
        (7, "top_students", [top_students], _test_top_students,
         [(top_students, "?"), (top_students, "no loop"), (top_students, "HAVING")]),
        (8, "replace_enrollments", [replace_enrollments], _test_replace,
         [(replace_enrollments, "?"), (replace_enrollments, "executemany(")]),
        (9, "grade_report (challenge)", [grade_report], _test_grade_report,
         [(grade_report, "?"), (grade_report, "no loop"), (grade_report, "CASE"),
          (grade_report, "JOIN")]),
        (10, "course_overview (challenge)", [course_overview], _test_course_overview,
         [(course_overview, "no loop"), (course_overview, "LEFT JOIN")]),
    ]

    print("=" * 45)
    print("  Topic 13 - SQL with SQLite Exercises")
    print("=" * 45)
    score = 0
    for number, title, funcs, test, rules in checks:
        score += _run(number, title, funcs, test, rules)
    print("=" * 45)
    print(f"  Score: {score} / {len(checks)}")
    if score == len(checks):
        print("  All exercises passed. Push it to GitHub!")
    print("=" * 45)
