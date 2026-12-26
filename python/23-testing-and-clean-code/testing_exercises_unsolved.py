"""
Topic 23 - Testing & Clean Code Exercises (UNSOLVED)
Topik 23 - Latihan Testing & Kode yang Rapi (BELUM DIKERJAKAN)
==============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python testing_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python testing_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

This topic is different / Topik ini berbeda:
    EN: In Exercise 2, 3, 4 and 9 YOU write the tests. The checker gives your test a correct
        function and several broken ones. Your test must accept the correct one and catch
        every broken one.
    ID: Di Soal 2, 3, 4, dan 9, KAMU yang menulis test-nya. Checker memberi test-mu satu
        fungsi yang benar dan beberapa yang rusak. Test-mu harus menerima yang benar dan
        menangkap semua yang rusak.

Rules / Aturan:
    - Only use Topic 01-23 material. / Hanya pakai materi Topik 01-23.
    - Don't rename anything and don't edit the checker.
      Jangan ganti nama apa pun dan jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as testing_exercises_solved.py.
Simpan jawabanmu sebagai testing_exercises_solved.py.
"""

import unittest

# EN: Prices of the campus cinema (Exercise 7). / ID: Harga bioskop kampus (Soal 7).
NORMAL_PRICE = 40000
CHILD_PRICE = 25000
STUDENT_DISCOUNT = 0.20
WEEKEND_EXTRA = 10000
CHILD_AGE = 12


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def works(func, args, expected):
    """
    Exercise 1 / Soal 1: One test for any function.
    EN: args is a tuple. Return True if func(*args) returns exactly `expected`, otherwise False.
        If func crashes with any Exception, return False too: your test must not crash.
    ID: args adalah tuple. Kembalikan True kalau func(*args) menghasilkan tepat `expected`,
        selain itu False. Kalau func crash dengan Exception apa pun, kembalikan False juga:
        test-mu tidak boleh ikut crash.
    Examples / Contoh:
        works(len, ("abc",), 3)   -> True
        works(len, ("abc",), 4)   -> False
        works(int, ("abc",), 0)   -> False     (int("abc") crashes)
    """
    pass


