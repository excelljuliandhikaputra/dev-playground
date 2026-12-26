"""
Topic 47 - Bits and Bytes Exercises (UNSOLVED)
Topik 47 - Latihan Bit dan Byte (BELUM DIKERJAKAN)
==================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python bits_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python bits_exercises_solved.py --picture
       YOUR code then writes a real image file, my_picture.bmp, and compresses it.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python bits_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python bits_exercises_solved.py --picture
       Kode BUATANMU lalu menulis file gambar sungguhan, my_picture.bmp, dan mengompresnya.

Rules / Aturan:
    - Only use plain Python and Topic 01-47 material. Some exercises forbid the ready-made function.
      Hanya pakai Python biasa dan materi Topik 01-47. Beberapa soal melarang fungsi yang sudah jadi.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as bits_exercises_solved.py.
Simpan jawabanmu sebagai bits_exercises_solved.py.
"""

import heapq
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def to_binary(number):
    """
    Exercise 1 / Soal 1: Only 0 and 1.
    EN: Return a whole number (0 or larger) as binary text. Without bin(), format() or an f-string like {number:b}.
    ID: Kembalikan bilangan bulat (0 atau lebih) sebagai teks biner. Tanpa bin(), format(), atau f-string
        seperti {number:b}.
    Example / Contoh: to_binary(10)   -> "1010"        to_binary(0)   -> "0"
    """
    pass


def from_base(text, base):
    """
    Exercise 2 / Soal 2: And back again.
    EN: text is a number in another base (2 to 16), with the digits 0-9 and a-f (or A-F). Return it as a normal int.
        Without int().
    ID: text adalah angka dalam basis lain (2 sampai 16), dengan digit 0-9 dan a-f (atau A-F). Kembalikan
        sebagai int biasa. Tanpa int().
    Example / Contoh: from_base("1010", 2)   -> 10        from_base("fF", 16)   -> 255
    """
    pass


