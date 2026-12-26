"""
Topic 43 - Advanced Python Exercises (UNSOLVED)
Topik 43 - Latihan Python Tingkat Lanjut (BELUM DIKERJAKAN)
===========================================================
EN - How to use:
    1. Replace every `pass` with your own code. Some exercises are a function, some a whole class.
    2. Run:  python advanced_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Beberapa soal berupa fungsi, beberapa sebuah class utuh.
    2. Jalankan:  python advanced_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use plain Python and Topic 01-43 material. / Hanya pakai Python biasa dan materi Topik 01-43.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as advanced_exercises_solved.py.
Simpan jawabanmu sebagai advanced_exercises_solved.py.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from functools import wraps


class Model(ABC):
    """The plan for every model (finished). / Rancangan untuk setiap model (sudah jadi)."""

    @abstractmethod
    def fit(self, X, y):
        """Learn from the data and return self. / Belajar dari data dan kembalikan self."""

    @abstractmethod
    def predict(self, X):
        """Return a list with one guess per row. / Kembalikan list berisi satu tebakan per baris."""


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

class Vector:
    """
    Exercise 1 / Soal 1: Objects that behave like numbers.
    EN: Vector([1, 2]) stores the numbers as a list in self.numbers (a copy). Write the special methods, so that
            repr(Vector([1, 2]))                 gives the text  Vector([1, 2])
            Vector([1, 2]) == Vector([1, 2])     is True, with other numbers False, and with something that isn't
                                                 a Vector also False
            Vector([1, 2]) + Vector([3, 4])      gives a new Vector([4, 6]). Different lengths: ValueError
    ID: Vector([1, 2]) menyimpan angkanya sebagai list di self.numbers (salinan). Tulis special method-nya, supaya
        repr, ==, dan + bekerja seperti di atas. Dibandingkan dengan sesuatu yang bukan Vector: False. Menjumlahkan
        dua Vector dengan panjang berbeda: ValueError.
    """
    pass


class Dataset:
    """
    Exercise 2 / Soal 2: Your own kind of list.
    EN: Dataset(X, y) stores rows and labels. If they have different lengths, raise a ValueError. Then:
            len(data)    the number of rows
            data[2]      the tuple (X[2], y[2])
        With these two methods, `for row, label in data` works by itself. PyTorch wants exactly this from you.
    ID: Dataset(X, y) menyimpan baris dan labelnya. Kalau panjangnya berbeda, munculkan ValueError. Lalu:
            len(data)    jumlah barisnya
            data[2]      tuple (X[2], y[2])
        Dengan dua method ini, `for row, label in data` bekerja dengan sendirinya. PyTorch meminta persis ini darimu.
    """
    pass


def make_course_class():
    """
    Exercise 3 / Soal 3: Less typing.
    EN: Inside this function, write a class Course with @dataclass, and return the class (not an object). Fields:
            name (str)   credits (int, 3 if not given)   scores (list, a new empty list for every object)
        If credits is below 1, creating the object raises a ValueError. A method average() returns the average score,
        or 0 if there are no scores.
    ID: Di dalam fungsi ini, tulis class Course dengan @dataclass, lalu kembalikan class-nya (bukan sebuah
        objek). Field:
            name (str)   credits (int, 3 kalau tidak diisi)   scores (list, list kosong baru untuk setiap objek)
        Kalau credits di bawah 1, pembuatan objeknya memunculkan ValueError. Method average() mengembalikan rata-rata
        skor, atau 0 kalau belum ada skor.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

