"""
Topic 20 - Regression Exercises (UNSOLVED)
Topik 20 - Latihan Regresi (BELUM DIKERJAKAN)
=============================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python regression_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a required tool is missing
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python regression_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi alat yang diwajibkan tidak dipakai

Rules / Aturan:
    - Only use Topic 01-20 material. / Hanya pakai materi Topik 01-20.
    - Learn from TRAIN data, judge on TEST data. Never fit() on the test set.
      Belajar dari data TRAIN, menilai dengan data TEST. Jangan fit() pada data test.
    - NO HARDCODING, never change the data you receive, don't rename anything,
      don't edit the checker.
      JANGAN HARDCODE, jangan ubah data yang kamu terima, jangan ganti nama apa pun,
      jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as regression_exercises_solved.py.
Simpan jawabanmu sebagai regression_exercises_solved.py.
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
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

HERE = Path(__file__).parent
DATA_FILE = HERE / "study_habits.csv"       # 120 made-up students / 120 mahasiswa rekaan
habits = pd.read_csv(DATA_FILE)
FEATURES = ["study_hours", "sleep_hours", "attendance", "assignments_done"]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def make_xy(df, features, target):
    """
    Exercise 1 / Soal 1: Features and target.
    EN: Return a tuple (X, y): X is a DataFrame with the columns in the list `features`,
        y is the column `target` as a Series.
    ID: Kembalikan tuple (X, y): X adalah DataFrame berisi kolom-kolom di list `features`,
        y adalah kolom `target` sebagai Series.
    Example / Contoh:
        X, y = make_xy(habits, FEATURES, "final_score")
        X.shape -> (120, 4)     y.shape -> (120,)
    """
    pass


def split_data(X, y, test_size, seed):
    """
    Exercise 2 / Soal 2: Hide a test set.
    EN: Split with train_test_split, using test_size and random_state=seed. Return a DICT
        with the keys "X_train", "X_test", "y_train", "y_test", in that order.
    ID: Bagi datanya dengan train_test_split, memakai test_size dan random_state=seed.
        Kembalikan DICT dengan key "X_train", "X_test", "y_train", "y_test", urut seperti itu.
    Example / Contoh:
        parts = split_data(X, y, 0.25, 42)
        len(parts["X_train"]) -> 90     len(parts["X_test"]) -> 30
    """
    pass


def train_linear(X_train, y_train):
    """
    Exercise 3 / Soal 3: Train a linear model.
    EN: Make a LinearRegression, fit it, and return the MODEL.
    ID: Buat sebuah LinearRegression, latih dengan fit, lalu kembalikan MODEL-nya.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def explain_model(model, features):
    """
    Exercise 4 / Soal 4: What did the model learn?
    EN: model is a fitted LinearRegression. Return a dict: every feature name -> its weight,
        and as the LAST key "intercept" -> the intercept. Round to 2 decimals.
    ID: model adalah LinearRegression yang sudah dilatih. Kembalikan dict: setiap nama fitur
        -> bobotnya, dan sebagai key TERAKHIR "intercept" -> intercept-nya. Bulatkan 2 desimal.
    Example / Contoh:
        explain_model(train_linear(X, y), FEATURES)      (X, y of Exercise 1 / dari Soal 1)
            -> {'study_hours': 1.67, 'sleep_hours': 1.81, 'attendance': 0.3, 'assignments_done': 0.82,
                'intercept': 8.32}
    """
    pass


def evaluate(model, X_test, y_test):
    """
    Exercise 5 / Soal 5: Three numbers that judge a model.
    EN: Return a dict {"mae": ..., "rmse": ..., "r2": ...} for the predictions of the model
        on X_test, each rounded to 2 decimals. RMSE = square root of the mean squared error.
    ID: Kembalikan dict {"mae": ..., "rmse": ..., "r2": ...} untuk prediksi model pada
        X_test, masing-masing dibulatkan 2 desimal. RMSE = akar dari mean squared error.
    Example / Contoh:
        parts = split_data(X, y, 0.25, 42)
        evaluate(train_linear(parts["X_train"], parts["y_train"]), parts["X_test"], parts["y_test"])
            -> {'mae': 4.02, 'rmse': 4.92, 'r2': 0.8}
    """
    pass


