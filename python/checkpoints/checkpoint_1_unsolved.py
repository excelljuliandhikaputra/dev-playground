"""
Checkpoint 1 - Python, SQL, NumPy, pandas (UNSOLVED)
Checkpoint 1 - Python, SQL, NumPy, pandas (BELUM DIKERJAKAN)
============================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 11-15 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_1_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 11-15. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_1_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_1_solved.py. / Simpan jawabanmu sebagai checkpoint_1_solved.py.
"""

import json
import sqlite3
from datetime import date

import numpy as np
import pandas as pd


def parse_loans(lines):
    """
    Task 1 / Soal 1
    EN: Every line of a library list looks like "Ani; Calculus; 2026-03-01; 2026-03-20" (name, title,
        borrowed, returned). Return a list of dicts with the keys "name", "title" and "days" (days
        between the two dates). Remove spaces around the texts. Skip a line that doesn't have 4 parts,
        has an impossible date, or was returned before it was borrowed.
    ID: Setiap baris daftar perpustakaan berbentuk "Ani; Calculus; 2026-03-01; 2026-03-20" (nama, judul,
        dipinjam, dikembalikan). Kembalikan list dict dengan key "name", "title", dan "days" (jumlah hari
        antara kedua tanggal). Buang spasi di sekitar teks. Lewati baris yang tidak berisi 4 bagian,
        punya tanggal mustahil, atau dikembalikan sebelum dipinjam.
    """
    pass


def late_fees(loans, limit, per_day):
    """
    Task 2 / Soal 2
    EN: loans is the result of Task 1. Every day above `limit` costs `per_day`. Return a list of tuples
        (name, total fee of all loans of this person): highest fee first, on a tie by name A-Z. Leave
        out people who pay nothing.
    ID: loans adalah hasil Soal 1. Setiap hari di atas `limit` dikenai denda `per_day`. Kembalikan list
        tuple (nama, total denda semua pinjaman orang ini): denda tertinggi lebih dulu, kalau seri urut
        nama A-Z. Orang yang tidak membayar apa pun tidak ikut.
    """
    pass


def popular_categories(conn, minimum):
    """
    Task 3 / Soal 3
    EN: The database has books(title, category) and loans(name, title, days). Return a list of tuples
        (category, number of loans, average days rounded to 1 decimal) for all categories with at least
        `minimum` loans: most loans first, on a tie by category A-Z. Let SQL do all the work.
    ID: Database punya tabel books(title, category) dan loans(name, title, days). Kembalikan list tuple
        (kategori, jumlah pinjaman, rata-rata hari dibulatkan 1 desimal) untuk semua kategori dengan
        minimal `minimum` pinjaman: yang terbanyak lebih dulu, kalau seri urut kategori A-Z. Biarkan SQL
        mengerjakan semuanya.
    """
    pass


def shares(table):
    """
    Task 4 / Soal 4
    EN: table is a 2D array with numbers >= 0. Return a new array in which every ROW holds percentages:
        each number divided by the sum of its row, times 100, 1 decimal. A row with only zeros stays
        zero. No loops, and no warnings about dividing by zero.
    ID: table adalah array 2D berisi angka >= 0. Kembalikan array baru yang setiap BARISNYA berisi persen:
        setiap angka dibagi jumlah barisnya, dikali 100, 1 desimal. Baris yang hanya berisi nol tetap nol.
        Tanpa loop, dan tanpa peringatan pembagian dengan nol.
    """
    pass


def loan_report(df, limit):
    """
    Task 5 / Soal 5
    EN: df has the columns "name", "category" and "days" (some days are missing: fill them with the
        average of the column first). Return a DataFrame with one row per category: "category", "loans",
        "average_days" (1 decimal) and "late_percent" (share of loans with more than `limit` days, times
        100, 1 decimal). Highest late_percent first, on a tie by category A-Z.
    ID: df punya kolom "name", "category", dan "days" (sebagian days kosong: isi dulu dengan rata-rata
        kolomnya). Kembalikan DataFrame dengan satu baris per kategori: "category", "loans",
        "average_days" (1 desimal), dan "late_percent" (proporsi pinjaman lebih dari `limit` hari, dikali
        100, 1 desimal). late_percent tertinggi lebih dulu, kalau seri urut kategori A-Z.
    """
    pass


