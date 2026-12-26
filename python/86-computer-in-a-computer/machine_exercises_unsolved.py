"""
Topic 86 - A Computer Inside the Computer Exercises (UNSOLVED)
Topik 86 - Latihan Komputer di Dalam Komputer (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python machine_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python machine_exercises_solved.py --show
       Your compiler translates a small program, your machine runs it, and next to it you see what Python
       itself does with the same program.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python machine_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python machine_exercises_solved.py --show
       Compiler buatanmu menerjemahkan program kecil, mesin buatanmu menjalankannya, dan di sebelahnya kamu
       melihat apa yang dilakukan Python sendiri dengan program yang sama.

The machine / Mesinnya:
    EN: A program is a list of instructions, each one a tuple. The machine has a stack: numbers are put on top
        and taken from the top.
            ("push", 5)            put the number 5 on the stack
            ("add",) ("sub",) ("mul",) ("less",)
                                   take two numbers, put one back: below + above, below - above, below * above,
                                   or 1 if below < above and 0 if not ("above" was on top)
            ("load", "x")          put the value of the variable x on the stack
            ("store", "x")         take a number and save it in the variable x
            ("print",)             take a number and print it
            ("jump", 7)            go on with instruction number 7 (counted from 0)
            ("jump_if_zero", 7)    take a number; if it is 0, go on with instruction number 7
    ID: Program adalah list berisi instruksi, masing-masing sebuah tuple. Mesinnya punya stack (tumpukan):
        angka diletakkan di atas dan diambil dari atas.
            ("push", 5)            letakkan angka 5 di stack
            ("add",) ("sub",) ("mul",) ("less",)
                                   ambil dua angka, letakkan satu: below + above, below - above, below * above,
                                   atau 1 kalau below < above dan 0 kalau tidak ("above" tadinya paling atas)
            ("load", "x")          letakkan nilai variabel x di stack
            ("store", "x")         ambil sebuah angka dan simpan di variabel x
            ("print",)             ambil sebuah angka dan cetak
            ("jump", 7)            lanjutkan dengan instruksi nomor 7 (dihitung dari 0)
            ("jump_if_zero", 7)    ambil sebuah angka; kalau 0, lanjutkan dengan instruksi nomor 7

Rules / Aturan:
    - Only use the standard library. No eval and no exec. / Hanya pakai library standar. Tanpa eval dan exec.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as machine_exercises_solved.py. / Simpan jawabanmu sebagai machine_exercises_solved.py.
"""

import dis
import sys

# name -> (how many numbers it takes from the stack, how many it puts there)
# nama -> (berapa angka yang diambil dari stack, berapa yang diletakkan)
EFFECT = {"push": (0, 1), "load": (0, 1), "store": (1, 0), "print": (1, 0), "add": (2, 1), "sub": (2, 1), "mul": (2, 1), "less": (2, 1)}
SIGNS = {"+": "add", "-": "sub", "*": "mul", "<": "less"}


def work(name, below, above):       # given: use it / sudah jadi: pakai saja
    return {"add": below + above, "sub": below - above, "mul": below * above, "less": int(below < above)}[name]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def calculate(program):
    """
    Exercise 1 / Soal 1: A stack of numbers.
    EN: The program only contains push, add, sub, mul, and less. Run it and return the number that is on the
        stack at the end (there is exactly one).
    ID: Programnya hanya berisi push, add, sub, mul, dan less. Jalankan dan kembalikan angka yang ada di stack
        di akhir (ada tepat satu).
    Example / Contoh: calculate([("push", 9), ("push", 2), ("push", 3), ("mul",), ("sub",)])   -> 3   (9 - 2 * 3)
    """
    pass


def read_program(text):
    """
    Exercise 2 / Soal 2: From text to instructions. (assembler)
    EN: Every line has at most one instruction, like "push 5" or "print". A # begins a comment that goes to
        the end of the line. Skip lines without an instruction. Return the program as a list of tuples. A
        whole number (also a negative one) becomes an int, everything else stays a text.
    ID: Setiap baris punya paling banyak satu instruksi, seperti "push 5" atau "print". Tanda # memulai
        komentar sampai akhir baris. Lewati baris tanpa instruksi. Kembalikan programnya sebagai list berisi
        tuple. Bilangan bulat (juga yang negatif) menjadi int, yang lain tetap teks.
    Example / Contoh: read_program("push 5   # five\\n\\nstore x\\nprint")
        -> [("push", 5), ("store", "x"), ("print",)]
    """
    pass


