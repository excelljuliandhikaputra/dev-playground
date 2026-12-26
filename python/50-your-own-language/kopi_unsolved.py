"""
Topic 50 - Project: Your Own Programming Language (UNSOLVED)
Topik 50 - Proyek: Bahasa Pemrograman Buatanmu (BELUM DIKERJAKAN)
=================================================================
EN: The language is called Kopi, and its words are Indonesian. You write the program that understands and runs it.
        python kopi_unsolved.py --check          checks your functions
        python kopi_unsolved.py menu.kopi        runs a Kopi program
ID: Bahasanya bernama Kopi, dan kata-katanya bahasa Indonesia. Kamu menulis program yang memahami dan menjalankannya.
        python kopi_unsolved.py --check          memeriksa fungsi-fungsimu
        python kopi_unsolved.py menu.kopi        menjalankan sebuah program Kopi

    harga = 12000                       # set a name / isi sebuah nama
    fungsi total(jumlah) {              # a function / sebuah fungsi
        kembali jumlah * harga          # return
    }
    jika total(3) > 30000 {             # if
        cetak "mahal: " + total(3)      # print
    } lainnya {                         # else
        cetak "murah"
    }
    selama harga > 10000 {              # while
        harga = harga - 1000
    }

The way of a program / Perjalanan sebuah program:
    text  --tokenize-->  tokens  --read_...-->  tree  --calculate, run_block-->  output

The tree is made of tuples / Pohonnya terbuat dari tuple:
    values / nilai        ("number", 3)   ("text", "halo")   ("name", "harga")   ("call", "total", [values])
                          ("op", "+", left, right)
    commands / perintah   ("set", "harga", value)   ("print", value)   ("return", value)   ("call", "total", [values])
                          ("if", value, [commands], [commands])   ("while", value, [commands])
                          ("function", "total", ["jumlah"], [commands])

Rules / Aturan:
    - Replace every `pass` with your own code. Go in order: later functions use the earlier ones.
      Ganti setiap `pass` dengan kodemu sendiri. Kerjakan berurutan: fungsi berikutnya memakai yang sebelumnya.
    - No eval and no exec. / Tanpa eval dan tanpa exec.
    - Don't rename anything and don't edit the checker. / Jangan ganti nama apa pun dan jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as kopi_solved.py. / Simpan jawabanmu sebagai kopi_solved.py.
"""

import re
import sys
from pathlib import Path

WORDS = {"cetak", "jika", "lainnya", "selama", "fungsi", "kembali"}
MAX_STEPS = 100_000


# ---------------------------------------------------------------------------
# FINISHED PARTS / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

class KopiError(Exception):
    """A mistake in the Kopi program. / Kesalahan di program Kopi."""


class Return(Exception):
    """Carries the value of `kembali` out of all blocks. / Membawa nilai `kembali` keluar dari semua blok."""

    def __init__(self, value):
        self.value = value


class Reader:
    """
    EN: Walks through the tokens, always forward.
            reader.look()         the value of the next token, without taking it ("" at the end)
            reader.kind()         its kind: "number", "text", "name", "word", "sign" or "end"
            reader.take()         takes the next token and returns its value
            reader.expect("{")    takes the next token, which must be "{". Otherwise a KopiError
            reader.error("...")   gives a KopiError with the right line: raise reader.error("...")
    ID: Berjalan melewati token, selalu maju. look() melihat nilai token berikutnya tanpa mengambilnya ("" di
        akhir), kind() memberi jenisnya, take() mengambil dan mengembalikan nilainya, expect("{") mengambil
        token yang harus "{", dan error("...") memberi KopiError dengan nomor baris yang benar.
    """

    def __init__(self, tokens):
        last_line = tokens[-1][2] if tokens else 1
        self.tokens = [*tokens, ("end", "", last_line)]
        self.place, self.looks = 0, 0

    def look(self):
        return self.tokens[self.place][1] if self.kind() != "text" else None

    def kind(self):
        self.looks += 1
        if self.looks > 10_000:
            raise RuntimeError("you look at the same token again and again. Did you forget to take it? / Lupa take()?")
        return self.tokens[self.place][0]

    def take(self):
        kind, value, line = self.tokens[self.place]
        if kind == "end":
            raise self.error("the program ends too early / programnya habis terlalu cepat")
        self.place, self.looks = self.place + 1, 0
        return value

    def expect(self, sign):
        if self.look() != sign:
            raise self.error(f"expected / seharusnya {sign}")
        return self.take()

    def error(self, message):
        kind, value, line = self.tokens[self.place]
        return KopiError(f"line / baris {line}: {message}" + (f", got / ketemu {value!r}" if kind != "end" else ""))


