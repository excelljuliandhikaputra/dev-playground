"""
Topic 93 - Your Own QR Code Exercises (UNSOLVED)
Topik 93 - Latihan QR Code Buatanmu Sendiri (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python qr_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python qr_exercises_solved.py --make "https://example.com"
       Writes qr.svg. Open it in your browser and scan it with your phone. It needs all ten exercises.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python qr_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python qr_exercises_solved.py --make "https://example.com"
       Menulis qr.svg. Buka di browser dan pindai dengan ponselmu. Ini butuh kesepuluh soal.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Exercises 4 and 5 use your Exercise 3. / Soal 4 dan 5 memakai Soal 3 buatanmu.
    - A grid is a list of rows. 1 is black, 0 is white, None is still free.
      Grid adalah list berisi baris. 1 hitam, 0 putih, None masih kosong.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as qr_exercises_solved.py. / Simpan jawabanmu sebagai qr_exercises_solved.py.
"""

from pathlib import Path

ROOM = {1: 17, 2: 32, 3: 53, 4: 78, 5: 106}        # version: how many bytes of text / versi: berapa byte teks
DATA = {1: 19, 2: 34, 3: 55, 4: 80, 5: 108}        # version: how many data numbers / versi: berapa angka data
CHECK = {1: 7, 2: 10, 3: 15, 4: 20, 5: 26}         # version: how many check numbers / versi: berapa angka pemeriksa


# ---------------------------------------------------------------------------
# LEVEL 1
# ---------------------------------------------------------------------------

def pick_version(text):
    """
    Exercise 1 / Soal 1: Which size?
    EN: QR codes come in sizes called versions. ROOM tells how many bytes fit into versions 1 to 5. Return the
        smallest version into which the text fits as UTF-8, or None if it is too long for all of them.
        Careful: bytes, not letters.
    ID: QR code punya beberapa ukuran yang disebut versi. ROOM memberi tahu berapa byte yang muat di versi 1
        sampai 5. Kembalikan versi terkecil yang memuat teks itu sebagai UTF-8, atau None kalau terlalu
        panjang untuk semuanya. Hati-hati: byte, bukan huruf.
    Example / Contoh: pick_version("https://unair.ac.id")   -> 2   (19 bytes)
    """
    pass


def to_numbers(text, total):
    """
    Exercise 2 / Soal 2: From text to numbers.
    EN: Build one long text of bits: "0100" (it means: bytes follow), then the number of bytes with 8 bits,
        then every byte of the text (UTF-8) with 8 bits, then "0000" (the end). Cut it into groups of 8 bits
        and make each a number. If there are fewer than `total` numbers, fill up with 236, 17, 236, 17, ...
        Return the list. The text always fits.
    ID: Bangun satu teks bit yang panjang: "0100" (artinya: setelah ini byte), lalu jumlah byte dengan 8 bit,
        lalu setiap byte teks itu (UTF-8) dengan 8 bit, lalu "0000" (akhir). Potong menjadi kelompok 8 bit dan
        jadikan masing-masing sebuah angka. Kalau angkanya kurang dari `total`, isi dengan 236, 17, 236, 17,
        ... Kembalikan list-nya. Teksnya selalu muat.
    Example / Contoh: to_numbers("Hi", 7)   -> [64, 36, 134, 144, 236, 17, 236]
    """
    pass


