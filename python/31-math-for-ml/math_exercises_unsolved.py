"""
Topic 31 - Math for Machine Learning Exercises (UNSOLVED)
Topik 31 - Latihan Matematika untuk Machine Learning (BELUM DIKERJAKAN)
=======================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python math_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python math_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Exercises 1, 2, 5 and 6 use plain Python lists, without NumPy. A matrix is a list of rows.
      Soal 1, 2, 5, dan 6 memakai list Python biasa, tanpa NumPy. Matriks adalah list berisi baris.
    - In the other exercises vectors and matrices are NumPy arrays.
      Di soal lainnya, vektor dan matriks berupa array NumPy.
    - First solve one small example by hand, on paper. / Kerjakan dulu satu contoh kecil di kertas.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as math_exercises_solved.py.
Simpan jawabanmu sebagai math_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def dot(a, b):
    """
    Exercise 1 / Soal 1: The dot product, by hand.
    EN: a and b are lists. Multiply in pairs and add up. If the lengths differ, raise a ValueError.
    ID: a dan b adalah list. Kalikan berpasangan lalu jumlahkan. Kalau panjangnya berbeda, raise
        ValueError.
    Example / Contoh:
        dot([3, 4], [1, -2])   -> -5
    """
    pass


def multiply(A, B):
    """
    Exercise 2 / Soal 2: Matrix times matrix, by hand.
    EN: A and B are lists of rows. Return A @ B as a list of rows. Use dot() for every number: row i
        of A with column j of B. dot() already raises a ValueError if the shapes don't fit.
    ID: A dan B adalah list berisi baris. Kembalikan A @ B sebagai list berisi baris. Pakai dot() untuk
        setiap angka: baris i dari A dengan kolom j dari B. dot() sudah melempar ValueError kalau
        bentuknya tidak cocok.
    Example / Contoh:
        multiply([[1, 2], [3, 4]], [[0, 1], [1, 0]])   -> [[2, 1], [4, 3]]
    """
    pass


def rotate(points, degrees):
    """
    Exercise 3 / Soal 3: Turn a drawing.
    EN: points is an array with one point (x, y) per row. Turn all points around (0, 0) by `degrees`,
        against the clock, and return the new array (section 3). No loops.
    ID: points adalah array dengan satu titik (x, y) per baris. Putar semua titik mengelilingi (0, 0)
        sebesar `degrees`, berlawanan arah jarum jam, lalu kembalikan array barunya (bagian 3). Tanpa
        loop.
    Example / Contoh:
        rotate(np.array([[3, 4], [1, 0]]), 90).round(2)   -> array([[-4., 3.], [0., 1.]])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def angle_between(a, b):
    """
    Exercise 4 / Soal 4: The angle between two vectors.
    EN: a and b are arrays. Return the angle in degrees, rounded to 1 decimal (section 2). An arrow of
        length 0 has no direction: return None. Beware of 1.0000000000000002.
    ID: a dan b adalah array. Kembalikan sudutnya dalam derajat, dibulatkan 1 desimal (bagian 2). Panah
        dengan panjang 0 tidak punya arah: kembalikan None. Hati-hati dengan 1.0000000000000002.
    Examples / Contoh:
        angle_between(np.array([1, 0]), np.array([1, 1]))   -> 45.0
        angle_between(np.array([1, 0]), np.array([0, 0]))   -> None
    """
    pass


def determinant(A):
    """
    Exercise 5 / Soal 5: The determinant, by hand.
    EN: A is a list of rows, 2 x 2 or 3 x 3. Return its determinant with the formulas of section 5.
    ID: A adalah list berisi baris, 2 x 2 atau 3 x 3. Kembalikan determinannya dengan rumus di bagian 5.
    Examples / Contoh:
        determinant([[1, 2], [3, 4]])                    -> -2
        determinant([[2, 0, 1], [1, 3, 2], [1, 1, 4]])   -> 18
    """
    pass


def poly_slope(numbers):
    """
    Exercise 6 / Soal 6: The derivative of a polynomial.
    EN: numbers[n] belongs to x ** n, so [5, 3, 2] means 5 + 3x + 2x**2. Return the list of the
        derivative (power rule, section 8). A single number, like [5], becomes [0].
    ID: numbers[n] adalah angka di depan x ** n, jadi [5, 3, 2] berarti 5 + 3x + 2x**2. Kembalikan list
        turunannya (aturan pangkat, bagian 8). Satu angka saja, seperti [5], menjadi [0].
    Examples / Contoh:
        poly_slope([5, 3, 2])      -> [3, 4]
        poly_slope([0, 0, 0, 1])   -> [0, 0, 3]        (x**3 -> 3x**2)
    """
    pass


