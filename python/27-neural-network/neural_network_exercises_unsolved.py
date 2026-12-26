"""
Topic 27 - Neural Network Exercises (UNSOLVED)
Topik 27 - Latihan Neural Network (BELUM DIKERJAKAN)
====================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python neural_network_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python neural_network_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

The network / Network-nya:
    EN: One hidden layer with ReLU, one output with the sigmoid. `network` is always a dict with
        "W1" (inputs, hidden), "b1" (hidden,), "W2" (hidden, 1) and "b2" (1,).
    ID: Satu hidden layer dengan ReLU, satu output dengan sigmoid. `network` selalu berupa dict
        berisi "W1", "b1", "W2", dan "b2" dengan bentuk seperti di atas.

Rules / Aturan:
    - Only use NumPy and Topic 01-27 material. / Hanya pakai NumPy dan materi Topik 01-27.
    - Do the exercises in order: later ones use earlier ones.
      Kerjakan berurutan: soal belakang memakai soal depan.
    - Never change the data or the network you receive, don't rename anything, don't edit the
      checker. / Jangan ubah data atau network yang kamu terima, jangan ganti nama apa pun, jangan
      ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as neural_network_exercises_solved.py.
Simpan jawabanmu sebagai neural_network_exercises_solved.py.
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

def relu(z):
    """
    Exercise 1 / Soal 1: ReLU.
    EN: Return an array: negative numbers become 0, the others stay the same.
    ID: Kembalikan array: angka negatif menjadi 0, yang lain tetap.
    Example / Contoh:
        relu(np.array([-2.0, 0.0, 3.0]))   -> array([0., 0., 3.])
    """
    pass


def sigmoid(z):
    """
    Exercise 2 / Soal 2: Sigmoid.
    EN: Return 1 / (1 + e^-z) for every item of the array.
    ID: Kembalikan 1 / (1 + e^-z) untuk setiap item array.
    Example / Contoh:
        sigmoid(np.array([0.0, 2.0])).round(2)   -> array([0.5 , 0.88])
    """
    pass


def start_network(inputs, hidden, seed):
    """
    Exercise 3 / Soal 3: Random weights.
    EN: Make rng = np.random.default_rng(seed). Return the network dict: first W1 with rng.normal
        (size=...), then W2 with rng.normal (size=...); b1 and b2 are zeros. Keys in the order "W1",
        "b1", "W2", "b2".
    ID: Buat rng = np.random.default_rng(seed). Kembalikan dict network: pertama W1 dengan rng.normal
        (size=...), lalu W2 dengan rng.normal (size=...); b1 dan b2 berisi nol. Urutan key: "W1",
        "b1", "W2", "b2".
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def forward(X, network):
    """
    Exercise 4 / Soal 4: From input to prediction.
    EN: Return a tuple (A1, p): A1 = the output of the hidden layer after ReLU, shape (rows, hidden);
        p = the chance of class 1 for every row, shape (rows,).
    ID: Kembalikan tuple (A1, p): A1 = output hidden layer setelah ReLU, bentuk (baris, hidden);
        p = peluang kelas 1 untuk setiap baris, bentuk (baris,).
    """
    pass


def cross_entropy(y, p):
    """
    Exercise 5 / Soal 5: The loss.
    EN: Return the cross-entropy of section 6 as a float. First keep p between 0.000001 and 0.999999
        with np.clip(p, lowest, highest), so log(0) can't happen.
    ID: Kembalikan cross-entropy dari bagian 6 sebagai float. Jaga dulu p di antara 0.000001 dan
        0.999999 dengan np.clip(p, terendah, tertinggi), supaya log(0) tidak terjadi.
    Example / Contoh:
        cross_entropy(np.array([1, 0]), np.array([0.8, 0.4]))   -> 0.367
    """
    pass


def backward(X, y, network):
    """
    Exercise 6 / Soal 6: Backpropagation.
    EN: Return a dict with the slopes of the loss for "W1", "b1", "W2" and "b2" (in this order, each
        with the same shape as in the network). Follow the five steps of section 7.
    ID: Kembalikan dict berisi kemiringan loss untuk "W1", "b1", "W2", dan "b2" (urut seperti itu,
        masing-masing berbentuk sama seperti di network). Ikuti lima langkah di bagian 7.
    """
    pass


def train(X, y, network, rate, epochs):
    """
    Exercise 7 / Soal 7: The training loop.
    EN: Repeat `epochs` times: calculate the slopes, make a NEW network (old - rate * slope), and save
        the loss AFTER the step. Return a tuple (network, losses).
    ID: Ulangi sebanyak `epochs`: hitung kemiringan, buat network BARU (lama - rate * kemiringan), dan
        simpan loss SETELAH langkah itu. Kembalikan tuple (network, losses).
    """
    pass