def times(a, b):
    """
    Exercise 3 / Soal 3: Strange multiplication.
    EN: The check numbers of a QR code use their own arithmetic, in which every result fits into one byte.
        Plus is ^. Times works like this: start with the result 0 and look at the bits of b, beginning with
        the last one. If the bit is 1: result ^= a. After every bit, double a, and if a is now larger than
        255: a ^= 285. a and b are numbers from 0 to 255.
    ID: Angka pemeriksa di QR code memakai aritmetikanya sendiri, yang setiap hasilnya muat di satu byte.
        Tambah adalah ^. Kali bekerja seperti ini: mulai dengan hasil 0 dan lihat bit-bit b, mulai dari yang
        terakhir. Kalau bitnya 1: hasil ^= a. Setelah setiap bit, gandakan a, dan kalau sekarang a lebih besar
        dari 255: a ^= 285. a dan b adalah angka dari 0 sampai 255.
    Example / Contoh: times(3, 5)   -> 15,   times(128, 2)   -> 29
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2
# ---------------------------------------------------------------------------

def divisor(count):
    """
    Exercise 4 / Soal 4: The number everyone agreed on.
    EN: Multiply `count` brackets in the arithmetic of Exercise 3: (x + 1)(x + 2)(x + 4)(x + 8)... The number
        in each bracket is times(the one before, 2). Return the factors of the result, beginning with the
        highest power: (x + 1)(x + 2) = x*x + 3*x + 2, so divisor(2) is [1, 3, 2]. Start with [1]. To multiply
        a list by (x + r): put a 0 at its end, then every old number, times r, is added (^=) one place further
        right.
    ID: Kalikan `count` kurung dengan aritmetika Soal 3: (x + 1)(x + 2)(x + 4)(x + 8)... Angka di setiap
        kurung adalah times(angka sebelumnya, 2). Kembalikan faktor-faktor hasilnya, mulai dari pangkat
        tertinggi: (x + 1)(x + 2) = x*x + 3*x + 2, jadi divisor(2) adalah [1, 3, 2]. Mulai dengan [1]. Untuk
        mengalikan sebuah list dengan (x + r): taruh 0 di ujungnya, lalu setiap angka lama, dikali r,
        ditambahkan (^=) satu tempat lebih ke kanan.
    Example / Contoh: divisor(3)   -> [1, 7, 14, 8]
    """
    pass


def check_numbers(data, factors):
    """
    Exercise 5 / Soal 5: The part that repairs scratches.
    EN: Divide like at school and return only the rest. factors is a list like in Exercise 4; its first number
        is always 1. Copy data and put len(factors) - 1 zeros at its end. Then for every place of the old
        data, from left to right: take the number that is standing there now, and add (^=) to this place and
        the ones after it: that number times each of the factors. What is left in the last len(factors) - 1
        places is the answer.
    ID: Bagi seperti di sekolah dan kembalikan hanya sisanya. factors adalah list seperti di Soal 4; angka
        pertamanya selalu 1. Salin data dan taruh len(factors) - 1 nol di ujungnya. Lalu untuk setiap tempat
        dari data lama, dari kiri ke kanan: ambil angka yang sekarang ada di sana, dan tambahkan (^=) ke
        tempat itu dan tempat-tempat sesudahnya: angka itu dikali setiap faktor. Yang tersisa di len(factors)
        - 1 tempat terakhir adalah jawabannya.
    Example / Contoh: check_numbers([5, 1], [1, 3, 2])   -> [18, 22]
    """
    pass


def draw_target(grid, row, column, rings):
    """
    Exercise 6 / Soal 6: The three eyes.
    EN: Return a new grid with a square target whose middle is at (row, column). rings tells the colour of
        every ring: rings[0] is the middle, rings[1] are the 8 cells around it, rings[2] the 16 cells around
        those, and so on. Parts outside of the grid are left out. All other cells stay as they are. The eyes
        of a QR code are [1, 1, 0, 1, 0], the small target is [1, 0, 1].
    ID: Kembalikan grid baru dengan sasaran persegi yang tengahnya di (row, column). rings memberi tahu warna
        setiap cincin: rings[0] adalah tengahnya, rings[1] adalah 8 sel di sekelilingnya, rings[2] adalah 16
        sel di sekeliling itu, dan seterusnya. Bagian di luar grid dilewati. Semua sel lain tetap seperti
        semula. Mata QR code adalah [1, 1, 0, 1, 0], sasaran kecilnya [1, 0, 1].
    Example / Contoh: draw_target([[None, None, None], [None, None, None], [None, None, None]], 0, 0, [1, 0])
        -> [[1, 0, None], [0, 0, None], [None, None, None]]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3
# ---------------------------------------------------------------------------

def zigzag(grid):
    """
    Exercise 7 / Soal 7: Where does the first bit go?
    EN: Return the free cells (None) as a list of (row, column), in the order in which the bits are written.
        Take two columns at a time, beginning with the last two. In the first pair go from the bottom to the
        top, in the next one from the top to the bottom, and so on. In every row, the right cell comes before
        the left one. Column 6 isn't used at all: after the pair (8, 7) comes the pair (5, 4). The size of the
        grid is odd and at least 9.
    ID: Kembalikan sel-sel yang kosong (None) sebagai list berisi (row, column), dalam urutan penulisan bit.
        Ambil dua kolom sekaligus, mulai dari dua kolom terakhir. Di pasangan pertama jalan dari bawah ke
        atas, di pasangan berikutnya dari atas ke bawah, dan seterusnya. Di setiap baris, sel kanan lebih dulu
        daripada sel kiri. Kolom 6 tidak dipakai sama sekali: setelah pasangan (8, 7) datang pasangan (5, 4).
        Ukuran grid ganjil dan paling sedikit 9.
    Example / Contoh: zigzag(a free grid of 21 rows)[:4]   -> [(20, 20), (20, 19), (19, 20), (19, 19)]
    """
    pass


