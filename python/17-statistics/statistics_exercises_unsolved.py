"""
Topic 17 - Statistics Exercises (UNSOLVED)
Topik 17 - Latihan Statistik (BELUM DIKERJAKAN)
===============================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python statistics_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Before you code, work out the first example with a calculator. Then you
       know what the code must do.

ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python statistics_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Sebelum menulis kode, hitung contoh pertama dengan kalkulator. Dengan
       begitu kamu tahu apa yang harus dilakukan kodemu.

Rules / Aturan:
    - Only use Topic 01-17 material. / Hanya pakai materi Topik 01-17.
    - No loops (for, while): work on whole arrays and columns.
      Tanpa loop (for, while): olah seluruh array dan kolom sekaligus.
    - Round only at the END, never in the middle of a calculation.
      Bulatkan hanya di AKHIR, jangan di tengah perhitungan.
    - NO HARDCODING, and never change the data you receive.
      JANGAN HARDCODE, dan jangan ubah data yang kamu terima.
    - Don't rename functions or parameters, don't edit the checker.
      Jangan ganti nama fungsi atau parameter, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as statistics_exercises_solved.py.
Simpan jawabanmu sebagai statistics_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError:
    print("NumPy or pandas is not installed. Run: python -m pip install numpy pandas")
    print("NumPy atau pandas belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

from pathlib import Path

HERE = Path(__file__).parent
DATA_FILE = HERE / "study_habits.csv"       # 120 made-up students / 120 mahasiswa rekaan
habits = pd.read_csv(DATA_FILE)


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def center(values):
    """
    Exercise 1 / Soal 1: Mean, median and mode.
    EN: `values` is a list. Return a tuple (mean, median, mode), mean and median
        rounded to 2 decimals. If several values are the most frequent, take the
        smallest one (that is the first item of pandas .mode()).
    ID: `values` adalah list. Kembalikan tuple (mean, median, mode), mean dan
        median dibulatkan 2 desimal. Kalau ada beberapa nilai yang paling sering,
        ambil yang terkecil (yaitu item pertama dari .mode() milik pandas).
    Examples / Contoh:
        center([70, 80, 80, 95])   -> (81.25, 80.0, 80)
        center([3, 1, 3, 1, 9])    -> (3.4, 3.0, 1)
    """
    pass


def spread(values):
    """
    Exercise 2 / Soal 2: Range and two kinds of standard deviation.
    EN: Return a tuple (range, std of a population, std of a sample). Range =
        highest - lowest. Population: ddof=0. Sample: ddof=1. Round to 2 decimals.
    ID: Kembalikan tuple (range, std populasi, std sampel). Range = tertinggi -
        terendah. Populasi: ddof=0. Sampel: ddof=1. Bulatkan 2 desimal.
    Examples / Contoh:
        spread([60, 70, 80])      -> (20, 8.16, 10.0)
        spread([5, 5, 5, 5])      -> (0, 0.0, 0.0)
    """
    pass


def quartiles(values):
    """
    Exercise 3 / Soal 3: Q1, median, Q3 and IQR.
    EN: Return a tuple (q1, median, q3, iqr), each rounded to 2 decimals.
        Use np.percentile.
    ID: Kembalikan tuple (q1, median, q3, iqr), masing-masing dibulatkan 2
        desimal. Pakai np.percentile.
    Examples / Contoh:
        quartiles([10, 15, 20, 25, 30, 35, 120])   -> (17.5, 25.0, 32.5, 15.0)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def find_outliers(values):
    """
    Exercise 4 / Soal 4: Which values are unusual?
    EN: Return a sorted Python LIST with the values below Q1 - 1.5 * IQR or above
        Q3 + 1.5 * IQR. No outliers -> an empty list.
        (Don't use the rounded numbers of Exercise 3 here.)
    ID: Kembalikan LIST Python terurut berisi nilai di bawah Q1 - 1.5 * IQR atau
        di atas Q3 + 1.5 * IQR. Tidak ada outlier -> list kosong.
        (Jangan pakai angka Soal 3 yang sudah dibulatkan.)
    Examples / Contoh:
        find_outliers([10, 15, 20, 25, 30, 35, 120])   -> [120]
        find_outliers([60, 65, 70, 75])                -> []
    """
    pass


