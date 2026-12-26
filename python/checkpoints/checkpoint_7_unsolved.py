"""
Checkpoint 7 - Patterns, Chance & Bytes (UNSOLVED)
Checkpoint 7 - Pola, Peluang & Byte (BELUM DIKERJAKAN)
======================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 45-47 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_7_unsolved.py
      "too slow" means: your answers are right, but you need a better idea.
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 45-47. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_7_unsolved.py
      "too slow" artinya: jawabanmu benar, tapi kamu butuh ide yang lebih baik.
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_7_solved.py. / Simpan jawabanmu sebagai checkpoint_7_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit


def fewest_days(savings, goal):
    """
    Task 1 / Soal 1
    EN: savings is a list: how much money you saved on each day (0 or more). What is the smallest number of days
        IN A ROW that together bring at least `goal` (larger than 0)? Return 0 if it is impossible.
    ID: savings adalah list: berapa uang yang kamu tabung setiap hari (0 atau lebih). Berapa jumlah hari
        BERTURUT-TURUT paling sedikit yang totalnya minimal `goal` (lebih dari 0)? Kembalikan 0 kalau mustahil.
    Example / Contoh: fewest_days([2, 3, 1, 2, 4, 3], 7)   -> 2   (4 + 3)
    """
    pass


def after_tests(share, found, false_alarm, results):
    """
    Task 2 / Soal 2
    EN: `share` of all people have an illness. A test is positive for `found` of the ill people, and for
        `false_alarm` of the healthy ones. One person takes the test several times; results is a list with True
        (positive) and False (negative), and every test is a new, independent try. How big is the chance that this
        person is ill? Not rounded.
    ID: Sebanyak `share` dari semua orang mengidap sebuah penyakit. Sebuah tes positif untuk `found` dari orang yang
        sakit, dan untuk `false_alarm` dari orang yang sehat. Satu orang menjalani tes itu beberapa kali;
        results adalah
        list berisi True (positif) dan False (negatif), dan setiap tes adalah percobaan baru yang terpisah. Seberapa
        besar peluang orang ini sakit? Tanpa pembulatan.
    Example / Contoh: after_tests(0.01, 0.9, 0.1, [True])   -> 0.0833 (about / sekitar)
    """
    pass


def read_records(data):
    """
    Task 3 / Soal 3
    EN: data is the content of a file, as bytes: one record after the other, without anything in between.
            1 byte     the kind: 1 = text, 2 = number
            2 bytes    the length of the content, "big"
            content    a text in UTF-8, or a whole number ("big", two's complement, so it can be negative)
        Return a list with all contents, as str and int. If the kind is unknown, or the file ends in the middle of a
        record, raise a ValueError.
    ID: data adalah isi sebuah file, berupa bytes: catatan demi catatan, tanpa apa pun di antaranya.
            1 byte     jenisnya: 1 = teks, 2 = angka
            2 byte     panjang isinya, "big"
            isi        teks dalam UTF-8, atau bilangan bulat ("big", two's complement, jadi bisa negatif)
        Kembalikan list berisi semua isinya, sebagai str dan int. Kalau jenisnya tidak dikenal, atau file-nya habis di
        tengah sebuah catatan, raise ValueError.
    Example / Contoh: read_records(bytes([1, 0, 2, 72, 105, 2, 0, 1, 255]))   -> ["Hi", -1]
    """
    pass


def ways_to_pay(coins, amount):
    """
    Task 4 / Soal 4
    EN: In how many different ways can you pay exactly `amount` with these coins? There are enough coins of
        every kind, and the order doesn't matter: 1 + 2 and 2 + 1 are the same way. Paying 0 is possible in
        one way.
    ID: Ada berapa cara berbeda untuk membayar tepat sebesar `amount` dengan koin-koin ini? Setiap jenis koin cukup
        banyak, dan urutannya tidak penting: 1 + 2 dan 2 + 1 adalah cara yang sama. Membayar 0 punya satu cara.
    Example / Contoh: ways_to_pay([1, 2, 5], 5)   -> 4   (5, 2+2+1, 2+1+1+1, 1+1+1+1+1)
    """
    pass


def chance_b_is_better(clicks_a, shown_a, clicks_b, shown_b, draws, rng):
    """
    Task 5 / Soal 5
    EN: Poster A was shown shown_a times and got clicks_a clicks, poster B in the same way. Nobody knows the
        real click rates, but rng.beta(1 + clicks, 1 + shown without a click) draws one possible rate. Draw a
        rate for both posters `draws` times, and return the share of draws in which B has the higher rate.
    ID: Poster A ditampilkan shown_a kali dan mendapat clicks_a klik, begitu juga poster B. Tidak ada yang
        tahu click rate yang sebenarnya, tapi rng.beta(1 + klik, 1 + tampil tanpa klik) mengambil satu
        kemungkinan. Ambil click rate untuk kedua poster sebanyak `draws` kali, dan kembalikan proporsi saat
        click rate B lebih tinggi.
    """
    pass


def meeting_times(calendars):
    """
    Task 6 / Soal 6
    EN: Every person has a calendar for one day, stored in ONE number: bit h is 1 if the person is busy in the
        hour from h to h + 1 (the last bit is hour 0; 2 ** 9 means busy from 9 to 10). calendars is a list of
        such numbers. Return all times between 8 and 18 o'clock when EVERYBODY is free, as a list of tuples
        (start, end), as long as possible and in order.
    ID: Setiap orang punya kalender untuk satu hari, disimpan dalam SATU angka: bit h bernilai 1 kalau orang
        itu sibuk pada jam h sampai h + 1 (bit terakhir adalah jam 0; 2 ** 9 berarti sibuk dari jam 9 sampai
        10). calendars adalah list berisi angka seperti itu. Kembalikan semua waktu antara jam 8 dan 18 saat
        SEMUA orang kosong, sebagai list berisi tuple (mulai, selesai), sepanjang mungkin dan berurutan.
    Example / Contoh: meeting_times([2 ** 9, 2 ** 9 + 2 ** 12])   -> [(8, 9), (10, 12), (13, 18)]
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

import random
import time


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _timed(t, label, func, args, expected):
    """The data grows step by step, so a slow answer stops at the first size that takes too long."""
    if t.problem:
        return
    start = time.perf_counter()
    got = t.call(label, func, *args)
    seconds = time.perf_counter() - start
    _show(t, label, expected, got)
    t.ok(label, seconds < 1, f"too slow: {seconds:.1f} seconds. The answer is right, but it needs a better idea")


def _test_days(t):
    rng = random.Random(1)
    cases = [([2, 3, 1, 2, 4, 3], 7), ([1, 1, 1], 4), ([1, 1, 1], 3), ([], 5), ([9], 9), ([0, 0, 5, 0, 5], 10), ([5, 1, 1, 1, 6], 6)]
    cases += [([rng.randint(0, 9) for _ in range(12)], rng.randint(1, 60)) for _ in range(12)]
    for savings, goal in cases:
        lengths = [b - a for a in range(len(savings)) for b in range(a + 1, len(savings) + 1) if sum(savings[a:b]) >= goal]
        _show(t, f"fewest_days({savings}, {goal})", min(lengths, default=0), t.call(f"fewest_days({savings}, {goal})", fewest_days, savings, goal))
    for size in (500, 1500, 4000, 20000):
        _timed(t, f"fewest_days({size} days with 1 each, {size // 4})", fewest_days, ([1] * size, size // 4), size // 4)


def _test_after(t):
    for share, found, false_alarm, results in ((0.01, 0.9, 0.1, [True]), (0.01, 0.9, 0.1, [True, True]), (0.01, 0.9, 0.1, []), (0.3, 0.8, 0.05, [False]), (0.3, 0.8, 0.05, [True, False, True]),
                                               (0.5, 1.0, 0.2, [True, False]), (0.2, 0.7, 0.0, [False, True])):
        odds = share / (1 - share)
        ill, healthy = math.prod(found if x else 1 - found for x in results), math.prod(false_alarm if x else 1 - false_alarm for x in results)
        t.case(f"after_tests({share}, {found}, {false_alarm}, {results})", after_tests, (share, found, false_alarm, results), odds * ill / (odds * ill + healthy))


def _record(value):
    content = value.encode("utf-8") if isinstance(value, str) else value.to_bytes(value.bit_length() // 8 + 1, "big", signed=True)
    return bytes([1 if isinstance(value, str) else 2]) + len(content).to_bytes(2, "big") + content


def _test_records(t):
    for values in (["Hi", -1], [], ["café 😀", "", 0], [300, -300, 127, -128, 70000], ["a" * 700, 5]):
        data = b"".join(_record(value) for value in values)
        label = f"read_records({str(data)[:70]}{'...' if len(str(data)) > 70 else ''})"
        _show(t, label, values, t.call(label, read_records, data))
    whole = _record("Hi") + _record(300)
    for data, reason in ((whole[:-1], "the last byte is missing"), (whole[:5] + bytes([2]), "only the kind of the second record is there"), (whole[:5] + bytes([1, 0]), "the length is cut in half"),
                         (whole + bytes([3, 0, 0]), "kind 3 is unknown"), (whole + bytes([0, 0, 1, 9]), "kind 0 is unknown")):
        t.current = f"read_records({data})"
        try:
            got = read_records(data)
            t.ok(t.current, False, f"expected a ValueError ({reason}), got {got!r}")
        except ValueError:
            pass


def _slow_ways(coins, amount):
    if amount == 0:
        return 1
    if amount < 0 or not coins:
        return 0
    return _slow_ways(coins, amount - coins[0]) + _slow_ways(coins[1:], amount)


def _test_ways(t):
    for coins, amount in (([1, 2, 5], 5), ([2], 3), ([5, 10], 0), ([], 4), ([5, 2, 1], 11), ([3, 7], 21), ([7], 7), ([4, 6, 9], 50)):
        t.case(f"ways_to_pay({coins}, {amount})", ways_to_pay, (coins, amount), _slow_ways(coins, amount))
    for amount, ways in ((60, 543), (120, 6093), (200, 46557), (300, 263992), (450, 1626161), (5000, 181457945013)):
        _timed(t, f"ways_to_pay([1, 3, 5, 10, 20, 50], {amount})", ways_to_pay, ([1, 3, 5, 10, 20, 50], amount), ways)


def _test_better(t):
    def part(x, y):
        return math.lgamma(x) + math.lgamma(y) - math.lgamma(x + y)
    for clicks_a, shown_a, clicks_b, shown_b in ((20, 100, 30, 100), (30, 100, 20, 100), (0, 0, 0, 0), (5, 20, 4, 43), (3, 4, 30, 40), (0, 10, 1, 200)):
        yes_a, no_a, yes_b, no_b = 1 + clicks_a, 1 + shown_a - clicks_a, 1 + clicks_b, 1 + shown_b - clicks_b
        truth = sum(math.exp(part(yes_a + i, no_a + no_b) - math.log(no_b + i) - part(1 + i, no_b) - part(yes_a, no_a)) for i in range(yes_b))
        label = f"chance_b_is_better({clicks_a}, {shown_a}, {clicks_b}, {shown_b}, 20000, rng)"
        number = _plain(t.call(label, chance_b_is_better, clicks_a, shown_a, clicks_b, shown_b, 20000, np.random.default_rng(5)))
        t.ok(label, _is_number(number), f"expected a number, got {number!r}")
        if t.problem:
            return
        t.ok(label, abs(number - truth) < 0.018, f"expected about {truth:.3f} (+- 0.018), got {number:.3f}")


def _test_meeting(t):
    rng = random.Random(2)
    days = [[2 ** 9, 2 ** 9 + 2 ** 12], [], [0, 0], [2 ** 24 - 1], [2 ** 8, 2 ** 17], [2 ** 7 + 2 ** 18], [sum(2 ** hour for hour in range(8, 18, 2))]]
    days += [[sum(2 ** hour for hour in range(24) if rng.random() < 0.2) for _ in range(rng.randint(1, 3))] for _ in range(8)]
    for calendars in days:
        free = "".join("x" if any(calendar // 2 ** hour % 2 for calendar in calendars) else "." for hour in range(24))
        expected = [(a, b) for a in range(8, 18) for b in range(a + 1, 19) if set(free[a:b]) == {"."} and (a == 8 or free[a - 1] == "x") and (b == 18 or free[b] == "x")]
        t.case(f"meeting_times({calendars})   (hours 8 to 17: {free[8:18]}, x = busy)", meeting_times, (calendars,), expected)


if __name__ == "__main__":
    _check_all("Checkpoint 7", [
        (fewest_days, _test_days, (), ()),
        (after_tests, _test_after, (), ()),
        (read_records, _test_records, (), ()),
        (ways_to_pay, _test_ways, (), ()),
        (chance_b_is_better, _test_better, (), ()),
        (meeting_times, _test_meeting, (), ()),
    ])
