"""
Checkpoint 4 - Web, Images, Math & Language (UNSOLVED)
Checkpoint 4 - Web, Gambar, Matematika & Bahasa (BELUM DIKERJAKAN)
============================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 29-32 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_4_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 29-32. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_4_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_4_solved.py. / Simpan jawabanmu sebagai checkpoint_4_solved.py.
"""

import json
import numpy as np
import pandas as pd
from urllib.parse import parse_qs, urlsplit


def find_prices(orders, totals):
    """
    Task 1 / Soal 1
    EN: The receipts of a canteen show only the total. orders is a 2D array: one row per receipt, one
        column per dish, and the number is how many were bought. totals is a 1D array with the total per
        receipt. There are as many receipts as dishes. Return a list with the price of every dish, rounded
        to whole numbers (int). If the receipts don't give one clear answer, return None.
    ID: Struk sebuah kantin hanya menampilkan totalnya. orders adalah array 2D: satu baris per struk, satu
        kolom per menu, dan angkanya adalah jumlah yang dibeli. totals adalah array 1D berisi total per
        struk. Jumlah struk sama dengan jumlah menu. Kembalikan list berisi harga setiap menu, dibulatkan
        ke bilangan bulat (int). Kalau struknya tidak memberi satu jawaban yang jelas, kembalikan None.
    Example / Contoh:
        find_prices(np.array([[2, 1], [1, 1]]), np.array([34000, 19000]))   -> [15000, 4000]
    """
    pass


def canteen_api(method, url, menu):
    """
    Task 2 / Soal 2
    EN: menu is a dict: dish -> price. Return a response: the tuple (status, "application/json", JSON text).
            GET /menu               200, the menu
            GET /menu?max=10000     200, only the dishes that cost at most 10000
            GET /menu?max=cheap     400, {"errors": ["max must be a whole number."]}
            any other path          404, {"errors": ["Not found."]}
            /menu, not GET          405, {"errors": ["Method not allowed."]}
    ID: menu adalah dict: menu -> harga. Kembalikan sebuah response: tuple (status, "application/json",
        teks JSON), seperti daftar di atas. ?max=10000 hanya menampilkan menu yang harganya maksimal 10000.
        Kalau max bukan bilangan bulat: 400. Path lain: 404. Path /menu dengan method selain GET: 405.
    """
    pass


def find_piece(image, piece):
    """
    Task 3 / Soal 3
    EN: Somewhere in the 2D array image is a window that looks almost like the smaller 2D array piece.
        Compare the piece with every possible window: the difference is the sum of the squared differences
        of the pixels. Return a tuple (row, column) with the top left corner of the best window (on a tie
        the first one, row by row from the top).
    ID: Di suatu tempat dalam array 2D image ada jendela yang hampir sama dengan array 2D piece yang lebih
        kecil. Bandingkan piece dengan setiap jendela yang mungkin: selisihnya adalah jumlah kuadrat selisih
        pikselnya. Kembalikan tuple (baris, kolom) berisi pojok kiri atas jendela terbaik (kalau seri, yang
        pertama, baris demi baris dari atas).
    """
    pass


def fit_curve(x, y, rate, steps):
    """
    Task 4 / Soal 4
    EN: x and y are 1D arrays. The model is y = sin(w * x) + b and the loss is the mean squared error. Start
        with w = 1.0 and b = 0.0, find the slopes of the loss for w and b with the chain rule, and do `steps`
        steps of gradient descent (both at the same time). Return a tuple (w, b).
        Tip: the slope of sin(z) is cos(z).
    ID: x dan y adalah array 1D. Modelnya y = sin(w * x) + b dan loss-nya mean squared error. Mulai dengan
        w = 1.0 dan b = 0.0, cari kemiringan loss untuk w dan b dengan aturan rantai, lalu lakukan gradient
        descent sebanyak `steps` langkah (keduanya bersamaan). Kembalikan tuple (w, b).
        Tips: kemiringan sin(z) adalah cos(z).
    """
    pass