def z_scores(values):
    """
    Exercise 5 / Soal 5: Standardize a list of numbers.
    EN: Return a NumPy array with z = (value - mean) / std (ddof=0), rounded to
        2 decimals. If the std is 0 (all values equal), return an array of zeros
        with the same length instead of dividing by zero.
    ID: Kembalikan array NumPy berisi z = (nilai - mean) / std (ddof=0),
        dibulatkan 2 desimal. Kalau std-nya 0 (semua nilai sama), kembalikan array
        berisi nol dengan panjang yang sama, jangan membagi dengan nol.
    Examples / Contoh:
        z_scores([60, 70, 80])   -> array([-1.22, 0.0, 1.22])
        z_scores([5, 5])         -> array([0.0, 0.0])
    """
    pass


def min_max_columns(table):
    """
    Exercise 6 / Soal 6: Scale every column to 0-1.
    EN: `table` is a 2D array (rows = students, columns = features). Return a new
        array in which every COLUMN goes from 0 (its lowest) to 1 (its highest),
        rounded to 2 decimals. No column has only equal values.
    ID: `table` adalah array 2D (baris = mahasiswa, kolom = fitur). Kembalikan
        array baru yang setiap KOLOM-nya bernilai dari 0 (terendahnya) sampai 1
        (tertingginya), dibulatkan 2 desimal. Tidak ada kolom yang nilainya sama
        semua.
    Examples / Contoh:
        min_max_columns(np.array([[2, 100], [4, 300], [6, 200]]))
            -> array([[0.0, 0.0], [0.5, 1.0], [1.0, 0.5]])
    """
    pass


def correlation_text(x, y):
    """
    Exercise 7 / Soal 7: Correlation in words.
    EN: Calculate the correlation r of x and y, rounded to 2 decimals. Return a
        tuple (r, text). The text depends on the rounded r:
            r >= 0.7  "strong positive"     r <= -0.7  "strong negative"
            r >= 0.3  "weak positive"       r <= -0.3  "weak negative"
            otherwise "no clear relation"
    ID: Hitung korelasi r dari x dan y, dibulatkan 2 desimal. Kembalikan tuple
        (r, teks). Teksnya tergantung r yang sudah dibulatkan (lihat di atas).
    Examples / Contoh:
        correlation_text([1, 2, 3, 4], [10, 20, 30, 40])   -> (1.0, 'strong positive')
        correlation_text([1, 2, 3, 4], [5, 1, 1, 5])       -> (0.0, 'no clear relation')
    """
    pass