def deepest(program):
    """
    Exercise 3 / Soal 3: Is there enough space? (verifier)
    EN: The program has no jumps. Without running it, find out how many numbers are on the stack at most.
        Return None if an instruction would take more numbers than there are. The dictionary EFFECT (top of
        this file) tells how many numbers each instruction takes and puts.
    ID: Programnya tidak punya jump. Tanpa menjalankannya, cari tahu paling banyak ada berapa angka di stack.
        Kembalikan None kalau sebuah instruksi akan mengambil lebih banyak angka daripada yang ada. Dictionary
        EFFECT (bagian atas file ini) memberi tahu berapa angka yang diambil dan diletakkan setiap instruksi.
    Example / Contoh: deepest([("push", 1), ("push", 2), ("add",), ("print",)])   -> 2,   deepest([("push",
        1), ("add",)])
        -> None
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def place_labels(program):
    """
    Exercise 4 / Soal 4: Nobody wants to count lines.
    EN: To write jumps by hand, it is easier to use names. ("label", "again") isn't an instruction, it only
        gives a name to the place of the next real instruction. Jumps use this name: ("jump", "again"). Return
        the program without the labels, in which every jump and jump_if_zero has the number of the
        instruction. A label can come after its jump, and it can be at the very end.
    ID: Untuk menulis jump secara manual, lebih mudah memakai nama. ("label", "again") bukan instruksi, ia
        hanya memberi nama pada tempat instruksi sebenarnya yang berikutnya. Jump memakai nama ini: ("jump",
        "again"). Kembalikan program tanpa label, di mana setiap jump dan jump_if_zero punya nomor
        instruksinya. Label bisa muncul setelah jump-nya, dan bisa ada di paling akhir.
    Example / Contoh: place_labels([("jump", "end"), ("label", "top"), ("push", 1), ("jump", "top"), ("label",
        "end")])
        -> [("jump", 3), ("push", 1), ("jump", 1)]
    """
    pass


def run(program, limit):
    """
    Exercise 5 / Soal 5: The machine.
    EN: Run a program with all instructions from the top of this file. It begins with instruction 0 and an
        empty stack, and it is over when there is no instruction at the next place. Return the list of all
        printed numbers. If the program isn't over after `limit` instructions, stop it and return None.
    ID: Jalankan program dengan semua instruksi dari bagian atas file ini. Mulainya dari instruksi 0 dengan
        stack kosong, dan selesai kalau tidak ada instruksi di tempat berikutnya. Kembalikan list berisi semua
        angka yang dicetak. Kalau programnya belum selesai setelah `limit` instruksi, hentikan dan kembalikan
        None.
    Example / Contoh: run([("push", 4), ("store", "x"), ("load", "x"), ("load", "x"), ("mul",), ("print",)],
        100)
        -> [16]
    """
    pass


def compile_value(tree):
    """
    Exercise 6 / Soal 6: From "2 * x + 1" to instructions. (compiler)
    EN: tree is a calculation: a number, the name of a variable (a text), or a tuple (sign, left, right),
        where sign is one of + - * < and left and right are trees again. Return the program that puts the
        result on the stack: first everything for left, then everything for right, then the instruction for
        the sign (see SIGNS at the top).
    ID: tree adalah sebuah perhitungan: angka, nama variabel (teks), atau tuple (sign, left, right), dengan
        sign salah satu dari + - * < dan left dan right lagi-lagi berupa tree. Kembalikan program yang
        meletakkan hasilnya di stack: pertama semua untuk left, lalu semua untuk right, lalu instruksi untuk
        tandanya (lihat SIGNS di atas).
    Example / Contoh: compile_value(("+", ("*", 2, "x"), 1))
        -> [("push", 2), ("load", "x"), ("mul",), ("push", 1), ("add",)]
    """
    pass


def fold(program):
    """
    Exercise 7 / Soal 7: Why calculate 60 * 60 again and again? (optimizer)
    EN: The program has no jumps. If two push instructions are directly followed by add, sub, mul, or less,
        the result is already known: replace the three instructions by one push with the result. Do this until
        there is no such place left, and return the new program.
    ID: Programnya tidak punya jump. Kalau dua instruksi push langsung diikuti add, sub, mul, atau less,
        hasilnya sudah diketahui: ganti ketiga instruksi itu dengan satu push berisi hasilnya. Lakukan sampai
        tidak ada lagi tempat seperti itu, dan kembalikan program yang baru.
    Example / Contoh: fold([("load", "x"), ("push", 60), ("push", 60), ("mul",), ("mul",)])
        -> [("load", "x"), ("push", 3600), ("mul",)]
    """
    pass


def garbage(names, objects):
    """
    Exercise 8 / Soal 8: Who takes out the trash? (garbage collection)
    EN: objects is a dictionary: object -> list of the objects that it contains (for example a list with other
        lists in it). names is the list of the objects to which a variable points. An object is still needed
        if a variable points to it, or if it is contained in an object that is still needed. Return the sorted
        list of all objects that nobody needs any more. Objects can contain each other or themselves, and
        there can be 50,000.
    ID: objects adalah dictionary: objek -> list berisi objek yang ada di dalamnya (misalnya list yang berisi
        list lain). names adalah list berisi objek yang ditunjuk oleh sebuah variabel. Sebuah objek masih
        dibutuhkan kalau ditunjuk oleh variabel, atau kalau ada di dalam objek yang masih dibutuhkan.
        Kembalikan list urut berisi semua objek yang tidak dibutuhkan siapa pun lagi. Objek bisa saling berisi
        atau berisi dirinya sendiri, dan bisa ada 50.000.
    Example / Contoh: garbage(["a"], {"a": ["b"], "b": [], "c": ["d"], "d": ["c"]})   -> ["c", "d"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def compile_commands(commands):
    """
    Exercise 9 / Soal 9 (Challenge): if and while don't exist.
    EN: The machine only knows jumps. commands is a list with these tuples (every value is a tree like in Exercise 6):
            ("set", name, value)      save the value in the variable
            ("print", value)          print the value
            ("if", value, commands, other commands)
                                      do the first list if the value isn't 0, otherwise the second list (it
                                      can be empty)
            ("while", value, commands)
                                      do the list again and again as long as the value isn't 0
        Return a program for the machine of Exercise 5 that does the same. Jumps have numbers, not labels.
        (The checker runs your program. There are several right answers.)
    ID: Mesinnya hanya mengenal jump. commands adalah list berisi tuple ini (setiap value adalah tree seperti
        di Soal 6):
            ("set", name, value)      simpan nilainya di variabel
            ("print", value)          cetak nilainya
            ("if", value, commands, other commands)
                                      kerjakan list pertama kalau nilainya bukan 0, kalau tidak list kedua
                                      (bisa kosong)
            ("while", value, commands)
                                      kerjakan list-nya berulang kali selama nilainya bukan 0
        Kembalikan program untuk mesin Soal 5 yang melakukan hal yang sama. Jump memakai nomor, bukan label.
        (Checker menjalankan programmu. Ada beberapa jawaban yang benar.)
    Example / Contoh: compile_commands([("set", "x", 5), ("print", ("+", "x", 1))])
        -> [("push", 5), ("store", "x"), ("load", "x"), ("push", 1), ("add",), ("print",)]
    """
    pass


def run_calls(program, most):
    """
    Exercise 10 / Soal 10 (Challenge): Functions, and what "stack overflow" means.
    EN: This program can use all instructions, and two more:
            ("call", 7)     begin a function: remember the next place, and go on with instruction number 7.
                            The function gets its own, empty variables. The stack with the numbers is the same
                            for all.
            ("return",)     end this function: go back to the remembered place, and the variables from before
                            the call are valid again.
        Return the list of all printed numbers. If more than `most` functions are open at the same time,
        return "stack overflow". (Every program is over at some time.)
    ID: Program ini bisa memakai semua instruksi, ditambah dua lagi:
            ("call", 7)     mulai sebuah fungsi: ingat tempat berikutnya, dan lanjutkan dengan instruksi nomor
                            7. Fungsinya mendapat variabel sendiri yang kosong. Stack berisi angkanya sama
                            untuk semua.
            ("return",)     akhiri fungsi ini: kembali ke tempat yang diingat, dan variabel dari sebelum
                            panggilan berlaku lagi.
        Kembalikan list berisi semua angka yang dicetak. Kalau lebih dari `most` fungsi terbuka pada saat yang
        sama, kembalikan "stack overflow". (Setiap program pasti selesai.)
    Example / Contoh: run_calls([("push", 3), ("call", 4), ("print",), ("jump", 9), ("store", "x"), ("load",
        "x"), ("load", "x"), ("mul",), ("return",)], 10)
        -> [9]
    """
    pass


# ---------------------------------------------------------------------------
# --show: your computer and Python's / komputermu dan milik Python
# ---------------------------------------------------------------------------

DOUBLING = [("set", "x", 1), ("while", ("<", "x", ("*", 10, 10)), [("print", "x"), ("set", "x", ("*", "x", 2))])]


def doubling():             # the same program for Python / program yang sama untuk Python
    x = 1
    while x < 10 * 10:
        print(x)
        x = x * 2


def show_machine():
    program = compile_commands(DOUBLING)
    print("Your machine code / kode mesinmu:")
    for place, instruction in enumerate(program):
        print(f"  {place:3}  {' '.join(map(str, instruction))}")
    print("It prints / hasil cetaknya:", run(program, 10000))
    print("\nPython's machine code for the same program / kode mesin Python untuk program yang sama:")
    for step in dis.get_instructions(doubling):
        print(f"  {step.offset:3}  {step.opname} {step.argrepr}")
    print("\nPython has already calculated 10 * 10 for you, like your Exercise 7. (Other versions of Python show other instructions.)")
    print("Python sudah menghitung 10 * 10 untukmu, seperti Soal 7 buatanmu. (Versi Python lain menampilkan instruksi lain.)")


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


def _machine(program, limit=100000):
    """The checker's own machine. / Mesin milik checker."""
    stack, names, printed, place, steps = [], {}, [], 0, 0
    while place < len(program):
        steps += 1
        if steps > limit:
            raise RuntimeError("your program never ends / programmu tidak pernah selesai")
        name, *rest = program[place]
        place += 1
        if name in ("push", "load"):
            stack.append(rest[0] if name == "push" else names[rest[0]])
        elif name in ("store", "print", "jump_if_zero"):
            number = stack.pop()
            if name == "store":
                names[rest[0]] = number
            elif name == "print":
                printed.append(number)
            elif number == 0:
                place = rest[0]
        elif name == "jump":
            place = rest[0]
        else:
            above, below = stack.pop(), stack.pop()
            stack.append({"add": below + above, "sub": below - above, "mul": below * above, "less": int(below < above)}[name])
    if stack:
        raise RuntimeError(f"at the end there are still numbers on the stack / di akhir masih ada angka di stack: {stack}")
    return printed


def _test_calculate(t):
    for program, expected in (([('push', 9), ('push', 2), ('push', 3), ('mul',), ('sub',)], 3), ([('push', 7)], 7), ([('push', 10), ('push', 4), ('sub',), ('push', 3), ('sub',)], 3), ([('push', 3), ('push', 3), ('less',)], 0), ([('push', 2), ('push', 3), ('less',)], 1), ([('push', 5), ('push', 1), ('less',), ('push', -1), ('push', 0), ('less',), ('add',)], 1), ([('push', 7), ('push', 11), ('add',), ('push', -6), ('push', 7), ('less',), ('mul',), ('push', 4), ('add',), ('push', -4), ('push', 3), ('add',), ('push', 6), ('push', 3), ('add',), ('sub',), ('sub',)], 32), ([('push', 6), ('push', 6), ('sub',)], 0), ([('push', 3), ('push', -1), ('add',), ('push', 2), ('push', 12), ('mul',), ('sub',), ('push', -4), ('push', 10), ('mul',), ('push', 12), ('push', 7), ('less',), ('less',), ('less',), ('push', -9), ('push', -4), ('add',), ('push', 3), ('less',), ('sub',)], 0), ([('push', -8), ('push', 1), ('add',), ('push', -8), ('push', 7), ('less',), ('add',), ('push', 6), ('push', 12), ('less',), ('push', 7), ('push', -4), ('less',), ('sub',), ('sub',), ('push', 9), ('push', -7), ('mul',), ('push', -1), ('push', -1), ('add',), ('add',), ('sub',)], 58)):
        t.case(f"calculate({program})", calculate, (program,), expected)


def _test_read(t):
    for text, expected in (('push 5   # five\n\nstore x\nprint', [('push', 5), ('store', 'x'), ('print',)]), ('', []), ('# only a comment\n   \n', []), ('  push -12\n\tadd#sum\njump_if_zero 7 # push 3', [('push', -12), ('add',), ('jump_if_zero', 7)]), ('label end-1\njump end-1\npush 007', [('label', 'end-1'), ('jump', 'end-1'), ('push', 7)]), ('push 1\r\npush 2\r\nless', [('push', 1), ('push', 2), ('less',)]), ('store x2\nload x2', [('store', 'x2'), ('load', 'x2')])):
        t.case(f"read_program({text!r})", read_program, (text,), expected)


def _test_deepest(t):
    for program, expected in (([('push', 1), ('push', 2), ('add',), ('print',)], 2), ([('push', 1), ('add',)], None), ([], 0), ([('print',)], None), ([('push', 1), ('print',), ('push', 2), ('store', 'x')], 1), ([('push', 1), ('push', 2), ('push', 3), ('print',), ('print',), ('print',), ('load', 'x')], 3), ([('push', 1), ('push', 2), ('store', 'x'), ('add',)], None), ([('push', 1), ('print',), ('print',), ('push', 1), ('push', 1)], None), ([('load', 'a'), ('load', 'a'), ('less',), ('load', 'b'), ('push', 4), ('less',), ('less',), ('push', 12), ('load', 'b'), ('mul',), ('load', 'b'), ('load', 'a'), ('sub',), ('less',), ('mul',), ('push', 8), ('load', 'b'), ('mul',), ('load', 'a'), ('load', 'a'), ('mul',), ('load', 'a'), ('mul',), ('mul',), ('sub',)], 4), ([('push', 9)], 1), ([('load', 'b')], 1)):
        t.case(f"deepest({program})", deepest, (program,), expected)


def _test_labels(t):
    for program, expected in (([('jump', 'end'), ('label', 'top'), ('push', 1), ('jump', 'top'), ('label', 'end')], [('jump', 3), ('push', 1), ('jump', 1)]), ([], []), ([('push', 1), ('print',)], [('push', 1), ('print',)]), ([('label', 'a'), ('label', 'b'), ('load', 'a'), ('jump_if_zero', 'b'), ('jump', 'a')], [('load', 'a'), ('jump_if_zero', 0), ('jump', 0)]), ([('push', 3), ('label', 'x'), ('load', 'x'), ('jump_if_zero', 'stop'), ('store', 'x'), ('jump', 'x'), ('label', 'stop'), ('push', 0), ('print',)], [('push', 3), ('load', 'x'), ('jump_if_zero', 5), ('store', 'x'), ('jump', 1), ('push', 0), ('print',)])):
        t.case(f"place_labels({program})", place_labels, (program,), expected)


def _test_run(t):
    for title, program, limit, expected in (('square', [('push', 4), ('store', 'x'), ('load', 'x'), ('load', 'x'), ('mul',), ('print',)], 100, [16]), ('empty / kosong', [], 0, []), ('order / urutan', [('push', 10), ('push', 3), ('sub',), ('print',), ('push', 1), ('push', 2), ('less',), ('print',)], 8, [7, 1]), ('one instruction too many / satu instruksi terlalu banyak', [('push', 1), ('print',), ('push', 2), ('print',)], 3, None), ('sum of 1 to 100 / jumlah 1 sampai 100', [('push', 0), ('store', 's'), ('push', 1), ('store', 'i'), ('load', 'i'), ('push', 101), ('less',), ('jump_if_zero', 17), ('load', 's'), ('load', 'i'), ('add',), ('store', 's'), ('load', 'i'), ('push', 1), ('add',), ('store', 'i'), ('jump', 4), ('load', 's'), ('print',)], 1310, [5050]), ('the same, one step too few / sama, kurang satu langkah', [('push', 0), ('store', 's'), ('push', 1), ('store', 'i'), ('load', 'i'), ('push', 101), ('less',), ('jump_if_zero', 17), ('load', 's'), ('load', 'i'), ('add',), ('store', 's'), ('load', 'i'), ('push', 1), ('add',), ('store', 'i'), ('jump', 4), ('load', 's'), ('print',)], 1309, None), ('Fibonacci numbers below 100 / di bawah 100', [('push', 0), ('store', 'a'), ('push', 1), ('store', 'b'), ('load', 'a'), ('push', 100), ('less',), ('jump_if_zero', 17), ('load', 'a'), ('print',), ('load', 'b'), ('load', 'a'), ('load', 'b'), ('add',), ('store', 'b'), ('store', 'a'), ('jump', 4)], 5000, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]), ('endless / tanpa akhir', [('jump', 0)], 1000, None), ('jump to the end / lompat ke akhir', [('push', 0), ('jump_if_zero', 4), ('push', 9), ('print',)], 10, []), ('no jump / tidak lompat', [('push', -1), ('jump_if_zero', 4), ('push', 9), ('print',)], 10, [9])):
        t.case(f"{title}: run({program}, {limit})", run, (program, limit), expected)