class Temperature:
    """
    Exercise 4 / Soal 4: An attribute that thinks.
    EN: Temperature(20) has two attributes that always fit together: celsius and fahrenheit (celsius * 9 / 5 + 32).
        Both can be read AND set: after t.fahrenheit = 212, t.celsius is 100. Below -273.15 degrees Celsius nothing
        exists: raise a ValueError, no matter how the value is set, and keep the old value.
    ID: Temperature(20) punya dua atribut yang selalu cocok satu sama lain: celsius dan fahrenheit (celsius *
        9 / 5 + 32). Keduanya bisa dibaca DAN diisi: setelah t.fahrenheit = 212, t.celsius bernilai 100. Di
        bawah -273.15 derajat Celsius tidak ada apa-apa: munculkan ValueError, dengan cara apa pun nilainya
        diisi, dan pertahankan nilai lama.
    """
    pass


def batches(items, size):
    """
    Exercise 5 / Soal 5: One portion at a time.
    EN: A generator: yield lists with `size` items each. The last list may be shorter, but never empty. items can be
        anything you can loop over, even something without an end. So don't collect everything first.
    ID: Sebuah generator: yield list berisi `size` elemen. List terakhir boleh lebih pendek, tapi tidak pernah kosong.
        items bisa apa saja yang bisa di-loop, bahkan sesuatu yang tidak ada akhirnya. Jadi jangan kumpulkan
        semuanya dulu.
    Example / Contoh: list(batches([1, 2, 3, 4, 5], 2))   -> [[1, 2], [3, 4], [5]]
    """
    pass


class MeanModel(Model):
    """
    Exercise 6 / Soal 6: Keep the promise.
    EN: The simplest model of all: it always guesses the average of y. It inherits from Model (at the top of
        this file), so it must have fit and predict. fit stores the average in self.mean_ and returns self.
        predict returns a list with that average once per row of X. predict before fit raises a RuntimeError.
    ID: Model yang paling sederhana: selalu menebak rata-rata y. Ia mewarisi Model (di bagian atas file ini),
        jadi harus punya fit dan predict. fit menyimpan rata-ratanya di self.mean_ dan mengembalikan self.
        predict mengembalikan list berisi rata-rata itu, sekali untuk setiap baris X. predict sebelum fit
        memunculkan RuntimeError.
    """
    pass


def count_calls(func):
    """
    Exercise 7 / Soal 7: A wrapper around a function.
    EN: Write a decorator. The new function does exactly the same as func (with any arguments), but it counts
        how often it was called, in its attribute `calls`, which starts at 0. Name and docstring of func must
        survive.
    ID: Tulis sebuah decorator. Fungsi barunya melakukan persis hal yang sama dengan func (dengan argumen apa
        pun), tapi menghitung berapa kali ia dipanggil, di atribut `calls`, yang mulai dari 0. Nama dan
        docstring func harus bertahan.
    Example / Contoh:
        @count_calls
        def greet(name): ...
        greet("Ani"); greet("Budi"); greet.calls   -> 2
    """
    pass


class Pipeline(Model):
    """
    Exercise 8 / Soal 8: Objects that work together.
    EN: Pipeline(steps, model) is a small copy of the one in scikit-learn. steps is a list of objects with the methods
        fit(X) and transform(X); transform returns the new X. model has fit(X, y) and predict(X).
            fit(X, y)     for every step, in order: fit it on X, then replace X by its transform. At the end, fit the
                          model on the last X. Return self.
            predict(X)    only transform with every step (never fit again!), then return the guesses of the model.
    ID: Pipeline(steps, model) adalah tiruan kecil dari yang ada di scikit-learn. steps adalah list berisi
        objek dengan method fit(X) dan transform(X); transform mengembalikan X yang baru. model punya fit(X,
        y) dan predict(X).
            fit(X, y)     untuk setiap step, berurutan: fit dengan X, lalu ganti X dengan hasil transform-nya.
                          Di akhir, fit modelnya dengan X terakhir. Kembalikan self.
            predict(X)    hanya transform dengan setiap step (jangan pernah fit lagi!), lalu kembalikan
                          tebakan modelnya.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def try_again(times):
    """
    Exercise 9 / Soal 9 (Challenge): A decorator with a setting.
    EN: @try_again(3) calls the function again if it raises an exception, at most 3 times altogether, and
        returns the first result that works. If the last try fails too, its exception comes through. Name and
        docstring survive. Every new call gets all its tries again.
    ID: @try_again(3) memanggil fungsinya lagi kalau muncul exception, paling banyak 3 kali seluruhnya, dan
        mengembalikan hasil pertama yang berhasil. Kalau percobaan terakhir juga gagal, exception-nya
        diteruskan. Nama dan docstring bertahan. Setiap pemanggilan baru mendapat semua kesempatannya lagi.
    """
    pass


class changed:
    """
    Exercise 10 / Soal 10 (Challenge): Clean up, whatever happens.
    EN: A context manager that changes a dict for a while:
            with changed(settings, color="red", size=3) as s:
                ...          here settings has the new values, and s is settings itself
        Afterwards settings is exactly as before: old values are back, keys that were new are gone. Also if the block
        crashes, and then the exception must still come through.
    ID: Sebuah context manager yang mengubah dict untuk sementara, seperti contoh di atas. Di dalam blok,
        settings punya nilai baru, dan s adalah settings itu sendiri. Setelahnya settings persis seperti
        semula: nilai lama kembali, key yang tadinya tidak ada hilang lagi. Juga kalau bloknya crash, dan
        exception-nya tetap harus diteruskan.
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


