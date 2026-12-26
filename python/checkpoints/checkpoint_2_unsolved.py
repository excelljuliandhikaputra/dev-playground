"""
Checkpoint 2 - Data Analysis & Machine Learning (UNSOLVED)
Checkpoint 2 - Analisis Data & Machine Learning (BELUM DIKERJAKAN)
============================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 16-22 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_2_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 16-22. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_2_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_2_solved.py. / Simpan jawabanmu sebagai checkpoint_2_solved.py.
"""

import matplotlib
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import mean_absolute_error, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
DATA_FILE = HERE / "ice_tea_sales.csv"      # 120 made-up days at a canteen / 120 hari rekaan di kantin
FEATURES = ["temperature", "visitors"]


def clean_sales(df):
    """
    Task 1 / Soal 1
    EN: Return a clean copy: no duplicated rows (index 0, 1, 2, ...), a temperature outside 15 to 45 and
        visitors above 1000 become missing, and then all missing values of these two columns get the
        median of their column.
    ID: Kembalikan salinan yang bersih: tanpa baris ganda (index 0, 1, 2, ...), temperature di luar 15
        sampai 45 dan visitors di atas 1000 menjadi kosong, lalu semua nilai kosong di kedua kolom itu
        diisi median kolomnya.
    """
    pass


def average_line_chart(df, x_column, y_column):
    """
    Task 2 / Soal 2
    EN: Return a figure with a line chart of y_column against x_column, plus a dashed horizontal line at
        the average of y_column. The axis labels are the column names, the title is
        "<y_column> per <x_column>".
    ID: Kembalikan figure berisi grafik garis y_column terhadap x_column, ditambah garis horizontal
        putus-putus di rata-rata y_column. Label sumbunya nama kolom, judulnya "<y_column> per <x_column>".
    """
    pass


def unusual_days(df, column, limit):
    """
    Task 3 / Soal 3
    EN: Return a list with the "day" of every row whose value in `column` is more than `limit` standard
        deviations away from the average (in either direction), in the order of the table.
    ID: Kembalikan list berisi "day" dari setiap baris yang nilainya di `column` berjarak lebih dari
        `limit` simpangan baku dari rata-rata (ke arah mana pun), sesuai urutan tabel.
    """
    pass


def fit_line(x, y, rate, epochs):
    """
    Task 4 / Soal 4
    EN: Find the line w * x + b with gradient descent on the mean squared error, only with NumPy. Start
        with w = 0 and b = 0. Return a tuple (w, b, loss after the last step) of floats.
    ID: Cari garis w * x + b dengan gradient descent pada mean squared error, hanya dengan NumPy. Mulai
        dengan w = 0 dan b = 0. Kembalikan tuple (w, b, loss setelah langkah terakhir) berisi float.
    """
    pass


def honest_error(df, features, target, seed):
    """
    Task 5 / Soal 5
    EN: Split the table (test_size=0.25, random_state=seed), train a LinearRegression on the training
        part, and return a dict with the mean absolute error on the test part, 2 decimals: "model", and
        "baseline" (always guess the average of the training targets).
    ID: Bagi tabelnya (test_size=0.25, random_state=seed), latih LinearRegression dengan bagian training,
        lalu kembalikan dict berisi mean absolute error pada bagian test, 2 desimal: "model", dan
        "baseline" (selalu menebak rata-rata target training).
    """
    pass


