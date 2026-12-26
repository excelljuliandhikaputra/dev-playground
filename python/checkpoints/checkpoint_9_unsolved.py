"""
Checkpoint 9 - Trust, Classic AI & Messy Data (UNSOLVED)
Checkpoint 9 - Kepercayaan, AI Klasik & Data Berantakan (BELUM DIKERJAKAN)
==========================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 51-53 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_9_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 51-53. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_9_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_9_solved.py. / Simpan jawabanmu sebagai checkpoint_9_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

import difflib
import heapq
import re

SOLVED = "12345678."


def worth_checking(labels, chances, capacity):
    """
    Task 1 / Soal 1
    EN: A clinic can only examine `capacity` people, so it takes those with the highest chances. labels (0 or
        1: really ill) and chances are arrays, at least one person is ill. Return a tuple of three floats:
            found    how many ill people are among the examined ones
            share    found / all ill people
            times    how many times more this is than with `capacity` people chosen at random (on average)
        If several people at the border have the same chance, but not all of them fit, some of them are chosen
        at random:
        use the average.
    ID: Sebuah klinik hanya bisa memeriksa `capacity` orang, jadi mereka memilih yang peluangnya tertinggi.
        labels (0 atau 1: benar-benar sakit) dan chances adalah array, minimal satu orang sakit. Kembalikan
        tuple berisi tiga float:
            found    berapa orang sakit di antara yang diperiksa
            share    found / semua orang sakit
            times    berapa kali lebih banyak dibanding `capacity` orang yang dipilih acak (rata-rata)
        Kalau beberapa orang di batasnya punya peluang yang sama, tapi tidak semuanya muat, sebagian dipilih
        secara acak:
        pakai rata-ratanya.
    Example / Contoh: labels [1, 0, 1, 0], chances [0.9, 0.5, 0.5, 0.1], capacity 2   -> (1.5, 0.75, 1.5)
    """
    pass


def working_hours(plan):
    """
    Task 2 / Soal 2
    EN: plan is a DataFrame from a spreadsheet: the column "name" and one column per day. A cell contains one or more
        shifts like "08.00-12.30", "8 - 12, 13:30-17" or "22-6" (this one ends on the next day). Everything without a
        shift ("libur", "-", missing) means 0 hours. A name can appear in several rows.
        Return a DataFrame with the columns "name" and "hours" (float), one row per name, most hours first,
        equal hours
        sorted by name. The index is 0, 1, 2, ...
    ID: plan adalah DataFrame dari sebuah spreadsheet: kolom "name" dan satu kolom per hari. Satu sel berisi satu atau
        beberapa shift seperti "08.00-12.30", "8 - 12, 13:30-17", atau "22-6" (yang ini selesai keesokan
        harinya). Semua
        yang tidak berisi shift ("libur", "-", kosong) berarti 0 jam. Satu nama bisa muncul di beberapa baris.
        Kembalikan DataFrame dengan kolom "name" dan "hours" (float), satu baris per nama, jam terbanyak dulu,
        jam yang
        sama diurutkan berdasarkan nama. Index-nya 0, 1, 2, ...
    """
    pass


def solve_puzzle(board):
    """
    Task 3 / Soal 3
    EN: A sliding puzzle has 3 x 3 fields, eight tiles and one gap. board is a text with 9 characters, row by
        row, "." is the gap. A tile beside the gap (left, right, above, below) can be moved into it. Return
        the list of tiles to move until the board is SOLVED ("12345678."), with as few moves as possible. All
        boards in the test can be solved, some need more than 20 moves, and you have a few seconds.
    ID: Sebuah puzzle geser punya 3 x 3 kotak, delapan keping, dan satu celah. board adalah teks berisi 9
        karakter, baris demi baris, "." adalah celahnya. Keping di sebelah celah (kiri, kanan, atas, bawah)
        bisa digeser ke celah itu. Kembalikan list berisi keping yang digeser sampai papannya SOLVED
        ("12345678."), dengan langkah sesedikit mungkin. Semua papan di tes bisa diselesaikan, beberapa butuh
        lebih dari 20 langkah, dan waktumu beberapa detik.
    Example / Contoh: solve_puzzle("1234567.8")   -> ["8"]        solve_puzzle("12345.786")   -> ["6"]
    """
    pass


def winning_move(piles, most):
    """
    Task 4 / Soal 4
    EN: piles is a tuple with the number of sticks in every pile. Two players take turns: choose one pile and
        take 1 to `most` sticks from it. Whoever takes the very last stick wins. Return the move (number of
        the pile, amount) after which you win even if the other player makes no mistake. If several moves win,
        return the smallest tuple. If no move wins, return None. Up to 4 piles with 9 sticks: don't calculate
        the same position twice.
    ID: piles adalah tuple berisi jumlah batang di setiap tumpukan. Dua pemain bergantian: pilih satu tumpukan
        dan ambil 1 sampai `most` batang darinya. Yang mengambil batang paling terakhir menang. Kembalikan
        langkah (nomor tumpukan, jumlah) yang membuatmu pasti menang walaupun lawanmu tidak membuat kesalahan.
        Kalau beberapa langkah menang, kembalikan tuple terkecil. Kalau tidak ada, kembalikan None. Bisa
        sampai 4 tumpukan berisi 9 batang: jangan menghitung posisi yang sama dua kali.
    Example / Contoh: winning_move((5,), 3)   -> (0, 1)   because 4 sticks are left   winning_move((4,), 3)   -> None
    """
    pass


def how_sure(labels, first, second, rounds, rng):
    """
    Task 5 / Soal 5
    EN: Two models predicted chances for the same people. The error of a model is the average of (chance -
        label) ** 2. The second model is a little better, but is that only luck? Repeat `rounds` times: draw
        as many people as there are, with replacement (the same ones for both models), and compare the errors
        on them. Return the share of rounds in which the second model has the smaller error. labels, first and
        second are arrays, rng is a NumPy generator.
    ID: Dua model memprediksi peluang untuk orang-orang yang sama. Kesalahan sebuah model adalah rata-rata dari
        (chance - label) ** 2. Model kedua sedikit lebih baik, tapi apakah itu cuma kebetulan? Ulangi `rounds`
        kali: ambil
        orang sebanyak jumlah aslinya, dengan pengembalian (orang yang sama untuk kedua model), lalu bandingkan
        kesalahannya. Kembalikan proporsi ronde di mana kesalahan model kedua lebih kecil. labels, first, dan
        second adalah
        array, rng adalah generator NumPy.
    """
    pass


def reconcile(book, bank):
    """
    Task 6 / Soal 6
    EN: Which payments in the cash book really arrived at the bank?
            book: columns "day" ("2026-12-14"), "name", "amount" (int)
            bank: columns "date" ("16/12/2026", the day first), "sender", "amount" ("Rp 24.000")
        Go through book from top to bottom. A payment belongs to the first row of bank (from the top) that
        isn't used yet,
        has the same amount, arrived 0, 1 or 2 days later, and has a similar name: difflib with cutoff 0.8,
        where capital
        letters and extra spaces don't matter. Return a tuple of three lists with index values:
            pairs (book, bank)      rows of book without a partner      rows of bank without a partner
    ID: Pembayaran mana di buku kas yang benar-benar sampai di bank?
            book: kolom "day" ("2026-12-14"), "name", "amount" (int)
            bank: kolom "date" ("16/12/2026", hari dulu), "sender", "amount" ("Rp 24.000")
        Telusuri book dari atas ke bawah. Satu pembayaran cocok dengan baris bank pertama (dari atas) yang
        belum dipakai,
        jumlahnya sama, sampai 0, 1, atau 2 hari kemudian, dan namanya mirip: difflib dengan cutoff 0.8, huruf
        besar dan
        spasi berlebih tidak berpengaruh. Kembalikan tuple berisi tiga list nilai index:
            pasangan (book, bank)      baris book tanpa pasangan      baris bank tanpa pasangan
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