class World:
    """
    EN: Everything a running program knows: names (dict), functions (dict: name -> (parameters, commands)),
        output (list of str). world.step() counts the commands and stops programs that never end.
        world.inside(names) is the world inside a function: its own names, but the same functions and the same
        output.
    ID: Semua yang diketahui program yang sedang berjalan: names (dict), functions (dict: nama -> (parameter,
        perintah)), output (list berisi str). world.step() menghitung perintah dan menghentikan program yang
        tidak pernah selesai. world.inside(names) adalah dunia di dalam sebuah fungsi: nama-namanya sendiri,
        tapi fungsi dan output yang sama.
    """

    def __init__(self):
        self.names, self.functions, self.output, self.steps = {}, {}, [], [0]

    def step(self):
        self.steps[0] += 1
        if self.steps[0] > MAX_STEPS:
            raise KopiError("too many steps, does it ever end? / terlalu banyak langkah, apakah pernah selesai?")

    def inside(self, names):
        world = World()
        world.names, world.functions, world.output, world.steps = names, self.functions, self.output, self.steps
        return world


# ---------------------------------------------------------------------------
# PART 1: TEXT -> TOKENS / BAGIAN 1: TEKS -> TOKEN
# ---------------------------------------------------------------------------

def tokenize(code):
    """
    1. EN: Cut the program into tokens: a list of tuples (kind, value, line). Lines start at 1.
               "number"   12 or 3.5      value: int, or float if there is a dot
               "text"     "halo"         value: without the quotes; it can't go over the end of a line
               "word"     one of WORDS
               "name"     letters, digits and _, but no digit at the beginning
               "sign"     == != <= >= < > = + - * / % ( ) { } ,
           Skip spaces, and comments from # to the end of the line. Anything else: raise KopiError with the
           number of the line in it.
       ID: Potong programnya menjadi token: list berisi tuple (jenis, nilai, baris). Baris dimulai dari 1.
           Jenisnya seperti di atas. Angka menjadi int, atau float kalau ada titiknya. Teks tanpa tanda
           kutipnya, dan tidak bisa melewati akhir baris. Lewati spasi, dan komentar dari # sampai akhir
           baris. Selain itu: raise KopiError dengan nomor barisnya di dalamnya.
       Example / Contoh: tokenize('a = 2  # dua')   -> [("name", "a", 1), ("sign", "=", 1), ("number", 2, 1)]
    """
    pass


# ---------------------------------------------------------------------------
# PART 2: TOKENS -> TREE / BAGIAN 2: TOKEN -> POHON
# ---------------------------------------------------------------------------

def read_atom(reader):
    """
    2. EN: Read the smallest piece of a calculation, and return its tree:
               a number, a text, a name
               a call       total(3, a + 1)   -> ("call", "total", [the values])      there can be 0 values
               brackets     ( value )         -> the tree of the value inside (no extra tuple)
               a minus      -atom             -> ("op", "-", ("number", 0), atom)
           Values inside a call or brackets are read with read_value (number 4), so those checks come there.
           Anything else: raise
           reader.error(...).
       ID: Baca bagian terkecil sebuah perhitungan, dan kembalikan pohonnya: angka, teks, nama, panggilan
           fungsi (boleh tanpa nilai), kurung (pohon dari nilai di dalamnya, tanpa tuple tambahan), atau
           minus. Nilai di dalam panggilan dan kurung dibaca dengan read_value (nomor 4), jadi pemeriksaannya
           ada di sana. Selain itu: raise reader.error(...).
    """
    pass


def read_level(reader, signs, read_part):
    """
    3. EN: Read parts with read_part(reader), as long as one of `signs` stands between them. Go from left to
       right: 10 - 3 - 2 is (10 - 3) - 2, so
               ("op", "-", ("op", "-", 10, 3), 2)        (short for: ("number", 10) and so on)
           If there is no sign, return the tree of the single part.
       ID: Baca bagian demi bagian dengan read_part(reader), selama salah satu dari `signs` ada di antaranya.
           Jalan dari kiri ke kanan: 10 - 3 - 2 adalah (10 - 3) - 2. Kalau tidak ada tandanya, kembalikan
           pohon dari satu bagian itu.
       Example / Contoh: read_level(reader, ("*", "/", "%"), read_atom)
    """
    pass


