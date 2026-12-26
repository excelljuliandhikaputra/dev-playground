"""
Topic 45 - Algorithm Patterns Exercises (UNSOLVED)
Topik 45 - Latihan Pola Algoritma (BELUM DIKERJAKAN)
====================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python patterns_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    The checker also uses big data. "too slow" means: your answers are right, but you need a better idea.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python patterns_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    Checker juga memakai data besar. "too slow" artinya: jawabanmu benar, tapi kamu butuh ide yang lebih baik.

Rules / Aturan:
    - Only use plain Python and Topic 01-45 material. / Hanya pakai Python biasa dan materi Topik 01-45.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as patterns_exercises_solved.py.
Simpan jawabanmu sebagai patterns_exercises_solved.py.
"""


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def best_days(sales, k):
    """
    Exercise 1 / Soal 1: The best days in a row.
    EN: Return the largest total of k days in a row. If there are fewer than k days, return None.
        With 40000 days it must still be fast: don't add up every group from the beginning.
    ID: Kembalikan total terbesar dari k hari berturut-turut. Kalau harinya kurang dari k, kembalikan None.
        Dengan 40000 hari pun harus tetap cepat: jangan menjumlahkan setiap kelompok dari awal.
    Example / Contoh: best_days([3, 9, 2, 8, 1], 2)   -> 12   (3 + 9)
    """
    pass


