"""
Topic 59 - Better Models Exercises (UNSOLVED)
Topik 59 - Latihan Model yang Lebih Baik (BELUM DIKERJAKAN)
===========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python better_models_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python better_models_exercises_solved.py --compare     your models against scikit-learn,
       real data, about 10 seconds (Exercises 1, 2, 4, 6, 7, 8, 9)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python better_models_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python better_models_exercises_solved.py --compare     modelmu melawan scikit-learn, data
       asli, kira-kira 10 detik (Soal 1, 2, 4, 6, 7, 8, 9)

Rules / Aturan:
    - Only use NumPy and the standard library. scikit-learn is only used by --compare.
      Hanya pakai NumPy dan library standar. scikit-learn hanya dipakai oleh --compare.
    - "Error" always means the mean squared error: the mean of (prediction - truth) ** 2.
      "Error" selalu berarti mean squared error: rata-rata dari (prediksi - kebenaran) ** 2.
    - A fit function gets (X, y) and returns a model. A predict function gets (model, X) and returns an array.
      Fungsi fit menerima (X, y) dan mengembalikan sebuah model. Fungsi predict menerima (model, X) dan
      mengembalikan array.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as better_models_exercises_solved.py. / Simpan jawabanmu sebagai better_models_exercises_solved.py.
"""

import itertools
import sys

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

def make_folds(rows, k):
    """
    Exercise 1 / Soal 1: Everybody is tested once.
    EN: Share out the row numbers 0, 1, ..., rows - 1 to k groups, like cards: row 0 to the first group, row 1
        to the second one, and after the last group begin again with the first one. Return a list with k
        lists.
    ID: Bagikan nomor baris 0, 1, ..., rows - 1 ke k kelompok, seperti membagi kartu: baris 0 ke kelompok
        pertama, baris 1 ke kelompok kedua, dan setelah kelompok terakhir mulai lagi dari yang pertama.
        Kembalikan list berisi k list.
    Example / Contoh: make_folds(7, 3)   -> [[0, 3, 6], [1, 4], [2, 5]]
    """
    pass


def cross_error(fit, predict, X, y, k):
    """
    Exercise 2 / Soal 2: An honest grade (cross-validation).
    EN: Use the groups of make_folds. For every group: fit a new model with all OTHER rows, predict the rows
        of the group, and calculate the error. Return the mean of the k errors as a float.
    ID: Pakai kelompok dari make_folds. Untuk setiap kelompok: latih model baru dengan semua baris LAIN,
        prediksi baris di kelompok itu, lalu hitung error-nya. Kembalikan rata-rata dari k error itu sebagai
        float.
    """
    pass