def best_sentence(texts, candidates):
    """
    Task 5 / Soal 5
    EN: A keyboard hears one sentence, but isn't sure which one. Learn from texts how often a word follows
        another word. The chance of a pair (first, second) = how often second follows first / how often
        first is followed by any word. A pair that never occurs gets the chance 0.001. The score of a
        sentence is the product of the chances of its pairs. Return the candidate with the highest score
        (on a tie the first one). Use text.lower().split().
    ID: Sebuah keyboard mendengar satu kalimat, tapi tidak yakin yang mana. Pelajari dari texts seberapa
        sering sebuah kata mengikuti kata lain. Peluang sebuah pasangan (first, second) = berapa kali second
        mengikuti first / berapa kali first diikuti kata apa pun. Pasangan yang tidak pernah muncul mendapat
        peluang 0.001. Skor sebuah kalimat adalah hasil kali peluang semua pasangannya. Kembalikan kandidat
        dengan skor tertinggi (kalau seri, yang pertama). Pakai text.lower().split().
    """
    pass


def looks_at(words, X, Wq, Wk):
    """
    Task 6 / Soal 6
    EN: X has one vector per word. Calculate the self-attention weights with Q = X @ Wq and K = X @ Wk (no
        mask, don't forget the root). Return a dict: word -> the tuple (other word, weight) with the word it
        looks at the most, not counting itself. Round the weight to 3 decimals. All words are different.
    ID: X berisi satu vektor per kata. Hitung bobot self-attention dengan Q = X @ Wq dan K = X @ Wk (tanpa
        mask, jangan lupa akarnya). Kembalikan dict: kata -> tuple (kata lain, bobot) berisi kata yang paling
        ia perhatikan, tidak termasuk dirinya sendiri. Bulatkan bobotnya 3 desimal. Semua kata berbeda.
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


# EN: The checker has its own slow code, so it doesn't show you the answer.
# ID: Checker punya kode sendiri yang lambat, jadi tidak membocorkan jawabannya.
def _test_api(t):
    menu = {"soto": 15000, "teh": 4000, "bakso": 10000}
    kind = "application/json"
    for method, url, status, expected in (
            ("GET", "/menu", 200, menu), ("GET", "/menu?max=10000", 200, {"teh": 4000, "bakso": 10000}), ("GET", "/menu?max=100", 200, {}),
            ("GET", "/menu?max=cheap", 400, {"errors": ["max must be a whole number."]}), ("GET", "/menu?page=2", 200, menu),
            ("GET", "/", 404, {"errors": ["Not found."]}), ("POST", "/orders", 404, {"errors": ["Not found."]}),
            ("POST", "/menu", 405, {"errors": ["Method not allowed."]}), ("DELETE", "/menu?max=cheap", 405, {"errors": ["Method not allowed."]})):
        label = f"canteen_api({method!r}, {url!r}, menu)"
        got = t.call(label, canteen_api, method, url, dict(menu))
        shape = isinstance(got, tuple) and len(got) == 3 and isinstance(got[2], str)
        t.ok(label, shape, f"expected a tuple (status, kind, JSON text), got {got!r}")
        if shape:
            t.ok(label, got[:2] == (status, kind), f"expected {(status, kind)}, got {got[:2]}")
            try:
                data = json.loads(got[2])
            except ValueError:
                data = "this is not JSON"
            t.ok(label, data == expected, f"expected the data {expected}, got {data}")


def _test_piece(t):
    for rows, columns, height, width, place, seed in ((6, 7, 2, 3, (3, 1), 1), (9, 8, 4, 2, (5, 6), 2), (5, 5, 5, 5, (0, 0), 3), (7, 6, 1, 2, (0, 4), 4)):
        rng = np.random.default_rng(seed)
        image = rng.integers(0, 200, size=(rows, columns)).astype(float)
        piece = image[place[0]:place[0] + height, place[1]:place[1] + width] + rng.integers(-3, 4, size=(height, width))
        t.case(f"find_piece(image {rows} x {columns}, piece {height} x {width})", find_piece, (image, piece), place)
    bright = np.array([[90.0, 90, 90], [90, 90, 90], [10, 20, 90]])
    t.case(f"find_piece({bright.tolist()}, [[12.0, 18.0]])", find_piece, (bright, np.array([[12.0, 18]])), (2, 0))
    t.case("find_piece(an image with only zeros, [[0.0]])", find_piece, (np.zeros((3, 3)), np.zeros((1, 1))), (0, 0))


def _test_curve(t):
    x = np.linspace(-2, 2, 21)
    for real_w, real_b, rate, steps in ((1.3, 0.5, 0.1, 0), (1.3, 0.5, 0.1, 1), (1.3, 0.5, 0.2, 7), (0.7, -1.0, 0.1, 300)):
        y = np.sin(real_w * x) + real_b
        w, b = 1.0, 0.0
        for step in range(steps):
            def loss(w, b):
                return sum((math.sin(w * p) + b - q) ** 2 for p, q in zip(x.tolist(), y.tolist())) / len(x)
            slope_w = (loss(w + 1e-5, b) - loss(w - 1e-5, b)) / 2e-5
            slope_b = (loss(w, b + 1e-5) - loss(w, b - 1e-5)) / 2e-5
            w, b = w - rate * slope_w, b - rate * slope_b
        t.case(f"fit_curve(x, y, {rate}, {steps})", fit_curve, (x, y, rate, steps), (w, b), 1e-6)


def _test_looks(t):
    for text, d, seed in (("kucing itu tidur", 2, 1), ("aku makan soto di kantin", 3, 2)):
        words = text.split()
        rng = np.random.default_rng(seed)
        X, Wq, Wk = rng.normal(size=(len(words), 4)), rng.normal(size=(4, d)), rng.normal(size=(4, d))
        questions, keys, expected = (X @ Wq).tolist(), (X @ Wk).tolist(), {}
        for i, word in enumerate(words):
            powers = [math.exp(sum(a * b for a, b in zip(questions[i], key)) / math.sqrt(d)) for key in keys]
            other = sorted((power, j) for j, power in enumerate(powers) if j != i)[-1]
            expected[word] = (words[other[1]], round(other[0] / sum(powers), 3))
        t.case(f"looks_at({words}, X, Wq, Wk)", looks_at, (words, X, Wq, Wk), expected)


if __name__ == "__main__":
    _texts = ["Saya mau Makan soto", "saya mau minum teh", "dia mau makan bakso", "saya makan soto ayam", "kami mau makan soto"]
    _check_all("Checkpoint 4", [
        (find_prices, _cases(find_prices, "find_prices", [
            ((np.array([[2, 1], [1, 1]]), np.array([34000, 19000])), [15000, 4000]),
            ((np.array([[0, 2, 1], [1, 0, 3], [2, 1, 0]]), np.array([24000, 27000, 40000])), [15000, 10000, 4000]),
            ((np.array([[1, 2], [3, 1]]), np.array([20000, 35000])), [10000, 5000]), ((np.array([[3]]), np.array([10000])), [3333]),
            ((np.array([[1, 2], [2, 4]]), np.array([20000, 40000])), None),
            ((np.array([[1, 1, 0], [0, 1, 1], [1, 2, 1]]), np.array([5000, 6000, 11000])), None)]), (), ()),
        (canteen_api, _test_api, (), ()),
        (find_piece, _test_piece, (), ()),
        (fit_curve, _test_curve, (), ()),
        (best_sentence, _cases(best_sentence, "best_sentence", [
            ((_texts, ["saya mau makan toko", "saya mau makan soto", "saya mau makan sofa"]), "saya mau makan soto"),
            ((_texts, ["Dia Mau Minum Teh", "dia tahu minum teh"]), "Dia Mau Minum Teh"),
            ((_texts, ["mau makan bakso", "mau minum teh", "mau makan soto"]), "mau makan soto"),
            ((_texts, ["kucing tidur", "anjing lari"]), "kucing tidur"),
            ((_texts, ["mau makan bakso", "mau minum teh"]), "mau minum teh")]), (), ()),
        (looks_at, _test_looks, (), ()),
    ])
