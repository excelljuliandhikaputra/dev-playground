"""
Topic 34 - Database Design & Advanced SQL Exercises (UNSOLVED)
Topik 34 - Latihan Desain Database & SQL Lanjutan (BELUM DIKERJAKAN)
====================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python database_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python database_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use Topic 01-34 material. / Hanya pakai materi Topik 01-34.
    - Values go into SQL with ? and a tuple, never with an f-string.
      Nilai masuk ke SQL lewat ? dan tuple, jangan dengan f-string.
    - Exercises 3, 5, 6, 7, 9, 10: let SQL do the work, no loops.
      Soal 3, 5, 6, 7, 9, 10: biarkan SQL yang bekerja, tanpa loop.
    - Use the conn you get, don't close it. Changes must be saved (commit, or "with conn:").
      Pakai conn yang diberikan, jangan ditutup. Perubahan harus disimpan (commit, atau "with conn:").
    - Don't rename anything, don't edit SCHEMA, library() or the checker.
      Jangan ganti nama apa pun, jangan ubah SCHEMA, library(), atau checker.

Try a query / Coba sebuah query:
    conn = library()
    print(conn.execute("SELECT * FROM books").fetchall())

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as database_exercises_solved.py.
Simpan jawabanmu sebagai database_exercises_solved.py.
"""

import sqlite3


# ---------------------------------------------------------------------------
# GIVEN: a campus library / SUDAH JADI: perpustakaan kampus
# EN: books.copies = how many copies are on the shelf now. loans.return_date is NULL if the book isn't back yet.
# ID: books.copies = jumlah buku yang ada di rak sekarang. loans.return_date berisi NULL kalau bukunya belum kembali.
# ---------------------------------------------------------------------------
SCHEMA = """
CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE);
CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, category TEXT NOT NULL,
                    copies INTEGER NOT NULL CHECK (copies >= 0));
CREATE TABLE loans (id INTEGER PRIMARY KEY, member_id INTEGER NOT NULL REFERENCES members(id),
                    book_id INTEGER NOT NULL REFERENCES books(id), loan_date TEXT NOT NULL, return_date TEXT);
"""
MEMBERS = [("Ani", "ani@example.com"), ("Budi", "budi@example.com"), ("Citra", "citra@example.com"), ("Dimas", "dimas@example.com"),
           ("Eka", "eka@example.com")]
BOOKS = [("Python Dasar", "code", 2), ("SQL Praktis", "code", 0), ("Algoritma", "code", 1), ("Kalkulus", "math", 3),
         ("Aljabar Linier", "math", 1), ("Laskar Senja", "novel", 1)]
LOANS = [(1, 1, "2026-01-05", "2026-01-12"), (2, 1, "2026-01-20", "2026-02-15"), (1, 2, "2026-02-03", "2026-02-10"), (3, 4, "2026-02-11", None),
         (1, 1, "2026-02-25", "2026-03-20"), (4, 2, "2026-03-02", None), (2, 3, "2026-03-09", "2026-03-15"), (1, 4, "2026-04-01", None)]


def library(members=MEMBERS, books=BOOKS, loans=LOANS):
    """EN: A new library in memory. / ID: Perpustakaan baru di memori."""
    conn = sqlite3.connect(":memory:")
    conn.executescript(SCHEMA)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executemany("INSERT INTO members (name, email) VALUES (?, ?)", members)
    conn.executemany("INSERT INTO books (title, category, copies) VALUES (?, ?, ?)", books)
    conn.executemany("INSERT INTO loans (member_id, book_id, loan_date, return_date) VALUES (?, ?, ?, ?)", loans)
    conn.commit()
    return conn


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def create_canteen(conn):
    """
    Exercise 1 / Soal 1: Tables that protect themselves.
    EN: Create three tables. The checker then tries to insert bad rows, and your tables must refuse them.
            customers   id (primary key), name (never empty), phone (never empty, no doubles)
            dishes      id (primary key), name (never empty, no doubles), price (never empty, above 0)
            orders      id (primary key), customer_id and dish_id (never empty, must exist in the other
                        tables), day (never empty), amount (never empty, 1 if not given, above 0)
        "Never empty" = NOT NULL. Return nothing. The foreign keys are already switched on.
    ID: Buat tiga tabel seperti di atas. Setelah itu checker mencoba memasukkan baris yang salah, dan tabelmu
        harus menolaknya. "Never empty" = NOT NULL, "no doubles" = tidak boleh ganda, amount bernilai 1 kalau
        tidak diisi. Tidak mengembalikan apa pun. Foreign key sudah dinyalakan.
    """
    pass