def apply_mask(grid, cells, number):
    """
    Exercise 8 / Soal 8: Shake it up.
    EN: Large areas of one colour confuse a camera, so some cells are turned around: black becomes white,
        white becomes black. Return a new grid. Only the cells in the list `cells` can be turned around, and
        which of them, tells the number: 0: row + column is even. 1: row is even. 2: column can be divided by
        3. 3: row + column can be divided by 3.
    ID: Area besar dengan satu warna membingungkan kamera, jadi beberapa sel dibalik: hitam menjadi putih,
        putih menjadi hitam. Kembalikan grid baru. Hanya sel-sel di list `cells` yang bisa dibalik, dan yang
        mana, ditentukan oleh number: 0: row + column genap. 1: row genap. 2: column habis dibagi 3. 3: row +
        column habis dibagi 3.
    Example / Contoh: apply_mask([[1, 1], [0, 0]], [(0, 0), (1, 0), (1, 1)], 0)   -> [[0, 1], [0, 1]]
    """
    pass


def ugliness(grid):
    """
    Exercise 9 / Soal 9 (Challenge): Which one is easiest to read?
    EN: Give a grid of 0 and 1 minus points; the mask with the fewest wins. In every row and in every column:
        each group of 5 or more equal cells next to each other costs its length - 2. And every square of 2 x 2
        equal cells costs 3; squares may overlap. Return the sum.
    ID: Beri sebuah grid berisi 0 dan 1 poin minus; mask dengan poin paling sedikit menang. Di setiap baris
        dan setiap kolom: setiap kelompok berisi 5 atau lebih sel sama yang berdampingan berharga panjangnya -
        2. Dan setiap persegi 2 x 2 berisi sel yang sama berharga 3; persegi boleh bertumpuk. Kembalikan
        jumlahnya.
    Example / Contoh: ugliness([[1, 1, 0], [1, 1, 0], [0, 1, 0]])   -> 3
    """
    pass


def format_bits(five):
    """
    Exercise 10 / Soal 10 (Challenge): Fifteen bits that say how to read the rest.
    EN: five is a text of 5 bits: how much can be repaired ("01" = a little), then the number of the mask.
        Protect it with 10 more bits: put ten "0" at the end. Then look at the first five places from left to
        right: if there is a 1 now, ^ the 11 bits that begin there with 10100110111. The last ten bits are the
        rest. Return five + rest, all 15 bits ^ 101010000010010, as a text of 15 bits.
    ID: five adalah teks berisi 5 bit: seberapa banyak yang bisa diperbaiki ("01" = sedikit), lalu nomor
        mask-nya. Lindungi dengan 10 bit tambahan: taruh sepuluh "0" di ujungnya. Lalu lihat lima tempat
        pertama dari kiri ke kanan: kalau sekarang ada 1 di sana, ^ kan 11 bit yang mulai di sana dengan
        10100110111. Sepuluh bit terakhir adalah sisanya. Kembalikan five + sisanya, semua 15 bit ^
        101010000010010, sebagai teks berisi 15 bit.
    Example / Contoh: format_bits("01000")   -> "111011111000100"
    """
    pass


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah di bawah garis ini
# ---------------------------------------------------------------------------

def _build(text):
    """Puts your ten exercises together. / Menyatukan kesepuluh soalmu."""
    version = pick_version(text)
    if version is None and pick_version("a") == 1:
        raise SystemExit("Too long: at most 106 bytes. / Terlalu panjang: paling banyak 106 byte.")
    numbers = to_numbers(text, DATA[version])
    numbers = numbers + check_numbers(numbers, divisor(CHECK[version]))
    size = 17 + 4 * version
    grid = [[None] * size for _ in range(size)]
    for row, column in ((3, 3), (3, size - 4), (size - 4, 3)):
        grid = draw_target(grid, row, column, [1, 1, 0, 1, 0])
    if version > 1:
        grid = draw_target(grid, size - 7, size - 7, [1, 0, 1])
    for place in range(8, size - 8):                              # the dotted lines / garis putus-putus
        grid[6][place] = grid[place][6] = (place + 1) % 2
    first = [(8, 0), (8, 1), (8, 2), (8, 3), (8, 4), (8, 5), (8, 7), (8, 8), (7, 8), (5, 8), (4, 8), (3, 8), (2, 8), (1, 8), (0, 8)]
    second = [(size - 1 - n, 8) for n in range(7)] + [(8, size - 8 + n) for n in range(8)]
    for row, column in first + second + [(size - 8, 8)]:
        grid[row][column] = 1
    cells = zigzag(grid)
    bits = "".join(f"{number:08b}" for number in numbers).ljust(len(cells), "0")
    for (row, column), bit in zip(cells, bits):
        grid[row][column] = int(bit)
    results = []
    for number in range(4):
        result = apply_mask(grid, cells, number)
        for places in (first, second):
            for (row, column), bit in zip(places, format_bits(f"01{number:03b}")):
                result[row][column] = int(bit)
        results.append(result)
    return min(results, key=ugliness)