def read_value(reader):
    """
    4. EN: Read a whole calculation. First * / %, then + -, and last of all < > <= >= == != . Use read_level
       three times: the parts of a comparison are
           sums, the parts of a sum are products, and the parts of a product are atoms.
       ID: Baca seluruh perhitungan. Pertama * / %, lalu + -, dan paling akhir < > <= >= == != . Pakai
           read_level tiga kali: bagian dari perbandingan adalah penjumlahan, bagian dari penjumlahan adalah
           perkalian, dan bagian dari perkalian adalah atom.
       Example / Contoh: 1 + 2 * 3   -> ("op", "+", ("number", 1), ("op", "*", ("number", 2), ("number", 3)))
    """
    pass


def read_block(reader):
    """
    5. EN: Read { commands } and return the list of commands. Every command is read with read_command (number
       6). A block can be empty.
       ID: Baca { perintah } dan kembalikan list perintahnya. Setiap perintah dibaca dengan read_command
           (nomor 6). Sebuah blok boleh kosong.
    """
    pass


def read_command(reader):
    """
    6. EN: Read one command and return its tree (see the list at the top):
               cetak value          kembali value          name = value          name(values)
               jika value { } lainnya { }       the part with lainnya can be missing: then the last list is empty
               selama value { }
               fungsi name(parameters) { }      0 or more names, with commas
           Anything else: raise reader.error(...).
       ID: Baca satu perintah dan kembalikan pohonnya (lihat daftar di atas file ini). Bagian lainnya boleh
           tidak ada: list terakhirnya lalu kosong. Parameter fungsi adalah 0 atau lebih nama, dengan koma.
           Selain itu: raise reader.error(...).
    """
    pass


# ---------------------------------------------------------------------------
# PART 3: TREE -> OUTPUT / BAGIAN 3: POHON -> OUTPUT
# ---------------------------------------------------------------------------

def show(value):
    """
    7. EN: How Kopi prints a value: True and False are benar and salah, a float without anything behind the
       dot is printed like an int (4.0 -> "4"), all
           others like str.
       ID: Cara Kopi mencetak sebuah nilai: True dan False menjadi benar dan salah, float tanpa angka di
           belakang koma dicetak seperti int (4.0 -> "4"), yang lain seperti str.
    """
    pass


def combine(sign, left, right):
    """
    8. EN: Calculate left sign right, with finished values.
               +               if one of them is a text, join both with show(...). Otherwise add
               - * / %         only for numbers. Dividing by 0 (also with %) is a KopiError
               < > <= >=       two numbers, or two texts
               == !=           everything
           In all other cases, raise a KopiError. Never let a Python error get out!
       ID: Hitung left sign right, dengan nilai yang sudah jadi. + menyambung keduanya dengan show(...) kalau
           salah satunya teks, selain itu menjumlahkan. - * / % hanya untuk angka, dan membagi dengan 0 (juga
           dengan %) adalah KopiError. < > <= >= untuk dua angka atau dua teks. == != untuk semuanya. Dalam
           kasus lain, raise KopiError. Jangan sampai ada error Python yang keluar!
    """
    pass


def calculate(tree, world):
    """
    9. EN: Return the value of a tree: a number, a text, a name (look it up in world.names; unknown:
       KopiError), an op (first both sides, then combine),
           or a call (first all its values, then call_function, number 11).
       ID: Kembalikan nilai sebuah pohon: angka, teks, nama (cari di world.names; tidak dikenal: KopiError),
           op (kedua sisinya dulu, lalu combine), atau panggilan (semua nilainya dulu, lalu call_function,
           nomor 11).
    """
    pass


def run_block(commands, world):
    """
    10. EN: Run the commands one after the other. Call world.step() before every command and before every
        round of a loop.
                set        write into world.names                print      append show(value) to world.output
                if, while  everything counts as true, except False, 0 and ""
                function   store (parameters, commands) in world.functions
                return     raise Return(value)                   call       calculate it and forget the result
        ID: Jalankan perintahnya satu per satu. Panggil world.step() sebelum setiap perintah dan sebelum
            setiap putaran loop. set menulis ke world.names, print menambahkan show(value) ke world.output,
            function menyimpan (parameter, perintah) di world.functions, return melakukan raise Return(value),
            dan call dihitung lalu hasilnya dilupakan. Untuk if dan while, semuanya dianggap benar, kecuali
            False, 0, dan "".
    """
    pass


