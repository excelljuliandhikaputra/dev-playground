"""
Checkpoint 19 - Pages, Programs, Sheets & Servers (UNSOLVED)
Checkpoint 19 - Halaman, Program, Lembar Kerja & Server (BELUM DIKERJAKAN)
=====================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 89-92 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_19_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 89-92. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_19_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_19_solved.py. / Simpan jawabanmu sebagai checkpoint_19_solved.py.
"""

import ast
import re


def never_read(code):
    """
    Task 1 / Soal 1
    EN: code is the text of a Python program with one function in it. Return a sorted list of the variables
        that get a value in the function, but that nobody ever reads. Loop variables count too, parameters
        don't, and names that begin with "_" are left out: with them, the programmer says "I know". total += 1
        gives total a new value, but doesn't count as reading.
    ID: code adalah teks sebuah program Python berisi satu function. Kembalikan list terurut berisi variabel
        yang diberi nilai di dalam function itu, tapi tidak pernah dibaca siapa pun. Variabel loop juga
        dihitung, parameter tidak, dan nama yang diawali "_" dilewati: dengan itu, programmer-nya berkata "aku
        tahu". total += 1 memberi total nilai baru, tapi tidak dihitung sebagai membaca.
    Example / Contoh: never_read("def f(x):\\n    y = x\\n    z = y\\n    return x\\n")   -> ["z"]
    """
    pass


def insert_row(formula, row):
    """
    Task 2 / Soal 2
    EN: Somebody puts a new empty row into a spreadsheet: the old row number `row` and everything below it
        move down by 1. Return what the formula looks like afterwards. It must still use the same data as
        before, and a $ doesn't change that. A range grows if the new row is inside it. Texts in quotes and
        names of functions like LOG10( stay as they are. The formula uses capital letters.
    ID: Seseorang menyisipkan baris kosong baru ke sebuah spreadsheet: baris lama nomor `row` dan semua yang
        di bawahnya bergeser 1 ke bawah. Kembalikan seperti apa rumusnya setelah itu. Rumus itu harus tetap
        memakai data yang sama seperti sebelumnya, dan tanda $ tidak mengubah hal itu. Sebuah range membesar
        kalau baris barunya ada di dalamnya. Teks dalam tanda kutip dan nama function seperti LOG10( tetap
        seperti semula. Rumusnya memakai huruf besar.
    Example / Contoh: insert_row("=A2+$B$5", 4)   -> "=A2+$B$6"
    """
    pass


def promise_broken(broken, percent, days):
    """
    Task 3 / Soal 3
    EN: broken says for every day how many minutes a service was broken on that day. The company promises: in
        any `days` days in a row, the service works at least `percent` percent of the time. Return the
        position of the first day on which this promise is broken, that is, at the end of which the last
        `days` days contain too many broken minutes. In the first days there are fewer days to look at, but
        the allowed minutes are already the ones for `days` days. Never broken: None. The list can have 200000
        days.
    ID: broken memberi tahu untuk setiap hari berapa menit sebuah layanan rusak pada hari itu. Perusahaannya
        berjanji: dalam `days` hari berturut-turut mana pun, layanan itu berfungsi paling sedikit `percent`
        persen dari waktu. Kembalikan posisi hari pertama saat janji ini dilanggar, yaitu hari yang di
        akhirnya, `days` hari terakhir berisi terlalu banyak menit rusak. Pada hari-hari pertama ada lebih
        sedikit hari yang bisa dilihat, tapi menit yang diizinkan sudah milik `days` hari. Tidak pernah
        dilanggar: None. List-nya bisa berisi 200000 hari.
    Example / Contoh: promise_broken([10, 0, 0, 10, 15], 99.5, 3)   -> 4   (allowed / diizinkan: 21.6)
    """
    pass


def read_table(html):
    """
    Task 4 / Soal 4
    EN: html contains one table: rows <tr>, and in them cells <td> or <th>. Return a list of rows, each a list
        with the texts of its cells. Remove all tags inside a cell, make every group of spaces and line breaks
        one space, and remove spaces at the beginning and end. A cell with colspan="3" is as wide as three
        cells: put its text into the list three times. Tags can be written in capital letters and have other
        attributes. Every cell and every row has its closing tag, and there are no comments and no "<" or ">"
        in texts and attributes.
    ID: html berisi satu tabel: baris <tr>, dan di dalamnya sel <td> atau <th>. Kembalikan list berisi baris,
        masing-masing list berisi teks sel-selnya. Hapus semua tag di dalam sel, jadikan setiap kelompok spasi
        dan baris baru satu spasi, dan hapus spasi di awal dan akhir. Sel dengan colspan="3" selebar tiga sel:
        masukkan teksnya ke list tiga kali. Tag bisa ditulis dengan huruf besar dan punya atribut lain. Setiap
        sel dan setiap baris punya tag penutup, dan tidak ada komentar maupun "<" atau ">" di dalam teks dan
        atribut.
    Example / Contoh: read_table("<table><tr><td>Tea</td><td><b>5</b> 000</td></tr></table>")   -> [["Tea", "5 000"]]
    """
    pass


