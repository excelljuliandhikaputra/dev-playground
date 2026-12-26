"""
Topic 30 - How a CNN Sees Exercises (UNSOLVED)
Topik 30 - Latihan Cara CNN Melihat (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python convolution_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When Exercise 8 passes:  python convolution_exercises_solved.py --digits
       This uses YOUR functions on 1797 real digits (needs scikit-learn, takes some seconds).
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python convolution_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau Soal 8 sudah benar:  python convolution_exercises_solved.py --digits
       Perintah ini memakai fungsi BUATANMU pada 1797 angka asli (butuh scikit-learn, beberapa detik).

Rules / Aturan:
    - Only use NumPy and Topic 01-30 material. / Hanya pakai NumPy dan materi Topik 01-30.
    - An image is a 2D array (rows, columns), a kernel is a small square 2D array.
      Gambar adalah array 2D (baris, kolom), kernel adalah array 2D kecil berbentuk persegi.
    - Do the exercises in order: later ones use earlier ones. Loops are allowed.
      Kerjakan berurutan: soal belakang memakai soal depan. Loop boleh dipakai.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as convolution_exercises_solved.py.
Simpan jawabanmu sebagai convolution_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

# Given data / Data yang sudah ada
BAR = np.array([[0, 0, 1, 1, 0, 0]] * 4)
RIGHT_EDGE = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])
KERNELS = np.array([RIGHT_EDGE, -RIGHT_EDGE, RIGHT_EDGE.T, -RIGHT_EDGE.T,
                    [[0, 1, 1], [-1, 0, 1], [-1, -1, 0]], [[1, 1, 0], [1, 0, -1], [0, -1, -1]]])


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def patch_score(image, kernel, row, column):
    """
    Exercise 1 / Soal 1: One window, one score.
    EN: Put the kernel on the image, with its top left corner at (row, column). Multiply and add up.
        Return a float. The kernel can have another size than 3 x 3.
    ID: Letakkan kernel di atas gambar, dengan pojok kiri atasnya di (row, column). Kalikan lalu
        jumlahkan. Kembalikan float. Ukuran kernel bisa selain 3 x 3.
    Examples / Contoh:
        patch_score(BAR, RIGHT_EDGE, 0, 0)   -> -3.0
        patch_score(BAR, RIGHT_EDGE, 1, 3)   -> 3.0
    """
    pass


def output_size(size, kernel, padding, stride):
    """
    Exercise 2 / Soal 2: How big is the result?
    EN: All four are whole numbers (kernel = its width). Return the new size as an int (section 5).
        If the kernel doesn't fit into the image, not even with the padding, return 0.
    ID: Keempatnya bilangan bulat (kernel = lebarnya). Kembalikan ukuran barunya sebagai int
        (bagian 5). Kalau kernel tidak muat di gambar, bahkan dengan padding, kembalikan 0.
    Examples / Contoh:
        output_size(28, 3, 0, 1)   -> 26
        output_size(28, 3, 1, 2)   -> 14
        output_size(2, 3, 0, 1)    -> 0
    """
    pass


def add_border(image, width):
    """
    Exercise 3 / Soal 3: Padding.
    EN: Return a NEW array with a border of zeros around the image, `width` pixels on every side.
        width 0 is allowed. Tip: start with zeros, then put the image inside.
    ID: Kembalikan array BARU dengan pinggiran nol di sekeliling gambar, `width` piksel di setiap
        sisi. width 0 boleh. Tips: mulai dari nol semua, lalu taruh gambarnya di dalam.
    Example / Contoh:
        add_border(np.array([[5, 6]]), 1)
            -> array([[0, 0, 0, 0],
                      [0, 5, 6, 0],
                      [0, 0, 0, 0]])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def convolve(image, kernel):
    """
    Exercise 4 / Soal 4: Slide the kernel over the image.
    EN: Return the feature map: the patch_score() of every position where the kernel fits completely
        (no padding, stride 1). The image doesn't have to be square.
    ID: Kembalikan feature map-nya: patch_score() dari setiap posisi yang muat seluruhnya (tanpa
        padding, stride 1). Gambarnya tidak harus persegi.
    Example / Contoh:
        convolve(BAR, RIGHT_EDGE)
            -> array([[-3., -3.,  3.,  3.],
                      [-3., -3.,  3.,  3.]])
    """
    pass


def max_pool(image, size):
    """
    Exercise 5 / Soal 5: Keep the biggest.
    EN: Cut the image into blocks of size x size, without overlap, and return an array with the
        biggest number of each block. Rows and columns that don't fill a whole block are ignored.
    ID: Potong gambar menjadi blok size x size, tanpa tumpang tindih, lalu kembalikan array berisi
        angka terbesar dari setiap blok. Baris dan kolom sisa yang tidak memenuhi satu blok diabaikan.
    Example / Contoh:
        max_pool(np.array([[0, 3, 0, 0, 9],
                           [0, 1, 0, 2, 9]]), 2)   -> array([[3., 2.]])
    """
    pass


