"""
Topic 44 - Autograd from Scratch Exercises (UNSOLVED)
Topik 44 - Latihan Autograd dari Nol (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python autograd_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python autograd_exercises_solved.py --learn
       YOUR autograd then trains a small neural network, without one formula for the slopes.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python autograd_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python autograd_exercises_solved.py --learn
       Autograd BUATANMU lalu melatih neural network kecil, tanpa satu pun rumus slope yang kamu tulis sendiri.

Rules / Aturan:
    - Only use plain Python and Topic 01-44 material. / Hanya pakai Python biasa dan materi Topik 01-44.
    - Don't rename anything, don't change the class Value, don't edit the checker.
      Jangan ganti nama apa pun, jangan ubah class Value, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as autograd_exercises_solved.py.
Simpan jawabanmu sebagai autograd_exercises_solved.py.
"""

import random
import sys


class Value:
    """
    EN: A number that remembers where it came from (finished). The operators call YOUR functions from
        Exercises 2 to 4.
            data      the number itself
            grad      how much the end result changes if this number changes (Exercise 7 fills it in)
            parents   a tuple of pairs (parent, slope): the Values it was made from, and the slope for each one
    ID: Angka yang ingat dari mana ia berasal (sudah jadi). Operatornya memanggil fungsi BUATANMU dari Soal 2
        sampai 4.
            data      angkanya sendiri
            grad      seberapa besar hasil akhir berubah kalau angka ini berubah (diisi oleh Soal 7)
            parents   tuple berisi pasangan (parent, slope): Value asalnya, dan slope untuk masing-masing
    """

    def __init__(self, data, parents=()):
        self.data = data
        self.grad = 0.0
        self.parents = tuple(parents)

    def __repr__(self):
        return f"Value({self.data:.4g}, grad={self.grad:.4g})"

    def __add__(self, other):
        return add(self, other if isinstance(other, Value) else Value(other))

    def __mul__(self, other):
        return multiply(self, other if isinstance(other, Value) else Value(other))

    def __pow__(self, n):
        return power(self, n)

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + -other

    def __rsub__(self, other):
        return -self + other

    def __truediv__(self, other):
        return self * other ** -1

    __radd__ = __add__
    __rmul__ = __mul__


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def slope(f, x):
    """
    Exercise 1 / Soal 1: Measure it.
    EN: Return the slope of the function f at x, measured with two points: h = 0.00001 to the right and h to the left
        of x. This is slow, but almost always right. You will use it to check everything else.
    ID: Kembalikan slope fungsi f di x, diukur dengan dua titik: h = 0.00001 di kanan dan h di kiri x. Cara
        ini lambat, tapi hampir selalu benar. Kamu akan memakainya untuk memeriksa yang lain.
    Example / Contoh: slope(lambda x: x ** 2, 3)   -> about 6 / sekitar 6
    """
    pass


def add(a, b):
    """
    Exercise 2 / Soal 2: Plus.
    EN: a and b are Values. Return a new Value with their sum as data. Its parents are a and b, each with its
        slope: if a grows by 1, how much does a + b grow?
    ID: a dan b adalah Value. Kembalikan Value baru dengan jumlahnya sebagai data. Parent-nya a dan b, masing-masing
        dengan slope-nya: kalau a naik 1, berapa kenaikan a + b?
    Shape / Bentuk: Value(..., ((a, ...), (b, ...)))
    """
    pass


