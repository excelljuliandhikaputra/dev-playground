"""
Topic 41 - Time Series: Data with Dates Exercises (UNSOLVED)
Topik 41 - Latihan Data Waktu (BELUM DIKERJAKAN)
============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python time_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python time_exercises_solved.py --forecast
       This predicts the sales of a canteen with YOUR functions, and compares a model with simple guesses.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python time_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python time_exercises_solved.py --forecast
       Perintah ini meramal penjualan sebuah kantin dengan fungsi BUATANMU, dan membandingkan sebuah model
       dengan tebakan sederhana.

Words / Istilah:
    sales = a Series with dates as index and numbers as values.
            sebuah Series dengan tanggal sebagai index dan angka sebagai nilai.
    From Exercise 3 on, sales has every day exactly once, in the right order.
    Mulai Soal 3, sales berisi setiap hari tepat satu kali, dengan urutan yang benar.

Rules / Aturan:
    - Only use pandas and Topic 01-41 material. / Hanya pakai pandas dan materi Topik 01-41.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as time_exercises_solved.py.
Simpan jawabanmu sebagai time_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def to_sales(df):
    """
    Exercise 1 / Soal 1: From a table to a time series.
    EN: df has the columns "date" (text, day first: "25/12/2026") and "portions". Some days have more than one
        row, and the rows aren't in order. Return a Series: real dates as index, in the right order, and all
        portions of that day together as value.
    ID: df punya kolom "date" (teks, hari dulu: "25/12/2026") dan "portions". Beberapa hari punya lebih dari
        satu baris, dan barisnya tidak urut. Kembalikan sebuah Series: tanggal sungguhan sebagai index, dengan
        urutan yang benar, dan jumlah semua porsi di hari itu sebagai nilainya.
    Example / Contoh:
        02/01/2026  5  |  01/02/2026  7  |  02/01/2026  3   ->   2026-01-02: 8, 2026-02-01: 7
    """
    pass


def fill_days(sales):
    """
    Exercise 2 / Soal 2: The days that aren't there.
    EN: On days when the canteen was closed, there is no row at all. Return a new Series with every day from the
        first to the last date. The missing days get the value 0.
    ID: Di hari kantin tutup, barisnya tidak ada sama sekali. Kembalikan Series baru berisi setiap hari dari
        tanggal pertama sampai terakhir. Hari yang tidak ada mendapat nilai 0.
    """
    pass


def per_month(sales):
    """
    Exercise 3 / Soal 3: The month report.
    EN: Return a dict with the total of every month, in the right order. The keys are texts like "2026-12".
    ID: Kembalikan dict berisi total setiap bulan, dengan urutan yang benar. Key-nya teks seperti "2026-12".
    Example / Contoh: {"2026-11": 2410, "2026-12": 1985}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def weekday_averages(sales):
    """
    Exercise 4 / Soal 4: Which day is the busiest?
    EN: Return a dict with the average for every day of the week, rounded to 1 decimal. The keys are the English
        names, from "Monday" to "Sunday". Leave out weekdays that aren't in the data.
    ID: Kembalikan dict berisi rata-rata untuk setiap hari dalam seminggu, dibulatkan 1 desimal. Key-nya nama
        hari dalam bahasa Inggris, dari "Monday" sampai "Sunday". Hari yang tidak ada di data tidak usah
        ditulis.
    """
    pass


def smooth(sales, days):
    """
    Exercise 5 / Soal 5: Look through the noise.
    EN: Return a Series in which every day has the average of the last `days` days, that day included. The first
        days, which don't have enough days before them, get NaN.
    ID: Kembalikan Series yang nilai setiap harinya adalah rata-rata dari `days` hari terakhir, termasuk hari itu
        sendiri. Hari-hari pertama, yang belum punya cukup hari sebelumnya, mendapat NaN.
    """
    pass


def change_in_a_week(sales):
    """
    Exercise 6 / Soal 6: Better than last week?
    EN: Compare every day with the same weekday one week earlier. Return a Series with the change in percent,
        rounded to 1 decimal: 80 last week and 100 now is 25.0. Leave out days without a day one week earlier,
        and days for which that value was 0.
    ID: Bandingkan setiap hari dengan hari yang sama seminggu sebelumnya. Kembalikan Series berisi perubahannya
        dalam persen, dibulatkan 1 desimal: 80 minggu lalu dan 100 sekarang berarti 25.0. Hilangkan hari yang
        tidak punya hari seminggu sebelumnya, dan hari yang nilai seminggu sebelumnya 0.
    """
    pass