def feature_maps(image, kernels):
    """
    Exercise 6 / Soal 6: One layer of a CNN.
    EN: kernels has the shape (number, size, size). Convolve the image with every kernel, then ReLU.
        Return ONE array with the shape (number, rows, columns).
    ID: kernels berbentuk (jumlah, ukuran, ukuran). Konvolusikan gambar dengan setiap kernel, lalu
        ReLU. Kembalikan SATU array berbentuk (jumlah, baris, kolom).
    Example / Contoh:
        feature_maps(BAR, KERNELS).shape   -> (6, 2, 4)
    """
    pass


def softmax(z):
    """
    Exercise 7 / Soal 7: From numbers to chances.
    EN: z is a 1D array with one number per class. Return the chances (section 8). It must also work
        for big numbers like 1000: subtract the biggest z first. No loops.
    ID: z adalah array 1D dengan satu angka per kelas. Kembalikan peluangnya (bagian 8). Harus bisa
        juga untuk angka besar seperti 1000: kurangi dulu dengan z terbesar. Tanpa loop.
    Example / Contoh:
        softmax(np.array([2.0, 1.0, -1.0])).round(2)   -> array([0.71, 0.26, 0.04])
    """
    pass


def image_table(images, kernels, size):
    """
    Exercise 8 / Soal 8: From images to a table for a model.
    EN: images has the shape (n, rows, columns). For every image: feature_maps(), then max_pool() on
        every map, then flatten everything into one row (first all numbers of map 0, then map 1, ...).
        Return an array with one row per image.
    ID: images berbentuk (n, baris, kolom). Untuk setiap gambar: feature_maps(), lalu max_pool() pada
        setiap map, lalu ratakan semuanya menjadi satu baris (pertama semua angka map 0, lalu map 1,
        ...). Kembalikan array dengan satu baris per gambar.
    Example / Contoh:
        image_table(np.array([BAR, BAR]), KERNELS, 2).shape   -> (2, 12)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def summary(input_shape, layers):
    """
    Exercise 9 / Soal 9 (Challenge): Your own model.summary().
    EN: input_shape is (rows, columns, channels). layers is a list of tuples:
            ("conv", number of kernels, kernel size)     no padding, stride 1
            ("pool", size)                               as in Exercise 5
            ("flatten",)                                 from (rows, columns, channels) to (total,)
            ("dense", number of neurons)                 every input to every neuron, plus a bias
        Return a list with one tuple per layer: (name, shape after this layer, number of weights).
    ID: input_shape adalah (baris, kolom, channel). layers adalah list tuple seperti di atas: "conv"
        tanpa padding dengan stride 1, "pool" seperti Soal 5, "flatten" dari (baris, kolom, channel)
        menjadi (total,), dan "dense" menghubungkan setiap input ke setiap neuron, ditambah bias.
        Kembalikan list berisi satu tuple per layer: (nama, bentuk setelah layer ini, jumlah bobot).
    Example / Contoh:
        summary((28, 28, 1), [("conv", 32, 3), ("pool", 2), ("flatten",), ("dense", 10)])
            -> [('conv', (26, 26, 32), 320), ('pool', (13, 13, 32), 0),
                ('flatten', (5408,), 0), ('dense', (10,), 54090)]
    """
    pass


def learn_kernel(images, targets, size, rate, epochs):
    """
    Exercise 10 / Soal 10 (Challenge): Let the computer find the kernel.
    EN: targets holds the wanted feature map of every image, shape (n, rows, columns). Start with a
        kernel of size x size zeros and repeat `epochs` times:
            error = the feature maps of all images with this kernel (without ReLU) - targets
            slope of weight (i, j) = 2 * mean(error * images[:, i:i + rows, j:j + columns])
            kernel = kernel - rate * slopes
        rows and columns belong to the feature map, not to the image. Return the kernel.
    ID: targets berisi feature map yang diinginkan untuk setiap gambar, berbentuk (n, baris, kolom).
        Mulai dengan kernel nol berukuran size x size, lalu ulangi `epochs` kali ketiga langkah di
        atas: hitung error (tanpa ReLU), kemiringan setiap bobot (i, j), lalu geser kernel-nya.
        rows dan columns adalah ukuran feature map, bukan ukuran gambar. Kembalikan kernel-nya.
    Example / Contoh:
        With enough epochs you get back the secret kernel that made the targets.
        Dengan epoch yang cukup, kamu mendapatkan kembali kernel rahasia yang membuat targets.
    """
    pass


# ---------------------------------------------------------------------------
# GIVEN: your functions on real digits / SUDAH JADI: fungsimu pada angka asli
# ---------------------------------------------------------------------------

def digits_experiment():
    """EN: Raw pixels against your feature maps. / ID: Piksel mentah melawan feature map buatanmu."""
    from sklearn.datasets import load_digits
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split

    digits = load_digits()
    train, test, y_train, y_test = train_test_split(digits.images / 16, digits.target, test_size=0.25,
                                                    random_state=0, stratify=digits.target)
    moved = np.zeros(test.shape)
    moved[:, :, 1:] = test[:, :, :-1]                       # one pixel to the right / satu piksel ke kanan
    print(f"{'input':<14}{'columns':>8}{'test':>8}{'moved':>8}")
    for name, prepare in (("raw pixels", lambda images: images.reshape(len(images), -1)),
                          ("feature maps", lambda images: image_table(images, KERNELS, 2))):
        table = prepare(train)
        model = LogisticRegression(max_iter=2000).fit(table, y_train)
        scores = [model.score(prepare(images), y_test) for images in (test, moved)]
        print(f"{name:<14}{table.shape[1]:>8}{scores[0]:>8.3f}{scores[1]:>8.3f}")
    print("moved = the test images, one pixel to the right / gambar test, digeser satu piksel ke kanan")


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


# EN: The checker has its own code with plain Python loops, so it doesn't show you the answer.
# ID: Checker punya kode sendiri dengan loop Python biasa, jadi tidak membocorkan jawabannya.
def _picture(rows, columns, seed):
    return np.random.default_rng(seed).integers(-4, 10, size=(rows, columns)).astype(float)


def _slow_map(image, kernel):
    image, kernel = np.asarray(image).tolist(), np.asarray(kernel).tolist()
    n = len(kernel)
    return [[float(sum(image[r + i][c + j] * kernel[i][j] for i in range(n) for j in range(n)))
             for c in range(len(image[0]) - n + 1)] for r in range(len(image) - n + 1)]


def _slow_pool(table, size):
    return [[max(table[r * size + i][c * size + j] for i in range(size) for j in range(size))
             for c in range(len(table[0]) // size)] for r in range(len(table) // size)]


def _test_patch(t):
    for rows, size, seed, places in ((5, 3, 1, ((0, 0), (2, 1), (1, 2))), (6, 2, 2, ((4, 3), (0, 4)))):
        image, kernel = _picture(rows, rows, seed), _picture(size, size, seed + 10)
        for r, c in places:
            t.case(f"patch_score(a {rows} x {rows} image, a {size} x {size} kernel, {r}, {c})", patch_score, (image, kernel, r, c), _slow_map(image, kernel)[r][c])


def _test_convolve(t):
    t.case("convolve(BAR, RIGHT_EDGE)", convolve, (BAR, RIGHT_EDGE), np.array([[-3.0, -3, 3, 3], [-3, -3, 3, 3]]))
    for rows, columns, size, seed in ((5, 7, 3, 1), (6, 4, 2, 2), (3, 3, 3, 3), (5, 4, 1, 4)):
        image, kernel = _picture(rows, columns, seed), _picture(size, size, seed + 10)
        t.case(f"convolve(a {rows} x {columns} image, a {size} x {size} kernel)", convolve, (image, kernel), np.array(_slow_map(image, kernel)))


def _test_pool(t):
    t.case("max_pool([[0, 3, 0, 0, 9], [0, 1, 0, 2, 9]], 2)", max_pool, (np.array([[0, 3, 0, 0, 9], [0, 1, 0, 2, 9]]), 2), np.array([[3.0, 2.0]]))
    for rows, columns, size, seed in ((6, 4, 2, 1), (7, 9, 3, 2), (4, 4, 1, 3)):
        image = _picture(rows, columns, seed) - 12
        t.case(f"max_pool(a {rows} x {columns} image with negative numbers, {size})", max_pool, (image, size), np.array(_slow_pool(image.tolist(), size)))


def _slow_layer(image, kernels):
    return [[[max(0.0, value) for value in row] for row in _slow_map(image, kernel)] for kernel in kernels]


def _test_maps(t):
    for rows, columns, number, size, seed in ((5, 6, 4, 3, 1), (4, 4, 1, 2, 2)):
        image = _picture(rows, columns, seed)
        kernels = np.array([_picture(size, size, seed + 20 + i) for i in range(number)])
        t.case(f"feature_maps(a {rows} x {columns} image, {number} kernel(s) of {size} x {size})", feature_maps, (image, kernels), np.array(_slow_layer(image, kernels)))


def _test_table(t):
    for n, rows, columns, number, size, seed in ((3, 8, 6, 2, 2, 1), (2, 7, 7, 3, 3, 5)):
        images = np.array([_picture(rows, columns, seed + i) for i in range(n)])
        kernels = np.array([_picture(3, 3, seed + 20 + i) for i in range(number)])
        expected = [[value for one in _slow_layer(image, kernels) for row in _slow_pool(one, size) for value in row] for image in images]
        t.case(f"image_table({n} images of {rows} x {columns}, {number} kernels, {size})", image_table, (images, kernels, size), np.array(expected))


def _secret(kernel):
    images = np.array([_picture(5, 6, seed) for seed in range(4)]) / 10
    return images, np.array([_slow_map(image, kernel) for image in images])


def _test_learn(t):
    secret = np.array([[1.0, 0, -1], [2, 0, -2], [1, 0.5, -1]])
    images, targets = _secret(secret)
    t.case("learn_kernel(4 images, targets, 3, 0.1, 1)", learn_kernel, (images, targets, 3, 0.1, 1), np.array([[0.04004166666666667, 0.0047916666666666646, -0.010395833333333332],
                     [0.08027083333333335, -0.003958333333333336, -0.05635416666666668],
                     [0.00016666666666666498, 0.008479166666666668, -0.04050000000000001]]))
    t.case("learn_kernel(4 images, targets, 3, 0.1, 2)", learn_kernel, (images, targets, 3, 0.1, 2), np.array([[0.078598078125, 0.00910969097222222, -0.020960089409722223],
                     [0.15718044097222222, -0.0077898819444444465, -0.11072702343750002],
                     [0.001252034722222223, 0.016769953125, -0.0790959826388889]]))
    t.case("learn_kernel(4 images, targets, 3, 0.4, 600)", learn_kernel, (images, targets, 3, 0.4, 600), secret, 1e-3)
    small = np.array([[2.0, -1], [0, 1]])
    images, targets = _secret(small)
    t.case("learn_kernel(4 images, targets, 2, 0.4, 400)", learn_kernel, (images, targets, 2, 0.4, 400), small, 1e-3)


if __name__ == "__main__":
    if "--digits" in sys.argv:
        digits_experiment()
        raise SystemExit
    _check_all("Topic 30 - How a CNN Sees Exercises", [
        (patch_score, _test_patch, (), ("for", "while")),
        (output_size, _cases(output_size, "output_size", [
            ((28, 3, 0, 1), 26), ((28, 3, 1, 2), 14), ((2, 3, 0, 1), 0), ((8, 5, 2, 1), 8), ((7, 3, 0, 2), 3), ((3, 3, 0, 1), 1),
            ((1, 3, 1, 1), 1), ((2, 3, 0, 2), 0), ((1, 5, 1, 1), 0), ((1, 7, 2, 1), 0)]), (), ()),
        (add_border, _cases(add_border, "add_border", [
            ((np.array([[5, 6]]), 1), np.array([[0, 0, 0, 0], [0, 5, 6, 0], [0, 0, 0, 0]])),
            ((np.array([[1, 2], [3, 4], [5, 6]]), 2), np.array([[0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0,
                     0.0, 1.0, 2.0, 0.0, 0.0], [0.0, 0.0, 3.0, 4.0, 0.0, 0.0], [0.0, 0.0, 5.0, 6.0, 0.0,
                     0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]])),
            ((np.array([[7, 8]]), 0), np.array([[7, 8]]))]), (), ()),
        (convolve, _test_convolve, ("patch_score",), ()),
        (max_pool, _test_pool, (), ()),
        (feature_maps, _test_maps, ("convolve",), ()),
        (softmax, _cases(softmax, "softmax", [
            ((np.array([2.0, 1.0, -1.0]),), np.array([0.7053845126982412, 0.25949646034241913, 0.03511902695933973])),
            ((np.array([1000.0, 1000.0]),), np.array([0.5, 0.5])),
            ((np.array([-1000.0, -1001.0, -1000.0]),), np.array([0.4223187982515182, 0.15536240349696362, 0.4223187982515182]))]), (), ("for", "while")),
        (image_table, _test_table, ("feature_maps", "max_pool"), ()),
        (summary, _cases(summary, "summary", [
            (((28, 28, 1), [("conv", 32, 3), ("pool", 2), ("flatten",), ("dense", 10)]),
             [("conv", (26, 26, 32), 320), ("pool", (13, 13, 32), 0), ("flatten", (5408,), 0), ("dense", (10,), 54090)]),
            (((50, 41, 3), [("conv", 8, 5), ("conv", 16, 3), ("pool", 3), ("flatten",), ("dense", 20), ("dense", 2)]),
             [('conv', (46, 37, 8), 608), ('conv', (44, 35, 16), 1168), ('pool', (14, 11, 16), 0),
              ('flatten', (2464,), 0), ('dense', (20,), 49300), ('dense', (2,), 42)]),
            (((4, 5, 1), []), [])]), (), ()),
        (learn_kernel, _test_learn, (), ()),
    ])
