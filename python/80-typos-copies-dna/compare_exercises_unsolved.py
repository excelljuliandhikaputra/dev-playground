"""
Topic 80 - Typos, Copies, and DNA Exercises (UNSOLVED)
Topik 80 - Latihan Salah Ketik, Salinan, dan DNA (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python compare_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python compare_exercises_solved.py --diff compare_exercises_unsolved.py
       compare_exercises_solved.py Your Exercise 9 shows what you changed in a file, like `git diff`. It works
       with any two text files.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python compare_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python compare_exercises_solved.py --diff compare_exercises_unsolved.py
       compare_exercises_solved.py Soal 9 buatanmu menunjukkan apa yang kamu ubah di sebuah file, seperti `git
       diff`. Bisa untuk dua file teks apa pun.

Rules / Aturan:
    - Only use the standard library, but not difflib. / Hanya pakai library standar, tapi bukan difflib.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as compare_exercises_solved.py. / Simpan jawabanmu sebagai compare_exercises_solved.py.
"""

import re
import sys
from pathlib import Path

# Three letters of DNA -> one letter of a protein, "*" = stop / tiga huruf DNA -> satu huruf protein, "*" =
# berhenti (Exercise 6)
CODE = {a + b + c: "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"[16 * i + 4 * j + k] for i, a in enumerate("TCAG") for j, b in enumerate("TCAG") for k, c in enumerate("TCAG")}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def different_places(a, b):
    """
    Exercise 1 / Soal 1: Spot the difference. (Hamming distance)
    EN: At how many places do the two texts have different letters? If they don't have the same length, return None.
    ID: Di berapa tempat kedua teks punya huruf yang berbeda? Kalau panjangnya tidak sama, kembalikan None.
    Example / Contoh: different_places("GATTACA", "GACTATA")   -> 2
    """
    pass


def other_strand(dna):
    """
    Exercise 2 / Soal 2: The other side of the ladder.
    EN: DNA has two strands. Opposite an A there is always a T, opposite a C always a G, and the other way
        round. The second strand is read backwards. Return the second strand, so that it can be read from left
        to right.
    ID: DNA punya dua untai. Di seberang A selalu ada T, di seberang C selalu ada G, dan sebaliknya. Untai
        kedua dibaca dari belakang. Kembalikan untai kedua, supaya bisa dibaca dari kiri ke kanan.
    Example / Contoh: other_strand("AACG")   -> "CGTT"
    """
    pass


