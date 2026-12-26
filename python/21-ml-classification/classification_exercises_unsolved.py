"""
Topic 21 - Classification Exercises (UNSOLVED)
Topik 21 - Latihan Klasifikasi (BELUM DIKERJAKAN)
=================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python classification_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python classification_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Remember / Ingat:
    1 = at risk (the class we want to find), 0 = safe
    1 = berisiko (kelas yang ingin ditemukan), 0 = aman

Rules / Aturan:
    - Only use Topic 01-21 material. / Hanya pakai materi Topik 01-21.
    - NO HARDCODING, never change the data you receive, don't rename anything,
      don't edit the checker.
      JANGAN HARDCODE, jangan ubah data yang kamu terima, jangan ganti nama apa pun,
      jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as classification_exercises_solved.py.
Simpan jawabanmu sebagai classification_exercises_solved.py.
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
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

HERE = Path(__file__).parent
DATA_FILE = HERE / "study_habits.csv"       # 120 made-up students / 120 mahasiswa rekaan
habits = pd.read_csv(DATA_FILE)
FEATURES = ["study_hours", "sleep_hours", "attendance", "assignments_done"]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def make_label(scores, passing=65):
    """
    Exercise 1 / Soal 1: From scores to 1 and 0.
    EN: scores is a Series. Return a Series with the same index: 1 where the score is BELOW
        `passing` (at risk), otherwise 0.
    ID: scores adalah Series. Kembalikan Series dengan index yang sama: 1 kalau nilainya DI
        BAWAH `passing` (berisiko), selain itu 0.
    Example / Contoh:
        make_label(pd.Series([80, 64.9, 65])).tolist()   -> [0, 1, 0]
    """
    pass


def split_balanced(X, y, test_size, seed):
    """
    Exercise 2 / Soal 2: A split that keeps the balance.
    EN: Split with train_test_split (test_size, random_state=seed) and keep the share of 1s
        equal with stratify. Return the four parts as a tuple in the usual order:
        (X_train, X_test, y_train, y_test).
    ID: Bagi dengan train_test_split (test_size, random_state=seed) dan jaga proporsi angka 1
        dengan stratify. Kembalikan keempat bagiannya sebagai tuple dengan urutan biasa:
        (X_train, X_test, y_train, y_test).
    """
    pass


def train_classifier(X_train, y_train):
    """
    Exercise 3 / Soal 3: Scaler + logistic regression.
    EN: Return a FITTED pipeline of StandardScaler() and LogisticRegression().
    ID: Kembalikan pipeline StandardScaler() dan LogisticRegression() yang SUDAH DILATIH.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def accuracy_and_baseline(y_train, y_test, prediction):
    """
    Exercise 4 / Soal 4: Is the accuracy really good?
    EN: Return a tuple (accuracy, baseline), both rounded to 2 decimals. The baseline always
        predicts the most frequent class of y_TRAIN; measure its accuracy on y_test.
        Tip: .mode()[0] gives the most frequent value of a Series.
    ID: Kembalikan tuple (akurasi, baseline), keduanya dibulatkan 2 desimal. Baseline selalu
        menebak kelas yang paling sering muncul di y_TRAIN; ukur akurasinya pada y_test.
        Tips: .mode()[0] memberi nilai yang paling sering di sebuah Series.
    Example / Contoh:
        accuracy_and_baseline(pd.Series([0, 0, 1]), pd.Series([0, 1, 1, 0]), np.array([0, 1, 0, 0]))
            -> (0.75, 0.5)
    """
    pass


def count_outcomes(real, prediction):
    """
    Exercise 5 / Soal 5: Your own confusion matrix.
    EN: real and prediction are arrays of 0 and 1. Return a dict with the counts "tp", "fp",
        "fn", "tn" (int, in that order). Do it with masks and &, without confusion_matrix.
    ID: real dan prediction adalah array berisi 0 dan 1. Kembalikan dict berisi jumlah "tp",
        "fp", "fn", "tn" (int, urut seperti itu). Pakai mask dan &, tanpa confusion_matrix.
    Example / Contoh:
        count_outcomes(np.array([1, 1, 1, 0, 0]), np.array([1, 0, 1, 1, 0]))
            -> {'tp': 2, 'fp': 1, 'fn': 1, 'tn': 1}
    """
    pass


def quality(outcomes):
    """
    Exercise 6 / Soal 6: Precision, recall and F1 by hand.
    EN: outcomes is the dict of Exercise 5. Return a tuple (precision, recall, f1), rounded to
        2 decimals at the end. Whenever you would divide by 0, the result is 0.0.
    ID: outcomes adalah dict dari Soal 5. Kembalikan tuple (precision, recall, f1),
        dibulatkan 2 desimal di akhir. Setiap kali akan membagi dengan 0, hasilnya 0.0.
    Examples / Contoh:
        quality({"tp": 2, "fp": 1, "fn": 1, "tn": 1})   -> (0.67, 0.67, 0.67)
        quality({"tp": 0, "fp": 0, "fn": 3, "tn": 9})   -> (0.0, 0.0, 0.0)
    """
    pass


