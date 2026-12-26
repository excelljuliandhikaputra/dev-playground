"""
Topic 56 - Automata Exercises (UNSOLVED)
Topik 56 - Latihan Automata (BELUM DIKERJAKAN)
==============================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python automata_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When Exercise 8 passes:  python automata_exercises_solved.py --tape
       Shows a Turing machine step by step while it adds 1 to a binary number.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python automata_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau Soal 8 sudah benar:  python automata_exercises_solved.py --tape
       Menampilkan mesin Turing langkah demi langkah saat menambahkan 1 ke sebuah bilangan biner.

A machine is a dict / Sebuah mesin adalah dict:
    {"start": "a", "accept": {"b"}, "moves": {("a", "0"): "a", ("a", "1"): "b"}}
    EN: In state "a", the letter "1" leads to state "b". The text is accepted if the machine is in an
        accepting state after the last letter. If there is no move for a letter, the text is refused.
    ID: Di state "a", huruf "1" membawa ke state "b". Teksnya diterima kalau mesin berada di state penerima
        setelah huruf terakhir. Kalau tidak ada langkah untuk sebuah huruf, teksnya ditolak.
A machine with choices has SETS of states behind the arrow, and "" is a move without reading a letter:
Mesin dengan pilihan punya SET berisi state di belakang panahnya, dan "" adalah langkah tanpa membaca huruf:
    {"start": "a", "accept": {"c"}, "moves": {("a", "0"): {"a", "b"}, ("b", ""): {"c"}}}

Rules / Aturan:
    - Only use the standard library and Topic 01-12 and 56 material. / Hanya pakai library standar dan materi
      Topik 01-12 dan 56.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as automata_exercises_solved.py. / Simpan jawabanmu sebagai automata_exercises_solved.py.
"""

import random
import re
import sys
from itertools import product


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def accepts(machine, text):
    """
    Exercise 1 / Soal 1: A machine that only remembers where it is.
    EN: Return True if the machine (without choices) accepts the text, otherwise False.
    ID: Kembalikan True kalau mesinnya (tanpa pilihan) menerima teksnya, selain itu False.
    """
    pass


def divisible_machine(n):
    """
    Exercise 2 / Soal 2: Dividing without division.
    EN: Return a machine that reads a binary number from left to right and accepts it if it is divisible by n.
        The states are the remainders 0 to n - 1 (int), the letters are "0" and "1". The empty text counts as
        0. If the number so far has the remainder r, what is the remainder after one more digit?
    ID: Kembalikan mesin yang membaca bilangan biner dari kiri ke kanan dan menerimanya kalau habis dibagi n.
        State-nya adalah sisa bagi 0 sampai n - 1 (int), hurufnya "0" dan "1". Teks kosong dianggap 0. Kalau
        bilangan sejauh ini punya sisa r, berapa sisanya setelah satu digit lagi?
    Example / Contoh: divisible_machine(3) accepts / menerima "110" (6), not / bukan "111" (7)
    """
    pass