def busy_day_alarm(df, features, border, threshold, seed):
    """
    Task 6 / Soal 6
    EN: A day is busy (1) when "ice_teas_sold" is at least `border`. Split the table (test_size=0.3,
        random_state=seed, same balance in both parts). Train a pipeline: fill holes with the median,
        standardize, LogisticRegression(). Sound the alarm on a test day when the chance of "busy" is at
        least `threshold`. Return a tuple (precision, recall) on the test part, 2 decimals.
    ID: Sebuah hari disebut ramai (1) kalau "ice_teas_sold" minimal `border`. Bagi tabelnya (test_size=0.3,
        random_state=seed, proporsi sama di kedua bagian). Latih sebuah pipeline: isi data kosong dengan
        median, standardisasi, LogisticRegression(). Bunyikan alarm pada hari test kalau peluang "ramai"
        minimal `threshold`. Kembalikan tuple (precision, recall) pada bagian test, 2 desimal.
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


def _clean():
    df = pd.read_csv(DATA_FILE).drop_duplicates().reset_index(drop=True)
    for column, low, high in (("temperature", 15, 45), ("visitors", 0, 1000)):
        good = sorted(value for value in df[column].tolist() if low <= value <= high)
        middle = (good[(len(good) - 1) // 2] + good[len(good) // 2]) / 2
        df[column] = [value if low <= value <= high else middle for value in df[column].tolist()]
    return df


def _test_clean(t):
    raw = pd.read_csv(DATA_FILE)
    t.case("clean_sales(ice tea sales)", clean_sales, (raw,), _clean())
    result = t.call("clean_sales(ice tea sales)", clean_sales, raw)
    t.ok("clean_sales(ice tea sales)", result.index.tolist() == list(range(len(result))), "the index must be 0, 1, 2, ...")
    small = pd.DataFrame({"day": [1, 1, 2, 3], "temperature": [30.0, 30.0, 99.0, 20.0], "visitors": [5.0, 5.0, None, 7.0]})
    t.case("clean_sales(4 rows)", clean_sales, (small,), pd.DataFrame({"day": [1, 2, 3], "temperature": [30.0, 25.0, 20.0], "visitors": [5.0, 6.0, 7.0]}))
    border = pd.DataFrame({"day": [1, 2, 3, 4, 5], "temperature": [15.0, 45.0, 14.9, 45.1, 30.0], "visitors": [1000.0, 1001.0, 5.0, 6.0, 7.0]})
    t.case("clean_sales(temperatures 15, 45, 14.9, 45.1, 30)", clean_sales, (border,),
           pd.DataFrame({"day": [1, 2, 3, 4, 5], "temperature": [15.0, 45.0, 30.0, 30.0, 30.0], "visitors": [1000.0, 6.5, 5.0, 6.0, 7.0]}))


def _test_chart(t):
    df = _clean()
    for x, y, table in (("day", "ice_teas_sold", df), ("temperature", "visitors", df.head(9))):
        label = f"average_line_chart(df, {x!r}, {y!r})"
        fig = t.call(label, average_line_chart, table, x, y)
        t.ok(label, hasattr(fig, "axes") and len(fig.axes) == 1, "return the figure with one chart")
        if t.problem is None:
            ax = fig.axes[0]
            lines = [line for line in ax.lines if len(line.get_xdata()) == len(table)]
            flat = [line for line in ax.lines if len(line.get_xdata()) == 2 and len(set(line.get_ydata())) == 1]
            t.ok(label, len(lines) == 1 and np.allclose(lines[0].get_ydata(), table[y]) and np.allclose(lines[0].get_xdata(), table[x]), "the line shows other data")
            t.ok(label, len(flat) == 1 and abs(flat[0].get_ydata()[0] - table[y].mean()) < 1e-6, "no horizontal line at the average")
            t.ok(label, bool(flat) and flat[0].get_linestyle() in ("--", ":", "-."), "the average line should be dashed")
            t.ok(label, (ax.get_xlabel(), ax.get_ylabel(), ax.get_title()) == (x, y, f"{y} per {x}"), "check the title and the axis labels")
        plt.close("all")


def _test_unusual(t):
    df = _clean()
    for column, limit in (("visitors", 1.8), ("temperature", 2), ("ice_teas_sold", 50)):
        values = df[column].tolist()
        mean = sum(values) / len(values)
        std = (sum((value - mean) ** 2 for value in values) / len(values)) ** 0.5
        t.case(f"unusual_days(df, {column!r}, {limit})", unusual_days, (df, column, limit),
               [day for day, value in zip(df["day"].tolist(), values) if abs(value - mean) > limit * std])


def _test_line(t):
    x = np.array([0.0, 1, 2, 3])
    for y, rate, epochs in ((2 * x + 5, 0.1, 500), (np.array([1.0, 0, 4, 2]), 0.05, 3), (7 - x, 0.05, 0)):
        w, b = 0.0, 0.0
        for epoch in range(epochs):
            errors = [w * a + b - c for a, c in zip(x, y)]
            w, b = w - rate * 2 * sum(e * a for e, a in zip(errors, x)) / 4, b - rate * 2 * sum(errors) / 4
        t.case(f"fit_line(x, y, {rate}, {epochs})", fit_line, (x, y, rate, epochs), (float(w), float(b), float(sum((w * a + b - c) ** 2 for a, c in zip(x, y)) / 4)))


def _test_honest(t):
    df = _clean()
    for features, seed in ((FEATURES, 0), (["temperature"], 5)):
        a, b, c, d = train_test_split(df[features], df["ice_teas_sold"], test_size=0.25, random_state=seed)
        guess = LinearRegression().fit(a, c).predict(b)
        want = {"model": float(np.mean([abs(p - q) for p, q in zip(guess, d)])), "baseline": float(np.mean([abs(c.mean() - q) for q in d]))}
        t.case(f"honest_error(df, {features}, 'ice_teas_sold', {seed})", honest_error, (df, features, "ice_teas_sold", seed), want, 0.0051)


def _test_alarm(t):
    df = _clean()
    df.loc[[3, 50], "visitors"] = np.nan
    for border, threshold, seed in ((150, 0.5, 1), (140, 0.3, 2), (150, 0.8, 1)):
        label_ = pd.Series([1 if sold >= border else 0 for sold in df["ice_teas_sold"]])
        a, b, c, d = train_test_split(df[FEATURES], label_, test_size=0.3, random_state=seed, stratify=label_)
        model = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), LogisticRegression()).fit(a, c)
        alarm = [chance >= threshold for chance in model.predict_proba(b)[:, 1]]
        hits = sum(1 for sound, real in zip(alarm, d) if sound and real == 1)
        t.case(f"busy_day_alarm(df, FEATURES, {border}, {threshold}, {seed})", busy_day_alarm, (df, FEATURES, border, threshold, seed),
               (hits / sum(alarm), hits / int(d.sum())), 0.0051)


if __name__ == "__main__":
    _check_all("Checkpoint 2", [
        (clean_sales, _test_clean, (), ()),
        (average_line_chart, _test_chart, (), ()),
        (unusual_days, _test_unusual, (), ("for", "while")),
        (fit_line, _test_line, (), ("LinearRegression", "polyfit")),
        (honest_error, _test_honest, (), ()),
        (busy_day_alarm, _test_alarm, (), ()),
    ])
