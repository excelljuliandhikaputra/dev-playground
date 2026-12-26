"""
Checkpoint 11 - Numbers, Graphs, Models & Decisions (UNSOLVED)
Checkpoint 11 - Angka, Graf, Model & Keputusan (BELUM DIKERJAKAN)
=================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 57-60 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_11_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 57-60. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_11_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_11_solved.py. / Simpan jawabanmu sebagai checkpoint_11_solved.py.
"""

import bisect
import math
import random
import statistics
from fractions import Fraction


def monthly_interest(price, payment, months):
    """
    Task 1 / Soal 1
    EN: You buy a laptop and pay in installments. You owe `price`. Every month, the shop first adds interest (a fixed
        percentage of what you still owe), then you pay `payment`. After `months` payments you owe nothing. The shop
        doesn't tell you the percentage. Return it, exact to 0.000001. It is between 0 and 100. If all
        payments together
        are exactly the price, return 0. If they are less, return None.
    ID: Kamu membeli laptop dengan cicilan. Utangmu `price`. Setiap bulan, toko menambahkan bunga dulu
        (persentase tetap dari sisa utangmu), lalu kamu membayar `payment`. Setelah `months` pembayaran
        utangmu habis. Toko tidak memberi tahu persentasenya. Kembalikan persentase itu, dengan ketelitian
        0.000001. Nilainya antara 0 dan 100. Kalau semua pembayaran tepat sama dengan harganya, kembalikan 0.
        Kalau kurang, kembalikan None.
    Example / Contoh: monthly_interest(1000, 600, 2)   -> 13.066239   (1000 -> 1130.66 -> 530.66 -> 600 -> 0)
    """
    pass


def connected_after(roads, start, goal):
    """
    Task 2 / Soal 2
    EN: After a flood, the roads are repaired one after the other. roads is a list of tuples (village,
        village), in the order in which they are repaired. Return how many roads must be repaired until you
        can drive from start to goal (also through other villages). 0 if start and goal are the same, None if
        it never works. There can be 100000 roads.
    ID: Setelah banjir, jalan-jalan diperbaiki satu per satu. roads adalah list berisi tuple (desa, desa),
        sesuai urutan perbaikannya. Kembalikan berapa jalan yang harus diperbaiki sampai kamu bisa berkendara
        dari start ke goal (juga lewat desa lain). 0 kalau start dan goal sama, None kalau tidak pernah bisa.
        Jalannya bisa 100000.
    Example / Contoh: connected_after([("A", "B"), ("C", "D"), ("B", "C"), ("A", "C")], "A", "D")   -> 3
    """
    pass


def how_many_between(marks, questions):
    """
    Task 3 / Soal 3
    EN: marks is a list of numbers in any order. Every question is a tuple (low, high), and low is never
        higher than high. Return a list: for every question, how many marks are >= low and <= high. There can
        be 100000 marks and 100000 questions.
    ID: marks adalah list angka dengan urutan bebas. Setiap pertanyaan adalah tuple (low, high), dan low tidak
        pernah lebih tinggi dari high. Kembalikan sebuah list: untuk setiap pertanyaan, berapa nilai yang >=
        low dan <= high. Nilainya bisa 100000 dan pertanyaannya juga 100000.
    Example / Contoh: how_many_between([70, 85, 85, 60], [(60, 70), (85, 85), (90, 99)])   -> [2, 2, 0]
    """
    pass


def simplest_good_model(results):
    """
    Task 4 / Soal 4
    EN: Two models with nearly the same error: then the simpler one is the better choice. results is a list of tuples
        (name, errors), from the simplest model to the most complicated one. errors contains its error in every fold
        (at least 2). Find the model with the lowest mean error (the first one, if equal). Its uncertainty is
        the standard
        deviation of its errors (the one with n - 1) divided by the square root of the number of folds. Return
        the name of
        the simplest model whose mean error is not higher than the lowest mean + this uncertainty.
    ID: Dua model dengan error yang hampir sama: maka yang lebih sederhana adalah pilihan yang lebih baik.
        results adalah list berisi tuple (nama, errors), dari model paling sederhana sampai yang paling rumit.
        errors berisi error-nya di setiap fold (minimal 2). Cari model dengan rata-rata error terendah (yang
        pertama, kalau sama). Ketidakpastiannya adalah simpangan baku dari error-nya (yang memakai n - 1)
        dibagi akar dari jumlah fold. Kembalikan nama model paling sederhana yang rata-rata error-nya tidak
        lebih tinggi dari rata-rata terendah + ketidakpastian ini.
    Example / Contoh: simplest_good_model([("mean", [9, 11]), ("linear", [5, 6]), ("forest", [4, 6])])   -> "linear"
    """
    pass