def find_almost(text, pattern, mistakes):
    """
    Exercise 3 / Soal 3: Find it, even with typos.
    EN: Return the list of all positions (indexes) where `pattern` begins in `text`, if up to `mistakes`
        letters may be different. The places may overlap.
    ID: Kembalikan list berisi semua posisi (index) tempat `pattern` mulai di `text`, kalau paling banyak
        `mistakes` huruf boleh berbeda. Tempatnya boleh saling tumpang tindih.
    Example / Contoh: find_almost("banana bandana", "ana", 0)   -> [1, 3, 11],   find_almost("cat cut cow",
        "cat", 1)
        -> [0, 4]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def edit_distance(a, b):
    """
    Exercise 4 / Soal 4: How many typos? (Levenshtein distance)
    EN: You may change a letter, insert a letter, or delete a letter. Each of these costs 1. Return the
        smallest number of steps that turn text `a` into text `b`. The texts can have 300 letters.
    ID: Kamu boleh mengganti satu huruf, menyisipkan satu huruf, atau menghapus satu huruf. Masing-masing
        biayanya 1. Kembalikan jumlah langkah terkecil yang mengubah teks `a` menjadi teks `b`. Teksnya bisa
        berisi 300 huruf.
    Example / Contoh: edit_distance("kitten", "sitting")   -> 3
    """
    pass


def correct(word, known):
    """
    Exercise 5 / Soal 5: Did you mean ...? (spelling correction)
    EN: known is a dictionary: word -> how often people use it. If `word` is in it, return it. Otherwise
        return the known word with the smallest edit distance (Exercise 4); if several are equally near, the
        one that is used most often; then the first one in alphabetical order. If the smallest distance is
        larger than 2, return None.
    ID: known adalah dictionary: kata -> seberapa sering orang memakainya. Kalau `word` ada di sana,
        kembalikan kata itu. Kalau tidak, kembalikan kata yang dikenal dengan edit distance terkecil (Soal 4);
        kalau beberapa sama dekatnya, yang paling sering dipakai; lalu yang pertama menurut alfabet. Kalau
        jarak terkecilnya lebih dari 2, kembalikan None.
    Example / Contoh: correct("makn", {"makan": 90, "main": 70, "malam": 80})   -> "makan"
    """
    pass


def protein(dna):
    """
    Exercise 6 / Soal 6: Read the plan of life.
    EN: Look for the first "ATG" in the DNA. From there on (including the ATG), always read three letters and
        look them up in the dictionary CODE (at the top of this file). Stop when CODE says "*", or when fewer
        than three letters are left. Return the letters without the "*". If there is no "ATG", return "".
    ID: Cari "ATG" pertama di DNA itu. Dari sana (termasuk ATG-nya), selalu baca tiga huruf dan cari di
        dictionary CODE (di bagian atas file ini). Berhenti kalau CODE mengatakan "*", atau kalau hurufnya
        tinggal kurang dari tiga. Kembalikan huruf-hurufnya tanpa "*". Kalau tidak ada "ATG", kembalikan "".
    Example / Contoh: protein("CCATGGCTTGGTAACC")   -> "MAW"
    """
    pass


def copied_part(a, b, size):
    """
    Exercise 7 / Soal 7: Did you write this yourself? (plagiarism)
    EN: Take the words of both texts: only letters and digits, all in small letters (re.findall(r"\\w+",
        ...)). Make the set of all pieces with `size` words that follow each other. Return the number of
        pieces that are in both sets, divided by the number of pieces that are in at least one of them,
        rounded to 4 places. If there are no pieces at all, return 0.
    ID: Ambil kata-kata dari kedua teks: hanya huruf dan angka, semuanya huruf kecil (re.findall(r"\\w+",
        ...)). Buat set berisi semua potongan dengan `size` kata yang berurutan. Kembalikan jumlah potongan
        yang ada di kedua set, dibagi jumlah potongan yang ada di minimal satu set, dibulatkan 4 angka. Kalau
        tidak ada potongan sama sekali, kembalikan 0.
    Example / Contoh: copied_part("I like green tea.", "You like green tea", 2)
        -> 0.5   ("like green", "green tea" of 4 / dari 4)
    """
    pass


def longest_copy(a, b):
    """
    Exercise 8 / Soal 8: The longest piece that both have.
    EN: Return the longest text that appears in both texts without a gap. If several are equally long, return
        the one that begins first in `a`. If they have nothing in common, return "". The texts can have 1,000
        letters, so a list of all pieces of all lengths is too large.
    ID: Kembalikan teks terpanjang yang muncul di kedua teks tanpa celah. Kalau beberapa sama panjangnya,
        kembalikan yang mulai paling dulu di `a`. Kalau tidak ada yang sama, kembalikan "". Teksnya bisa
        berisi 1.000 huruf, jadi list berisi semua potongan dari semua panjang terlalu besar.
    Example / Contoh: longest_copy("the green tea", "a green tree")   -> " green t"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def diff(old, new):
    """
    Exercise 9 / Soal 9 (Challenge): Write your own `git diff`.
    EN: old and new are lists of lines. Return a list of tuples (sign, line) that explains how to get from old
        to new: (" ", line) = the line stays, ("-", line) = it is deleted from old, ("+", line) = it is new.
        If you read only " " and "-", you get old; if you read only " " and "+", you get new. As many lines as
        possible must stay. There is often more than one right answer, and each of them is accepted. The lists
        can have 400 lines.
    ID: old dan new adalah list berisi baris. Kembalikan list berisi tuple (sign, line) yang menjelaskan cara
        mengubah old menjadi new: (" ", line) = barisnya tetap, ("-", line) = dihapus dari old, ("+", line) =
        baru. Kalau kamu hanya membaca " " dan "-", kamu mendapat old; kalau kamu hanya membaca " " dan "+",
        kamu mendapat new. Sebanyak mungkin baris harus tetap. Sering kali ada lebih dari satu jawaban yang
        benar, dan semuanya diterima. List-nya bisa berisi 400 baris.
    Example / Contoh: diff(["a", "b", "c"], ["a", "x", "c"])   -> [(" ", "a"), ("-", "b"), ("+", "x"), (" ", "c")]
    """
    pass