def _raises(t, label, kind, func, *args):
    """Check that func(*args) raises this kind of exception."""
    t.current = label
    try:
        got = func(*args)
    except kind:
        return
    t.ok(label, False, f"expected a {kind.__name__}, got {got!r}")


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _test_vector(t):
    numbers = [1, 2]
    a = Vector(numbers)
    _show(t, "repr(Vector([1, 2]))", "Vector([1, 2])", repr(a))
    _show(t, "Vector((0.5,)).numbers", [0.5], Vector((0.5,)).numbers)
    numbers.append(3)
    _show(t, "v = Vector(numbers); numbers.append(3); v.numbers", [1, 2], a.numbers)
    for label, other, expected in (("Vector([1, 2])", Vector([1, 2]), True), ("Vector([2, 1])", Vector([2, 1]), False), ("[1, 2]", [1, 2], False), ("'x'", "x", False)):
        _show(t, f"Vector([1, 2]) == {label}", expected, a == other)
    total = a + Vector([3, 4])
    t.ok("Vector([1, 2]) + Vector([3, 4])", isinstance(total, Vector), f"expected a Vector, got {total!r}")
    _show(t, "(Vector([1, 2]) + Vector([3, 4])).numbers", [4, 6], total.numbers)
    _show(t, "a + b must not change a", [1, 2], a.numbers)
    _raises(t, "Vector([1, 2]) + Vector([1])", ValueError, lambda: a + Vector([1]))
    _raises(t, "Vector([1]) + Vector([1, 2])", ValueError, lambda: Vector([1]) + a)


def _test_dataset(t):
    data = Dataset([[1, 5], [2, 6], [3, 7]], ["a", "b", "c"])
    _show(t, "len(Dataset(3 rows, 3 labels))", 3, len(data))
    _show(t, "len(Dataset([], []))", 0, len(Dataset([], [])))
    _show(t, "data[1]", ([2, 6], "b"), data[1])
    _show(t, "data[-1]", ([3, 7], "c"), data[-1])
    _show(t, "[label for row, label in data]", ["a", "b", "c"], [label for row, label in data])
    _raises(t, "Dataset([[1], [2]], ['a'])", ValueError, Dataset, [[1], [2]], ["a"])


def _test_course(t):
    t.current = "make_course_class()"
    Course = make_course_class()
    t.ok("make_course_class()", isinstance(Course, type), f"expected a class, got {Course!r}")
    if t.problem:
        return
    one, two = Course("Calculus"), Course("Calculus")
    _show(t, 'Course("Calculus").credits', 3, one.credits)
    _show(t, 'Course("Calculus") == Course("Calculus")', True, one == two)
    one.scores.append(80)
    _show(t, "a score for one course must not appear in another one", [], two.scores)
    _show(t, 'Course("English", 2, [70, 85]).average()', 77.5, Course("English", 2, [70, 85]).average())
    _show(t, 'Course("English").average()', 0, Course("English").average())
    _show(t, 'Course("PE", 1).credits', 1, Course("PE", 1).credits)
    _raises(t, 'Course("PE", 0)', ValueError, Course, "PE", 0)


