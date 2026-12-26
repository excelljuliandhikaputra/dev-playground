"""
Topic 55 - Discrete Math Exercises (UNSOLVED)
Topik 55 - Latihan Matematika Diskrit (BELUM DIKERJAKAN)
========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python discrete_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python discrete_exercises_solved.py --secret     sends a secret message (Exercises 4-6)
                    python discrete_exercises_solved.py --puzzle     finds out who is lying (Exercise 10)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python discrete_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python discrete_exercises_solved.py --secret     mengirim pesan rahasia (Soal 4-6)
                     python discrete_exercises_solved.py --puzzle     mencari tahu siapa yang berbohong (Soal 10)

Rules / Aturan:
    - Only use the standard library and Topic 01-12 and 55 material. / Hanya pakai library standar dan materi
      Topik 01-12 dan 55.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - The numbers in some tests are huge. If your answer takes too long, look for a shorter way, not for a
      faster computer. Angka di beberapa tes sangat besar. Kalau jawabanmu terlalu lama, cari jalan yang lebih
      pendek, bukan komputer yang lebih cepat.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as discrete_exercises_solved.py. / Simpan jawabanmu sebagai discrete_exercises_solved.py.
"""

import math
import random
import sys
from itertools import combinations, product


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def counterexample(formula, count):
    """
    Exercise 1 / Soal 1: One case is enough to destroy a claim.
    EN: formula is a function that takes `count` values (True or False) and returns True or False. Return the
        first line of the truth table, as a tuple, for which the formula is False. If it is always True (a
        tautology), return None. The order of the lines: all False first, and the last value changes the
        fastest.
    ID: formula adalah fungsi yang menerima `count` nilai (True atau False) dan mengembalikan True atau False.
        Kembalikan baris pertama tabel kebenaran, sebagai tuple, yang membuat formula bernilai False. Kalau
        selalu True (tautologi), kembalikan None. Urutan barisnya: semua False dulu, dan nilai terakhir
        berubah paling cepat.
    Example / Contoh: counterexample(lambda a, b: a or not b, 2)   -> (False, True)
    """
    pass


def relation_kind(pairs, items):
    """
    Exercise 2 / Soal 2: What kind of relation is it?
    EN: pairs is a set of tuples (a, b), meaning "a is related to b". items is the set of all things. Return
        the set of the words that are true:
            "reflexive"        every a is related to itself              "symmetric"     if (a, b) is in it,
                               then (b, a), too
            "antisymmetric"    (a, b) and (b, a) only if a == b          "transitive"    if (a, b) and (b, c)
                               are in it, then (a, c), too
    ID: pairs adalah set berisi tuple (a, b), artinya "a berelasi dengan b". items adalah set berisi semua
        anggotanya. Kembalikan set berisi kata-kata yang benar:
            "reflexive"        setiap a berelasi dengan dirinya sendiri  "symmetric"     kalau (a, b) ada,
                               maka (b, a) juga ada
            "antisymmetric"    (a, b) dan (b, a) hanya kalau a == b      "transitive"    kalau (a, b) dan (b,
                               c) ada, maka (a, c) juga ada
    """
    pass


