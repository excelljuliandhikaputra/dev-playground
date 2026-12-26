"""
Checkpoint 10 - Tools, Discrete Math & Automata (UNSOLVED)
Checkpoint 10 - Alat, Matematika Diskrit & Automata (BELUM DIKERJAKAN)
======================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 54-56 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_10_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 54-56. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_10_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_10_solved.py. / Simpan jawabanmu sebagai checkpoint_10_solved.py.
"""

import math
import random
import re
from datetime import date, timedelta
from itertools import permutations, product


def best_version(available, rule):
    """
    Task 1 / Soal 1
    EN: Your program needs a library, but not every version works. available is a list of version numbers in
        any order, with one to three numbers each: "2", "1.10", "1.9.3". Missing numbers are 0, so "1.10" is
        the same as "1.10.0". rule is a text like ">=1.9, <2, !=1.10": all parts must be true. The signs are
        >=, <=, >, <, == and !=. Return the newest version that fits, written as in the list, or None.
    ID: Programmu butuh sebuah library, tapi tidak semua versinya cocok. available adalah list nomor versi
        dengan urutan bebas, masing-masing satu sampai tiga angka: "2", "1.10", "1.9.3". Angka yang tidak
        ditulis bernilai 0, jadi "1.10" sama dengan "1.10.0". rule adalah teks seperti ">=1.9, <2, !=1.10":
        semua bagiannya harus benar. Tandanya >=, <=, >, <, ==, dan !=. Kembalikan versi terbaru yang cocok,
        ditulis seperti di list, atau None.
    Example / Contoh: best_version(["1.9", "1.10", "2.0"], ">=1.9, <2")   -> "1.10"
    """
    pass


def together_again(ferries):
    """
    Task 2 / Soal 2
    EN: Every ferry is a tuple (first, every): it is in the harbor in minute `first`, and then again after
        every `every` minutes. Return the first minute in which all ferries are in the harbor, or None if this
        never happens. There are up to 5 ferries, `every` is at most 100000, and the answer can have 20
        digits.
    ID: Setiap feri adalah tuple (first, every): ia berada di pelabuhan pada menit `first`, lalu lagi setiap `every`
        menit. Kembalikan menit pertama saat semua feri berada di pelabuhan, atau None kalau itu tidak pernah terjadi.
        Ada maksimal 5 feri, `every` maksimal 100000, dan jawabannya bisa 20 digit.
    Example / Contoh: together_again([(2, 5), (4, 7)])   -> 32      together_again([(0, 4), (1, 6)])   -> None
    """
    pass


def first_difference(one, two, letters):
    """
    Task 3 / Soal 3
    EN: one and two are machines without choices, written as in Topic 56: {"start": ..., "accept": {...}, "moves":
        {(state, letter): state}}. If there is no move for a letter, the text is refused. Do both accept the
        same texts?
        Return the shortest text that is accepted by exactly one of them; if there are several, the first one in the
        alphabet. If there is no such text, return None. letters is a text with all letters, sorted.
    ID: one dan two adalah mesin tanpa pilihan, ditulis seperti di Topik 56: {"start": ..., "accept": {...}, "moves":
        {(state, huruf): state}}. Kalau tidak ada langkah untuk sebuah huruf, teksnya ditolak. Apakah keduanya
        menerima
        teks yang sama? Kembalikan teks terpendek yang diterima tepat salah satu dari keduanya; kalau ada beberapa,
        yang pertama menurut alfabet. Kalau tidak ada, kembalikan None. letters adalah teks berisi semua
        huruf, terurut.
    """
    pass


def page_of(word):
    """
    Task 4 / Soal 4
    EN: Imagine a book with all different words that you can make from the letters of `word`, sorted like in a
        dictionary, one word per page. The first page has the number 0. Return the page of `word` itself. The
        same letter
        can appear several times, and with 20 letters the book has more pages than you can ever turn.
    ID: Bayangkan sebuah buku berisi semua kata berbeda yang bisa dibuat dari huruf-huruf di `word`, terurut
        seperti di kamus, satu kata per halaman. Halaman pertama bernomor 0. Kembalikan halaman dari `word`
        itu sendiri. Huruf yang sama bisa muncul beberapa kali, dan dengan 20 huruf bukunya punya lebih banyak
        halaman daripada yang bisa kamu balik.
    Example / Contoh: page_of("baa")   -> 2   ("aab", "aba", "baa")
    """
    pass