def check_is_passing(func):
    """
    Exercise 2 / Soal 2: Test a border.
    EN: func(score) should return True for a score of 65 or more, otherwise False. Return True if
        func does that, and False if you find a mistake. Use works() with several scores: which
        ones are the edges? Scores can have decimals.
    ID: func(score) harusnya mengembalikan True untuk nilai 65 atau lebih, selain itu False.
        Kembalikan True kalau func melakukannya, dan False kalau kamu menemukan kesalahan. Pakai
        works() dengan beberapa nilai: mana tepinya? Nilai bisa desimal.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def check_average(func):
    """
    Exercise 3 / Soal 3: Test a function that gets a list.
    EN: func(scores) should return the average of a list, rounded to 2 decimals, and 0.0 for an
        empty list. Return True if func is right, False if it is broken. Think about: empty,
        one item, a result with many decimals, negative numbers, zeros.
    ID: func(scores) harusnya mengembalikan rata-rata list, dibulatkan 2 desimal, dan 0.0 untuk
        list kosong. Kembalikan True kalau func benar, False kalau rusak. Pikirkan: kosong, satu
        item, hasil dengan banyak desimal, angka negatif, nol.
    """
    pass


def check_initials(func):
    """
    Exercise 4 / Soal 4: Test a function that gets text.
    EN: func(name) should return the first letter of every word, as capitals: "ani wijaya" -> "AW".
        It must also work with extra spaces, and "" gives "". Return True if func is right, False
        if it is broken.
    ID: func(name) harusnya mengembalikan huruf pertama setiap kata, dengan huruf besar:
        "ani wijaya" -> "AW". Harus tetap benar kalau ada spasi berlebih, dan "" menghasilkan "".
        Kembalikan True kalau func benar, False kalau rusak.
    """
    pass


def raises(func, args, error_type):
    """
    Exercise 5 / Soal 5: The right behaviour is an error.
    EN: Return True only if func(*args) raises an error of error_type (e.g. ValueError). A normal
        result or another kind of error gives False.
    ID: Kembalikan True hanya kalau func(*args) melempar error berjenis error_type (misalnya
        ValueError). Hasil normal atau error jenis lain menghasilkan False.
    Examples / Contoh:
        raises(int, ("abc",), ValueError)   -> True
        raises(int, ("12",), ValueError)    -> False
        raises(int, ([],), ValueError)      -> False     (that is a TypeError)
    """
    pass


def parse_line(line):
    """
    Exercise 6 / Soal 6: Code that survives bad data.
    EN: line should look like "Ani Wijaya, 88". Return a tuple (name, score) with the spaces
        around the name removed and score as int. Return None for every broken line: no comma,
        more than one comma, an empty name, a score that is not a whole number or not 0-100.
        Use guard clauses.
    ID: line harusnya berbentuk "Ani Wijaya, 88". Kembalikan tuple (nama, nilai) dengan spasi di
        pinggir nama dibuang dan nilai berupa int. Kembalikan None untuk setiap baris rusak: tidak
        ada koma, lebih dari satu koma, nama kosong, nilai yang bukan bilangan bulat atau di luar
        0-100. Pakai guard clause.
    Examples / Contoh:
        parse_line(" Ani Wijaya , 88 ")   -> ('Ani Wijaya', 88)
        parse_line("Ani Wijaya")          -> None
        parse_line("Ani, 8x")             -> None
    """
    pass


def old_ticket_price(age, is_student, is_weekend):
    """EN: Given: ugly, but correct. / ID: Sudah jadi: jelek, tapi benar."""
    if age < 12:
        if is_weekend:
            return 25000 + 10000
        else:
            return 25000
    else:
        if is_student:
            if is_weekend:
                return 40000 - 40000 * 0.20 + 10000
            else:
                return 40000 - 40000 * 0.20
        else:
            if is_weekend:
                return 40000 + 10000
            else:
                return 40000


def ticket_price(age, is_student, is_weekend):
    """
    Exercise 7 / Soal 7: Refactor.
    EN: Do exactly the same as old_ticket_price(), but clean: use the constants at the top of the
        file (no numbers in your code), calculate the weekend extra in ONE place, and use at most
        3 times `if`. Children never get the student discount.
    ID: Lakukan persis sama dengan old_ticket_price(), tapi rapi: pakai konstanta di atas file
        (tidak ada angka di kodemu), hitung tambahan akhir pekan di SATU tempat, dan pakai `if`
        maksimal 3 kali. Anak-anak tidak pernah mendapat diskon mahasiswa.
    """
    pass


def summary_line(names, scores, passing):
    """
    Exercise 8 / Soal 8: Labels are data too.
    EN: Return one line of text. EVERY number in it must come from the parameters:
        "<passed> of <all> students passed (minimum <passing>), best: <name> <score>"
        The best is the first student with the highest score. No students -> "No students".
        1 student -> the word is "student", not "students".
    ID: Kembalikan satu baris teks. SEMUA angka di dalamnya harus berasal dari parameter (format
        di atas). Yang terbaik adalah mahasiswa pertama dengan nilai tertinggi. Tidak ada
        mahasiswa -> "No students". 1 mahasiswa -> katanya "student", bukan "students".
    Examples / Contoh:
        summary_line(["Ani", "Budi", "Citra"], [88, 60, 95], 65)
            -> '2 of 3 students passed (minimum 65), best: Citra 95'
        summary_line(["Ani"], [50], 60)
            -> '0 of 1 student passed (minimum 60), best: Ani 50'
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def shipping_cost(weight):
    """
    EN: Given, used by Exercise 9: up to 1 kg costs 10000, every extra kg (or part of it) 5000.
        0 or less raises a ValueError.
    ID: Sudah jadi, dipakai Soal 9: sampai 1 kg biayanya 10000, setiap kg tambahan (atau
        sebagiannya) 5000. 0 atau kurang melempar ValueError.
        shipping_cost(1) -> 10000     shipping_cost(1.2) -> 15000     shipping_cost(3) -> 20000
    """
    if weight <= 0:
        raise ValueError("Weight must be above 0.")
    extra = weight - 1
    cost = 10000
    while extra > 0:
        cost += 5000
        extra -= 1
    return cost


