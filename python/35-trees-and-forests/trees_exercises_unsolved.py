"""
Topic 35 - Trees and Forests from Scratch Exercises (UNSOLVED)
Topik 35 - Latihan Pohon Keputusan dan Forest dari Nol (BELUM DIKERJAKAN)
=========================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python trees_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When Exercise 10 passes:  python trees_exercises_solved.py --compare
       This compares YOUR tree and YOUR forest with scikit-learn on real data.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python trees_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau Soal 10 sudah benar:  python trees_exercises_solved.py --compare
       Perintah ini membandingkan pohon dan forest BUATANMU dengan scikit-learn pada data asli.

What a tree looks like here / Bentuk pohon di sini:
    a leaf / daun:      {"guess": "pass"}
    a question / tanya: {"column": 0, "limit": 4.5, "left": tree, "right": tree}
    left = the rows with value <= limit, right = the others.
    left = baris dengan nilai <= limit, right = sisanya.

Rules / Aturan:
    - Only use NumPy and Topic 01-35 material. / Hanya pakai NumPy dan materi Topik 01-35.
    - X is a 2D array (rows, columns), y a 1D array of labels.
      X adalah array 2D (baris, kolom), y array 1D berisi label.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as trees_exercises_solved.py.
Simpan jawabanmu sebagai trees_exercises_solved.py.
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

def gini(y):
    """
    Exercise 1 / Soal 1: How mixed is a group?
    EN: Return 1 minus the sum of the squared shares of every label: 0.0 = all the same. An empty array -> 0.0.
    ID: Kembalikan 1 dikurangi jumlah kuadrat bagian setiap label: 0.0 = semuanya sama. Array kosong -> 0.0.
    Examples / Contoh:
        gini(np.array(["pass", "pass", "fail", "fail"]))   -> 0.5
        gini(np.array(["pass", "pass", "pass", "fail"]))   -> 0.375
    """
    pass


def majority(y):
    """
    Exercise 2 / Soal 2: The answer of a group.
    EN: Return the most frequent label. On a tie, the first one in sorted order (np.unique already sorts).
    ID: Kembalikan label yang paling sering. Kalau seri, yang pertama menurut urutan (np.unique sudah mengurutkan).
    Example / Contoh:
        majority(np.array([3, 1, 1, 3, 2]))   -> 1
    """
    pass


def candidate_limits(values):
    """
    Exercise 3 / Soal 3: Where could you cut?
    EN: values is one column. Return a LIST with the points halfway between neighbouring different values, from
        small to large. Only one different value -> [].
    ID: values adalah satu kolom. Kembalikan LIST berisi titik tengah di antara nilai berbeda yang bersebelahan,
        dari kecil ke besar. Hanya satu nilai berbeda -> [].
    Example / Contoh:
        candidate_limits(np.array([5, 2, 2, 8]))   -> [3.5, 6.5]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def split_score(values, y, limit):
    """
    Exercise 4 / Soal 4: How good is a question?
    EN: Split y into the rows with values <= limit and the others. Return the average gini of the two groups,
        weighted by their size, rounded to 6 decimals. Lower is better.
    ID: Bagi y menjadi baris dengan values <= limit dan sisanya. Kembalikan rata-rata gini kedua kelompok, dengan
        bobot sesuai ukurannya, dibulatkan 6 desimal. Makin rendah makin baik.
    Example / Contoh:
        split_score(np.array([1, 2, 3, 4]), np.array(["a", "a", "b", "a"]), 2.5)   -> 0.25
    """
    pass


def best_split(X, y, columns):
    """
    Exercise 5 / Soal 5: The best question.
    EN: Try every candidate limit of every column in the list `columns`. Return a tuple (column, limit) with the
        lowest split_score. On a tie the first one wins (columns in the given order, limits from small to
        large). No possible question -> None.
    ID: Coba setiap calon batas dari setiap kolom di list `columns`. Kembalikan tuple (column, limit) dengan
        split_score terendah. Kalau seri, yang pertama menang (kolom sesuai urutan yang diberikan, batas dari
        kecil ke besar). Tidak ada pertanyaan yang mungkin -> None.
    """
    pass


def predict_one(tree, row):
    """
    Exercise 6 / Soal 6: Walk down the tree.
    EN: Start at the top and follow the questions until you reach a leaf. Return its guess.
    ID: Mulai dari atas dan ikuti pertanyaannya sampai ke sebuah daun. Kembalikan tebakannya.
    Example / Contoh:
        tree = {"column": 1, "limit": 4.5, "left": {"guess": "fail"}, "right": {"guess": "pass"}}
        predict_one(tree, np.array([80, 6]))   -> 'pass'
    """
    pass