def add_member(conn, name, email):
    """
    Exercise 2 / Soal 2: A new member, or a clear no.
    EN: Insert a new member, save it and return the new id. If the database refuses it (for example because the
        email already exists), return None and change nothing.
    ID: Masukkan anggota baru, simpan, dan kembalikan id barunya. Kalau database menolaknya (misalnya karena
        email-nya sudah ada), kembalikan None dan jangan mengubah apa pun.
    Examples / Contoh:
        add_member(library(), "Fajar", "fajar@example.com")   -> 6
        add_member(library(), "Ani B", "ani@example.com")     -> None
    """
    pass


def never_borrowed(conn):
    """
    Exercise 3 / Soal 3: Books that nobody wants.
    EN: Return a list with the titles of all books without any loan, A-Z.
    ID: Kembalikan list berisi judul semua buku yang tidak pernah dipinjam, A-Z.
    Example / Contoh:
        never_borrowed(library())   -> [('Aljabar Linier',), ('Laskar Senja',)]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def import_rows(conn, rows):
    """
    Exercise 4 / Soal 4: From one big table to three.
    EN: rows comes from a spreadsheet: a list of tuples (name, email, title, category, copies, loan_date,
        return_date). Every row is one loan. Put it into members, books and loans. A member (same email) and a
        book (same title) must be stored only once, also if it was already in the database. Save, and return a
        tuple with the number of rows in the three tables: (members, books, loans).
    ID: rows berasal dari sebuah spreadsheet: list berisi tuple (name, email, title, category, copies,
        loan_date, return_date). Setiap baris adalah satu peminjaman. Masukkan ke members, books, dan loans.
        Anggota (email sama) dan buku (judul sama) hanya boleh disimpan satu kali, juga kalau sudah ada di
        database. Simpan, lalu kembalikan tuple berisi jumlah baris ketiga tabel: (members, books, loans).
    """
    pass


def busy_members(conn):
    """
    Exercise 5 / Soal 5: More than average.
    EN: Count the loans of every member who borrowed at least once. Return (name, loans) for the members with
        more loans than the average of these counts, most loans first, on a tie by name A-Z.
    ID: Hitung peminjaman setiap anggota yang pernah meminjam minimal sekali. Kembalikan (name, loans) untuk
        anggota yang peminjamannya lebih banyak dari rata-rata hitungan itu, terbanyak lebih dulu, kalau seri
        menurut nama A-Z.
    Example / Contoh:
        busy_members(library())   -> [('Ani', 4)]          (4, 2, 1, 1 -> average / rata-rata 2.0)
    """
    pass


def loans_per_month(conn):
    """
    Exercise 6 / Soal 6: A running total.
    EN: Return (month, loans, total) for every month with loans, oldest first. month is text like "2026-01",
        total is the number of loans up to and including this month.
    ID: Kembalikan (month, loans, total) untuk setiap bulan yang ada peminjamannya, yang terlama lebih dulu.
        month berupa teks seperti "2026-01", total adalah jumlah peminjaman sampai dengan bulan itu.
    Example / Contoh:
        loans_per_month(library())
            -> [('2026-01', 2, 2), ('2026-02', 3, 5), ('2026-03', 2, 7), ('2026-04', 1, 8)]
    """
    pass


def top_per_category(conn, n):
    """
    Exercise 7 / Soal 7: The best of every group.
    EN: Rank the books inside their category by number of loans (RANK: equal books share a place, a book
        without loans has 0). Return (category, title, loans, place) for all books with place <= n, sorted by
        category, place, title.
    ID: Beri peringkat buku di dalam kategorinya menurut jumlah peminjaman (RANK: buku yang sama berbagi tempat,
        buku tanpa peminjaman bernilai 0). Kembalikan (category, title, loans, place) untuk semua buku dengan
        place <= n, urut menurut category, place, title.
    Example / Contoh:
        top_per_category(library(), 1)
            -> [('code', 'Python Dasar', 3, 1), ('math', 'Kalkulus', 2, 1), ('novel', 'Laskar Senja', 0, 1)]
    """
    pass


def borrow(conn, member_id, book_id, day):
    """
    Exercise 8 / Soal 8: All or nothing.
    EN: A member takes a book: add a loan (return_date stays NULL) AND take 1 from books.copies. Return True if it
        worked. If the database refuses one of the two steps (no copy left, unknown member or book), nothing may
        change, and you return False.
    ID: Seorang anggota mengambil buku: tambahkan peminjaman (return_date tetap NULL) DAN kurangi books.copies
        dengan 1. Kembalikan True kalau berhasil. Kalau database menolak salah satu langkahnya (buku habis,
        anggota atau buku tidak dikenal), tidak boleh ada yang berubah, dan kamu mengembalikan False.
    Examples / Contoh:
        borrow(library(), 5, 1, "2026-05-01")   -> True
        borrow(library(), 5, 2, "2026-05-01")   -> False        (SQL Praktis: 0 copies)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def days_since_last(conn):
    """
    Exercise 9 / Soal 9 (Challenge): Look at the row before.
    EN: Return (name, loan_date, days) for every loan: days = how many days after the previous loan of the SAME
        member it was (a whole number), or None for their first loan. Sort by name, then loan_date.
    ID: Kembalikan (name, loan_date, days) untuk setiap peminjaman: days = berapa hari setelah peminjaman
        sebelumnya dari anggota yang SAMA (bilangan bulat), atau None untuk peminjaman pertamanya. Urutkan
        menurut name, lalu loan_date.
    Example / Contoh:
        days_since_last(library())[:3]
            -> [('Ani', '2026-01-05', None), ('Ani', '2026-02-03', 29), ('Ani', '2026-02-25', 22)]
    """
    pass