def multiply(a, b):
    """
    Exercise 3 / Soal 3: Times.
    EN: The same for a * b. Think first: at 5 * 7, how much does the result grow if the 5 grows by 1?
    ID: Sama, untuk a * b. Pikirkan dulu: pada 5 * 7, berapa kenaikan hasilnya kalau 5 naik 1?
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def power(a, n):
    """
    Exercise 4 / Soal 4: To the power of n.
    EN: a is a Value, n a normal number (not a Value). Return a new Value for a ** n with ONE parent. The
        slope follows from the power rule. With n = -1 this also gives you division.
    ID: a adalah Value, n angka biasa (bukan Value). Kembalikan Value baru untuk a ** n dengan SATU parent. Slope-nya
        mengikuti power rule. Dengan n = -1, kamu sekaligus mendapat pembagian.
    """
    pass


def relu(a):
    """
    Exercise 5 / Soal 5: The bend in the line.
    EN: Return a new Value: a itself if a is positive, else 0. One parent. For a positive number the slope is
        1, for 0 and negative numbers it is 0.
    ID: Kembalikan Value baru: a itu sendiri kalau positif, selain itu 0. Satu parent. Untuk angka positif
        slope-nya 1, untuk 0 dan angka negatif slope-nya 0.
    """
    pass


def in_order(end):
    """
    Exercise 6 / Soal 6: Parents first.
    EN: Return a list with `end` and ALL Values it was made from (parents, their parents, ...). Every Value
        appears exactly once, even if it was used several times, and every Value comes AFTER all of its
        parents. So `end` is last.
    ID: Kembalikan list berisi `end` dan SEMUA Value asalnya (parent, parent dari parent, ...). Setiap Value
        muncul tepat sekali, walaupun dipakai beberapa kali, dan setiap Value ada SETELAH semua parent-nya.
        Jadi `end` paling akhir.
    """
    pass


def backward(end):
    """
    Exercise 7 / Soal 7: The chain rule, for everything at once.
    EN: Fill in .grad of `end` and of all Values it was made from. First set all of them to 0.0, then end.grad
        to 1.0. Then
        go through in_order from back to front: every Value gives each parent  its own grad * the slope  on
        top of what
        that parent already has. Return nothing.
    ID: Isi .grad milik `end` dan semua Value asalnya. Pertama, jadikan semuanya 0.0, lalu end.grad menjadi
        1.0. Setelah itu
        telusuri in_order dari belakang ke depan: setiap Value memberi setiap parent-nya  grad miliknya * slope,
        ditambahkan ke yang sudah dimiliki parent itu. Tidak mengembalikan apa pun.
    Example / Contoh:
        a = Value(3); b = a * a + a; backward(b); a.grad   -> 7.0   (2 * 3 + 1)
    """
    pass


def neuron(weights, bias, inputs, bent):
    """
    Exercise 8 / Soal 8: One neuron.
    EN: weights is a list of Values, bias a Value, inputs a list with just as many numbers or Values. Return the Value
        weight * input + weight * input + ... + bias. If bent is True, put relu around it. Now you can write + and *.
    ID: weights adalah list berisi Value, bias sebuah Value, inputs list berisi angka atau Value dengan jumlah
        yang sama.
        Kembalikan Value  weight * input + weight * input + ... + bias. Kalau bent bernilai True, bungkus dengan relu.
        Sekarang kamu boleh langsung menulis + dan *.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

class Network:
    """
    Exercise 9 / Soal 9 (Challenge): Many neurons.
    EN: Network([2, 4, 1], seed) has 2 inputs, a layer of 4 neurons, and a last layer of 1 neuron.
            layers         a list of layers. A layer is a list of neurons. A neuron is a tuple (weights, bias).
                           rng = random.Random(seed); each weight is Value(rng.uniform(-1, 1)), in the order layer by
                           layer, neuron by neuron. Each bias is Value(0.0).
            __call__(x)    x is a list of numbers. Return the list with the outputs of the last layer. All layers use
                           relu, except the last one.
            parameters()   one flat list with all weights and biases
    ID: Network([2, 4, 1], seed) punya 2 input, satu layer berisi 4 neuron, dan layer terakhir berisi 1 neuron.
            layers         list berisi layer. Layer adalah list berisi neuron. Neuron adalah tuple (weights, bias).
                           rng = random.Random(seed); setiap weight adalah Value(rng.uniform(-1, 1)), berurutan layer
                           demi layer, neuron demi neuron. Setiap bias adalah Value(0.0).
            __call__(x)    x adalah list berisi angka. Kembalikan list berisi output layer terakhir. Semua
                           layer memakai relu, kecuali yang terakhir.
            parameters()   satu list datar berisi semua weight dan bias
    """
    pass


def train(network, X, y, rate, steps):
    """
    Exercise 10 / Soal 10 (Challenge): Learn.
    EN: The network has one output. In every step: calculate the loss (the average of (output - target) ** 2
        over all rows) as one Value, call backward on it, and change the data of every parameter by - rate *
        grad. Return a list with the loss of every step, as normal numbers, measured BEFORE the change of that
        step.
    ID: Network-nya punya satu output. Di setiap langkah: hitung loss (rata-rata (output - target) ** 2 dari
        semua baris) sebagai satu Value, panggil backward dengannya, lalu ubah data setiap parameter sebesar -
        rate * grad. Kembalikan list berisi loss setiap langkah, sebagai angka biasa, diukur SEBELUM perubahan
        di langkah itu.
    """
    pass


# ---------------------------------------------------------------------------
# THE EXPERIMENT (finished) / EKSPERIMEN (sudah jadi)
# EN/ID: python autograd_exercises_solved.py --learn
# ---------------------------------------------------------------------------