def combine(first, second, letters, rule):
    """
    Exercise 3 / Soal 3: Two machines walk side by side.
    EN: Return one machine whose states are tuples (state of first, state of second). It accepts if rule(first
        accepts, second accepts) is True, for example rule = lambda a, b: a and not b. letters is a text with
        all letters. If one of the two has no move, it is stuck: use None as its state, and it stays None.
        Only create states that can be reached from the start.
    ID: Kembalikan satu mesin yang state-nya berupa tuple (state first, state second). Ia menerima kalau
        rule(first menerima, second menerima) bernilai True, misalnya rule = lambda a, b: a and not b. letters
        adalah teks berisi semua huruf. Kalau salah satunya tidak punya langkah, ia macet: pakai None sebagai
        state-nya, dan tetap None. Hanya buat state yang bisa dicapai dari start.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def reachable(machine, states):
    """
    Exercise 4 / Soal 4: Moves for free.
    EN: machine has choices. Return the set of all states that you can reach from the states in the set
        `states` without reading a letter (the "" moves, as many as you want). The states themselves belong to
        it.
    ID: machine punya pilihan. Kembalikan set berisi semua state yang bisa dicapai dari state di dalam set
        `states` tanpa membaca huruf (langkah "", sebanyak yang kamu mau). State-state itu sendiri juga
        termasuk.
    """
    pass


def accepts_any(machine, text):
    """
    Exercise 5 / Soal 5: Be in all places at the same time.
    EN: machine has choices. Return True if there is at least one way through the machine that accepts the
        text. Trying the ways one after the other takes forever for long texts. Remember the SET of all states
        where the machine could be now. Use reachable.
    ID: machine punya pilihan. Kembalikan True kalau ada minimal satu jalan melalui mesin yang menerima
        teksnya. Mencoba jalannya satu per satu terlalu lama untuk teks yang panjang. Ingat SET berisi semua
        state tempat mesin mungkin berada sekarang. Pakai reachable.
    """
    pass


def without_choices(machine, letters):
    """
    Exercise 6 / Soal 6: Choices make machines shorter, not stronger.
    EN: Turn a machine with choices into one without choices that accepts the same texts. Its states are
        frozensets of old states: all places where the old machine could be. Only create states that can be
        reached; an empty frozenset is allowed. letters is a text with all letters.
    ID: Ubah mesin dengan pilihan menjadi mesin tanpa pilihan yang menerima teks yang sama. State-nya berupa
        frozenset berisi state lama: semua tempat di mana mesin lama mungkin berada. Hanya buat state yang
        bisa dicapai; frozenset kosong diperbolehkan. letters adalah teks berisi semua huruf.
    """
    pass


def words(grammar, longest):
    """
    Exercise 7 / Soal 7: A few rules, endless sentences.
    EN: grammar: symbol -> list of texts that may replace it. Symbols are capital letters, everything else is
        finished. The start is "S". Return the sorted list of all finished words with at most `longest`
        letters. No rule has an empty text on the right, so words never become shorter.
    ID: grammar: simbol -> list berisi teks yang boleh menggantikannya. Simbol berupa huruf besar, selain itu
        sudah jadi. Awalnya "S". Kembalikan list terurut berisi semua kata jadi dengan maksimal `longest`
        huruf. Tidak ada aturan dengan teks kosong di kanan, jadi kata tidak pernah menjadi lebih pendek.
    Example / Contoh: words({"S": ["ab", "aSb"]}, 6)   -> ["aaabbb", "aabb", "ab"]
    """
    pass


def run_tape(program, text, limit=10000):
    """
    Exercise 8 / Soal 8: The simplest computer that can do everything.
    EN: A Turing machine has an endless tape (empty fields are "_"), a head on the first letter of text, and
        the state "start". program: (state, letter) -> (new letter, direction, new state). Write the new
        letter, move the head ("L", "R", or "S" = stay), and change the state. Stop in the state "stop", or if
        there is no rule. Return (state, tape), the tape as a text without the "_" at both ends. If it needs
        more than `limit` steps, raise a TimeoutError: nobody can know whether it would ever stop.
    ID: Mesin Turing punya pita tak berujung (kotak kosong adalah "_"), sebuah kepala di huruf pertama text,
        dan state "start". program: (state, huruf) -> (huruf baru, arah, state baru). Tulis huruf barunya,
        gerakkan kepalanya ("L", "R", atau "S" = diam), dan ganti state-nya. Berhenti di state "stop", atau
        kalau tidak ada aturannya. Kembalikan (state, pita), pitanya sebagai teks tanpa "_" di kedua ujung.
        Kalau butuh lebih dari `limit` langkah, hasilkan TimeoutError: tidak ada yang bisa tahu apakah
        mesinnya akan berhenti.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def smallest(machine, letters):
    """
    Exercise 9 / Soal 9 (Challenge): Which states do the same job?
    EN: machine has no choices, and there is a move for every state and letter. Return a machine for the same
        texts with as few states as possible, the names of the states are up to you. Drop the states that
        can't be reached. Then begin with two groups (accepting or not), and split a group as long as two of
        its states go into different groups with the same letter.
    ID: machine tidak punya pilihan, dan ada langkah untuk setiap state dan huruf. Kembalikan mesin untuk teks
        yang sama dengan state sesedikit mungkin, nama state-nya bebas. Buang state yang tidak bisa dicapai.
        Lalu mulai dari dua kelompok (penerima atau bukan), dan pecah sebuah kelompok selama dua state-nya
        menuju kelompok berbeda dengan huruf yang sama.
    """
    pass


