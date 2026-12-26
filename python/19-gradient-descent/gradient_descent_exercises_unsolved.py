"""
Topic 19 - Gradient Descent Exercises (UNSOLVED)
Topik 19 - Latihan Gradient Descent (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code. Go in order: later exercises
       REUSE earlier ones. At Exercise 7 you have trained a model yourself.
    2. Run:  python gradient_descent_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Kerjakan berurutan: soal
       belakang MEMAKAI ULANG soal sebelumnya. Di Soal 7 kamu sudah melatih
       sebuah model sendiri.
    2. Jalankan:  python gradient_descent_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use Topic 01-19 material (NumPy, no scikit-learn).
      Hanya pakai materi Topik 01-19 (NumPy, tanpa scikit-learn).
    - A loop is only for steps and epochs, never for the rows of the data.
      Loop hanya untuk langkah dan epoch, bukan untuk baris data.
    - error is always: prediction - real value
      error selalu: prediksi - nilai sebenarnya
    - Don't round, unless the exercise says so. The checker allows tiny differences.
      Jangan membulatkan, kecuali diminta soal. Checker menerima selisih kecil.
    - Don't rename functions or parameters, don't edit the checker.
      Jangan ganti nama fungsi atau parameter, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as gradient_descent_exercises_solved.py.
Simpan jawabanmu sebagai gradient_descent_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError:
    print("NumPy or pandas is not installed. Run: python -m pip install numpy pandas")
    print("NumPy atau pandas belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

HOURS = np.array([1.0, 2.0, 3.0, 4.0])
SCORES = np.array([52.0, 54.0, 56.0, 58.0])     # = 2 * HOURS + 50


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def predict(x, w, b):
    """
    Exercise 1 / Soal 1: The model.
    EN: Return the predictions w * x + b (x is an array).
    ID: Kembalikan prediksinya, w * x + b (x adalah array).
    Example / Contoh:
        predict(HOURS, 10, 20)   -> array([30.0, 40.0, 50.0, 60.0])
    """
    pass


def mse(real, prediction):
    """
    Exercise 2 / Soal 2: The loss.
    EN: Return the mean squared error as a float.
    ID: Kembalikan mean squared error sebagai float.
    Examples / Contoh:
        mse(np.array([1.0, 2.0]), np.array([1.0, 5.0]))   -> 4.5
        mse(SCORES, SCORES)                               -> 0.0
    """
    pass


def slope_at(f, x, h=0.0001):
    """
    Exercise 3 / Soal 3: Measure a slope.
    EN: f is a FUNCTION. Return its slope at x: (f(x + h) - f(x - h)) / (2 * h)
    ID: f adalah sebuah FUNGSI. Kembalikan kemiringannya di x (rumus di atas).
    Example / Contoh:
        slope_at(lambda x: x ** 2, 3)   -> 6.0  (almost / hampir)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def walk_downhill(f, start, rate, steps):
    """
    Exercise 4 / Soal 4: Gradient descent in one dimension.
    EN: Start at x = start. Repeat `steps` times: x = x - rate * slope (use
        slope_at). Return a LIST with every x, the start included, so its length is
        steps + 1.
    ID: Mulai di x = start. Ulangi `steps` kali: x = x - rate * kemiringan (pakai
        slope_at). Kembalikan LIST berisi setiap x, termasuk start, jadi panjangnya
        steps + 1.
    Example / Contoh:
        walk_downhill(lambda x: (x - 3) ** 2, 10, 0.5, 2)
            -> [10, 3.0, 3.0]  (almost / hampir)
    """
    pass


def gradients(x, real, w, b):
    """
    Exercise 5 / Soal 5: The slopes of the two knobs.
    EN: Return a tuple (dw, db) of floats:
            error = prediction - real     dw = 2 * mean(error * x)     db = 2 * mean(error)
    ID: Kembalikan tuple (dw, db) berisi float, dengan rumus di atas.
    Example / Contoh:
        gradients(HOURS, SCORES, 10, 20)   -> (-30.0, -20.0)
    """
    pass


def train_step(x, real, w, b, rate):
    """
    Exercise 6 / Soal 6: Turn the knobs once.
    EN: Calculate both gradients, then return the NEW values as a tuple (w, b).
    ID: Hitung kedua gradien, lalu kembalikan nilai BARU sebagai tuple (w, b).
    Example / Contoh:
        train_step(HOURS, SCORES, 0.0, 0.0, 0.05)   -> (14.0, 5.5)
    """
    pass