def call_function(name, values, world):
    """
    11. EN: Run the function `name` with these finished values. Its world has its own names: a copy of
        world.names, plus the parameters with their
            values. So it can read everything outside, but changes nothing there. Return the value that
            `kembali` gives, or 0 without `kembali`.
            An unknown function or a wrong number of values is a KopiError.
        ID: Jalankan fungsi `name` dengan nilai-nilai yang sudah jadi ini. Dunianya punya nama sendiri:
            salinan world.names, ditambah parameter dengan nilainya. Jadi ia bisa membaca semua yang di luar,
            tapi tidak mengubah apa pun di sana. Kembalikan nilai dari `kembali`, atau 0 kalau tidak ada
            `kembali`. Fungsi yang tidak dikenal atau jumlah nilai yang salah adalah KopiError.
    """
    pass


def run_program(code):
    """
    12. EN: Everything together: tokens, a tree for every command until the end, then run it. Return the list
        of printed lines. If there is a KopiError
            (or a RecursionError, when a function calls itself forever), or a `kembali` outside of a function,
            the lines printed so far stay, and
            one more line is added that starts with "KESALAHAN: ".
        ID: Semuanya bersama: token, pohon untuk setiap perintah sampai habis, lalu jalankan. Kembalikan list
            berisi baris yang dicetak. Kalau ada KopiError (atau RecursionError, saat sebuah fungsi memanggil
            dirinya sendiri tanpa henti), atau `kembali` di luar fungsi, baris yang sudah dicetak tetap ada,
            dan ditambah satu baris lagi yang diawali "KESALAHAN: ".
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

import random


def _tokens(*values):
    """Short way to write tokens: 3, "+", "=a text", "name"."""
    result = []
    for value in values:
        kind = "number" if not isinstance(value, str) else "text" if value.startswith("=") and len(value) > 1 and value != "==" else "word" if value in WORDS else "name" if value.isidentifier() else "sign"
        result.append((kind, value[1:] if kind == "text" else value, 1))
    return result


def _n(value):
    return ("number", value) if not isinstance(value, str) else ("name", value)


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    if problem is None and repr(expected) != repr(got) and not isinstance(expected, dict):
        problem = f"expected {expected!r}, got {got!r}"
    t.ok(label, problem is None, problem)


class _Instead:
    """For a moment, use another function under this name. So a check doesn't need functions that come later."""

    def __init__(self, name, func):
        self.name, self.func = name, func

    def __enter__(self):
        self.old = globals()[self.name]
        globals()[self.name] = self.func

    def __exit__(self, *error):
        globals()[self.name] = self.old


def _no_endless_loop():
    """Stops a Kopi loop that never ends, if world.step() is missing."""
    calls, real = [0], calculate

    def counted(tree, world):
        calls[0] += 1
        if calls[0] > 3 * MAX_STEPS:
            raise RuntimeError("this loop never ends. Call world.step() before every round / panggil world.step() sebelum setiap putaran")
        return real(tree, world)
    return _Instead("calculate", counted)


def _fails(t, label, func, *args, must_contain=""):
    """The call must raise a KopiError."""
    t.current = label
    try:
        got = func(*args)
    except KopiError as error:
        t.ok(label, must_contain in str(error), f"the message must contain {must_contain!r}, got {str(error)!r}")
        return
    t.ok(label, False, f"expected a KopiError, got {got!r}")


def _read(t, func, tokens, expected, rest="", *more):
    label = f"{func.__name__}, tokens: {' '.join(repr(value) if kind == 'text' else str(value) for kind, value, line in tokens)}"
    t.current, reader = label, Reader(tokens)
    _show(t, label, expected, func(reader, *more))
    t.ok(label, reader.look() == rest, f"afterwards, the next token must be {rest!r}, but it is {reader.look()!r}")