def what_changes(needs, name):
    """
    Task 5 / Soal 5
    EN: needs tells for every cell of a spreadsheet which cells its formula reads: {"C1": ["A1", "B1"], "D1":
        ["C1"]}. Somebody changes the cell name. Return a sorted list of all cells whose value can change
        because of it, directly or through other cells. The cell itself is only in the list if it needs itself
        through others. A cell without a formula may be missing as a key. A chain can have 20000 cells.
    ID: needs memberi tahu untuk setiap sel sebuah spreadsheet, sel mana yang dibaca rumusnya: {"C1": ["A1",
        "B1"], "D1": ["C1"]}. Seseorang mengubah sel name. Kembalikan list terurut berisi semua sel yang
        nilainya bisa berubah karenanya, langsung atau lewat sel lain. Sel itu sendiri hanya ada di list kalau
        ia membutuhkan dirinya sendiri lewat yang lain. Sel tanpa rumus boleh tidak ada sebagai key. Sebuah
        rantai bisa berisi 20000 sel.
    Example / Contoh: what_changes({"C1": ["A1", "B1"], "D1": ["C1"], "E1": ["B1"]}, "A1")   -> ["C1", "D1"]
    """
    pass


def busiest(requests):
    """
    Task 6 / Soal 6
    EN: requests is a list of (start, length) in milliseconds, both whole numbers, length at least 1, in any
        order. A request is running from its start until just before start + length. Return (most, when): the
        largest number of requests that were running at the same time, and the first millisecond at which this
        was so. No requests: (0, None). The list can have 100000 requests, and a request can take hours.
    ID: requests adalah list berisi (mulai, lama) dalam milidetik, keduanya bilangan bulat, lama paling
        sedikit 1, dalam urutan apa pun. Sebuah permintaan berjalan dari mulainya sampai tepat sebelum mulai +
        lama. Kembalikan (terbanyak, kapan): jumlah terbesar permintaan yang berjalan pada saat yang sama, dan
        milidetik pertama saat itu terjadi. Tanpa permintaan: (0, None). List-nya bisa berisi 100000
        permintaan, dan satu permintaan bisa berlangsung berjam-jam.
    Example / Contoh: busiest([(0, 10), (5, 10), (10, 3)])   -> (2, 5)
    """
    pass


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


def _test_read(t):
    for code, expected in [('def f(x):\n    y = x\n    z = y\n    return x\n', ['z']), ('def f(rows):\n    total = 0\n    best, worst = None, None\n    for number, row in enumerate(rows):\n        total += 1\n        best = row\n    return best  # worst\n', ['number', 'total', 'worst']), ("def f(a, b=2):\n    for _ in range(3):\n        _x = a\n    text = 'text'\n    return [n for n in a if n]\n", ['text']), ('def f():\n    return 1\n', []), ("def f(path):\n    with open(path) as file:\n        lines = [line for line in file]\n    data = {}\n    data['x'] = 1\n    size = later = len(lines)\n    print(f'{size}')\n", ['later']), ('def f(x):\n    a = b = x\n    (c, d), e = (a, 1), 2\n    b = 3\n    return d\n', ['b', 'c', 'e'])]:
        t.case(f"never_read({code!r})", never_read, (code,), expected)


def _test_insert(t):
    for formula, row, expected in [('=A2+$B$5', 4, '=A2+$B$6'), ('=SUM(A1:A5)', 3, '=SUM(A1:A6)'), ('=SUM(A1:A5)', 1, '=SUM(A2:A6)'), ('=SUM(A1:A5)', 6, '=SUM(A1:A5)'), ('=SUM(A1:A5)', 5, '=SUM(A1:A6)'), ('=IF(C7>1,"C7",LOG10($A9))', 7, '=IF(C8>1,"C7",LOG10($A10))'), ('=B$9*AA10+Z99-B1', 10, '=B$9*AA11+Z100-B1'), ('=ROUND(A4/7,2)&"A5"', 2, '=ROUND(A5/7,2)&"A5"'), ('=C3+C3', 3, '=C4+C4'), ('=X10+X9', 9, '=X11+X10')]:
        t.case(f"insert_row({formula!r}, {row})", insert_row, (formula, row), expected)