def train(x, real, rate, epochs):
    """
    Exercise 7 / Soal 7: Train the model.
    EN: Start with w = 0.0 and b = 0.0. Do `epochs` train steps. After EVERY step, append
        the new loss (mse with the new w and b) to a list. Return (w, b, losses).
    ID: Mulai dengan w = 0.0 dan b = 0.0. Lakukan `epochs` kali train step. Setelah SETIAP
        langkah, tambahkan loss baru (mse dengan w dan b baru) ke sebuah list.
        Kembalikan (w, b, losses).
    Example / Contoh:
        w, b, losses = train(HOURS, SCORES, 0.05, 3000)
            w -> 2.0, b -> 50.0 (almost / hampir), len(losses) -> 3000
    """
    pass


def best_rate(x, real, rates, epochs):
    """
    Exercise 8 / Soal 8: Tune the learning rate.
    EN: Train once with every rate in the list `rates`. Return the rate with the lowest
        LAST loss. A rate that is too big gives a gigantic loss, so it loses by itself.
        (Values you choose yourself, like the learning rate, are called HYPERPARAMETERS.)
    ID: Latih sekali dengan setiap rate di list `rates`. Kembalikan rate yang loss
        TERAKHIR-nya paling rendah. Rate yang terlalu besar memberi loss raksasa, jadi ia
        kalah dengan sendirinya. (Nilai yang kamu pilih sendiri, seperti learning rate,
        disebut HYPERPARAMETER.)
    Example / Contoh:
        best_rate(HOURS, SCORES, [0.001, 0.05, 0.5], 50)   -> 0.05
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def train_many(X, real, rate, epochs):
    """
    Exercise 9 / Soal 9 (Challenge): Several features at once.
    EN: X is a 2D array (rows = students, columns = features). Start with
        weights = np.zeros(number of columns) and b = 0.0. In every epoch:
            error = (X @ weights + b) - real
            gradient of weights = 2 * (X.T @ error) / number of rows
            gradient of b       = 2 * mean(error)
            update both
        Return the tuple (weights, b).
    ID: X adalah array 2D (baris = mahasiswa, kolom = fitur). Mulai dengan
        weights = np.zeros(jumlah kolom) dan b = 0.0. Di setiap epoch, kerjakan empat
        langkah di atas. Kembalikan tuple (weights, b).
    Example / Contoh:
        X = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
        train_many(X, np.array([5.0, 8.0, 3.0, 6.0]), 0.3, 500)
            -> weights [3, -2], b 5  (almost / hampir)
    """
    pass


def fit_and_predict(X, real, X_new, rate=0.1, epochs=1000):
    """
    Exercise 10 / Soal 10 (Challenge): Scale, train, predict.
    EN: 1. Standardize the columns of X with their mean and std (ddof=0).
        2. Train on the scaled table with train_many.
        3. Scale X_new with the mean and std of X (NOT its own!).
        4. Return the predictions for X_new, rounded to 1 decimal (an array).
        This is what model.fit() and model.predict() do for you in Topic 20.
    ID: 1. Standardisasi kolom X dengan mean dan std-nya (ddof=0).
        2. Latih pada tabel yang sudah diskalakan dengan train_many.
        3. Skalakan X_new dengan mean dan std milik X (BUKAN miliknya sendiri!).
        4. Kembalikan prediksi untuk X_new, dibulatkan 1 desimal (sebuah array).
        Inilah yang dikerjakan model.fit() dan model.predict() untukmu di Topik 20.
    Example / Contoh:
        X = np.array([[2, 60], [5, 90], [9, 70], [12, 95], [6, 50]])     # hours, attendance
        fit_and_predict(X, np.array([48, 63, 67, 80, 53]), np.array([[8, 80], [3, 100]]))
            -> array([66.9, 61.7])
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


def _bowl(x):
    return 2 * (x + 1) ** 2 + 4


def _named(text, func):
    """Gives a function a readable name for the line "check:"."""
    func.__name__ = text
    return func


_named("lambda x: 2 * (x + 1) ** 2 + 4", _bowl)