def _test_tokenize(t):
    for code, expected in (("a = 2  # dua", [("name", "a", 1), ("sign", "=", 1), ("number", 2, 1)]), ("", []), ("# x\n\n3.50", [("number", 3.5, 3)]), ('cetak "a # b"', [("word", "cetak", 1), ("text", "a # b", 1)]),
                           ('""\t"jika"', [("text", "", 1), ("text", "jika", 1)]), ("jikaa jika _x1", [("name", "jikaa", 1), ("word", "jika", 1), ("name", "_x1", 1)]),
                           ("a<=b==c=d!=1>=2<3>4", [("name", "a", 1), ("sign", "<=", 1), ("name", "b", 1), ("sign", "==", 1), ("name", "c", 1), ("sign", "=", 1), ("name", "d", 1), ("sign", "!=", 1), ("number", 1, 1), ("sign", ">=", 1), ("number", 2, 1), ("sign", "<", 1), ("number", 3, 1), ("sign", ">", 1), ("number", 4, 1)]),
                           ("f(a,\nb){}\n+-*/%", [("name", "f", 1), ("sign", "(", 1), ("name", "a", 1), ("sign", ",", 1), ("name", "b", 2), ("sign", ")", 2), ("sign", "{", 2), ("sign", "}", 2)] + [("sign", sign, 3) for sign in "+-*/%"])):
        t.current = f"tokenize({code!r})"
        _show(t, t.current, expected, tokenize(code))
    for code, line in (("a = 1\nb = 2 $ 3", "2"), ('"never closed', "1"), ('\n\n"over\nthe line"', "3"), ("a ! b", "1")):
        _fails(t, f"tokenize({code!r})", tokenize, code, must_contain=line)


def _test_atom(t):
    for value, expected in ((7, _n(7)), (2.5, _n(2.5)), ("=halo", ("text", "halo")), ("harga", _n("harga"))):
        _read(t, read_atom, _tokens(value, "+", 1), expected, "+")
    _read(t, read_atom, [("text", "(", 1)], ("text", "("))
    _read(t, read_atom, _tokens("-", 5, "*"), ("op", "-", _n(0), _n(5)), "*")
    _read(t, read_atom, _tokens("-", "-", "x"), ("op", "-", _n(0), ("op", "-", _n(0), _n("x"))))
    _read(t, read_atom, _tokens("f", "(", ")", "+"), ("call", "f", []), "+")
    for tokens in (_tokens("*", 3), _tokens("cetak"), _tokens(")"), [], _tokens("-")):
        _fails(t, f"read_atom, tokens: {[value for _, value, _ in tokens]}", lambda: read_atom(Reader(tokens)))


def _test_level(t):
    def part(reader):
        return ("number", reader.take())
    signs = ("+", "-")
    _read(t, read_level, _tokens(10, "-", 3, "-", 2), ("op", "-", ("op", "-", _n(10), _n(3)), _n(2)), "", signs, part)
    _read(t, read_level, _tokens(4, "*", 2), _n(4), "*", signs, part)
    _read(t, read_level, _tokens(1, "+", 2, "-", 3, "+", 4, ")"), ("op", "+", ("op", "-", ("op", "+", _n(1), _n(2)), _n(3)), _n(4)), ")", signs, part)


def _write(rng, depth):
    """A random calculation, as tokens. Python reads it with the same rules."""
    if depth == 0 or rng.random() < 0.2:
        return [rng.randint(0, 9)]
    if rng.random() < 0.3:
        return ["(", *_write(rng, depth - 1), ")"]
    return [*_write(rng, depth - 1), rng.choice("+-*/%"), *_write(rng, depth - 1)]


def _from_python(node):
    if isinstance(node, ast.Constant):
        return _n(node.value)
    return ("op", {"Add": "+", "Sub": "-", "Mult": "*", "Div": "/", "Mod": "%"}[type(node.op).__name__], _from_python(node.left), _from_python(node.right))