def learn_ring():
    """A point belongs to the ring (1) or to the middle (0). A straight line can't separate them."""
    rng = random.Random(1)
    X = [[rng.uniform(-1, 1), rng.uniform(-1, 1)] for _ in range(120)]
    y = [1 if a * a + b * b > 0.45 else 0 for a, b in X]
    for sizes in ([2, 1], [2, 8, 1]):
        network = Network(sizes, 3)
        losses = train(network, X[:80], y[:80], 0.2, 150)
        right = sum((network(row)[0].data > 0.5) == target for row, target in zip(X[80:], y[80:]))
        print(f"{str(sizes):<12}{len(network.parameters()):>3} parameters   loss {losses[0]:.3f} -> {losses[-1]:.3f}   new points right: {right} of 40")
    print("\nWhat the bigger network sees (# = ring) / Yang dilihat network yang lebih besar (# = cincin):")
    for line in range(11):
        print("   " + " ".join("#" if network([column / 10 - 1, 1 - line / 5])[0].data > 0.5 else "." for column in range(21)))
    end = network(X[0])[0]
    print(f"\nOne answer is made of {len(in_order(end))} Values / Satu jawaban tersusun dari {len(in_order(end))} Value")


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


_SECONDS = [5]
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
            words.update((item.attr, "." + item.attr))
        elif isinstance(item, ast.For):
            words.add("for")
        elif isinstance(item, ast.While):
            words.add("while")
    return words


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
            return None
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
        before = copy.deepcopy(args)
        result = func(*args)
        for old, arg in zip(before, args):
            if isinstance(arg, (list, dict, set)) and old != arg:
                self.fail(label, "your function CHANGED the data it received. Build a new list or dict.")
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


def _cases(func, name, inputs, tol=1e-6):
    """inputs: list of (args, expected)."""
    def test(t):
        for args, expected in inputs:
            shown = ", ".join(textwrap.shorten(repr(a), 60) for a in args)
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


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _is_value(t, label, got):
    t.ok(label, isinstance(got, Value), f"expected a Value, got {got!r}")
    return isinstance(got, Value)


def _check_value(t, label, got, data, parents):
    """Check the data and the parents (the order of the parents doesn't matter)."""
    if not _is_value(t, label, got):
        return
    _show(t, label + ": data", float(data), got.data if isinstance(got.data, (int, float)) else got.data)
    t.ok(label, all(isinstance(pair, tuple) and len(pair) == 2 for pair in got.parents), f"parents must hold pairs (parent, slope), got {got.parents}")
    if t.problem:
        return
    t.ok(label, len(got.parents) == len(parents), f"expected {len(parents)} parent(s), got {len(got.parents)}")
    names = {id(parent): name for name, parent, part in parents}
    t.ok(label, all(id(pair[0]) in names for pair in got.parents), "a parent must be the Value itself, not a copy and not a number")
    if t.problem:
        return
    slopes = sorted((names[id(parent)], round(float(part), 6)) for parent, part in got.parents)
    _show(t, label + ": slopes", sorted((name, round(float(part), 6)) for name, parent, part in parents), slopes)


def _test_slope(t):
    for text, f, x, expected in (("x ** 2", lambda x: x ** 2, 3, 6.0), ("x ** 3", lambda x: x ** 3, -2, 12.0), ("5 - 4 * x", lambda x: 5 - 4 * x, 10, -4.0), ("x ** 2 (x = 0)", lambda x: x ** 2, 0, 0.0)):
        t.case(f"slope(lambda x: {text}, {x})", slope, (f, x), expected, 1e-7)


def _test_add(t):
    for x, y in ((2, 5), (-1.5, 0.5)):
        a, b = Value(x), Value(y)
        t.current = f"add(Value({x}), Value({y}))"
        _check_value(t, t.current, add(a, b), x + y, [("a", a, 1), ("b", b, 1)])


def _test_multiply(t):
    for x, y in ((5, 7), (-1.5, 0.5), (0, 3)):
        a, b = Value(x), Value(y)
        t.current = f"multiply(Value({x}), Value({y}))"
        _check_value(t, t.current, multiply(a, b), x * y, [("a", a, y), ("b", b, x)])


def _test_power(t):
    for x, n in ((3, 2), (-2, 3), (4, -1), (9, 0.5), (5, 1)):
        a = Value(x)
        t.current = f"power(Value({x}), {n})"
        _check_value(t, t.current, power(a, n), x ** n, [("a", a, n * x ** (n - 1))])


def _test_relu(t):
    for x in (2.5, -3, 0, 0.001):
        a = Value(x)
        t.current = f"relu(Value({x}))"
        _check_value(t, t.current, relu(a), max(0, x), [("a", a, 1 if x > 0 else 0)])