def _test_worth(t):
    labels, chances = np.array([1, 0, 1, 0]), np.array([0.9, 0.5, 0.5, 0.1])
    for capacity, expected in ((2, (1.5, 0.75, 1.5)), (1, (1.0, 0.5, 2.0)), (3, (2.0, 1.0, 4 / 3)), (4, (2.0, 1.0, 1.0))):
        t.case(f"worth_checking([1, 0, 1, 0], [0.9, 0.5, 0.5, 0.1], {capacity})", worth_checking, (labels, chances, capacity), expected)
    labels, chances = np.array([0, 1, 1, 0, 0, 1, 0, 0]), np.array([0.2, 0.2, 0.7, 0.7, 0.7, 0.2, 0.9, 0.2])
    for capacity, expected in ((2, (1 / 3, 1 / 9, 4 / 9)), (4, (1.0, 1 / 3, 2 / 3)), (6, (2.0, 2 / 3, 8 / 9))):
        t.case(f"worth_checking(8 people with many equal chances, capacity {capacity})", worth_checking, (labels, chances, capacity), expected)


def _table(t, label, func, args, expected):
    got = t.call(label, func, *args)
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)
    if t.problem is None:
        t.ok(label, got.index.tolist() == expected.index.tolist(), f"the index must be {expected.index.tolist()[:8]}, got {got.index.tolist()[:8]}")