def _test_temperature(t):
    warm = Temperature(20)
    t.current = "Temperature(20)"
    _show(t, "Temperature(20).fahrenheit", 68.0, float(warm.fahrenheit))
    warm.fahrenheit = 212
    _show(t, "t.fahrenheit = 212; t.celsius", 100.0, float(warm.celsius))
    warm.celsius = -40
    _show(t, "t.celsius = -40; t.fahrenheit", -40.0, float(warm.fahrenheit))
    _show(t, "Temperature(-273.15).celsius", -273.15, Temperature(-273.15).celsius)
    _raises(t, "Temperature(-300)", ValueError, Temperature, -300)
    _raises(t, "t.celsius = -273.2", ValueError, setattr, warm, "celsius", -273.2)
    _raises(t, "t.fahrenheit = -500", ValueError, setattr, warm, "fahrenheit", -500)
    _show(t, "t.celsius after a refused value", -40.0, float(warm.celsius))


def _test_batches(t):
    for items, size in (([1, 2, 3, 4, 5], 2), ([1, 2, 3, 4], 2), ([], 3), (["a"], 5), ([1, 2, 3], 1)):
        t.case(f"list(batches({items}, {size}))", lambda *args: list(batches(*args)), (items, size), [items[i:i + size] for i in range(0, len(items), size)])
    taken = []

    def endless():
        while True:
            taken.append(len(taken))
            if len(taken) > 50:
                raise RuntimeError("batches wants to collect everything first")
            yield taken[-1]

    label = "next(batches(numbers without an end, 3))"
    t.current = label
    lazy = batches(endless(), 3)
    t.ok(label, not isinstance(lazy, list), "expected a generator (yield), got a list")
    _show(t, label, [0, 1, 2], next(lazy))
    _show(t, "the second batch", [3, 4, 5], next(lazy))


def _test_mean(t):
    model = MeanModel()
    _raises(t, "MeanModel().predict([[1]])", RuntimeError, model.predict, [[1]])
    t.current = "model.fit([[1], [2], [3]], [4, 5, 9])"
    t.ok(t.current, model.fit([[1], [2], [3]], [4, 5, 9]) is model, "fit must return self")
    _show(t, "model.predict([[7], [8]])", [6.0, 6.0], model.predict([[7], [8]]))
    _show(t, "model.mean_", 6.0, model.mean_)
    _show(t, "MeanModel().fit([[1], [2]], [0, 0]).predict([[1]])", [0.0], MeanModel().fit([[1], [2]], [0, 0]).predict([[1]]))


def _test_count(t):
    def area(width, height=2):
        """Width times height."""
        return width * height

    def shout(text):
        return text.upper()

    t.current = "count_calls(area)"
    counted, other = count_calls(area), count_calls(shout)
    t.ok("count_calls(area)", callable(counted), f"expected a function, got {counted!r}")
    if t.problem:
        return
    _show(t, "area.calls before the first call", 0, counted.calls)
    _show(t, "area(3)", 6, counted(3))
    _show(t, "area(3, height=5)", 15, counted(3, height=5))
    _show(t, "area.calls after two calls", 2, counted.calls)
    _show(t, "calls of another function", 0, other.calls)
    _show(t, "area.__name__", "area", counted.__name__)
    _show(t, "area.__doc__", "Width times height.", counted.__doc__)