def mirror_program():
    """
    Task 5 / Soal 5
    EN: This time you don't write the machine, but its program. Return a program for the Turing machine of Topic 56, a
        dict (state, letter) -> (new letter, direction, new state). The text on the tape has only the letters a and b,
        or it is empty. The machine begins on the first letter in the state "start", empty fields are "_", the
        directions are "L", "R" and "S" (stay). If the text is the same backward ("abba", "aba", "a", ""), the machine
        must end in the state "stop". If not, it must also end, because there is no rule, but in any other state. What
        is on the tape at the end doesn't matter.
    ID: Kali ini kamu tidak menulis mesinnya, tapi programnya. Kembalikan program untuk mesin Turing dari
        Topik 56, yaitu dict (state, huruf) -> (huruf baru, arah, state baru). Teks di pitanya hanya berisi
        huruf a dan b, atau kosong. Mesinnya mulai di huruf pertama dengan state "start", kotak kosong adalah
        "_", arahnya "L", "R", dan "S" (diam). Kalau teksnya sama jika dibaca terbalik ("abba", "aba", "a",
        ""), mesinnya harus berakhir di state "stop". Kalau tidak, mesinnya juga harus berakhir, karena tidak
        ada aturan, tapi di state lain. Isi pita di akhir tidak penting.
    """
    pass