def _test_hours(t):
    for cell, hours in (("08.00-12.30", 4.5), ("8 - 12, 13:30-17", 7.5), ("22-6", 8.0), ("libur", 0.0), ("-", 0.0), (None, 0.0), ("23.15-0.45 / 9-10", 2.5), ("7:05-7:50", 0.75)):
        _table(t, f"working_hours(one person, one day: {cell!r})", working_hours, (pd.DataFrame({"name": ["Ani"], "monday": [cell]}),), pd.DataFrame({"name": ["Ani"], "hours": [hours]}))
    plan = pd.DataFrame({"mon": ["8-12", "libur", None, "9-10.30", "20.00-02.00"], "name": ["Dewi", "Budi", "Citra", "Dewi", "Ani"], "tue": ["13-15", "8-12, 13-16.30", "-", None, "8.30 - 10"]}, index=[4, 2, 9, 7, 1])
    _table(t, "working_hours(5 rows with Dewi (twice), Budi, Citra and Ani)", working_hours, (plan,), pd.DataFrame({"name": ["Ani", "Budi", "Dewi", "Citra"], "hours": [7.5, 7.5, 7.5, 0.0]}))


def _test_puzzle(t):
    for board, fewest in (("1234567.8", 1), ("12345.786", 1), (SOLVED, 0), (".12453786", 4), ("1.3425786", 3), ("81.743265", None), ("6237418.5", 21), ("37645.821", 23), ("21568347.", 24), ("214.57638", 25), ("87653.241", 27)):
        label = f"solve_puzzle({board!r})"
        moves = t.call(label, solve_puzzle, board)
        t.ok(label, isinstance(moves, list), f"expected a list of tiles, got {moves!r}")
        if t.problem:
            return
        fields = list(board)
        for number, tile in enumerate(moves, 1):
            t.ok(label, str(tile) in SOLVED[:8], f"move {number}: {tile!r} isn't a tile")
            if t.problem:
                return
            place, gap = fields.index(str(tile)), fields.index(".")
            t.ok(label, abs(place // 3 - gap // 3) + abs(place % 3 - gap % 3) == 1, f"move {number}: tile {tile} isn't beside the gap in {''.join(fields)!r}")
            fields[gap], fields[place] = fields[place], "."
        t.ok(label, "".join(fields) == SOLVED, f"after your {len(moves)} moves the board is {''.join(fields)!r}")
        wanted = _fewest(board) if fewest is None else fewest
        t.ok(label, len(moves) == wanted, f"your moves work, but you need {len(moves)}, and {wanted} are enough")


def _fewest(board):
    """How many moves the shortest way has, found from both ends."""
    sides, seen, steps = [{board}, {SOLVED}], [{board}, {SOLVED}], 0
    while not sides[0] & seen[1]:
        side = 0 if len(sides[0]) <= len(sides[1]) else 1
        new = set()
        for state in sides[side]:
            gap = state.index(".")
            for place in range(9):
                if abs(place // 3 - gap // 3) + abs(place % 3 - gap % 3) == 1:
                    fields = list(state)
                    fields[gap], fields[place] = fields[place], "."
                    new.add("".join(fields))
        sides[side] = new - seen[side]
        seen[side] |= new
        steps += 1
        if sides[side] & seen[1 - side]:
            return steps
    return steps


def _test_winning(t):
    for piles, most, expected in (((5,), 3, (0, 1)), ((4,), 3, None), ((3,), 3, (0, 3)), ((2, 2), 3, None), ((0, 0), 2, None), ((1, 2, 3), 3, None), ((1, 2, 4), 9, (2, 1)), ((3, 5, 7), 9, (0, 1)), ((6, 6, 1), 2, (0, 2)), ((9, 8, 7, 6), 4, (0, 4)), ((9, 9, 9, 9), 3, None), ((8, 9, 7, 9), 5, (0, 1))):
        t.case(f"winning_move({piles}, {most})", winning_move, (piles, most), expected)


def _test_sure(t):
    rng = np.random.default_rng(3)
    for people, gain in ((60, 0.02), (40, 0.05), (200, 0.004)):
        labels = rng.integers(0, 2, people)
        first = np.clip(rng.random(people), 0.1, 0.9)
        second = first + (labels - first) * rng.normal(gain, 0.12, people)
        better = (first - labels) ** 2 - (second - labels) ** 2
        for one, two, sign in ((first, second, 1), (second, first, -1)):
            expected = float((sign * better[np.random.default_rng(9).integers(0, people, (20000, people))].mean(axis=1) > 0).mean())
            label = f"how_sure(labels of {people} people, {'first, second' if sign > 0 else 'second, first'}, 2000, rng)"
            got = t.call(label, how_sure, labels, one, two, 2000, np.random.default_rng(people))
            t.ok(label, _is_number(got) and abs(got - expected) < 0.05, f"expected about {expected:.2f}, got {got!r}")
    label = "how_sure(labels, first, first, 50, rng)   (the same model twice)"
    t.case(label, how_sure, (labels, first, first, 50, np.random.default_rng(1)), 0.0)
    results = {t.call("how_sure(3 people, ..., 7, rng)", how_sure, np.array([1, 0, 1]), np.array([0.5, 0.5, 0.5]), np.array([0.7, 0.8, 0.6]), 7, np.random.default_rng(seed)) for seed in range(12)}
    t.ok("how_sure(3 people, ..., 7 rounds, rng)", all(_is_number(share) and abs(share * 7 - round(share * 7)) < 1e-6 for share in results), f"with 7 rounds the share must be 0/7, 1/7, ..., 7/7, got {sorted(results, key=str)[:4]}")
    t.ok("how_sure(3 people, ..., 7 rounds, rng) with 12 different generators", len(results) > 1, "always the same result. Do you use rng to draw the people?")


def _test_reconcile(t):
    book = pd.DataFrame({"day": ["2026-12-14", "2026-12-14", "2026-12-15", "2026-12-30", "2026-12-16", "2026-12-14", "2026-12-20", "2026-12-20", "2026-12-21"], "name": ["Budi Santoso", "Ani Wijaya", "Budi Santoso", "Citra Lestari", "Dewi  Anggraini", "Eka Putri", "Fajar Nugroho", "Gita", "Hadi Kusuma"],
                         "amount": [24000, 9000, 24000, 1250000, 50000, 7000, 15000, 15000, 80000]}, index=[1, 2, 3, 5, 8, 13, 21, 34, 55])
    bank = pd.DataFrame({"date": ["16/12/2026", "14/12/2026", "15/12/2026", "01/01/2027", "15/12/2026", "17/12/2026", "19/12/2026", "20/12/2026", "24/12/2026", "05/01/2026"], "sender": ["BUDI SANTOSO", "ANI WIJAYA", "budi  santosa", "CITRA LESTARY", "DEWI ANGGRAINI", "EKA PUTRI", "FAJAR NUGROHO", "RITA", "HADI KUSUMA", "ANI WIJAYA"],
                         "amount": ["Rp 24.000", "Rp 9.000", "Rp 24.000", "Rp 1.250.000", "Rp 50.000", "Rp 7.000", "Rp 15.000", "Rp 15.000", "Rp 80.000", "Rp 9.000"]}, index=[10, 20, 30, 40, 50, 60, 70, 80, 90, 95])
    t.case("reconcile(9 payments in the book, 10 at the bank)", reconcile, (book, bank), ([(1, 10), (2, 20), (3, 30), (5, 40)], [8, 13, 21, 34, 55], [50, 60, 70, 80, 90, 95]))
    t.case("reconcile(the last 3 payments, 10 at the bank)", reconcile, (book.iloc[-3:], bank), ([], [21, 34, 55], bank.index.tolist()))
    small = pd.DataFrame({"day": ["2026-01-05", "2026-01-03"], "name": ["ani wijaya", " Ani  Wijaya"], "amount": [9000, 9000]})
    t.case("reconcile(2 payments of Ani, 10 at the bank)", reconcile, (small, bank.iloc[::-1]), ([(0, 95)], [1], bank.index.tolist()[-2::-1]))


if __name__ == "__main__":
    _check_all("Checkpoint 9", [
        (worth_checking, _test_worth, (), ()),
        (working_hours, _test_hours, (), ()),
        (solve_puzzle, _test_puzzle, (), ()),
        (winning_move, _test_winning, (), ()),
        (how_sure, _test_sure, (), ()),
        (reconcile, _test_reconcile, (), ()),
    ])