def put_together(pieces, overlap):
    """
    Exercise 10 / Soal 10 (Challenge): The torn letter. (genome assembly)
    EN: Machines can't read long DNA at once, only many short pieces. pieces is a list of different texts in
        the wrong order. Except for the first piece of the original, every piece begins with exactly the
        `overlap` letters with which the piece before it ends. No two pieces begin with the same `overlap`
        letters, and every piece is longer than `overlap`. Return the original text. There can be 20,000
        pieces, so don't compare each piece with each other.
    ID: Mesin tidak bisa membaca DNA panjang sekaligus, hanya banyak potongan pendek. pieces adalah list
        berisi teks yang berbeda-beda dengan urutan yang salah. Kecuali potongan pertama dari teks aslinya,
        setiap potongan mulai dengan tepat `overlap` huruf yang menjadi akhir dari potongan sebelumnya. Tidak
        ada dua potongan yang mulai dengan `overlap` huruf yang sama, dan setiap potongan lebih panjang dari
        `overlap`. Kembalikan teks aslinya. Bisa ada 20.000 potongan, jadi jangan membandingkan setiap
        potongan dengan setiap potongan lain.
    Example / Contoh: put_together(["TACAGG", "GATTA", "GGCC"], 2)   -> "GATTACAGGCC"
    """
    pass


# ---------------------------------------------------------------------------
# --diff OLD NEW: compare two files / bandingkan dua file
# ---------------------------------------------------------------------------

def show_diff(old_name, new_name):
    old, new = (Path(name).read_text(encoding="utf-8").splitlines() for name in (old_name, new_name))
    start = 0      # the same lines at both ends don't need a table / baris yang sama di kedua ujung tidak butuh tabel
    while start < min(len(old), len(new)) and old[start] == new[start]:
        start += 1
    end = 0
    while end < min(len(old), len(new)) - start and old[-1 - end] == new[-1 - end]:
        end += 1
    changes = diff(old[start:len(old) - end], new[start:len(new) - end])
    line = start
    for place, (sign, text) in enumerate(changes):
        line += sign != "-"
        if any(near != " " for near, _ in changes[max(0, place - 2):place + 3]):
            print(f"{line if sign != '-' else '':>5} {sign} {text}")
    signs = [sign for sign, _ in changes]
    print(f"\n{signs.count('+')} new lines / baris baru, {signs.count('-')} deleted / dihapus")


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


def _test_places(t):
    for a, b, expected in (("GATTACA", "GACTATA", 2), ("", "", 0), ("a", "ab", None), ("ab", "", None), ("abc", "cab", 3), ("Tea", "tea", 1), ("same", "same", 0)):
        t.case(f"different_places({a!r}, {b!r})", different_places, (a, b), expected)


def _test_strand(t):
    for dna, expected in (("AACG", "CGTT"), ("", ""), ("GATTACA", "TGTAATC"), ("ATAT", "ATAT"), ("CCCGT", "ACGGG")):
        t.case(f"other_strand({dna!r})", other_strand, (dna,), expected)


def _test_almost(t):
    for text, pattern, mistakes, expected in (('banana bandana', 'ana', 0, [1, 3, 11]), ('cat cut cow', 'cat', 1, [0, 4]), ('aaaa', 'aa', 0, [0, 1, 2]), ('abc', 'abcd', 4, []), ('abc', 'xyz', 3, [0]), ('abc', 'abd', 0, []), ('GTTGGTGATCATCCACTCCCGGCCGGAGAAACGGGAGTAC', 'ACG', 1, [14, 18, 22, 30]), ('TGATCGGTGAATCAAACAGGTAAGTCTTCCCTTCAACTGG', 'TTGA', 2, [3, 6, 7, 10, 11, 19, 26, 31, 32, 36]), ('tea', 'tea', 0, [0])):
        t.case(f"find_almost({text!r}, {pattern!r}, {mistakes})", find_almost, (text, pattern, mistakes), expected)


