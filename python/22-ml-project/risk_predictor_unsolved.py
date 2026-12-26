"""
Topic 22 - Final Project: Student Risk Predictor (UNSOLVED)
Topik 22 - Proyek Akhir: Prediksi Risiko Mahasiswa (BELUM DIKERJAKAN)
=====================================================================
EN - What is this?
    A complete machine learning program: load data, prepare it, compare models, test the
    best one, save it, and use it for new students. Read README.md and run
    pipeline_basics.py first.
ID - Ini apa?
    Program machine learning yang utuh: memuat data, menyiapkannya, membandingkan model,
    menguji yang terbaik, menyimpannya, dan memakainya untuk mahasiswa baru. Baca README.md
    dan jalankan pipeline_basics.py dulu.

EN - How to use:
    1. Replace every `pass`, in the order of the build steps in README.md.
    2. Test your functions:   python risk_predictor_unsolved.py --check
    3. Start the program:     python risk_predictor_unsolved.py
ID - Cara pakai:
    1. Ganti setiap `pass`, sesuai urutan pengerjaan di README.md.
    2. Uji fungsimu:          python risk_predictor_unsolved.py --check
    3. Jalankan programnya:   python risk_predictor_unsolved.py

Rules / Aturan:
    - Only use Topic 01-22 material. / Hanya pakai materi Topik 01-22.
    - 1 = at risk (final score below 65), 0 = safe.
      1 = berisiko (nilai akhir di bawah 65), 0 = aman.
    - Reuse your own functions. No hardcoding. Don't edit the checker.
      Pakai ulang fungsimu sendiri. Jangan hardcode. Jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as risk_predictor_solved.py.
Simpan jawabanmu sebagai risk_predictor_solved.py.
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

HERE = Path(__file__).parent
HISTORY_FILE = HERE / "students_history.csv"        # 400 made-up students with a final score
NEW_FILE = HERE / "new_students.csv"                # 15 made-up students without a score
MODEL_FILE = HERE / "output_model.joblib"           # made by your program / dibuat programmu
PREDICTION_FILE = HERE / "output_predictions.csv"   # made by your program / dibuat programmu

NUMBERS = ["study_hours", "sleep_hours", "attendance", "assignments_done", "commute_minutes"]
TEXTS = ["program", "works_part_time"]
PASSING = 65

# EN: The lowest and highest value a user may type. / ID: Nilai terendah dan tertinggi yang boleh diketik.
LIMITS = {"study_hours": (0, 80), "sleep_hours": (2, 14), "attendance": (0, 100),
          "assignments_done": (0, 10), "commute_minutes": (0, 300)}


def candidate_models():
    """EN: Given: three untrained models to compare. / ID: Sudah jadi: tiga model untuk dibandingkan."""
    return {
        "tree": DecisionTreeClassifier(max_depth=4, random_state=0),
        "forest": RandomForestClassifier(n_estimators=60, random_state=0),
        "logistic": LogisticRegression(),
    }


# ---------------------------------------------------------------------------
# PART 1 - Data
# ---------------------------------------------------------------------------

def load_history(path):
    """
    Check 1: Features and label.
    EN: Read the CSV. Return a tuple (X, y): X has the columns NUMBERS + TEXTS, y is a Series
        with 1 where final_score < PASSING, otherwise 0. Leave the missing values alone: the
        pipeline will handle them.
    ID: Baca CSV-nya. Kembalikan tuple (X, y): X berisi kolom NUMBERS + TEXTS, y adalah Series
        bernilai 1 kalau final_score < PASSING, selain itu 0. Biarkan nilai yang hilang:
        pipeline yang akan mengurusnya.
    """
    pass


def split_history(X, y, seed=42):
    """
    Check 2: Hide 20% for the final exam.
    EN: Return (X_train, X_test, y_train, y_test) with test_size=0.2, random_state=seed and
        stratified on y.
    ID: Kembalikan (X_train, X_test, y_train, y_test) dengan test_size=0.2, random_state=seed,
        dan stratify terhadap y.
    """
    pass


# ---------------------------------------------------------------------------
# PART 2 - Models
# ---------------------------------------------------------------------------

def build_pipeline(model):
    """
    Check 3: Preparation + model in one object.
    EN: Return an UNFITTED pipeline: a ColumnTransformer followed by `model`.
            NUMBERS -> SimpleImputer(median), then StandardScaler
            TEXTS   -> SimpleImputer(most_frequent), then OneHotEncoder(handle_unknown="ignore")
    ID: Kembalikan pipeline yang BELUM dilatih: ColumnTransformer lalu `model`. Langkah untuk
        NUMBERS dan TEXTS ada di atas.
    """
    pass


def compare_models(models, X_train, y_train, folds=5):
    """
    Check 4: Who finds the most students at risk?
    EN: models is a dict: name -> untrained model. Put each one in build_pipeline() and judge it
        with cross_val_score, once with scoring="recall" and once with scoring="accuracy".
        Return a DataFrame "model", "recall", "accuracy" (means, 3 decimals), highest recall
        first.
    ID: models adalah dict: nama -> model yang belum dilatih. Masukkan masing-masing ke
        build_pipeline() lalu nilai dengan cross_val_score, sekali dengan scoring="recall" dan
        sekali dengan scoring="accuracy". Kembalikan DataFrame "model", "recall", "accuracy"
        (rata-rata, 3 desimal), recall tertinggi lebih dulu.
    """
    pass


def train_best(models, X_train, y_train):
    """
    Check 5: Train the winner.
    EN: Use compare_models() to find the best model, build its pipeline, fit it on ALL training
        rows, and return a tuple (name, fitted pipeline).
    ID: Pakai compare_models() untuk mencari model terbaik, buat pipeline-nya, latih dengan SEMUA
        baris training, lalu kembalikan tuple (nama, pipeline yang sudah dilatih).
    """
    pass


def test_report(model, X_test, y_test):
    """
    Check 6: The final exam.
    EN: Return a dict with "accuracy", "precision", "recall", "f1" on the test set and "baseline"
        (the accuracy of always answering 0), in that order, each rounded to 2 decimals.
    ID: Kembalikan dict berisi "accuracy", "precision", "recall", "f1" pada data test dan
        "baseline" (akurasi kalau selalu menjawab 0), urut seperti itu, dibulatkan 2 desimal.
    """
    pass


# ---------------------------------------------------------------------------
# PART 3 - Use the model / Memakai model
# ---------------------------------------------------------------------------

def load_model(path):
    """
    Check 7: Load a saved model, if there is one.
    EN: The file is written with joblib.dump(model, path) (you do that in main). Return the loaded
        model, or None if the file does not exist. Tip: path.exists()
    ID: File-nya ditulis dengan joblib.dump(model, path) (kamu lakukan di main). Kembalikan model
        yang dimuat, atau None kalau file-nya tidak ada. Tips: path.exists()
    """
    pass


def read_number(text, name):
    """
    Check 8: Check what the user typed.
    EN: Turn text into a float for the feature `name`. Raise a ValueError with a clear message
        if it is not a number, or if it lies outside LIMITS[name] (the limits are allowed).
        "nan" is not a number for us: float("nan") works, so check that too.
        Tip: a comparison with nan is always False, so test whether the value is INSIDE.
    ID: Ubah teks menjadi float untuk fitur `name`. Raise ValueError dengan pesan yang jelas kalau
        bukan angka, atau kalau di luar LIMITS[name] (nilai batasnya boleh). "nan" kita anggap
        bukan angka: float("nan") itu berhasil, jadi cek juga.
        Tips: perbandingan dengan nan selalu False, jadi uji apakah nilainya ada DI DALAM batas.
    Examples / Contoh:
        read_number(" 7.5 ", "sleep_hours")  -> 7.5
        read_number("150", "attendance")     -> ValueError
    """
    pass


def risk_level(risk):
    """
    Check 9: From a probability to a word.
    EN: "high" from 0.6, "medium" from 0.3, otherwise "low".
    ID: "high" mulai 0.6, "medium" mulai 0.3, selain itu "low".
    """
    pass


def predict_student(model, student):
    """
    Check 10: One student.
    EN: student is a dict with a value for every column of NUMBERS + TEXTS. Return a tuple
        (risk, level): the chance of class 1 rounded to 2 decimals, and risk_level() of the
        rounded number.
    ID: student adalah dict berisi nilai untuk setiap kolom NUMBERS + TEXTS. Kembalikan tuple
        (risk, level): peluang kelas 1 dibulatkan 2 desimal, dan risk_level() dari angka yang
        sudah dibulatkan.
    """
    pass


def predict_file(model, source_path, output_path):
    """
    Check 11: A whole class at once.
    EN: Read source_path (student_id + NUMBERS + TEXTS). Make a table with "student_id", "risk"
        (2 decimals) and "level" (from the rounded risk), sorted by risk, highest first; on a tie
        the lowest student_id first. Save it to output_path without the index and return it.
    ID: Baca source_path (student_id + NUMBERS + TEXTS). Buat tabel berisi "student_id", "risk"
        (2 desimal), dan "level" (dari risk yang sudah dibulatkan), urut dari risk tertinggi;
        kalau sama, student_id terkecil lebih dulu. Simpan ke output_path tanpa index lalu
        kembalikan tabelnya.
    """
    pass


# ---------------------------------------------------------------------------
# PART 4 - The program (not checked) / Programnya (tidak dicek)
# ---------------------------------------------------------------------------
def main():
    """
    EN: A menu that repeats until 0:
            1. Train and test   load, split, print compare_models(), train_best(), print
                                test_report(), then joblib.dump(model, MODEL_FILE)
            2. Predict one      ask every value (read_number in a try/except loop), print the risk
            3. Predict a file   predict_file(model, NEW_FILE, PREDICTION_FILE), print the table
            0. Exit
        Menu 2 and 3 use load_model(). No model yet -> a friendly message, no crash.
    ID: Menu yang berulang sampai 0: latih dan uji, prediksi satu mahasiswa, prediksi satu file,
        keluar (detailnya di atas). Menu 2 dan 3 memakai load_model(). Belum ada model -> pesan
        yang ramah, tanpa crash.
    """
    # EN: Delete these two lines when you start. / ID: Hapus dua baris ini saat mulai.
    print("main() is not implemented yet. Test your functions first:")
    print(f"python {Path(__file__).name} --check")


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


# EN: The checker builds its own data and pipelines. Only the functions that a docstring tells you to
#     reuse are needed for a later check.
# ID: Checker membuat data dan pipeline-nya sendiri. Hanya fungsi yang diminta dipakai ulang di docstring
#     yang dibutuhkan oleh pengecekan berikutnya.
def _history(passing=65):
    df = pd.read_csv(HISTORY_FILE)
    return df[NUMBERS + TEXTS], pd.Series([1 if score < passing else 0 for score in df["final_score"]])


def _parts():
    X, y = _history()
    return train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)


def _simple_model():
    """A small fitted model that only looks at the numbers (used to test Part 3)."""
    X, y = _history()
    model = make_pipeline(ColumnTransformer([("numbers", SimpleImputer(strategy="median"), NUMBERS)]),
                          DecisionTreeClassifier(max_depth=3, random_state=0))
    return model.fit(X, y)


def _student(**changes):
    student = {"study_hours": 5.0, "sleep_hours": 6.0, "attendance": 70.0, "assignments_done": 6,
               "commute_minutes": 30, "program": "Informatics", "works_part_time": "no"}
    student.update(changes)
    return student


def _test_load_history(t):
    import tempfile
    t.case("load_history(HISTORY_FILE)", load_history, (HISTORY_FILE,), _history())
    X, y = _history()
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "small.csv"
        pd.read_csv(HISTORY_FILE).iloc[100:130].to_csv(path, index=False)
        t.case("load_history(a file with 30 other students)", load_history, (path,),
               (X.iloc[100:130].reset_index(drop=True), y.iloc[100:130].reset_index(drop=True)))


def _test_split(t):
    X, y = _history()
    for seed in (42, 7):
        t.case(f"split_history(X, y, {seed})", split_history, (X, y, seed),
               tuple(train_test_split(X, y, test_size=0.2, random_state=seed, stratify=y)))


def _test_build(t):
    label = "build_pipeline(LogisticRegression())"
    pipeline = t.call(label, build_pipeline, LogisticRegression())
    t.ok(label, hasattr(pipeline, "named_steps"), f"expected a pipeline, got {type(pipeline).__name__}")
    if t.problem is not None:
        return
    t.ok(label, isinstance(pipeline[0], ColumnTransformer), "the first step must be a ColumnTransformer")
    t.ok(label, isinstance(pipeline[-1], LogisticRegression), "the last step must be the model")
    if t.problem is not None:
        return
    X, y = _history()
    t.current = label + ".fit(raw table)"
    pipeline.fit(X, y)
    shape = pipeline[0].transform(X).shape
    t.ok(label, shape == (400, 10), f"after the preparation: expected 400 rows and 10 columns (5 numbers, 3 programs, "
                                    f"yes, no), got {shape}")
    table = pipeline[0].transform(X)
    table = table.toarray() if hasattr(table, "toarray") else np.asarray(table)
    numbers = [column for column in table.T if len(set(column.tolist())) > 2]
    t.ok(label, len(numbers) == 5 and all(abs(column.mean()) < 1e-6 and abs(column.std() - 1) < 1e-6 for column in numbers),
         "the numbers are not standardized (mean 0, std 1)")
    pair = pipeline[0].transform(pd.DataFrame([_student(sleep_hours=np.nan), _student(sleep_hours=X["sleep_hours"].median())]))
    pair = pair.toarray() if hasattr(pair, "toarray") else np.asarray(pair)
    t.ok(label, np.allclose(pair[0].astype(float), pair[1].astype(float)), "a missing number should become the median of its column in the training data")
    strange = pd.DataFrame([_student(program="Mathematics", sleep_hours=np.nan)])
    t.current = label + ": a program that was not in the training data"
    pipeline.predict(strange)
    label = "build_pipeline(DecisionTreeClassifier())"
    t.ok(label, isinstance(t.call(label, build_pipeline, DecisionTreeClassifier())[-1], DecisionTreeClassifier),
         "the last step must be the model you received")


def _test_compare(t):
    X_train, X_test, y_train, y_test = _parts()
    models = {"stump": DecisionTreeClassifier(max_depth=1, random_state=0), "deep": DecisionTreeClassifier(random_state=0),
              "logistic": LogisticRegression()}
    label = "compare_models(3 models, X_train, y_train, 4)"
    result = t.call(label, compare_models, models, X_train, y_train, 4)
    t.ok(label, isinstance(result, pd.DataFrame), f"expected a DataFrame, got {type(result).__name__}")
    if t.problem is not None:
        return
    t.ok(label, result.columns.tolist() == ["model", "recall", "accuracy"], f"columns: {result.columns.tolist()}")
    if t.problem is not None:
        return
    t.ok(label, sorted(result["model"]) == sorted(models), f"models: {result['model'].tolist()}")
    t.ok(label, result["recall"].tolist() == sorted(result["recall"], reverse=True), "sort by recall, highest first")
    for name, recall, accuracy in result.itertuples(index=False):
        for measure, got in (("recall", recall), ("accuracy", accuracy)):
            want = cross_val_score(build_pipeline(models[name]), X_train, y_train, cv=4, scoring=measure).mean()
            t.ok(label, abs(want - got) < 0.0011 and abs(got - round(got, 3)) < 1e-9, f"{measure} of {name!r}: expected {want:.3f}, got {got}")
    label = "compare_models(1 other model, X_train, y_train)"
    result = t.call(label, compare_models, {"small": DecisionTreeClassifier(max_depth=2, random_state=0)}, X_train, y_train)
    t.ok(label, result["model"].tolist() == ["small"], f"expected one row for 'small', got {result['model'].tolist()}")


def _test_train_best(t):
    X_train, X_test, y_train, y_test = _parts()
    models = {"stump": DecisionTreeClassifier(max_depth=1, random_state=0), "logistic": LogisticRegression()}
    label = "train_best(2 models, X_train, y_train)"
    result = t.call(label, train_best, models, X_train, y_train)
    t.ok(label, isinstance(result, tuple) and len(result) == 2, "return two values: name, fitted pipeline")
    if t.problem is None:
        winner = compare_models(models, X_train, y_train)["model"].iloc[0]
        t.ok(label, result[0] == winner, f"expected the winner {winner!r}, got {result[0]!r}")
        t.ok(label, len(result[1].predict(X_test)) == len(X_test), "the pipeline can't predict")
        label = "train_best(1 other model, X_train, y_train)"
        result = t.call(label, train_best, {"deep": DecisionTreeClassifier(random_state=0)}, X_train, y_train)
        t.ok(label, result[0] == "deep" and isinstance(result[1][-1], DecisionTreeClassifier), "expected the model called 'deep'")


def _test_report(t):
    X, y = _history()
    model = _simple_model()
    for label, rows in (("test_report(model, all rows)", slice(None)), ("test_report(model, first 60 rows)", slice(0, 60))):
        real = np.array(y[rows].tolist())
        guess = model.predict(X[rows])
        tp, fp = ((real == 1) & (guess == 1)).sum(), ((real == 0) & (guess == 1)).sum()
        fn = ((real == 1) & (guess == 0)).sum()
        expected = {"accuracy": (real == guess).mean(), "precision": tp / (tp + fp), "recall": tp / (tp + fn),
                    "f1": 2 * tp / (2 * tp + fp + fn), "baseline": (real == 0).mean()}
        t.case(label, test_report, (model, X[rows], y[rows]), {key: float(value) for key, value in expected.items()}, 0.0051)


def _test_load_model(t):
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        t.case("load_model(a file that doesn't exist)", load_model, (Path(folder) / "nothing.joblib",), None)
        joblib.dump({"test": 123}, Path(folder) / "model.joblib")
        t.case("load_model(a saved file)", load_model, (Path(folder) / "model.joblib",), {"test": 123})


def _test_read_number(t):
    for text, name, expected in ((" 7.5 ", "sleep_hours", 7.5), ("100", "attendance", 100.0), ("0", "attendance", 0.0)):
        t.case(f"read_number({text!r}, {name!r})", read_number, (text, name), expected)
    for text, name in (("150", "attendance"), ("-1", "study_hours"), ("1", "sleep_hours"), ("abc", "attendance"), ("", "attendance"),
                       ("nan", "attendance")):
        label = f"read_number({text!r}, {name!r})"
        t.current = label
        try:
            result = read_number(text, name)
            t.fail(label, f"expected a ValueError, got {result!r}")
        except ValueError as error:
            t.ok(label, str(error).strip() != "", "give the ValueError a message")


def _test_predict_student(t):
    X, y = _history()
    model = _simple_model()
    for changes in ({}, {"study_hours": 20.0, "attendance": 95.0}, {"study_hours": 1.0, "sleep_hours": 4.5, "program": "Mathematics"}):
        student = _student(**changes)
        risk = round(float(model.predict_proba(pd.DataFrame([student]))[0][1]), 2)
        level = "high" if risk >= 0.6 else "medium" if risk >= 0.3 else "low"
        t.case(f"predict_student(model, student with {changes})", predict_student, (model, student), (risk, level))


def _test_predict_file(t):
    import tempfile
    model = _simple_model()
    students = pd.read_csv(NEW_FILE)
    with tempfile.TemporaryDirectory() as folder:
        for label, table in (("predict_file(model, NEW_FILE, path)", students), ("predict_file(model, 6 students, path)", students.iloc[8:2:-1])):
            source, output = Path(folder) / "in.csv", Path(folder) / "out.csv"
            table.to_csv(source, index=False)
            rows = [(-round(float(row[1]), 2), int(number))
                    for row, number in zip(model.predict_proba(table[NUMBERS + TEXTS]), table["student_id"])]
            rows = [[number, -risk, "high" if -risk >= 0.6 else "medium" if -risk >= 0.3 else "low"] for risk, number in sorted(rows)]
            expected = pd.DataFrame(rows, columns=["student_id", "risk", "level"])
            t.case(label, predict_file, (model, source, output), expected)
            t.ok(label, output.exists(), "no file was written to output_path")
            if output.exists():
                problem = _difference(expected, pd.read_csv(output))
                t.ok(label + " -> the CSV file", problem is None, problem)


if __name__ == "__main__":
    if "--check" not in sys.argv:
        main()
        raise SystemExit
    _check_all("Topic 22 - Student Risk Predictor", [
        (load_history, _test_load_history, (), ()),
        (split_history, _test_split, ("train_test_split",), ()),
        (build_pipeline, _test_build, ("SimpleImputer", "OneHotEncoder"), ()),
        (compare_models, _test_compare, ("build_pipeline",), ()),
        (train_best, _test_train_best, ("compare_models",), ()),
        (test_report, _test_report, (), ()),
        (load_model, _test_load_model, (), ()),
        (read_number, _test_read_number, (), ()),
        (risk_level, _cases(risk_level, "risk_level", [
            ((0.6,), "high"), ((0.59,), "medium"), ((0.3,), "medium"), ((0.29,), "low"), ((1.0,), "high"), ((0.0,), "low")]), (), ()),
        (predict_student, _test_predict_student, ("risk_level",), ()),
        (predict_file, _test_predict_file, ("to_csv",), ()),
    ])
