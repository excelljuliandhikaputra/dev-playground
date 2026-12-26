"""
Topic 90 - Programs That Read Programs Exercises (UNSOLVED)
Topik 90 - Latihan Program yang Membaca Program (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python reader_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python reader_exercises_solved.py --read my_program.py
       Your own code checker reads one of your programs and tells you what looks strange. Without a file name
       it shows an example.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python reader_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python reader_exercises_solved.py --read my_program.py
       Pemeriksa kode buatanmu membaca salah satu programmu dan memberi tahu apa yang terlihat aneh. Tanpa
       nama file, ia menampilkan sebuah contoh.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never run the code that you read: no exec and no eval. / Jangan pernah menjalankan kode yang kamu baca:
      tanpa exec dan tanpa eval.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

In every exercise, code is the text of a complete Python program without errors.
Di setiap soal, code adalah teks sebuah program Python yang lengkap dan tanpa error.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as reader_exercises_solved.py. / Simpan jawabanmu sebagai reader_exercises_solved.py.
"""

import ast
import io
import sys
import tokenize
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def count_parts(code):
    """
    Exercise 1 / Soal 1: What is in this program?
    EN: Count the functions (def, also inside classes and inside other functions), the loops (for and while
        statements; the "for" in [x for x in y] doesn't count), and the ifs (every if and every elif at the
        beginning of a line; "a if b else c" doesn't count). Return a dictionary like in the example.
    ID: Hitung function-nya (def, juga di dalam class dan di dalam function lain), loop-nya (pernyataan for
        dan while; "for" di [x for x in y] tidak dihitung), dan if-nya (setiap if dan setiap elif di awal
        baris; "a if b else c" tidak dihitung). Kembalikan dictionary seperti di contoh.
    Example / Contoh: count_parts("for x in y:\\n    if x:\\n        print(x)\\n")
        -> {"functions": 0, "loops": 1, "ifs": 1}
    """
    pass


def called(code):
    """
    Exercise 2 / Soal 2: Which functions does it call?
    EN: Return a sorted list of everything that is called, each name once. For a call like print(x) the name
        is "print". For a call with a dot, like math.sqrt(2) or "-".join(words), it is a dot and the last
        name: ".sqrt", ".join". Leave out calls of anything else, like the second one in make()(). A comment
        or a text that looks like a call is not a call.
    ID: Kembalikan list terurut dari semua yang dipanggil, setiap nama sekali saja. Untuk pemanggilan seperti
        print(x) namanya "print". Untuk pemanggilan dengan titik, seperti math.sqrt(2) atau "-".join(words),
        namanya titik dan nama terakhir: ".sqrt", ".join". Lewati pemanggilan yang lain, seperti yang kedua di
        make()(). Komentar atau teks yang terlihat seperti pemanggilan bukanlah pemanggilan.
    Example / Contoh: called("print(len(names), name.upper())")   -> [".upper", "len", "print"]
    """
    pass