def add_to_file(path, name, amount):
    """
    Task 6 / Soal 6
    EN: path is a JSON file with a dict: name -> total. Add `amount` to the total of `name` (a new name
        starts at 0), write the file again, and return the new dict. If the file doesn't exist yet, or
        is broken, start with an empty dict.
    ID: path adalah file JSON berisi dict: nama -> total. Tambahkan `amount` ke total milik `name` (nama
        baru mulai dari 0), tulis ulang file-nya, lalu kembalikan dict yang baru. Kalau file-nya belum
        ada, atau rusak, mulai dengan dict kosong.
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
            words.add(item.attr)
        elif isinstance(item, ast.For):
            words.add("for")
        elif isinstance(item, ast.While):
            words.add("while")
    return words


def _plain(value):
    return value.item() if isinstance(value, np.generic) else value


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
    expected, got = _plain(expected), _plain(got)
    if isinstance(expected, pd.DataFrame):
        if not isinstance(got, pd.DataFrame):
            return f"expected a DataFrame, got a {type(got).__name__}"
        if got.columns.tolist() != expected.columns.tolist():
            return f"columns: expected {expected.columns.tolist()}, got {got.columns.tolist()}"
        if len(got) != len(expected):
            return f"number of rows: expected {len(expected)}, got {len(got)}"
        for column in expected.columns:
            problem = _difference(expected[column].tolist(), got[column].tolist(), tol)
            if problem:
                return f"column {column!r}, {problem}"
        return None
    if isinstance(expected, pd.Series):
        if not isinstance(got, pd.Series):
            return f"expected a Series, got a {type(got).__name__}"
        if got.index.tolist() != expected.index.tolist():
            return f"index: expected {expected.index.tolist()[:8]}, got {got.index.tolist()[:8]}"
        return _difference(expected.tolist(), got.tolist(), tol)
    if isinstance(expected, np.ndarray):
        if not isinstance(got, np.ndarray):
            return f"expected a NumPy array, got a {type(got).__name__}"
        if got.shape != expected.shape:
            return f"shape: expected {expected.shape}, got {got.shape}"
        return _difference(expected.ravel().tolist(), got.ravel().tolist(), tol)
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
            digits = 1 if tol > 0.05 else 2 if tol > 0.005 else 3 if tol > 0.001 else None
            if digits is None or math.isclose(got, round(got, digits), rel_tol=1e-12, abs_tol=1e-12):
                return None
            return f"expected {round(expected, digits)!r}, got {got!r} (rounded to {digits} decimals?)"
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
        data = (pd.DataFrame, pd.Series, np.ndarray, list, dict)
        before = [copy.deepcopy(arg) if isinstance(arg, data) else None for arg in args]
        result = func(*args)
        for old, arg in zip(before, args):
            if isinstance(arg, (pd.DataFrame, pd.Series, np.ndarray)) and _difference(old, arg):
                self.fail(label, "your function CHANGED the data it received. Work on a copy: .copy()")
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


def _show(value):
    """How an input looks in the line "check:"."""
    if isinstance(value, pd.DataFrame):
        return f"<table with {len(value)} rows: {', '.join(map(str, value.columns[:6]))}{', ...' * (value.shape[1] > 6)}>"
    if isinstance(value, (pd.Series, np.ndarray)):
        kind = "np.array" if isinstance(value, np.ndarray) else "pd.Series"
        return f"{kind}({value.tolist()})" if value.size <= 12 else f"<{kind} with the shape {value.shape}>"
    if callable(value) and hasattr(value, "__name__"):
        return value.__name__
    return textwrap.shorten(repr(value), 60)


def _cases(func, name, inputs, tol=1e-6):
    """inputs: list of (args, expected)."""
    def test(t):
        for args, expected in inputs:
            shown = ", ".join(_show(a) for a in args)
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


def _library(extra=()):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE books (title TEXT, category TEXT)")
    conn.execute("CREATE TABLE loans (name TEXT, title TEXT, days INTEGER)")
    conn.executemany("INSERT INTO books VALUES (?, ?)", [("Calculus", "math"), ("Algebra", "math"), ("Clean Code", "coding"),
                                                         ("SQL Basics", "coding"), ("Batik", "art"), ("Never Read", "poetry")])
    conn.executemany("INSERT INTO loans VALUES (?, ?, ?)", [("Ani", "Calculus", 19), ("Budi", "Algebra", 4), ("Ani", "Clean Code", 10),
                                                            ("Citra", "SQL Basics", 7), ("Dimas", "Batik", 30), ("Budi", "Calculus", 8), *extra])
    return conn


def _test_sql(t):
    for conn, minimum, expected in ((_library(), 1, [("math", 3, 10.3), ("coding", 2, 8.5), ("art", 1, 30.0)]),
                                    (_library(), 2, [("math", 3, 10.3), ("coding", 2, 8.5)]),
                                    (_library([("Eka", "SQL Basics", 1)]), 3, [("coding", 3, 6.0), ("math", 3, 10.3)]), (_library(), 9, [])):
        t.case(f"popular_categories(conn, {minimum})", popular_categories, (conn, minimum), expected)
        conn.close()


def _test_shares(t):
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        t.case("shares([[1, 1, 2], [0, 0, 0]])", shares, (np.array([[1, 1, 2], [0, 0, 0]]),), np.array([[25.0, 25, 50], [0, 0, 0]]))
        t.case("shares([[1.0, 2.0], [3.0, 0.0], [5.0, 5.0]])", shares, (np.array([[1.0, 2], [3, 0], [5, 5]]),), np.array([[33.3, 66.7], [100, 0], [50, 50]]))


def _test_report(t):
    rows = [("Ani", "math", 20), ("Budi", "math", 4), ("Citra", "coding", None), ("Ani", "coding", 9), ("Eka", "art", 30), ("Dimas", "sport", 2), ("Fani", "math", 14)]
    df = pd.DataFrame(rows, columns=["name", "category", "days"])
    t.case("loan_report(7 loans, 14)", loan_report, (df, 14), pd.DataFrame(
        [("art", 1, 30.0, 100.0), ("math", 3, 12.7, 33.3), ("coding", 2, 11.1, 0.0), ("sport", 1, 2.0, 0.0)],
        columns=["category", "loans", "average_days", "late_percent"]))
    t.case("loan_report(first 4 loans, 8)", loan_report, (df.iloc[:4], 8), pd.DataFrame(
        [("coding", 2, 10.0, 100.0), ("math", 2, 12.0, 50.0)], columns=["category", "loans", "average_days", "late_percent"]))


def _test_file(t):
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "totals.json"
        for name, amount, expected in (("Ani", 5, {"Ani": 5}), ("Budi", 2, {"Ani": 5, "Budi": 2}), ("Ani", 10, {"Ani": 15, "Budi": 2})):
            label = f"add_to_file(path, {name!r}, {amount})"
            t.case(label, add_to_file, (path, name, amount), expected)
            t.ok(label, path.exists() and json.loads(path.read_text()) == expected, "the file doesn't hold the new totals")
        path.write_text("{broken")
        t.case("add_to_file(a broken file, 'Eka', 1)", add_to_file, (path, "Eka", 1), {"Eka": 1})


if __name__ == "__main__":
    _lines = ["Ani; Calculus; 2026-03-01; 2026-03-20", "Budi;Algebra;2026-02-27;2026-03-02", "broken line", "Eka; Batik; 2026-02-30; 2026-03-02",
              "Citra; SQL Basics; 2026-03-05; 2026-03-01", "  Dimas ; Clean Code ; 2026-01-10 ; 2026-01-10 ", "a;b;2026-01-01;2026-01-02;c"]
    _loans = [{"name": "Eka", "title": "A", "days": 9}, {"name": "Ani", "title": "B", "days": 12}, {"name": "Budi", "title": "C", "days": 7},
              {"name": "Ani", "title": "C", "days": 3}, {"name": "Citra", "title": "D", "days": 14}, {"name": "Eka", "title": "D", "days": 10}]
    _check_all("Checkpoint 1", [
        (parse_loans, _cases(parse_loans, "parse_loans", [
            ((_lines,), [{'name': 'Ani', 'title': 'Calculus', 'days': 19}, {'name': 'Budi',
                     'title': 'Algebra', 'days': 3}, {'name': 'Dimas', 'title': 'Clean Code',
                     'days': 0}]),
            ((_lines[1:3],), [{"name": "Budi", "title": "Algebra", "days": 3}]), (([],), [])]), (), ()),
        (late_fees, _cases(late_fees, "late_fees", [
            ((_loans, 7, 1000), [("Citra", 7000), ("Ani", 5000), ("Eka", 5000)]), ((_loans, 10, 500), [("Citra", 2000), ("Ani", 1000)]),
            ((_loans, 30, 500), [])]), (), ()),
        (popular_categories, _test_sql, ("execute",), ("for", "sorted")),
        (shares, _test_shares, (), ("for", "while")),
        (loan_report, _test_report, ("groupby",), ()),
        (add_to_file, _test_file, (), ()),
    ])