def fines(conn, today, free_days, per_day):
    """
    Exercise 10 / Soal 10 (Challenge): Who has to pay?
    EN: A book may be kept for free_days days. Every day more costs per_day. A book that isn't back yet is
        counted until today. Return (name, fine) with the sum of the fines per member, only members who have to
        pay, the highest fine first, on a tie by name A-Z.
    ID: Sebuah buku boleh dipinjam selama free_days hari. Setiap hari lebihnya berbiaya per_day. Buku yang belum
        kembali dihitung sampai today. Kembalikan (name, fine) berisi jumlah denda per anggota, hanya anggota yang
        harus membayar, denda tertinggi lebih dulu, kalau seri menurut nama A-Z.
    Example / Contoh:
        fines(library(), "2026-04-10", 14, 1000)
            -> [('Citra', 44000), ('Dimas', 25000), ('Budi', 12000), ('Ani', 9000)]
    """
    pass


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
# ---------------------------------------------------------------------------
import ast
import copy
import ctypes
import faulthandler
import inspect
import math
import os
import sys
import textwrap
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
        _SECONDS[0] = max(2.5, seconds / 5)      # the next exercises may use the same endless function
        ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(thread), ctypes.py_object(_Endless))
        if not finished.wait(3):
            print(f"[FAIL] {title}")
            print("         it can't be stopped. Is there an input() in it, or a loop with a bare `except:`? / tidak bisa dihentikan. Apakah ada input(), atau loop dengan `except:` kosong?", flush=True)
            os._exit(1)

    _last_help(seconds + 1)
    threading.Thread(target=wait, daemon=True).start()
    return finished


def _tree(func):
    """The parsed source code of a function, or None if it can't be read."""
    try:
        return ast.parse(textwrap.dedent(inspect.getsource(func))).body[0]
    except Exception:
        return None


def _is_todo(func):
    node = _tree(func)
    if node is None:
        return False
    body = node.body
    if ast.get_docstring(node) is not None:
        body = body[1:]
    return all(isinstance(item, ast.Pass) for item in body)


def _words(func):
    """Names, methods and loops used in a function (comments and text don't count)."""
    words = set()
    node = _tree(func)
    if node is None:
        return None
    for item in ast.walk(node):
        if isinstance(item, ast.Name):
            words.add(item.id)
        elif isinstance(item, ast.Attribute):
            words.update((item.attr, "." + item.attr))
        elif isinstance(item, ast.For):
            words.add("for")
        elif isinstance(item, ast.While):
            words.add("while")
    return words


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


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