def _make(text, name="qr.svg"):
    try:
        ready = pick_version("a") == 1
        grid = _build(text)
    except (TypeError, ValueError, IndexError, KeyError):
        ready = False
    if not ready:
        raise SystemExit("Finish all ten exercises first. / Selesaikan dulu kesepuluh soalnya.")
    size = len(grid) + 8
    path = Path(name)
    if path.suffix != ".svg" or path.exists() and "<!-- my QR code -->" not in path.read_text(encoding="utf-8", errors="replace"):
        raise SystemExit(f"{name}: choose a new name that ends in .svg / pilih nama baru yang berakhiran .svg")
    dots = "".join(f"M{c + 4} {r + 4}h1v1h-1z" for r, line in enumerate(grid) for c, cell in enumerate(line) if cell)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size * 10}" height="{size * 10}" shape-rendering="crispEdges">'
                    f'<!-- my QR code --><rect width="{size}" height="{size}" fill="white"/><path d="{dots}"/></svg>\n', encoding="utf-8")
    print(f"{path.resolve()}: {len(grid)} x {len(grid)} cells / sel")
    print("Open it in your browser and scan it. / Buka di browser lalu pindai.")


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


def _free(size, taken=()):
    return [[0 if (row, column) in taken else None for column in range(size)] for row in range(size)]


def _test_version(t):
    for text, expected in [('https://unair.ac.id', 2), ('', 1), ('aaaaaaaaaaaaaaaaa', 1), ('aaaaaaaaaaaaaaaaaa', 2), ('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 2), ('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 3), ('ccccccccccccccccccccccccccccccccccccccccccccccccccccc', 3), ('cccccccccccccccccccccccccccccccccccccccccccccccccccccc', 4), ('dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd', 4), ('ddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd', 5), ('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee', 5), ('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee', None), ('ééééééééé', 2), ('🎉🎉🎉🎉🎉🎉🎉🎉!', 3), ('selamat datang di kantin', 2)]:
        t.case(f"pick_version({text!r})", pick_version, (text,), expected)


def _test_numbers(t):
    for text, total, expected in [('Hi', 7, [64, 36, 134, 144, 236, 17, 236]), ('Hi there', 19, [64, 132, 134, 146, 7, 70, 134, 87, 38, 80, 236, 17, 236, 17, 236, 17, 236, 17, 236]), ('https://unair.ac.id', 34, [65, 54, 135, 71, 71, 7, 51, 162, 242, 247, 86, 230, 22, 151, 34, 230, 22, 50, 230, 150, 64, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236]), ('kopi susu, 8000 rupiah', 34, [65, 102, 182, 247, 6, 146, 7, 55, 87, 55, 82, 194, 3, 131, 3, 3, 2, 7, 39, 87, 6, 150, 22, 128, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17]), ('a', 19, [64, 22, 16, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17]), ('selamat pagi 🎉 dunia', 34, [65, 119, 54, 86, 198, 22, 214, 23, 66, 7, 6, 22, 118, 146, 15, 9, 248, 232, 146, 6, 71, 86, 230, 150, 16, 236, 17, 236, 17, 236, 17, 236, 17, 236]), ('xxxxxxxxxxxxxxxxx', 19, [65, 23, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 128]), ('yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy', 34, [66, 7, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 151, 144]), ('https://example.com/menu?table=12&lang=id', 55, [66, 150, 135, 71, 71, 7, 51, 162, 242, 246, 87, 134, 22, 215, 6, 198, 82, 230, 54, 246, 210, 246, 214, 86, 231, 83, 247, 70, 22, 38, 198, 83, 211, 19, 34, 102, 198, 22, 230, 115, 214, 150, 64, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17]), ('pesan nomor 0', 19, [64, 215, 6, 87, 54, 22, 226, 6, 230, 246, 214, 247, 34, 3, 0, 236, 17, 236, 17]), ('pesan nomor 1', 19, [64, 215, 6, 87, 54, 22, 226, 6, 230, 246, 214, 247, 34, 3, 16, 236, 17, 236, 17]), ('pesan nomor 2', 19, [64, 215, 6, 87, 54, 22, 226, 6, 230, 246, 214, 247, 34, 3, 32, 236, 17, 236, 17]), ('pesan nomor 3', 19, [64, 215, 6, 87, 54, 22, 226, 6, 230, 246, 214, 247, 34, 3, 48, 236, 17, 236, 17]), ('pesan nomor 4', 19, [64, 215, 6, 87, 54, 22, 226, 6, 230, 246, 214, 247, 34, 3, 64, 236, 17, 236, 17])]:
        t.case(f"to_numbers({text!r}, {total})", to_numbers, (text, total), expected)