def _test_value(t):
    _read(t, read_value, _tokens(1, "+", 2, "*", 3), ("op", "+", _n(1), ("op", "*", _n(2), _n(3))))
    _read(t, read_value, _tokens("(", 1, "+", 2, ")", "*", 3, "}"), ("op", "*", ("op", "+", _n(1), _n(2)), _n(3)), "}")
    _read(t, read_value, _tokens("a", "+", 1, "<=", "b", "*", 2), ("op", "<=", ("op", "+", _n("a"), _n(1)), ("op", "*", _n("b"), _n(2))))
    for sign in ("<", ">", ">=", "==", "!="):
        _read(t, read_value, _tokens("a", sign, "=x"), ("op", sign, _n("a"), ("text", "x")))
    _read(t, read_value, _tokens("f", "(", 1, "+", 2, ",", "g", "(", ")", ",", "-", "x", ")", "-", 1), ("op", "-", ("call", "f", [("op", "+", _n(1), _n(2)), ("call", "g", []), ("op", "-", _n(0), _n("x"))]), _n(1)))
    rng = random.Random(1)
    for _ in range(25):
        values = _write(rng, 4)
        _read(t, read_value, _tokens(*values), _from_python(ast.parse(" ".join(map(str, values)), mode="eval").body))
    for values in ((1, "+"), ("(", 1), ("f", "(", 1, 2, ")"), ("f", "(", 1, ","), ("(", ")")):
        _fails(t, f"read_value, tokens: {values}", lambda: read_value(Reader(_tokens(*values))))


def _test_block(t):
    def only_print(reader):
        reader.expect("cetak")
        return ("print", ("number", reader.take()))
    with _Instead("read_command", only_print):
        _read(t, read_block, _tokens("{", "}", "cetak"), [], "cetak")
        _read(t, read_block, _tokens("{", "cetak", 1, "cetak", 2, "}", "}"), [("print", _n(1)), ("print", _n(2))], "}")
        for values in (("cetak", 1), ("{", "cetak", 1), ("{",)):
            _fails(t, f"read_block, tokens: {values}", lambda: read_block(Reader(_tokens(*values))))


def _test_command(t):
    one, two = ["{", "cetak", 1, "}"], ["{", "cetak", 2, "}"]
    print_1, print_2 = [("print", _n(1))], [("print", _n(2))]
    for values, expected, rest in ((("cetak", "a", "+", 1, "b"), ("print", ("op", "+", _n("a"), _n(1))), "b"), (("kembali", 5), ("return", _n(5)), ""), (("a", "=", "b", "*", 2, "c"), ("set", "a", ("op", "*", _n("b"), _n(2))), "c"),
                                   (("halo", "(", 1, ")", "cetak"), ("call", "halo", [_n(1)]), "cetak"), (("jika", "a", ">", 1, *one, "cetak"), ("if", ("op", ">", _n("a"), _n(1)), print_1, []), "cetak"),
                                   (("jika", "a", *one, "lainnya", *two), ("if", _n("a"), print_1, print_2), ""), (("selama", "a", *one, "a"), ("while", _n("a"), print_1), "a"),
                                   (("fungsi", "f", "(", ")", *one), ("function", "f", [], print_1), ""), (("fungsi", "f", "(", "a", ",", "b", ")", "{", "kembali", "a", "}"), ("function", "f", ["a", "b"], [("return", _n("a"))]), ""),
                                   (("jika", 1, "{", "jika", 2, *one, "lainnya", *two, "}"), ("if", _n(1), [("if", _n(2), print_1, print_2)], []), "")):
        _read(t, read_command, _tokens(*values), expected, rest)
    for values in ((5,), ("a", 5), ("lainnya", *one), ("}",), ("cetak",), ("fungsi", "f", *one), ("fungsi", "f", "(", 1, ")", *one), ("jika", 1, "cetak", 1)):
        _fails(t, f"read_command, tokens: {values}", lambda: read_command(Reader(_tokens(*values))))


def _test_combine(t):
    for sign, left, right, expected in (("+", 2, 3, 5), ("+", "a", 4.0, "a4"), ("+", True, "!", "benar!"), ("+", "a", "b", "ab"), ("-", 2, 5, -3), ("*", 2, 1.5, 3.0), ("/", 7, 2, 3.5), ("%", 17, 5, 2), ("/", 0, 5, 0.0), ("<", 2, 2, False), ("<=", 2, 2, True), (">", 3, 2, True), (">=", 1, 2, False), (">=", 2, 2, True),
                                        ("<", "ani", "budi", True), (">=", "b", "a", True), ("==", 1, "1", False), ("!=", 1, "1", True), ("==", "a", "a", True), ("!=", 2, 2, False), ("==", 4, 4.0, True)):
        t.current = f"combine({sign!r}, {left!r}, {right!r})"
        _show(t, t.current, expected, combine(sign, left, right))
    for sign, left, right in (("/", 1, 0), ("%", 1, 0), ("/", 1, 0.0), ("-", "a", 1), ("*", "a", 2), ("*", 2, "a"), ("*", "a", "b"), ("%", "a", 2), ("%", "%d", 5), ("<", "a", 1), (">=", 1, "a"), ("/", "a", "b"), ("-", "a", "a"), ("%", "a", "b")):
        _fails(t, f"combine({sign!r}, {left!r}, {right!r})", combine, sign, left, right)