def take_turns(rows, y, rounds, rate):
    """
    Task 5 / Soal 5
    EN: Predict the price of a room from its categories. rows is a list of tuples like ("Surabaya", "AC"), y
        the list of prices. Begin with the mean price as the prediction for every row. Round 1 looks only at
        column 0, round 2 only at column 1, and so on, and after the last column begin again with column 0. In
        a round, calculate for every category of this column the mean of what is still missing (price -
        prediction) in its rows, and add rate * this mean to the predictions of these rows. Return the list of
        the predictions after all rounds.
    ID: Prediksi harga kamar kos dari kategorinya. rows adalah list berisi tuple seperti ("Surabaya", "AC"), y list
        harganya. Mulai dengan rata-rata harga sebagai prediksi untuk setiap baris. Putaran 1 hanya melihat kolom 0,
        putaran 2 hanya kolom 1, dan seterusnya, dan setelah kolom terakhir mulai lagi dari kolom 0. Dalam
        satu putaran,
        hitung untuk setiap kategori di kolom ini rata-rata dari yang masih kurang (harga - prediksi) di
        barisnya, lalu
        tambahkan rate * rata-rata ini ke prediksi baris-baris itu. Kembalikan list prediksi setelah semua putaran.
    Example / Contoh: take_turns([("a", "x"), ("a", "y"), ("b", "x")], [6, 8, 10], 1, 0.5)   -> [7.5, 7.5, 9.0]
    """
    pass