def rights(number):
    """
    Exercise 3 / Soal 3: Three switches in one number.
    EN: On Linux, one number from 0 to 7 says what you may do with a file: the bit 4 means "read", 2 means
        "write", 1 means "run". Return a list with the names of all switched-on rights, in this order.
    ID: Di Linux, satu angka dari 0 sampai 7 menentukan apa yang boleh kamu lakukan dengan sebuah file: bit 4
        berarti "read", 2 berarti "write", 1 berarti "run". Kembalikan list berisi nama semua hak yang
        menyala, dengan urutan ini.
    Example / Contoh: rights(5)   -> ["read", "run"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def signed(bits):
    """
    Exercise 4 / Soal 4: Where is the minus?
    EN: bits is binary text of any length, in two's complement: the first bit counts NEGATIVE, all others as
        usual. With 4 bits, the places are worth -8, 4, 2 and 1. Return the number.
    ID: bits adalah teks biner dengan panjang berapa pun, dalam two's complement: bit pertama dihitung
        NEGATIF, yang lain seperti biasa. Dengan 4 bit, nilai tempatnya -8, 4, 2, dan 1. Kembalikan angkanya.
    Example / Contoh: signed("0101")   -> 5        signed("1101")   -> -3   (-8 + 4 + 1)
    """
    pass


def scramble(data, key):
    """
    Exercise 5 / Soal 5: A secret with one operator.
    EN: data and key are bytes. Combine every byte of data with one byte of the key, using ^ (XOR): the first
        with the first, and so on. When the key is used up, start it again from the beginning. Return bytes.
        The same function with the same key also turns the result back into the original!
    ID: data dan key berupa bytes. Gabungkan setiap byte di data dengan satu byte dari key memakai ^ (XOR):
        yang pertama dengan yang pertama, dan seterusnya. Kalau key-nya habis, mulai lagi dari awal.
        Kembalikan bytes. Fungsi yang sama dengan key yang sama juga mengembalikan hasilnya ke bentuk asli!
    """
    pass


def squeeze(data):
    """
    Exercise 6 / Soal 6: Say it shorter.
    EN: Compress bytes: every run of equal bytes becomes two bytes, first how often, then which one. One byte
        can only count to 255, so a longer run is split: first 255, then the rest. Return bytes.
    ID: Kompres bytes: setiap deretan byte yang sama menjadi dua byte, pertama berapa kali, lalu byte yang
        mana. Satu byte hanya bisa menghitung sampai 255, jadi deretan yang lebih panjang dipecah: 255 dulu,
        lalu sisanya. Kembalikan bytes.
    Example / Contoh: squeeze(b"aaaab")   -> bytes([4, 97, 1, 98])
    """
    pass


def unsqueeze(data):
    """
    Exercise 7 / Soal 7: Back to the original.
    EN: Turn the result of Exercise 6 back into the original bytes.
    ID: Kembalikan hasil Soal 6 menjadi bytes yang asli.
    Example / Contoh: unsqueeze(bytes([4, 97, 1, 98]))   -> b"aaaab"
    """
    pass


def utf8(letter):
    """
    Exercise 8 / Soal 8: One letter, one to four bytes.
    EN: Return the UTF-8 bytes of one character, without encode(). code = ord(letter) decides about the form
        (x = the bits of code):
            code below 128          0xxxxxxx
            code below 2048         110xxxxx 10xxxxxx
            code below 65536        1110xxxx 10xxxxxx 10xxxxxx
            all others              11110xxx 10xxxxxx 10xxxxxx 10xxxxxx
    ID: Kembalikan bytes UTF-8 dari satu karakter, tanpa encode(). code = ord(letter) menentukan bentuknya,
        seperti di atas (x = bit milik code).
    Example / Contoh: utf8("A")   -> b"A"        utf8("é")   -> bytes([195, 169])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def picture_file(pixels):
    """
    Exercise 9 / Soal 9 (Challenge): Your own image file.
    EN: pixels is a list of rows from top to bottom, every pixel is a tuple (red, green, blue) with 0 to 255.
        Return the bytes of a BMP file. All numbers in the header are written "little": number.to_bytes(4,
        "little").
            b"BM"                                              2 bytes
            size of the whole file, 0, 54                      4 bytes each
            40, width, height                                  4 bytes each
            1, 24                                              2 bytes each
            0, size of all rows together, 0, 0, 0, 0           4 bytes each
        Then the rows, from BOTTOM to top. A pixel is written as blue, green, red. Every row is filled up with
        zeros until its length can be
        divided by 4.
    ID: pixels adalah list berisi baris dari atas ke bawah, setiap piksel berupa tuple (red, green, blue)
        dengan nilai 0 sampai 255. Kembalikan bytes dari sebuah file BMP. Semua angka di header ditulis
        "little": number.to_bytes(4, "little"). Isi header-nya seperti di atas (size of the whole file =
        ukuran seluruh file, size of all rows together = ukuran semua baris). Lalu baris-barisnya, dari BAWAH
        ke atas. Sebuah piksel ditulis sebagai blue, green, red. Setiap baris ditambah nol sampai panjangnya
        habis dibagi 4.
    """
    pass


def shortest_codes(text):
    """
    Exercise 10 / Soal 10 (Challenge): Frequent letters get short codes.
    EN: Every zip file uses this idea (Huffman). Put every letter with its count into a heap. While there is
        more than one group: take out the two groups with the smallest counts, put a "0" in front of all codes
        of one group and a "1" in front of the codes of the other, and put both back as one group. Return a
        dict letter -> code. A text with only one kind of letter gets the code "0", an empty text gives {}.
        There are several right answers. The checker tests that no code is the beginning of another one, and
        that the text can't get shorter.
    ID: Setiap file zip memakai ide ini (Huffman). Masukkan setiap huruf dengan jumlahnya ke sebuah heap.
        Selama masih ada lebih dari satu kelompok: ambil dua kelompok dengan jumlah terkecil, taruh "0" di
        depan semua kode kelompok yang satu dan "1" di depan kode kelompok yang lain, lalu kembalikan keduanya
        sebagai satu kelompok. Kembalikan dict huruf -> kode. Teks dengan satu jenis huruf mendapat kode "0",
        teks kosong memberi {}. Ada beberapa jawaban yang benar. Checker menguji bahwa tidak ada kode yang
        menjadi awal kode lain, dan teksnya tidak bisa lebih pendek lagi.
    """
    pass


# ---------------------------------------------------------------------------
# THE PICTURE (finished) / GAMBARNYA (sudah jadi)
# EN/ID: python bits_exercises_solved.py --picture
# ---------------------------------------------------------------------------