def range_totals(numbers, questions):
    """
    Exercise 2 / Soal 2: Many questions about one list.
    EN: Every question is a tuple (first, last) of positions, both included. Return a list with the total of
        the numbers in each range. There can be 30000 questions, so prepare something once, and answer every
        question from it.
    ID: Setiap pertanyaan adalah tuple (first, last) berisi posisi, keduanya ikut dihitung. Kembalikan list
        berisi total angka di setiap rentang. Pertanyaannya bisa 30000, jadi siapkan sesuatu satu kali, lalu
        jawab semuanya dari sana.
    Example / Contoh: range_totals([5, 1, 4, 2], [(0, 1), (1, 3), (2, 2)])   -> [6, 7, 4]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def longest_without_repeat(text):
    """
    Exercise 3 / Soal 3: No letter twice.
    EN: Return the longest part of the text (neighbouring letters) in which no character appears twice. If
        several are equally long, return the first one. An empty text gives an empty text.
    ID: Kembalikan bagian terpanjang dari teks (huruf yang berurutan) yang tidak punya karakter kembar. Kalau
        ada beberapa yang sama panjang, kembalikan yang pertama. Teks kosong memberi teks kosong.
    Example / Contoh: longest_without_repeat("makanan")   -> "mak"
    """
    pass


def most_meetings(meetings):
    """
    Exercise 4 / Soal 4: One room.
    EN: There is only one room. meetings is a list of tuples (start, end), start < end. How many meetings can
        take place at most? A meeting may start at the moment the previous one ends. Return the number.
    ID: Hanya ada satu ruangan. meetings adalah list berisi tuple (start, end), start < end. Paling banyak
        berapa rapat yang bisa berlangsung? Sebuah rapat boleh mulai tepat saat rapat sebelumnya selesai.
        Kembalikan jumlahnya.
    Example / Contoh: most_meetings([(9, 12), (8, 10), (10, 11), (11, 13)])   -> 3
    """
    pass


def exact_orders(menu, money):
    """
    Exercise 5 / Soal 5: Spend it all.
    EN: menu is a dict: dish -> price (above 0). Return a list with ALL ways to spend exactly `money` (above
        0). Every way is a list of dishes, in the order of the menu, and every dish is ordered at most once.
        The ways may come in any order.
    ID: menu adalah dict: menu -> harga (di atas 0). Kembalikan list berisi SEMUA cara menghabiskan tepat
        `money` (di atas 0). Setiap cara adalah list berisi nama menu, dengan urutan seperti di menu, dan
        setiap menu dipesan paling banyak sekali. Urutan cara-caranya bebas.
    Example / Contoh: exact_orders({"tea": 3, "soto": 12, "rice": 5, "egg": 4, "tofu": 2}, 9)
        -> [["tea", "egg", "tofu"], ["rice", "egg"]]
    """
    pass


def fewest_coins(coins, amount):
    """
    Exercise 6 / Soal 6: The smallest number of coins.
    EN: You have as many as you like of every coin in the list. Return the smallest number of coins that gives
        exactly `amount`, or None if it can't be done. Amount 0 needs 0 coins. Careful: always taking the
        biggest coin first is NOT right.
    ID: Setiap koin di list tersedia sebanyak yang kamu mau. Kembalikan jumlah koin paling sedikit yang tepat
        berjumlah `amount`, atau None kalau tidak mungkin. Jumlah 0 butuh 0 koin. Hati-hati: selalu mengambil
        koin terbesar dulu itu TIDAK benar.
    Example / Contoh: fewest_coins([1, 7, 10], 14)   -> 2   (7 + 7, not / bukan 10 + 1 + 1 + 1 + 1)
    """
    pass


def best_plan(tasks, hours):
    """
    Exercise 7 / Soal 7: The evening before the deadline.
    EN: tasks is a list of tuples (name, hours needed, points), with whole hours above 0. You have `hours`
        hours. A task gives its points only if you finish it completely, and you can do it only once. Return
        the largest number of points.
    ID: tasks adalah list berisi tuple (nama, jam yang dibutuhkan, poin), dengan jam bulat di atas 0. Kamu
        punya `hours` jam. Sebuah tugas hanya memberi poin kalau selesai seluruhnya, dan hanya bisa dikerjakan
        sekali. Kembalikan poin terbanyak.
    Example / Contoh: best_plan([("math", 4, 40), ("web", 3, 28), ("essay", 2, 15)], 5)   -> 43   (web + essay)
    """
    pass


def edit_distance(a, b):
    """
    Exercise 8 / Soal 8: Did you mean...?
    EN: How many typing steps turn the word a into b? One step: put in a letter, take out a letter, or replace
        one letter by another. Return the smallest number of steps. Spell checkers use exactly this.
    ID: Berapa langkah ketik untuk mengubah kata a menjadi b? Satu langkah: menyisipkan satu huruf, membuang
        satu huruf, atau mengganti satu huruf dengan yang lain. Kembalikan jumlah langkah paling sedikit.
        Pemeriksa ejaan memakai persis ini.
    Example / Contoh: edit_distance("sotto", "soto")   -> 1        edit_distance("bakso", "basi")   -> 2
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def solve_sudoku(board):
    """
    Exercise 9 / Soal 9 (Challenge): Sudoku.
    EN: board is a list of 9 lists with 9 numbers, 0 = empty. Return a NEW, completely filled board: every
        row, every column and every 3 x 3 block has the numbers 1 to 9 once. Return None if there is no
        solution.
    ID: board adalah list berisi 9 list dengan 9 angka, 0 = kosong. Kembalikan papan BARU yang terisi penuh:
        setiap baris, setiap kolom, dan setiap blok 3 x 3 berisi angka 1 sampai 9 tepat sekali. Kembalikan
        None kalau tidak ada solusinya.
    """
    pass