def to_delete(names, today, days, weeks):
    """
    Task 6 / Soal 6
    EN: Your backup tool creates one file per day: "backup-2026-12-26.zip". The disk is almost full. names is
        a list of all files in the folder, today is a date. Keep
            - every backup of the last `days` days (today is the first of them)
            - the newest backup of each of the last `weeks` weeks (Monday to Sunday, the current week is the first)
        Return the names of all other backups, sorted. Never put anything else on the list: other files, dates that
        don't exist (2026-02-30), and backups from the future must stay.
    ID: Alat backup-mu membuat satu file per hari: "backup-2026-12-26.zip". Disk-nya hampir penuh. names adalah list
        berisi semua file di folder itu, today adalah date. Simpan
            - setiap backup dari `days` hari terakhir (hari ini adalah hari pertamanya)
            - backup terbaru dari setiap `weeks` minggu terakhir (Senin sampai Minggu, minggu ini adalah yang pertama)
        Kembalikan nama semua backup lainnya, terurut. Jangan pernah memasukkan yang lain: file lain, tanggal
        yang tidak
        ada (2026-02-30), dan backup dari masa depan harus tetap ada.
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


def _test_version(t):
    many = ["1.9", "1.10", "2.0", "1.2.10", "1.2.9", "1.10.1", "0.9.12", "3"]
    for available, rule, expected in ((["1.9", "1.10", "2.0"], ">=1.9, <2", "1.10"), (many, ">=1.2,<1.9", "1.2.10"), (many, "<=1.10", "1.10"), (many, "<=1.10.0", "1.10"), (many, ">1.10", "3"), (many, ">1.10, !=3.0.0, !=2", "1.10.1"), (many, "==1.9.0", "1.9"), (many, ">3", None), (many, ">=3", "3"), (many, "<0.9.12", None),
                                      (many, "<1", "0.9.12"), (many, " >= 1.2 , < 1.2.10 ", "1.2.9"), ([], ">=1", None), (["1.10.0", "1.9.9"], "!=1.10", "1.9.9"), (["10.0", "9.9.9"], ">=9", "10.0"), (many, "<3.0", "2.0")):
        t.case(f"best_version({available}, {rule!r})", best_version, (available, rule), expected)


def _test_ferries(t):
    for ferries, expected in (([(2, 5), (4, 7)], 32), ([(0, 4), (1, 6)], None), ([(3, 10)], 3), ([(0, 4), (2, 6)], 8), ([(50, 5), (4, 7)], 60), ([(0, 2), (0, 3), (0, 5)], 0), ([(1, 2), (2, 3), (3, 5)], 23), ([(100, 6), (4, 10)], 124), ([(7, 7), (0, 1)], 7), ([(0, 6), (3, 9), (4, 5)], 84), ([(0, 6), (3, 9), (4, 10), (5, 15)], None)):
        t.case(f"together_again({ferries})", together_again, (ferries,), expected)
    rng = random.Random(3)
    for everies in ((99991, 99989, 99971, 99961), (90000, 99999, 65536, 78125, 99991)):
        meeting = rng.randrange(10 ** 15, 2 * 10 ** 15)
        ferries = [(meeting % every + every * rng.randrange(3), every) for every in everies]
        latest, together = max(first for first, _ in ferries), math.lcm(*everies)
        t.case(f"together_again({ferries})", together_again, (ferries,), latest + (meeting - latest) % together)


def _count(limit, letter="a"):
    """Accepts if the letter appears a number of times that is divisible by the limit."""
    return {"start": 0, "accept": {0}, "moves": {(number, other): (number + (other == letter)) % limit for number in range(limit) for other in "ab"}}


def _test_difference(t):
    never = {"start": "x", "accept": set(), "moves": {}}
    only_b = {"start": 0, "accept": {0}, "moves": {(0, "b"): 0}}
    twice = {"start": "p", "accept": {"p", "r"}, "moves": {("p", "a"): "q", ("q", "a"): "r", ("r", "a"): "s", ("s", "a"): "p", **{(state, "b"): state for state in "pqrs"}}}
    ends = {"start": 0, "accept": {2}, "moves": {(0, "a"): 1, (0, "b"): 0, (1, "a"): 1, (1, "b"): 2, (2, "a"): 1, (2, "b"): 0}}
    short = {"start": 0, "accept": {2}, "moves": {(0, "a"): 1, (1, "b"): 2}}
    for name, one, two, expected in (("even number of a, the same with 4 states", _count(2), twice, None), ("count to 2, count to 3", _count(2), _count(3), "aa"), ("ends with ab, only ab", ends, short, "aab"), ("only ab, ends with ab", short, ends, "aab"), ("nothing, nothing", never, {**never, "start": 5}, None), ("only b, nothing", only_b, never, ""),
                                     ("only b, count to 40", only_b, _count(40), "a" * 40), ("count a to 3, count b to 3", _count(3), _count(3, "b"), "a"), ("ends with ab, nothing", ends, never, "ab"), ("count to 5, count to 5", _count(5), _count(5), None), ("count to 6, count to 4", _count(6), _count(4), "aaaa")):
        t.case(f"first_difference(one, two, 'ab')   ({name})", first_difference, (one, two, "ab"), expected)


def _test_page(t):
    for word in ("baa", "abc", "cab", "a", "", "bbaa", "abab", "mama", "level"):
        for page, letters in enumerate(sorted(set(permutations(word)))):
            t.case(f"page_of({''.join(letters)!r})", page_of, ("".join(letters),), page)
    got = t.call("page_of('cab')", page_of, "cab")
    t.ok("page_of('cab')", isinstance(got, int), f"a page is a whole number (int), got {got!r}. With huge numbers, / isn't exact, // is")
    t.case("page_of('mississippi')", page_of, ("mississippi",), 13736)
    t.case("page_of('zyxwvutsrqponmlkjihg')", page_of, ("zyxwvutsrqponmlkjihg",), math.factorial(20) - 1)
    t.case("page_of('b' * 12 + 'a' * 12)", page_of, ("b" * 12 + "a" * 12,), math.comb(24, 12) - 1)


def _test_mirror(t):
    label = "mirror_program()"
    program = t.call(label, mirror_program)
    t.ok(label, isinstance(program, dict) and all(isinstance(key, tuple) and len(key) == 2 for key in program), f"expected a dict (state, letter) -> (new letter, direction, new state), got {str(program)[:80]}")
    if t.problem:
        return
    wrong = next((rule for rule in program.items() if not (isinstance(rule[1], tuple) and len(rule[1]) == 3 and rule[1][1] in ("L", "R", "S"))), None)
    t.ok(label, wrong is None, f"this rule isn't (new letter, 'L' or 'R' or 'S', new state): {wrong}")
    texts = ["".join(row) for size in range(9) for row in product("ab", repeat=size)] + ["ab" * 10 + "a", "ab" * 10, "a" * 15 + "b" + "a" * 14]
    for text in texts:
        if t.problem:
            return
        tape, head, state = dict(enumerate(text)), 0, "start"
        for _ in range(5000):
            rule = program.get((state, tape.get(head, "_")))
            if state == "stop" or rule is None:
                break
            tape[head], direction, state = rule
            head += {"L": -1, "R": 1, "S": 0}[direction]
        else:
            t.fail(label, f"with the text {text!r}, the machine is still running after 5000 steps")
            return
        same = text == text[::-1]
        t.ok(label, (state == "stop") == same, f"the text {text!r} is {'' if same else 'not '}the same backward, but the machine ends in the state {state!r} (reading {tape.get(head, '_')!r})")


def _test_delete(t):
    def name(day):
        return f"backup-{day.isoformat()}.zip"
    today = date(2026, 12, 23)                                       # a Wednesday / hari Rabu
    row = [name(today - timedelta(days=back)) for back in range(40)]
    others = ["notes.txt", "backup-2026-02-30.zip", "backup-2020-1-1.zip", "backup-2020-01-01.zip.part", "old-backup-2020-01-01.zip", "backup-2020-13-01.zip", "backup-2027-01-01.zip", "backup-2026-12-24.zip"]
    holes = [name(date(2026, 12, day)) for day in (1, 2, 4, 9, 10, 14, 15)]

    def plain(names, day, days, weeks):
        real = sorted({name(day - timedelta(days=back)) for back in range(5000)} & set(names))
        groups = {}
        for text in real:
            monday = date.fromisoformat(text[7:17])
            while monday.weekday():
                monday -= timedelta(days=1)
            groups[monday] = text
        this = day
        while this.weekday():
            this -= timedelta(days=1)
        safe = {name(day - timedelta(days=back)) for back in range(days)} | {groups.get(this - timedelta(days=7 * week)) for week in range(weeks)}
        return [text for text in real if text not in safe]

    for label, names, day, days, weeks in (("40 days", row, today, 7, 4), ("40 days, mixed", sorted(row, key=lambda text: text[::-1]), today, 3, 2), ("other files, too", others + row[:5], today, 1, 0), ("other files at the end", row[:5] + others, today, 1, 0), ("only Mondays", [name(date(2026, 11, 30)), name(date(2026, 12, 7)), name(date(2026, 12, 14))], today, 1, 3), ("with holes", holes, today, 5, 3), ("with holes", holes, today, 0, 4), ("nothing", [], today, 7, 4), ("on a Monday", row, date(2026, 12, 21), 1, 2), ("on a Sunday", row, date(2026, 12, 20), 2, 2),
                                           ("delete all", row[:3], today, 0, 0), ("the turn of the year", [name(date(2027, 1, 6) - timedelta(days=back)) for back in range(20)], date(2027, 1, 6), 2, 3), ("only other files", others, today, 0, 0)):
        t.case(f"to_delete({names if len(names) < 9 else '...'}, {day}, {days}, {weeks})   ({label})", to_delete, (names, day, days, weeks), plain(names, day, days, weeks))


if __name__ == "__main__":
    _check_all("Checkpoint 10", [
        (best_version, _test_version, (), ()),
        (together_again, _test_ferries, (), ()),
        (first_difference, _test_difference, (), ()),
        (page_of, _test_page, (), ()),
        (mirror_program, _test_mirror, (), ()),
        (to_delete, _test_delete, (), ()),
    ])