def _test_edit(t):
    for a, b, expected in (('kitten', 'sitting', 3), ('', '', 0), ('', 'abc', 3), ('abc', '', 3), ('saya', 'saya', 0), ('makn', 'makan', 1), ('flaw', 'lawn', 2), ('abcdef', 'azced', 3), ('Sunday', 'Saturday', 3), ('ab', 'ba', 2), ('aaa', 'a', 2), ('bcccbacaccbb', 'cbacabbbb', 5), ('aaababbbbbaaaa', 'aaabbabaaaaaab', 5), ('abcxyz', 'xyzabc', 6), ('GGAGCCGTTTATTTAAAGTCCGGGGTCTCCAGAGCTTGCATAGTCCGGGATTCCGGCAAATATACTTGGCAAAATCAGCCAGAAAATTACCGACGCAGGCGGAACGCTGTCGGACTATACAACCGTGTACAAGGTGTCGAGTGGACCCATTACAGGTCGCATAGTGGCAAGTTTGCGGTATAGAACATCATCTTGATAATTTGAGACGCCCGGGTCCCCGAGCTTGGTTCCGCCCGAATTATCTATTGATAAGTAGTACCTGCGCTTTGTAGGGGGGGTCCGATGACTGGGGCCAAAAAT', 'ACTAACTAGGAGGTATAATGAAGCACTTTTCGAAAATGCATAACTAGTCGACTTTACGAAATAGACGCATGCTAGCTAGCCGGTTCCAAGGTTTGCACCGGGAGTTCGCCACCTCACTCGAGACCAATAAAAGGATAGCTTTGTTCTATGACGTGTTATACGGAACCCCTCTTTCTTGTTGACACTGTGATTAGCTTTCTTACCCTTGCTCCTTTTCTCTCGATTGGCATTTGAAGGGCAACCACACGCAAGAGGGGAAGTTATGCATCGGTGAGGTTCA', 157)):
        t.case(f"edit_distance({a!r}, {b!r})", edit_distance, (a, b), expected)


def _test_correct(t):
    known = {"makan": 90, "main": 70, "malam": 80, "minum": 85, "mandi": 60, "saya": 99, "sapi": 20, "kopi": 50, "topi": 40}
    for word, words, expected in (('makn', {'makan': 90, 'main': 70, 'malam': 80}, 'makan'), ('main', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, 'main'), ('opi', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, 'kopi'), ('maan', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, 'makan'), ('komputer', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, None), ('sayaaa', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, 'saya'), ('sayaaaa', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, None), ('x', {}, None), ('bat', {'cat': 5, 'rat': 5, 'bar': 4}, 'cat'), ('cta', {'cat': 1, 'dog': 100}, 'cat'), ('mamam', {'makan': 90, 'main': 70, 'malam': 80, 'minum': 85, 'mandi': 60, 'saya': 99, 'sapi': 20, 'kopi': 50, 'topi': 40}, 'malam'), ('sap', {'sapi': 1, 'sape': 1}, 'sape')):
        t.case(f"correct({word!r}, {words})", correct, (word, words), expected)


def _test_protein(t):
    for dna, expected in (('CCATGGCTTGGTAACC', 'MAW'), ('', ''), ('CCCC', ''), ('ATG', 'M'), ('ATGTAA', 'M'), ('AATGCATGA', 'MH'), ('ATGGCTTG', 'MA'), ('GGATGAAATTTCCCGGGTAGATGAAA', 'MKFPG'), ('ATGCTGATAG', 'MLI'), ('GATGA', 'M'), ('ACCGTGATGAGTAGGCATGCGCGTCACGTGTGAATGACTGTGGTCTGCG', 'MSRHARHV'), ('ATCGCCATGTCGCGGGCGATCGTTCTCTAATCAGGCTCCCTTCGAGGTG', 'MSRAIVL'), ('ATCGTAATGTGTTATTGTCTCCAGTTACCCTACCATCACTAAGCTTGGT', 'MCYCLQLPYHH')):
        t.case(f"protein({dna!r})", protein, (dna,), expected)


def _test_copied(t):
    for a, b, size, expected in (('I like green tea.', 'You like green tea', 2, 0.5), ('', '', 2, 0), ('one two', 'one two', 3, 0), ('one two', 'ONE, two!', 2, 1.0), ('a b a b a', 'a b', 2, 0.5), ('the sky is blue and the sea is blue', 'the sea is blue and the sky is grey', 3, 0.5556), ('red red red', 'red', 1, 1.0), ('tea', 'coffee', 1, 0.0), ('we met in 2024 at noon', 'we met in 2025 at noon', 2, 0.4286)):
        t.case(f"copied_part({a!r}, {b!r}, {size})", copied_part, (a, b, size), expected)