def matches(pattern, text):
    """
    Exercise 10 / Soal 10 (Challenge): Your own regular expressions.
    EN: Return True if the WHOLE text fits the pattern. The pattern knows letters, "." (any letter), "*" after
        one letter, "." or group (as often as you want, also never), "|" (or) and groups in ( ). "*" binds the
        strongest, "|" the weakest: "ab|c*" is "(ab)|((c)*)". Every pattern in the test is correct. Don't use
        re. One way: write a function that reads the pattern from left to right, like in Topic 50, and returns
        for a start place the SET of all places where the match can end.
    ID: Kembalikan True kalau SELURUH teksnya cocok dengan polanya. Polanya mengenal huruf, "." (huruf apa
        pun), "*" setelah satu huruf, "." atau grup (sebanyak apa pun, boleh juga tidak ada), "|" (atau), dan
        grup dalam ( ). "*" mengikat paling kuat, "|" paling lemah: "ab|c*" adalah "(ab)|((c)*)". Setiap pola
        di tes sudah benar. Jangan pakai re. Salah satu cara: tulis fungsi yang membaca polanya dari kiri ke
        kanan, seperti di Topik 50, dan mengembalikan SET berisi semua tempat di mana kecocokannya bisa
        berakhir, dari tempat awal tertentu.
    Example / Contoh: matches("(ab|c)*d", "abccabd")   -> True      matches("a*", "aab")   -> False
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

ADD_ONE = {("start", "0"): ("0", "R", "start"), ("start", "1"): ("1", "R", "start"), ("start", "_"): ("_", "L", "add"),
           ("add", "1"): ("0", "L", "add"), ("add", "0"): ("1", "S", "stop"), ("add", "_"): ("1", "S", "stop")}


class _Film(dict):
    """A program that prints every step it is asked for."""

    def get(self, key, default=None):
        rule = super().get(key, default)
        if rule:
            print(f"  state {key[0]:<6} reads {key[1]}   writes {rule[0]}, moves {rule[1]}, next state {rule[2]}")
        return rule


def show_tape():
    text = "1011"
    print(f"Add 1 to {text} (= {int(text, 2)}) / Tambahkan 1 ke {text} (= {int(text, 2)})\n")
    state, tape = run_tape(_Film(ADD_ONE), text)
    print(f"\nstate {state}, tape {tape} (= {int(tape, 2)})")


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


def _texts(letters, longest):
    return ["".join(row) for size in range(longest + 1) for row in product(letters, repeat=size)]


def _walk(machine, text):
    """The answer of a machine with or without choices, found with sets."""
    def free(states):
        states = set(states)
        while True:
            more = {new for state in states for new in _behind(machine, state, "")} - states
            if not more:
                return states
            states |= more
    states = free({machine["start"]})
    for letter in text:
        states = free({new for state in states for new in _behind(machine, state, letter)})
    return bool(states & set(machine["accept"]))


def _behind(machine, state, letter):
    after = machine["moves"].get((state, letter), set())
    return after if type(after) is set else {after}


def _is_machine(t, label, got):
    t.ok(label, isinstance(got, dict) and set(got) == {"start", "accept", "moves"}, f"expected a machine: a dict with start, accept and moves, got {str(got)[:80]}")
    if t.problem is None:
        t.ok(label, isinstance(got["accept"], (set, frozenset)) and isinstance(got["moves"], dict), "accept must be a set, and moves a dict")
    return t.problem is None


def _same_texts(t, label, got, wanted, letters, longest):
    """The machine must accept exactly the texts for which wanted(text) is True."""
    for text in _texts(letters, longest):
        state = got["start"]
        for letter in text:
            state = got["moves"].get((state, letter))
        t.ok(label, (state in got["accept"]) == wanted(text), f"the text {text!r} should be {'accepted' if wanted(text) else 'refused'}")
        if t.problem:
            return


EVEN = {"start": "even", "accept": {"even"}, "moves": {("even", "a"): "odd", ("odd", "a"): "even", ("even", "b"): "even", ("odd", "b"): "odd"}}
ENDS = {"start": 0, "accept": {2}, "moves": {(0, "a"): 1, (0, "b"): 0, (1, "a"): 1, (1, "b"): 2, (2, "a"): 1, (2, "b"): 0}}
SHORT = {"start": "s", "accept": {"s", "one"}, "moves": {("s", "b"): "one", ("one", "a"): "one"}}
CHOICE = {"start": 0, "accept": {3}, "moves": {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "a"): {2}, (1, "b"): {2}, (2, "a"): {3}, (2, "b"): {3}}}
FREE = {"start": "s", "accept": {"y", "z"}, "moves": {("s", ""): {"x", "y"}, ("x", "a"): {"x", "w"}, ("w", ""): {"z"}, ("y", "b"): {"y"}, ("z", "b"): {"s"}, ("y", ""): {"s"}}}

STUCK = {"start": 0, "accept": {1}, "moves": {(0, "a"): {1, 2}, (2, "b"): {1}}}


def _test_accepts(t):
    for name, machine in (("EVEN", EVEN), ("ENDS", ENDS), ("SHORT", SHORT)):
        for text in _texts("ab", 4) + ["abc", "c"]:
            t.case(f"accepts({name}, {text!r})", accepts, (machine, text), _walk(machine, text))


def _test_divisible(t):
    for n in (3, 1, 2, 5, 7, 12):
        label = f"divisible_machine({n})"
        got = t.call(label, divisible_machine, n)
        if not _is_machine(t, label, got):
            return
        t.ok(label, {state for state, _ in got["moves"]} == set(range(n)) and len(got["moves"]) == 2 * n, f"there should be one move for every state 0 to {n - 1} and the letters '0' and '1', got {len(got['moves'])} moves")
        _same_texts(t, label, got, lambda text: int(text or "0", 2) % n == 0, "01", 8)
        for text in ("1", "10", "11", "101", "1110"):
            t.ok(label, _place(got, text) == int(text, 2) % n, f"after {text!r} (= {int(text, 2)}) the state should be the remainder {int(text, 2) % n}, got {_place(got, text)!r}")


def _test_combine(t):
    for name, first, second, rule, text, count in (("EVEN, ENDS", EVEN, ENDS, lambda a, b: a and b, "a and b", 5), ("EVEN, ENDS", EVEN, ENDS, lambda a, b: a or b, "a or b", 5), ("ENDS, SHORT", ENDS, SHORT, lambda a, b: a and not b, "a and not b", 6), ("SHORT, SHORT", SHORT, SHORT, lambda a, b: not a, "not a", 3)):
        label = f"combine({name}, 'ab', lambda a, b: {text})"
        got = t.call(label, combine, first, second, "ab", rule)
        if not _is_machine(t, label, got):
            return
        t.ok(label, got["start"] == (first["start"], second["start"]), f"the start should be {(first['start'], second['start'])}, got {got['start']!r}")
        _same_texts(t, label, got, lambda word: bool(rule(_walk(first, word), _walk(second, word))), "ab", 6)
        used = {got["start"], *(state for state, _ in got["moves"]), *got["moves"].values()}
        right = {(_place(first, word), _place(second, word)) for word in _texts("ab", 6)}
        t.ok(label, used == right, f"the states should be {sorted(right, key=str)}, got {sorted(used, key=str)}")


def _place(machine, text):
    state = machine["start"]
    for letter in text:
        state = machine["moves"].get((state, letter))
    return state


def _test_reachable(t):
    circle = {"start": 1, "accept": {1}, "moves": {(1, ""): {2}, (2, ""): {3, 4}, (3, ""): {1}, (4, "a"): {5}, (5, ""): {6}, (7, ""): {5}}}
    for name, machine, states, expected in (("circle", circle, {1}, {1, 2, 3, 4}), ("circle", circle, {4}, {4}), ("circle", circle, {4, 7}, {4, 5, 6, 7}), ("circle", circle, set(), set()), ("FREE", FREE, {"s"}, {"s", "x", "y"}), ("FREE", FREE, {"w"}, {"w", "z"}), ("CHOICE", CHOICE, {0, 1}, {0, 1})):
        t.case(f"reachable({machine['moves'] if name == 'circle' else name}, {states})", reachable, (machine, states), expected)


def _test_any(t):
    for name, machine in (("CHOICE", CHOICE), ("FREE", FREE), ("STUCK", STUCK)):
        for text in _texts("ab", 5) + ["c"]:
            t.case(f"accepts_any({name}, {text!r})", accepts_any, (machine, text), _walk(machine, text))
    many = {"start": 0, "accept": {9}, "moves": {(state, "a"): set(range(8)) for state in range(8)} | {(7, "b"): {9}}}
    t.case("accepts_any(a machine with 8 choices per letter, 'a' * 300 + 'b')", accepts_any, (many, "a" * 300 + "b"), True)
    t.case("accepts_any(a machine with 8 choices per letter, 'a' * 300)", accepts_any, (many, "a" * 300), False)


def _test_without(t):
    for name, machine, count in (("CHOICE", CHOICE, 8), ("FREE", FREE, 2), ("STUCK", STUCK, 3)):
        label = f"without_choices({name}, 'ab')"
        got = t.call(label, without_choices, machine, "ab")
        if not _is_machine(t, label, got):
            return
        used = {got["start"], *(state for state, _ in got["moves"]), *got["moves"].values()}
        t.ok(label, all(isinstance(state, frozenset) for state in used), f"every state must be a frozenset, got {next((state for state in used if not isinstance(state, frozenset)), None)!r}")
        _same_texts(t, label, got, lambda text: _walk(machine, text), "ab", 7)
        t.ok(label, len(used - {frozenset()}) == count, f"{count} states can be reached (without the empty one), got {len(used - {frozenset()})}")


def _test_words(t):
    for grammar, longest, expected in (({"S": ["ab", "aSb"]}, 6, ["aaabbb", "aabb", "ab"]), ({"S": ["ab", "aSb"]}, 7, ["aaabbb", "aabb", "ab"]), ({"S": ["a", "b", "aSa", "bSb"]}, 3, ["a", "aaa", "aba", "b", "bab", "bbb"]), ({"S": ["AB"], "A": ["x", "xA"], "B": ["y", "z"]}, 3, ["xxy", "xxz", "xy", "xz"]), ({"S": ["S", "SS", "()", "(S)"]}, 4, ["(())", "()", "()()"]),
                                       ({"S": ["A"], "A": ["S", "B"], "B": ["aB"]}, 5, []), ({"S": ["N", "N+S"], "N": ["1", "2"]}, 3, ["1", "1+1", "1+2", "2", "2+1", "2+2"])):
        t.case(f"words({grammar}, {longest})", words, (grammar, longest), expected)
    got = t.call("words({'S': ['()', '(S)', 'SS']}, 12)", words, {"S": ["()", "(S)", "SS"]}, 12)
    t.ok("words({'S': ['()', '(S)', 'SS']}, 12)", isinstance(got, list) and len(got) == 1 + 2 + 5 + 14 + 42 + 132, "196 words are right")


def _test_tape(t):
    swap = {("start", "a"): ("b", "R", "start"), ("start", "b"): ("a", "R", "start")}
    double = {("start", "1"): ("x", "R", "go"), ("go", "1"): ("1", "R", "go"), ("go", "y"): ("y", "R", "go"), ("go", "_"): ("y", "L", "back"), ("back", "1"): ("1", "L", "back"), ("back", "y"): ("y", "L", "back"), ("back", "x"): ("x", "R", "start"), ("start", "y"): ("y", "S", "stop")}
    left = {("start", "a"): ("a", "L", "start"), ("start", "_"): ("c", "L", "more"), ("more", "_"): ("d", "S", "stop"), ("stop", "d"): ("wrong", "R", "start")}
    for name, program, text, expected in (("ADD_ONE", ADD_ONE, "1011", ("stop", "1100")), ("ADD_ONE", ADD_ONE, "111", ("stop", "1000")), ("ADD_ONE", ADD_ONE, "", ("stop", "1")), ("ADD_ONE", ADD_ONE, "10201", ("start", "10201")), ("swap a and b", swap, "abba", ("start", "baab")), ("double", double, "111", ("stop", "xxxyyy")), ("to the left", left, "ab", ("stop", "dcab")),
                                          ("nothing", {}, "abc", ("start", "abc")), ("nothing", {}, "", ("start", "")), ("erase", {("start", "a"): ("_", "R", "start")}, "aab", ("start", "b")), ("erase", {("start", "a"): ("_", "R", "start")}, "aaa", ("start", "")), ("a hole", {("start", "a"): ("a", "R", "x"), ("x", "a"): ("_", "R", "x")}, "aaab", ("x", "a__b"))):
        t.case(f"run_tape({name}, {text!r})", run_tape, (program, text), expected)
    t.case("run_tape(double, '1' * 20, 2000)", run_tape, (double, "1" * 20, 2000), ("stop", "x" * 20 + "y" * 20))
    t.case("run_tape(ADD_ONE, '1', 4)   (it needs exactly 4 steps)", run_tape, (ADD_ONE, "1", 4), ("stop", "10"))
    for name, program, text, limit in (("turn around forever", {("start", "a"): ("a", "S", "start")}, "a", 500), ("run away", {("start", "_"): ("_", "R", "start")}, "", 500), ("ADD_ONE", ADD_ONE, "1", 3)):
        label = f"run_tape({name}, {text!r}, {limit})"
        try:
            got = t.call(label, run_tape, program, text, limit)
        except TimeoutError:
            continue
        t.fail(label, f"expected a TimeoutError after {limit} steps, got {got!r}")


def _test_smallest(t):
    rng = random.Random(5)
    double = {"start": 0, "accept": {2, 3, 7}, "moves": {(0, "a"): 1, (0, "b"): 4, (1, "a"): 5, (1, "b"): 2, (2, "a"): 5, (2, "b"): 4, (3, "a"): 1, (3, "b"): 0, (4, "a"): 5, (4, "b"): 0, (5, "a"): 1, (5, "b"): 3, (6, "a"): 7, (6, "b"): 6, (7, "a"): 6, (7, "b"): 7}}
    row = {"start": 0, "accept": {6}, "moves": {(place, letter): min(place + 1, 6) if letter == "a" else place for place in range(7) for letter in "ab"}}
    messy = {"start": 0, "accept": {state for state in range(30) if state % 3 == 0}, "moves": {(state, letter): (state + step) % 30 for state in range(30) for letter, step in (("a", 1), ("b", 7))}}
    several = {"start": 0, "accept": set(rng.sample(range(12), 5)), "moves": {(state, letter): rng.randrange(12) for state in range(12) for letter in "ab"}}
    for name, machine, count in (("ENDS with 3 states too many", double, 3), ("6 times a", row, 7), ("30 states that count to 3", messy, 3), ("EVEN", EVEN, 2), ("everything", {**EVEN, "accept": {"even", "odd"}}, 1), ("nothing", {**EVEN, "accept": set()}, 1), ("12 random states", several, None)):
        label = f"smallest(machine, 'ab')   ({name})"
        got = t.call(label, smallest, machine, "ab")
        if not _is_machine(t, label, got):
            return
        _same_texts(t, label, got, lambda text: _walk(machine, text), "ab", 8)
        used = {got["start"], *(state for state, _ in got["moves"]), *got["moves"].values()}
        fewest = count or len({tuple(_walk({**machine, "start": _place(machine, start)}, text) for text in _texts("ab", 7)) for start in _texts("ab", 7)})
        t.ok(label, len(used) == fewest, f"{fewest} states are enough, got {len(used)}")
        t.ok(label, got["accept"] <= used, f"accept contains states that don't exist: {got['accept'] - used}")


def _test_matches(t):
    patterns = ("(ab|c)*d", "a*", "ab|c*", "a.c", ".*b.", "", "(a|b)*abb", "((a))", "(a|)b", "(a*b*)*c", "a|b|cc", "(a|b)(b|c)*", "|a", "()a", "(a*)*", "(ab*|b)*c")
    for pattern in patterns:
        right = re.compile(pattern)
        for text in ["abccabd", "aab", "abcd", "ccd", "d"] + _texts("abc", 4):
            t.case(f"matches({pattern!r}, {text!r})", matches, (pattern, text), right.fullmatch(text) is not None)
    t.case("matches('(a*)*b', 'a' * 22)   (trying the ways one after the other takes too long here)", matches, ("(a*)*b", "a" * 22), False)
    t.case("matches('(a|a)*b', 'a' * 200 + 'b')", matches, ("(a|a)*b", "a" * 200 + "b"), True)


if __name__ == "__main__":
    if "--tape" in sys.argv:
        show_tape()
        raise SystemExit
    _check_all("Topic 56", [
        (accepts, _test_accepts, (), ()),
        (divisible_machine, _test_divisible, (), ()),
        (combine, _test_combine, (), ()),
        (reachable, _test_reachable, (), ()),
        (accepts_any, _test_any, ("reachable",), ()),
        (without_choices, _test_without, (), ()),
        (words, _test_words, (), ()),
        (run_tape, _test_tape, (), ()),
        (smallest, _test_smallest, (), ()),
        (matches, _test_matches, (), ("re", "fullmatch", "compile", "eval", "exec")),
    ])