def count_divisible(limit, divisors):
    """
    Exercise 3 / Soal 3: Count without counting.
    EN: How many of the numbers 1, 2, ..., limit are divisible by at least one of the divisors? limit can be
        10 ** 15, so a loop over all numbers never ends. Use inclusion-exclusion: add the numbers for every
        single divisor, subtract them for every pair, add them for every group of three, ...
    ID: Berapa banyak dari bilangan 1, 2, ..., limit yang habis dibagi minimal satu dari divisors? limit bisa
        10 ** 15, jadi loop untuk semua bilangan tidak akan selesai. Pakai inklusi-eksklusi: jumlahkan untuk
        setiap pembagi, kurangi untuk setiap pasangan, tambahkan untuk setiap kelompok tiga, ...
    Example / Contoh: count_divisible(10, [2, 3])   -> 7   (2, 3, 4, 6, 8, 9, 10)      count_divisible(12, [4,
        6])
        -> 4   (4, 6, 8, 12)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def bezout(a, b):
    """
    Exercise 4 / Soal 4: The oldest algorithm that is still in use.
    EN: a and b are whole numbers >= 0, not both 0. Return a tuple (g, x, y): g is the greatest common
        divisor, and a * x + b * y == g (x or y can be negative; every correct pair counts). Don't use
        math.gcd.
    ID: a dan b adalah bilangan bulat >= 0, tidak keduanya 0. Kembalikan tuple (g, x, y): g adalah faktor
        persekutuan terbesar, dan a * x + b * y == g (x atau y boleh negatif; setiap pasangan yang benar
        diterima). Jangan pakai math.gcd.
    Example / Contoh: bezout(12, 18)   -> (6, -1, 1)   because 12 * -1 + 18 * 1 == 6
    """
    pass


def power_mod(base, exponent, modulus):
    """
    Exercise 5 / Soal 5: A number with a million digits, and nobody writes it down.
    EN: Return (base ** exponent) % modulus without pow. The exponent can have 30 digits, so you need the
        trick with the squares: base ** 10 == (base ** 2) ** 5, and base ** 5 == base * base ** 4. Take %
        modulus after every multiplication, then all numbers stay small.
    ID: Kembalikan (base ** exponent) % modulus tanpa pow. Eksponennya bisa 30 digit, jadi kamu butuh trik
        kuadrat: base ** 10 == (base ** 2) ** 5, dan base ** 5 == base * base ** 4. Ambil % modulus setelah
        setiap perkalian, supaya semua angkanya tetap kecil.
    """
    pass


def make_keys(p, q, e):
    """
    Exercise 6 / Soal 6: The lock that everybody may see (RSA).
    EN: p and q are two different primes. Return (n, d) with n = p * q, and d the smallest positive number
        with (e * d) % ((p - 1) * (q - 1)) == 1. Everybody may know n and e: with them, a message becomes
        power_mod(message, e, n). Only d turns it back. Use bezout. If there is no such d, raise a ValueError.
    ID: p dan q adalah dua bilangan prima yang berbeda. Kembalikan (n, d) dengan n = p * q, dan d adalah
        bilangan positif terkecil dengan (e * d) % ((p - 1) * (q - 1)) == 1. Semua orang boleh tahu n dan e:
        dengan keduanya, sebuah pesan menjadi power_mod(message, e, n). Hanya d yang bisa mengembalikannya.
        Pakai bezout. Kalau d seperti itu tidak ada, hasilkan ValueError.
    Example / Contoh: make_keys(3, 11, 7)   -> (33, 3)
    """
    pass


def groups_of(pairs, items):
    """
    Exercise 7 / Soal 7: The friend of my friend belongs to my group.
    EN: items is a list, pairs a list of tuples (a, b): both belong to the same group. If a and b are in one
        group, and b and c, too, then all three are. Return all groups as a list of sorted lists, sorted by
        their first item. Items without a pair are a group of their own. Some tests have 50000 items.
    ID: items adalah list, pairs adalah list berisi tuple (a, b): keduanya termasuk kelompok yang sama. Kalau
        a dan b satu kelompok, dan b dan c juga, maka ketiganya satu kelompok. Kembalikan semua kelompok
        sebagai list berisi list yang terurut, diurutkan berdasarkan anggota pertamanya. Anggota tanpa
        pasangan menjadi kelompok sendiri. Beberapa tes punya 50000 anggota.
    Example / Contoh: groups_of([(1, 2), (5, 2)], [1, 2, 3, 4, 5])   -> [[1, 2, 5], [3], [4]]
    """
    pass


def kth_order(items, k):
    """
    Exercise 8 / Soal 8: The page of a book that is too long to write.
    EN: Imagine a book with all orders of the items (all different), sorted like in a dictionary: [1, 2, 3],
        [1, 3, 2], [2, 1, 3], ... Return number k (from 0) as a list. 20 items have 2432902008176640000
        orders, so don't create them. How many orders begin with the first item?
    ID: Bayangkan sebuah buku berisi semua urutan dari items (semuanya berbeda), terurut seperti di kamus: [1,
        2, 3], [1, 3, 2], [2, 1, 3], ... Kembalikan nomor k (dari 0) sebagai list. 20 item punya
        2432902008176640000 urutan, jadi jangan membuat semuanya. Berapa urutan yang diawali item pertama?
    Example / Contoh: kth_order(["a", "b", "c"], 3)   -> ["b", "c", "a"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def color_map(neighbors):
    """
    Exercise 9 / Soal 9 (Challenge): As few colors as possible.
    EN: neighbors: name -> list of the names beside it (always in both directions). Give every name a color 0,
        1, 2, ..., so that neighbors never have the same color, and use as few colors as possible. Return a
        dict name -> color; every best solution counts. The maps have up to 12 names.
    ID: neighbors: nama -> list berisi nama-nama di sebelahnya (selalu dua arah). Beri setiap nama warna 0, 1,
        2, ..., sehingga tetangga tidak pernah punya warna yang sama, dan pakai warna sesedikit mungkin.
        Kembalikan dict nama -> warna; setiap solusi terbaik diterima. Petanya berisi maksimal 12 nama.
    """
    pass


def solve(clauses):
    """
    Exercise 10 / Soal 10 (Challenge): One program for a thousand puzzles.
    EN: The variables are 1, 2, 3, ... A clause is a list like [1, -3], meaning "1 is True or 3 is False".
        Find values for which every clause is true. Return a dict variable -> True or False with all variables
        of the clauses, or None if it is impossible. Every solution counts. With 40 variables there are 2 **
        40 cases, so trying all of them never ends. If only one possibility is left in a clause, you already
        know that it must be true.
    ID: Variabelnya 1, 2, 3, ... Sebuah klausa adalah list seperti [1, -3], artinya "1 bernilai True atau 3
        bernilai False". Cari nilai yang membuat semua klausa benar. Kembalikan dict variabel -> True atau
        False berisi semua variabel yang ada di klausa, atau None kalau mustahil. Setiap solusi diterima.
        Dengan 40 variabel ada 2 ** 40 kemungkinan, jadi mencoba semuanya tidak akan selesai. Kalau di sebuah
        klausa hanya tersisa satu kemungkinan, kamu sudah tahu bahwa itu harus benar.
    Example / Contoh: solve([[1, 2], [-1]])   -> {1: False, 2: True}      solve([[1], [-1]])   -> None
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def secret():
    """Lock and unlock a message with your keys. / Kunci dan buka sebuah pesan dengan kuncimu."""
    e = 65537
    n, d = make_keys(2 ** 127 - 1, 2 ** 521 - 1, e)
    text = input("Your message / Pesanmu: ")[:60] or "Halo"
    number = int.from_bytes(text.encode("utf-8"), "big")
    if number >= n:
        print("Too long, sorry. / Terlalu panjang, maaf.")
        return
    locked = power_mod(number, e, n)
    print(f"\nEverybody may see this / Semua orang boleh melihat ini:\n  {locked}")
    opened = power_mod(locked, d, n)
    print(f"\nOnly your secret d opens it / Hanya d rahasiamu yang membukanya:\n  {opened.to_bytes((opened.bit_length() + 7) // 8, 'big').decode('utf-8')}")
    print("\nThis shows the idea. Real programs use a tested library, never their own RSA.\nIni menunjukkan idenya. Program sungguhan memakai library yang sudah teruji, bukan RSA buatan sendiri.")


def puzzle():
    """Some of the three always lie, the others never do. / Sebagian dari ketiganya selalu berbohong, sisanya
    tidak pernah."""
    names = {1: "Ani", 2: "Budi", 3: "Citra"}
    print('Ani: "Budi is lying / Budi berbohong."\nBudi: "Ani and Citra are both lying / Ani dan Citra sama-sama berbohong."\nCitra: "Budi tells the truth / Budi jujur."\n')
    # 1 = Ani tells the truth, ... Her sentence is true exactly if she tells the truth. / Kalimatnya benar
    # tepat kalau ia jujur.
    clauses = [[-1, -2], [1, 2], [-2, -1], [-2, -3], [2, 1, 3], [-3, 2], [3, -2]]
    print(f"clauses / klausa: {clauses}\n")
    for number, honest in sorted(solve(clauses).items()):
        print(f"{names[number]}: {'tells the truth / jujur' if honest else 'is lying / berbohong'}")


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


def _test_counter(t):
    for text, formula, count in (("a or not b", lambda a, b: a or not b, 2), ("not (a and b) == (not a or not b)", lambda a, b: (not (a and b)) == (not a or not b), 2), ("a", lambda a: a, 1), ("a or not a", lambda a: a or not a, 1), ("not (a and b and not c)", lambda a, b, c: not (a and b and not c), 3), ("not (a and not b)", lambda a, b, c: not (a and not b), 3), ("a -> (b -> a)", lambda a, b: not a or (not b or a), 2), ("not d or a", lambda a, b, c, d: not d or a, 4)):
        expected = next((values for values in product([False, True], repeat=count) if not formula(*values)), None)
        t.case(f"counterexample({text}, {count})", counterexample, (formula, count), expected)


def _test_kind(t):
    small = {1, 2, 3}
    for name, pairs, items in (("equal", {(1, 1), (2, 2), (3, 3)}, small), ("smaller", {(1, 2), (1, 3), (2, 3)}, small), ("smaller or equal", {(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)}, small), ("beside", {(1, 2), (2, 1), (2, 3), (3, 2)}, small), ("nothing", set(), small), ("1 and 2 are the same", {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)}, small),
                               ("almost reflexive", {(1, 1), (2, 2)}, small), ("a circle", {(1, 2), (2, 3), (3, 1)}, small), ("divides", {(a, b) for a in range(1, 9) for b in range(1, 9) if b % a == 0}, set(range(1, 9))), ("mixed", {(1, 2), (2, 1), (1, 3)}, small), ("empty", set(), set())):
        words = {"reflexive": {(a, a) for a in items} <= pairs, "symmetric": {(b, a) for a, b in pairs} == pairs, "antisymmetric": not any(a != b and (b, a) in pairs for a, b in pairs), "transitive": {(a, d) for a, b in pairs for c, d in pairs if b == c} <= pairs}
        t.case(f"relation_kind({sorted(pairs) if len(pairs) < 8 else name}, {items})", relation_kind, (pairs, items), {word for word, right in words.items() if right})


def _test_divisible(t):
    for limit, divisors in ((10, [2, 3]), (12, [4, 6]), (100, [7]), (100, [2, 4, 8]), (1000, [6, 10, 15]), (5, [9]), (720, [2, 3, 5, 7]), (300, [12, 18, 8, 9]), (50, [5, 5])):
        t.case(f"count_divisible({limit}, {divisors})", count_divisible, (limit, divisors), sum(any(number % divisor == 0 for divisor in divisors) for number in range(1, limit + 1)))
    t.case("count_divisible(10 ** 15, [2, 3, 5])", count_divisible, (10 ** 15, [2, 3, 5]), 733333333333334)
    t.case("count_divisible(10 ** 15, [6, 10, 14, 21])", count_divisible, (10 ** 15, [6, 10, 14, 21]), 295238095238095)


def _test_bezout(t):
    rng = random.Random(4)
    for a, b in ((12, 18), (18, 12), (7, 0), (0, 5), (1, 1), (17, 5), (240, 46), (13, 13), (rng.getrandbits(400), rng.getrandbits(380)), (6 * rng.getrandbits(90), 4 * rng.getrandbits(95))):
        label = f"bezout({a}, {b})" if a < 10 ** 6 else "bezout(two huge numbers)"
        got = t.call(label, bezout, a, b)
        t.ok(label, isinstance(got, tuple) and len(got) == 3, f"expected a tuple (g, x, y), got {got!r}")
        if t.problem:
            return
        g, x, y = got
        t.ok(label, g == math.gcd(a, b), f"the greatest common divisor is {math.gcd(a, b)}, got {g}")
        t.ok(label, a * x + b * y == g, f"{a} * {x} + {b} * {y} is {a * x + b * y}, not {g}" if a < 10 ** 6 else "a * x + b * y isn't g")


def _test_power(t):
    for base, exponent, modulus in ((2, 10, 1000), (3, 0, 7), (5, 1, 3), (7, 5, 1), (0, 5, 9), (12, 13, 100), (2, 10 ** 18, 10 ** 9 + 7), (123456789, 987654321987654321987654321, 998244353), (10 ** 40, 3, 10 ** 20 + 39), (4, 0, 1), (9, 6, 11)):
        t.case(f"power_mod({base}, {exponent}, {modulus})", power_mod, (base, exponent, modulus), pow(base, exponent, modulus))


def _test_keys(t):
    for p, q, e in ((3, 11, 7), (61, 53, 17), (5, 7, 5), (101, 113, 3533), (2 ** 89 - 1, 2 ** 107 - 1, 65537), (17, 11, 7)):
        circle = (p - 1) * (q - 1)
        t.case(f"make_keys({p}, {q}, {e})", make_keys, (p, q, e), (p * q, pow(e, -1, circle)))
    for p, q, e in ((3, 11, 5), (61, 53, 6)):
        label = f"make_keys({p}, {q}, {e})"
        try:
            got = t.call(label, make_keys, p, q, e)
        except ValueError:
            continue
        t.fail(label, f"no d exists, because {e} and {(p - 1) * (q - 1)} have a common divisor. Expected a ValueError, got {got!r}")


def _test_groups(t):
    for pairs, items in (([(1, 2), (5, 2)], [1, 2, 3, 4, 5]), ([], [3, 1, 2]), ([], []), ([("b", "a"), ("d", "c"), ("a", "c")], ["e", "d", "c", "b", "a"]), ([(1, 1), (4, 2), (2, 4)], [4, 1, 2])):
        t.case(f"groups_of({pairs}, {items})", groups_of, (pairs, items), _plain_groups(pairs, items))
    rng = random.Random(8)
    for name, count, pairs in (("a chain of 50000", 50000, [(number, number + 1) for number in range(49999)]), ("50000 in random pairs", 50000, [(rng.randrange(50000), rng.randrange(50000)) for _ in range(20000)]), ("50000 around number 0", 50000, [(0, number) for number in range(2, 50000, 2)])):
        items = list(range(count))
        rng.shuffle(items)
        rng.shuffle(pairs)
        t.case(f"groups_of(pairs, items)   ({name})", groups_of, (pairs, items), _plain_groups(pairs, items))


def _plain_groups(pairs, items):
    """Union-find: every item points to a boss."""
    boss = {item: item for item in items}

    def top(item):
        while boss[item] != item:
            boss[item] = boss[boss[item]]
            item = boss[item]
        return item
    for a, b in pairs:
        boss[top(a)] = top(b)
    groups = {}
    for item in sorted(items):
        groups.setdefault(top(item), []).append(item)
    return sorted(groups.values())


def _test_order(t):
    from itertools import permutations
    for items in (["a", "b", "c"], [3, 1, 2, 4], ["x"]):
        for k, order in enumerate(permutations(sorted(items))):
            t.case(f"kth_order({items}, {k})", kth_order, (items, k), list(order))
    everybody = list(range(1, 21))
    t.case("kth_order(1 to 20, 0)", kth_order, (everybody, 0), everybody)
    t.case("kth_order(1 to 20, the last one)", kth_order, (everybody, math.factorial(20) - 1), everybody[::-1])
    t.case("kth_order(1 to 20, 10 ** 18)", kth_order, (everybody, 10 ** 18), [9, 5, 4, 11, 17, 8, 14, 7, 18, 10, 19, 13, 3, 6, 20, 2, 15, 16, 1, 12])


def _test_colors(t):
    def both(edges, alone=()):
        result = {name: [] for name in alone}
        for a, b in edges:
            result.setdefault(a, []).append(b)
            result.setdefault(b, []).append(a)
        return result
    java = both([("Banten", "Jakarta"), ("Banten", "Jawa Barat"), ("Jakarta", "Jawa Barat"), ("Jawa Barat", "Jawa Tengah"), ("Jawa Tengah", "Yogyakarta"), ("Jawa Tengah", "Jawa Timur")])
    crown = both([(f"a{i}", f"b{j}") for i in range(5) for j in range(5) if i != j])
    crown = {name: crown[name] for i in range(5) for name in (f"a{i}", f"b{i}")}      # a trap for "always take the first free color"
    rows = both([(f"{one}{i}", f"{two}{j}") for one, two in ("ab", "ac", "bc") for i in range(4) for j in range(4) if i != j])
    rows = {name: rows[name] for i in range(4) for name in (f"a{i}", f"b{i}", f"c{i}")}
    petersen = both([(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(i + 5, (i + 2) % 5 + 5) for i in range(5)])
    wheel = both([(i, (i + 1) % 5) for i in range(5)] + [("x", i) for i in range(5)])
    for name, neighbors, fewest in (("the island of Java", java, 3), ("3 islands", {"Bali": [], "Lombok": [], "Madura": []}, 1), ("nothing", {}, 0), ("a ring of 4", both([(0, 1), (1, 2), (2, 3), (3, 0)]), 2), ("a ring of 5", both([(i, (i + 1) % 5) for i in range(5)]), 3), ("5 names, all beside each other", both(list(combinations("abcde", 2))), 5),
                                    ("two rows of 5", crown, 2), ("three rows of 4", rows, 3), ("a star in a ring", petersen, 3), ("a wheel with 5 spokes", wheel, 4)):
        label = f"color_map({neighbors if len(neighbors) < 5 else '...'})   ({name})"
        got = t.call(label, color_map, neighbors)
        t.ok(label, isinstance(got, dict) and set(got) == set(neighbors), f"expected a dict with the names {list(neighbors)}, got {got!r}")
        if t.problem:
            return
        same = next(((a, b) for a in neighbors for b in neighbors[a] if got[a] == got[b]), None)
        t.ok(label, same is None, f"{same and same[0]} and {same and same[1]} are neighbors, but have the same color")
        t.ok(label, len(set(got.values())) == fewest, f"you use {len(set(got.values()))} colors, {fewest} are enough")
        t.ok(label, set(got.values()) == set(range(fewest)), f"the colors should be {list(range(fewest))}, got {sorted(set(got.values()), key=str)}")


def _test_solve(t):
    rng = random.Random(6)

    def planted(count, amount):
        truth = {variable: rng.random() < 0.5 for variable in range(1, count + 1)}
        clauses = []
        while len(clauses) < amount:
            clause = [variable * rng.choice((1, -1)) for variable in rng.sample(range(1, count + 1), 3)]
            if any(truth[abs(number)] == (number > 0) for number in clause):
                clauses.append(clause)
        return clauses

    def pigeons(birds, holes):
        place = {pair: number for number, pair in enumerate(product(range(birds), range(holes)), 1)}
        return [[place[bird, hole] for hole in range(holes)] for bird in range(birds)] + [[-place[one, hole], -place[two, hole]] for hole in range(holes) for one, two in combinations(range(birds), 2)]

    for name, clauses, possible in (("", [[1, 2], [-1]], True), ("", [[1], [-1]], False), ("", [], True), ("", [[1, 2], [1, -2], [-1, 2]], True), ("", [[1, 2], [1, -2], [-1, 2], [-1, -2]], False), ("", [[3, 5], [-3], [5, 9]], True), ("", [[1, 2], []], False), ("", [[2, -2], [4]], True), ("a chain of 40", [[-number, number + 1] for number in range(1, 40)] + [[1]], True),
                                    ("a chain of 40 with a contradiction", [[-number, number + 1] for number in range(1, 40)] + [[1], [-40]], False), ("40 variables, 160 clauses", planted(40, 160), True), ("30 variables, 125 clauses", planted(30, 125), True), ("4 birds in 4 holes", pigeons(4, 4), True), ("5 birds in 4 holes", pigeons(5, 4), False)):
        label = f"solve({clauses})" if not name else f"solve(clauses)   ({name})"
        got = t.call(label, solve, clauses)
        if not possible:
            t.ok(label, got is None, f"it is impossible, expected None, got {got!r}")
            continue
        variables = sorted({abs(number) for clause in clauses for number in clause})
        t.ok(label, isinstance(got, dict), f"a solution exists, expected a dict, got {got!r}")
        if t.problem:
            return
        t.ok(label, sorted(got) == variables, f"the dict should contain the variables {variables[:12]}, got {sorted(got)[:12]}")
        if t.problem:
            return
        wrong = next((clause for clause in clauses if not any(got[abs(number)] == (number > 0) for number in clause)), None)
        t.ok(label, wrong is None, f"the clause {wrong} isn't true with your values")


if __name__ == "__main__":
    if "--secret" in sys.argv:
        secret()
        raise SystemExit
    if "--puzzle" in sys.argv:
        puzzle()
        raise SystemExit
    _check_all("Topic 55", [
        (counterexample, _test_counter, (), ()),
        (relation_kind, _test_kind, (), ()),
        (count_divisible, _test_divisible, (), ()),
        (bezout, _test_bezout, (), ("gcd",)),
        (power_mod, _test_power, (), ("pow",)),
        (make_keys, _test_keys, ("bezout",), ("pow", "gcd")),
        (groups_of, _test_groups, (), ()),
        (kth_order, _test_order, (), ("permutations",)),
        (color_map, _test_colors, (), ()),
        (solve, _test_solve, (), ()),
    ])
