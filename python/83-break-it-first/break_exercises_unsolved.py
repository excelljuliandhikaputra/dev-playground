"""
Topic 83 - Break It First Exercises (UNSOLVED)
Topik 83 - Latihan Rusakkan Duluan (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python break_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python break_exercises_solved.py --hunt
       Your functions find a bug that ten normal tests didn't see, and then they test the tests.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python break_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python break_exercises_solved.py --hunt
       Fungsi buatanmu menemukan bug yang tidak dilihat oleh sepuluh tes biasa, lalu menguji tesnya sendiri.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as break_exercises_solved.py. / Simpan jawabanmu sebagai break_exercises_solved.py.
"""

import copy
import random
import re
import sys
from collections import deque
from itertools import count, product


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def edges(low, high):
    """
    Exercise 1 / Soal 1: Bugs live at the edge. (boundary values)
    EN: A field accepts whole numbers from low to high. Return a sorted list, without duplicates, with the
        numbers that you should test: both limits and the direct neighbors of both limits.
    ID: Sebuah kolom menerima bilangan bulat dari low sampai high. Kembalikan list yang urut, tanpa duplikat,
        berisi angka yang sebaiknya kamu tes: kedua batasnya dan tetangga langsung dari kedua batas itu.
    Example / Contoh: edges(1, 100)   -> [0, 1, 2, 99, 100, 101],   edges(5, 5)   -> [4, 5, 6]
    """
    pass


def every_combination(options):
    """
    Exercise 2 / Soal 2: It works on my phone.
    EN: options is a dictionary: setting -> list of its values. Return a list of dictionaries with every
        possible combination. The last setting changes the fastest, like the last digit when you count.
    ID: options adalah dictionary: pengaturan -> list nilainya. Kembalikan list berisi dictionary dengan
        setiap kombinasi yang mungkin. Pengaturan terakhir berubah paling cepat, seperti angka terakhir saat
        kamu menghitung.
    Example / Contoh: every_combination({"dark": [True, False], "language": ["id", "en"]})
                      -> [{"dark": True, "language": "id"}, {"dark": True, "language": "en"}, {"dark": False,
                      "language": "id"}, {"dark": False, "language": "en"}]
    """
    pass


