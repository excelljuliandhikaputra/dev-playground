"""
Topic 28 - Final Project: Digit Recognizer (UNSOLVED)
Topik 28 - Proyek Akhir: Pengenal Angka Tulisan Tangan (BELUM DIKERJAKAN)
=========================================================================
EN - What is this?
    A program that reads handwritten digits: real scanned digits, and one that you draw yourself
    in a text file. Read README.md and run images_basics.py first.
ID - Ini apa?
    Program yang membaca angka tulisan tangan: angka asli hasil pindaian, dan angka yang kamu
    gambar sendiri di file teks. Baca README.md dan jalankan images_basics.py dulu.

EN - How to use:
    1. Replace every `pass`, in the order of the build steps in README.md.
    2. Test your functions:   python digit_recognizer_unsolved.py --check
    3. Start the program:     python digit_recognizer_unsolved.py
ID - Cara pakai:
    1. Ganti setiap `pass`, sesuai urutan pengerjaan di README.md.
    2. Uji fungsimu:          python digit_recognizer_unsolved.py --check
    3. Jalankan programnya:   python digit_recognizer_unsolved.py

Rules / Aturan:
    - Only use Topic 01-28 material. / Hanya pakai materi Topik 01-28.
    - X is always a table: one row per image, 64 columns, every pixel between 0 and 1.
      X selalu berupa tabel: satu baris per gambar, 64 kolom, setiap piksel antara 0 dan 1.
    - Reuse your own functions. No hardcoding. Don't edit the checker.
      Pakai ulang fungsimu sendiri. Jangan hardcode. Jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as digit_recognizer_solved.py.
Simpan jawabanmu sebagai digit_recognizer_solved.py.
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
from sklearn.datasets import load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier

HERE = Path(__file__).parent
DRAWING_FILE = HERE / "my_digit.txt"        # change this drawing yourself / ubah sendiri gambar ini

SIZE = 8                                    # every image is 8 x 8 / setiap gambar berukuran 8 x 8
INK = {".": 0.0, "+": 0.5, "#": 1.0}        # characters of a drawing / karakter di sebuah gambar
MINIMUM_SURE = 0.6                          # below this the program says "not sure"


def candidate_models():
    """EN: Given: four untrained models to compare. / ID: Sudah jadi: empat model untuk dibandingkan."""
    return {
        "neighbours": KNeighborsClassifier(n_neighbors=5),
        "logistic": LogisticRegression(max_iter=1000),
        "forest": RandomForestClassifier(n_estimators=100, random_state=0),
        "network": MLPClassifier(hidden_layer_sizes=(32,), max_iter=1000, random_state=0),
    }


# ---------------------------------------------------------------------------
# PART 1 - Data
# ---------------------------------------------------------------------------

def prepare(images):
    """
    Check 1: From images to a table.
    EN: images has the shape (n, 8, 8) with numbers from 0 to 16. Return an array with the shape
        (n, 64) and numbers from 0 to 1.
    ID: images berbentuk (n, 8, 8) dengan angka dari 0 sampai 16. Kembalikan array berbentuk (n, 64)
        dengan angka dari 0 sampai 1.
    """
    pass


def split_three(X, y, seed=42):
    """
    Check 2: Train, check and test.
    EN: Return a dict {"train": (X, y), "check": (X, y), "test": (X, y)} with 60% / 20% / 20% of the
        rows. Call train_test_split twice: first cut off 40%, then cut that part in half. Use
        random_state=seed and stratify both times.
    ID: Kembalikan dict {"train": (X, y), "check": (X, y), "test": (X, y)} berisi 60% / 20% / 20% dari
        barisnya. Panggil train_test_split dua kali: pertama potong 40%, lalu bagi dua potongan itu.
        Pakai random_state=seed dan stratify di kedua panggilan.
    """
    pass


def to_text(row):
    """
    Check 3: Draw a digit in the terminal.
    EN: row is ONE image: 64 numbers from 0 to 1. Return a text of 8 lines with 8 characters each:
        "#" for a pixel of 0.7 or more, "+" for 0.3 or more, otherwise ".". No newline at the end.
    ID: row adalah SATU gambar: 64 angka dari 0 sampai 1. Kembalikan teks 8 baris, masing-masing 8
        karakter: "#" untuk piksel 0.7 ke atas, "+" untuk 0.3 ke atas, selain itu ".". Tanpa baris
        baru di akhir.
    """
    pass


# ---------------------------------------------------------------------------
# PART 2 - Baseline
# ---------------------------------------------------------------------------

def average_images(X, y):
    """
    Check 4: The average 0, the average 1, ...
    EN: Return an array with the shape (10, 64): row d is the average of all images of digit d.
    ID: Kembalikan array berbentuk (10, 64): baris d adalah rata-rata semua gambar angka d.
    """
    pass


def nearest_average(X, averages):
    """
    Check 5: The baseline.
    EN: Return a 1D array with the guess for every row of X: the digit whose average image is nearest
        (Topic 25). No loops.
    ID: Kembalikan array 1D berisi tebakan untuk setiap baris X: angka yang gambar rata-ratanya paling
        dekat (Topik 25). Tanpa loop.
    """
    pass


# ---------------------------------------------------------------------------
# PART 3 - Better training data
# ---------------------------------------------------------------------------

def shift(X, down, right):
    """
    Check 6: Move all images.
    EN: Move every image `down` rows down and `right` columns to the right; -1 means one up or one to
        the left. Both are always -1, 0 or 1. The new empty edge is 0, pixels that leave the image are
        gone. Return a new table with the shape (n, 64).
        Tip: start with zeros of the shape (n, 10, 10), put the images somewhere inside, and cut out
        the right 8 x 8 part.
    ID: Geser setiap gambar `down` baris ke bawah dan `right` kolom ke kanan; -1 artinya satu ke atas
        atau satu ke kiri. Keduanya selalu -1, 0, atau 1. Tepi kosong yang baru bernilai 0, piksel yang
        keluar dari gambar hilang. Kembalikan tabel baru berbentuk (n, 64).
        Tips: mulai dari nol berbentuk (n, 10, 10), taruh gambarnya di dalam, lalu potong bagian 8 x 8
        yang tepat.
    """
    pass


def augment(X, y):
    """
    Check 7: Five times as much training data.
    EN: Return a tuple (X_new, y_new): first the original images, then all images moved up, then down,
        then left, then right (one pixel). y_new has the matching labels. Use shift(); np.vstack puts
        tables below each other, np.tile(y, 5) repeats an array 5 times.
    ID: Kembalikan tuple (X_new, y_new): pertama gambar asli, lalu semua gambar digeser ke atas, lalu ke
        bawah, lalu ke kiri, lalu ke kanan (satu piksel). y_new berisi label yang sesuai. Pakai shift();
        np.vstack menumpuk tabel ke bawah, np.tile(y, 5) mengulang array 5 kali.
    """
    pass


# ---------------------------------------------------------------------------
# PART 4 - Models
# ---------------------------------------------------------------------------

def compare_models(models, train, check):
    """
    Check 8: Which model is the best?
    EN: models is a dict: name -> untrained model; train and check are tuples (X, y). Fit every model on
        train and return a DataFrame with "model", "check" (accuracy on check) and "moved" (accuracy on
        check after shift(X, 0, 1)), both 3 decimals. Sort by "check", highest first; on a tie by
        "moved", highest first.
    ID: models adalah dict: nama -> model yang belum dilatih; train dan check adalah tuple (X, y). Latih
        setiap model dengan train lalu kembalikan DataFrame berisi "model", "check" (akurasi pada check),
        dan "moved" (akurasi pada check setelah shift(X, 0, 1)), keduanya 3 desimal. Urutkan dari "check"
        tertinggi; kalau seri, dari "moved" tertinggi.
    """
    pass


def most_confused(real, guess, n):
    """
    Check 9: Which digits look alike?
    EN: Return the n most frequent mistakes as a list of tuples (real digit, guessed digit, how often),
        most frequent first; on a tie the smallest real digit first, then the smallest guess. Correct
        answers don't count.
    ID: Kembalikan n kesalahan tersering sebagai list tuple (angka asli, angka tebakan, berapa kali),
        yang tersering lebih dulu; kalau seri, angka asli terkecil lebih dulu, lalu tebakan terkecil.
        Jawaban benar tidak dihitung.
    Example / Contoh:
        most_confused(np.array([3, 3, 8, 1]), np.array([8, 8, 3, 1]), 5)   -> [(3, 8, 2), (8, 3, 1)]
    """
    pass


def recognize(model, row, minimum=MINIMUM_SURE):
    """
    Check 10: One image, one answer.
    EN: row is ONE image (64 numbers). Return a tuple (digit, sure): the digit with the highest chance,
        and that chance rounded to 2 decimals. If the chance is below `minimum`, the digit is None: the
        program should say "not sure" instead of guessing. Compare before rounding.
    ID: row adalah SATU gambar (64 angka). Kembalikan tuple (angka, yakin): angka dengan peluang
        tertinggi, dan peluang itu dibulatkan 2 desimal. Kalau peluangnya di bawah `minimum`, angkanya
        None: program harus bilang "tidak yakin" daripada menebak. Bandingkan sebelum dibulatkan.
    """
    pass


# ---------------------------------------------------------------------------
# PART 5 - Your own drawing
# ---------------------------------------------------------------------------

def read_drawing(path):
    """
    Check 11: From a text file to an image.
    EN: The file has 8 lines with 8 characters: the keys of INK. Return an array with 64 numbers. Ignore
        empty lines and spaces at the ends of a line. Raise a ValueError with a clear message if there
        are not exactly 8 lines, if a line doesn't have 8 characters, or if there is a strange character.
    ID: File-nya berisi 8 baris dengan 8 karakter: key dari INK. Kembalikan array berisi 64 angka. Abaikan
        baris kosong dan spasi di ujung baris. Raise ValueError dengan pesan yang jelas kalau barisnya
        tidak tepat 8, kalau sebuah baris tidak berisi 8 karakter, atau kalau ada karakter asing.
    """
    pass


# ---------------------------------------------------------------------------
# PART 6 - Menu
# ---------------------------------------------------------------------------

def main():
    """
    EN: Load the digits (images_basics.py, section 1), prepare and split them. Then a menu that repeats
        until 0:
            1. Compare models     compare_models() with the normal training data and with augment(),
                                  and the accuracy of nearest_average() on the check part
            2. Final test         train ONE model of your choice on augment(train), print its accuracy
                                  on the TEST part and most_confused()
            3. Read a test image  ask a number, print to_text(), the answer of recognize() and the
                                  real digit
            4. Read my drawing    read_drawing(DRAWING_FILE), then to_text() and recognize()
            0. Exit
        Menu 3 and 4 need the model of menu 2. No model yet, a wrong number or a wrong drawing -> a
        friendly message, no crash.
    ID: Muat angkanya (images_basics.py, bagian 1), siapkan, dan bagi. Lalu menu yang berulang sampai 0:
        bandingkan model, tes akhir, baca gambar test, baca gambarku, keluar (detailnya di atas). Menu 3
        dan 4 butuh model dari menu 2. Belum ada model, nomor salah, atau gambar salah -> pesan yang
        ramah, tanpa crash.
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