def _world(names=(), functions=()):
    world = World()
    world.names, world.functions = dict(names), dict(functions)
    return world


_DOUBLE = {"double": (["x"], [("return", ("op", "*", _n("x"), _n(2)))])}


def _test_calculate(t):
    def only_double(name, values, world):
        if name != "double":
            raise KopiError("unknown function")
        return values[0] * 2
    with _Instead("call_function", only_double):
        _check_calculate(t)


def _check_calculate(t):
    for tree, expected in ((_n(3), 3), (("text", "a"), "a"), (_n("harga"), 500), (("op", "-", ("op", "*", _n(2), _n("harga")), _n(1)), 999), (("op", "-", _n(1), _n(4)), -3), (("op", "+", ("call", "double", [("op", "+", _n(1), _n(2))]), _n(1)), 7)):
        t.current = f"calculate({tree}, world with harga = 500 and double(x))"
        _show(t, t.current, expected, calculate(tree, _world({"harga": 500}, _DOUBLE)))
    for tree in (_n("nothing"), ("op", "/", _n(1), _n(0)), ("call", "nothing", [])):
        _fails(t, f"calculate({tree}, an empty world)", calculate, tree, _world())


def _test_run(t):
    def up(name, by=1):
        return ("set", name, ("op", "+", _n(name), _n(by)))
    count = ("while", ("op", "<", _n("a"), _n(3)), [up("a"), ("print", _n("a"))])
    for commands, names, output, after in (([("print", ("op", "<", _n(1), _n(2))), ("print", _n(4.0))], {}, ["benar", "4"], {}), ([("set", "a", _n(5)), up("a")], {}, [], {"a": 6}), ([count], {"a": 0}, ["1", "2", "3"], {"a": 3}), ([count], {"a": 9}, [], {"a": 9}),
                                           ([("if", _n("a"), [("print", _n(1))], [("print", _n(2))])], {"a": 0}, ["2"], {"a": 0}), ([("if", _n("a"), [("print", _n(1))], [("print", _n(2))])], {"a": "x"}, ["1"], {"a": "x"}), ([("if", _n("a"), [("print", _n(1))], [])], {"a": ""}, [], {"a": ""}),
                                           ([("print", _n(8)), ("print", ("text", "x"))], {}, ["8", "x"], {})):
        world = _world(names)
        t.current = f"run_block({commands}), names: {names}"
        run_block(commands, world)
        _show(t, t.current + ": output", output, world.output)
        _show(t, t.current + ": names afterwards", after, world.names)
    world = _world()
    run_block([("function", "f", ["x"], [("print", _n("x"))])], world)
    _show(t, 'world.functions after ("function", "f", ["x"], [...])', {"f": (["x"], [("print", _n("x"))])}, world.functions)
    t.current = '("return", 5) inside of ("if", ...)'
    try:
        run_block([("if", _n(1), [("return", _n(5))], []), ("print", _n(1))], world)
        t.ok(t.current, False, "expected that Return is raised")
    except Return as result:
        _show(t, t.current, 5, result.value)
    calls = []
    with _Instead("call_function", lambda name, values, world: calls.append((name, values)) or 0):
        run_block([("call", "f", [_n(8)])], _world())
    _show(t, 'run_block([("call", "f", [("number", 8)])]) must calculate the call', [("f", [8])], calls)
    for commands in ([("while", _n(1), [])], [("while", _n(1), [("set", "a", _n(1))])]):
        with _no_endless_loop():
            _fails(t, f"run_block({commands}), a loop without an end", run_block, commands, _world())
    world = _world()
    run_block([("set", "a", _n(1)), ("while", ("op", "<", _n("a"), _n(3)), [up("a")])], world)
    _show(t, "world.steps after 2 commands and 2 rounds with 1 command each", [6], world.steps)