def accuracy(X, y, network):
    """
    Exercise 8 / Soal 8: How often is it right?
    EN: Class 1 when p >= 0.5. Return the share of correct answers, rounded to 2 decimals.
    ID: Kelas 1 kalau p >= 0.5. Kembalikan proporsi jawaban benar, dibulatkan 2 desimal.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def measured_slopes(X, y, network, name, h=0.00001):
    """
    Exercise 9 / Soal 9 (Challenge): Check backpropagation.
    EN: Measure the slope of the loss for EVERY number in network[name], as in section 8: this number
        + h, this number - h, the difference of the losses divided by 2 * h. Return an array with the
        same shape as network[name].
        Tip: for position in np.ndindex(shape) gives (0, 0), (0, 1), ...; use it as an index.
    ID: Ukur kemiringan loss untuk SETIAP angka di network[name], seperti di bagian 8: angka ini + h,
        angka ini - h, selisih loss-nya dibagi 2 * h. Kembalikan array yang bentuknya sama dengan
        network[name].
        Tips: for position in np.ndindex(shape) memberi (0, 0), (0, 1), ...; pakai sebagai index.
    """
    pass


def best_hidden(train_data, check_data, sizes, rate, epochs, seed):
    """
    Exercise 10 / Soal 10 (Challenge): How many neurons?
    EN: train_data and check_data are tuples (X, y). For every size in the list `sizes`: start a
        network with that many hidden neurons (and `seed`), train it on train_data, and measure the
        accuracy on check_data. Return a tuple (best size, its accuracy). On a tie the SMALLEST
        network wins: simpler is better.
    ID: train_data dan check_data adalah tuple (X, y). Untuk setiap ukuran di list `sizes`: mulai
        network dengan hidden neuron sebanyak itu (dan `seed`), latih dengan train_data, lalu ukur
        akurasinya pada check_data. Kembalikan tuple (ukuran terbaik, akurasinya). Kalau seri, network
        TERKECIL yang menang: lebih sederhana lebih baik.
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


# EN: The checker has its own small network code with loops, so it doesn't show you the answer.
# ID: Checker punya kode network kecil sendiri yang memakai loop, jadi tidak membocorkan jawabannya.
def _points(n, seed):
    """Points inside (1) and outside (0) a ring: impossible for one straight line."""
    rng = np.random.default_rng(seed)
    X = rng.uniform(-2, 2, size=(n, 2))
    return X, np.array([1 if a * a + b * b < 1.8 else 0 for a, b in X])


def _network(inputs, hidden, seed):
    rng = np.random.default_rng(seed)
    first = rng.normal(size=(inputs, hidden))
    return {"W1": first, "b1": rng.normal(size=hidden), "W2": rng.normal(size=(hidden, 1)), "b2": rng.normal(size=1)}


def _slow_forward(X, net):
    hidden, chances = [], []
    for row in X:
        layer = [max(0.0, sum(row[i] * net["W1"][i, j] for i in range(len(row))) + net["b1"][j]) for j in range(len(net["b1"]))]
        z = sum(value * net["W2"][j, 0] for j, value in enumerate(layer)) + net["b2"][0]
        hidden.append(layer)
        chances.append(1 / (1 + math.exp(-z)))
    return np.array(hidden), np.array(chances)


def _slow_loss(y, p):
    p = [min(max(float(value), 0.000001), 0.999999) for value in p]
    return -sum(math.log(value) if real == 1 else math.log(1 - value) for real, value in zip(y, p)) / len(p)


def _slow_slopes(X, y, net, names=("W1", "b1", "W2", "b2"), h=1e-5):
    slopes = {}
    for name in names:
        slopes[name] = np.zeros(net[name].shape)
        for place in np.ndindex(net[name].shape):
            pair = []
            for change in (h, -h):
                other = {key: part.copy() for key, part in net.items()}
                other[name][place] += change
                pair.append(_slow_loss(y, _slow_forward(X, other)[1]))
            slopes[name][place] = (pair[0] - pair[1]) / (2 * h)
    return slopes


def _test_start(t):
    for inputs, hidden, seed in ((2, 3, 1), (4, 1, 9)):
        rng = np.random.default_rng(seed)
        first, second = rng.normal(size=(inputs, hidden)), rng.normal(size=(hidden, 1))
        t.case(f"start_network({inputs}, {hidden}, {seed})", start_network, (inputs, hidden, seed),
               {"W1": first, "b1": np.array([0.0] * hidden), "W2": second, "b2": np.array([0.0])})