class TestShippingCost(unittest.TestCase):
    """
    Exercise 9 / Soal 9 (Challenge): A real test class.
    EN: Write at least 4 test methods (names start with test_) for shipping_cost(). Use
        self.assertEqual and self.assertRaises. The checker swaps shipping_cost() with broken
        versions: at least one of your tests must fail for each of them. Call shipping_cost()
        INSIDE the test methods. (Delete `pass` when you add the first method.)
    ID: Tulis minimal 4 method test (namanya diawali test_) untuk shipping_cost(). Pakai
        self.assertEqual dan self.assertRaises. Checker menukar shipping_cost() dengan versi yang
        rusak: minimal satu test-mu harus gagal untuk setiap versi itu. Panggil shipping_cost() DI
        DALAM method test. (Hapus `pass` saat kamu menambah method pertama.)
    """
    pass


def first_difference(old, new, inputs):
    """
    Exercise 10 / Soal 10 (Challenge): Did my refactoring break something?
    EN: old and new are functions, inputs is a list of argument tuples. Return the first tuple for
        which the two behave differently, or None if they always agree. A crash is behaviour too:
        two crashes with the same error type are equal, a crash and a result are different.
        Tip: write a small function that turns one call into a value you can compare.
    ID: old dan new adalah fungsi, inputs adalah list berisi tuple argumen. Kembalikan tuple pertama
        yang membuat keduanya berperilaku berbeda, atau None kalau selalu sama. Crash juga
        perilaku: dua crash dengan jenis error yang sama dianggap sama, crash dan hasil normal
        dianggap berbeda.
        Tips: tulis fungsi kecil yang mengubah satu panggilan menjadi nilai yang bisa dibandingkan.
    Examples / Contoh:
        first_difference(max, min, [(3, 3), (1, 2), (5, 4)])   -> (1, 2)
        first_difference(int, float, [("7",), ("x",)])         -> None     (7 == 7.0, both ValueError)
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


def _good_average(scores):
    return round(sum(scores) / len(scores), 2) if scores else 0.0


def _good_initials(name):
    return "".join(word[0] for word in name.split()).upper()


def _split_space(name):
    return "".join(word[0] for word in name.split(" ")).upper()


def _judge(test, good, broken):
    """good: correct functions. broken: list of (what is wrong, function)."""
    def run(t):
        for func in good:
            label = f"{test.__name__}(a correct function)"
            t.ok(label, t.call(label, test, func) is True, "your test must return True for a correct function")
        for text, func in broken:
            label = f"{test.__name__}(a broken function)"
            t.ok(label, t.call(label, test, func) is False, f"you did not catch this bug: {text}")
    return run


def _test_ticket(t):
    for age in (0, 11, 12, 13, 40):
        for student in (True, False):
            for weekend in (True, False):
                args = (age, student, weekend)
                t.case(f"ticket_price{args}", ticket_price, args, old_ticket_price(*args))
    if t.problem is None:
        nodes = list(ast.walk(_tree(ticket_price) or ast.Module([], [])))
        numbers = [node.value for node in nodes if isinstance(node, ast.Constant) and _is_number(node.value)]
        t.ok("your code", not numbers, f"these numbers should be constants: {numbers}")
        ifs = len([node for node in nodes if isinstance(node, (ast.If, ast.IfExp))])
        t.ok("your code", ifs <= 3, f"you use `if` {ifs} times, 3 is enough")


def _run_suite():
    result = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(TestShippingCost).run(result)
    return result


def _test_test_class(t):
    global shipping_cost
    real = shipping_cost

    def variant(limit=1, first=10000, step=5000, whole=False, check=True, zero=True):
        def broken(weight):
            if check and (weight <= 0 if zero else weight < 0):
                raise ValueError("Weight must be above 0.")
            extra, cost = weight - limit, first
            while (extra >= 1 if whole else extra > 0):
                cost += step
                extra -= 1
            return cost
        return broken

    broken = [("exactly 1 kg is too expensive", variant(limit=0.99)), ("part of a kg is free", variant(whole=True)),
              ("no error for a negative weight", variant(check=False)), ("no error for 0", variant(zero=False)),
              ("every extra kg costs 4000", variant(step=4000)), ("the first kg costs 9000", variant(first=9000)),
              ("always 10000", lambda weight: 10000 if weight > 0 else real(weight))]
    label = "your tests with the correct shipping_cost()"
    t.current = label
    result = _run_suite()
    t.ok(label, result.testsRun >= 4, f"write at least 4 test methods, found {result.testsRun}")
    t.ok(label, result.wasSuccessful(), "all your tests must pass for the correct function")
    try:
        for text, func in broken:
            shipping_cost = func
            t.ok("your tests with a broken shipping_cost()", not _run_suite().wasSuccessful(), f"you did not catch this bug: {text}")
    finally:
        shipping_cost = real


if __name__ == "__main__":
    _check_all("Topic 23 - Testing & Clean Code Exercises", [
        (works, _cases(works, "works", [((len, ("abc",), 3), True), ((len, ("abc",), 4), False), ((int, ("abc",), 0), False),
                                        ((max, (3, 9), 9), True), ((len, (5,), 1), False)]), (), ()),
        (check_is_passing, _judge(check_is_passing, [lambda s: s >= 65, lambda s: not s < 65], [
            ("65 itself does not pass", lambda s: s > 65), ("64 passes", lambda s: s >= 64), ("64.9 passes", lambda s: round(s) >= 65),
            ("everything passes", lambda s: True), ("nothing passes", lambda s: False), ("it is the wrong way around", lambda s: s < 65),
            ("only exactly 65 passes", lambda s: s == 65)]), ("works",), ()),
        (check_average, _judge(check_average, [_good_average, lambda s: round(sum(s) / max(len(s), 1), 2)], [
            ("it crashes for an empty list", lambda s: round(sum(s) / len(s), 2)), ("it is not rounded", lambda s: sum(s) / len(s) if s else 0.0),
            ("it cuts off the decimals", lambda s: sum(s) // len(s) if s else 0.0), ("it ignores zeros",
             lambda s: _good_average([x for x in s if x != 0])), ("it ignores negative numbers", lambda s: _good_average([max(x, 0) for x in s])),
            ("it divides by the wrong number", lambda s: round(sum(s) / (len(s) + 1), 2) if s else 0.0),
            ("it returns None for an empty list", lambda s: _good_average(s) if s else None),
            ("it only looks at the first two", lambda s: _good_average(s[:2]))]), ("works",), ()),
        (check_initials, _judge(check_initials, [_good_initials], [
            ("it crashes for a double space", _split_space), ("it crashes for spaces around the name",
             lambda n: _split_space(n.replace("  ", " ")) if n.strip() else ""),
            ("the letters are not capitals", lambda n: "".join(w[0] for w in n.split())),
            ("it only takes the first two words", lambda n: _good_initials(n)[:2]), ("it returns None for an empty name",
             lambda n: _good_initials(n) if n else None), ("it crashes when there are only spaces",
             lambda n: _good_initials(n) if n.strip() or n == "" else n.split()[0]),
            ("one word gives an empty text", lambda n: _good_initials(n) if len(n.split()) > 1 else "")]), ("works",), ()),
        (raises, _cases(raises, "raises", [((int, ("abc",), ValueError), True), ((int, ("12",), ValueError), False),
                                           ((int, ([],), ValueError), False), ((max, ([],), ValueError), True),
                                           (({"a": 1}.__getitem__, ("b",), KeyError), True)]), (), ()),
        (parse_line, _cases(parse_line, "parse_line", [
            ((" Ani Wijaya , 88 ",), ("Ani Wijaya", 88)), (("Budi,0",), ("Budi", 0)), (("Budi,100",), ("Budi", 100)), (("Ani Wijaya",), None),
            (("Ani, 8x",), None), (("Ani, 88, 90",), None), ((" , 88",), None), (("Ani, 101",), None), (("Ani, -1",), None), (("Ani,",), None),
            (("",), None), (("Ani, 88.5",), None)]), (), ()),
        (ticket_price, _test_ticket, (), ()),
        (summary_line, _cases(summary_line, "summary_line", [
            ((["Ani", "Budi", "Citra"], [88, 60, 95], 65), '2 of 3 students passed (minimum 65), best: Citra 95'),
            ((["Ani"], [50], 60), '0 of 1 student passed (minimum 60), best: Ani 50'), (([], [], 65), "No students"),
            ((["Eka", "Dimas"], [70, 70], 70), '2 of 2 students passed (minimum 70), best: Eka 70')]), (), ()),
        (TestShippingCost, _test_test_class, ("assertEqual", "assertRaises"), ()),
        (first_difference, _cases(first_difference, "first_difference", [
            ((max, min, [(3, 3), (1, 2), (5, 4)]), (1, 2)), ((int, float, [("7",), ("x",)]), None), ((int, float, [("7",), ("7.5",)]), ("7.5",)),
            ((len, str, []), None), ((int, len, [([],)]), ([],)), ((max, len, [([],), ([0],)]), ([],))]), (), ()),
    ])