def chance_of_total(total, tries, seed):
    """
    Exercise 8 / Soal 8: A probability by simulation.
    EN: How often do two dice add up to AT LEAST `total`? Make a generator with
        np.random.default_rng(seed). Call its integers() ONCE to throw two dice
        `tries` times: size=(tries, 2), numbers 1 to 6. Return the share of throws
        with a sum >= total, rounded to 3 decimals.
    ID: Seberapa sering dua dadu berjumlah MINIMAL `total`? Buat generator dengan
        np.random.default_rng(seed). Panggil integers() SEKALI untuk melempar dua
        dadu sebanyak `tries` kali: size=(tries, 2), angka 1 sampai 6. Kembalikan
        proporsi lemparan yang jumlahnya >= total, dibulatkan 3 desimal.
    Examples / Contoh:
        chance_of_total(10, 100_000, 1)   -> 0.165   (theory / teori: 6/36 = 0.167)
        chance_of_total(2, 500, 3)        -> 1.0
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def strongest_feature(df, target, ignore):
    """
    Exercise 9 / Soal 9 (Challenge): Which column tells the most about the target?
    EN: Look at the correlation of every NUMBER column with the column `target`.
        Leave out the target itself and the columns in the list `ignore`. Return a
        tuple (column name, r) for the STRONGEST one: the largest distance from 0,
        so -0.9 beats 0.5. r keeps its sign, rounded to 2 decimals.
        Tip: .drop(labels) removes labels from a Series, .abs() makes everything
        positive, .idxmax() gives the LABEL of the highest value.
    ID: Lihat korelasi setiap kolom ANGKA dengan kolom `target`. Jangan ikutkan
        target itu sendiri dan kolom-kolom di list `ignore`. Kembalikan tuple
        (nama kolom, r) untuk yang TERKUAT: jaraknya paling jauh dari 0, jadi -0.9
        mengalahkan 0.5. Tanda r tetap, dibulatkan 2 desimal.
        Tips: .drop(label) membuang label dari Series, .abs() membuat semuanya
        positif, .idxmax() memberi LABEL dari nilai tertinggi.
    Examples / Contoh:
        strongest_feature(habits, "final_score", ["student_id"])   -> ('study_hours', 0.8)
        strongest_feature(habits, "final_score", ["student_id", "study_hours"])
            -> ('attendance', 0.44)
    """
    pass


def compare_groups(df, group_column, value_column):
    """
    Exercise 10 / Soal 10 (Challenge): Means with a 95% confidence interval.
    EN: Return a DataFrame with one row per group (A-Z) and these columns:
            <group_column>, "count", "mean", "low", "high"
        low  = mean - 1.96 * std / sqrt(count)
        high = mean + 1.96 * std / sqrt(count)      (std with ddof=1, like pandas)
        Round mean, low and high to 2 decimals, at the very end.
        If the intervals of two groups overlap a lot, you can't really say that one
        group is better.
        Tip: groupby + agg(count=..., mean=..., std=...), then new columns.
    ID: Kembalikan DataFrame dengan satu baris per kelompok (A-Z) dan kolom di atas.
        Rumus low dan high ada di atas (std dengan ddof=1, seperti pandas).
        Bulatkan mean, low, dan high 2 desimal, di bagian paling akhir.
        Kalau interval dua kelompok banyak bertumpuk, kamu belum bisa bilang salah
        satu kelompok lebih baik.
        Tips: groupby + agg(count=..., mean=..., std=...), lalu kolom baru.
    Examples / Contoh:
        compare_groups(habits, "program", "final_score")
            ->                program  count   mean    low   high
               0         Data Science     36  68.58  64.46  72.71
               1          Informatics     52  70.17  67.01  73.34
               2  Information Systems     32  66.05  62.85  69.25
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


def _small():
    return pd.DataFrame({"city": ["Malang", "Blitar", "Malang", "Blitar", "Malang", "Blitar"],
                         "coffee": [5, 1, 4, 2, 6, 3], "sleep": [4, 9, 5, 7, 3, 7],
                         "points": [40, 95, 55, 80, 30, 70]})


