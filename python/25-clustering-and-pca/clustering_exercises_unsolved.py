"""
Topic 25 - Clustering & PCA Exercises (UNSOLVED)
Topik 25 - Latihan Clustering & PCA (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python clustering_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python clustering_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use Topic 01-25 material. / Hanya pakai materi Topik 01-25.
    - Always use KMeans(n_clusters=..., n_init=10, random_state=0).
      Selalu pakai KMeans(n_clusters=..., n_init=10, random_state=0).
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as clustering_exercises_solved.py.
Simpan jawabanmu sebagai clustering_exercises_solved.py.
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent
DATA_FILE = HERE / "canteen_customers.csv"      # 200 made-up customers / 200 pelanggan rekaan
customers = pd.read_csv(DATA_FILE)
COLUMNS = ["visits_per_month", "average_spend", "minutes_per_visit", "snack_share"]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def distance(a, b):
    """
    Exercise 1 / Soal 1: How far apart?
    EN: a and b are 1D arrays of the same length. Return their distance as a float (section 2),
        rounded to 2 decimals.
    ID: a dan b adalah array 1D yang sama panjang. Kembalikan jaraknya sebagai float (bagian 2),
        dibulatkan 2 desimal.
    Example / Contoh:
        distance(np.array([1, 2]), np.array([4, 6]))   -> 5.0
    """
    pass


def nearest_center(points, centers):
    """
    Exercise 2 / Soal 2: Step 1 of k-means.
    EN: points has the shape (n, columns), centers (k, columns). Return a 1D array with, for every
        point, the number of its nearest center. No loops: use points[:, None, :].
    ID: points berbentuk (n, kolom), centers (k, kolom). Kembalikan array 1D berisi nomor pusat
        terdekat untuk setiap titik. Tanpa loop: pakai points[:, None, :].
    Example / Contoh:
        nearest_center(np.array([[0, 0], [9, 9], [1, 0]]), np.array([[0, 1], [8, 8]]))   -> array([0, 1, 0])
    """
    pass


def move_centers(points, labels, centers):
    """
    Exercise 3 / Soal 3: Step 2 of k-means.
    EN: Return a NEW array of centers: center number i becomes the average of all points with label
        i. A center without any points stays where it was (the average of nothing is nan).
    ID: Kembalikan array pusat yang BARU: pusat nomor i menjadi rata-rata semua titik berlabel i.
        Pusat tanpa titik tetap di tempatnya (rata-rata dari kosong adalah nan).
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def my_kmeans(points, centers, max_steps=100):
    """
    Exercise 4 / Soal 4: The whole algorithm.
    EN: Repeat Exercise 2 and 3 until the centers don't change any more (np.allclose), or at most
        max_steps times. Return a tuple (labels, centers).
    ID: Ulangi Soal 2 dan 3 sampai pusatnya tidak berubah lagi (np.allclose), atau maksimal
        max_steps kali. Kembalikan tuple (labels, centers).
    """
    pass


def cluster_table(df, columns, k):
    """
    Exercise 5 / Soal 5: Scale, then cluster.
    EN: Standardize the `columns` of df, cluster them into k groups, and return a COPY of df with a
        new last column "cluster" (the labels).
    ID: Standardisasi `columns` dari df, kelompokkan menjadi k cluster, lalu kembalikan SALINAN df
        dengan kolom terakhir baru "cluster" (label-labelnya).
    """
    pass


def k_table(X, ks):
    """
    Exercise 6 / Soal 6: Elbow and silhouette.
    EN: X is already scaled. Return a DataFrame with one row per k in the list `ks`: "k", "inertia"
        (1 decimal) and "silhouette" (2 decimals).
    ID: X sudah diskalakan. Kembalikan DataFrame dengan satu baris untuk setiap k di list `ks`: "k",
        "inertia" (1 desimal), dan "silhouette" (2 desimal).
    """
    pass


def describe_clusters(df, columns):
    """
    Exercise 7 / Soal 7: What do the clusters mean?
    EN: df has a column "cluster". Return a DataFrame with the columns "cluster", "customers" (how
        many rows) and then every column of `columns` with its average (1 decimal). Biggest cluster
        first; on a tie the lowest cluster number first.
    ID: df punya kolom "cluster". Kembalikan DataFrame dengan kolom "cluster", "customers" (jumlah
        baris), lalu setiap kolom di `columns` dengan rata-ratanya (1 desimal). Cluster terbesar
        lebih dulu; kalau seri, nomor cluster terkecil lebih dulu.
    """
    pass