def improvement(model, X_train, y_train, X_test, y_test):
    """
    Exercise 6 / Soal 6: Better than guessing?
    EN: The baseline always predicts the mean of y_train. Return a tuple
        (baseline MAE, model MAE, better), both measured on the test set and rounded to 2
        decimals; better is True if the model's MAE is lower. The model is already fitted.
    ID: Baseline selalu menebak rata-rata y_train. Kembalikan tuple (MAE baseline, MAE
        model, better), keduanya diukur pada data test dan dibulatkan 2 desimal; better
        bernilai True kalau MAE model lebih rendah. Modelnya sudah dilatih.
    Example / Contoh:
        with the split of Exercise 5 / dengan pembagian Soal 5
            -> (8.31, 4.02, True)
    """
    pass


def depth_table(parts, depths):
    """
    Exercise 7 / Soal 7: See overfitting happen.
    EN: parts is the dict of Exercise 2. For every depth in the list `depths`, train a
        DecisionTreeRegressor(max_depth=depth, random_state=0) on the train part. Return a
        DataFrame with one row per depth and the columns "depth", "train_r2", "test_r2"
        (R2 rounded to 2 decimals; .score() gives R2).
    ID: parts adalah dict dari Soal 2. Untuk setiap depth di list `depths`, latih sebuah
        DecisionTreeRegressor(max_depth=depth, random_state=0) pada bagian train. Kembalikan
        DataFrame dengan satu baris per depth dan kolom "depth", "train_r2", "test_r2"
        (R2 dibulatkan 2 desimal; .score() memberi R2).
    Example / Contoh:
        depth_table(parts, [1, 3, 10])
        -> train_r2 keeps rising, test_r2 does not / train_r2 terus naik, test_r2 tidak
    """
    pass


def scaled_weights(X, y):
    """
    Exercise 8 / Soal 8: Which feature matters most?
    EN: Fit make_pipeline(StandardScaler(), LinearRegression()) on X and y. After scaling,
        the weights are comparable. Return a list of tuples (feature name, weight rounded to
        2 decimals), sorted by the size of the weight without its sign, biggest first.
        Tip: pipeline[-1] is the LinearRegression, X.columns has the names.
    ID: Latih make_pipeline(StandardScaler(), LinearRegression()) pada X dan y. Setelah
        diskalakan, bobotnya bisa dibandingkan. Kembalikan list berisi tuple (nama fitur,
        bobot dibulatkan 2 desimal), urut dari bobot terbesar tanpa melihat tandanya.
        Tips: pipeline[-1] adalah LinearRegression-nya, X.columns berisi nama-namanya.
    Example / Contoh:
        scaled_weights(X, y)
            -> [('study_hours', 7.61), ('attendance', 3.19), ('sleep_hours', 1.9), ('assignments_done',
                1.33)]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def compare_models(models, X, y, folds):
    """
    Exercise 9 / Soal 9 (Challenge): A fair competition.
    EN: models is a dict: name -> unfitted model. Judge each one with
        cross_val_score(model, X, y, cv=folds). Return a DataFrame with the columns "model",
        "mean_r2", "std_r2" (2 decimals), best mean_r2 first.
    ID: models adalah dict: nama -> model yang belum dilatih. Nilai masing-masing dengan
        cross_val_score(model, X, y, cv=folds). Kembalikan DataFrame dengan kolom "model",
        "mean_r2", "std_r2" (2 desimal), mean_r2 terbaik lebih dulu.
    Example / Contoh:
        compare_models({"tree": DecisionTreeRegressor(max_depth=3, random_state=0),
                        "linear": LinearRegression()}, X, y, 5)
        -> the first row is "linear" / baris pertamanya "linear"
    """
    pass


def what_if(model, student, feature, values):
    """
    Exercise 10 / Soal 10 (Challenge): What if this student changes one habit?
    EN: model is fitted. student is a dict with one value per feature, in the order the model
        was trained with. For every number in `values`, replace student[feature] by that
        number and predict. Return a dict: value -> predicted score (1 decimal), but keep the
        prediction between 0 and 100. Don't change `student` itself!
    ID: model sudah dilatih. student adalah dict berisi satu nilai per fitur, urut seperti
        saat model dilatih. Untuk setiap angka di `values`, ganti student[feature] dengan
        angka itu lalu prediksi. Kembalikan dict: nilai -> prediksi skor (1 desimal), tapi
        jaga prediksinya di antara 0 dan 100. Jangan ubah `student`!
    Example / Contoh:
        student = {"study_hours": 5, "sleep_hours": 6, "attendance": 80, "assignments_done": 6}
        what_if(train_linear(X, y), student, "study_hours", [5, 10, 15])
            -> {5: 56.4, 10: 64.7, 15: 73.0}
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