def _digits(rows=slice(None)):
    data = load_digits()
    return (data.images[rows] / 16).reshape(len(data.images[rows]), 64), data.target[rows]


def _slow_shift(X, down, right):
    result = []
    for row in X.tolist():
        new = [0.0] * 64
        for place, value in enumerate(row):
            r, c = place // 8 + down, place % 8 + right
            if 0 <= r < 8 and 0 <= c < 8:
                new[r * 8 + c] = value
        result.append(new)
    return np.array(result)


def _test_prepare(t):
    images = load_digits().images
    for rows in (slice(0, 5), slice(100, 102)):
        want = np.array([[value / 16 for line in image.tolist() for value in line] for image in images[rows]])
        t.case(f"prepare({len(want)} images)", prepare, (images[rows],), want)


def _test_split(t):
    X, y = _digits()
    for seed, rows in ((42, slice(None)), (7, slice(0, 500))):
        label = f"split_three({len(y[rows])} images, y, {seed})"
        result = t.call(label, split_three, X[rows], y[rows], seed)
        t.ok(label, isinstance(result, dict) and list(result) == ["train", "check", "test"], 'expected a dict with "train", "check", "test"')
        if t.problem is not None:
            return
        t.ok(label, all(isinstance(part, tuple) and len(part) == 2 for part in result.values()), "every value must be a tuple (X, y)")
        if t.problem is not None:
            return
        sizes = [len(part[1]) for part in result.values()]
        wanted = [len(y[rows]) * share for share in (0.6, 0.2, 0.2)]
        t.ok(label, all(abs(a - b) <= 1.5 for a, b in zip(sizes, wanted)), f"expected about 60% / 20% / 20%, got {sizes} images")
        for name, part in result.items():
            counts = np.bincount(part[1], minlength=10) / len(part[1])
            t.ok(label, abs(counts - np.bincount(y[rows], minlength=10) / len(y[rows])).max() < 0.015, f"{name} is not stratified")
        lookup = {row.tobytes(): label_ for row, label_ in zip(X[rows], y[rows])}
        seen = [row.tobytes() for part in result.values() for row in part[0]]
        t.ok(label, len(set(seen)) == len(set(lookup)), "an image is missing, or is in two parts")
        t.ok(label, all(lookup[row.tobytes()] == real for part in result.values() for row, real in zip(*part)), "images and labels got mixed up")
        again = split_three(X[rows], y[rows], seed)
        t.ok(label, all(np.array_equal(again[name][0], result[name][0]) for name in result), "use random_state=seed, so the parts stay the same")