def stop_or_roll(faces, limit):
    """
    Task 6 / Soal 6
    EN: A dice game. You begin with 0 points. Every time you may stop and keep your points, or roll the die.
        faces lists its sides, all equally likely. A 0 means: you lose all your points, and the game is over.
        Any other number is added to your points. With `limit` or more points you must stop. Return a tuple
        (value, stop): how many points you get on average if you play as well as possible, and the smallest
        number of points from 0 to limit at which stopping is at least as good as rolling.
    ID: Permainan dadu. Kamu mulai dengan 0 poin. Setiap kali kamu boleh berhenti dan menyimpan poinmu, atau
        melempar dadu. faces berisi sisi-sisinya, semuanya sama mungkinnya. Angka 0 berarti: semua poinmu
        hilang, dan permainannya selesai. Angka lain ditambahkan ke poinmu. Dengan `limit` poin atau lebih
        kamu harus berhenti. Kembalikan tuple (nilai, berhenti): berapa poin yang kamu dapat rata-rata kalau
        bermain sebaik mungkin, dan jumlah poin terkecil dari 0 sampai limit di mana berhenti minimal sama
        baiknya dengan melempar.
    Example / Contoh: stop_or_roll([0, 0, 3], 10)   -> (1.0, 2)   (with 1 point: rolling gives 4/3 on average)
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


def _test_interest(t):
    t.case("monthly_interest(1000, 600, 2)", monthly_interest, (1000, 600, 2), 13.066238629)
    for price, payment, months, expected in ((1200, 100, 12, 0), (1200, 99, 12, None), (500, 500, 1, 0), (500, 499, 1, None), (100, 150, 1, 50)):
        t.case(f"monthly_interest({price}, {payment}, {months})", monthly_interest, (price, payment, months), expected)
    for price, months, percent in ((8_000_000, 12, 1.5), (15_000_000, 24, 2.95), (1000, 6, 0.01), (300, 3, 95), (5_000_000, 60, 7.25)):
        grow = (1 + percent / 100) ** months
        payment = price * percent / 100 * grow / (grow - 1)
        t.case(f"monthly_interest({price}, {payment}, {months})", monthly_interest, (price, payment, months), percent, 2e-6)


def _test_roads(t):
    def slow(roads, start, goal):
        for count in range(len(roads) + 1):
            seen, before = {start}, 0
            while len(seen) > before:
                before = len(seen)
                for a, b in roads[:count]:
                    if a in seen or b in seen:
                        seen |= {a, b}
            if goal in seen:
                return count
        return None
    rng = random.Random(4)
    cases = [([("A", "B"), ("C", "D"), ("B", "C"), ("A", "C")], "A", "D"), ([("A", "B")], "A", "A"), ([], "A", "B"), ([("A", "B"), ("C", "D")], "A", "D"), ([("A", "A"), ("B", "A")], "A", "B"), ([("X", "Y")], "A", "B")]
    cases += [([tuple(rng.choices("ABCDEFGH", k=2)) for _ in range(rng.randrange(4, 14))], "A", "H") for _ in range(12)]
    for roads, start, goal in cases:
        t.case(f"connected_after({roads}, {start!r}, {goal!r})", connected_after, (roads, start, goal), slow(roads, start, goal))
    for name, roads in (("one long way", [(number, number + 1) for number in range(100000)]), ("one long way, from the other end", [(number + 1, number) for number in range(99999, -1, -1)]), ("many pairs first", [(number, number + 1) for number in range(0, 100000, 2)] + [(number, number + 1) for number in range(1, 100000, 2)])):
        t.case(f"connected_after(100000 roads, 0, 100000)   ({name})", connected_after, (roads, 0, 100000), 100000)


def _test_between(t):
    rng = random.Random(8)
    for marks, questions in (([70, 85, 85, 60], [(60, 70), (85, 85), (90, 99)]), ([], [(1, 2)]), ([5], []), ([3, 1, 2], [(1, 3), (0, 9), (1.5, 2.5)]), ([rng.randrange(20) for _ in range(40)], [tuple(sorted(rng.choices(range(20), k=2))) for _ in range(15)])):
        t.case(f"how_many_between({marks}, {questions})", how_many_between, (marks, questions), [sum(low <= mark <= high for mark in marks) for low, high in questions])
    marks = [rng.randrange(1000) for _ in range(100000)]
    until = [0]
    for value in range(1000):
        until.append(until[-1])
    counts = [0] * 1000
    for mark in marks:
        counts[mark] += 1
    for value in range(1000):
        until[value + 1] = until[value] + counts[value]
    questions = [tuple(sorted(rng.choices(range(1000), k=2))) for _ in range(100000)]
    label = "how_many_between(100000 marks, 100000 questions)"
    got = t.call(label, how_many_between, marks, questions)
    t.ok(label, got == [until[high + 1] - until[low] for low, high in questions], "at least one of the numbers is wrong")


def _test_simplest(t):
    def check(results):
        means = [sum(errors) / len(errors) for _, errors in results]
        best = means.index(min(means))
        errors = results[best][1]
        spread = (sum((error - means[best]) ** 2 for error in errors) / (len(errors) - 1) / len(errors)) ** 0.5
        t.case(f"simplest_good_model({results})", simplest_good_model, (results,), next(name for (name, _), mean in zip(results, means) if mean <= means[best] + spread + 1e-12))
    check([("mean", [9, 11]), ("linear", [5, 6]), ("forest", [4, 6])])
    check([("mean", [9, 11, 10]), ("linear", [6, 6.2, 6.1]), ("forest", [5, 5.1, 5.2])])
    check([("a", [3, 3]), ("b", [2, 4])])
    check([("a", [4.9, 5.1, 5.0, 5.0]), ("b", [3, 5, 4, 5]), ("c", [4.5, 4.6, 4.4, 4.7])])
    check([("a", [7, 1]), ("b", [9, 1]), ("c", [9.5, 0.5])])
    check([("a", [5.6, 5.6, 5.6, 5.6]), ("b", [4, 6, 4, 6]), ("c", [9, 9, 9, 9])])
    check([("a", [5.55, 5.55, 5.55, 5.55]), ("b", [4, 6, 4, 6]), ("c", [9, 9, 9, 9])])


def _test_turns(t):
    def slow(rows, y, rounds, rate):
        now = [sum(y) / len(y) for _ in y]
        for number in range(rounds):
            column, old = number % len(rows[0]), list(now)
            for place, row in enumerate(rows):
                same = [other for other in range(len(rows)) if rows[other][column] == row[column]]
                now[place] = old[place] + rate * sum(y[other] - old[other] for other in same) / len(same)
        return now
    rng = random.Random(6)
    cases = [([("a", "x"), ("a", "y"), ("b", "x")], [6, 8, 10], rounds, 0.5) for rounds in (0, 1, 2, 3)]
    cases += [([(rng.choice("ab"), rng.choice("xyz"), rng.choice("ab")) for _ in range(9)], [rng.randrange(10, 99) for _ in range(9)], rounds, rate) for rounds, rate in ((2, 1), (3, 0.3), (7, 0.1))]
    for rows, y, rounds, rate in cases:
        t.case(f"take_turns({rows}, {y}, {rounds}, {rate})", take_turns, (rows, y, rounds, rate), slow(rows, y, rounds, rate))


def _test_dice(t):
    def exact(faces, limit):
        known = {}

        def value(points):
            if points >= limit:
                return Fraction(points)
            if points not in known:
                known[points] = max(Fraction(points), roll(points))
            return known[points]

        def roll(points):
            return sum((value(points + face) for face in faces if face != 0), Fraction(0)) / len(faces)
        return float(value(0)), next(points for points in range(limit + 1) if points == limit or points >= roll(points))
    for faces, limit in (([0, 0, 3], 10), ([0, 0, 1, 2, 3, 4, 5, 6], 40), ([0, 0, 1, 2, 3, 4, 5, 6], 5), ([0, 0, 0, 10, 20, 1], 30), ([0, 0, 1], 9), ([1, 2], 7), ([0, 0, 25, 1, 1, 2], 100), ([0, 0, 0, 1, 1], 6), ([0, 0, 50, 99], 300)):
        t.case(f"stop_or_roll({faces}, {limit})", stop_or_roll, (faces, limit), exact(faces, limit))


if __name__ == "__main__":
    _check_all("Checkpoint 11", [
        (monthly_interest, _test_interest, (), ()),
        (connected_after, _test_roads, (), ()),
        (how_many_between, _test_between, (), ()),
        (simplest_good_model, _test_simplest, (), ()),
        (take_turns, _test_turns, (), ()),
        (stop_or_roll, _test_dice, (), ()),
    ])