def neuron_slopes(x, y, w, b):
    """
    Exercise 7 / Soal 7: The chain rule for one neuron.
    EN: x, y, w and b are numbers. z = w * x + b, p = sigmoid(z), loss = (p - y) ** 2. Return the slopes
        of the loss for w and b as a tuple (dw, db). Use the chain rule (section 9), don't measure.
    ID: x, y, w, dan b adalah angka. z = w * x + b, p = sigmoid(z), loss = (p - y) ** 2. Kembalikan
        kemiringan loss terhadap w dan b sebagai tuple (dw, db). Pakai aturan rantai (bagian 9), jangan
        diukur.
    Example / Contoh:
        neuron_slopes(2, 1, 0, 0)   -> (-0.5, -0.25)
    """
    pass


def fit_exactly(X, y):
    """
    Exercise 8 / Soal 8: Linear regression in one step.
    EN: X is a table (students, features), y a 1D array. Add a column of 1s at the end, solve the normal
        equation (section 10) with np.linalg.solve, and return a tuple (weights, intercept): an array
        and a float.
    ID: X adalah tabel (mahasiswa, fitur), y array 1D. Tambahkan kolom berisi 1 di akhir, selesaikan
        persamaan normal (bagian 10) dengan np.linalg.solve, lalu kembalikan tuple (weights, intercept):
        sebuah array dan sebuah float.
    Example / Contoh:
        fit_exactly(np.array([[1.0], [2], [3], [4]]), np.array([52.0, 54, 57, 57]))
            -> (array([1.8]), 50.5)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def solve_system(A, b):
    """
    Exercise 9 / Soal 9 (Challenge): Gaussian elimination.
    EN: A is a square array (n, n), b has n numbers. Return x with A @ x = b, as an array, with the four
        steps of section 6. If there is no single solution (the biggest number in a column is smaller
        than 0.000000001), return None. Don't use np.linalg.
    ID: A adalah array persegi (n, n), b berisi n angka. Kembalikan x yang memenuhi A @ x = b, sebagai
        array, dengan empat langkah di bagian 6. Kalau tidak ada satu solusi tunggal (angka terbesar di
        sebuah kolom lebih kecil dari 0.000000001), kembalikan None. Jangan pakai np.linalg.
    Example / Contoh:
        solve_system(np.array([[2, 1], [1, 3]]), np.array([24, 22]))   -> array([10., 4.])
    """
    pass


def strongest_direction(A, steps):
    """
    Exercise 10 / Soal 10 (Challenge): Power iteration.
    EN: A is a symmetric array (n, n). Start with a vector of n ones. Repeat `steps` times: multiply by A,
        then divide by the length. Return a tuple (value, v): v is the vector, value = v @ A @ v as a
        float. Don't use eig or eigh.
    ID: A adalah array simetris (n, n). Mulai dengan vektor berisi n angka 1. Ulangi `steps` kali: kalikan
        dengan A, lalu bagi dengan panjangnya. Kembalikan tuple (value, v): v adalah vektornya, value =
        v @ A @ v sebagai float. Jangan pakai eig atau eigh.
    Example / Contoh:
        strongest_direction(np.array([[3, 0], [0, 1]]), 50)   -> (3.0, array([1., 0.]))  (almost / hampir)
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


def _expect_error(t, label, func, args):
    t.current = label
    if t.problem is None:
        try:
            result = func(*args)
        except ValueError:
            return
        t.fail(label, f"expected a ValueError, but your function returned {result!r}")


def _test_dot(t):
    for a, b, expected in (([3, 4], [1, -2], -5), ([1.5, 0, 2], [2, 7, -1], 1.0), ([], [], 0)):
        t.case(f"dot({a}, {b})", dot, (a, b), expected)
    _expect_error(t, "dot([1, 2], [1, 2, 3])", dot, ([1, 2], [1, 2, 3]))
    _expect_error(t, "dot([1, 2, 3], [1, 2])", dot, ([1, 2, 3], [1, 2]))


def _test_multiply(t):
    for A, B in (([[1, 2], [3, 4]], [[0, 1], [1, 0]]), ([[1, 0, 2]], [[3, 1], [5, 5], [0, -1]]), ([[2], [3]], [[4, 5, 6]])):
        t.case(f"multiply({A}, {B})", multiply, (A, B), (np.array(A) @ np.array(B)).tolist())
    _expect_error(t, "multiply([[1, 2]], [[1, 2]])", multiply, ([[1, 2]], [[1, 2]]))


def _test_neuron(t):
    def loss(x, y, w, b):
        return (1 / (1 + math.exp(-(w * x + b))) - y) ** 2

    h = 1e-6
    for x, y, w, b in ((2, 1, 0, 0), (-1.5, 0, 0.7, 0.4), (3, 1, -0.5, 1), (0, 0, 2, -1)):
        measured = ((loss(x, y, w + h, b) - loss(x, y, w - h, b)) / (2 * h), (loss(x, y, w, b + h) - loss(x, y, w, b - h)) / (2 * h))
        t.case(f"neuron_slopes({x}, {y}, {w}, {b})", neuron_slopes, (x, y, w, b), measured, 1e-7)