def _difference(expected, got, tol=1e-6):
    """None if got matches expected, otherwise a short explanation."""
    if isinstance(expected, dict):
        if not isinstance(got, dict):
            return f"expected a dict, got a {type(got).__name__}"
        if list(got) != list(expected):
            return f"keys: expected {list(expected)}, got {list(got)}"
        for key in expected:
            problem = _difference(expected[key], got[key], tol)
            if problem:
                return f"key {key!r}: {problem}"
        return None
    if isinstance(expected, (list, tuple)):
        if type(got) is not type(expected):
            return f"expected a {type(expected).__name__}, got a {type(got).__name__}"
        if len(got) != len(expected):
            return f"length: expected {len(expected)}, got {len(got)}"
        for position, (want, have) in enumerate(zip(expected, got)):
            problem = _difference(want, have, tol)
            if problem:
                return f"position {position}: {problem}"
        return None
    if _is_number(expected):
        if not _is_number(got):
            return f"expected {expected!r}, got {got!r}. {_packing(repr(expected), repr(got))}".rstrip(". ")
        if math.isnan(expected) and math.isnan(got):
            return None
        if math.isclose(expected, got, rel_tol=1e-9, abs_tol=tol):
            return None
        return f"expected {expected!r}, got {got!r}"
    if type(expected) is not type(got) or expected != got:
        return f"expected {expected!r}, got {got!r}. {_packing(repr(expected), repr(got))}".rstrip(". ")
    return None


class _Tester:
    """Calls your function and remembers the FIRST problem."""

    def __init__(self):
        self.problem = None
        self.current = ""

    def fail(self, label, text):
        if self.problem is None:
            self.problem = (label, text)

    def call(self, label, func, *args):
        """Call func(*args) and check that it did not change the data it received."""
        self.current = label
        before = copy.deepcopy(args)
        result = func(*args)
        for old, arg in zip(before, args):
            if isinstance(arg, (list, dict, set)) and old != arg:
                self.fail(label, "your function CHANGED the data it received. Build a new list or dict.")
        return result

    def case(self, label, func, args, expected, tol=1e-6):
        if self.problem is None:
            got = self.call(label, func, *args)
            problem = "your function returned None (did you forget `return`?)" if got is None and expected is not None else _difference(expected, got, tol)
            if problem:
                self.fail(label, problem)

    def ok(self, label, condition, text):
        self.current = label
        if not condition:
            self.fail(label, text)


def _run(number, title, func, test, must_use, forbidden):
    if _is_todo(func):
        print(f"[TODO] {number:>2}. {title}")
        return 0
    tester, finished = _Tester(), _watch(f"{number:>2}. {title}")
    try:
        test(tester)
    except _Endless as error:
        tester.fail(tester.current, _TOO_LONG + _line(error))
    except Exception as error:
        lines = str(error).strip().splitlines()
        tester.fail(tester.current, f"crashed: {type(error).__name__}: {lines[0] if lines else ''}{_line(error)}")
    finally:
        finished.set()
        faulthandler.cancel_dump_traceback_later()
    if tester.problem is not None:
        print(f"[FAIL] {number:>2}. {title}")
        print(f"         check:   {tester.problem[0]}")
        print(f"         problem: {tester.problem[1]}")
        return 0
    words = _words(func)
    if words is not None:
        for word in forbidden:
            if word in words:
                print(f"[RULE] {number:>2}. {title} - correct, but don't use `{word}` here")
                return 0
        for tool in must_use:
            if tool not in words:
                print(f"[RULE] {number:>2}. {title} - correct, but you must use `{tool}` here")
                return 0
    print(f"[PASS] {number:>2}. {title}")
    return 1


def _cases(func, name, inputs, tol=1e-6):
    """inputs: list of (args, expected)."""
    def test(t):
        for args, expected in inputs:
            shown = ", ".join(textwrap.shorten(repr(a), 60) for a in args)
            t.case(f"{name}({shown})", func, args, expected, tol)
    return test