def _test_longest(t):
    for a, b, expected in (('the green tea', 'a green tree', ' green t'), ('', '', ''), ('abc', 'xyz', ''), ('ax', 'ya', 'a'), ('abc', 'abc', 'abc'), ('xabyab', 'ab', 'ab'), ('abXcd', 'cdYab', 'ab'), ('cdXab', 'abYcd', 'cd'), ('mississippi', 'missouri', 'miss'), ('aaaabababaabbaabaaabbbaababbbabbbbabaaba', 'bbbbbbabaababbbbbbabbbbabbabbaabaabbbaba', 'bbbabbbbab'), ('TACTCCACAATTCCAAGTAGACTAATCATTTGCTCCATCCATGTGTTTGAGGGGTATAGG', 'TCGCCCAGTGGATATTAATGGACCTCTCGCTTCACTCGACCGGCGATATCTGCGGGAGGG', 'GAGGG'), ('aaaa', 'aa', 'aa')):
        t.case(f"longest_copy({a!r}, {b!r})", longest_copy, (a, b), expected)
    many = "".join(str(number) for number in range(370))
    t.case("two texts with 1,000 letters / dua teks dengan 1.000 huruf", longest_copy, ("x" + many + "y", "z" + many + "q"), many)


def _test_diff(t):
    for old, new, stay in ((['a', 'b', 'c'], ['a', 'x', 'c'], 2), ([], [], 0), (['a'], ['b'], 0), (['a', 'b'], ['a', 'c'], 1), (['a'], [], 0), ([], ['a', 'b'], 0), (['a', 'b'], ['b', 'a'], 1), (['x', 'a', 'b', 'c'], ['a', 'b', 'c', 'x'], 3), (['a', 'a', 'b'], ['a', 'b', 'b'], 2), (['a', 'b', 'c', 'a', 'b', 'b', 'a'], ['c', 'b', 'a', 'b', 'a', 'c'], 4), (['same', 'same', 'same'], ['same', 'same', 'same'], 3), (['d', 'b', 'c', 'd', 'c', 'd', 'b', 'c', 'a', 'a', 'd', 'd', 'a', 'b'], ['c', 'c', 'b', 'a', 'b', 'b', 'd', 'a', 'b', 'c', 'd', 'a', 'b', 'd', 'b', 'a'], 8), (['line 27', 'line 3', 'line 30', 'line 37', 'line 29', 'line 18', 'line 54', 'line 49', 'line 54', 'line 22', 'line 24', 'line 46', 'line 40', 'line 0', 'line 31', 'line 14', 'line 13', 'line 10', 'line 8', 'line 32', 'line 51', 'line 47', 'line 22', 'line 1', 'line 45', 'line 10', 'line 27', 'line 20', 'line 57', 'line 2', 'line 32', 'line 30', 'line 38', 'line 49', 'line 8', 'line 0', 'line 6', 'line 56', 'line 37', 'line 39', 'line 20', 'line 42', 'line 25', 'line 56', 'line 12', 'line 35', 'line 46', 'line 39', 'line 47', 'line 37', 'line 45', 'line 0', 'line 42', 'line 10', 'line 33', 'line 47', 'line 8', 'line 21', 'line 20', 'line 18', 'line 24', 'line 37', 'line 56', 'line 32', 'line 57', 'line 49', 'line 11', 'line 45', 'line 19', 'line 30', 'line 1', 'line 15', 'line 25', 'line 1', 'line 16', 'line 53', 'line 37', 'line 51', 'line 10', 'line 24', 'line 2', 'line 52', 'line 10', 'line 56', 'line 58', 'line 6', 'line 41', 'line 6', 'line 18', 'line 11', 'line 43', 'line 41', 'line 13', 'line 35', 'line 44', 'line 41', 'line 4', 'line 20', 'line 38', 'line 39', 'line 8', 'line 5', 'line 45', 'line 23', 'line 26', 'line 5', 'line 36', 'line 19', 'line 1', 'line 33', 'line 44', 'line 54', 'line 43', 'line 24', 'line 12', 'line 16', 'line 15', 'line 32', 'line 51', 'line 51', 'line 54', 'line 24', 'line 23', 'line 39', 'line 49', 'line 31', 'line 54', 'line 46', 'line 56', 'line 16', 'line 40', 'line 31', 'line 18', 'line 29', 'line 9', 'line 43', 'line 42', 'line 37', 'line 40', 'line 33', 'line 48', 'line 11', 'line 39', 'line 28', 'line 24', 'line 46', 'line 32', 'line 29', 'line 11', 'line 56', 'line 44', 'line 57', 'line 16', 'line 46', 'line 3', 'line 3', 'line 53', 'line 24', 'line 38', 'line 0', 'line 6', 'line 55', 'line 36', 'line 10', 'line 21', 'line 11', 'line 44', 'line 8', 'line 15', 'line 58', 'line 42', 'line 24', 'line 46', 'line 11', 'line 6', 'line 23', 'line 5', 'line 15', 'line 14', 'line 4', 'line 49', 'line 26', 'line 32', 'line 19', 'line 45', 'line 17', 'line 36', 'line 23', 'line 22', 'line 6', 'line 41', 'line 38', 'line 30', 'line 53', 'line 7', 'line 31', 'line 29', 'line 19', 'line 23', 'line 38', 'line 17', 'line 13', 'line 31', 'line 48', 'line 2', 'line 28', 'line 52', 'line 52', 'line 56', 'line 6', 'line 13', 'line 58', 'line 37', 'line 1', 'line 17', 'line 42', 'line 34', 'line 17', 'line 46', 'line 19', 'line 9', 'line 53', 'line 24', 'line 37', 'line 51', 'line 10', 'line 44', 'line 59', 'line 59', 'line 24', 'line 18', 'line 56', 'line 6', 'line 43', 'line 40', 'line 43', 'line 51', 'line 20', 'line 25', 'line 29', 'line 43', 'line 17', 'line 48', 'line 20', 'line 6', 'line 24', 'line 5', 'line 20', 'line 50', 'line 33', 'line 2', 'line 20', 'line 14', 'line 32', 'line 13', 'line 23', 'line 16', 'line 6', 'line 51', 'line 32', 'line 52', 'line 36', 'line 24', 'line 31', 'line 35', 'line 18', 'line 13', 'line 19', 'line 10', 'line 2', 'line 8', 'line 38', 'line 2', 'line 42', 'line 20', 'line 38', 'line 0', 'line 41', 'line 38', 'line 22', 'line 19', 'line 52', 'line 0', 'line 31', 'line 2', 'line 10', 'line 26', 'line 37', 'line 2', 'line 9', 'line 47', 'line 22', 'line 47', 'line 57', 'line 45', 'line 16', 'line 51', 'line 50', 'line 49', 'line 24', 'line 6', 'line 45', 'line 24', 'line 15', 'line 6', 'line 22', 'line 56', 'line 7', 'line 39', 'line 3', 'line 48', 'line 31', 'line 33', 'line 46', 'line 18', 'line 47', 'line 18', 'line 27', 'line 40', 'line 29', 'line 18', 'line 48', 'line 57', 'line 56', 'line 48', 'line 15', 'line 5', 'line 55', 'line 53', 'line 38', 'line 52', 'line 34', 'line 27', 'line 16', 'line 35', 'line 7', 'line 48', 'line 14', 'line 12', 'line 45', 'line 5', 'line 24', 'line 47', 'line 39', 'line 39', 'line 30', 'line 42', 'line 5', 'line 7', 'line 46', 'line 45', 'line 5', 'line 2', 'line 52', 'line 50', 'line 18', 'line 40', 'line 42', 'line 6', 'line 35', 'line 39', 'line 59', 'line 51', 'line 22', 'line 32', 'line 8', 'line 7', 'line 6', 'line 36', 'line 33', 'line 46', 'line 33', 'line 29', 'line 49', 'line 53', 'line 30', 'line 19', 'line 59', 'line 25', 'line 16', 'line 46', 'line 12', 'line 29', 'line 32', 'line 25', 'line 19', 'line 25', 'line 45', 'line 7', 'line 25', 'line 10', 'line 11', 'line 47', 'line 19', 'line 38', 'line 35', 'line 16', 'line 51', 'line 35', 'line 23'], ['line 46', 'line 11', 'line 27', 'line 3', 'line 30', 'line 28', 'line 37', 'line 29', 'line 30', 'line 54', 'line 54', 'line 8', 'line 22', 'line 21', 'line 24', 'line 46', 'line 51', 'line 40', 'line 51', 'line 18', 'line 0', 'line 14', 'line 13', 'line 10', 'line 8', 'line 32', 'line 51', 'line 47', 'line 22', 'line 1', 'line 45', 'line 10', 'line 20', 'line 57', 'line 20', 'line 2', 'line 32', 'line 30', 'line 38', 'line 4', 'line 49', 'line 8', 'line 0', 'line 6', 'line 56', 'line 37', 'line 39', 'line 43', 'line 20', 'line 42', 'line 23', 'line 56', 'line 12', 'line 46', 'line 39', 'line 47', 'line 45', 'line 2', 'line 0', 'line 42', 'line 33', 'line 47', 'line 8', 'line 20', 'line 18', 'line 24', 'line 37', 'line 56', 'line 32', 'line 57', 'line 45', 'line 19', 'line 1', 'line 15', 'line 25', 'line 1', 'line 16', 'line 40', 'line 53', 'line 37', 'line 51', 'line 10', 'line 24', 'line 52', 'line 10', 'line 56', 'line 6', 'line 41', 'line 6', 'line 2', 'line 18', 'line 11', 'line 43', 'line 41', 'line 13', 'line 35', 'line 44', 'line 41', 'line 20', 'line 38', 'line 39', 'line 9', 'line 23', 'line 5', 'line 38', 'line 45', 'line 23', 'line 5', 'line 26', 'line 5', 'line 36', 'line 33', 'line 1', 'line 33', 'line 54', 'line 43', 'line 21', 'line 34', 'line 10', 'line 24', 'line 12', 'line 51', 'line 54', 'line 5', 'line 24', 'line 23', 'line 39', 'line 48', 'line 49', 'line 10', 'line 31', 'line 54', 'line 46', 'line 56', 'line 40', 'line 31', 'line 18', 'line 29', 'line 9', 'line 50', 'line 43', 'line 54', 'line 37', 'line 42', 'line 37', 'line 33', 'line 48', 'line 11', 'line 39', 'line 28', 'line 24', 'line 46', 'line 29', 'line 56', 'line 21', 'line 52', 'line 57', 'line 16', 'line 46', 'line 3', 'line 3', 'line 53', 'line 24', 'line 0', 'line 6', 'line 55', 'line 36', 'line 10', 'line 21', 'line 11', 'line 44', 'line 15', 'line 58', 'line 42', 'line 24', 'line 46', 'line 11', 'line 6', 'line 2', 'line 23', 'line 5', 'line 15', 'line 14', 'line 4', 'line 49', 'line 26', 'line 19', 'line 45', 'line 8', 'line 17', 'line 36', 'line 23', 'line 22', 'line 6', 'line 41', 'line 38', 'line 30', 'line 53', 'line 7', 'line 31', 'line 29', 'line 23', 'line 28', 'line 32', 'line 38', 'line 17', 'line 13', 'line 31', 'line 48', 'line 2', 'line 28', 'line 52', 'line 56', 'line 6', 'line 13', 'line 58', 'line 37', 'line 1', 'line 9', 'line 17', 'line 19', 'line 2', 'line 9', 'line 53', 'line 39', 'line 51', 'line 10', 'line 44', 'line 20', 'line 59', 'line 59', 'line 24', 'line 18', 'line 56', 'line 6', 'line 43', 'line 40', 'line 34', 'line 43', 'line 51', 'line 29', 'line 20', 'line 25', 'line 29', 'line 43', 'line 17', 'line 48', 'line 20', 'line 5', 'line 20', 'line 50', 'line 33', 'line 36', 'line 20', 'line 14', 'line 13', 'line 27', 'line 40', 'line 23', 'line 16', 'line 18', 'line 6', 'line 51', 'line 32', 'line 52', 'line 36', 'line 31', 'line 9', 'line 4', 'line 35', 'line 18', 'line 13', 'line 20', 'line 43', 'line 33', 'line 17', 'line 19', 'line 58', 'line 43', 'line 10', 'line 2', 'line 8', 'line 2', 'line 42', 'line 9', 'line 20', 'line 38', 'line 14', 'line 38', 'line 19', 'line 0', 'line 31', 'line 2', 'line 10', 'line 26', 'line 37', 'line 59', 'line 9', 'line 22', 'line 57', 'line 45', 'line 16', 'line 51', 'line 50', 'line 24', 'line 6', 'line 45', 'line 24', 'line 15', 'line 6', 'line 22', 'line 7', 'line 39', 'line 3', 'line 48', 'line 46', 'line 31', 'line 33', 'line 18', 'line 3', 'line 18', 'line 8', 'line 40', 'line 29', 'line 18', 'line 48', 'line 57', 'line 56', 'line 48', 'line 15', 'line 53', 'line 38', 'line 34', 'line 40', 'line 35', 'line 27', 'line 16', 'line 58', 'line 35', 'line 7', 'line 48', 'line 14', 'line 12', 'line 18', 'line 45', 'line 5', 'line 36', 'line 24', 'line 47', 'line 39', 'line 39', 'line 13', 'line 42', 'line 5', 'line 7', 'line 46', 'line 45', 'line 5', 'line 52', 'line 50', 'line 18', 'line 40', 'line 42', 'line 6', 'line 10', 'line 35', 'line 39', 'line 51', 'line 32', 'line 8', 'line 7', 'line 6', 'line 36', 'line 33', 'line 34', 'line 41', 'line 46', 'line 33', 'line 49', 'line 53', 'line 30', 'line 59', 'line 25', 'line 12', 'line 32', 'line 25', 'line 45', 'line 7', 'line 25', 'line 10', 'line 11', 'line 27', 'line 38', 'line 35', 'line 16', 'line 51', 'line 23'], 327)):
        label = f"diff({old}, {new})" if len(old) < 30 else f"{len(old)} and {len(new)} lines / baris"
        got = t.call(label, diff, old, new)
        if not isinstance(got, list) or not all(isinstance(pair, tuple) and len(pair) == 2 and pair[0] in (" ", "-", "+") for pair in got):
            t.fail(label, f"expected a list of tuples (sign, line), got {got!r}")
            continue
        for name, signs, lines in (("old", " -", old), ("new", " +", new)):
            read = [line for sign, line in got if sign in signs]
            t.ok(label, read == lines, f"reading only {signs[0]!r} and {signs[1]!r} should give {name}, but it gives {read}")
        count = sum(sign == " " for sign, _ in got)
        t.ok(label, count == stay, f"{stay} lines can stay, but only {count} do")