def _test_fit(t):
    for rows, features, seed in ((4, 1, 1), (12, 3, 2)):
        rng = np.random.default_rng(seed)
        X, weights = rng.integers(0, 10, size=(rows, features)).astype(float), rng.integers(-5, 6, size=features).astype(float)
        t.case(f"fit_exactly({rows} rows, {features} feature(s), an exact line)", fit_exactly, (X, X @ weights + 7), (weights, 7.0))
    t.case("fit_exactly([[1], [2], [3], [4]], [52, 54, 57, 57])", fit_exactly,
           (np.array([[1.0], [2], [3], [4]]), np.array([52.0, 54, 57, 57])), (np.array([1.8]), 50.5))


def _test_solve(t):
    for A, x in (([[2, 1], [1, 3]], [10, 4]), ([[0, 2], [3, 1]], [1, 5]), ([[0, 0, 1], [0, 2, 0], [4, 0, 0]], [3, -1, 2]), ([[5]], [2])):
        b = np.array(A) @ np.array(x)
        t.case(f"solve_system({A}, {b.tolist()})", solve_system, (np.array(A), b), np.array(x))
    rng = np.random.default_rng(3)
    A, x = rng.integers(-9, 10, size=(6, 6)), rng.integers(-5, 6, size=6)
    t.case("solve_system(a 6 x 6 matrix, b)", solve_system, (A, A @ x), np.array(x), 1e-6)
    tiny = np.array([[1e-17, 1.0], [1.0, 1.0]])
    t.case("solve_system([[1e-17, 1], [1, 1]], [1, 2])   (choose the BIGGEST pivot)", solve_system, (tiny, np.array([1.0, 2.0])), np.array([1.0, 1.0]))
    for A, b in (([[1, 2], [2, 4]], [3, 6]), ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 1, 1])):
        label = f"solve_system({A}, {b})"
        result = t.call(label, solve_system, np.array(A), np.array(b))
        t.ok(label, result is None, "there is no single solution: expected None")


def _test_direction(t):
    for A, steps in (([[3, 0], [0, 1]], 50), ([[2, 1], [1, 3]], 80), ([[4, 1, 0], [1, 3, 1], [0, 1, 2]], 200)):
        values, vectors = np.linalg.eigh(np.array(A))
        v = vectors[:, -1] * np.sign(vectors[:, -1].sum())
        t.case(f"strongest_direction({A}, {steps})", strongest_direction, (np.array(A), steps), (values[-1], v), 1e-6)
    t.case("strongest_direction([[2, 1], [1, 3]], 1)", strongest_direction, (np.array([[2, 1], [1, 3]]), 1), (3.6, np.array([0.6, 0.8])))


if __name__ == "__main__":
    _loops = ("for", "while")
    _check_all("Topic 31 - Math for Machine Learning Exercises", [
        (dot, _test_dot, (), ("np",)),
        (multiply, _test_multiply, ("dot",), ("np",)),
        (rotate, _cases(rotate, "rotate", [
            ((np.array([[3, 4], [1, 0]]), 90), np.array([[-4.0, 3], [0, 1]])),
            ((np.array([[2.0, 0], [0, 1], [-1, 5]]), -30), np.array([[1.7320508075688774, -0.9999999999999999], [0.49999999999999994,
                     0.8660254037844387], [1.633974596215561, 4.830127018922194]]))]), (), _loops),
        (angle_between, _cases(angle_between, "angle_between", [
            ((np.array([1, 0]), np.array([1, 1])), 45.0), ((np.array([1, 0]), np.array([0, 0])), None),
            ((np.array([0, 0, 0]), np.array([1, 2, 3])), None), ((np.array([3, 4]), np.array([1, -2])), 116.6),
            ((np.array([1, 1, 1]), np.array([7, 7, 7])), 0.0), ((np.array([0.1, 0.2, 0.3]), np.array([-0.3, -0.6, -0.9])), 180.0)], 0.051), (), ()),
        (determinant, _cases(determinant, "determinant", [
            (([[1, 2], [3, 4]],), -2), (([[2, 0, 1], [1, 3, 2], [1, 1, 4]],), 18),
            (([[3, 5], [6, 10]],), 0), (([[1, 2, 3], [4, 5, 6], [7, 8, 10]],), -3), (([[7, 2, 5], [3, 8, 4], [6, 9, 1]],), -259)]), (), ("np",)),
        (poly_slope, _cases(poly_slope, "poly_slope", [
            (([5, 3, 2],), [3, 4]), (([0, 0, 0, 1],), [0, 0, 3]), (([5],), [0]), (([1, -2.5],), [-2.5]), (([9, 0, 4, -1, 2],), [0, 8, -3, 8])]), (), ("np",)),
        (neuron_slopes, _test_neuron, (), ()),
        (fit_exactly, _test_fit, ("solve",), ()),
        (solve_system, _test_solve, (), ("linalg",)),
        (strongest_direction, _test_direction, (), ("eig", "eigh")),
    ])