def risk_list(model, students, features, n):
    """
    Exercise 7 / Soal 7: Who needs help first?
    EN: model is fitted on `features`. students is a DataFrame with "student_id" and the
        features. Return a DataFrame with the columns "student_id" and "risk" (the chance of
        class 1, rounded to 2 decimals) for the n students with the highest risk, highest
        first. Sort BEFORE you round.
    ID: model sudah dilatih dengan `features`. students adalah DataFrame berisi "student_id"
        dan fitur-fiturnya. Kembalikan DataFrame dengan kolom "student_id" dan "risk"
        (peluang kelas 1, dibulatkan 2 desimal) untuk n mahasiswa dengan risiko tertinggi,
        yang tertinggi lebih dulu. Urutkan SEBELUM membulatkan.
    """
    pass


def apply_threshold(risk, threshold):
    """
    Exercise 8 / Soal 8: Your own border.
    EN: risk is an array of probabilities. Return an array of 1 (risk >= threshold) and 0.
    ID: risk adalah array berisi peluang. Kembalikan array berisi 1 (risk >= threshold) dan 0.
    Example / Contoh:
        apply_threshold(np.array([0.2, 0.3, 0.9]), 0.3)   -> array([0, 1, 1])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def best_k(X_train, y_train, ks, folds):
    """
    Exercise 9 / Soal 9 (Challenge): Tune KNN.
    EN: For every k in the list `ks`, make a pipeline of StandardScaler() and
        KNeighborsClassifier(n_neighbors=k) and calculate the mean of
        cross_val_score(..., cv=folds). Return a tuple (best k, its mean rounded to 2
        decimals). On a tie, the k that comes first in the list wins.
    ID: Untuk setiap k di list `ks`, buat pipeline StandardScaler() dan
        KNeighborsClassifier(n_neighbors=k), lalu hitung rata-rata dari
        cross_val_score(..., cv=folds). Kembalikan tuple (k terbaik, rata-ratanya dibulatkan 2
        desimal). Kalau seri, k yang lebih dulu di list yang menang.
    """
    pass


def choose_threshold(real, risk, thresholds, min_recall):
    """
    Exercise 10 / Soal 10 (Challenge): Find enough students, with few false alarms.
    EN: Return the HIGHEST threshold from the list `thresholds` whose recall is still at least
        min_recall. If none reaches it, return None. Reuse apply_threshold, count_outcomes and
        quality. (quality() rounds the recall to 2 decimals; that is fine here.)
    ID: Kembalikan threshold TERTINGGI dari list `thresholds` yang recall-nya masih minimal
        min_recall. Kalau tidak ada yang mencapainya, kembalikan None. Pakai ulang
        apply_threshold, count_outcomes, dan quality. (quality() membulatkan recall 2 desimal;
        di sini tidak masalah.)
    Example / Contoh:
        real = np.array([1, 1, 0, 1, 0]);  risk = np.array([0.9, 0.6, 0.55, 0.4, 0.1])
        choose_threshold(real, risk, [0.3, 0.5, 0.7], 0.6)
            -> 0.5     (recall: 0.3 -> 1.0, 0.5 -> 0.67, 0.7 -> 0.33)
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


# EN: The checker makes its own data and models, so an unfinished exercise can't break another
#     one. Only Exercise 10 reuses your Exercise 5, 6 and 8.
# ID: Checker membuat data dan modelnya sendiri, jadi soal yang belum selesai tidak merusak soal
#     lain. Hanya Soal 10 yang memakai Soal 5, 6, dan 8 buatanmu.
def _data(limit=65):
    df = pd.read_csv(DATA_FILE)
    return df[FEATURES], pd.Series([1 if score < limit else 0 for score in df["final_score"]])


def _model(X, y):
    return make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)


def _test_split(t):
    X, y = _data()
    for size, seed in ((0.25, 42), (0.4, 7)):
        label = f"split_balanced(X, y, {size}, {seed})"
        expected = tuple(train_test_split(X, y, test_size=size, random_state=seed, stratify=y))
        t.case(label, split_balanced, (X, y, size, seed), expected)


def _test_train(t):
    for limit in (65, 75):
        X, y = _data(limit)
        label = f"train_classifier(X, y)  (at risk = below {limit})"
        model = t.call(label, train_classifier, X, y)
        t.ok(label, hasattr(model, "named_steps"), f"expected a pipeline, got {type(model).__name__}")
        t.ok(label, "standardscaler" in getattr(model, "named_steps", {}), "the StandardScaler is missing")
        if t.problem is None:
            t.ok(label, np.allclose(model.predict_proba(X), _model(X, y).predict_proba(X), atol=1e-3),
                 "other probabilities than expected: is it fitted on X and y, with the default settings?")