def grid_search(options, score):
    """
    Exercise 3 / Soal 3: Try everything.
    EN: options: name -> list of values. score(settings) gets a dict name -> value and returns an error (lower
        is better). Try every combination exactly once, and return a tuple (best settings, its error). If
        several are equally good, take the first one. Order: the LAST name changes fastest, like the digits of
        a clock.
    ID: options: nama -> list berisi nilai. score(settings) menerima dict nama -> nilai dan mengembalikan
        error (makin kecil makin baik). Coba setiap kombinasi tepat satu kali, lalu kembalikan tuple
        (pengaturan terbaik, error-nya). Kalau ada beberapa yang sama baiknya, ambil yang pertama. Urutannya:
        nama TERAKHIR berubah paling cepat, seperti angka di jam digital.
    Example / Contoh: with options {"depth": [1, 2], "rate": [0.1, 0.5]} the second try is {"depth": 1, "rate": 0.5}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def fit_ridge(X, y, strength):
    """
    Exercise 4 / Soal 4: Keep the weights small (ridge regression).
    EN: The prediction is X @ weights + start. Find the weights and the start that make this sum as small as
        possible: the sum of all squared errors + strength * the sum of all squared weights. start isn't
        punished. Return a tuple (weights as an array, start as a float). How: subtract the mean of every
        column from X, and the mean of y from y. Then solve (X.T @ X + strength * I) weights = X.T @ y, where
        I is the identity matrix (np.eye). At the end, find the start: the prediction for the mean row must be
        the mean of y.
    ID: Prediksinya X @ weights + start. Cari weights dan start yang membuat jumlah ini sekecil mungkin:
        jumlah semua error kuadrat + strength * jumlah semua weight kuadrat. start tidak dihukum. Kembalikan
        tuple (weights sebagai array, start sebagai float). Caranya: kurangi X dengan rata-rata setiap
        kolomnya, dan y dengan rata-ratanya. Lalu selesaikan (X.T @ X + strength * I) weights = X.T @ y,
        dengan I matriks identitas (np.eye). Terakhir, cari start: prediksi untuk baris rata-rata harus sama
        dengan rata-rata y.
    """
    pass


def stop_round(errors, patience):
    """
    Exercise 5 / Soal 5: Stop when it doesn't get better (early stopping).
    EN: errors gives you the error on new data after round 1, 2, 3, ... Stop as soon as there was no new
        lowest error for `patience` rounds in a row, or when there are no more errors. Return the number of
        the round with the lowest error that you have seen (the first one, if equal). errors can be a
        generator that really trains the model, and every round costs time. So don't take more errors than you
        need.
    ID: errors memberimu error pada data baru setelah putaran 1, 2, 3, ... Berhenti begitu tidak ada error
        terendah baru selama `patience` putaran berturut-turut, atau kalau error-nya habis. Kembalikan nomor
        putaran dengan error terendah yang sudah kamu lihat (yang pertama, kalau sama). errors bisa berupa
        generator yang benar-benar melatih modelnya, dan setiap putaran butuh waktu. Jadi jangan mengambil
        error lebih banyak dari yang kamu butuhkan.
    Example / Contoh: stop_round([9, 7, 8, 7.5, 3], 2)   -> 2
    """
    pass


def best_stump(X, y):
    """
    Exercise 6 / Soal 6: A tree with one question.
    EN: A stump asks one question: is the value in this column <= limit? If yes, it predicts the mean y of all
        rows with yes, otherwise the mean y of the others. Possible limits are halfway between two neighboring
        different values of a column. Return the stump with the lowest error as a tuple (column, limit, mean
        if yes, mean if no). If no column has two different values, return None.
    ID: Stump mengajukan satu pertanyaan: apakah nilai di kolom ini <= limit? Kalau ya, prediksinya rata-rata
        y dari semua baris yang menjawab ya, kalau tidak, rata-rata y dari yang lain. Limit yang mungkin ada
        di tengah antara dua nilai berbeda yang bertetangga di sebuah kolom. Kembalikan stump dengan error
        terendah sebagai tuple (kolom, limit, rata-rata kalau ya, rata-rata kalau tidak). Kalau tidak ada
        kolom yang punya dua nilai berbeda, kembalikan None.
    Example / Contoh: best_stump(np.array([[1], [2], [8]]), np.array([5, 7, 30]))   -> (0, 5.0, 6.0, 30.0)
    """
    pass


def boost_predict(model, X):
    """
    Exercise 7 / Soal 7: Many small corrections.
    EN: model is a tuple (start, rate, stumps); every stump looks like in Exercise 6. The prediction for a row
        is start + rate * (the sum of the answers of all stumps). Return an array with one prediction per row.
    ID: model adalah tuple (start, rate, stumps); setiap stump bentuknya seperti di Soal 6. Prediksi untuk
        sebuah baris adalah start + rate * (jumlah jawaban semua stump). Kembalikan array berisi satu prediksi
        per baris.
    """
    pass


def boost(X, y, rounds, rate):
    """
    Exercise 8 / Soal 8: Learn from what is still wrong (gradient boosting).
    EN: Begin with the mean of y as the prediction for every row. Then, in every round: calculate what is
        still missing (y - prediction), find the best stump for these missing amounts, and add rate * its
        answers to the predictions. Return the model as a tuple (start, rate, stumps) for boost_predict.
    ID: Mulai dengan rata-rata y sebagai prediksi untuk setiap baris. Lalu, di setiap putaran: hitung apa yang
        masih kurang (y - prediksi), cari stump terbaik untuk kekurangan itu, lalu tambahkan rate * jawabannya
        ke prediksi. Kembalikan modelnya sebagai tuple (start, rate, stumps) untuk boost_predict.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def out_of_fold(models, X, y, k):
    """
    Exercise 9 / Soal 9 (Challenge): Let the models work together (stacking).
    EN: models is a list of tuples (fit, predict). A second model shall learn how much to trust each of them.
        For that it needs predictions that weren't made by heart. Return an array with one row per row of X
        and one column per model: the prediction of this model for this row, made by a version that was
        trained WITHOUT the group of this row (groups from make_folds).
    ID: models adalah list berisi tuple (fit, predict). Model kedua harus belajar seberapa besar ia bisa
        mempercayai masing-masing. Untuk itu ia butuh prediksi yang bukan hasil hafalan. Kembalikan array
        dengan satu baris per baris X dan satu kolom per model: prediksi model ini untuk baris ini, dibuat
        oleh versi yang dilatih TANPA kelompok baris ini (kelompok dari make_folds).
    """
    pass