def _test_value(t):
    for tree, expected in ((('+', ('*', 2, 'x'), 1), [('push', 2), ('load', 'x'), ('mul',), ('push', 1), ('add',)]), (5, [('push', 5)]), ('abc', [('load', 'abc')]), (('-', 'a', 'b'), [('load', 'a'), ('load', 'b'), ('sub',)]), (('<', ('+', 'x', 1), ('*', ('-', 3, 'y'), 'x')), [('load', 'x'), ('push', 1), ('add',), ('push', 3), ('load', 'y'), ('sub',), ('load', 'x'), ('mul',), ('less',)]), (('-', ('-', ('-', -6, -2), ('-', 'y', 'y')), ('-', ('-', -4, 'y'), ('+', -6, 'y'))), [('push', -6), ('push', -2), ('sub',), ('load', 'y'), ('load', 'y'), ('sub',), ('sub',), ('push', -4), ('load', 'y'), ('sub',), ('push', -6), ('load', 'y'), ('add',), ('sub',), ('sub',)]), (('<', ('-', 'y', 'y'), ('<', ('<', -9, 'x'), 'y')), [('load', 'y'), ('load', 'y'), ('sub',), ('push', -9), ('load', 'x'), ('less',), ('load', 'y'), ('less',), ('less',)]), (('-', ('*', 'x', ('<', -4, 'y')), ('*', ('-', 'y', 'y'), 'y')), [('load', 'x'), ('push', -4), ('load', 'y'), ('less',), ('mul',), ('load', 'y'), ('load', 'y'), ('sub',), ('load', 'y'), ('mul',), ('sub',)])):
        t.case(f"compile_value({tree!r})", compile_value, (tree,), expected)