def split_by_time(sales, test_days):
    """
    Exercise 7 / Soal 7: The future is the test.
    EN: Return a tuple (train, test). test has the last test_days days, train everything before. Don't shuffle.
        If fewer than 7 days would be left for training, raise a ValueError.
    ID: Kembalikan tuple (train, test). test berisi test_days hari terakhir, train semua hari sebelumnya. Jangan
        diacak. Kalau yang tersisa untuk training kurang dari 7 hari, munculkan ValueError.
    """
    pass


def simple_forecasts(train, days):
    """
    Exercise 8 / Soal 8: Three guesses without a model.
    EN: Predict the next `days` days after the last day of train. Return a DataFrame with these dates as index and
        three columns:
            "last"    every day gets the last value of train
            "mean"    every day gets the average of train
            "season"  every day gets the value of the same weekday in the last 7 days of train
        A model is only useful if it beats these three.
    ID: Ramal `days` hari berikutnya setelah hari terakhir di train. Kembalikan DataFrame dengan tanggal-tanggal
        itu sebagai index dan tiga kolom:
            "last"    setiap hari mendapat nilai terakhir di train
            "mean"    setiap hari mendapat rata-rata train
            "season"  setiap hari mendapat nilai hari yang sama di 7 hari terakhir train
        Sebuah model hanya berguna kalau mengalahkan ketiganya.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def make_features(sales):
    """
    Exercise 9 / Soal 9 (Challenge): Only what you knew yesterday.
    EN: Make a table for a model that predicts one day ahead. Return a DataFrame with the dates as index and these
        columns, in this order:
            "yesterday"  the value of the day before
            "last_week"  the value 7 days before
            "mean_7"     the average of the 7 days BEFORE this day (without this day!)
            "weekday"    0 for Monday to 6 for Sunday
            "target"     the value of this day
        Leave out the first days, for which not everything is known.
    ID: Buat tabel untuk model yang meramal satu hari ke depan. Kembalikan DataFrame dengan tanggal sebagai index
        dan kolom-kolom ini, sesuai urutan:
            "yesterday"  nilai hari sebelumnya
            "last_week"  nilai 7 hari sebelumnya
            "mean_7"     rata-rata 7 hari SEBELUM hari ini (tanpa hari ini!)
            "weekday"    0 untuk Senin sampai 6 untuk Minggu
            "target"     nilai hari ini
        Hilangkan hari-hari pertama yang datanya belum lengkap.
    """
    pass


def backtest(sales, forecast, first, days):
    """
    Exercise 10 / Soal 10 (Challenge): Travel back in time.
    EN: One test period can be lucky. So pretend several times that you are in the past. forecast is a function:
        forecast(train, days) gives a list with `days` predictions.
            round 1: train = the first `first` days, predict the next `days` days
            round 2: train = the first `first` + `days` days, predict the next `days` days, and so on,
            as long as there are `days` real values left to compare with.
        Return a list with the mean absolute error of every round, rounded to 2 decimals.
    ID: Satu periode uji bisa saja kebetulan bagus. Jadi berpura-puralah beberapa kali berada di masa lalu.
        forecast adalah sebuah fungsi: forecast(train, days) memberi list berisi `days` ramalan.
            putaran 1: train = `first` hari pertama, ramal `days` hari berikutnya
            putaran 2: train = `first` + `days` hari pertama, ramal `days` hari berikutnya, dan seterusnya,
            selama masih ada `days` nilai asli untuk dibandingkan.
        Kembalikan list berisi mean absolute error setiap putaran, dibulatkan 2 desimal.
    """
    pass


# ---------------------------------------------------------------------------
# THE CANTEEN (finished) / KANTIN (sudah jadi)
# EN: python time_exercises_solved.py --forecast     needs scikit-learn
# ---------------------------------------------------------------------------

def forecast_canteen():
    from sklearn.ensemble import RandomForestRegressor

    sales = fill_days(to_sales(pd.read_csv(Path(__file__).with_name("canteen_sales.csv"))))
    print(f"{len(sales)} days, {sales.index[0]:%d %b %Y} to {sales.index[-1]:%d %b %Y}\n")
    print("Average per weekday:", weekday_averages(sales), "\n")

    print("Backtest: predict 14 days, 8 times. Average error in portions per day")
    for name in ("last", "mean", "season"):
        errors = backtest(sales, lambda train, days: simple_forecasts(train, days)[name].tolist(), len(sales) - 8 * 14, 14)
        print(f"  {name:<8}{np.mean(errors):>6.1f}   rounds: {errors}")

    table = make_features(sales)
    train, test = table.iloc[:-112], table.iloc[-112:]
    columns = ["yesterday", "last_week", "mean_7", "weekday"]
    model = RandomForestRegressor(n_estimators=300, min_samples_leaf=3, random_state=0)
    model.fit(train[columns], train["target"])
    print("\nOne day ahead, the last 112 days")
    for name, guesses in (("yesterday", test["yesterday"]), ("mean_7", test["mean_7"]), ("last_week", test["last_week"]),
                          ("model", model.predict(test[columns]))):
        print(f"  {name:<10}{np.abs(test['target'] - guesses).mean():>6.1f}")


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


def _days(values, start="2026-11-02"):
    return pd.Series(values, index=pd.date_range(start, periods=len(values)))


def _noise(days, seed, start="2026-03-04"):
    rng = np.random.default_rng(seed)
    return _days([int(value) for value in rng.integers(5, 90, size=days)], start)


def _test_to_sales(t):
    for rows in ([("02/01/2026", 5), ("01/02/2026", 7), ("02/01/2026", 3)], [("31/12/2025", 4), ("13/02/2026", 1), ("01/01/2026", 9)],
                 [("05/06/2026", 2)], [("10/11/2026", 1), ("11/10/2026", 2), ("10/11/2026", 1), ("09/12/2025", 8)]):
        totals = {}
        for text, portions in rows:
            day, month, year = text.split("/")
            date = pd.Timestamp(int(year), int(month), int(day))
            totals[date] = totals.get(date, 0) + portions
        expected = pd.Series([totals[date] for date in sorted(totals)], index=sorted(totals))
        got = t.call(f"to_sales({rows})", to_sales, pd.DataFrame(rows, columns=["date", "portions"]))
        t.ok(t.current, isinstance(got, pd.Series) and isinstance(got.index, pd.DatetimeIndex), "expected a Series with real dates as index")
        problem = _difference(expected, got)
        t.ok(t.current, problem is None, problem)


def _test_fill(t):
    for dates, values in ((["2026-02-26", "2026-03-02", "2026-03-03"], [4, 6, 1]), (["2026-01-01", "2026-01-02"], [3, 8]), (["2026-05-05"], [2]),
                          (["2025-12-30", "2026-01-02"], [1, 0])):
        known = dict(zip(pd.to_datetime(dates), values))
        every = pd.date_range(dates[0], dates[-1])
        t.case(f"fill_days({dict(zip(dates, values))})", fill_days, (pd.Series(values, index=pd.to_datetime(dates)),),
               pd.Series([known.get(day, 0) for day in every], index=every))


def _test_weekdays(t):
    names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for sales in (_noise(30, 1), _noise(9, 2, "2026-12-26"), _days([10, 20, 31], "2026-12-25")):
        expected = {}
        for number, name in enumerate(names):
            values = [value for day, value in zip(sales.index, sales.tolist()) if day.weekday() == number]
            if values:
                expected[name] = round(sum(values) / len(values), 1)
        t.case(f"weekday_averages({len(sales)} days from {sales.index[0]:%Y-%m-%d})", weekday_averages, (sales,), expected, 0.0051)


def _test_smooth(t):
    for sales, days in ((_days([10, 20, 60, 10, 20]), 3), (_noise(20, 3), 7), (_noise(5, 4), 1), (_days([4, 8]), 3)):
        values = sales.tolist()
        expected = [sum(values[i - days + 1:i + 1]) / days if i >= days - 1 else float("nan") for i in range(len(values))]
        t.case(f"smooth({values}, {days})", smooth, (sales, days), pd.Series(expected, index=sales.index))


def _test_change(t):
    for sales in (_days([80, 10, 0, 40, 30, 1, 5, 100, 5, 9, 0, 30, 25, 5]), _noise(24, 5), _days([1, 2, 3])):
        values, dates, expected = sales.tolist(), [], []
        for i in range(7, len(values)):
            if values[i - 7] != 0:
                dates.append(sales.index[i])
                expected.append(round((values[i] - values[i - 7]) / values[i - 7] * 100, 1))
        t.case(f"change_in_a_week({values})", change_in_a_week, (sales,), pd.Series(expected, index=pd.DatetimeIndex(dates), dtype=float), 0.0051)


def _test_split(t):
    for sales, days in ((_noise(20, 6), 5), (_noise(10, 7), 3), (_noise(9, 8), 1)):
        t.case(f"split_by_time({len(sales)} days, {days})", split_by_time, (sales, days), (sales.iloc[:len(sales) - days], sales.iloc[len(sales) - days:]))
    for length, days in ((10, 4), (5, 9)):
        label = f"split_by_time({length} days, {days})"
        try:
            t.call(label, split_by_time, _noise(length, 9), days)
            t.ok(label, False, "expected a ValueError")
        except ValueError:
            pass


def _columns(t, label, got, names):
    t.ok(label, isinstance(got, pd.DataFrame), f"expected a DataFrame, got a {type(got).__name__}")
    if isinstance(got, pd.DataFrame):
        t.ok(label, got.columns.tolist() == names, f"columns: expected {names}, got {got.columns.tolist()}")
    return t.problem is None


def _test_simple(t):
    for sales, days in ((_days([1, 2, 3, 4, 5, 6, 7, 8, 9]), 3), (_noise(30, 10, "2026-12-01"), 16), (_noise(8, 11), 7)):
        label = f"simple_forecasts({len(sales)} days until {sales.index[-1]:%Y-%m-%d}, {days})"
        got, values = t.call(label, simple_forecasts, sales, days), sales.tolist()
        dates = pd.DatetimeIndex([sales.index[-1] + pd.Timedelta(days=i + 1) for i in range(days)])
        if _columns(t, label, got, ["last", "mean", "season"]):
            for name, expected in (("last", [values[-1]] * days), ("mean", [sum(values) / len(values)] * days),
                                   ("season", [values[len(values) - 7 + i % 7] for i in range(days)])):
                problem = _difference(pd.Series(expected, index=dates), got[name])
                t.ok(label, problem is None, f"column {name!r}, {problem}")


def _test_features(t):
    for sales in (_noise(12, 12), _noise(25, 13, "2026-12-20"), _noise(8, 14)):
        label = f"make_features({len(sales)} days from {sales.index[0]:%Y-%m-%d})"
        got, values = t.call(label, make_features, sales), sales.tolist()
        known = range(7, len(values))
        if _columns(t, label, got, ["yesterday", "last_week", "mean_7", "weekday", "target"]):
            for name, expected in (("yesterday", [values[i - 1] for i in known]), ("last_week", [values[i - 7] for i in known]),
                                   ("mean_7", [sum(values[i - 7:i]) / 7 for i in known]), ("weekday", [sales.index[i].weekday() for i in known]),
                                   ("target", [values[i] for i in known])):
                problem = _difference(pd.Series(expected, index=sales.index[7:]), got[name])
                t.ok(label, problem is None, f"column {name!r}, {problem}")


def _test_backtest(t):
    def last(train, days):
        return [train.tolist()[-1]] * days

    def last_and_day(train, days):
        return [train.tolist()[-1] + len(train) + number for number in range(days)]

    for forecast in (last, last_and_day):
        for sales, first, days in ((_days([10, 20, 30, 40, 50, 60, 70, 80]), 4, 2), (_noise(23, 15), 8, 5), (_noise(10, 16), 9, 1), (_noise(17, 17), 7, 3), (_noise(9, 17), 7, 3)):
            values, expected = sales.tolist(), []
            now = first
            while now + days <= len(values):
                guesses = forecast(sales.iloc[:now], days)
                expected.append(round(sum(abs(values[now + i] - guesses[i]) for i in range(days)) / days, 2))
                now += days
            t.case(f"backtest({len(values)} days, {forecast.__name__}, {first}, {days})", backtest, (sales, forecast, first, days), expected, 0.0051)


def _month_cases():
    return [((_days([5] * 40, "2026-10-25"),), {"2026-10": 35, "2026-11": 150, "2026-12": 15}),
            ((_days([1, 2, 3, 4], "2025-12-30"),), {"2025-12": 3, "2026-01": 7}),
            ((_days([0] * 28 + [2], "2026-02-01"),), {"2026-02": 0, "2026-03": 2})]


if __name__ == "__main__":
    if "--forecast" in sys.argv:
        forecast_canteen()
        raise SystemExit
    _check_all("Topic 41", [
        (to_sales, _test_to_sales, (), ("for",)),
        (fill_days, _test_fill, (), ("for", "while")),
        (per_month, _cases(per_month, "per_month", _month_cases()), (), ()),
        (weekday_averages, _test_weekdays, (), ()),
        (smooth, _test_smooth, (), ("for", "while")),
        (change_in_a_week, _test_change, (), ("for", "while")),
        (split_by_time, _test_split, (), ()),
        (simple_forecasts, _test_simple, (), ()),
        (make_features, _test_features, (), ("for", "while")),
        (backtest, _test_backtest, (), ()),
    ])