def build_tree(X, y, depth, columns):
    """
    Exercise 7 / Soal 7: Grow a tree.
    EN: Return a leaf with majority(y) if depth is 0, if all labels are the same, or if best_split finds nothing.
        Otherwise split the rows with the best question and build both sides with the same function (recursion)
        and depth - 1.
    ID: Kembalikan daun berisi majority(y) kalau depth 0, kalau semua label sama, atau kalau best_split tidak
        menemukan apa pun. Kalau tidak, bagi barisnya dengan pertanyaan terbaik, lalu bangun kedua sisinya
        dengan fungsi yang sama (rekursi) dan depth - 1.
    """
    pass


def tree_text(tree, names, indent=""):
    """
    Exercise 8 / Soal 8: A model you can read.
    EN: Return the tree as text. A leaf is one line: indent + "-> " + the guess. A question is a line indent +
        name + " <= " + limit, then the left side, then a line indent + name + " > " + limit, then the right
        side. The sides get four more spaces of indent. names[column] is the name of a column.
    ID: Kembalikan pohonnya sebagai teks. Daun adalah satu baris: indent + "-> " + tebakannya. Pertanyaan adalah
        baris indent + nama + " <= " + limit, lalu sisi kiri, lalu baris indent + nama + " > " + limit, lalu sisi
        kanan. Kedua sisi mendapat tambahan empat spasi indent. names[column] adalah nama sebuah kolom.
    Example / Contoh (tree of Exercise 6, names = ["score", "hours"]):
        hours <= 4.5
            -> fail
        hours > 4.5
            -> pass
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def build_forest(X, y, trees, depth, seed):
    """
    Exercise 9 / Soal 9 (Challenge): Many different trees.
    EN: rng = np.random.default_rng(seed). For every tree, in this order:
            1. rows = rng.integers(0, len(X), len(X))        a random sample, rows may come twice
            2. columns = rng.choice(X.shape[1], size=k, replace=False), k = the root of the number of columns,
               rounded down
            3. build a tree of X[rows], y[rows] with sorted(columns.tolist())
        Return a list with all trees.
    ID: rng = np.random.default_rng(seed). Untuk setiap pohon, dengan urutan ini: (1) sampel baris acak, boleh ada
        yang dobel; (2) pilih k kolom acak, k = akar dari jumlah kolom, dibulatkan ke bawah; (3) bangun pohon dari
        X[rows], y[rows] dengan sorted(columns.tolist()). Kembalikan list berisi semua pohon.
    """
    pass


def forest_predict(forest, X):
    """
    Exercise 10 / Soal 10 (Challenge): Let them vote.
    EN: Every tree votes for every row. Return an array with the majority of the votes per row.
    ID: Setiap pohon memberi suara untuk setiap baris. Kembalikan array berisi suara terbanyak per baris.
    """
    pass


# ---------------------------------------------------------------------------
# GIVEN: your models against scikit-learn / SUDAH JADI: modelmu melawan scikit-learn
# ---------------------------------------------------------------------------

def compare_experiment():
    """EN: Real data: 569 breast tumors, 30 measurements. / ID: Data asli: 569 tumor payudara, 30 ukuran."""
    from sklearn.datasets import load_breast_cancer
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier

    data = load_breast_cancer()
    labels = data.target_names[data.target]
    X, X_test, y, y_test = train_test_split(data.data, labels, train_size=200, random_state=0, stratify=labels)
    everything = list(range(X.shape[1]))
    print("My tree with depth 2 / Pohonku dengan kedalaman 2:")
    print(tree_text(build_tree(X, y, 2, everything), data.feature_names))
    print(f"\n{'model':<28}{'train':>7}{'test':>7}")
    models = [("my tree", [build_tree(X, y, 6, everything)]), ("my forest, 5 trees", build_forest(X, y, 5, 6, 0)), ("my forest, 40 trees", build_forest(X, y, 40, 6, 0))]
    for name, forest in models:
        print(f"{name:<28}{(forest_predict(forest, X) == y).mean():>7.3f}{(forest_predict(forest, X_test) == y_test).mean():>7.3f}")
    for name, model in (("scikit-learn tree", DecisionTreeClassifier(max_depth=6, random_state=0)), ("scikit-learn forest, 40", RandomForestClassifier(n_estimators=40, max_depth=6, random_state=0))):
        model.fit(X, y)
        print(f"{name:<28}{model.score(X, y):>7.3f}{model.score(X_test, y_test):>7.3f}")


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


# EN: The checker has its own slow code, so it doesn't show you the answer.
# ID: Checker punya kode sendiri yang lambat, jadi tidak membocorkan jawabannya.
def _mixed(labels):
    return 1 - sum((labels.count(label) / len(labels)) ** 2 for label in set(labels)) if labels else 0.0


def _winner(labels):
    return sorted(set(labels), key=lambda label: (-labels.count(label), label))[0]


def _question(rows, labels, columns):
    options = []
    for order, column in enumerate(columns):
        values = sorted({row[column] for row in rows})
        for low, high in zip(values, values[1:]):
            limit = (low + high) / 2
            sides = [[label for row, label in zip(rows, labels) if (row[column] <= limit) == wanted] for wanted in (True, False)]
            options.append((round(sum(len(side) * _mixed(side) for side in sides) / len(labels), 6), order, limit, column))
    return (min(options)[3], min(options)[2]) if options else None


def _grow(rows, labels, depth, columns):
    found = _question(rows, labels, columns) if depth and len(set(labels)) > 1 else None
    if not found:
        return {"guess": _winner(labels)}
    tree = {"column": found[0], "limit": found[1]}
    for side, wanted in (("left", True), ("right", False)):
        keep = [i for i, row in enumerate(rows) if (row[found[0]] <= found[1]) == wanted]
        tree[side] = _grow([rows[i] for i in keep], [labels[i] for i in keep], depth - 1, columns)
    return tree


def _walk(tree, row):
    return tree["guess"] if "guess" in tree else _walk(tree["left" if row[tree["column"]] <= tree["limit"] else "right"], row)


def _data(n, columns, seed):
    rng = np.random.default_rng(seed)
    X = rng.integers(0, 9, size=(n, columns)).astype(float)
    y = np.where(X[:, 0] + X[:, -1] + rng.integers(0, 4, n) > 9, "pass", np.where(X[:, 1] > 6, "retry", "fail"))
    return X, y


def _simple(tree):
    """Turn NumPy labels and numbers into plain Python ones, so that both count as right."""
    if isinstance(tree, dict):
        return {key: _simple(value) for key, value in tree.items()}
    return _plain(tree)


def _tree_case(t, label, func, args, expected):
    t.case(label, lambda *data: _simple(func(*data)), args, expected)


def _test_split(t):
    for n, columns, order, seed in ((12, 3, [0, 1, 2], 1), (25, 4, [3, 1], 2), (8, 2, [1], 3)):
        X, y = _data(n, columns, seed)
        t.case(f"best_split({n} rows, y, {order})", best_split, (X, y, order), _question(X.tolist(), y.tolist(), order))
    X, y = np.array([[1.0, 1], [2, 2], [3, 3], [4, 4]]), np.array(["a", "b", "b", "a"])
    t.case("best_split([[1, 1], [2, 2], [3, 3], [4, 4]], ['a', 'b', 'b', 'a'], [1, 0])", best_split, (X, y, [1, 0]), (1, 1.5))
    t.case("best_split(3 equal rows, y, [0, 1])", best_split, (np.ones((3, 2)), np.array(["a", "b", "a"]), [0, 1]), None)


def _test_build(t):
    for n, columns, depth, order, seed in ((14, 3, 1, [0, 1, 2], 4), (30, 4, 3, [0, 1, 2, 3], 5), (30, 4, 9, [2, 0], 6), (10, 2, 0, [0, 1], 7)):
        X, y = _data(n, columns, seed)
        _tree_case(t, f"build_tree({n} rows, y, {depth}, {order})", build_tree, (X, y, depth, order), _grow(X.tolist(), y.tolist(), depth, order))
    _tree_case(t, "build_tree(3 rows, all 'pass', 5, [0])", build_tree, (np.array([[1.0], [2], [3]]), np.array(["pass"] * 3), 5, [0]), {"guess": "pass"})


def _test_text(t):
    small = {"column": 1, "limit": 4.5, "left": {"guess": "fail"}, "right": {"guess": "pass"}}
    big = {"column": 0, "limit": 60.0, "left": small, "right": {"guess": "pass"}}
    names = ["score", "hours"]
    first = "hours <= 4.5\n    -> fail\nhours > 4.5\n    -> pass"
    t.case("tree_text(tree of Exercise 6, names)", tree_text, (small, names), first)
    second = "score <= 60.0\n" + "\n".join("    " + line for line in first.split("\n")) + "\nscore > 60.0\n    -> pass"
    t.case("tree_text(a tree with two questions, names)", tree_text, (big, names), second)
    t.case("tree_text({'guess': 'pass'}, names)", tree_text, ({"guess": "pass"}, names), "-> pass")


def _test_forest(t):
    for n, columns, trees, depth, seed in ((20, 4, 3, 2, 1), (15, 9, 4, 3, 8), (12, 2, 2, 2, 3)):
        X, y = _data(n, columns, seed)
        rng, expected = np.random.default_rng(seed), []
        for number in range(trees):
            rows = rng.integers(0, n, n)
            chosen = sorted(rng.choice(columns, size=math.isqrt(columns), replace=False).tolist())
            expected.append(_grow(X[rows].tolist(), y[rows].tolist(), depth, chosen))
        label = f"build_forest({n} rows with {columns} columns, y, {trees}, {depth}, {seed})"
        t.case(label, lambda *data: [_simple(tree) for tree in build_forest(*data)], (X, y, trees, depth, seed), expected)


def _test_vote(t):
    for n, columns, trees, seed in ((9, 4, 5, 1), (14, 3, 4, 2)):
        X, y = _data(n + 20, columns, seed)
        forest = [_grow(X[i:i + 14].tolist(), y[i:i + 14].tolist(), 2, [i % columns, (i + 1) % columns]) for i in range(trees)]
        rows = X[-n:]
        t.case(f"forest_predict({trees} trees, {n} rows)", forest_predict, (forest, rows), np.array([_winner([_walk(tree, row) for tree in forest]) for row in rows.tolist()]))


if __name__ == "__main__":
    if "--compare" in sys.argv:
        compare_experiment()
        raise SystemExit
    _small = {"column": 1, "limit": 4.5, "left": {"guess": "fail"}, "right": {"column": 0, "limit": 60.0, "left": {"guess": "retry"}, "right": {"guess": "pass"}}}
    _marks = np.array(["a", "a", "b", "a"])
    _check_all("Topic 35 - Trees and Forests from Scratch Exercises", [
        (gini, _cases(gini, "gini", [((np.array(["pass", "pass", "fail", "fail"]),), 0.5), ((np.array(["pass", "pass", "pass", "fail"]),), 0.375),
                                     ((np.array([2, 2, 2]),), 0.0), ((np.array([1, 2, 3, 4]),), 0.75), ((np.array([]),), 0.0)]), (), ()),
        (majority, _cases(majority, "majority", [((np.array([3, 1, 1, 3, 2]),), 1), ((np.array([7, 7, 2]),), 7), ((np.array([5]),), 5), ((np.array([0, 9, 9, 0, 9]),), 9)]), (), ()),
        (candidate_limits, _cases(candidate_limits, "candidate_limits", [((np.array([5, 2, 2, 8]),), [3.5, 6.5]), ((np.array([4, 4]),), []), ((np.array([0.5, -1.5]),), [-0.5]), ((np.array([1, 2, 3]),), [1.5, 2.5])]), (), ()),
        (split_score, _cases(split_score, "split_score", [((np.array([1, 2, 3, 4]), _marks, 2.5), 0.25), ((np.array([1, 2, 3, 4]), _marks, 1), 0.333333), ((np.array([4, 3, 2, 1]), _marks, 2), 0.25),
                                                          ((np.array([1, 2, 3, 4]), _marks, 9), 0.375), ((np.array([1, 1, 5, 1]), _marks, 3), 0.0)], 1e-7), ("gini",), ()),
        (best_split, _test_split, ("candidate_limits", "split_score"), ()),
        (predict_one, _cases(predict_one, "predict_one", [((_small, np.array([80, 6])), "pass"), ((_small, np.array([60, 6])), "retry"), ((_small, np.array([99, 4.5])), "fail"), (({"guess": "pass"}, np.array([1, 1])), "pass")]), (), ()),
        (build_tree, _test_build, ("best_split", "build_tree"), ()),
        (tree_text, _test_text, ("tree_text",), ()),
        (build_forest, _test_forest, ("build_tree",), ()),
        (forest_predict, _test_vote, ("predict_one",), ()),
    ])