if __name__ == "__main__":
    _loops = ("for", "while")
    _habits = pd.read_csv(DATA_FILE)
    _table = np.array([[1.0, 50, 7], [3, 70, 9], [2, 100, 8], [5, 60, 17]])
    _check_all("Topic 17 - Statistics Exercises", [
        (center, _cases(center, "center", [
            (([70, 80, 80, 95],), (81.25, 80.0, 80)),
            (([3, 1, 3, 1, 9],), (3.4, 3.0, 1)),
            (([10, 20, 40],), (23.33, 20.0, 10))]), (), _loops),
        (spread, _cases(spread, "spread", [
            (([60, 70, 80],), (20, 8.16, 10.0)),
            (([5, 5, 5, 5],), (0, 0.0, 0.0)),
            (([1, 2, 4, 9, 30],), (29, 10.76, 12.03))]), (), _loops),
        (quartiles, _cases(quartiles, "quartiles", [
            (([10, 15, 20, 25, 30, 35, 120],), (17.5, 25.0, 32.5, 15.0)),
            (([4, 1, 3, 2],), (1.75, 2.5, 3.25, 1.5)),
            (([12.31, 15.72, 11.48, 19.97, 14.06, 13.13],), (12.52, 13.6, 15.3, 2.79))]), ("percentile",), _loops),
        (find_outliers, _cases(find_outliers, "find_outliers", [
            (([10, 15, 20, 25, 30, 35, 120],), [120]),
            (([60, 65, 70, 75],), []),
            (([14, 4, 6, 8, -2],), []),
            (([15, 4, 6, 8, -3],), [-3, 15]),
            (([90, 50, 52, 51, 49, 48, 53, 1, 95],), [1, 90, 95])]), (), _loops),
        (z_scores, _cases(z_scores, "z_scores", [
            (([60, 70, 80],), np.array([-1.22, 0.0, 1.22])),
            (([5, 5],), np.array([0.0, 0.0])),
            (([1, 2, 3, 10],), np.array([-0.85, -0.57, -0.28, 1.7]))]), (), _loops),
        (min_max_columns, _cases(min_max_columns, "min_max_columns", [
            ((np.array([[2, 100], [4, 300], [6, 200]]),), np.array([[0.0, 0.0], [0.5, 1.0], [1.0, 0.5]])),
            ((_table,), np.array([[0.0, 0.0, 0.0], [0.5, 0.4, 0.2], [0.25, 1.0, 0.1], [1.0, 0.2, 1.0]])),
            ((np.array([[0, 1], [1, 5], [7, 8]]),), np.array([[0.0, 0.0], [0.14, 0.57], [1.0, 1.0]]))]), (), _loops),
        (correlation_text, _cases(correlation_text, "correlation_text", [
            (([1, 2, 3, 4], [10, 20, 30, 40]), (1.0, 'strong positive')),
            (([1, 2, 3, 4], [5, 1, 1, 5]), (0.0, 'no clear relation')),
            (([1, 2, 3, 4], [9, 7, 8, 1]), (-0.83, 'strong negative')),
            (([1, 2, 3, 4, 5], [2, 9, 3, 4, 9]), (0.42, 'weak positive')),
            (([1, 2, 3, 4, 5], [9, 2, 8, 7, 2]), (-0.42, 'weak negative')),
            (([1, 2, 3, 4, 5], [2, 3, 1, 4, 5]), (0.7, 'strong positive')),
            (([1, 2, 3, 4, 5], [3, 1, 5, 2, 4]), (0.3, 'weak positive')),
            (([1, 2, 3, 4, 5], [4, 3, 5, 2, 1]), (-0.7, 'strong negative')),
            (([1, 2, 3, 4, 5], [3, 5, 1, 4, 2]), (-0.3, 'weak negative'))]), (), _loops),
        (chance_of_total, _cases(chance_of_total, "chance_of_total", [
            ((10, 100_000, 1), 0.165),
            ((2, 500, 3), 1.0),
            ((7, 20_000, 5), 0.583)]), (), _loops),
        (strongest_feature, _cases(strongest_feature, "strongest_feature", [
            ((_habits, "final_score", ["student_id"]), ('study_hours', 0.8)),
            ((_habits, "final_score", ["student_id", "study_hours"]),
             ('attendance', 0.44)),
            ((_small(), "sleep", []), ('points', 0.99)),
            ((_small(), "points", []), ('coffee', -1.0))]), (), _loops),
        (compare_groups, _cases(compare_groups, "compare_groups", [
            ((_habits, "program", "final_score"), pd.DataFrame({'program': ['Data Science', 'Informatics', 'Information Systems'],
                     'count': [36, 52, 32], 'mean': [68.58, 70.17, 66.05], 'low': [64.46, 67.01, 62.85],
                     'high': [72.71, 73.34, 69.25]})),
            ((_small(), "city", "points"), pd.DataFrame({'city': ['Blitar', 'Malang'], 'count': [3, 3], 'mean': [81.67,
                     41.67], 'low': [67.43, 27.43], 'high': [95.91, 55.91]}))]), ("groupby",), _loops),
    ])