def how_reliable(test, runs):
    """
    Exercise 3 / Soal 3: "Just run it again." (flaky tests)
    EN: test is a function without parameters. It returns True if everything is fine; it returns False or
        crashes if not. Call it exactly `runs` times. Return "ok" if it was fine every time, "broken" if it
        never was, and "flaky" if it was sometimes.
    ID: test adalah fungsi tanpa parameter. Ia mengembalikan True kalau semuanya baik; ia mengembalikan False
        atau crash kalau tidak. Panggil tepat `runs` kali. Kembalikan "ok" kalau selalu baik, "broken" kalau
        tidak pernah, dan "flaky" kalau kadang-kadang.
    Example / Contoh: how_reliable(lambda: 1 + 1 == 2, 5)   -> "ok"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def counterexample(function, rule, inputs):
    """
    Exercise 4 / Soal 4: A rule instead of examples. (property-based testing)
    EN: function takes one value. rule(value, result) is True if the result is acceptable. Go through inputs
        and return the first value for which the rule is False or the function crashes. Give the function a
        copy of the value (copy.deepcopy), because a bad function may change it. If everything is fine, return
        None. inputs can be endless, so stop as soon as you have found something.
    ID: function menerima satu nilai. rule(value, result) bernilai True kalau hasilnya bisa diterima. Telusuri
        inputs dan kembalikan nilai pertama yang membuat rule-nya False atau fungsinya crash. Beri fungsinya
        salinan dari nilainya (copy.deepcopy), karena fungsi yang buruk mungkin mengubahnya. Kalau semuanya
        baik, kembalikan None. inputs bisa tidak ada habisnya, jadi berhenti begitu kamu menemukan sesuatu.
    Example / Contoh: counterexample(abs, lambda value, result: result == value, [3, 0, -2, -5])   -> -2
    """
    pass


def differences(old, new, inputs):
    """
    Exercise 5 / Soal 5: I only made it faster, I promise. (regression test)
    EN: old and new are two versions of a function with one parameter. They should do the same for every value
        in inputs, also crash in the same way. Return a list of tuples (value, result of old, result of new)
        for all values where they don't. If a version crashes, its result is the name of the error, like
        "ValueError".
    ID: old dan new adalah dua versi dari fungsi dengan satu parameter. Keduanya harus melakukan hal yang sama
        untuk setiap nilai di inputs, juga crash dengan cara yang sama. Kembalikan list berisi tuple (value,
        hasil old, hasil new) untuk semua nilai yang tidak sama. Kalau sebuah versi crash, hasilnya adalah
        nama error-nya, seperti "ValueError".
    Example / Contoh: differences(int, float, ["7", "2.5", "x"])   -> [("2.5", "ValueError", 2.5)]
    """
    pass


def shrink(data, fails):
    """
    Exercise 6 / Soal 6: Nobody wants to read 200 lines. (shrinking)
    EN: data is a list for which a program fails: fails(data) is True. Leave out items until you have a small
        list that still fails: if you leave out any single item of your result, it must not fail any more. The
        items stay in their order. There is often more than one right answer, and each of them is accepted.
        data can have 200 items.
    ID: data adalah list yang membuat sebuah program gagal: fails(data) bernilai True. Buang item sampai kamu
        punya list kecil yang masih gagal: kalau kamu membuang satu item mana pun dari hasilmu, ia tidak boleh
        gagal lagi. Item-itemnya tetap sesuai urutannya. Sering kali ada lebih dari satu jawaban yang benar,
        dan semuanya diterima. data bisa berisi 200 item.
    Example / Contoh: shrink([4, 8, 1, 7, 3], lambda numbers: sum(numbers) > 10)
        -> for example / misalnya [8, 7] or / atau [8, 3]
    """
    pass


def tests_first(covers):
    """
    Exercise 7 / Soal 7: The tests take an hour, and you have five minutes.
    EN: covers is a dictionary: test -> set of the lines of the program that it runs. Choose the tests one
        after the other: always the one that runs the most lines that no chosen test has run yet. If several
        are equal, take the first one in alphabetical order. Stop when no test brings a new line. Return the
        list of the chosen tests in this order.
    ID: covers adalah dictionary: tes -> set berisi baris program yang ia jalankan. Pilih tesnya satu per
        satu: selalu yang menjalankan paling banyak baris yang belum dijalankan oleh tes yang sudah dipilih.
        Kalau beberapa sama, ambil yang pertama menurut alfabet. Berhenti kalau tidak ada tes yang membawa
        baris baru. Kembalikan list berisi tes yang dipilih sesuai urutannya.
    Example / Contoh: tests_first({"login": {1, 2, 3}, "logout": {1, 9}, "search": {1, 4, 5, 6}, "start":
        {1}})
        -> ["search", "login", "logout"]
    """
    pass


def way_to_break(start, actions, broken):
    """
    Exercise 8 / Soal 8: Click, click, back, click, crash. (model checking)
    EN: An app is always in some state. actions is a dictionary: name of a button -> function that gets a
        state and returns the next state. broken(state) is True if the app must never be in this state. Return
        the shortest list of buttons that leads from start to a broken state. If several lists are equally
        short, return the first one in alphabetical order. If start is already broken, return an empty list;
        if it is impossible, return None. There can be 50,000 states, and they can be used as keys of a
        dictionary.
    ID: Sebuah aplikasi selalu berada di suatu keadaan (state). actions adalah dictionary: nama tombol ->
        fungsi yang menerima state dan mengembalikan state berikutnya. broken(state) bernilai True kalau
        aplikasinya tidak boleh berada di state ini. Kembalikan list tombol terpendek yang membawa dari start
        ke state yang rusak. Kalau beberapa list sama pendeknya, kembalikan yang pertama menurut alfabet.
        Kalau start sudah rusak, kembalikan list kosong; kalau tidak mungkin, kembalikan None. Bisa ada 50.000
        state, dan state bisa dipakai sebagai key dictionary.
    Example / Contoh: way_to_break(1, {"double": lambda n: n * 2 % 100, "minus": lambda n: max(0, n - 1)},
        lambda n: n == 7)
        -> ["double", "double", "double", "minus"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def mutants(code):
    """
    Exercise 9 / Soal 9 (Challenge): Bugs on purpose.
    EN: code is a text with Python code. For every comparison sign in it, from left to right, make a copy of
        the code in which only this one sign is exchanged: < and <=, > and >=, == and !=. Return the list of
        these copies. A single = is not a comparison.
    ID: code adalah teks berisi kode Python. Untuk setiap tanda pembanding di dalamnya, dari kiri ke kanan,
        buat salinan kodenya di mana hanya satu tanda ini yang ditukar: < dan <=, > dan >=, == dan !=.
        Kembalikan list berisi salinan-salinan ini. Satu tanda = bukan pembanding.
    Example / Contoh: mutants("ok = a < b or a == 5")   -> ["ok = a <= b or a == 5", "ok = a < b or a != 5"]
    """
    pass


def survivors(code, name, tests):
    """
    Exercise 10 / Soal 10 (Challenge): Who tests the tests? (mutation testing)
    EN: code contains a function with this name. tests is a list of tuples (tuple with the arguments, expected
        result). Take every mutant of the code from Exercise 9, run it with exec, and try all tests on it. A
        mutant is caught if at least one test gets another result or a crash. Return the list of the mutants
        that nobody caught: every one of them shows a test that is missing. (Only do this with your own code:
        exec runs everything.)
    ID: code berisi sebuah fungsi dengan nama ini. tests adalah list berisi tuple (tuple berisi argumen, hasil
        yang diharapkan). Ambil setiap mutant dari kodenya (Soal 9), jalankan dengan exec, dan coba semua tes
        padanya. Sebuah mutant tertangkap kalau minimal satu tes mendapat hasil lain atau crash. Kembalikan
        list berisi mutant yang tidak tertangkap siapa pun: masing-masing menunjukkan tes yang kurang.
        (Lakukan ini hanya dengan kodemu sendiri: exec menjalankan semuanya.)
    Example / Contoh: survivors("def passed(score):\\n    return score >= 60\\n", "passed", [((80,), True),
        ((20,), False)])
        -> ["def passed(score):\\n    return score > 60\\n"]
    """
    pass


# ---------------------------------------------------------------------------
# --hunt: find the bug, then test the tests / temukan bug-nya, lalu uji tesnya
# ---------------------------------------------------------------------------

def without_doubles(items):      # keeps the order, removes doubles - really? / urutannya tetap, yang ganda dibuang - benarkah?
    result = []
    for item in items:
        if item not in result[-3:]:
            result.append(item)
    return result


GRADE = """def grade(score):
    if score >= 85:
        return "A"
    if score >= 70 and score < 85:
        return "B"
    return "C"
"""


def show_hunt():
    def rule(items, result):
        return len(set(result)) == len(result) and set(result) == set(items)

    rng = random.Random(83)
    normal = [[], [1], [1, 1], [1, 2, 1], [5, 5, 5], [1, 2, 3], [2, 1, 2, 1], [3, 3, 1], [1, 2, 3, 1], [7, 8, 7]]
    print(f"Ten normal tests / sepuluh tes biasa: {sum(rule(items, without_doubles(items)) for items in normal)} of / dari 10 ok")
    found = counterexample(without_doubles, rule, ([rng.randrange(9) for _ in range(rng.randrange(12))] for _ in count()))
    print(f"Random input finds / input acak menemukan : {found}")
    print(f"Made smaller / diperkecil                 : {shrink(found, lambda items: not rule(items, without_doubles(items)))}")
    weak = [((90,), "A"), ((75,), "B"), ((20,), "C")]
    strong = weak + [((85,), "A"), ((70,), "B")]
    print(f"\n{len(mutants(GRADE))} bugs on purpose in grade() / bug yang disengaja di grade()")
    for label, tests in (("three tests / tiga tes", weak), ("five tests / lima tes ", strong)):
        alive = survivors(GRADE, "grade", tests)
        print(f"  {label}: {len(alive)} not noticed / tidak ketahuan")
    print("  The last one / yang terakhir:", next((line.strip() for line, before in zip(alive[-1].splitlines(), GRADE.splitlines()) if line != before), "-") if alive else "-")
    print("  Can a test notice it at all? Think first. / Apakah ada tes yang bisa mengetahuinya? Pikirkan dulu.")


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


def _test_edges(t):
    for low, high, expected in ((1, 100, [0, 1, 2, 99, 100, 101]), (5, 5, [4, 5, 6]), (5, 6, [4, 5, 6, 7]), (5, 7, [4, 5, 6, 7, 8]), (0, 3, [-1, 0, 1, 2, 3, 4]), (-10, -2, [-11, -10, -9, -3, -2, -1]), (18, 1000, [17, 18, 19, 999, 1000, 1001])):
        t.case(f"edges({low}, {high})", edges, (low, high), expected)


def _test_combination(t):
    for options, expected in (({'dark': [True, False], 'language': ['id', 'en']}, [{'dark': True, 'language': 'id'}, {'dark': True, 'language': 'en'}, {'dark': False, 'language': 'id'}, {'dark': False, 'language': 'en'}]), ({}, [{}]), ({'size': [1, 2, 3]}, [{'size': 1}, {'size': 2}, {'size': 3}]), ({'a': [1], 'b': [2]}, [{'a': 1, 'b': 2}]), ({'a': [1, 2], 'b': []}, []), ({'browser': ['Edge', 'Firefox'], 'width': [360, 1280], 'offline': [True, False]}, [{'browser': 'Edge', 'width': 360, 'offline': True}, {'browser': 'Edge', 'width': 360, 'offline': False}, {'browser': 'Edge', 'width': 1280, 'offline': True}, {'browser': 'Edge', 'width': 1280, 'offline': False}, {'browser': 'Firefox', 'width': 360, 'offline': True}, {'browser': 'Firefox', 'width': 360, 'offline': False}, {'browser': 'Firefox', 'width': 1280, 'offline': True}, {'browser': 'Firefox', 'width': 1280, 'offline': False}])):
        t.case(f"every_combination({options})", every_combination, (options,), expected)


def _test_reliable(t):
    for answers, expected in (([True, True, True, True, True], 'ok'), ([False, False, False], 'broken'), (['crash', 'crash', 'crash'], 'broken'), ([True, False, True], 'flaky'), ([True, True, True, 'crash'], 'flaky'), (['crash', True], 'flaky'), ([True], 'ok'), ([False], 'broken')):
        label, left = f"a test that gives {answers}", list(answers)

        def test():
            if not left:
                t.fail(label, f"called more than {len(answers)} times / dipanggil lebih dari {len(answers)} kali")
            answer = left.pop(0) if left else True
            if answer == "crash":
                raise ZeroDivisionError("on purpose / disengaja")
            return answer

        got = t.call(label, how_reliable, test, len(answers))
        t.ok(label, got == expected, f"expected {expected!r}, got {got!r}")
        t.ok(label, not left, f"called only {len(answers) - len(left)} times instead of {len(answers)}")


def _test_counter(t):
    def ordered(value, result):
        return result == sorted(value)

    def lazy_sort(items):       # forgets the last item / lupa item terakhir
        return sorted(items[:-1]) + items[-1:]

    def rude_sort(items):       # destroys its input / merusak input-nya
        result = sorted(items)
        items.clear()
        return result if len(result) < 4 else result[::-1]

    def empty_rows(rows):       # empties the lists inside / mengosongkan list di dalamnya
        total = sum(map(sum, rows))
        for row in rows:
            row.clear()
        return total

    for label, function, rule, inputs, expected in (
            ("a function that empties the lists inside / fungsi yang mengosongkan list di dalamnya", empty_rows, lambda rows, total: total < 6, [[[1], [2]], [[3], [4]]], [[3], [4]]),
            ("abs, result == value, [3, 0, -2, -5]", abs, lambda value, result: result == value, [3, 0, -2, -5], -2),
            ("abs, result >= 0, [3, 0, -2, -5]", abs, lambda value, result: result >= 0, [3, 0, -2, -5], None),
            ("abs, no inputs / tanpa input", abs, lambda value, result: False, [], None),
            ("int crashes for 'x' / int crash untuk 'x'", int, lambda value, result: str(result) == value, ["1", "22", "x", "03"], "x"),
            ("the rule fails before the crash / rule-nya gagal sebelum crash", int, lambda value, result: str(result) == value, ["1", "03", "x"], "03"),
            ("a sort that forgets the last item / sort yang lupa item terakhir", lazy_sort, ordered, [[], [1], [1, 2], [2, 1], [3, 1, 2]], [2, 1]),
            ("a sort that empties its input / sort yang mengosongkan input-nya", rude_sort, ordered, [[2, 1], [3, 1, 2], [4, 3, 2, 1], [1]], [4, 3, 2, 1])):
        t.case(label, counterexample, (function, rule, inputs), expected)
    label = "a lot of inputs, the 33rd one is bad / banyak sekali input, yang ke-33 bermasalah"
    asked = []

    def numbers():
        for number in range(5000):
            asked.append(number)
            yield number

    got = t.call(label, lambda: counterexample(lambda number: number * number, lambda number, result: result < 1000, numbers()))
    t.ok(label, len(asked) < 5000, "it read all inputs. They can be endless: stop at the first problem / semua input dibaca. Input bisa tidak ada habisnya: berhenti di masalah pertama")
    t.ok(label, got == 32, f"expected 32, got {got!r}")


def _test_differences(t):
    def half(number):
        return number // 2

    def new_half(number):
        return int(number / 2)

    for label, old, new, inputs, expected in (
            ("int, float, ['7', '2.5', 'x']", int, float, ["7", "2.5", "x"], [("2.5", "ValueError", 2.5)]),
            ("number // 2, int(number / 2), [4, 5, 0, -4, -5, -7]", half, new_half, [4, 5, 0, -4, -5, -7], [(-5, -3, -2), (-7, -4, -3)]),
            ("the same function / fungsi yang sama", half, half, [1, "a", None], []),
            ("different errors / error yang berbeda", lambda key: {"a": 1}[key], lambda key: [1][key], ["a", "b", 0], [("a", 1, "TypeError"), ("b", "KeyError", "TypeError"), (0, "KeyError", 1)]),
            ("new crashes / new crash", lambda text: text[:1], lambda text: text[0], ["ab", ""], [("", "", "IndexError")])):
        t.case(label, differences, (old, new, inputs), expected)


def _test_shrink(t):
    rng = random.Random(6)
    many = [rng.randrange(1000) for _ in range(200)]
    for label, data, fails in (
            ("[4, 8, 1, 7, 3], sum > 10", [4, 8, 1, 7, 3], lambda numbers: sum(numbers) > 10),
            ("[1, 2, 3], always fails / selalu gagal", [1, 2, 3], lambda numbers: True),
            ("[5, 1, 5, 2], two equal ones / dua yang sama", [5, 1, 5, 2], lambda numbers: len(set(numbers)) < len(numbers)),
            ("[3, 1, 2], not sorted / tidak urut", [3, 1, 2], lambda numbers: numbers != sorted(numbers)),
            ("[1, 9], needs both / butuh keduanya", [1, 9], lambda numbers: 1 in numbers and 9 in numbers),
            ("[7, 7, 7, 1], three times 7 / tiga kali 7", [7, 7, 7, 1], lambda numbers: numbers.count(7) >= 3),
            ("[2, 1, 1, 2, 3], the 3 needs a 2 / 3 butuh 2", [2, 1, 1, 2, 3], lambda numbers: 3 in numbers and 2 in numbers),
            ("[1, 2, 4], 1 only counts without 2 / 1 hanya dihitung tanpa 2", [1, 2, 4], lambda numbers: 4 in numbers and (1 not in numbers or 2 in numbers)),
            ("[1, 2, 4], 2 only counts with 1 / 2 hanya dihitung bersama 1", [1, 2, 4], lambda numbers: 4 in numbers and (2 not in numbers or 1 in numbers)),
            ("200 numbers / angka", many, lambda numbers: sum(number > 900 for number in numbers) >= 5)):
        got = t.call(label, shrink, data, fails)
        if not isinstance(got, list):
            t.fail(label, f"expected a list, got {got!r}")
            continue
        rest = iter(data)
        t.ok(label, all(item in rest for item in got), f"{got} isn't a part of the data in the same order")
        t.ok(label, fails(list(got)), f"{got} doesn't fail any more")
        for place in range(len(got)):
            t.ok(label, not fails(got[:place] + got[place + 1:]), f"{got} still fails without {got[place]}")


def _test_first(t):
    for covers, expected in (({'login': {1, 2, 3}, 'logout': {1, 9}, 'search': {1, 4, 5, 6}, 'start': {1}}, ['search', 'login', 'logout']), ({}, []), ({'empty': set()}, []), ({'b': {1, 2}, 'a': {1, 2}}, ['a']), ({'c': {1, 2, 3, 4}, 'a': {1, 2, 5}, 'b': {3, 4, 6}}, ['c', 'a', 'b']), ({'hgd': {13, 5}, 'ahf': {10, 3, 6, 7}, 'adb': {7, 8, 10, 15, 16, 18}, 'cag': {15}, 'fde': {16, 18, 11}, 'hge': {5, 8, 14, 15, 17, 18}, 'ceb': {12}}, ['adb', 'hge', 'ahf', 'ceb', 'fde', 'hgd']), ({'hgb': {2, 4, 14, 16, 18, 19, 20, 22}, 'cbh': {3, 4, 6, 11, 20}, 'geh': {9, 6}, 'hcg': {6, 8, 11, 16, 18, 19, 22}, 'eha': {2, 4, 13, 14, 15, 18, 20, 21, 23}, 'cad': {3, 13, 16, 17, 23}, 'ade': {19, 15, 23}}, ['eha', 'hcg', 'cad', 'geh']), ({'gac': {2, 3, 4, 6, 8, 11, 13}, 'ach': {2, 4, 8, 14, 18, 19, 20, 24}, 'bga': {5, 7, 8, 10, 15, 16, 17, 18, 24}, 'geb': {24, 11}, 'dcf': {1, 6, 12, 15, 16, 17, 19, 22}, 'gdc': {5, 8, 9, 10, 12, 18, 20, 24}, 'cbd': {2, 3, 7, 8, 14, 23}}, ['bga', 'gac', 'dcf', 'ach', 'cbd', 'gdc']), ({'fcg': {24, 1, 18}, 'cfb': {10, 3, 14}, 'cdh': {1, 2, 6, 7, 11, 15, 18, 20, 22}, 'fga': {1, 22}, 'cah': {21}, 'gcd': {6, 7, 9, 11, 13, 14, 16, 17, 19}, 'ega': {2, 9, 12, 14, 15, 16, 17, 21, 24}}, ['cdh', 'ega', 'cfb', 'gcd'])):
        t.case(f"tests_first({covers})", tests_first, (covers,), expected)


def _test_way(t):
    double, minus = (lambda n: n * 2 % 100), (lambda n: max(0, n - 1))
    shop = {"add": lambda state: (min(3, state[0] + 1), state[1]), "remove": lambda state: (max(0, state[0] - 1), state[1]), "pay": lambda state: (state[0], True) if state[0] else state, "back": lambda state: state}
    for label, start, actions, broken, expected in (
            ("double or minus, from 1 to 7", 1, {"double": double, "minus": minus}, lambda n: n == 7, ["double", "double", "double", "minus"]),
            ("already broken / sudah rusak", 7, {"double": double}, lambda n: n == 7, []),
            ("impossible / tidak mungkin", 4, {"double": double}, lambda n: n % 2 == 1, None),
            ("no buttons / tanpa tombol", 1, {}, lambda n: n == 2, None),
            ("paid, but the basket is empty / sudah bayar, tapi keranjangnya kosong", (0, False), shop, lambda state: state == (0, True), ["add", "pay", "remove"]),
            ("two ways, equally short / dua cara, sama pendek", 0, {"z": lambda n: n + 1 if n < 9 else n, "b": lambda n: n + 1 if n < 9 else n}, lambda n: n == 3, ["b", "b", "b"]),
            ("two last buttons / dua tombol terakhir", (0, 0), {"b": lambda s: (min(s[0] + 1, 4), s[1]), "a": lambda s: (s[0], min(s[1] + 1, 4))}, lambda s: s in ((2, 1), (1, 2)), ["a", "a", "b"])):
        t.case(label, way_to_break, (start, actions, broken), expected)
    label = "50,000 states / state"
    got = t.call(label, way_to_break, 0, {"plus": lambda n: (n + 1) % 50000, "plus 100": lambda n: (n + 100) % 50000}, lambda n: n == 25050)
    t.ok(label, got == ["plus"] * 50 + ["plus 100"] * 250, "expected 50 times plus, then 250 times plus 100")


def _test_mutants(t):
    for code, expected in (('ok = a < b or a == 5', ['ok = a <= b or a == 5', 'ok = a < b or a != 5']), ('x = 5', []), ('', []), ('a<b', ['a<=b']), ('n >= 0 and n != 7', ['n > 0 and n != 7', 'n >= 0 and n == 7']), ('total += 1', []), ('if 1 <= n <= 9:\n    n = n > 3', ['if 1 < n <= 9:\n    n = n > 3', 'if 1 <= n < 9:\n    n = n > 3', 'if 1 <= n <= 9:\n    n = n >= 3']), ('a==b!=c', ['a!=b!=c', 'a==b==c'])):
        t.case(f"mutants({code!r})", mutants, (code,), expected)


def _test_survivors(t):
    for code, name, tests, expected in (('def passed(score):\n    return score >= 60\n', 'passed', [((80,), True), ((20,), False)], ['def passed(score):\n    return score > 60\n']), ('def passed(score):\n    return score >= 60\n', 'passed', [((60,), True), ((59,), False)], []), ('def passed(score):\n    return score >= 60\n', 'passed', [], ['def passed(score):\n    return score > 60\n']), ('def grade(score):\n    if score >= 85:\n        return "A"\n    if score >= 70 and score < 85:\n        return "B"\n    return "C"\n', 'grade', [((90,), 'A'), ((75,), 'B'), ((20,), 'C')], ['def grade(score):\n    if score > 85:\n        return "A"\n    if score >= 70 and score < 85:\n        return "B"\n    return "C"\n', 'def grade(score):\n    if score >= 85:\n        return "A"\n    if score > 70 and score < 85:\n        return "B"\n    return "C"\n', 'def grade(score):\n    if score >= 85:\n        return "A"\n    if score >= 70 and score <= 85:\n        return "B"\n    return "C"\n']), ('def grade(score):\n    if score >= 85:\n        return "A"\n    if score >= 70 and score < 85:\n        return "B"\n    return "C"\n', 'grade', [((90,), 'A'), ((75,), 'B'), ((20,), 'C'), ((85,), 'A'), ((70,), 'B')], ['def grade(score):\n    if score >= 85:\n        return "A"\n    if score >= 70 and score <= 85:\n        return "B"\n    return "C"\n']), ('def share(a, b):\n    if b == 0:\n        return 0\n    return a / b\n', 'share', [((6, 3), 2.0)], []), ('def share(a, b):\n    if b == 0:\n        return 0\n    return a / b\n', 'share', [((6, 0), 0)], []), ('def middle(a, b, c):\n    if a <= b <= c:\n        return b\n    if b < a:\n        return middle(b, a, c)\n    return middle(a, c, b)\n', 'middle', [((1, 2, 3), 2), ((3, 1, 2), 2)], ['def middle(a, b, c):\n    if a < b <= c:\n        return b\n    if b < a:\n        return middle(b, a, c)\n    return middle(a, c, b)\n', 'def middle(a, b, c):\n    if a <= b < c:\n        return b\n    if b < a:\n        return middle(b, a, c)\n    return middle(a, c, b)\n', 'def middle(a, b, c):\n    if a <= b <= c:\n        return b\n    if b <= a:\n        return middle(b, a, c)\n    return middle(a, c, b)\n']), ('def middle(a, b, c):\n    if a <= b <= c:\n        return b\n    if b < a:\n        return middle(b, a, c)\n    return middle(a, c, b)\n', 'middle', [((1, 1, 2), 1), ((5, 5, 5), 5)], ['def middle(a, b, c):\n    if a <= b <= c:\n        return b\n    if b <= a:\n        return middle(b, a, c)\n    return middle(a, c, b)\n']), ('def two():\n    return 2\n', 'two', [((), 2)], [])):
        t.case(f"survivors({code!r}, {name!r}, {tests})", survivors, (code, name, tests), expected)


if __name__ == "__main__":
    if "--hunt" in sys.argv:
        show_hunt()
        raise SystemExit
    _check_all("Topic 83", [
        (edges, _test_edges, (), ()),
        (every_combination, _test_combination, (), ()),
        (how_reliable, _test_reliable, (), ()),
        (counterexample, _test_counter, (), ()),
        (differences, _test_differences, (), ()),
        (shrink, _test_shrink, (), ()),
        (tests_first, _test_first, (), ()),
        (way_to_break, _test_way, (), ()),
        (mutants, _test_mutants, (), ()),
        (survivors, _test_survivors, (), ()),
    ])