def _test_fold(t):
    for program, expected in (([('push', 1), ('push', 2), ('print',), ('print',)], [('push', 1), ('push', 2), ('print',), ('print',)]), ([('push', 3), ('push', 4), ('store', 'x'), ('push', 5), ('less',)], [('push', 3), ('push', 4), ('store', 'x'), ('push', 5), ('less',)]), ([('load', 'x'), ('push', 60), ('push', 60), ('mul',), ('mul',)], [('load', 'x'), ('push', 3600), ('mul',)]), ([], []), ([('push', 1), ('push', 2), ('push', 3), ('mul',), ('add',)], [('push', 7)]), ([('load', 'x'), ('push', 2), ('add',), ('push', 3), ('add',)], [('load', 'x'), ('push', 2), ('add',), ('push', 3), ('add',)]), ([('push', 2), ('push', 5), ('sub',), ('print',), ('push', 1), ('store', 'x'), ('push', 2), ('push', 2), ('less',), ('print',)], [('push', -3), ('print',), ('push', 1), ('store', 'x'), ('push', 0), ('print',)]), ([('push', 1), ('print',), ('push', 2), ('add',)], [('push', 1), ('print',), ('push', 2), ('add',)]), ([('push', 1), ('push', 2)], [('push', 1), ('push', 2)]), ([('push', -6), ('push', -7), ('push', -7), ('add',), ('push', 3), ('push', 2), ('mul',), ('mul',), ('less',), ('push', -7), ('push', 5), ('sub',), ('push', 6), ('push', 4), ('add',), ('mul',), ('push', -3), ('push', 1), ('less',), ('push', 3), ('push', 3), ('mul',), ('add',), ('sub',), ('add',)], [('push', -130)]), ([('load', 'x'), ('push', -4), ('push', 8), ('sub',), ('push', 6), ('push', 3), ('less',), ('add',), ('push', 11), ('push', 12), ('mul',), ('push', 4), ('sub',), ('mul',), ('add',)], [('load', 'x'), ('push', -1536), ('add',)]), ([('push', -5), ('load', 'x'), ('add',), ('push', 0), ('push', -5), ('push', -6), ('less',), ('mul',), ('mul',)], [('push', -5), ('load', 'x'), ('add',), ('push', 0), ('mul',)])):
        t.case(f"fold({program})", fold, (program,), expected)