def _test_forward(t):
    for n, hidden, seed in ((4, 3, 1), (7, 5, 2)):
        X, y = _points(n, seed)
        net = _network(2, hidden, seed)
        t.case(f"forward({n} rows, network with {hidden} hidden neurons)", forward, (X, net), _slow_forward(X, net))


def _test_backward(t):
    for n, hidden, seed in ((6, 3, 1), (9, 4, 5)):
        X, y = _points(n, seed)
        net = _network(2, hidden, seed)
        t.case(f"backward({n} rows, y, network with {hidden} hidden neurons)", backward, (X, y, net), _slow_slopes(X, y, net), 1e-5)


def _test_training(t):
    X, y = _points(12, 3)
    net = _network(2, 3, 3)
    expected, losses = net, []
    for epoch in range(3):
        slopes = _slow_slopes(X, y, expected)
        expected = {name: expected[name] - 0.4 * slopes[name] for name in expected}
        losses.append(_slow_loss(y, _slow_forward(X, expected)[1]))
    t.case("train(12 rows, y, network, 0.4, 3)", train, (X, y, net, 0.4, 3), (expected, losses), 1e-4)
    X, y = _points(150, 8)
    label = "train(150 rows, y, network with 12 hidden neurons, 0.5, 1500)"
    result = t.call(label, train, X, y, _network(2, 12, 8), 0.5, 1500)
    if t.problem is None:
        t.ok(label, len(result[1]) == 1500 and result[1][-1] < 0.2, f"the loss should fall below 0.2, it ends at {result[1][-1]:.3f}")


def _test_accuracy(t):
    for n, seed in ((40, 1), (60, 6), (25, 11)):
        X, y = _points(n, seed)
        net = _network(2, 4, seed)
        right = [(chance >= 0.5) == (real == 1) for real, chance in zip(y, _slow_forward(X, net)[1])]
        t.case(f"accuracy({n} rows, y, network)", accuracy, (X, y, net), sum(right) / n, 0.0051)
    empty = {name: weights * 0 for name, weights in net.items()}
    t.case("accuracy(25 rows, y, a network with only zeros)", accuracy, (X, y, empty), sum(y.tolist()) / n, 0.0051)


def _test_measured(t):
    X, y = _points(8, 4)
    net = _network(2, 3, 4)
    for name in ("W1", "b2", "W2"):
        t.case(f"measured_slopes(8 rows, y, network, {name!r})", measured_slopes, (X, y, net, name), _slow_slopes(X, y, net, (name,))[name], 1e-5)


def _test_best(t):
    check = _points(200, 21)
    for sizes, epochs in (([8, 1], 600), ([6, 3, 2], 50), ([2, 1], 0), ([8, 6, 4, 2], 0)):
        scores = {}
        for size in sorted(sizes):
            net = train(*_points(120, 20), start_network(2, size, 0), 0.5, epochs)[0]
            scores[size] = accuracy(*check, net)
        winner = max(sorted(sizes), key=lambda size: scores[size])
        t.case(f"best_hidden(train, check, {sizes}, 0.5, {epochs}, 0)", best_hidden, (_points(120, 20), check, sizes, 0.5, epochs, 0),
               (winner, scores[winner]))


if __name__ == "__main__":
    _check_all("Topic 27 - Neural Network Exercises", [
        (relu, _cases(relu, "relu", [((np.array([-2.0, 0.0, 3.0]),), np.array([0.0, 0, 3])),
                                     ((np.array([[1.5, -0.1], [-7, 2]]),), np.array([[1.5, 0], [0, 2]]))]), (), ("for", "while")),
        (sigmoid, _cases(sigmoid, "sigmoid", [((np.array([0.0, 2.0]),), np.array([0.5, 0.8807970779778823])),
                                              ((np.array([[-2.0], [30.0]]),), np.array([[0.11920292202211755], [1.0]]))]), (), ("for", "while")),
        (start_network, _test_start, (), ()),
        (forward, _test_forward, ("relu", "sigmoid"), ("for", "while")),
        (cross_entropy, _cases(cross_entropy, "cross_entropy", [
            ((np.array([1, 0]), np.array([0.8, 0.4])), 0.3669845875401002),
            ((np.array([1, 1, 0]), np.array([0.5, 0.5, 0.5])), 0.6931471805599453),
            ((np.array([1, 0]), np.array([0.0, 0.0])), 6.907755778982387)]), (), ("for", "while")),
        (backward, _test_backward, ("forward",), ("for", "while")),
        (train, _test_training, ("backward",), ()),
        (accuracy, _test_accuracy, (), ("for", "while")),
        (measured_slopes, _test_measured, (), ("backward",)),
        (best_hidden, _test_best, ("train", "accuracy"), ()),
    ])