# EN: The checker makes its own data and its own models here, so an earlier exercise that is
#     not finished yet can't break a later one.
# ID: Checker membuat data dan modelnya sendiri di sini, jadi soal awal yang belum selesai
#     tidak merusak pengecekan soal berikutnya.
def _data():
    df = pd.read_csv(DATA_FILE)
    return df[FEATURES], df["final_score"]


def _parts(seed=42, size=0.25):
    X, y = _data()
    names = ("X_train", "X_test", "y_train", "y_test")
    return dict(zip(names, train_test_split(X, y, test_size=size, random_state=seed)))


def _linear(X, y):
    return LinearRegression().fit(X, y)


def _args(parts):
    return parts["X_train"], parts["y_train"], parts["X_test"], parts["y_test"]


def _prices():
    X = pd.DataFrame({"size": [20, 35, 50, 65, 80, 95, 110, 40], "age": [30, 5, 12, 25, 8, 2, 15, 20]})
    return X, 3.0 * X["size"] - 2.0 * X["age"] + 10


def _test_make_xy(t):
    df = pd.read_csv(DATA_FILE)
    X, y = _data()
    t.case("make_xy(habits, FEATURES, 'final_score')", make_xy, (df, FEATURES, "final_score"), (X, y))
    t.case("make_xy(habits, ['attendance'], 'sleep_hours')", make_xy, (df, ["attendance"], "sleep_hours"),
           (df[["attendance"]], df["sleep_hours"]))


def _test_split(t):
    X, y = _data()
    for size, seed in ((0.25, 42), (0.4, 7)):
        t.case(f"split_data(X, y, {size}, {seed})", split_data, (X, y, size, seed), _parts(seed, size))


def _test_train_linear(t):
    for label, (X, y) in (("train_linear(X, y)", _data()), ("train_linear(house sizes, prices)", _prices())):
        model = t.call(label, train_linear, X, y)
        t.ok(label, isinstance(model, LinearRegression), f"expected a LinearRegression, got {type(model).__name__}")
        t.ok(label, hasattr(model, "coef_"), "the model is not fitted yet: call .fit()")
        if t.problem is None:
            t.ok(label, np.allclose(model.predict(X), _linear(X, y).predict(X)), "wrong predictions: is it trained on X and y?")


def _test_explain(t):
    X, y = _prices()
    t.case("explain_model(house model, ['size', 'age'])", explain_model, (_linear(X, y), ["size", "age"]),
           {"size": 3.0, "age": -2.0, "intercept": 10.0}, 0.011)
    X, y = _data()
    t.case("explain_model(score model, FEATURES)", explain_model, (_linear(X, y), FEATURES),
           {'study_hours': 1.67, 'sleep_hours': 1.81, 'attendance': 0.3, 'assignments_done': 0.82,
            'intercept': 8.32}, 0.011)