def _test_garbage(t):
    for names, objects, expected in ((['a'], {'a': ['b'], 'b': [], 'c': ['d'], 'd': ['c']}, ['c', 'd']), ([], {'b': ['b'], 'a': []}, ['a', 'b']), (['a', 'a'], {'a': ['a']}, []), ([], {}, []), (['o1', 'o5'], {'o0': ['o11', 'o9'], 'o1': [], 'o2': [], 'o3': ['o6', 'o0'], 'o4': ['o7'], 'o5': ['o9'], 'o6': [], 'o7': ['o3'], 'o8': ['o9'], 'o9': ['o3'], 'o10': ['o9'], 'o11': ['o9']}, ['o10', 'o2', 'o4', 'o7', 'o8']), (['o0'], {'o0': ['o9', 'o10'], 'o1': ['o11'], 'o2': ['o4', 'o11'], 'o3': ['o2'], 'o4': [], 'o5': [], 'o6': ['o1', 'o11', 'o1'], 'o7': [], 'o8': [], 'o9': ['o11', 'o3'], 'o10': ['o9', 'o6', 'o9'], 'o11': []}, ['o5', 'o7', 'o8']), (['o3'], {'o0': ['o1', 'o0'], 'o1': [], 'o2': ['o6', 'o8'], 'o3': [], 'o4': ['o2'], 'o5': ['o2', 'o7'], 'o6': ['o0'], 'o7': [], 'o8': []}, ['o0', 'o1', 'o2', 'o4', 'o5', 'o6', 'o7', 'o8'])):
        t.case(f"garbage({names}, {objects})", garbage, (names, objects), expected)
    chain = {number: [number + 1] for number in range(50000)} | {50000: [25000], -1: [0], -2: [-1, -2]}
    t.case("50,000 objects in a chain / objek dalam rantai", garbage, ([3], chain), [-2, -1, 0, 1, 2])