def _check_all(title, checks):
    """checks: list of (function, test, must_use, forbidden)."""
    print("=" * 52)
    print(f"  {title}")
    print("=" * 52)
    score = 0
    for number, (func, test, must_use, forbidden) in enumerate(checks, start=1):
        score += _run(number, func.__name__, func, test, must_use, forbidden)
    print("=" * 52)
    print(f"  Score: {score} / {len(checks)}")
    if score == len(checks):
        print("  All correct. Push it to GitHub!")
    print("=" * 52)


import random
from datetime import date, timedelta


# EN: The checker calculates everything again with plain Python lists, so it doesn't show you the SQL.
# ID: Checker menghitung semuanya ulang dengan list Python biasa, jadi tidak membocorkan SQL-nya.
def _random_library(seed):
    """Members, books and loans for library(). No member borrows twice on the same day."""
    rng = random.Random(seed)
    members = [(name, f"{name.lower()}@example.com") for name in rng.sample(["Gita", "Hadi", "Indah", "Joko", "Kiki", "Lala", "Made", "Nana"], 6)]
    titles = rng.sample(["Fisika", "Statistika", "Java", "Jaringan", "Puisi", "Cerpen", "Logika", "Peta"], 7)
    books = [(title, rng.choice(["code", "story", "science"]), rng.randint(0, 3)) for title in titles]
    loans = []
    for member in range(1, 6):
        for days in sorted(rng.sample(range(150), rng.randint(1, 5))):
            start = date(2025, 11, 3) + timedelta(days=days)
            back = None if rng.random() < 0.3 else (start + timedelta(days=rng.randint(1, 40))).isoformat()
            loans.append((member, rng.randint(1, 6), start.isoformat(), back))
    rng.shuffle(loans)
    return members, books, loans


# EN: Equal numbers everywhere, and two members called Adi. / ID: Banyak angka yang sama, dan dua anggota bernama Adi.
_TIES = ([("Zaki", "zaki@example.com"), ("Adi", "adi@example.com"), ("Adi", "adi2@example.com"), ("Bella", "bella@example.com"), ("Cici", "cici@example.com")],
         [("Zebra", "code", 1), ("Apel", "code", 1), ("Mangga", "code", 1), ("Nanas", "code", 1), ("Kiwi", "code", 1), ("Sawo", "art", 2), ("Duku", "art", 2)],
         [(1, 1, "2026-03-20", "2026-03-25"), (1, 2, "2026-01-02", "2026-01-26"), (1, 1, "2026-02-01", "2026-02-06"), (3, 2, "2026-01-03", "2026-01-27"),
          (3, 1, "2026-02-02", "2026-02-07"), (3, 2, "2026-03-03", "2026-03-08"), (4, 2, "2026-01-04", "2026-01-06"), (4, 1, "2026-02-04", "2026-03-20"),
          (4, 2, "2026-03-04", "2026-03-05"), (4, 1, "2026-04-04", "2026-04-05"), (5, 3, "2026-01-05", "2026-02-18"), (2, 3, "2026-02-20", "2026-03-20")])
_DATA = [("library()", (MEMBERS, BOOKS, LOANS)), ("another library", _random_library(1)), ("a third library", _random_library(5)), ("a library with ties", _TIES)]


def _days(first, second):
    return (date.fromisoformat(second) - date.fromisoformat(first)).days


def _query_test(func, expected, *extra):
    """Compare func(conn, *args) with expected(members, books, loans, *args) on three libraries."""
    def test(t):
        for name, data in _DATA:
            for args in extra or [()]:
                conn = library(*data)
                label = f"{func.__name__}({', '.join([name, *map(repr, args)])})"
                t.case(label, lambda: func(conn, *args), (), expected(*data, *args))
        conn = library([], [], [])
        args = extra[0] if extra else ()
        t.case(f"{func.__name__}(an empty library)", lambda: func(conn, *args), (), [])
    return test


def _never(members, books, loans):
    used = {loan[1] for loan in loans}
    return sorted((book[0],) for number, book in enumerate(books, start=1) if number not in used)


def _busy(members, books, loans):
    counts = {}
    for loan in loans:
        counts[loan[0]] = counts.get(loan[0], 0) + 1
    middle = len(loans) / len(counts)
    return sorted([(members[number - 1][0], n) for number, n in counts.items() if n > middle], key=lambda row: (-row[1], row[0]))