def _graph(seed, size):
    """A random web of Values, built without your functions."""
    rng = random.Random(seed)
    values = [Value(rng.randint(-3, 3)) for _ in range(3)]
    for _ in range(size):
        chosen = [rng.choice(values[-4:]) for _ in range(rng.choice((1, 2, 2)))]
        values.append(Value(rng.randint(-3, 3), tuple((parent, rng.randint(-2, 2)) for parent in chosen)))
    return values


def _family(end):
    """All Values that end was made from, by id."""
    found, waiting = {}, [end]
    while waiting:
        value = waiting.pop()
        if id(value) not in found:
            found[id(value)] = value
            waiting.extend(parent for parent, _ in value.parents)
    return found


def _test_order(t):
    a = Value(1)
    b = Value(2, ((a, 1),))
    c = Value(3, ((b, 1), (a, 1)))
    webs = [("Value(1) alone", a), ("c, made from b and a (b is made from a)", c), ("e * e", Value(4, ((c, 2), (c, 2))))]
    webs += [(f"a web of Values, number {seed}", _graph(seed, 9)[-1]) for seed in range(4)]
    for label, end in webs:
        label = f"in_order({label})"
        t.current = label
        got, family = in_order(end), _family(end)
        t.ok(label, isinstance(got, list), f"expected a list, got {type(got).__name__}")
        if t.problem:
            return
        t.ok(label, len({id(value) for value in got}) == len(got), "a Value appears more than once")
        t.ok(label, {id(value) for value in got} == set(family), f"expected {len(family)} different Values, got {len({id(value) for value in got})}")
        if t.problem:
            return
        place = {id(value): number for number, value in enumerate(got)}
        t.ok(label, all(place[id(parent)] < place[id(value)] for value in got for parent, _ in value.parents), "a Value comes before one of its parents")


def _all_paths(end, target):
    """The slow truth: the sum over all roads from end to target of the product of the slopes."""
    return (1.0 if end is target else 0.0) + sum(part * _all_paths(parent, target) for parent, part in end.parents)


def _test_backward(t):
    a = Value(3)
    square = Value(9, ((a, 3), (a, 3)))
    end = Value(12, ((square, 1.0), (a, 1.0)))
    webs = [("a * a + a with a = 3", end, [("a", a), ("a * a", square)])]
    for seed in range(5):
        values = _graph(seed, 8)
        webs.append((f"a web of Values, number {seed}", values[-1], [(f"Value number {place}", value) for place, value in enumerate(values)]))
    for label, end, values in webs:
        family = _family(end)
        for attempt in ("", " (called a second time: the old grads must not count)"):
            t.current = f"backward({label}){attempt}"
            backward(end)
            _show(t, t.current + ": end.grad", 1.0, float(end.grad))
            for name, value in values:
                if id(value) in family:
                    _show(t, t.current + f": grad of {name}", _all_paths(end, value), float(value.grad))


def _test_neuron(t):
    for numbers, shift, inputs, bent in (([1, -2], 0.5, [3, 1], True), ([1, -2], 0.5, [1, 3], True), ([1, -2], 0.5, [1, 3], False), ([0.5], 0, [4], False)):
        weights, bias = [Value(number) for number in numbers], Value(shift)
        t.current = f"neuron({numbers}, {shift}, {inputs}, {bent})"
        got = neuron(weights, bias, inputs, bent)
        total = sum(weight * number for weight, number in zip(numbers, inputs)) + shift
        if not _is_value(t, t.current, got):
            return
        _show(t, t.current, float(max(0, total) if bent else total), float(got.data))
        on = 1.0 if total > 0 or not bent else 0.0
        _show(t, t.current + ": slopes for the weights", [on * number for number in inputs], [_all_paths(got, weight) for weight in weights])
        _show(t, t.current + ": slope for the bias", on, _all_paths(got, bias))
    first = Value(2)
    t.current = "neuron([Value(3)], Value(1), [Value(2)], False)"
    _show(t, t.current + ": slope for the input", 3.0, _all_paths(neuron([Value(3)], Value(1), [first], False), first))


def _slow_network(sizes, seed):
    rng = random.Random(seed)
    return [[([rng.uniform(-1, 1) for _ in range(before)], 0.0) for _ in range(size)] for before, size in zip(sizes, sizes[1:])]


def _slow_answer(layers, x):
    for place, layer in enumerate(layers):
        x = [sum(weight * number for weight, number in zip(weights, x)) + bias for weights, bias in layer]
        if place < len(layers) - 1:
            x = [max(0.0, number) for number in x]
    return x