def _test_call(t):
    functions = dict(_DOUBLE)
    functions["quiet"] = ([], [("set", "a", _n(99)), ("print", _n("a"))])
    functions["early"] = (["n"], [("while", _n(1), [("if", ("op", ">", _n("n"), _n(5)), [("return", _n("n"))], []), ("set", "n", ("op", "+", _n("n"), _n(1)))])])
    functions["sum"] = (["n"], [("if", ("op", "==", _n("n"), _n(0)), [("return", _n(0))], []), ("return", ("op", "+", _n("n"), ("call", "sum", [("op", "-", _n("n"), _n(1))])))])
    functions["mix"] = (["a", "b"], [("return", ("op", "-", ("op", "*", _n("a"), _n("c")), _n("b")))])
    for name, values, expected, output in (("double", [4], 8, []), ("quiet", [], 0, ["99"]), ("early", [2], 6, []), ("sum", [10], 55, []), ("mix", [2, 3], 197, [])):
        world = _world({"a": 1, "c": 100}, functions)
        t.current = f"call_function({name!r}, {values}, world with a = 1, c = 100)"
        _show(t, t.current, expected, call_function(name, values, world))
        _show(t, t.current + ": output", output, world.output)
        _show(t, t.current + ": names outside afterwards", {"a": 1, "c": 100}, world.names)
    world = _world()
    run_block([("function", "f", ["x"], [("print", _n("x"))]), ("call", "f", [_n(8)]), ("print", _n(9))], world)
    _show(t, "a function that is made and called by run_block", ["8", "9"], world.output)
    for name, values in (("nothing", []), ("double", []), ("double", [1, 2])):
        _fails(t, f"call_function({name!r}, {values}, world)", call_function, name, values, _world({}, functions))


def _test_program(t):
    programs = [('cetak "halo"', ["halo"]), ("", []), ("a = 1\nselama a < 4 { cetak a * a  a = a + 1 }", ["1", "4", "9"]), ("cetak 10 - 3 - 2  cetak 2 + 3 * 4  cetak -(2 + 3) * 2  cetak 7 / 2  cetak 8 / 2", ["5", "14", "-10", "3.5", "4"]),
                ('fungsi fak(n) {\n  jika n <= 1 { kembali 1 }\n  kembali n * fak(n - 1)\n}\ncetak "5! = " + fak(5)', ["5! = 120"]), ('n = 1\nselama n <= 5 {\n  jika n % 3 == 0 { cetak "fizz" } lainnya { cetak n }\n  n = n + 1\n}', ["1", "2", "fizz", "4", "5"])]
    for code, expected in programs:
        t.current = f"run_program({code!r})"
        _show(t, t.current, expected, run_program(code))
    for code, before in (("cetak 1\ncetak 1 / 0\ncetak 2", ["1"]), ("cetak 1\ncetak )", []), ("cetak 1 $", []), ("cetak 5  kembali 3  cetak 6", ["5"]), ("selama 1 { }", []), ("fungsi f(n) { kembali f(n + 1) }\ncetak 3\ncetak f(0)", ["3"]), ("cetak x", []), ("jika 1 {", [])):
        t.current = f"run_program({code!r})"
        with _no_endless_loop():
            got = run_program(code)
        t.ok(t.current, isinstance(got, list) and len(got) == len(before) + 1 and got[:-1] == before and got[-1].startswith("KESALAHAN: "), f"expected {before} and one line that starts with 'KESALAHAN: ', got {got}")


def run_checker():
    _check_all("Topic 50 - Kopi", [
        (tokenize, _test_tokenize, (), ("eval", "exec")),
        (read_atom, _test_atom, (), ("eval", "exec")),
        (read_level, _test_level, (), ()),
        (read_value, _test_value, ("read_level",), ("eval", "exec")),
        (read_block, _test_block, (), ()),
        (read_command, _test_command, (), ()),
        (show, _cases(show, "show", [((True,), "benar"), ((False,), "salah"), ((4.0,), "4"), ((3.5,), "3.5"), ((7,), "7"), (("halo",), "halo"), ((-2.0,), "-2"), ((0,), "0")]), (), ()),
        (combine, _test_combine, (), ("eval", "exec")),
        (calculate, _test_calculate, (), ("eval", "exec")),
        (run_block, _test_run, (), ()),
        (call_function, _test_call, (), ()),
        (run_program, _test_program, (), ()),
    ])


if __name__ == "__main__":
    files = [name for name in sys.argv[1:] if not name.startswith("--")]
    if files:
        for output_line in run_program(Path(files[0]).read_text(encoding="utf-8")) or []:
            print(output_line)
    else:
        run_checker()