def boost_yes_no(X, y, rounds, rate):
    """
    Exercise 10 / Soal 10 (Challenge): Boosting for yes or no.
    EN: y contains 0 and 1, both appear. Now the model predicts a score, and the chance for 1 is 1 / (1 + e **
        -score). Begin with the score log(p / (1 - p)), where p is the share of ones. In every round:
            1. calculate the chances, and what is missing: y - chance
            2. find the best stump for the missing amounts, but only keep its column and its limit
            3. the answer on each side is: sum of the missing amounts / sum of chance * (1 - chance), only
               with the rows of this side
            4. add rate * the answers to the scores
        Return the model as a tuple (start, rate, stumps), so that boost_predict returns the scores.
    ID: y berisi 0 dan 1, keduanya muncul. Sekarang modelnya memprediksi skor, dan peluang untuk 1 adalah 1 /
        (1 + e ** -skor). Mulai dengan skor log(p / (1 - p)), dengan p bagian angka satu. Di setiap putaran:
            1. hitung peluangnya, dan apa yang kurang: y - peluang
            2. cari stump terbaik untuk kekurangan itu, tapi simpan hanya kolom dan limit-nya
            3. jawaban di setiap sisi adalah: jumlah kekurangan / jumlah peluang * (1 - peluang), hanya dengan
               baris di sisi ini
            4. tambahkan rate * jawabannya ke skor
        Kembalikan modelnya sebagai tuple (start, rate, stumps), supaya boost_predict mengembalikan skornya.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def compare_models():
    """EN: Real data: 442 patients with diabetes, how much worse is it after a year? / ID: Data asli: 442
    pasien diabetes, seberapa memburuk setelah setahun?"""
    from sklearn.datasets import load_diabetes
    from sklearn.ensemble import GradientBoostingRegressor
    from sklearn.model_selection import train_test_split

    X, y = load_diabetes(return_X_y=True)
    X, X_test, y, y_test = train_test_split(X, y, test_size=0.3, random_state=1)
    ridge = (lambda X, y: fit_ridge(X, y, 0.1), lambda model, X: X @ model[0] + model[1])
    boosted = (lambda X, y: boost(X, y, 60, 0.1), boost_predict)
    average = (lambda X, y: y.mean(), lambda model, X: np.full(len(X), model))
    print(f"{'typical error / error khas':<34}{'5 folds':>9}{'test':>9}")
    for name, (fit, predict) in (("always the mean / selalu rata-rata", average), ("my ridge", ridge), ("my boosting, 60 stumps", boosted)):
        print(f"{name:<34}{cross_error(fit, predict, X, y, 5) ** 0.5:>9.1f}{((predict(fit(X, y), X_test) - y_test) ** 2).mean() ** 0.5:>9.1f}")
    weights, start = fit_ridge(out_of_fold([ridge, boosted], X, y, 5), y, 1.0)
    together = np.column_stack([predict(fit(X, y), X_test) for fit, predict in (ridge, boosted)]) @ weights + start
    print(f"{'both together / keduanya bersama':<34}{'':>9}{((together - y_test) ** 2).mean() ** 0.5:>9.1f}   (weights / bobot: {weights.round(2)})")
    model = GradientBoostingRegressor(n_estimators=60, learning_rate=0.1, max_depth=1).fit(X, y)
    print(f"{'scikit-learn boosting, 60 stumps':<34}{'':>9}{((model.predict(X_test) - y_test) ** 2).mean() ** 0.5:>9.1f}")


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


def _data(seed, rows, columns):
    rng = np.random.default_rng(seed)
    X = rng.normal(0, 3, (rows, columns)).round(2)
    return X, (2 * X[:, 0] - np.abs(X[:, -1]) * 1.5 + rng.normal(0, 1, rows)).round(2)


def _stump(X, y):
    """The best stump, written with plain lists."""
    rows, best = X.tolist(), None
    for column in range(len(rows[0])):
        values = sorted({row[column] for row in rows})
        for low, high in zip(values, values[1:]):
            limit = (low + high) / 2
            sides = [[goal for row, goal in zip(rows, y) if (row[column] <= limit) == yes] for yes in (True, False)]
            means = [sum(side) / len(side) for side in sides]
            error = sum((goal - mean) ** 2 for side, mean in zip(sides, means) for goal in side)
            if best is None or error < best[0] - 1e-9:
                best = (error, (column, limit, *means))
    return best


def _answers(stump, X):
    column, limit, left, right = stump
    return [left if row[column] <= limit else right for row in X.tolist()]


def _boosted(X, y, rounds, rate):
    goal = y.tolist()
    start = sum(goal) / len(goal)
    now, stumps = [start] * len(goal), []
    for _ in range(rounds):
        stumps.append(_stump(X, [a - b for a, b in zip(goal, now)])[1])
        now = [a + rate * b for a, b in zip(now, _answers(stumps[-1], X))]
    return start, rate, stumps


def _boosted_yes_no(X, y, rounds, rate):
    goal = y.tolist()
    start = math.log(sum(goal) / (len(goal) - sum(goal)))
    now, stumps = [start] * len(goal), []
    for _ in range(rounds):
        chance = [1 / (1 + math.exp(-score)) for score in now]
        column, limit, _, _ = _stump(X, [a - b for a, b in zip(goal, chance)])[1]
        sides = [[(a - b, b * (1 - b)) for row, a, b in zip(X.tolist(), goal, chance) if (row[column] <= limit) == yes] for yes in (True, False)]
        stumps.append((column, limit, *(sum(a for a, _ in side) / sum(b for _, b in side) for side in sides)))
        now = [a + rate * b for a, b in zip(now, _answers(stumps[-1], X))]
    return start, rate, stumps


def _nearest_fit(X, y):
    return X, y


def _nearest_predict(model, X):
    known, goal = model
    return np.array([goal[np.abs(known - row).sum(axis=1).argmin()] for row in X])


def _mean_fit(X, y):
    return y.mean()


def _mean_predict(model, X):
    return np.full(len(X), model)


def _by_hand(kind, X, y, k):
    """The prediction for every row, made one row at a time."""
    result = []
    for number in range(len(y)):
        others = [other for other in range(len(y)) if other % k != number % k]
        if kind == "mean":
            result.append(sum(y[other] for other in others) / len(others))
        else:
            result.append(y[min(others, key=lambda other: sum(abs(X[other] - X[number])))])
    return result


def _test_cross(t):
    for seed, rows, k in ((1, 11, 3), (2, 8, 8), (3, 13, 5), (4, 9, 2)):
        X, y = _data(seed, rows, 2)
        for kind, fit, predict in (("mean", _mean_fit, _mean_predict), ("nearest", _nearest_fit, _nearest_predict)):
            guess = _by_hand(kind, X, y, k)
            groups = [[(guess[number] - y[number]) ** 2 for number in range(first, rows, k)] for first in range(k)]
            t.case(f"cross_error({kind} model, X with {rows} rows, y, {k})", cross_error, (fit, predict, X, y, k), sum(sum(group) / len(group) for group in groups) / k)


def _test_grid(t):
    tries = []

    def run(options, table, expected):
        def score(settings):
            tries.append(tuple(settings.items()))
            return table[tuple(settings.values())]
        tries.clear()
        label = f"grid_search({options}, score)"
        t.case(label, grid_search, (options, score), expected)
        t.ok(label, sorted(map(str, tries)) == sorted(str(tuple(zip(options, values))) for values in table), f"score should be called once for each of the {len(table)} combinations, but the calls were: {[dict(items) for items in tries]}")
    run({"depth": [1, 2], "rate": [0.1, 0.5]}, {(1, 0.1): 5, (1, 0.5): 4, (2, 0.1): 3, (2, 0.5): 6}, ({"depth": 2, "rate": 0.1}, 3))
    run({"depth": [1, 2], "rate": [0.1, 0.5]}, {(1, 0.1): 5, (1, 0.5): 2, (2, 0.1): 2, (2, 0.5): 6}, ({"depth": 1, "rate": 0.5}, 2))
    run({"a": [3]}, {(3,): 0.5}, ({"a": 3}, 0.5))
    run({"a": [1, 2], "b": ["x"], "c": [7, 8, 9]}, {(1, "x", 7): 9, (1, "x", 8): 8, (1, "x", 9): 7, (2, "x", 7): 6, (2, "x", 8): 5, (2, "x", 9): 4}, ({"a": 2, "b": "x", "c": 9}, 4))
    run({"a": [1, 2]}, {(1,): 0, (2,): 0}, ({"a": 1}, 0))


def _test_ridge(t):
    t.case("fit_ridge(np.array([[1.0], [2.0], [3.0]]), np.array([2.0, 4.0, 6.0]), 0)", fit_ridge, (np.array([[1.0], [2.0], [3.0]]), np.array([2.0, 4.0, 6.0]), 0), (np.array([2.0]), 0.0))
    t.case("fit_ridge(np.array([[1.0], [2.0], [3.0]]), np.array([2.0, 4.0, 6.0]), 2)", fit_ridge, (np.array([[1.0], [2.0], [3.0]]), np.array([2.0, 4.0, 6.0]), 2), (np.array([1.0]), 2.0))
    for seed, rows, columns, strength in ((5, 12, 2, 0), (6, 12, 3, 1.5), (7, 20, 4, 40), (8, 3, 5, 0.5)):
        X, y = _data(seed, rows, columns)
        X, y = X + 5, y + 100
        # The same problem as plain least squares: one more row per weight that pulls it to 0.
        wide = np.vstack([np.column_stack([X, np.ones(rows)]), np.column_stack([np.eye(columns) * strength ** 0.5, np.zeros(columns)])])
        solution = np.linalg.lstsq(wide, np.concatenate([y, np.zeros(columns)]), rcond=None)[0]
        t.case(f"fit_ridge(X with {rows} rows and {columns} columns, y, {strength})", fit_ridge, (X, y, strength), (solution[:-1], float(solution[-1])))


def _test_stop(t):
    for errors, patience, expected, needed in (([9, 7, 8, 7.5, 3], 2, 2, 4), ([9, 7, 8, 7.5, 3], 3, 5, 5), ([5, 4, 3, 2], 1, 4, 4), ([5, 6, 1], 1, 1, 2), ([3], 5, 1, 1), ([4, 4, 4, 4, 1], 3, 1, 4), ([5, 6, 4, 6, 3, 7, 7, 1], 2, 5, 7), ([0, 1, 2, 3, 4], 3, 1, 4)):
        t.case(f"stop_round({errors}, {patience})", stop_round, (errors, patience), expected)
        taken = []

        def training():
            for error in errors:
                taken.append(error)
                yield error
        label = f"stop_round(a generator that gives {errors}, {patience})"
        t.ok(label, t.call(label, stop_round, training(), patience) == expected, f"expected {expected}")
        t.ok(label, len(taken) == needed, f"you should train {needed} rounds, but you trained {len(taken)}")


def _test_stump(t):
    t.case("best_stump(np.array([[1], [2], [8]]), np.array([5, 7, 30]))", best_stump, (np.array([[1], [2], [8]]), np.array([5, 7, 30])), (0, 5.0, 6.0, 30.0))
    t.case("best_stump(np.array([[3, 1], [3, 1]]), np.array([5, 7]))", best_stump, (np.array([[3, 1], [3, 1]]), np.array([5, 7])), None)
    t.case("best_stump(np.array([[3, 4], [3, 1], [3, 4]]), np.array([5, 9, 6]))", best_stump, (np.array([[3, 4], [3, 1], [3, 4]]), np.array([5, 9, 6])), (1, 2.5, 9.0, 5.5))
    for seed, rows, columns in ((1, 6, 1), (2, 12, 2), (3, 20, 3), (4, 25, 4), (9, 15, 3)):
        X, y = _data(seed, rows, columns)
        t.case(f"best_stump(X with {rows} rows and {columns} columns, y)", best_stump, (X, y), _stump(X, y.tolist())[1])


def _test_predict(t):
    X = np.array([[1.0, 5.0], [2.0, 1.0], [4.0, 3.0]])
    for model, expected in (((10, 0.5, [(0, 2.0, -4, 4), (1, 3.5, 1, 3)]), [9.5, 8.5, 12.5]), ((7.5, 0.1, []), [7.5, 7.5, 7.5]), ((0, 1, [(1, 3.0, 2, 1)] * 3), [3, 6, 6])):
        t.case(f"boost_predict({model}, np.array({X.tolist()}))", boost_predict, (model, X), np.array(expected, dtype=float))


def _test_boost(t):
    for seed, rows, columns, rounds, rate in ((1, 10, 1, 1, 1.0), (2, 14, 2, 3, 0.5), (3, 20, 3, 6, 0.3), (4, 16, 2, 0, 0.1)):
        X, y = _data(seed, rows, columns)
        t.case(f"boost(X with {rows} rows and {columns} columns, y, {rounds}, {rate})", boost, (X, y, rounds, rate), _boosted(X, y, rounds, rate))


def _test_fold(t):
    for seed, rows, k in ((1, 11, 3), (2, 7, 7), (3, 12, 4)):
        X, y = _data(seed, rows, 2)
        for names in (("mean", "nearest"), ("nearest",)):
            models = [{"mean": (_mean_fit, _mean_predict), "nearest": (_nearest_fit, _nearest_predict)}[name] for name in names]
            t.case(f"out_of_fold([{', '.join(names)}], X with {rows} rows, y, {k})", out_of_fold, (models, X, y, k), np.array([_by_hand(name, X, y, k) for name in names]).T)


def _test_yes_no(t):
    for seed, rows, columns, rounds, rate in ((1, 14, 1, 1, 1.0), (2, 18, 2, 3, 0.5), (3, 24, 3, 5, 0.2), (4, 12, 2, 0, 0.1)):
        X, y = _data(seed, rows, columns)
        y = (y > np.sort(y)[rows // 3]).astype(int)
        t.case(f"boost_yes_no(X with {rows} rows and {columns} columns, y, {rounds}, {rate})", boost_yes_no, (X, y, rounds, rate), _boosted_yes_no(X, y, rounds, rate))


if __name__ == "__main__":
    if "--compare" in sys.argv:
        compare_models()
        raise SystemExit
    _check_all("Topic 59", [
        (make_folds, _cases(make_folds, "make_folds", [((7, 3), [[0, 3, 6], [1, 4], [2, 5]]), ((4, 4), [[0], [1], [2], [3]]), ((5, 1), [[0, 1, 2, 3, 4]]), ((10, 4), [[0, 4, 8], [1, 5, 9], [2, 6], [3, 7]])]), (), ()),
        (cross_error, _test_cross, ("make_folds",), ()),
        (grid_search, _test_grid, (), ()),
        (fit_ridge, _test_ridge, (), ()),
        (stop_round, _test_stop, (), ()),
        (best_stump, _test_stump, (), ()),
        (boost_predict, _test_predict, (), ()),
        (boost, _test_boost, ("best_stump",), ()),
        (out_of_fold, _test_fold, ("make_folds",), ()),
        (boost_yes_no, _test_yes_no, ("best_stump",), ()),
    ])