def _test_train(t):
    x, real = np.array([0.0, 1.0, 2.0]), np.array([1.0, 4.0, 4.0])
    t.case("train(x, real, 0.1, 3)", train, (x, real, 0.1, 3), (1.4248888888888889, 1.0933333333333333, [3.3866666666666654, 1.3058962962962963,
                     0.7358709465020575]))
    label = "train(HOURS, SCORES, 0.05, 3000)"
    result = t.call(label, train, HOURS, SCORES, 0.05, 3000)
    t.ok(label, isinstance(result, tuple) and len(result) == 3, "return three values: w, b, losses")
    if t.problem is None:
        t.ok(label, np.allclose(result[:2], (2.0, 50.0), atol=0.01), f"w and b should be close to 2 and 50, got {result[0]} and {result[1]}")
        t.ok(label, len(result[2]) == 3000, f"losses: expected 3000 values, got {len(result[2])}")


def _test_fit(t):
    X = np.array([[2, 60], [5, 90], [9, 70], [12, 95], [6, 50]])
    real = np.array([48, 63, 67, 80, 53])
    t.case("fit_and_predict(X, real, two new students)", fit_and_predict, (X, real, np.array([[8, 80], [3, 100]])),
           np.array([66.9, 61.7]), 0.11)
    t.case("fit_and_predict(X, real, ONE new student)", fit_and_predict, (X, real, np.array([[10, 85]])),
           np.array([72.8]), 0.11)
    t.case("fit_and_predict(X, real, X, 0.05, 5)  (rate and epochs must be used)", fit_and_predict, (X, real, X[:2], 0.05, 5),
           np.array([17.6, 26.7]), 0.11)


if __name__ == "__main__":
    _x = np.array([0.0, 1.0, 5.0])
    _real = np.array([1.0, 4.0, 4.0])
    _X = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    _y = np.array([5.0, 8.0, 3.0, 6.0])
    _check_all("Topic 19 - Gradient Descent Exercises", [
        (predict, _cases(predict, "predict", [
            ((HOURS, 10, 20), np.array([30.0, 40.0, 50.0, 60.0])), ((_x, -1.5, 4), np.array([4.0, 2.5, -3.5]))]), (), ("for", "while")),
        (mse, _cases(mse, "mse", [
            ((np.array([1.0, 2.0]), np.array([1.0, 5.0])), 4.5), ((_real, _x), 3.6666666666666665),
            ((SCORES, SCORES), 0.0)]), (), ("for", "while")),
        (slope_at, _cases(slope_at, "slope_at", [
            ((_named("lambda x: x ** 2", lambda x: x ** 2), 3), 6.0), ((_bowl, -3), -8.0), ((_named("lambda x: 5 * x", lambda x: 5 * x), 100), 5.0)], 1e-4), (), ()),
        (walk_downhill, _cases(walk_downhill, "walk_downhill", [
            ((_named("lambda x: (x - 3) ** 2", lambda x: (x - 3) ** 2), 10, 0.5, 2), [10, 3.0, 3.0]),
            ((_bowl, 4, 0.1, 4), [4, 2.000000000004661, 0.8000000000021288, 0.08000000000185281, -0.3519999999990233]),
            ((_bowl, 4, 0.1, 0), [4])], 1e-3), ("slope_at",), ()),
        (gradients, _cases(gradients, "gradients", [
            ((HOURS, SCORES, 10, 20), (-30.0, -20.0)), ((HOURS, SCORES, 2, 50), (0.0, 0.0)),
            ((_x, _real, 1.0, -2.0), (-6.666666666666667, -6.0))]), (), ("for", "while")),
        (train_step, _cases(train_step, "train_step", [
            ((HOURS, SCORES, 0.0, 0.0, 0.05), (14.0, 5.5)),
            ((_x, _real, 1.0, -2.0, 0.01), (1.0666666666666667, -1.94))]), ("gradients",), ()),
        (train, _test_train, (), ()),
        (best_rate, _cases(best_rate, "best_rate", [
            ((HOURS, SCORES, [0.001, 0.05, 0.5], 50), 0.05), ((_x, _real, [0.2, 0.01, 0.0001], 30), 0.01),
            ((_x, _real, [0.0001, 0.00001], 10), 0.0001),
            ((_x, _real, [0.0001, 0.01], 1), 0.01)]), (), ()),
        (train_many, _cases(train_many, "train_many", [
            ((_X, _y, 0.3, 500), (np.array([3.0, -2.0]), 5.0)),
            ((_X, _y, 0.1, 2), (np.array([1.1975, 0.71]), 1.8650000000000002)),
            ((np.array([[1.0], [2.0], [4.0]]), np.array([3.0, 5.0, 9.0]), 0.05, 2000), (np.array([2.0]), 1.0))], 1e-3), (), ()),
        (fit_and_predict, _test_fit, ("train_many",), ()),
    ])