def _test_text(t):
    X, y = _digits(slice(0, 4))
    edge = np.array([0.7, 0.69, 0.3, 0.29, 0.0, 1.0, 0.5, 0.1] * 8)
    for name, row in (("digit 0", X[0]), ("digit 3", X[3]), ("0.7, 0.69, 0.3, 0.29, ...", edge)):
        marks = ["." if value < 0.3 else "+" if value < 0.7 else "#" for value in row.tolist()]
        t.case(f"to_text({name})", to_text, (row,), "\n".join("".join(marks[i:i + 8]) for i in range(0, 64, 8)))


def _test_averages(t):
    X, y = _digits()
    for rows in (slice(None), slice(0, 200)):
        groups = [[row for row, digit in zip(X[rows], y[rows]) if digit == wanted] for wanted in range(10)]
        t.case(f"average_images({len(y[rows])} images, y)", average_images, (X[rows], y[rows]), np.array([sum(group) / len(group) for group in groups]))


def _test_nearest(t):
    X, y = _digits()
    averages = np.array([X[y == digit].mean(axis=0) for digit in range(10)])
    for rows in (slice(0, 40), slice(900, 930)):
        want = [min(range(10), key=lambda digit: float(((row - averages[digit]) ** 2).sum())) for row in X[rows]]
        t.case(f"nearest_average({len(want)} images, averages)", nearest_average, (X[rows], averages), np.array(want))