def _test_pipeline(t):
    class Shift:
        """Subtracts the smallest number it has seen in fit."""
        def __init__(self, log, name):
            self.log, self.name = log, name

        def fit(self, X):
            self.log.append(f"{self.name}.fit")
            self.low = min(X)

        def transform(self, X):
            self.log.append(f"{self.name}.transform")
            return [x - self.low for x in X]

    class Double(Shift):
        def transform(self, X):
            self.log.append(f"{self.name}.transform")
            return [x * 2 for x in X]

    class Memory:
        def fit(self, X, y):
            self.pairs = dict(zip(X, y))

        def predict(self, X):
            return [self.pairs.get(x, x) for x in X]

    log = []
    line = Pipeline([Shift(log, "shift"), Double(log, "double")], Memory())
    t.current = "Pipeline([shift, double], model).fit([5, 7, 6], ['a', 'b', 'c'])"
    t.ok(t.current, line.fit([5, 7, 6], ["a", "b", "c"]) is line, "fit must return self")
    _show(t, "the order of the calls in fit", ["shift.fit", "shift.transform", "double.fit", "double.transform"], list(log))
    log.clear()
    _show(t, "pipeline.predict([7, 10])", ["b", 10], line.predict([7, 10]))
    _show(t, "the order of the calls in predict", ["shift.transform", "double.transform"], list(log))
    _show(t, "a pipeline without steps", ["x"], Pipeline([], Memory()).fit([1], ["x"]).predict([1]))


def _test_again(t):
    def flaky(fails):
        state = {"calls": 0}

        def load(name, end="!"):
            """Loads something."""
            state["calls"] += 1
            if state["calls"] <= fails:
                raise ConnectionError(f"try {state['calls']}")
            return name + end
        return load, state

    for times, fails, calls in ((3, 0, 1), (3, 2, 3), (1, 0, 1), (5, 1, 2)):
        load, state = flaky(fails)
        label = f"@try_again({times}), the function fails {fails} x"
        t.current = label
        again = try_again(times)(load)
        t.ok(label, callable(again), f"expected a function, got {again!r}")
        if t.problem:
            return
        _show(t, label, "ok?", again("ok", end="?"))
        _show(t, label + ": number of calls", calls, state["calls"])
        _show(t, "name and docstring", ("load", "Loads something."), (again.__name__, again.__doc__))
    for times, fails in ((3, 9), (1, 9)):
        load, state = flaky(fails)
        label = f"@try_again({times}), the function always fails"
        again = try_again(times)(load)
        for call in (1, 2):
            try:
                again("ok")
                t.ok(label, False, "the last exception must come through")
            except ConnectionError as error:
                _show(t, label + f", call {call}", f"try {times * call}", str(error))


def _test_changed(t):
    settings = {"color": "blue", "font": "Arial"}
    label = "with changed(settings, color='red', size=3) as s"
    t.current = label
    with changed(settings, color="red", size=3) as inside:
        t.ok(label, inside is settings, "s must be the settings dict itself")
        _show(t, label + ": inside the block", {"color": "red", "font": "Arial", "size": 3}, dict(settings))
    _show(t, "after the block", {"color": "blue", "font": "Arial"}, settings)
    label = "after a crash in the block"
    try:
        with changed(settings, font=None):
            settings["extra"] = 1
            raise KeyError("test")
        t.ok(label, False, "the exception must come through: don't return True in __exit__")
    except KeyError:
        pass
    _show(t, label, {"color": "blue", "font": "Arial"}, settings)


if __name__ == "__main__":
    _check_all("Topic 43", [
        (Vector, _test_vector, (), ()),
        (Dataset, _test_dataset, (), ("__iter__",)),
        (make_course_class, _test_course, ("dataclass",), ("__init__",)),
        (Temperature, _test_temperature, ("property",), ()),
        (batches, _test_batches, (), ()),
        (MeanModel, _test_mean, (), ()),
        (count_calls, _test_count, (), ()),
        (Pipeline, _test_pipeline, (), ()),
        (try_again, _test_again, (), ()),
        (changed, _test_changed, (), ()),
    ])