def _months(members, books, loans):
    months = [loan[2][:7] for loan in loans]
    return [(month, months.count(month), sum(other <= month for other in months)) for month in sorted(set(months))]


def _top(members, books, loans, n):
    counts = [(book[1], book[0], sum(loan[1] == number for loan in loans)) for number, book in enumerate(books, start=1)]
    rows = [(*row, 1 + sum(other[0] == row[0] and other[2] > row[2] for other in counts)) for row in counts]
    return sorted([row for row in rows if row[3] <= n], key=lambda row: (row[0], row[3], row[1]))


def _since(members, books, loans):
    rows = []
    for number, member in enumerate(members, start=1):
        days = sorted(loan[2] for loan in loans if loan[0] == number)
        rows += [(member[0], day, _days(days[i - 1], day) if i else None) for i, day in enumerate(days)]
    return sorted(rows, key=lambda row: row[:2])


def _fines(members, books, loans, today, free_days, per_day):
    rows = []
    for number, member in enumerate(members, start=1):
        late = [max(0, _days(loan[2], loan[3] or today) - free_days) for loan in loans if loan[0] == number]
        if sum(late):
            rows.append((member[0], sum(late) * per_day))
    return sorted(rows, key=lambda row: (-row[1], row[0]))


def _test_canteen(t):
    label = "create_canteen(conn)"
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON")
    t.current = label
    create_canteen(conn)
    good = ["INSERT INTO customers (name, phone) VALUES ('Dina', '0811')", "INSERT INTO customers (name, phone) VALUES ('Dina', '0822')",
            "INSERT INTO dishes (name, price) VALUES ('Soto', 15000)", "INSERT INTO dishes (name, price) VALUES ('Teh', 1)",
            "INSERT INTO orders (customer_id, dish_id, day, amount) VALUES (1, 2, '2026-01-01', 3)", "INSERT INTO orders (customer_id, dish_id, day) VALUES (2, 1, '2026-01-01')"]
    bad = [("a customer without a name", "INSERT INTO customers (phone) VALUES ('0899')"), ("a customer without a phone", "INSERT INTO customers (name) VALUES ('Raka')"),
           ("two customers with the same phone", "INSERT INTO customers (name, phone) VALUES ('Raka', '0811')"), ("a dish without a name", "INSERT INTO dishes (price) VALUES (5000)"),
           ("two dishes with the same name", "INSERT INTO dishes (name, price) VALUES ('Soto', 9000)"), ("a dish without a price", "INSERT INTO dishes (name) VALUES ('Es')"),
           ("a dish with price 0", "INSERT INTO dishes (name, price) VALUES ('Es', 0)"), ("an order of an unknown customer", "INSERT INTO orders (customer_id, dish_id, day) VALUES (9, 1, 'x')"),
           ("an order of an unknown dish", "INSERT INTO orders (customer_id, dish_id, day) VALUES (1, 9, 'x')"), ("an order without a customer", "INSERT INTO orders (dish_id, day) VALUES (1, 'x')"),
           ("an order without a dish", "INSERT INTO orders (customer_id, day) VALUES (1, 'x')"), ("an order without a day", "INSERT INTO orders (customer_id, dish_id) VALUES (1, 1)"),
           ("an order with amount 0", "INSERT INTO orders (customer_id, dish_id, day, amount) VALUES (1, 1, 'x', 0)"),
           ("an order with amount NULL", "INSERT INTO orders (customer_id, dish_id, day, amount) VALUES (1, 1, 'x', NULL)")]
    for sql in good:
        t.current = f"this row must be accepted: {sql}"
        conn.execute(sql)
    amounts = conn.execute("SELECT id, amount FROM orders ORDER BY id").fetchall()
    t.ok(label, amounts == [(1, 3), (2, 1)], f"expected the orders (id, amount) [(1, 3), (2, 1)], got {amounts}")
    for text, sql in bad:
        try:
            conn.execute(sql)
            t.fail(label, f"your tables accept {text}")
        except sqlite3.IntegrityError:
            pass