def _test_times(t):
    for a, b, expected in [(3, 5, 15), (128, 2, 29), (0, 77, 0), (77, 0, 0), (1, 200, 200), (200, 1, 200), (255, 255, 226), (16, 16, 29), (2, 127, 254), (129, 3, 158), (253, 180, 17), (58, 47, 120), (181, 75, 69), (88, 200, 98), (62, 82, 128), (16, 60, 231)]:
        t.case(f"times({a}, {b})", times, (a, b), expected)


def _test_divisor(t):
    for count, expected in [(3, [1, 7, 14, 8]), (1, [1, 1]), (2, [1, 3, 2]), (7, [1, 127, 122, 154, 164, 11, 68, 117]), (10, [1, 216, 194, 159, 111, 199, 94, 95, 113, 157, 193]), (15, [1, 29, 196, 111, 163, 112, 74, 10, 105, 105, 139, 132, 151, 32, 134, 26])]:
        t.case(f"divisor({count})", divisor, (count,), expected)


def _test_check(t):
    for data, factors, expected in [([5, 1], [1, 3, 2], [24, 28]), ([9], [1, 1], [9]), ([0, 0, 7], [1, 3, 2], [9, 14]), ([1, 2, 3, 4, 5, 6], [1, 3, 2], [13, 10]), ([64, 132, 134, 146, 7, 70, 134, 87, 38, 80, 236, 17, 236, 17, 236, 17, 236, 17, 236], [1, 127, 122, 154, 164, 11, 68, 117], [151, 184, 214, 139, 221, 22, 99]), ([65, 54, 135, 71, 71, 7, 51, 162, 242, 247, 86, 230, 22, 151, 34, 230, 22, 50, 230, 150, 64, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236], [1, 216, 194, 159, 111, 199, 94, 95, 113, 157, 193], [206, 111, 246, 57, 1, 66, 250, 74, 95, 172]), ([65, 102, 182, 247, 6, 146, 7, 55, 87, 55, 82, 194, 3, 131, 3, 3, 2, 7, 39, 87, 6, 150, 22, 128, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17], [1, 216, 194, 159, 111, 199, 94, 95, 113, 157, 193], [77, 145, 43, 77, 237, 175, 72, 113, 197, 56]), ([64, 22, 16, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17, 236, 17], [1, 127, 122, 154, 164, 11, 68, 117], [218, 40, 243, 212, 66, 71, 150]), ([65, 119, 54, 86, 198, 22, 214, 23, 66, 7, 6, 22, 118, 146, 15, 9, 248, 232, 146, 6, 71, 86, 230, 150, 16, 236, 17, 236, 17, 236, 17, 236, 17, 236], [1, 216, 194, 159, 111, 199, 94, 95, 113, 157, 193], [45, 125, 192, 93, 56, 130, 95, 239, 184, 150])]:
        t.case(f"check_numbers({data}, {factors})", check_numbers, (data, factors), expected)