def _test_risk_list(t):
    df = pd.read_csv(DATA_FILE)
    for limit, features, n in ((65, FEATURES, 5), (70, ["attendance", "sleep_hours"], 3)):
        model = _model(df[features], _data(limit)[1])
        chances = [float(row[1]) for row in model.predict_proba(df[features])]
        pairs = sorted(zip(chances, df["student_id"].tolist()), reverse=True)[:n]
        expected = pd.DataFrame({"student_id": [pair[1] for pair in pairs], "risk": [pair[0] for pair in pairs]})
        t.case(f"risk_list(model, students, {features}, {n})", risk_list, (model, df, features, n), expected, 0.0051)


def _test_best_k(t):
    X, y = _data()
    for ks, folds in (([1, 5, 15], 5), ([25, 3, 60], 3), ([7, 7], 4)):
        means = [float(cross_val_score(make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k)), X, y, cv=folds).mean())
                 for k in ks]
        t.case(f"best_k(X, y, {ks}, {folds})", best_k, (X, y, ks, folds), (ks[means.index(max(means))], max(means)), 0.0051)


if __name__ == "__main__":
    _real = np.array([1, 1, 0, 1, 0, 0, 1])
    _risk = np.array([0.9, 0.6, 0.55, 0.4, 0.1, 0.8, 0.75])
    _check_all("Topic 21 - Classification Exercises", [
        (make_label, _cases(make_label, "make_label", [
            ((pd.Series([80, 64.9, 65]),), pd.Series([0, 1, 0])),
            ((pd.Series([79, 80, 10], index=[5, 6, 9]), 80), pd.Series([1, 0, 1], index=[5, 6, 9]))]), (), ("for", "while")),
        (split_balanced, _test_split, ("train_test_split",), ()),
        (train_classifier, _test_train, (), ()),
        (accuracy_and_baseline, _cases(accuracy_and_baseline, "accuracy_and_baseline", [
            ((pd.Series([0, 0, 1]), pd.Series([0, 1, 1, 0]), np.array([0, 1, 0, 0])), (0.75, 0.5)),
            ((pd.Series([1, 0, 1, 1]), pd.Series([0, 1, 0], index=[8, 3, 5]), np.array([0, 0, 0])), (0.67, 0.33)),
            ((pd.Series([1, 0, 0]), pd.Series([1, 1, 1, 0]), np.array([1, 1, 1, 0])), (1.0, 0.25))]), (), ()),
        (count_outcomes, _cases(count_outcomes, "count_outcomes", [
            ((np.array([1, 1, 1, 0, 0]), np.array([1, 0, 1, 1, 0])), {"tp": 2, "fp": 1, "fn": 1, "tn": 1}),
            ((_real, np.array([0, 0, 0, 0, 1, 1, 1])), {'tp': 1, 'fp': 2, 'fn': 3, 'tn': 1}),
            ((np.array([0, 0]), np.array([0, 0])), {"tp": 0, "fp": 0, "fn": 0, "tn": 2})]), (), ("for", "while", "confusion_matrix")),
        (quality, _cases(quality, "quality", [
            (({"tp": 2, "fp": 1, "fn": 1, "tn": 1},), (0.67, 0.67, 0.67)),
            (({"tp": 0, "fp": 0, "fn": 3, "tn": 9},), (0.0, 0.0, 0.0)),
            (({"tp": 1, "fp": 0, "fn": 0, "tn": 4},), (1.0, 1.0, 1.0)),
            (({"tp": 0, "fp": 4, "fn": 0, "tn": 9},), (0.0, 0.0, 0.0)),
            (({"tp": 8, "fp": 2, "fn": 5, "tn": 40},), (0.8, 0.62, 0.7)),
            (({"tp": 1, "fp": 4, "fn": 5, "tn": 40},), (0.2, 0.17, 0.18))]), (), ()),
        (risk_list, _test_risk_list, ("predict_proba",), ()),
        (apply_threshold, _cases(apply_threshold, "apply_threshold", [
            ((np.array([0.2, 0.3, 0.9]), 0.3), np.array([0, 1, 1])),
            ((_risk, 0.6), np.array([1, 1, 0, 0, 0, 1, 1]))]), (), ("for", "while")),
        (best_k, _test_best_k, ("cross_val_score",), ()),
        (choose_threshold, _cases(choose_threshold, "choose_threshold", [
            ((np.array([1, 1, 0, 1, 0]), np.array([0.9, 0.6, 0.55, 0.4, 0.1]), [0.3, 0.5, 0.7], 0.6), 0.5),
            ((_real, _risk, [0.7, 0.2, 0.5, 0.3], 0.9), 0.3), ((_real, _risk, [0.7, 0.2, 0.5, 0.3], 0.5), 0.7),
            ((_real, _risk, [0.95, 0.85], 0.5), None)]), (), ()),
    ])