def _test_commands(t):
    for title, commands, expected in (('the example / contohnya', [('set', 'x', 5), ('print', ('+', 'x', 1))], [6]), ('nothing / kosong', [], []), ('if', [('if', ('<', 1, 2), [('print', 1)], [('print', 2)]), ('print', 3)], [1, 3]), ('else', [('if', ('<', 2, 1), [('print', 1)], [('print', 2)]), ('print', 3)], [2, 3]), ("a negative number isn't 0 / angka negatif bukan 0", [('if', -5, [('print', 1)], [])], [1]), ('while', [('set', 'i', 0), ('while', ('<', 'i', 4), [('print', ('*', 'i', 'i')), ('set', 'i', ('+', 'i', 1))]), ('print', -1)], [0, 1, 4, 9, -1]), ('while, zero times / nol kali', [('while', 0, [('print', 1)]), ('print', 2)], [2]), ('if in if / if di dalam if', [('set', 'a', 3), ('if', ('<', 'a', 5), [('if', ('<', 'a', 2), [('print', 1)], [('print', 2)]), ('print', 3)], [('print', 4)]), ('print', 5)], [2, 3, 5]), ('two loops / dua loop', [('set', 'a', 0), ('while', ('<', 'a', 3), [('set', 'b', 0), ('while', ('<', 'b', 'a'), [('print', ('+', ('*', 10, 'a'), 'b')), ('set', 'b', ('+', 'b', 1))]), ('set', 'a', ('+', 'a', 1))])], [10, 20, 21]), ('prime numbers below 30 / bilangan prima di bawah 30', [('set', 'n', 2), ('while', ('<', 'n', 30), [('set', 'ok', 1), ('set', 'd', 2), ('while', ('<', 'd', 'n'), [('set', 'm', 'n'), ('while', ('<', 0, 'm'), [('set', 'm', ('-', 'm', 'd'))]), ('if', 'm', [], [('set', 'ok', 0)]), ('set', 'd', ('+', 'd', 1))]), ('if', 'ok', [('print', 'n')], []), ('set', 'n', ('+', 'n', 1))])], [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])):
        label = f"{title}: {commands}"
        program = t.call(label, compile_commands, commands)
        if not isinstance(program, list) or not all(isinstance(step, tuple) and step for step in program):
            t.fail(label, f"expected a list of tuples, got {program!r}")
            continue
        try:
            got = _machine(program)
        except Exception as error:
            t.fail(label, f"the machine can't run your program: {type(error).__name__}: {error}\n                  {program}")
            continue
        t.ok(label, got == expected, f"your program prints {got}, but it should print {expected}\n                  {program}")