def _test_shift(t):
    X, y = _digits(slice(10, 13))
    full = np.arange(1, 65).reshape(1, 64) / 64
    for down, right in ((0, 1), (0, -1), (1, 0), (-1, 0), (0, 0), (1, -1)):
        t.case(f"shift(1 image, {down}, {right})", shift, (full, down, right), _slow_shift(full, down, right))
    t.case("shift(3 images, -1, 1)", shift, (X, -1, 1), _slow_shift(X, -1, 1))


def _test_augment(t):
    for rows in (slice(0, 4), slice(20, 22)):
        X, y = _digits(rows)
        moves = [_slow_shift(X, down, right) for down, right in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1))]
        t.case(f"augment({len(y)} images, y)", augment, (X, y), (np.array([row for part in moves for row in part]), np.array(y.tolist() * 5)))


def _test_compare(t):
    X, y = _digits()
    check = (X[600:900], y[600:900])
    for models, n in (({"one": KNeighborsClassifier(n_neighbors=1), "far": KNeighborsClassifier(n_neighbors=60), "forest": RandomForestClassifier(20, random_state=0)}, 600),
                      ({"three": KNeighborsClassifier(n_neighbors=3)}, 200),
                      ({"four": KNeighborsClassifier(n_neighbors=4), "three": KNeighborsClassifier(n_neighbors=3)}, 200)):
        rows = []
        for name, model in models.items():
            fitted = sklearn.base.clone(model).fit(X[:n], y[:n])
            scores = [sum(a == b for a, b in zip(fitted.predict(part), check[1])) / 300 for part in (check[0], _slow_shift(check[0], 0, 1))]
            rows.append([name] + [round(float(score), 3) for score in scores])
        rows.sort(key=lambda row: (-row[1], -row[2]))
        t.case(f"compare_models({list(models)}, train, check)", compare_models, (models, (X[:n], y[:n]), check),
               pd.DataFrame(rows, columns=["model", "check", "moved"]), 0.0011)


