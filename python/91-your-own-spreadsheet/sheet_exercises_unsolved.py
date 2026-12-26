"""
Topic 91 - Your Own Spreadsheet Exercises (UNSOLVED)
Topik 91 - Latihan Spreadsheet Buatan Sendiri (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python sheet_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python sheet_exercises_solved.py --open my_file.csv
       Your own spreadsheet in the terminal: change a cell, and everything that needs it changes too. Without
       a file name it opens an example.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python sheet_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python sheet_exercises_solved.py --open my_file.csv
       Spreadsheet buatanmu sendiri di terminal: ubah satu sel, dan semua yang membutuhkannya ikut berubah.
       Tanpa nama file, ia membuka sebuah contoh.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - No eval and no exec: a formula from a file could be anything. / Tanpa eval dan exec: rumus dari sebuah
      file bisa berisi apa saja.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

The values in the cells / Nilai di dalam sel:
    a number, a text, True or False, None (empty), or an error: a text that begins with "#", like "#DIV/0!"
    sebuah angka, teks, True atau False, None (kosong), atau error: teks yang diawali "#", seperti "#DIV/0!"

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as sheet_exercises_solved.py. / Simpan jawabanmu sebagai sheet_exercises_solved.py.
"""

import csv
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

CELL = r"\$?[A-Z]{1,3}\$?[0-9]+"      # one cell, with or without $ / satu sel, dengan atau tanpa $


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def column_name(number):
    """
    Exercise 1 / Soal 1: What comes after Z?
    EN: Column 1 is called A, 2 is B, 26 is Z, 27 is AA, 28 is AB, 52 is AZ, 53 is BA, and 703 is AAA. Return
        the name of a column.
    ID: Kolom 1 bernama A, 2 bernama B, 26 bernama Z, 27 bernama AA, 28 bernama AB, 52 bernama AZ, 53 bernama
        BA, dan 703 bernama AAA. Kembalikan nama sebuah kolom.
    Example / Contoh: column_name(28)   -> "AB"
    """
    pass


def cell_place(name):
    """
    Exercise 2 / Soal 2: Where is B12?
    EN: Return (row, column) of a cell as two numbers, both counted from 1. There can be $ signs in the name;
        they don't change the place.
    ID: Kembalikan (baris, kolom) dari sebuah sel sebagai dua angka, keduanya dihitung dari 1. Bisa ada tanda
        $ di dalam namanya; tanda itu tidak mengubah tempatnya.
    Example / Contoh: cell_place("$B12")   -> (12, 2)
    """
    pass