def show_changes(old, new):
    """
    Exercise 10 / Soal 10 (Challenge): Your own git diff.
    EN: old and new are lists of lines. Return a list of lines like git diff: "  " in front of a line that
        stayed, "- " in front of a line that was taken out, "+ " in front of a line that was put in. All lines
        keep their order, and as many lines as possible must stay.
    ID: old dan new adalah list berisi baris teks. Kembalikan list baris seperti git diff: "  " di depan baris
        yang tetap, "- " di depan baris yang dibuang, "+ " di depan baris yang ditambahkan. Semua baris tetap
        pada urutannya, dan sebanyak mungkin baris harus dianggap tetap.
    Example / Contoh: show_changes(["a", "b", "c"], ["a", "x", "c"])   -> ["  a", "- b", "+ x", "  c"]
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

import itertools
import random
import time


def _fast(t, name, func, make, sizes):
    """Call func with bigger and bigger data and stop as soon as it needs more than a second."""
    for size in sizes:
        if t.problem:
            return
        args, expected = make(size)
        label = f"{name}, size {size}"
        start = time.perf_counter()
        got = t.call(label, func, *args)
        seconds = time.perf_counter() - start
        if expected is not None:
            problem = _difference(expected, got)
            t.ok(label, problem is None, problem)
        t.ok(label, seconds < 1, f"too slow: {seconds:.1f} seconds. The answer is right, but it needs a better idea (see the lesson)")


def _test_days(t):
    rng = random.Random(1)
    for size, k in ((5, 2), (6, 6), (4, 5), (9, 1), (30, 7), (30, 29)):
        sales = [rng.randint(-5, 20) for _ in range(size)]
        t.case(f"best_days({sales}, {k})", best_days, (sales, k), max((sum(sales[i:i + k]) for i in range(size - k + 1)), default=None))
    t.case("best_days([-3, -1, -2], 2)", best_days, ([-3, -1, -2], 2), -3)
    _fast(t, "best_days(n days, n // 2)", best_days, lambda n: (([1] * n, n // 2), n // 2), (1000, 10000, 40000))


def _test_ranges(t):
    rng = random.Random(2)
    for size in (4, 9, 1):
        numbers = [rng.randint(-9, 9) for _ in range(size)]
        questions = [tuple(sorted((rng.randrange(size), rng.randrange(size)))) for _ in range(5)]
        t.case(f"range_totals({numbers}, {questions})", range_totals, (numbers, questions), [sum(numbers[a:b + 1]) for a, b in questions])
    _fast(t, "range_totals(n numbers, n questions)", range_totals, lambda n: (([1] * n, [(i // 9, n - 1) for i in range(n)]), [n - i // 9 for i in range(n)]), (1000, 10000, 30000))


def _test_repeat(t):
    rng = random.Random(3)
    texts = ["makanan", "", "aaaa", "abba", "belajar python", "tmmzuxt", "x"] + ["".join(rng.choice("abcde") for _ in range(12)) for _ in range(6)]
    for text in texts:
        parts = [text[i:j] for i in range(len(text)) for j in range(i + 1, len(text) + 1) if len(set(text[i:j])) == j - i]
        t.case(f"longest_without_repeat({text!r})", longest_without_repeat, (text,), max(parts, key=len, default=""))

    def make(n):
        letters = "".join(chr(20000 + number) for number in range(n))
        return (letters * 2,), letters

    _fast(t, "longest_without_repeat(n different letters, twice)", longest_without_repeat, make, (100, 1000, 3000, 8000))


def _test_meetings(t):
    rng = random.Random(4)
    lists = [[(9, 12), (8, 10), (10, 11), (11, 13)], [], [(1, 9), (2, 3), (3, 4), (4, 5)], [(1, 4), (3, 5), (4, 7)]]
    for _ in range(5):
        starts = [rng.randint(0, 15) for _ in range(7)]
        lists.append([(start, start + rng.randint(1, 7)) for start in starts])
    for meetings in lists:
        best = 0
        for size in range(1, len(meetings) + 1):
            for group in itertools.combinations(sorted(meetings), size):
                if all(a[1] <= b[0] for a, b in zip(group, group[1:])):
                    best = size
        t.case(f"most_meetings({meetings})", most_meetings, (meetings,), best)
    _fast(t, "most_meetings(n meetings)", most_meetings, lambda n: (([(i, i + 1) for i in range(n)][::-1],), n), (*range(8, 40), 5000))


def _test_orders(t):
    rng = random.Random(5)
    menus = [({"tea": 3, "soto": 12, "rice": 5, "egg": 4, "tofu": 2}, 9), ({"tea": 3, "soto": 12}, 5), ({"tea": 3}, 3), ({}, 4), ({"a": 2, "b": 2, "c": 2}, 4)]
    menus += [({f"dish {letter}": rng.randint(1, 8) for letter in "hgfedcba"}, rng.randint(8, 20)) for _ in range(3)]
    for menu, money in menus:
        expected = sorted(list(group) for size in range(1, len(menu) + 1) for group in itertools.combinations(menu, size) if sum(menu[dish] for dish in group) == money)
        label = f"exact_orders({menu}, {money})"
        got = t.call(label, exact_orders, menu, money)
        t.ok(label, isinstance(got, list) and all(isinstance(way, list) for way in got), f"expected a list of lists, got {got!r}")
        if t.problem is None:
            problem = _difference(expected, sorted(got))
            t.ok(label + "   (sorted)", problem is None, problem)


def _test_coins(t):
    for coins, amount in (([1, 7, 10], 14), ([10, 1, 7], 21), ([5, 10], 3), ([5, 10], 0), ([4, 6], 14), ([4, 6], 13), ([3], 9), ([1, 5, 12, 25], 29), ([9, 6, 1], 13), ([], 5)):
        reached, steps = {0}, 0
        while amount not in reached and steps <= amount:
            reached, steps = reached | {total + coin for total in reached for coin in coins if total + coin <= amount}, steps + 1
        t.case(f"fewest_coins({coins}, {amount})", fewest_coins, (coins, amount), steps if amount in reached else None)
    _fast(t, "fewest_coins([1, 5, 10], n)", fewest_coins, lambda n: (([1, 5, 10], n), n // 10 + n % 10 // 5 + n % 5), (*range(10, 101, 5), 400))


def _test_plan(t):
    rng = random.Random(6)
    plans = [([("math", 4, 40), ("web", 3, 28), ("essay", 2, 15)], 5), ([], 5), ([("math", 4, 40)], 3), ([("math", 4, 40)], 8), ([("a", 1, 1), ("b", 1, 2)], 0)]
    plans += [([(f"task {number}", rng.randint(1, 6), rng.randint(1, 30)) for number in range(7)], rng.randint(5, 14)) for _ in range(5)]
    for tasks, hours in plans:
        groups = [group for size in range(len(tasks) + 1) for group in itertools.combinations(tasks, size) if sum(task[1] for task in group) <= hours]
        t.case(f"best_plan({tasks}, {hours})", best_plan, (tasks, hours), max(sum(task[2] for task in group) for group in groups))
    _fast(t, "best_plan(n tasks of 3 hours)", best_plan, lambda n: (([(f"task {i}", 3, 2) for i in range(n)], n * 3 // 2), n // 2 * 2), range(8, 61))


def _test_distance(t):
    for a, b, steps in (("sotto", "soto", 1), ("bakso", "basi", 2), ("", "", 0), ("", "abc", 3), ("abcd", "", 4), ("kitten", "sitting", 3), ("saturday", "sunday", 3), ("sama", "sama", 0),
                        ("ab", "ba", 2), ("jeruk", "kerupuk", 3), ("abcdef", "bcdefa", 2), ("algoritma", "logaritma", 3), ("x", "yxz", 2)):
        t.case(f"edit_distance({a!r}, {b!r})", edit_distance, (a, b), steps)
    _fast(t, "edit_distance(two words of n letters)", edit_distance, lambda n: (("a" * n, "b" * n), n), (*range(2, 16), 150))


_SOLVED = ["534678912", "672195348", "198342567", "859761423", "426853791", "713924856", "961537284", "287419635", "345286179"]
_PUZZLE = ["530070000", "600195000", "098000060", "800060003", "400803001", "700020006", "060000280", "000419005", "000080079"]


def _board(lines):
    return [[int(letter) for letter in line] for line in lines]


def _test_sudoku(t):
    numbers = set(range(1, 10))
    cells = list(range(81))
    random.Random(7).shuffle(cells)
    boards = [("the solved board", _board(_SOLVED))]
    for empty in (*range(1, 13), 25, 45):
        board = _board(_SOLVED)
        for cell in cells[:empty]:
            board[cell // 9][cell % 9] = 0
        boards.append((f"a board with {empty} empty places", board))
    boards.append(("a real puzzle with 51 empty places", _board(_PUZZLE)))
    for label, board in boards:
        label = f"solve_sudoku({label})"
        start = time.perf_counter()
        got = t.call(label, solve_sudoku, board)
        seconds = time.perf_counter() - start
        t.ok(label, isinstance(got, list) and len(got) == 9 and all(isinstance(row, list) and len(row) == 9 for row in got), f"expected a list of 9 lists with 9 numbers, got {str(got)[:70]}")
        if t.problem:
            return
        t.ok(label, all(got[r][c] == board[r][c] for r in range(9) for c in range(9) if board[r][c]), "a number that was already there has changed")
        t.ok(label, all(set(row) == numbers for row in got), "a row doesn't have all numbers from 1 to 9")
        t.ok(label, all({row[c] for row in got} == numbers for c in range(9)), "a column doesn't have all numbers from 1 to 9")
        t.ok(label, all({got[r + i][c + j] for i in range(3) for j in range(3)} == numbers for r in (0, 3, 6) for c in (0, 3, 6)), "a block doesn't have all numbers from 1 to 9")
        t.ok(label, seconds < 3, f"too slow: {seconds:.1f} seconds. Check a number BEFORE you go on to the next empty place")
        if t.problem:
            return
    broken = _board(_SOLVED)
    broken[0][0], broken[0][1], broken[4][0] = 0, 0, 5
    t.case("solve_sudoku(a board without a solution)", solve_sudoku, (broken,), None)


def _test_changes(t):
    rng = random.Random(8)
    pairs = [(["a", "b", "c"], ["a", "x", "c"]), ([], []), ([], ["new"]), (["old"], []), (["a", "b"], ["b", "a"]), (["x"], ["x"]), (list("ca"), list("cabc")), (list("abcabba"), list("cbabac"))]
    pairs += [([rng.choice("abc") for _ in range(rng.randint(2, 8))], [rng.choice("abcd") for _ in range(rng.randint(2, 8))]) for _ in range(30)]
    for old, new in pairs:
        label = f"show_changes({old}, {new})"
        got = t.call(label, show_changes, old, new)
        t.ok(label, isinstance(got, list) and all(isinstance(line, str) and line[:2] in ("  ", "- ", "+ ") for line in got), f'every line must start with "  ", "- " or "+ ", got {got!r}')
        if t.problem:
            return
        t.ok(label, [line[2:] for line in got if line[0] != "+"] == old, f'the lines with "  " and "- " must give the old text again, got {got}')
        t.ok(label, [line[2:] for line in got if line[0] != "-"] == new, f'the lines with "  " and "+ " must give the new text again, got {got}')
        most = 0
        for size in range(1, min(len(old), len(new)) + 1):
            for group in itertools.combinations(old, size):
                rest = iter(new)
                if all(line in rest for line in group):
                    most = size
        t.ok(label, sum(line[0] == " " for line in got) == most, f"{most} line(s) can stay, but only {sum(line[0] == ' ' for line in got)} stayed: {got}")
    _fast(t, "show_changes(two texts of n lines)", show_changes, lambda n: (([f"old {i}" for i in range(n)], [f"new {i}" for i in range(n)]), None), (*range(2, 16), 150))


if __name__ == "__main__":
    _check_all("Topic 45", [
        (best_days, _test_days, (), ()),
        (range_totals, _test_ranges, (), ()),
        (longest_without_repeat, _test_repeat, (), ()),
        (most_meetings, _test_meetings, (), ()),
        (exact_orders, _test_orders, (), ()),
        (fewest_coins, _test_coins, (), ()),
        (best_plan, _test_plan, (), ()),
        (edit_distance, _test_distance, (), ()),
        (solve_sudoku, _test_sudoku, (), ()),
        (show_changes, _test_changes, (), ("difflib",)),
    ])