def _test_target(t):
    for size, row, column, rings, expected in [(3, 0, 0, [1, 0], [[1, 0, None], [0, 0, None], [None, None, None]]), (9, 3, 3, [1, 1, 0, 1, 0], [[1, 1, 1, 1, 1, 1, 1, 0, None], [1, 0, 0, 0, 0, 0, 1, 0, None], [1, 0, 1, 1, 1, 0, 1, 0, None], [1, 0, 1, 1, 1, 0, 1, 0, None], [1, 0, 1, 1, 1, 0, 1, 0, None], [1, 0, 0, 0, 0, 0, 1, 0, None], [1, 1, 1, 1, 1, 1, 1, 0, None], [0, 0, 0, 0, 0, 0, 0, 0, None], [None, None, None, None, None, None, None, None, None]]), (9, 3, 5, [1, 1, 0, 1, 0], [[None, 0, 1, 1, 1, 1, 1, 1, 1], [None, 0, 1, 0, 0, 0, 0, 0, 1], [None, 0, 1, 0, 1, 1, 1, 0, 1], [None, 0, 1, 0, 1, 1, 1, 0, 1], [None, 0, 1, 0, 1, 1, 1, 0, 1], [None, 0, 1, 0, 0, 0, 0, 0, 1], [None, 0, 1, 1, 1, 1, 1, 1, 1], [None, 0, 0, 0, 0, 0, 0, 0, 0], [None, None, None, None, None, None, None, None, None]]), (9, 5, 3, [1, 1, 0, 1, 0], [[None, None, None, None, None, None, None, None, None], [0, 0, 0, 0, 0, 0, 0, 0, None], [1, 1, 1, 1, 1, 1, 1, 0, None], [1, 0, 0, 0, 0, 0, 1, 0, None], [1, 0, 1, 1, 1, 0, 1, 0, None], [1, 0, 1, 1, 1, 0, 1, 0, None], [1, 0, 1, 1, 1, 0, 1, 0, None], [1, 0, 0, 0, 0, 0, 1, 0, None], [1, 1, 1, 1, 1, 1, 1, 0, None]]), (7, 3, 2, [1, 0, 1], [[None, None, None, None, None, None, None], [1, 1, 1, 1, 1, None, None], [1, 0, 0, 0, 1, None, None], [1, 0, 1, 0, 1, None, None], [1, 0, 0, 0, 1, None, None], [1, 1, 1, 1, 1, None, None], [None, None, None, None, None, None, None]]), (4, 3, 3, [0, 1], [[None, None, None, None], [None, None, None, None], [None, None, 1, 1], [None, None, 1, 0]])]:
        t.case(f"draw_target(a free grid of {size} rows, {row}, {column}, {rings})", draw_target, (_free(size), row, column, rings), expected)
    t.case("draw_target([[0, 1, 0], [1, 0, None], [1, 1, 1]], 2, 2, [0])", draw_target, ([[0, 1, 0], [1, 0, None], [1, 1, 1]], 2, 2, [0]), [[0, 1, 0], [1, 0, None], [1, 1, 0]])