def _test_promise(t):
    for broken, percent, days, expected in [([10, 0, 0, 10, 15], 99.5, 3, 4), ([10, 0, 0, 10, 10], 99.5, 3, None), ([], 99, 7, None), ([15], 99, 1, 0), ([14.4], 99, 1, None), ([5, 5, 5, 5], 99.9, 2, 0), ([0, 30, 0, 0, 30, 0, 14], 99, 3, 6), ([40, 3], 99, 3, None), ([44, 0], 99, 3, 0), ([0, 20, 0, 20, 0, 9, 3, 20, 3, 20, 0, 20, 3, 0, 3, 9, 3, 3, 0, 3], 99.5, 3, 3), ([3, 0, 20, 20, 0, 0, 0, 0, 20, 9, 9, 0, 0, 9, 0, 0, 20, 9, 9, 9], 99.5, 5, 3)]:
        t.case(f"promise_broken({broken}, {percent}, {days})", promise_broken, (broken, percent, days), expected)
    t.case("promise_broken(200000 days, 99, 20000)", promise_broken, ([14] * 199999 + [100000], 99, 20000), 199999)


def _test_table(t):
    for html, expected in [('<table><tr><td>Tea</td><td><b>5</b> 000</td></tr></table>', [['Tea', '5 000']]), ('<TABLE class="menu">\n<tr>\n  <TH colspan="2">Menu\n   today</TH>\n  <th>Price</th>\n</tr>\n<TR class="x"><td>1</td><td> <a href="/tea">Tea <i>hot</i></a> </td><td>5000</td></TR>\n<tr></tr></table>', [['Menu today', 'Menu today', 'Price'], ['1', 'Tea hot', '5000'], []]), ('<table><thead><tr><th>Day</th></tr></thead><tbody><tr><td class="a" colspan="3" id="b"></td><td>x<br>y</td></tr></tbody></table>', [['Day'], ['', '', '', 'xy']]), ('<table></table>', []), ('<p>1</p><table><tr><td>a</td>text<th>b</th></tr></table><p>2</p>', [['a', 'b']])]:
        t.case(f"read_table({html!r})", read_table, (html,), expected)


def _test_changes(t):
    for needs, name, expected in [({'C1': ['A1', 'B1'], 'D1': ['C1'], 'E1': ['B1']}, 'A1', ['C1', 'D1']), ({'C1': ['A1', 'B1'], 'D1': ['C1'], 'E1': ['B1']}, 'D1', []), ({'A1': ['B1'], 'B1': ['C1'], 'C1': ['A1'], 'D1': ['B1']}, 'A1', ['A1', 'B1', 'C1', 'D1']), ({'A10': ['A2'], 'A3': ['A10', 'A2'], 'B1': ['A3', 'A3'], 'Z1': []}, 'A2', ['A10', 'A3', 'B1']), ({}, 'A1', []), ({'A1': ['A1'], 'B2': ['A1']}, 'A1', ['A1', 'B2']), ({'D1': ['B1', 'C1'], 'B1': ['A1'], 'C1': ['A1'], 'E1': ['F1']}, 'A1', ['B1', 'C1', 'D1'])]:
        t.case(f"what_changes({needs}, {name!r})", what_changes, (needs, name), expected)
    chain = {f"A{row}": [f"A{row - 1}"] for row in range(20000, 1, -1)}
    got = t.call("what_changes(a chain of 20000 cells, 'A1')", what_changes, chain, "A1")
    t.ok("what_changes(a chain of 20000 cells, 'A1')", got == sorted(chain), "all cells except A1 should be in the sorted list")


def _test_busiest(t):
    for requests, expected in [([(0, 10), (5, 10), (10, 3)], (2, 5)), ([], (0, None)), ([(7, 1)], (1, 7)), ([(0, 5), (5, 5), (10, 5)], (1, 0)), ([(20, 5), (3, 4), (0, 100), (5, 1)], (3, 5)), ([(1, 3), (1, 3), (2, 1), (9, 1), (9, 1), (9, 1)], (3, 2)), ([(42, 10), (36, 17), (53, 6), (50, 21), (26, 8), (49, 18), (36, 24), (6, 7), (24, 7), (8, 5), (40, 16), (6, 18)], (6, 50)), ([(45, 15), (0, 15), (57, 16), (38, 4), (33, 16), (52, 17), (31, 12), (27, 18), (55, 6), (56, 1), (15, 3), (1, 15)], (4, 38))]:
        t.case(f"busiest({requests})", busiest, (requests,), expected)
    many = [(place * 40, 4000000) for place in range(100000)]
    t.case("busiest(100000 long requests)", busiest, (many,), (100000, 3999960))


if __name__ == "__main__":
    _check_all("Checkpoint 19", [
        (never_read, _test_read, (), ("exec", "eval")),
        (insert_row, _test_insert, (), ()),
        (promise_broken, _test_promise, (), ()),
        (read_table, _test_table, (), ()),
        (what_changes, _test_changes, (), ()),
        (busiest, _test_busiest, (), ()),
    ])