def _test_calls(t):
    for title, program, most, expected in (('square', [('push', 3), ('call', 4), ('print',), ('jump', 9), ('store', 'x'), ('load', 'x'), ('load', 'x'), ('mul',), ('return',)], 10, [9]), ('no call / tanpa call', [('push', 2), ('print',)], 0, [2]), ('own variables / variabel sendiri', [('push', 1), ('store', 'x'), ('call', 9), ('load', 'x'), ('print',), ('call', 9), ('load', 'x'), ('print',), ('jump', 14), ('push', 7), ('store', 'x'), ('load', 'x'), ('print',), ('return',)], 1, [7, 1, 7, 1]), ('factorial / faktorial 10', [('push', 10), ('call', 4), ('print',), ('jump', 16), ('store', 'n'), ('load', 'n'), ('jump_if_zero', 14), ('load', 'n'), ('load', 'n'), ('push', 1), ('sub',), ('call', 4), ('mul',), ('return',), ('push', 1), ('return',)], 11, [3628800]), ('one call too many / satu panggilan terlalu banyak', [('push', 10), ('call', 4), ('print',), ('jump', 16), ('store', 'n'), ('load', 'n'), ('jump_if_zero', 14), ('load', 'n'), ('load', 'n'), ('push', 1), ('sub',), ('call', 4), ('mul',), ('return',), ('push', 1), ('return',)], 10, 'stack overflow'), ('factorial / faktorial 0', [('push', 0), ('call', 4), ('print',), ('jump', 16), ('store', 'n'), ('load', 'n'), ('jump_if_zero', 14), ('load', 'n'), ('load', 'n'), ('push', 1), ('sub',), ('call', 4), ('mul',), ('return',), ('push', 1), ('return',)], 1, [1]), ('Fibonacci', [('push', 12), ('call', 4), ('print',), ('jump', 21), ('store', 'n'), ('load', 'n'), ('push', 2), ('less',), ('jump_if_zero', 11), ('load', 'n'), ('return',), ('load', 'n'), ('push', 1), ('sub',), ('call', 4), ('load', 'n'), ('push', 2), ('sub',), ('call', 4), ('add',), ('return',)], 12, [144]), ('2,000 open functions / 2.000 fungsi terbuka', [('push', 1999), ('call', 6), ('push', 0), ('mul',), ('print',), ('jump', 18), ('store', 'n'), ('load', 'n'), ('jump_if_zero', 16), ('load', 'n'), ('load', 'n'), ('push', 1), ('sub',), ('call', 6), ('mul',), ('return',), ('push', 1), ('return',)], 2000, [0]), ('a square without permission / kuadrat tanpa izin', [('push', 3), ('call', 4), ('print',), ('jump', 9), ('store', 'x'), ('load', 'x'), ('load', 'x'), ('mul',), ('return',)], 0, 'stack overflow')):
        t.case(f"{title}: run_calls({program}, {most})", run_calls, (program, most), expected)


if __name__ == "__main__":
    if "--show" in sys.argv:
        show_machine()
        raise SystemExit
    _check_all("Topic 86", [
        (calculate, _test_calculate, (), ("eval", "exec")),
        (read_program, _test_read, (), ("eval", "exec")),
        (deepest, _test_deepest, (), ()),
        (place_labels, _test_labels, (), ()),
        (run, _test_run, (), ("eval", "exec")),
        (compile_value, _test_value, (), ()),
        (fold, _test_fold, (), ("eval", "exec")),
        (garbage, _test_garbage, (), ()),
        (compile_commands, _test_commands, (), ()),
        (run_calls, _test_calls, (), ("eval", "exec")),
    ])