def _test_add(t):
    conn = library()
    for name, email, expected in (("Fajar", "fajar@example.com", 6), ("Ani B", "ani@example.com", None), (None, "x@example.com", None), ("Ani", "ani2@example.com", 7)):
        label = f"add_member(conn, {name!r}, {email!r})"
        t.case(label, lambda: add_member(conn, name, email), (), expected)
        t.ok(label, not conn.in_transaction, "the change isn't saved (or undone): use commit, or `with conn:`")
        rows = conn.execute("SELECT id FROM members WHERE name IS ? AND email = ?", (name, email)).fetchall()
        t.ok(label, rows == ([(expected,)] if expected else []), f"the table members now has these ids for this member: {rows}")


def _test_import(t):
    rows = [("Budi", "budi@example.com", "Kalkulus", "math", 3, "2026-05-01", None), ("Oki", "oki@example.com", "Robotika", "code", 2, "2026-05-02", "2026-05-09"),
            ("Oki", "oki@example.com", "Kalkulus", "math", 3, "2026-05-03", None), ("Oki", "oki2@example.com", "Robotika", "code", 2, "2026-05-02", None)]
    for name, data, expected in (("library()", (MEMBERS, BOOKS, LOANS), (7, 7, 12)), ("an empty library", ([], [], []), (3, 2, 4))):
        conn = library(*data)
        label = f"import_rows({name}, 4 rows)"
        t.case(label, lambda: import_rows(conn, rows), (), expected)
        t.ok(label, not conn.in_transaction, "the change isn't saved: use commit, or `with conn:`")
        got = conn.execute("""SELECT m.name, m.email, b.title, b.category, b.copies, l.loan_date, l.return_date FROM loans l
                              JOIN members m ON m.id = l.member_id JOIN books b ON b.id = l.book_id ORDER BY l.id""").fetchall()[-4:]
        problem = _difference(rows, got)
        t.ok(label, problem is None, f"joined together again, the new loans are not the same as rows ({problem})")
    conn = library()
    t.case("import_rows(library(), [])", lambda: import_rows(conn, []), (), (5, 6, 8))


def _test_borrow(t):
    for member, book, expected in ((5, 1, True), (5, 2, False), (99, 1, False), (1, 99, False), (3, 3, True)):
        conn = library()
        label = f"borrow(library(), {member}, {book}, '2026-05-01')"
        t.case(label, lambda: borrow(conn, member, book, "2026-05-01"), (), expected)
        t.ok(label, not conn.in_transaction, "the change isn't saved (or undone): use commit, or `with conn:`")
        copies = [row[0] for row in conn.execute("SELECT copies FROM books ORDER BY id")]
        wanted = [row[2] - (expected and number == book) for number, row in enumerate(BOOKS, start=1)]
        t.ok(label, copies == wanted, f"copies of all books: expected {wanted}, got {copies}")
        loans = conn.execute("SELECT member_id, book_id, loan_date, return_date FROM loans ORDER BY id").fetchall()
        wanted = LOANS + ([(member, book, "2026-05-01", None)] if expected else [])
        t.ok(label, loans == wanted, f"new loans: expected {wanted[len(LOANS):]}, got {loans[len(LOANS):]}")
    conn = library()
    t.case("borrow() twice, only 1 copy", lambda: [borrow(conn, 1, 3, "2026-05-01"), borrow(conn, 2, 3, "2026-05-02")], (), [True, False])


if __name__ == "__main__":
    _loops = ("for", "while", "sorted")
    _check_all("Topic 34 - Database Design & Advanced SQL Exercises", [
        (create_canteen, _test_canteen, (), ()),
        (add_member, _test_add, (), ()),
        (never_borrowed, _query_test(never_borrowed, _never), (), _loops),
        (import_rows, _test_import, (), ()),
        (busy_members, _query_test(busy_members, _busy), (), _loops),
        (loans_per_month, _query_test(loans_per_month, _months), (), _loops),
        (top_per_category, _query_test(top_per_category, _top, (1,), (2,), (3,)), (), _loops),
        (borrow, _test_borrow, (), ()),
        (days_since_last, _query_test(days_since_last, _since), (), _loops),
        (fines, _query_test(fines, _fines, ("2026-04-10", 14, 1000), ("2026-05-01", 7, 500)), (), _loops),
    ])