def read_cell(text):
    """
    Exercise 3 / Soal 3: What did you type?
    EN: You type a text into a cell. Which value does the cell get? Nothing: None. TRUE or FALSE, in capital
        or small letters: True or False. Something that begins with ' (an apostrophe): the text after it,
        unchanged (that's how "007" stays a text). A number: maybe a sign, then digits with at most one dot,
        then maybe e and a whole number (1e3 is 1000), then maybe a % (5% is 0.05), and there may be spaces
        around it. Everything else stays the same text. Be careful: Python's float() accepts more than this,
        for example "nan" and "1_000".
    ID: Kamu mengetik sebuah teks ke dalam sel. Nilai apa yang didapat sel itu? Tidak ada apa-apa: None. TRUE
        atau FALSE, dengan huruf besar atau kecil: True atau False. Sesuatu yang diawali ' (apostrof): teks
        setelahnya, tidak berubah (begitulah "007" tetap menjadi teks). Sebuah angka: mungkin ada tanda, lalu
        digit dengan paling banyak satu titik, lalu mungkin e dan bilangan bulat (1e3 adalah 1000), lalu
        mungkin % (5% adalah 0.05), dan boleh ada spasi di sekitarnya. Yang lain tetap menjadi teks yang sama.
        Hati-hati: float() milik Python menerima lebih banyak dari ini, misalnya "nan" dan "1_000".
    Example / Contoh: read_cell("5%")   -> 0.05
    Example / Contoh: read_cell("'007")   -> "007"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - PRACTICE
# ---------------------------------------------------------------------------

def cells_in(area):
    """
    Exercise 4 / Soal 4: All cells of a range
    EN: Return a list with the names of all cells in a range like "A1:B3", row by row, from left to right,
        without $. The two corners can stand in any order: "B3:A1" is the same range. A single cell like "C5"
        is a range with one cell. Use your Exercises 1 and 2.
    ID: Kembalikan list berisi nama semua sel dalam range seperti "A1:B3", baris demi baris, dari kiri ke
        kanan, tanpa $. Kedua sudutnya boleh ditulis dalam urutan apa pun: "B3:A1" adalah range yang sama.
        Satu sel seperti "C5" adalah range dengan satu sel. Pakai Soal 1 dan 2 buatanmu.
    Example / Contoh: cells_in("A1:B2")   -> ["A1", "B1", "A2", "B2"]
    """
    pass


def split_formula(formula):
    """
    Exercise 5 / Soal 5: Cut a formula into pieces
    EN: A formula begins with "=". Cut what follows into pieces and return a list of (kind, value). ("number",
        2.5), ("text", "Hi") without the quotes, ("cell", "A1") and ("range", "A1:B3") without $, ("name",
        "SUM") for the name of a function, which always stands directly before a "(", ("bool", True) for TRUE
        and FALSE, and ("sign", "+") for the signs + - * / ^ & = < > <= >= <> ( ) and the comma. Leave out
        spaces. Outside of quotes, small letters count as capital letters. Careful: LOG10(5) begins with a
        function, although LOG10 is also a cell. The formula has no mistakes, and there are no quotes inside a
        text.
    ID: Sebuah rumus diawali "=". Potong yang setelahnya menjadi bagian-bagian dan kembalikan list berisi
        (jenis, nilai). ("number", 2.5), ("text", "Hi") tanpa tanda kutip, ("cell", "A1") dan ("range",
        "A1:B3") tanpa $, ("name", "SUM") untuk nama function, yang selalu tepat berada sebelum "(", ("bool",
        True) untuk TRUE dan FALSE, dan ("sign", "+") untuk tanda + - * / ^ & = < > <= >= <> ( ) dan koma.
        Lewati spasi. Di luar tanda kutip, huruf kecil dianggap huruf besar. Hati-hati: LOG10(5) diawali
        sebuah function, walaupun LOG10 juga sebuah sel. Rumusnya tidak punya kesalahan, dan tidak ada tanda
        kutip di dalam teks.
    Example / Contoh: split_formula('=a1 & "Hi"')   -> [("cell", "A1"), ("sign", "&"), ("text", "Hi")]
    """
    pass


def move_formula(formula, down, right):
    """
    Exercise 6 / Soal 6: What does the $ do?
    EN: You copy a formula to a cell that is down rows further down and right columns further to the right
        (negative: up and left). Return the new formula. Every cell in it moves along, but a letter or a
        number with a $ before it stays. If a cell would leave the sheet (row or column smaller than 1), write
        #REF! instead of it. Texts in quotes and names of functions stay as they are. The formulas in this
        exercise use capital letters, and there are no ranges that leave the sheet.
    ID: Kamu menyalin sebuah rumus ke sel yang letaknya down baris lebih bawah dan right kolom lebih kanan
        (negatif: ke atas dan ke kiri). Kembalikan rumus barunya. Setiap sel di dalamnya ikut bergeser, tapi
        huruf atau angka dengan $ di depannya tetap. Kalau sebuah sel akan keluar dari lembar (baris atau
        kolom lebih kecil dari 1), tulis #REF! sebagai gantinya. Teks dalam tanda kutip dan nama function
        tetap seperti semula. Rumus di soal ini memakai huruf besar, dan tidak ada range yang keluar dari
        lembar.
    Example / Contoh: move_formula("=A1*$B$1", 2, 1)   -> "=B3*$B$1"
    """
    pass


def use_function(name, values):
    """
    Exercise 7 / Soal 7: SUM, AVERAGE, and friends
    EN: values are the values of the cells that a function gets. SUM, AVERAGE, MIN, and MAX look only at the
        numbers: they skip texts, True, False, and None. Without any number, SUM, MIN, and MAX give 0, and
        AVERAGE gives "#DIV/0!". If there is an error among the values, all four return the first error. COUNT
        tells how many numbers there are, and errors don't disturb it. ROUND gets exactly two numbers, x and
        how many digits after the dot (-2 means: to hundreds; it can also be a float like 2.0), and 5 always
        goes away from zero: 2.5 becomes 3 and -2.5 becomes -3 (Python's round does something else; use
        Decimal(str(x))). Any other name: "#NAME?".
    ID: values adalah nilai dari sel-sel yang diterima sebuah function. SUM, AVERAGE, MIN, dan MAX hanya
        melihat angka: teks, True, False, dan None dilewati. Tanpa satu pun angka, SUM, MIN, dan MAX memberi
        0, dan AVERAGE memberi "#DIV/0!". Kalau ada error di antara nilainya, keempatnya mengembalikan error
        pertama. COUNT memberi tahu ada berapa angka, dan error tidak mengganggunya. ROUND menerima tepat dua
        angka, x dan berapa digit setelah titik (-2 berarti: ke ratusan; bisa juga float seperti 2.0), dan 5
        selalu menjauhi nol: 2.5 menjadi 3 dan -2.5 menjadi -3 (round milik Python melakukan hal lain; pakai
        Decimal(str(x))). Nama lain: "#NAME?".
    Example / Contoh: use_function("AVERAGE", [80, None, "absent", 90])   -> 85
    """
    pass


def needs(formula):
    """
    Exercise 8 / Soal 8: Which cells does it need?
    EN: Return a sorted list of all cells that this formula reads, each name once and without $. The cells of
        a range count one by one. Sort like a dictionary: "A10" comes before "A2". A text that isn't a formula
        (it doesn't begin with "=") needs nothing. Use your Exercises 4 and 5.
    ID: Kembalikan list terurut berisi semua sel yang dibaca rumus ini, setiap nama sekali dan tanpa $. Sel di
        dalam range dihitung satu per satu. Urutkan seperti kamus: "A10" datang sebelum "A2". Teks yang bukan
        rumus (tidak diawali "=") tidak butuh apa pun. Pakai Soal 4 dan 5 buatanmu.
    Example / Contoh: needs("=SUM(B1:B3)*A1+B2")   -> ["A1", "B1", "B2", "B3"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def calculate(formula, values):
    """
    Exercise 9 / Soal 9: The calculator behind the sheet (challenge / tantangan)
    EN: Return the value of the formula. values is a dictionary {cell name: value}; a cell that is missing is
        empty (None). Use your Exercises 4, 5, and 7. From strong to weak: ( ), a minus or plus sign before a
        value, ^, then * and /, then + and -, then &, then = <> < > <= >=. Equal strength goes from left to
        right. This is not the same as in Python: -2^2 is 4, and 2^3^2 is 64. + - * / ^ and the minus sign: an
        empty cell counts as 0, True as 1, False as 0, and any text turns into the error "#VALUE!". Dividing
        by 0 gives "#DIV/0!". & glues two values together as texts: a number like format(number, ".15g"), TRUE
        or FALSE, and nothing for an empty cell. Comparing two texts: capital and small letters are equal. An
        empty cell is equal to 0 and to "". A number is never equal to a text. (You don't get < or > between
        different kinds.) If one side is an error, the result is this error; if both are, the left one.
        IF(question, yes, no) returns yes if the question is True or a number other than 0, otherwise no;
        without no, it gives False. An error in the question is the result, but an error in the part that
        isn't chosen doesn't matter. All other functions: collect the values of all arguments in one list and
        use Exercise 7.
    ID: Kembalikan nilai rumus itu. values adalah dictionary {nama sel: nilai}; sel yang tidak ada berarti
        kosong (None). Pakai Soal 4, 5, dan 7 buatanmu. Dari kuat ke lemah: ( ), tanda minus atau plus di
        depan sebuah nilai, ^, lalu * dan /, lalu + dan -, lalu &, lalu = <> < > <= >=. Yang sama kuat
        dikerjakan dari kiri ke kanan. Ini tidak sama dengan Python: -2^2 adalah 4, dan 2^3^2 adalah 64. + - *
        / ^ dan tanda minus: sel kosong dihitung 0, True dihitung 1, False dihitung 0, dan teks apa pun
        berubah menjadi error "#VALUE!". Membagi dengan 0 memberi "#DIV/0!". & menempelkan dua nilai sebagai
        teks: angka seperti format(number, ".15g"), TRUE atau FALSE, dan tidak ada apa-apa untuk sel kosong.
        Membandingkan dua teks: huruf besar dan kecil dianggap sama. Sel kosong sama dengan 0 dan sama dengan
        "". Angka tidak pernah sama dengan teks. (Kamu tidak mendapat < atau > di antara jenis yang berbeda.)
        Kalau satu sisi berisi error, hasilnya error itu; kalau keduanya, yang kiri. IF(pertanyaan, ya, tidak)
        mengembalikan ya kalau pertanyaannya True atau angka selain 0, kalau tidak, tidak; tanpa bagian tidak,
        hasilnya False. Error di pertanyaannya menjadi hasilnya, tapi error di bagian yang tidak dipilih tidak
        berpengaruh. Semua function lain: kumpulkan nilai semua argumennya dalam satu list dan pakai Soal 7.
    Example / Contoh: calculate("=IF(A1>=75,\\"pass\\",\\"fail\\")", {"A1": 80})   -> "pass"
    """
    pass


def recalculate(sheet):
    """
    Exercise 10 / Soal 10: Everything in the right order (challenge / tantangan)
    EN: sheet is a dictionary {cell name: what was typed}. Return a dictionary with the same keys in the same
        order and the calculated values. A formula can only be calculated when all the cells it needs are
        ready, and those can stand anywhere in the dictionary. A cell that needs itself, directly or through
        other cells, gets "#CYCLE!", and so does every cell that needs such a cell. A sheet can be long: a
        chain of 2000 formulas must work, and Python stops a function that calls itself about 1000 times deep.
        Use your Exercises 3, 8, and 9.
    ID: sheet adalah dictionary {nama sel: yang diketik}. Kembalikan dictionary dengan key yang sama dalam
        urutan yang sama dan nilai yang sudah dihitung. Sebuah rumus baru bisa dihitung kalau semua sel yang
        dibutuhkannya sudah siap, dan sel-sel itu bisa berada di mana saja di dictionary. Sel yang membutuhkan
        dirinya sendiri, langsung atau lewat sel lain, mendapat "#CYCLE!", begitu juga setiap sel yang
        membutuhkan sel seperti itu. Sebuah lembar bisa panjang: rantai 2000 rumus harus berhasil, dan Python
        menghentikan function yang memanggil dirinya sendiri sedalam kira-kira 1000 kali. Pakai Soal 3, 8, dan
        9 buatanmu.
    Example / Contoh: recalculate({"A1": "=A2*2", "A2": "5"})   -> {"A1": 10, "A2": 5}
    """
    pass


# ---------------------------------------------------------------------------
# DEMO: python sheet_exercises_solved.py --open [FILE.csv]
# ---------------------------------------------------------------------------

EXAMPLE = {"A1": "Item", "B1": "Price", "C1": "Pieces", "D1": "Total",
           "A2": "Tea", "B2": "5000", "C2": "3", "D2": "=B2*C2",
           "A3": "Rice", "B3": "12000", "C3": "2", "D3": "=B3*C3",
           "A4": "Discount", "B4": "10%", "D4": "=-ROUND(SUM(D2:D3)*B4,-2)",
           "A5": "To pay", "D5": "=SUM(D2:D4)", "E5": '=IF(D5>30000,"big order","small order")'}


def _show(sheet):
    values = recalculate(sheet)
    places = [cell_place(name) for name in sheet] or [(1, 1)]
    table = [[""] + [column_name(c) for c in range(1, max(c for r, c in places) + 1)]]
    for row in range(1, max(r for r, c in places) + 1):
        line = [str(row)]
        for letters in table[0][1:]:
            value = values.get(f"{letters}{row}")
            line.append("" if value is None else str(value).upper() if isinstance(value, bool) else value if isinstance(value, str) else format(value, ".10g"))
        table.append(line)
    widths = [max(len(line[i]) for line in table) for i in range(len(table[0]))]
    for line in table:
        print("  ".join(text.rjust(width) for text, width in zip(line, widths)))


def _open(sheet):
    try:
        recalculate(sheet)
    except Exception as error:
        print(f"I can't read a formula in this file ({type(error).__name__}). / Aku tidak bisa membaca salah satu rumus di file ini.")
        return
    while True:
        _show(sheet)
        print("\nType A1=5 or A1==B1*2, or only Enter to stop. / Ketik A1=5 atau A1==B1*2, atau Enter saja untuk berhenti.")
        try:
            typed = input("> ").strip()
        except EOFError:
            typed = ""
        if not typed:
            return
        name, sign, text = typed.partition("=")
        if sign and re.fullmatch(r"[A-Z]{1,2}[1-9][0-9]?", name.strip().upper()):
            changed = {**sheet, name.strip().upper(): text.strip()}
            try:
                recalculate(changed)
                sheet = changed
            except Exception as error:
                print(f"I can't read this formula ({type(error).__name__}). / Aku tidak bisa membaca rumus ini.")
        else:
            print("Example / Contoh: B2=7000")


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah di bawah garis ini
# ---------------------------------------------------------------------------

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


# The expected values come from a real spreadsheet program. / Nilai yang diharapkan berasal dari program
# spreadsheet sungguhan.
def _test_column(t):
    for number, expected in [(1, 'A'), (2, 'B'), (26, 'Z'), (27, 'AA'), (28, 'AB'), (52, 'AZ'), (53, 'BA'), (78, 'BZ'), (79, 'CA'), (676, 'YZ'), (702, 'ZZ'), (703, 'AAA'), (704, 'AAB'), (1378, 'AZZ'), (16384, 'XFD')]:
        t.case(f"column_name({number})", column_name, (number,), expected)


def _test_place(t):
    for name, expected in [('A1', (1, 1)), ('B12', (12, 2)), ('$B12', (12, 2)), ('Z$3', (3, 26)), ('$AA$10', (10, 27)), ('AZ7', (7, 52)), ('BA1', (1, 53)), ('XFD1048576', (1048576, 16384))]:
        t.case(f"cell_place({name!r})", cell_place, (name,), expected)


def _test_read(t):
    for text, expected in [('5', 5), ('-2.5', -2.5), ('+4', 4), ('007', 7), ("'007", '007'), ('5%', 0.05), ('-12.5%', -0.125), ('.5', 0.5), ('7.', 7), ('1e3', 1000), ('2.5E-2', 0.025), (' 8 ', 8), ('TRUE', True), ('false', False), ('True', True), ('true', True), ('', None), ('hello', 'hello'), ('3 apples', '3 apples'), ('nan', 'nan'), ('inf', 'inf'), ('1_000', '1_000'), ('Infinity', 'Infinity'), ("'5%", '5%'), ('-', '-'), ('%', '%'), ('5%%', '5%%'), ('e3', 'e3'), ("'", ''), (' tea ', ' tea ')]:
        t.case(f"read_cell({text!r})", read_cell, (text,), expected)


def _test_cells(t):
    for area, expected in (("A1:B2", ["A1", "B1", "A2", "B2"]), ("B3:A1", ["A1", "B1", "A2", "B2", "A3", "B3"]), ("C5", ["C5"]), ("A3:B2", ["A2", "B2", "A3", "B3"]), ("$Y$9:AB$10", ["Y9", "Z9", "AA9", "AB9", "Y10", "Z10", "AA10", "AB10"]), ("D7:D9", ["D7", "D8", "D9"])):
        t.case(f"cells_in({area!r})", cells_in, (area,), expected)


def _test_split(t):
    for formula, expected in [('=a1 & "Hi"', [('cell', 'A1'), ('sign', '&'), ('text', 'Hi')]), ('=SUM($A$1:B3,2.5)*-1', [('name', 'SUM'), ('sign', '('), ('range', 'A1:B3'), ('sign', ','), ('number', 2.5), ('sign', ')'), ('sign', '*'), ('sign', '-'), ('number', 1)]), ('=LOG10(LOG10)', [('name', 'LOG10'), ('sign', '('), ('cell', 'LOG10'), ('sign', ')')]), ('=IF(A1<>"sum(a1)",true,FALSE)', [('name', 'IF'), ('sign', '('), ('cell', 'A1'), ('sign', '<>'), ('text', 'sum(a1)'), ('sign', ','), ('bool', True), ('sign', ','), ('bool', False), ('sign', ')')]), ('=1<=2>=3<4>5=6', [('number', 1), ('sign', '<='), ('number', 2), ('sign', '>='), ('number', 3), ('sign', '<'), ('number', 4), ('sign', '>'), ('number', 5), ('sign', '='), ('number', 6)]), ('=""&x$12^.5/7', [('text', ''), ('sign', '&'), ('cell', 'X12'), ('sign', '^'), ('number', 0.5), ('sign', '/'), ('number', 7)]), ('=round( b2:$c$4 , 0 )', [('name', 'ROUND'), ('sign', '('), ('range', 'B2:C4'), ('sign', ','), ('number', 0), ('sign', ')')])]:
        t.case(f"split_formula({formula!r})", split_formula, (formula,), expected)


def _test_move(t):
    for formula, down, right, expected in [('=A1*$B$1', 2, 1, '=B3*$B$1'), ('=SUM(A$1:A5)/$C7', 3, 2, '=SUM(C$1:C8)/$C10'), ('=B2+C3', -1, -1, '=A1+B2'), ('=B2+A3', 0, -1, '=A2+#REF!'), ('=A1+B$1', -1, 0, '=#REF!+B$1'), ('=IF(Z9>1,"A1",LOG10(AZ1))', 1, 1, '=IF(AA10>1,"A1",LOG10(BA2))'), ('=$A1&A$1', 5, 5, '=$A6&F$1'), ('=X1+Y1+Z1', 0, 2, '=Z1+AA1+AB1'), ('=ROUND(D4,2)-$D$4', -3, -3, '=ROUND(A1,2)-$D$4'), ('=C1-AA10', 0, 0, '=C1-AA10'), ('=C5', -5, 0, '=#REF!')]:
        t.case(f"move_formula({formula!r}, {down}, {right})", move_formula, (formula, down, right), expected)


def _test_function(t):
    for name, values, expected in [('SUM', [1, 2, 3.5], 6.5), ('SUM', [], 0), ('SUM', ['a', True, None, 4], 4), ('SUM', [1, '#DIV/0!', '#VALUE!'], '#DIV/0!'), ('AVERAGE', [80, None, 'absent', 90], 85), ('AVERAGE', ['a', None], '#DIV/0!'), ('AVERAGE', [0, True, 5], 2.5), ('AVERAGE', ['#VALUE!', 1, '#DIV/0!'], '#VALUE!'), ('MIN', [5, -2, None, 'x'], -2), ('MIN', [4, 7, True], 4), ('MIN', ['a'], 0), ('MIN', [3, '#DIV/0!'], '#DIV/0!'), ('MAX', [-5, -2, None, False], -2), ('MAX', [], 0), ('MAX', [9, 12, 10], 12), ('MAX', ['#DIV/0!', 3], '#DIV/0!'), ('COUNT', [1, '2x', None, True, 0, '#DIV/0!', 7.5], 3), ('COUNT', [], 0), ('ROUND', [2.5, 0], 3), ('ROUND', [-2.5, 0], -3), ('ROUND', [2.675, 2], 2.68), ('ROUND', [1.005, 2], 1.01), ('ROUND', [1250, -2], 1300), ('ROUND', [0.125, 2], 0.13), ('ROUND', [7, 1], 7), ('ROUND', [-1.45, 1], -1.5), ('ROUND', ['#DIV/0!', 1], '#DIV/0!'), ('ROUND', [49, -2], 0), ('ROUND', [17.0, -1.0], 20), ('MEDIAN2', [1, 2], '#NAME?')]:
        t.case(f"use_function({name!r}, {values})", use_function, (name, values), expected)


def _test_needs(t):
    for formula, expected in [('=SUM(B1:B3)*A1+B2', ['A1', 'B1', 'B2', 'B3']), ('=A2+A10+A2', ['A10', 'A2']), ('=$C$1&"B7"', ['C1']), ('=IF(D1>E$2,F3,SUM(G1:H2,D1))', ['D1', 'E2', 'F3', 'G1', 'G2', 'H1', 'H2']), ('=sum(b2:a1)', ['A1', 'A2', 'B1', 'B2']), ('=LOG10(K5)', ['K5']), ('hello A1', []), ('5', []), ('=5', []), ('=1+1', [])]:
        t.case(f"needs({formula!r})", needs, (formula,), expected)


def _test_calculate(t):
    values = {'A1': 80, 'A2': 5, 'A3': 0, 'A4': 'Tea', 'A5': True, 'A6': '#DIV/0!', 'A7': '#VALUE!', 'A8': 2.5}
    for formula, expected in [('=1+2*3', 7), ('=(1+2)*3', 9), ('=2^3^2', 64), ('=-2^2', 4), ('=2^-1', 0.5), ('=2*-3', -6), ('=10-4-3', 3), ('=100/10/5', 2), ('=A1/A2*2', 32), ('=A1-A2+A8', 77.5), ('=--A2', 5), ('=+A2', 5), ('=1/A3', '#DIV/0!'), ('=A4+1', '#VALUE!'), ('=A5+A5', 2), ('=B1+1', 1), ('=B1*5', 0), ('=-A5', -1), ('=-A4', '#VALUE!'), ('=-B1', 0), ('=A4&" "&A2', 'Tea 5'), ('="x"&A8&B1&A5', 'x2.5TRUE'), ('=1+1&2+2', '24'), ('=0.1+0.2&""', '0.3'), ('=A4="tea"', True), ('=A4<>"TEA"', False), ('=A4<"Teb"', True), ('="b">"A"', True), ('=A1>=80', True), ('=A1>80', False), ('=A2<=4', False), ('=A2<5', False), ('=A2<=5', True), ('=A2>5', False), ('=IF(A1>90,1,A2=5)', True), ('=IF(A2=5,A2<>5,1)', False), ('=A2<6', True), ('=A2<>5', False), ('=B1=0', True), ('=B1=""', True), ('=""=B1', True), ('=0=B1', True), ('=B1=B2', True), ('=5="5"', False), ('="5"<>5', True), ('=1+1=2', True), ('=1=1=TRUE', True), ('=A6+A7', '#DIV/0!'), ('=A7+A6', '#VALUE!'), ('=A6&"x"', '#DIV/0!'), ('=A6=1', '#DIV/0!'), ('=A4+A6', '#VALUE!'), ('=A6*A4', '#DIV/0!'), ('=1/0+A7', '#DIV/0!'), ('=IF(A1>=75,"pass","fail")', 'pass'), ('=IF(A2>=75,"pass","fail")', 'fail'), ('=IF(A3,1,2)', 2), ('=IF(A2,1,2)', 1), ('=IF(A5,"y","n")', 'y'), ('=IF(B1,1,2)', 2), ('=IF(A2>9,1)', False), ('=IF(A2=0,"none",10/A2)', 2), ('=IF(A3=0,"none",10/A3)', 'none'), ('=IF(A6,1,2)', '#DIV/0!'), ('=IF(FALSE,A6,A7)', '#VALUE!'), ('=IF(A1>70,IF(A1>90,"A","B"),"C")', 'B'), ('=IF(A2=5,B1)&"!"', '!'), ('=SUM(A1:A5)', 85), ('=SUM(A1,A2,10)', 95), ('=SUM(A1:A2,A8,A1)*2', 335), ('=SUM(A1:A6)', '#DIV/0!'), ('=AVERAGE(A1:A3)', 28.333333333333332), ('=MAX(A1:A3)-MIN(A1:A3)', 80), ('=COUNT(A1:A8)', 4), ('=ROUND(A8,0)', 3), ('=ROUND(A1/3,2)', 26.67), ('=ROUND(AVERAGE(A1:A2)*1.1,1)', 46.8), ('=-SUM(A1:A2)^2', 7225), ('=NOPE(A1)', '#NAME?'), ('=SUM(B1:C9)', 0), ('=(A1+A2)*(A2-A3)/(1+A2)', 70.83333333333333), ('="a"&(1=1)', 'aTRUE'), ('=TRUE', True), ('="A1"', 'A1'), ('=2^0.5^2', 2.0000000000000004), ('=5-2^2', 1), ('=6/2*3-4+1', 6), ('="("&A2&")"', '(5)')]:
        t.case(f"calculate({formula!r}, {values})", calculate, (formula, values), expected)


def _test_recalculate(t):
    for sheet, expected in [({'A1': '=A2*2', 'A2': '5'}, {'A1': 10, 'A2': 5}), ({'D5': '=SUM(D2:D3)-D4', 'D4': '=ROUND(SUM(D2:D3)*B4,0)', 'B4': '10%', 'D3': '=B3*C3', 'D2': '=B2*C2', 'B2': '5000', 'C2': '3', 'B3': '12000', 'C3': '2'}, {'D5': 35100, 'D4': 3900, 'B4': 0.1, 'D3': 24000, 'D2': 15000, 'B2': 5000, 'C2': 3, 'B3': 12000, 'C3': 2}), ({'A1': "'007", 'B1': '=A1&"!"', 'C1': '=1/A2', 'D1': '=C1+1', 'E1': '=IF(A2=0,"empty",D1)', 'F1': 'hello', 'G1': 'TRUE', 'H1': '=G1+G1'}, {'A1': '007', 'B1': '007!', 'C1': '#DIV/0!', 'D1': '#DIV/0!', 'E1': 'empty', 'F1': 'hello', 'G1': True, 'H1': 2}), ({'A1': '=B1+C1', 'B1': '=C1+D1', 'C1': '=D1+D1', 'D1': '=E1', 'E1': '1'}, {'A1': 5, 'B1': 3, 'C1': 2, 'D1': 1, 'E1': 1}), ({'A10': '1', 'A9': '=A10+A8', 'A8': '3', 'B1': '=SUM(A8:A10)', 'C1': '=$a$10+a9'}, {'A10': 1, 'A9': 4, 'A8': 3, 'B1': 8, 'C1': 5})]:
        t.case(f"recalculate({sheet})", recalculate, (sheet,), expected)
    for sheet, expected in (({"A1": "=A1"}, {"A1": "#CYCLE!"}), ({"A1": "=B1", "B1": "=C1+1", "C1": "=A1", "D1": "=C1*2", "E1": "=COUNT(D1)", "F1": "3", "G1": "=F1"}, {"A1": "#CYCLE!", "B1": "#CYCLE!", "C1": "#CYCLE!", "D1": "#CYCLE!", "E1": "#CYCLE!", "F1": 3, "G1": 3}), ({"B2": "=IF(TRUE,1,B2)"}, {"B2": "#CYCLE!"}), ({"A1": "=A1+B1", "B1": "2", "C1": "=B1+A1"}, {"A1": "#CYCLE!", "B1": 2, "C1": "#CYCLE!"}), ({}, {})):
        t.case(f"recalculate({sheet})", recalculate, (sheet,), expected)
    long = {f"A{row}": f"=A{row - 1}+1" for row in range(2000, 1, -1)}
    long["A1"] = "1"
    got = t.call("recalculate(a chain of 2000 formulas)", recalculate, long)
    t.ok("recalculate(a chain of 2000 formulas)", isinstance(got, dict) and got.get("A2000") == 2000 and list(got) == list(long), "A2000 should be 2000, and the keys should keep their order")


if __name__ == "__main__":
    if "--open" in sys.argv:
        file = sys.argv[sys.argv.index("--open") + 1:]
        if file and not Path(file[0]).is_file():
            print(f"There is no file {file[0]}. / Tidak ada file {file[0]}.")
        elif file:
            with open(file[0], encoding="utf-8-sig", newline="") as source:
                _open({f"{column_name(c)}{r}": text for r, line in enumerate(csv.reader(source), 1) for c, text in enumerate(line, 1) if text})
        else:
            _open(EXAMPLE)
        raise SystemExit
    _check_all("Topic 91", [
        (column_name, _test_column, (), ()),
        (cell_place, _test_place, (), ()),
        (read_cell, _test_read, (), ("eval", "exec")),
        (cells_in, _test_cells, (), ()),
        (split_formula, _test_split, (), ()),
        (move_formula, _test_move, (), ()),
        (use_function, _test_function, (), ()),
        (needs, _test_needs, (), ()),
        (calculate, _test_calculate, (), ("eval", "exec")),
        (recalculate, _test_recalculate, (), ("eval", "exec")),
    ])