def _test_zigzag(t):
    for size, taken, expected in [(9, [], [(8, 8), (8, 7), (7, 8), (7, 7), (6, 8), (6, 7), (5, 8), (5, 7), (4, 8), (4, 7), (3, 8), (3, 7), (2, 8), (2, 7), (1, 8), (1, 7), (0, 8), (0, 7), (0, 5), (0, 4), (1, 5), (1, 4), (2, 5), (2, 4), (3, 5), (3, 4), (4, 5), (4, 4), (5, 5), (5, 4), (6, 5), (6, 4), (7, 5), (7, 4), (8, 5), (8, 4), (8, 3), (8, 2), (7, 3), (7, 2), (6, 3), (6, 2), (5, 3), (5, 2), (4, 3), (4, 2), (3, 3), (3, 2), (2, 3), (2, 2), (1, 3), (1, 2), (0, 3), (0, 2), (0, 1), (0, 0), (1, 1), (1, 0), (2, 1), (2, 0), (3, 1), (3, 0), (4, 1), (4, 0), (5, 1), (5, 0), (6, 1), (6, 0), (7, 1), (7, 0), (8, 1), (8, 0)]), (9, [(8, 8), (7, 7), (0, 5), (4, 0), (2, 6)], [(8, 7), (7, 8), (6, 8), (6, 7), (5, 8), (5, 7), (4, 8), (4, 7), (3, 8), (3, 7), (2, 8), (2, 7), (1, 8), (1, 7), (0, 8), (0, 7), (0, 4), (1, 5), (1, 4), (2, 5), (2, 4), (3, 5), (3, 4), (4, 5), (4, 4), (5, 5), (5, 4), (6, 5), (6, 4), (7, 5), (7, 4), (8, 5), (8, 4), (8, 3), (8, 2), (7, 3), (7, 2), (6, 3), (6, 2), (5, 3), (5, 2), (4, 3), (4, 2), (3, 3), (3, 2), (2, 3), (2, 2), (1, 3), (1, 2), (0, 3), (0, 2), (0, 1), (0, 0), (1, 1), (1, 0), (2, 1), (2, 0), (3, 1), (3, 0), (4, 1), (5, 1), (5, 0), (6, 1), (6, 0), (7, 1), (7, 0), (8, 1), (8, 0)]), (11, [(10, 9), (0, 1), (5, 5), (5, 4)], [(10, 10), (9, 10), (9, 9), (8, 10), (8, 9), (7, 10), (7, 9), (6, 10), (6, 9), (5, 10), (5, 9), (4, 10), (4, 9), (3, 10), (3, 9), (2, 10), (2, 9), (1, 10), (1, 9), (0, 10), (0, 9), (0, 8), (0, 7), (1, 8), (1, 7), (2, 8), (2, 7), (3, 8), (3, 7), (4, 8), (4, 7), (5, 8), (5, 7), (6, 8), (6, 7), (7, 8), (7, 7), (8, 8), (8, 7), (9, 8), (9, 7), (10, 8), (10, 7), (10, 5), (10, 4), (9, 5), (9, 4), (8, 5), (8, 4), (7, 5), (7, 4), (6, 5), (6, 4), (4, 5), (4, 4), (3, 5), (3, 4), (2, 5), (2, 4), (1, 5), (1, 4), (0, 5), (0, 4), (0, 3), (0, 2), (1, 3), (1, 2), (2, 3), (2, 2), (3, 3), (3, 2), (4, 3), (4, 2), (5, 3), (5, 2), (6, 3), (6, 2), (7, 3), (7, 2), (8, 3), (8, 2), (9, 3), (9, 2), (10, 3), (10, 2), (10, 1), (10, 0), (9, 1), (9, 0), (8, 1), (8, 0), (7, 1), (7, 0), (6, 1), (6, 0), (5, 1), (5, 0), (4, 1), (4, 0), (3, 1), (3, 0), (2, 1), (2, 0), (1, 1), (1, 0), (0, 0)]), (13, [(0, 2), (0, 3), (0, 4), (0, 6), (0, 7), (0, 9), (0, 10), (0, 11), (0, 12), (1, 1), (1, 2), (1, 3), (1, 4), (1, 7), (1, 10), (1, 12), (2, 0), (2, 1), (2, 4), (2, 5), (2, 6), (2, 8), (2, 9), (2, 10), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 10), (3, 11), (4, 2), (4, 7), (4, 8), (4, 9), (4, 10), (5, 0), (5, 1), (5, 2), (5, 3), (5, 5), (5, 7), (5, 8), (5, 9), (5, 10), (5, 12), (6, 1), (6, 3), (6, 4), (6, 5), (6, 6), (6, 7), (6, 10), (6, 11), (6, 12), (7, 0), (7, 2), (7, 4), (7, 5), (7, 8), (7, 9), (8, 1), (8, 2), (8, 3), (8, 6), (8, 7), (8, 8), (8, 9), (8, 11), (9, 0), (9, 1), (9, 5), (9, 6), (9, 7), (9, 8), (9, 10), (9, 11), (9, 12), (10, 0), (10, 1), (10, 2), (10, 3), (10, 4), (10, 6), (10, 7), (10, 8), (10, 11), (10, 12), (11, 4), (11, 6), (11, 9), (12, 0), (12, 3), (12, 4), (12, 5), (12, 10)], [(12, 12), (12, 11), (11, 12), (11, 11), (8, 12), (7, 12), (7, 11), (5, 11), (4, 12), (4, 11), (3, 12), (2, 12), (2, 11), (1, 11), (1, 9), (3, 9), (6, 9), (7, 10), (8, 10), (9, 9), (10, 10), (10, 9), (11, 10), (12, 9), (12, 8), (12, 7), (11, 8), (11, 7), (7, 7), (6, 8), (3, 8), (2, 7), (1, 8), (0, 8), (0, 5), (1, 5), (4, 5), (4, 4), (5, 4), (8, 5), (8, 4), (9, 4), (10, 5), (11, 5), (12, 2), (11, 3), (11, 2), (9, 3), (9, 2), (7, 3), (6, 2), (4, 3), (2, 3), (2, 2), (0, 1), (0, 0), (1, 0), (3, 0), (4, 1), (4, 0), (6, 0), (7, 1), (8, 0), (11, 1), (11, 0), (12, 1)])]:
        t.case(f"zigzag(a free grid of {size} rows, but these cells are 0: {taken})", zigzag, (_free(size, taken),), expected)
    got = t.call("zigzag(a free grid of 21 rows)", zigzag, _free(21))
    t.ok("zigzag(a free grid of 21 rows)", isinstance(got, list) and got[:4] == [(20, 20), (20, 19), (19, 20), (19, 19)] and got[40:44] == [(0, 20), (0, 19), (0, 18), (0, 17)] and len(got) == 420, "it should have 420 cells, begin with (20, 20), (20, 19), and turn around at the top")