def _test_evaluate(t):
    for seed in (42, 3):
        parts = _parts(seed)
        model = _linear(parts["X_train"], parts["y_train"])
        prediction = model.predict(parts["X_test"])
        error = parts["y_test"] - prediction
        real = parts["y_test"]
        expected = {"mae": float(error.abs().mean()), "rmse": float((error ** 2).mean() ** 0.5),
                    "r2": float(1 - (error ** 2).sum() / ((real - real.mean()) ** 2).sum())}
        t.case(f"evaluate(linear model, test set with seed {seed})", evaluate, (model, parts["X_test"], real), expected, 0.0051)


def _test_improvement(t):
    parts = _parts()
    t.case("improvement(linear model, ...)", improvement, (_linear(parts["X_train"], parts["y_train"]), *_args(parts)),
           (8.31, 4.02, True), 0.011)
    parts = _parts(1)
    bad = _linear(parts["X_train"], -parts["y_train"])
    t.case("improvement(a very bad model, ...)", improvement, (bad, *_args(parts)),
           (9.82, 138.83, False), 0.011)


def _test_depth_table(t):
    for seed, depths in ((42, [1, 3, 10]), (5, [2, 4])):
        parts = _parts(seed)
        rows = []
        for depth in depths:
            tree = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(parts["X_train"], parts["y_train"])
            rows.append([depth, tree.score(parts["X_train"], parts["y_train"]), tree.score(parts["X_test"], parts["y_test"])])
        t.case(f"depth_table(parts with seed {seed}, {depths})", depth_table, (parts, depths),
               pd.DataFrame(rows, columns=["depth", "train_r2", "test_r2"]), 0.0051)


def _test_scaled_weights(t):
    t.case("scaled_weights(X, y)", scaled_weights, _data(), [('study_hours', 7.61), ('attendance', 3.19), ('sleep_hours', 1.9),
                     ('assignments_done', 1.33)], 0.011)
    t.case("scaled_weights(house sizes, prices)", scaled_weights, _prices(), [('size', 87.77), ('age', -18.38)], 0.011)
    X, y = _prices()
    t.case("scaled_weights(house sizes, -prices)", scaled_weights, (X[["age", "size"]], -y),
           [('size', -87.77), ('age', 18.38)], 0.011)


def _test_compare_models(t):
    X, y = _data()
    models = {"tree": DecisionTreeRegressor(max_depth=3, random_state=0), "linear": LinearRegression(),
              "stump": DecisionTreeRegressor(max_depth=1, random_state=0)}
    for folds in (5, 3):
        rows = []
        for name, model in models.items():
            scores = cross_val_score(model, X, y, cv=folds)
            rows.append([name, scores.mean(), scores.std()])
        expected = pd.DataFrame(rows, columns=["model", "mean_r2", "std_r2"]).sort_values("mean_r2", ascending=False)
        t.case(f"compare_models(3 models, X, y, {folds})", compare_models, (models, X, y, folds), expected, 0.0051)


def _test_what_if(t):
    X, y = _data()
    student = {"study_hours": 5, "sleep_hours": 6, "attendance": 80, "assignments_done": 6}
    for feature, values, expected in (
            ("study_hours", [5, 10, 15], {5: 56.4, 10: 64.7, 15: 73.0}),
            ("attendance", [40, 100], {40: 44.4, 100: 62.4}),
            ("study_hours", [90, -90], {90: 100, -90: 0})):
        label = f"what_if(model, student, {feature!r}, {values})"
        t.case(label, what_if, (_linear(X, y), student, feature, values), expected, 0.11)
        t.ok(label, student["study_hours"] == 5 and student["attendance"] == 80, "your function changed `student`: use .copy()")


if __name__ == "__main__":
    _check_all("Topic 20 - Regression Exercises", [
        (make_xy, _test_make_xy, (), ()),
        (split_data, _test_split, ("train_test_split",), ()),
        (train_linear, _test_train_linear, (), ()),
        (explain_model, _test_explain, (), ()),
        (evaluate, _test_evaluate, (), ()),
        (improvement, _test_improvement, (), ()),
        (depth_table, _test_depth_table, (), ()),
        (scaled_weights, _test_scaled_weights, ("StandardScaler",), ()),
        (compare_models, _test_compare_models, ("cross_val_score",), ()),
        (what_if, _test_what_if, (), ()),
    ])