def long_functions(code, limit):
    """
    Exercise 3 / Soal 3: Which functions are too long?
    EN: Return a list of (name, number of lines) for every function with MORE than limit lines, in the order
        in which they begin in the file. Count from the line with def to the last line of the function, both
        included, also empty lines in between. Functions inside classes and inside other functions count too.
    ID: Kembalikan list berisi (nama, jumlah baris) untuk setiap function dengan LEBIH dari limit baris,
        sesuai urutan mulainya di file. Hitung dari baris def sampai baris terakhir function itu, keduanya
        termasuk, juga baris kosong di antaranya. Function di dalam class dan di dalam function lain juga
        dihitung.
    Example / Contoh: long_functions("def a():\\n    return 1\\n\\ndef b(x):\\n    x += 1\\n    return x\\n",
        2)
        -> [("b", 3)]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - PRACTICE
# ---------------------------------------------------------------------------

def unused_imports(code):
    """
    Exercise 4 / Soal 4: Imported for nothing
    EN: Return a sorted list of the names that are imported but never used in the program. The name is what
        you write later: "import numpy as np" gives np, "from math import sqrt as root" gives root, and
        "import os.path" gives os. A name in a comment or in a text is not a use.
    ID: Kembalikan list terurut berisi nama yang di-import tapi tidak pernah dipakai di program itu. Namanya
        adalah yang kamu tulis setelahnya: "import numpy as np" memberi np, "from math import sqrt as root"
        memberi root, dan "import os.path" memberi os. Nama di dalam komentar atau teks bukan pemakaian.
    Example / Contoh: unused_imports("import re\\nimport json as j\\nprint(j.dumps(1))")   -> ["re"]
    """
    pass


def complexity(code):
    """
    Exercise 5 / Soal 5: How many ways lead through this function?
    EN: A function without any decision has complexity 1. Each of these adds 1: if, elif, for, while, except,
        and, or. It doesn't matter where they stand: "a if b else c" adds 1, [x for x in y if x] adds 2, and
        "a and b and c" adds 2. Return {function name: complexity} for the functions that aren't inside
        anything else, in the order of the file. Everything inside such a function belongs to it, also
        functions in it. (else, not, and try add nothing. From about 10 on, a function is hard to test.)
    ID: Function tanpa keputusan apa pun punya complexity 1. Masing-masing ini menambah 1: if, elif, for,
        while, except, and, or. Tidak penting di mana letaknya: "a if b else c" menambah 1, [x for x in y if
        x] menambah 2, dan "a and b and c" menambah 2. Kembalikan {nama function: complexity} untuk function
        yang tidak ada di dalam apa pun, sesuai urutan di file. Semua yang ada di dalam function itu adalah
        bagiannya, termasuk function di dalamnya. (else, not, dan try tidak menambah apa pun. Mulai sekitar
        10, sebuah function sulit diuji.)
    Example / Contoh: complexity("def f(x):\\n    if x > 1 and x < 9:\\n        return x\\n")   -> {"f": 3}
    """
    pass


def traps(code):
    """
    Exercise 6 / Soal 6: Three classic traps
    EN: Find three mistakes that Python allows. "default": a parameter whose default value is written as a
        list, a dictionary, or a set ([...], {...}), because all calls share it. "none": a comparison with ==
        or != where None stands directly on the left or right of that sign (it should be "is None"). "except":
        an except without any error name, because it also hides typing mistakes. Return a sorted list of (line
        number, name of the trap). For "default", use the line where the default value stands; for "none", the
        line where the comparison begins.
    ID: Temukan tiga kesalahan yang diizinkan Python. "default": parameter yang nilai default-nya ditulis
        sebagai list, dictionary, atau set ([...], {...}), karena semua pemanggilan berbagi nilai itu. "none":
        perbandingan dengan == atau != di mana None berada tepat di kiri atau kanan tanda itu (seharusnya "is
        None"). "except": except tanpa nama error apa pun, karena ia juga menyembunyikan salah ketik.
        Kembalikan list terurut berisi (nomor baris, nama jebakan). Untuk "default", pakai baris tempat nilai
        default-nya; untuk "none", baris tempat perbandingannya dimulai.
    Example / Contoh: traps("def add(x, bag=[]):\\n    if x == None:\\n        return bag\\n")
        -> [(1, "default"), (2, "none")]
    """
    pass


def uses(code):
    """
    Exercise 7 / Soal 7: Who needs whom?
    EN: Look only at the functions that aren't inside anything else. Return a dictionary: for each of them, in
        the order of the file, a sorted list of the functions from this same list whose name appears in it.
        Calling counts, but also handing it over, like in sorted(names, key=score). A function that calls
        itself is in its own list. Add one more entry at the end with the key "" for the code outside of these
        functions (classes belong to it too). You can assume that no variable has the same name as a function.
    ID: Lihat hanya function yang tidak ada di dalam apa pun. Kembalikan sebuah dictionary: untuk
        masing-masing, sesuai urutan di file, list terurut berisi function dari daftar yang sama yang namanya
        muncul di dalamnya. Memanggil dihitung, tapi menyerahkannya juga, seperti di sorted(names, key=score).
        Function yang memanggil dirinya sendiri ada di list-nya sendiri. Tambahkan satu isi lagi di akhir
        dengan key "" untuk kode di luar function-function ini (class juga termasuk di sini). Kamu boleh
        menganggap tidak ada variabel yang namanya sama dengan sebuah function.
    Example / Contoh: uses("def a():\\n    return b()\\n\\ndef b():\\n    return 1\\n\\nprint(a())")
        -> {"a": ["b"], "b": [], "": ["a"]}
    """
    pass


def never_used(code):
    """
    Exercise 8 / Soal 8: Code that nobody needs
    EN: Return a list of the functions (not inside anything else, in the order of the file) that can never be
        reached: not from the code outside of the functions, and not through another function that is reached.
        Two functions that only call each other are both never used. Use your Exercise 7.
    ID: Kembalikan list berisi function (yang tidak ada di dalam apa pun, sesuai urutan di file) yang tidak
        pernah bisa dicapai: tidak dari kode di luar function, dan tidak lewat function lain yang tercapai.
        Dua function yang hanya saling memanggil sama-sama tidak pernah dipakai. Pakai Soal 7 buatanmu.
    Example / Contoh: never_used("def a():\\n    return b()\\n\\ndef b():\\n    return 1\\n\\ndef c():\\n
        return a()\\n\\nprint(b())")
        -> ["a", "c"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def rename(code, old, new):
    """
    Exercise 9 / Soal 9: Rename without breaking anything (challenge / tantangan)
    EN: old is the name of a function in the program. Return the program with new instead of old everywhere
        the name means this function: after def and wherever it is used, also inside the curly brackets of an
        f-string. Don't touch: other names that only contain it (total_price), texts, comments, names after a
        dot (basket.total), and the name of an argument in a call (show(total=5)). Everything else, also
        spaces and comments, stays exactly as it was. You can assume that no variable or parameter is called
        old.
    ID: old adalah nama sebuah function di program itu. Kembalikan programnya dengan new menggantikan old di
        semua tempat di mana nama itu berarti function ini: setelah def dan di mana pun ia dipakai, juga di
        dalam kurung kurawal sebuah f-string. Jangan sentuh: nama lain yang hanya mengandungnya (total_price),
        teks, komentar, nama setelah titik (basket.total), dan nama argumen dalam sebuah pemanggilan
        (show(total=5)). Yang lainnya, termasuk spasi dan komentar, tetap persis seperti semula. Kamu boleh
        menganggap tidak ada variabel atau parameter yang bernama old.
    Example / Contoh: rename("def f(x):\\n    return x.f  # f\\n\\nprint(f(1))", "f", "get")
        -> "def get(x):\\n    return x.f  # f\\n\\nprint(get(1))"
    """
    pass


def copies(code):
    """
    Exercise 10 / Soal 10: Copy, paste, rename (challenge / tantangan)
    EN: Two functions are copies if they are the same after giving the variables other names. Its own names
        are: its parameters, everything that gets a value in it, and the name of the function itself. These
        may be different, but always in the same way (a becomes x everywhere). All other names (max, print,
        .append), all numbers, and all texts must be equal. Comments, empty lines, and spaces don't matter.
        Look only at functions that aren't inside anything else. Return a list of groups with at least two
        names each, in the order of the file: [["a", "c"], ["b", "e", "f"]]. There are no functions, classes,
        or imports inside the functions, and no "x: int".
    ID: Dua function adalah salinan kalau keduanya sama setelah variabelnya diberi nama lain. Nama miliknya
        sendiri adalah: parameternya, semua yang diberi nilai di dalamnya, dan nama function itu sendiri.
        Semua ini boleh berbeda, tapi selalu dengan cara yang sama (a menjadi x di mana-mana). Semua nama lain
        (max, print, .append), semua angka, dan semua teks harus sama. Komentar, baris kosong, dan spasi tidak
        penting. Lihat hanya function yang tidak ada di dalam apa pun. Kembalikan list berisi kelompok dengan
        minimal dua nama masing-masing, sesuai urutan di file: [["a", "c"], ["b", "e", "f"]]. Tidak ada
        function, class, atau import di dalam function-nya, dan tidak ada "x: int".
    Example / Contoh: copies("def a(x):\\n    return x + 1\\n\\ndef b(y):\\n    return y + 1\\n\\ndef c(x):\\n
        return x + 2\\n")
        -> [["a", "b"]]
    """
    pass


# ---------------------------------------------------------------------------
# DEMO: python reader_exercises_solved.py --read [FILE.py]
# ---------------------------------------------------------------------------

EXAMPLE = '''import json
import random


def average(marks, seen=[]):
    if marks == None:
        return 0
    return sum(marks) / len(marks)


def middle(numbers, seen=[]):
    if numbers == None:
        return 0
    return sum(numbers) / len(numbers)


def show(text):
    print(random.choice(["Hi", "Hello"]), text)


show(average([80, 90]))
'''

EXPLAIN = {"default": "all calls share this default value / semua pemanggilan berbagi nilai default ini",
           "none": 'better: "is None" / lebih baik: "is None"',
           "except": "hides every mistake, name the error / menyembunyikan semua kesalahan, sebutkan error-nya"}


def _report(title, code):
    try:
        parts = count_parts(code)
    except SyntaxError as error:
        print(f"{title} has a mistake in line {error.lineno}, so Python can't read it: {error.msg}")
        print(f"{title} punya kesalahan di baris {error.lineno}, jadi Python tidak bisa membacanya.")
        return
    print(f"{title}: {len(code.splitlines())} lines, " + ", ".join(f"{number} {name}" for name, number in parts.items()))
    notes = [f"line {line}: {EXPLAIN[trap]}" for line, trap in traps(code)]
    notes += [f"imported, but never used / di-import tapi tidak dipakai: {name}" for name in unused_imports(code)]
    notes += [f"never used / tidak pernah dipakai: {name}()" for name in never_used(code)]
    notes += [f"long function / function panjang: {name}(), {lines} lines" for name, lines in long_functions(code, 40)]
    notes += [f"many decisions / banyak keputusan: {name}(), {number}" for name, number in complexity(code).items() if number > 10]
    notes += [f"copies of each other / salinan satu sama lain: {', '.join(group)}" for group in copies(code)]
    for note in notes:
        print("  -", note)
    if not notes:
        print("  Nothing strange found. / Tidak ada yang aneh.")


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah di bawah garis ini
# ---------------------------------------------------------------------------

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


SHOP = '''\
"""A small shop. total() and print(x) in this text are not calls."""
import json
import math as m
import os.path
from random import choice, shuffle as mix

PRICES = {"tea": 5000, "rice": 12000}


def price(name, amount=1):
    # total(name) would be wrong here
    if name in PRICES and amount > 0:
        return PRICES[name] * amount
    elif name == "" or amount < 0 or amount > 99:
        return None
    return 0


def total(basket):
    result = 0
    for name, amount in basket:

        result += price(name, amount) or 0

    return result


def by_total(baskets):
    return sorted(baskets, key=total, reverse=True)


def rounded(value):
    def up(x):
        while x % 100:
            x += 1
        return x

    return up(m.ceil(value)) if value else 0


def lucky():
    try:
        return choice([basket for basket in by_total([]) if basket if len(basket) > 1])
    except IndexError:
        return unlucky()
    except (TypeError, ValueError):
        return "json"


def unlucky():
    return lucky()


class Basket:
    def __init__(self):
        self.items = []

    def total(self):
        for item in self.items:
            if item:
                self.items.append(item)
            else:
                if not item:
                    print(".".join(["total()", str(item)]))
        return total(self.items)


if __name__ == "__main__":
    print(Basket().total())
'''

BANK = '''\
import csv, re
from datetime import date


def even(n):
    return True if n == 0 else odd(n - 1)


def odd(n):
    return False if n == 0 else even(n - 1)


def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)


def clean(text):
    return re.sub(r"[^0-9]", "", text)


def check(account):
    digits = clean(account)
    while digits.startswith("0"):
        digits = digits[1:]
    return len(digits) > 5 and not digits.isalpha() and (digits[0] != "9" or digits[1] == "0")


def report(accounts):
    good = {a: check(a) for a in accounts}
    lines = [f"{a} {date.today()}" for a in good if good[a] or a == "csv"]
    for line in lines:
        for word in line.split():
            if word == "":
                continue
            elif word == "-":
                break
            else:
                print(word)
    return lines


CHECKS = [check, factorial]
'''

TRAPS = '''\
def add(item, basket=[]):
    basket.append(item)
    return basket


def find(name, *, seen={}, limit=None, tags={"a"}):
    if name == None or None != limit:
        return seen
    try:
        return seen[name]
    except:
        return tags
    finally:
        print("== None")


def safe(name="[]", size=(1, 2), other=None, count=0):
    try:
        return name is None and size != ()
    except (KeyError, ValueError):
        return other


def wide(first,
         second=[
             1,
         ],
         third=0):
    return first


key = lambda x, y=[]: x != None
'''

LETTERS = '''\
import string
import unicodedata as u
from collections import Counter


def count(text):
    return Counter(c for word in text.split() for c in word if c in string.ascii_letters)


def show(text, size=3):

    best = count(text).most_common(size)

    for letter, number in best:
        # a comment that belongs to the function

        print(letter, "#" * number)


async_result = [show(t) for t in ("one", "two") if t]
while async_result:
    async_result.pop()
    if len(async_result) == 1: break
'''

COPIES = '''\
def largest(numbers):
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n
    return best


def smallest(numbers):
    best = numbers[0]
    for n in numbers:
        if n < best:
            best = n
    return best


def top_mark(marks):
    # the best mark
    top = marks[0]

    for mark in marks:
        if (mark > top):
            top = mark
    return top


def down(n):
    print(n)
    if n > 0:
        down(n - 1)


def countdown(start):
    print(start)
    if start > 0:
        countdown(start - 1)


def swap(a, b):
    return b, a


def keep(a, b):
    return a, b


def turn(x, y):
    return y, x


def turned(y, x):
    return x, y


def highest(values):
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result
'''


def _test_count(t):
    for name, code, expected in (("SHOP", SHOP, {'functions': 9, 'loops': 3, 'ifs': 5}), ("BANK", BANK, {'functions': 6, 'loops': 3, 'ifs': 2}), ("LETTERS", LETTERS, {'functions': 2, 'loops': 2, 'ifs': 1}), ("COPIES", COPIES, {'functions': 10, 'loops': 4, 'ifs': 6}), ("an empty program", "", {"functions": 0, "loops": 0, "ifs": 0})):
        t.case(f"count_parts({name})", count_parts, (code,), expected)


def _test_called(t):
    for name, code, expected in (("SHOP", SHOP, ['.append', '.ceil', '.join', '.total', 'Basket', 'by_total', 'choice', 'len', 'lucky', 'price', 'print', 'sorted', 'str', 'total', 'unlucky', 'up']), ("BANK", BANK, ['.isalpha', '.split', '.startswith', '.sub', '.today', 'check', 'clean', 'even', 'factorial', 'len', 'odd', 'print']), ("LETTERS", LETTERS, ['.most_common', '.pop', '.split', 'Counter', 'count', 'len', 'print', 'show']), ("COPIES", COPIES, ['countdown', 'down', 'print']), ("'x = 1'", "x = 1", [])):
        t.case(f"called({name})", called, (code,), expected)
    t.case("called('make()()(1)')", called, ("make()()(1)\nrows[0](2)\nshop.basket.add(3)",), [".add", "make"])


def _test_long(t):
    for name, limit, expected in [('SHOP', 7, [('total', 8)]), ('SHOP', 3, [('price', 7), ('total', 7), ('rounded', 7), ('up', 4), ('lucky', 7), ('total', 8)]), ('BANK', 2, [('check', 5), ('report', 12)]), ('LETTERS', 7, [('show', 8)]), ('LETTERS', 8, []), ('COPIES', 5, [('largest', 6), ('smallest', 6), ('top_mark', 8), ('highest', 6)])]:
        t.case(f"long_functions({name}, {limit})", long_functions, (globals()[name], limit), expected)


def _test_imports(t):
    for name, code, expected in (("SHOP", SHOP, ['json', 'mix', 'os']), ("BANK", BANK, ['csv']), ("LETTERS", LETTERS, ['u']), ("COPIES", COPIES, [])):
        t.case(f"unused_imports({name})", unused_imports, (code,), expected)
    t.case("unused_imports('import os.path ...')", unused_imports, ("import os.path\nimport xml.dom as d\nprint(os.path.sep)",), ["d"])
    t.case("unused_imports(import in a function)", unused_imports, ("def f():\n    import csv, re\n    return re.escape('csv')",), ["csv"])


def _test_complexity(t):
    for name, code, expected in (("SHOP", SHOP, {'price': 6, 'total': 3, 'by_total': 1, 'rounded': 3, 'lucky': 6, 'unlucky': 1}), ("BANK", BANK, {'even': 2, 'odd': 2, 'factorial': 2, 'clean': 1, 'check': 5, 'report': 9}), ("LETTERS", LETTERS, {'count': 4, 'show': 2}), ("COPIES", COPIES, {'largest': 3, 'smallest': 3, 'top_mark': 3, 'down': 2, 'countdown': 2, 'swap': 1, 'keep': 1, 'turn': 1, 'turned': 1, 'highest': 3}), ("TRAPS", TRAPS, {'add': 1, 'find': 4, 'safe': 3, 'wide': 1})):
        t.case(f"complexity({name})", complexity, (code,), expected)


def _test_traps(t):
    t.case("traps(TRAPS)", traps, (TRAPS,), [(1, 'default'), (6, 'default'), (6, 'default'), (7, 'none'), (7, 'none'), (11, 'except'), (25, 'default'), (32, 'default'), (32, 'none')])
    t.case("traps(COPIES)", traps, (COPIES,), [])
    t.case("traps('a == None == b')", traps, ("x = (a ==\n     None)\ny = None == a\nz = a == b != None\nw = a is None == b\nv = [None] == a\nu = a == 0",), [(1, "none"), (3, "none"), (4, "none"), (5, "none")])


def _test_uses(t):
    for name, code, expected in (("SHOP", SHOP, {'price': [], 'total': ['price'], 'by_total': ['total'], 'rounded': [], 'lucky': ['by_total', 'unlucky'], 'unlucky': ['lucky'], '': ['total']}), ("BANK", BANK, {'even': ['odd'], 'odd': ['even'], 'factorial': ['factorial'], 'clean': [], 'check': ['clean'], 'report': ['check'], '': ['check', 'factorial']}), ("LETTERS", LETTERS, {'count': [], 'show': ['count'], '': ['show']})):
        t.case(f"uses({name})", uses, (code,), expected)
    t.case("uses(a method with the name of a function)", uses, ("def clean(x):\n    return x.strip()\n\ndef strip(x):\n    return x\n\nprint(clean(' a').lower())",), {"clean": [], "strip": [], "": ["clean"]})
    t.case("uses('x = 1')", uses, ("x = 1",), {"": []})


def _test_never(t):
    for name, code, expected in (("SHOP", SHOP, ['by_total', 'rounded', 'lucky', 'unlucky']), ("BANK", BANK, ['even', 'odd', 'report']), ("LETTERS", LETTERS, []), ("COPIES", COPIES, ['largest', 'smallest', 'top_mark', 'down', 'countdown', 'swap', 'keep', 'turn', 'turned', 'highest'])):
        t.case(f"never_used({name})", never_used, (code,), expected)


def _test_rename(t):
    for label, code, old, new, expected in [('a function in a small program', 'def total(x):\n    """total of x"""\n    return sum(x)  # total\n\n\ntotal_price = total([1, 2])\nprint("total", total_price, total ([3]),total)\n', 'total', 'add_up', 'def add_up(x):\n    """total of x"""\n    return sum(x)  # total\n\n\ntotal_price = add_up([1, 2])\nprint("total", total_price, add_up ([3]),add_up)\n'), ('dots and arguments', 'import shop\n\n\ndef total(a):\n    return a.total + shop.total(a) + a . total\n\n\nshow(total=total(5), b=total)\nshow(1, total = 3)\n', 'total', 't', 'import shop\n\n\ndef t(a):\n    return a.total + shop.total(a) + a . total\n\n\nshow(total=t(5), b=t)\nshow(1, total = 3)\n'), ('several times in a line, a longer name', 'def f(n):\n    return f(n - 1) + f(n - 2) if n > 1 else n\n\n\noff = [f(i) for i in range(f(5))] ; é = "f f"; print(f(3), off)', 'f', 'fibonacci', 'def fibonacci(n):\n    return fibonacci(n - 1) + fibonacci(n - 2) if n > 1 else n\n\n\noff = [fibonacci(i) for i in range(fibonacci(5))] ; é = "f f"; print(fibonacci(3), off)'), ('a decorator, a method, and a key', 'def log(f):\n    return f\n\n\n@log\ndef run(text, key=log):\n    return text\n\n\nclass Log:\n    kind = 1\n\n    def go(self):\n        return log(self.log) == log\n', 'log', 'write_down', 'def write_down(f):\n    return f\n\n\n@write_down\ndef run(text, key=write_down):\n    return text\n\n\nclass Log:\n    kind = 1\n\n    def go(self):\n        return write_down(self.log) == write_down\n'), ('inside an f-string', 'def total(x):\n    return x\n\n\nprint(f"total: {total(3):>5} {\x7btotal}} {total(1)!r} total")\n', 'total', 'add_up', 'def add_up(x):\n    return x\n\n\nprint(f"total: {add_up(3):>5} {\x7btotal}} {add_up(1)!r} total")\n')]:
        if "f-string" in label and sys.version_info < (3, 12):
            continue                                  # older Pythons see an f-string as one piece
        got = t.call(f"rename: {label}", rename, code, old, new)
        if got == expected:
            t.ok(f"rename: {label}", True, "")
        elif not isinstance(got, str):
            t.ok(f"rename: {label}", False, f"expected the program as a text, got {got!r}")
        else:
            wrong = [(a, b) for a, b in zip(expected.splitlines(), got.splitlines()) if a != b]
            text = f"expected the line {wrong[0][0]!r}, got {wrong[0][1]!r}" if wrong else "the end or the line breaks of the program changed"
            t.ok(f"rename: {label}", False, text)


def _test_copies(t):
    t.case("copies(COPIES)", copies, (COPIES,), [['largest', 'top_mark', 'highest'], ['down', 'countdown'], ['swap', 'turn', 'turned']])
    t.case("copies(SHOP)", copies, (SHOP,), [])
    for label, code, expected in [('the same change everywhere', 'def a(x, y):\n    x = y\n    return x + y\n\ndef b(p, q):\n    p = q\n    return p + p\n\ndef c(m, n):\n    m = n\n    return m + n\n', [['a', 'c']]), ('other functions are called', 'def a(x):\n    return max(x)\n\ndef b(x):\n    return min(x)\n\ndef c(x):\n    return max(x)\n\ndef d(x):\n    return x.max()\n\ndef e(x):\n    return x.min()\n', [['a', 'c']]), ('numbers and texts', 'def a(x):\n    return x * 2\n\ndef b(x):\n    return x * 3\n\ndef c():\n    return "a"\n\ndef d():\n    return "b"\n\ndef e(d):\n    return d * 3\n', [['b', 'e']]), ('names of arguments in a call', 'def a(x):\n    return sorted(x, key=len)\n\ndef b(key):\n    return sorted(key, key=len)\n\ndef c(x):\n    return sorted(x, reverse=len)\n', [['a', 'b']]), ('only global names differ', 'def a(x):\n    return x + TAX\n\ndef b(x):\n    return x + FEE\n\ndef c(w):\n    return w + TAX\n', [['a', 'c']]), ('the name after except ... as', 'def a(x):\n    try:\n        return int(x)\n    except ValueError as e:\n        return str(e)\n\ndef b(y):\n    try:\n        return int(y)\n    except ValueError as problem:\n        return str(problem)\n\ndef c(y):\n    try:\n        return int(y)\n    except TypeError as e:\n        return str(e)\n', [['a', 'b']])]:
        t.case(f"copies: {label}", copies, (code,), expected)


if __name__ == "__main__":
    if "--read" in sys.argv:
        file = sys.argv[sys.argv.index("--read") + 1:]
        if file and not Path(file[0]).is_file():
            print(f"There is no file {file[0]}. / Tidak ada file {file[0]}.")
        elif file:
            _report(Path(file[0]).name, Path(file[0]).read_text(encoding="utf-8-sig"))
        else:
            print(EXAMPLE)
            _report("EXAMPLE", EXAMPLE)
        raise SystemExit
    _check_all("Topic 90", [
        (count_parts, _test_count, (), ("exec", "eval")),
        (called, _test_called, (), ("exec", "eval")),
        (long_functions, _test_long, (), ("exec", "eval")),
        (unused_imports, _test_imports, (), ("exec", "eval")),
        (complexity, _test_complexity, (), ("exec", "eval")),
        (traps, _test_traps, (), ("exec", "eval")),
        (uses, _test_uses, (), ("exec", "eval")),
        (never_used, _test_never, ("uses",), ("exec", "eval")),
        (rename, _test_rename, (), ("exec", "eval")),
        (copies, _test_copies, (), ("exec", "eval")),
    ])