def make_picture():
    size, pixels = 240, []
    for y in range(size):
        row = []
        for x in range(size):
            distance = ((x - 120) ** 2 + (y - 120) ** 2) ** 0.5
            row.append((255, 200, 40) if distance < 60 else (20, 40 + y // 2, 120 + y // 2) if y < 170 else (15, 60, 90))
        pixels.append(row)
    data = picture_file(pixels)
    file = Path(__file__).with_name("my_picture.bmp")
    file.write_bytes(data)
    small = squeeze(data)
    print(f"{file.name}: {len(data)} bytes. Open it! / Buka file-nya!")
    print(f"squeeze, as it is: {len(small)} bytes, and back again without a mistake: {unsqueeze(small) == data}")
    print("  Larger! Blue, green, red, blue, green, red: there are no runs. / Lebih besar! Tidak ada deretan yang sama.")
    colors = [squeeze(data[54 + place::3]) for place in range(3)]
    print(f"squeeze, first all blue, then all green, then all red: {54 + sum(len(color) for color in colors)} bytes")
    text = "saya suka makan nasi goreng dan sate ayam " * 20
    codes = shortest_codes(text)
    print(f"text: {len(text) * 8} bits, with your codes: {sum(len(codes[letter]) for letter in text)} bits")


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


def _short(value):
    text = repr(value)
    return text if len(text) <= 90 else text[:87] + "..."


def _same_bytes(t, label, expected, got):
    t.ok(label, isinstance(got, bytes), f"expected bytes, got {_short(got)}")
    if t.problem is None and got != expected:
        place = next((i for i, (a, b) in enumerate(zip(expected, got)) if a != b), min(len(expected), len(got)))
        t.ok(label, False, f"first difference at byte {place}: expected {list(expected[place:place + 6])}, got {list(got[place:place + 6])} (length {len(expected)} / {len(got)})")


def _test_binary(t):
    for number in (10, 0, 1, 2, 7, 8, 255, 256, 1023, 123456789):
        t.case(f"to_binary({number})", to_binary, (number,), f"{number:b}")


def _test_base(t):
    for text, base in (("1010", 2), ("fF", 16), ("0", 2), ("777", 8), ("1E90FF", 16), ("0012", 3), ("99", 10)):
        t.case(f"from_base({text!r}, {base})", from_base, (text, base), int(text, base))


def _test_signed(t):
    for bits, number in (("0101", 5), ("1101", -3), ("1111", -1), ("1000", -8), ("0", 0), ("1", -1), ("01111111", 127), ("10000000", -128), ("11111110", -2)):
        t.case(f"signed({bits!r})", signed, (bits,), number)


def _test_scramble(t):
    for data, key in ((b"rahasia", b"k"), (b"rahasia", b"kunci"), (b"", b"abc"), (bytes(range(256)), bytes([255, 0, 17])), (b"ab", b"longer key")):
        label = f"scramble({_short(data)}, {key})"
        _same_bytes(t, label, bytes((a | b) - (a & b) for a, b in zip(data, key * (len(data) + 1))), t.call(label, scramble, data, key))


_RUNS = [b"aaaab", b"", b"x", b"abc", b"aabbaa", bytes(255), bytes(256), b"z" * 600 + b"y", bytes([1, 1, 2, 2, 1])]


def _slow_squeeze(data):
    parts = []
    while data:
        count = 1
        while count < min(len(data), 255) and data[count] == data[0]:
            count += 1
        parts.append((count, data[0]))
        data = data[count:]
    return bytes(number for part in parts for number in part)


def _test_squeeze(t):
    for data in _RUNS:
        label = f"squeeze({_short(data)})   ({len(data)} bytes)"
        _same_bytes(t, label, _slow_squeeze(data), t.call(label, squeeze, data))


def _test_unsqueeze(t):
    for data in _RUNS:
        small = _slow_squeeze(data)
        label = f"unsqueeze({_short(small)})"
        _same_bytes(t, label, data, t.call(label, unsqueeze, small))


def _test_utf8(t):
    for letter in ("A", "\x00", "\x7f", "\x80", "é", "\u07ff", "\u0800", "€", "あ", "\uffff", "\U00010000", "😀", "\U0010ffff"):
        label = f"utf8({ascii(letter)})   (code {ord(letter)})"
        _same_bytes(t, label, letter.encode("utf-8"), t.call(label, utf8, letter))


def _test_picture(t):
    rng = random.Random(1)
    for width, height in ((2, 2), (1, 3), (3, 1), (4, 2), (5, 7)):
        pixels = [[(rng.randrange(256), rng.randrange(256), rng.randrange(256)) for _ in range(width)] for _ in range(height)]
        label = f"picture_file({height} rows of {width} pixels)"
        got = t.call(label, picture_file, pixels)
        t.ok(label, isinstance(got, bytes), f"expected bytes, got {_short(got)}")
        if t.problem:
            return
        long_row = (width * 3 + 3) // 4 * 4
        t.ok(label, len(got) == 54 + long_row * height, f"the file must have {54 + long_row * height} bytes, got {len(got)} (one row has {long_row} bytes with the zeros)")
        t.ok(label, got[:2] == b"BM", f"the file must begin with b'BM', got {got[:2]}")
        place = 2
        for name, size, expected in (("size of the whole file", 4, len(got)), ("0", 4, 0), ("54", 4, 54), ("40", 4, 40), ("width", 4, width), ("height", 4, height), ("1", 2, 1), ("24", 2, 24), ("0", 4, 0),
                                     ("size of all rows", 4, long_row * height), ("0", 4, 0), ("0", 4, 0), ("0", 4, 0), ("0", 4, 0)):
            number = int.from_bytes(got[place:place + size], "little")
            t.ok(label, number == expected, f"header, byte {place} to {place + size - 1} ({name}): expected {expected}, got {number}")
            place += size
        for y in range(height):
            start = 54 + (height - 1 - y) * long_row
            for x in range(width):
                blue, green, red = got[start + x * 3:start + x * 3 + 3]
                t.ok(label, (red, green, blue) == pixels[y][x], f"row {y}, pixel {x}: expected (red, green, blue) = {pixels[y][x]}, got {(red, green, blue)}")
            t.ok(label, not any(got[start + width * 3:start + long_row]), f"row {y}: the filling must be zeros")


def _test_codes(t):
    for text in ("abracadabra", "aaaa", "", "ab", "mississippi", "abcdefgh", "a" * 40 + "b" * 20 + "c" * 10 + "d" * 5 + "e" * 5, "saya suka makan nasi goreng"):
        label = f"shortest_codes({_short(text)})"
        codes = t.call(label, shortest_codes, text)
        t.ok(label, isinstance(codes, dict) and set(codes) == set(text), f"expected a dict with the letters {sorted(set(text))}, got {_short(codes)}")
        if t.problem:
            return
        t.ok(label, all(isinstance(code, str) and code and set(code) <= {"0", "1"} for code in codes.values()), f"every code must be text of 0 and 1, got {_short(codes)}")
        if t.problem:
            return
        for one, code in codes.items():
            for other, longer in codes.items():
                t.ok(label, one == other or not longer.startswith(code), f"the code of {one!r} ({code}) is the beginning of the code of {other!r} ({longer})")
        counts, best = sorted(text.count(letter) for letter in set(text)), len(text) if len(set(text)) == 1 else 0
        while len(counts) > 1:
            best += counts[0] + counts[1]
            counts = sorted(counts[2:] + [counts[0] + counts[1]])
        bits = sum(len(codes[letter]) for letter in text)
        t.ok(label, bits == best, f"the text needs {bits} bits with your codes, but {best} are possible: {_short(codes)}")


if __name__ == "__main__":
    if "--picture" in sys.argv:
        make_picture()
        raise SystemExit
    _check_all("Topic 47", [
        (to_binary, _test_binary, (), ("bin", "format")),
        (from_base, _test_base, (), ("int",)),
        (rights, _cases(rights, "rights", [((number,), [name for name, on in zip(("read", "write", "run"), f"{number:03b}") if on == "1"]) for number in range(8)]), (), ()),
        (signed, _test_signed, (), ()),
        (scramble, _test_scramble, (), ()),
        (squeeze, _test_squeeze, (), ()),
        (unsqueeze, _test_unsqueeze, (), ()),
        (utf8, _test_utf8, (), ("encode",)),
        (picture_file, _test_picture, (), ()),
        (shortest_codes, _test_codes, (), ()),
    ])