def _test_recognize(t):
    X, y = _digits()
    model = KNeighborsClassifier(n_neighbors=10).fit(X[:300], y[:300])
    few = KNeighborsClassifier(n_neighbors=4).fit(X[:300][y[:300] >= 5], y[:300][y[:300] >= 5])
    chances = model.predict_proba(X[300:])
    unsure = 300 + int(chances.max(axis=1).argmin())
    for name, machine, place, minimum in (("model", model, 301, 0.6), ("model", model, unsure, 0.6), ("model", model, unsure, 0.1),
                                          ("model for 5-9", few, 305, 0.2), ("model", model, 340, 0.9)):
        votes = dict(zip(machine.classes_.tolist(), machine.predict_proba(X[place:place + 1])[0].tolist()))
        best = max(votes, key=votes.get)
        t.case(f"recognize({name}, image {place}, {minimum})", recognize, (machine, X[place], minimum),
               (best if votes[best] >= minimum else None, round(votes[best], 2)))


def _test_drawing(t):
    import tempfile
    good = ["........", "..+##+..", "..#..#..", "..#..#..", "..#..#..", "..#..#..", "..+##+..", "........"]
    one = ["...#...."] * 7 + ["..+#+..."]
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "drawing.txt"
        for name, lines in (("a 0", good), ("a 1, with empty lines and spaces", ["", *[line + "  " for line in one], "", ""])):
            path.write_text("\n".join(lines), encoding="utf-8")
            values = [{".": 0.0, "+": 0.5, "#": 1.0}[mark] for line in lines for mark in line.strip()]
            t.case(f"read_drawing({name})", read_drawing, (path,), np.array(values))
        for name, lines in (("7 lines", good[:7]), ("9 lines", good + ["........"]), ("a line with 7 characters", good[:7] + ["......."]),
                            ("a strange character", good[:7] + ["...x...."]), ("an empty file", [])):
            path.write_text("\n".join(lines), encoding="utf-8")
            label = f"read_drawing({name})"
            t.current = label
            try:
                t.fail(label, f"expected a ValueError, got {type(read_drawing(path)).__name__}")
            except ValueError as error:
                t.ok(label, str(error).strip() != "", "give the ValueError a message")


if __name__ == "__main__":
    if "--check" not in sys.argv:
        main()
        raise SystemExit
    _many = (np.array([3, 3, 8, 1, 9, 4, 9]), np.array([8, 8, 3, 1, 4, 9, 4]))
    _check_all("Topic 28 - Digit Recognizer", [
        (prepare, _test_prepare, (), ("for", "while")),
        (split_three, _test_split, ("train_test_split",), ()),
        (to_text, _test_text, (), ()),
        (average_images, _test_averages, (), ()),
        (nearest_average, _test_nearest, (), ("for", "while")),
        (shift, _test_shift, (), ("for", "while")),
        (augment, _test_augment, ("shift",), ()),
        (compare_models, _test_compare, ("shift",), ()),
        (most_confused, _cases(most_confused, "most_confused", [
            ((np.array([3, 3, 8, 1]), np.array([8, 8, 3, 1]), 5), [(3, 8, 2), (8, 3, 1)]), ((*_many, 2), [(3, 8, 2), (9, 4, 2)]),
            ((*_many, 9), [(3, 8, 2), (9, 4, 2), (4, 9, 1), (8, 3, 1)]), ((np.array([1, 2]), np.array([1, 2]), 3), [])]), (), ()),
        (recognize, _test_recognize, ("predict_proba",), ()),
        (read_drawing, _test_drawing, (), ()),
    ])