def _test_network(t):
    for sizes, seed in (([2, 3, 1], 1), ([3, 4, 3, 2], 5), ([2, 1], 0)):
        t.current = f"Network({sizes}, {seed})"
        network, layers = Network(sizes, seed), _slow_network(sizes, seed)
        shape = [[(len(weights), isinstance(bias, Value)) for weights, bias in layer] for layer in network.layers]
        _show(t, t.current + ".layers: (number of weights, is bias a Value?)", [[(len(weights), True) for weights, bias in layer] for layer in layers], shape)
        if t.problem:
            return
        _show(t, t.current + ".layers: the weights", [[weights for weights, bias in layer] for layer in layers], [[[weight.data for weight in weights] for weights, bias in layer] for layer in network.layers])
        _show(t, t.current + ".layers: the biases", [[bias for weights, bias in layer] for layer in layers], [[bias.data for weights, bias in layer] for layer in network.layers])
        flat = network.parameters()
        expected = {id(value) for layer in network.layers for weights, bias in layer for value in [*weights, bias]}
        t.ok(t.current + ".parameters()", isinstance(flat, list) and len(flat) == len(expected) and {id(value) for value in flat} == expected, f"expected all {len(expected)} weights and biases, the Values themselves")
        if t.problem:
            return
        rng = random.Random(seed + 9)
        for place in range(len(layers)):
            for number, (weights, bias) in enumerate(layers[place]):
                layers[place][number] = (weights, rng.uniform(-1, 1))
                network.layers[place][number][1].data = layers[place][number][1]
        for _ in range(3):
            x = [round(rng.uniform(-2, 2), 2) for _ in range(sizes[0])]
            t.current = f"Network({sizes}, {seed})({x}), with new biases"
            got = network(x)
            t.ok(t.current, isinstance(got, list) and all(isinstance(value, Value) for value in got), f"expected a list of Values, got {got!r}")
            if t.problem:
                return
            _show(t, t.current, _slow_answer(layers, x), [float(value.data) for value in got])


def _test_train(t):
    X, y = [[0.0, 1.0], [1.0, 0.5], [1.0, -1.0], [-0.5, 0.2]], [1, 0, 2, 1]
    for sizes, seed, rate, steps in (([2, 1], 2, 0.1, 4), ([2, 3, 1], 4, 0.05, 6), ([2, 3, 1], 4, 0.05, 0)):
        layers = _slow_network(sizes, seed)

        def loss_of(all_layers):
            return sum((_slow_answer(all_layers, row)[0] - target) ** 2 for row, target in zip(X, y)) / len(X)

        expected = []
        for _ in range(steps):
            expected.append(loss_of(layers))
            changed = []
            for place, layer in enumerate(layers):
                changed.append([])
                for number, (weights, bias) in enumerate(layer):
                    new = []
                    for spot in range(len(weights) + 1):
                        both = []
                        for move in (1e-6, -1e-6):
                            values = [*weights, bias]
                            values[spot] += move
                            other = [list(old) for old in layers]
                            other[place][number] = (values[:-1], values[-1])
                            both.append(loss_of(other))
                        new.append([*weights, bias][spot] - rate * (both[0] - both[1]) / 2e-6)
                    changed[-1].append((new[:-1], new[-1]))
            layers = changed
        t.current = f"train(Network({sizes}, {seed}), 4 rows, y, {rate}, {steps})"
        network = Network(sizes, seed)
        got = train(network, X, y, rate, steps)
        t.ok(t.current, isinstance(got, list) and not any(isinstance(loss, Value) for loss in got), "expected a list of normal numbers (loss.data)")
        if t.problem:
            return
        problem = _difference(expected, [float(loss) for loss in got], 1e-5)
        t.ok(t.current, problem is None, problem)
        flat = [value for layer in layers for weights, bias in layer for value in [*weights, bias]]
        problem = _difference(flat, [float(value.data) for layer in network.layers for weights, bias in layer for value in [*weights, bias]], 1e-5)
        t.ok(t.current + ": the parameters afterwards", problem is None, problem)


if __name__ == "__main__":
    if "--learn" in sys.argv:
        learn_ring()
        raise SystemExit
    _check_all("Topic 44", [
        (slope, _test_slope, (), ()),
        (add, _test_add, (), ()),
        (multiply, _test_multiply, (), ()),
        (power, _test_power, (), ()),
        (relu, _test_relu, (), ()),
        (in_order, _test_order, (), ()),
        (backward, _test_backward, ("in_order",), ()),
        (neuron, _test_neuron, (), ()),
        (Network, _test_network, (), ()),
        (train, _test_train, ("backward",), ()),
    ])