def _test_mask(t):
    for grid, cells, number, expected in [([[1, 1], [0, 0]], [(0, 0), (1, 0), (1, 1)], 0, [[0, 1], [0, 1]]), ([[0, 0, 0, 0, 0], [0, 0, 1, 0, 1], [0, 0, 0, 0, 1], [0, 1, 1, 1, 1], [0, 0, 0, 0, 1]], [(0, 1), (0, 3), (0, 4), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 3), (2, 4), (3, 0), (3, 2), (3, 3), (3, 4), (4, 0), (4, 3), (4, 4)], 0, [[0, 0, 0, 0, 1], [0, 1, 1, 1, 1], [1, 0, 0, 0, 0], [0, 1, 1, 0, 1], [1, 0, 0, 0, 0]]), ([[0, 1, 0, 1, 0], [0, 1, 0, 0, 1], [1, 0, 1, 1, 1], [0, 0, 0, 1, 1], [1, 0, 1, 0, 1]], [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 3), (1, 4), (2, 0), (2, 3), (2, 4), (3, 0), (3, 2), (3, 3), (3, 4), (4, 0), (4, 4)], 1, [[0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1], [0, 0, 1, 0, 0]]), ([[0, 0, 0, 1, 0], [0, 1, 1, 0, 0], [1, 0, 1, 0, 1], [0, 1, 0, 1, 0], [1, 0, 0, 1, 0]], [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 0), (1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 4), (3, 3), (3, 4), (4, 0), (4, 1), (4, 2), (4, 4)], 2, [[1, 0, 0, 0, 0], [1, 1, 1, 1, 0], [1, 0, 1, 0, 1], [0, 1, 0, 0, 0], [0, 0, 0, 1, 0]]), ([[0, 1, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 1, 1], [0, 1, 0, 0, 1], [1, 1, 0, 1, 0]], [(0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4), (4, 0), (4, 1), (4, 2), (4, 3), (4, 4)], 3, [[1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 1, 1, 0], [0, 1, 0, 1, 1], [1, 1, 1, 1, 0]])]:
        t.case(f"apply_mask({grid}, {cells}, {number})", apply_mask, (grid, cells, number), expected)


def _test_ugliness(t):
    for grid, expected in [([[1, 1, 0], [1, 1, 0], [0, 1, 0]], 3), ([[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]], 78), ([[0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 0]], 0), ([[1, 1, 1, 1, 0, 1], [0, 0, 0, 0, 0, 1], [1, 0, 1, 0, 0, 1], [0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 0, 1], [0, 1, 1, 0, 1, 1]], 13), ([[0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0]], 35), ([[0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0]], 35), ([[0, 1, 1, 0, 0, 0, 0, 1], [1, 1, 1, 1, 1, 1, 1, 0], [0, 0, 0, 0, 1, 1, 1, 0], [1, 0, 1, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 1, 1], [0, 0, 0, 1, 0, 0, 1, 0], [1, 1, 0, 1, 1, 0, 0, 1], [1, 1, 1, 0, 1, 1, 1, 1]], 29), ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 27), ([[0, 1, 1, 1, 1, 1, 0, 0], [0, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 1, 1, 0, 0]], 196)]:
        t.case(f"ugliness({grid})", ugliness, (grid,), expected)


def _test_format(t):
    for five, expected in [('01000', '111011111000100'), ('00000', '101010000010010'), ('00011', '101101101001011'), ('01001', '111001011110011'), ('01010', '111110110101010'), ('01100', '110011000101111'), ('01110', '110110001000001'), ('01111', '110100101110110'), ('10000', '001011010001001'), ('10001', '001001110111110'), ('10010', '001110011100111'), ('10110', '000110100001100'), ('11000', '011010101011111'), ('11101', '010000110000011'), ('11111', '010101111101101')]:
        t.case(f"format_bits({five!r})", format_bits, (five,), expected)


if __name__ == "__main__":
    import sys

    if "--make" in sys.argv:
        _make(*sys.argv[sys.argv.index("--make") + 1:][:2])
        raise SystemExit
    _check_all("Topic 93", [
        (pick_version, _test_version, (), ()),
        (to_numbers, _test_numbers, (), ()),
        (times, _test_times, (), ()),
        (divisor, _test_divisor, (), ()),
        (check_numbers, _test_check, (), ()),
        (draw_target, _test_target, (), ()),
        (zigzag, _test_zigzag, (), ()),
        (apply_mask, _test_mask, (), ()),
        (ugliness, _test_ugliness, (), ()),
        (format_bits, _test_format, (), ()),
    ])