def flatten(df, columns, n):
    """
    Exercise 8 / Soal 8: Fewer columns with PCA.
    EN: Standardize the columns, reduce them to n components with PCA, and return a tuple (the new
        array, kept). kept = the total share of the spread that is kept, rounded to 2 decimals.
    ID: Standardisasi kolomnya, kurangi menjadi n komponen dengan PCA, lalu kembalikan tuple (array
        baru, kept). kept = total bagian sebaran yang dipertahankan, dibulatkan 2 desimal.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def components_needed(df, columns, minimum):
    """
    Exercise 9 / Soal 9 (Challenge): How many components do I need?
    EN: Return the SMALLEST number of components that together keep at least `minimum` (e.g. 0.9)
        of the spread. Standardize first. Tip: PCA() without a number keeps all components.
    ID: Kembalikan jumlah komponen TERKECIL yang bersama-sama mempertahankan minimal `minimum`
        (misalnya 0.9) dari sebaran. Standardisasi dulu. Tips: PCA() tanpa angka menyimpan semua
        komponen.
    """
    pass


def assign_new(df, columns, k, new_df):
    """
    Exercise 10 / Soal 10 (Challenge): Which group does a new customer join?
    EN: Standardize and cluster df. Then return, for every row of new_df, the customer_id of the
        customers in df that is the most similar one IN THE SAME CLUSTER, as a list. "Similar" =
        the smallest distance between the scaled rows. Scale new_df with the scaler of df!
    ID: Standardisasi dan kelompokkan df. Lalu, untuk setiap baris new_df, kembalikan customer_id
        pelanggan di df yang paling mirip DI CLUSTER YANG SAMA, sebagai list. "Mirip" = jarak
        terkecil antara baris yang sudah diskalakan. Skalakan new_df dengan scaler milik df!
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


# EN: Cluster numbers are arbitrary, so the checker compares the GROUPS, not the numbers.
# ID: Nomor cluster itu bebas, jadi checker membandingkan KELOMPOKNYA, bukan nomornya.
def _groups(labels):
    groups = {}
    for position, label in enumerate(labels):
        groups.setdefault(label, []).append(position)
    return sorted(groups.values())


def _scaled(df=None, columns=COLUMNS):
    df = pd.read_csv(DATA_FILE) if df is None else df
    values = df[columns].to_numpy(dtype=float)
    return (values - values.mean(axis=0)) / values.std(axis=0)


def _kmeans(X, k):
    return KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)


def _shares(X):
    values = np.linalg.eigvalsh(np.cov(X.T))[::-1]
    return values / values.sum()


def _test_nearest(t):
    rng = np.random.default_rng(3)
    for n, k, columns in ((3, 2, 2), (50, 4, 3), (10, 5, 1)):
        points, centers = rng.normal(size=(n, columns)), rng.normal(size=(k, columns))
        expected = [min(range(k), key=lambda i: float(((point - centers[i]) ** 2).sum())) for point in points]
        t.case(f"nearest_center({n} points, {k} centers, {columns} columns)", nearest_center, (points, centers), np.array(expected))


def _test_move(t):
    points = np.array([[0.0, 0], [2, 0], [10, 10], [12, 14]])
    t.case("move_centers(points, [0, 0, 1, 1], centers)", move_centers, (points, np.array([0, 0, 1, 1]), np.zeros((2, 2))),
           np.array([[1.0, 0], [11, 12]]))
    t.case("move_centers(...)  (center 1 has no points)", move_centers, (points, np.array([0, 0, 2, 0]), np.full((3, 2), 5.0)),
           np.array([[14 / 3, 14 / 3], [5, 5], [10, 10]]))


def _test_my_kmeans(t):
    X = _scaled()
    for k in (2, 4):
        centers = X[:k].copy()
        real = KMeans(n_clusters=k, init=centers.copy(), n_init=1, max_iter=300, tol=0).fit(X)
        label = f"my_kmeans(200 customers, {k} centers)"
        result = t.call(label, my_kmeans, X, centers)
        t.ok(label, isinstance(result, tuple) and len(result) == 2, "return two values: labels, centers")
        if t.problem is None:
            problem = _difference(real.cluster_centers_, result[1], 1e-3)
            t.ok(label, problem is None, f"centers: {problem}")
            t.ok(label, _groups(result[0].tolist()) == _groups(real.labels_.tolist()), "the points are in other groups than expected")
    start = np.array([[1.0, 1], [2, 1]])
    points = np.array([[1.0, 1], [2, 1], [1, 2], [8, 8], [9, 8], [8, 9]])
    result = t.call("my_kmeans(6 points, 2 centers, max_steps=1)", my_kmeans, points, start, 1)
    if t.problem is None:
        t.ok("my_kmeans(6 points, 2 centers, max_steps=1)", _groups(result[0].tolist()) == [[0, 2], [1, 3, 4, 5]],
             "with max_steps=1 only one round is allowed")


def _test_cluster_table(t):
    df = pd.read_csv(DATA_FILE)
    for columns, k in ((COLUMNS, 4), (COLUMNS[:2], 3)):
        label = f"cluster_table(customers, {columns}, {k})"
        result = t.call(label, cluster_table, df, columns, k)
        t.ok(label, isinstance(result, pd.DataFrame), f"expected a DataFrame, got a {type(result).__name__}")
        if t.problem is None:
            t.ok(label, result.columns.tolist() == df.columns.tolist() + ["cluster"], f"columns: {result.columns.tolist()}")
        if t.problem is None:
            want = _kmeans(_scaled(df, columns), k).labels_.tolist()
            t.ok(label, _groups(result["cluster"].tolist()) == _groups(want), "other groups than expected. Did you scale the columns first?")