def _test_together(t):
    for pieces, overlap, expected in ((['TACAGG', 'GATTA', 'GGCC'], 2, 'GATTACAGGCC'), (['only'], 2, 'only'), (['bcd', 'abc'], 2, 'abcd'), (['d stormy', ' a dar', 'it was a', ' dark an', 'abaya', 'ormy night', 'ight in S', 'as a d', 'k and st', 'in Surabay'], 4, 'it was a dark and stormy night in Surabaya'), (['ACCAATGTGA', 'GTTTCAGAAGCG', 'GAGAGAATCA', 'TGTGATACCGCC', 'ATCCGACCAA', 'TCTAACTGGCT', 'AATCACTCT', 'GCTTTGAGAG', 'AAGCGCTTT', 'TGGCTGATCCG', 'ACTCTAA', 'CCGCCTGGGT', 'TGGGTAATT'], 5, 'GTTTCAGAAGCGCTTTGAGAGAATCACTCTAACTGGCTGATCCGACCAATGTGATACCGCCTGGGTAATT'), (['ick brow', 'jumps ove', ' a laz', 'lazy dog', 'n fox jum', 'over a ', 'the quick', 'rown f'], 3, 'the quick brown fox jumps over a lazy dog')):
        t.case(f"put_together({pieces}, {overlap})", put_together, (pieces, overlap), expected)
    text = "".join(chr(97 + number % 26) + f"{number:05}" for number in range(20000))
    pieces = [text[place:place + 12] for place in range(0, len(text) - 6, 6)]
    pieces = [pieces[number * 7919 % len(pieces)] for number in range(len(pieces))]
    label = f"{len(pieces)} pieces / potongan"
    t.ok(label, t.call(label, put_together, pieces, 6) == text, "a wrong text / teksnya salah")


if __name__ == "__main__":
    if "--diff" in sys.argv:
        show_diff(*sys.argv[sys.argv.index("--diff") + 1:][:2])
        raise SystemExit
    _check_all("Topic 80", [
        (different_places, _test_places, (), ()),
        (other_strand, _test_strand, (), ()),
        (find_almost, _test_almost, (), ()),
        (edit_distance, _test_edit, (), ()),
        (correct, _test_correct, (), ()),
        (protein, _test_protein, (), ()),
        (copied_part, _test_copied, (), ()),
        (longest_copy, _test_longest, (), ()),
        (diff, _test_diff, (), ("SequenceMatcher", "ndiff", "unified_diff")),
        (put_together, _test_together, (), ()),
    ])