def _test_k_table(t):
    for columns, ks in ((COLUMNS, [2, 4, 5]), (COLUMNS[1:], [3])):
        X = _scaled(columns=columns)
        rows = []
        for k in ks:
            model = _kmeans(X, k)
            rows.append({"k": k, "inertia": round(float(model.inertia_), 1),
                         "silhouette": round(float(silhouette_score(X, model.labels_)), 2)})
        t.case(f"k_table(X, {ks})", k_table, (X, ks), pd.DataFrame(rows))


def _test_describe(t):
    df = pd.DataFrame({"cluster": [2, 0, 2, 1, 0, 2], "a": [1, 10, 2, 7, 20, 4], "b": [1.5, 0, 0, 3, 1, 0]})
    t.case("describe_clusters(6 rows, ['a', 'b'])", describe_clusters, (df, ["a", "b"]),
           pd.DataFrame({"cluster": [2, 0, 1], "customers": [3, 2, 1], "a": [2.3, 15.0, 7.0], "b": [0.5, 0.5, 3.0]}))
    t.case("describe_clusters(4 rows, ['b'])", describe_clusters, (df.iloc[:4], ["b"]),
           pd.DataFrame({"cluster": [2, 0, 1], "customers": [2, 1, 1], "b": [0.8, 0.0, 3.0]}))


def _test_flatten(t):
    df = pd.read_csv(DATA_FILE)
    for columns, n in ((COLUMNS, 2), (COLUMNS[:3], 1)):
        label = f"flatten(customers, {columns}, {n})"
        X = _scaled(df, columns)
        result = t.call(label, flatten, df, columns, n)
        t.ok(label, isinstance(result, tuple) and len(result) == 2, "return two values: array, kept")
        if t.problem is None:
            t.ok(label, getattr(result[0], "shape", None) == (200, n), f"expected the shape (200, {n}), got {getattr(result[0], 'shape', None)}")
        if t.problem is None:
            t.case(label + "[1]", lambda: result[1], (), float(_shares(X)[:n].sum()), 0.0051)
            want = np.sort(np.linalg.eigvalsh(np.cov(X.T)))[::-1][:n]
            t.ok(label, np.allclose(np.var(result[0], axis=0, ddof=1), want), "other values than expected. Did you scale the columns first?")


def _test_components(t):
    df = pd.read_csv(DATA_FILE)
    for columns, minimum in ((COLUMNS, 0.9), (COLUMNS, 0.5), (COLUMNS[:3], 0.3), (COLUMNS, 1.0), (COLUMNS, 0.85)):
        shares = _shares(_scaled(df, columns)).cumsum()
        expected = next(i for i, share in enumerate(shares, start=1) if share >= minimum - 1e-9)
        t.case(f"components_needed(customers, {len(columns)} columns, {minimum})", components_needed, (df, columns, minimum), expected)


def _test_assign(t):
    df = pd.read_csv(DATA_FILE)
    new = pd.DataFrame({"customer_id": [901, 902, 903, 904], "visits_per_month": [17, 5, 15, 11], "average_spend": [13000, 40000, 30000, 24000],
                        "minutes_per_visit": [14, 48, 52, 30], "snack_share": [18, 22, 64, 40]})
    for columns, k, rows in ((COLUMNS, 4, new), (COLUMNS[:2], 3, new.iloc[[3, 1]])):
        values = df[columns].to_numpy(dtype=float)
        X = _scaled(df, columns)
        X_new = (rows[columns].to_numpy(dtype=float) - values.mean(axis=0)) / values.std(axis=0)
        model = _kmeans(X, k)
        expected = []
        for row, label in zip(X_new, model.predict(X_new)):
            pairs = [(float(((X[i] - row) ** 2).sum()), int(df["customer_id"][i])) for i in range(len(X)) if model.labels_[i] == label]
            expected.append(min(pairs)[1])
        t.case(f"assign_new(customers, {columns}, {k}, {len(rows)} new customers)", assign_new, (df, columns, k, rows), expected)


if __name__ == "__main__":
    _loops = ("for", "while")
    _check_all("Topic 25 - Clustering & PCA Exercises", [
        (distance, _cases(distance, "distance", [((np.array([1, 2]), np.array([4, 6])), 5.0), ((np.array([1.0, 1, 1]), np.array([2.0, 2, 2])), 1.73),
                                                 ((np.array([3]), np.array([3])), 0.0)]), (), _loops),
        (nearest_center, _test_nearest, (), _loops),
        (move_centers, _test_move, (), ()),
        (my_kmeans, _test_my_kmeans, ("nearest_center", "move_centers"), ("KMeans",)),
        (cluster_table, _test_cluster_table, ("StandardScaler", "KMeans"), ()),
        (k_table, _test_k_table, (), ()),
        (describe_clusters, _test_describe, ("groupby",), ()),
        (flatten, _test_flatten, ("PCA",), ()),
        (components_needed, _test_components, ("PCA",), ()),
        (assign_new, _test_assign, ("predict",), ()),
    ])
