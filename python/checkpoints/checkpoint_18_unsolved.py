"""
Checkpoint 18 - Plants, Machines, Secrets & Git (UNSOLVED)
Checkpoint 18 - Tanaman, Mesin, Rahasia & Git (BELUM DIKERJAKAN)
=====================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 85-88 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_18_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 85-88. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_18_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_18_solved.py. / Simpan jawabanmu sebagai checkpoint_18_solved.py.
"""

import hashlib

SIGNS = {"add": "+", "sub": "-", "mul": "*", "less": "<"}


def broken_links(entries):
    """
    Task 1 / Soal 1
    EN: A cash register writes a list that nobody should be able to change secretly. entries is a list of
        tuples (message, seal). The right seal is the SHA-256 hash (hexadecimal) of the seal of the entry
        before it, directly followed by the message, as UTF-8. For the first entry, the seal before it is an
        empty text. Return the list of the numbers of all entries whose seal doesn't fit (the first entry has
        the number 0). Always calculate with the seals as they are written in the list.
    ID: Mesin kasir menulis daftar yang tidak boleh bisa diubah diam-diam oleh siapa pun. entries adalah list
        berisi tuple (message, seal). Segel yang benar adalah hash SHA-256 (heksadesimal) dari segel entri
        sebelumnya, langsung diikuti pesannya, sebagai UTF-8. Untuk entri pertama, segel sebelumnya adalah
        teks kosong. Kembalikan list berisi nomor semua entri yang segelnya tidak cocok (entri pertama
        bernomor 0). Selalu hitung dengan segel yang tertulis di daftar.
    Example / Contoh: broken_links([("kopi 8000", hashlib.sha256(b"kopi 8000").hexdigest()), ("teh 5000",
        "abc")])
        -> [1]
    """
    pass


def plant_size(start, rules, rounds):
    """
    Task 2 / Soal 2
    EN: A plant is a text. In every round, each letter is replaced by its text in the dictionary rules, all at
        the same time; a letter without a rule stays as it is. Return how many letters "F" the plant has after
        `rounds` rounds. After 70 rounds the text would be longer than all the books in the world.
    ID: Sebuah tanaman adalah teks. Di setiap putaran, setiap huruf diganti dengan teksnya di dictionary
        rules, semuanya bersamaan; huruf tanpa aturan tetap seperti semula. Kembalikan berapa huruf "F" yang
        dimiliki tanaman itu setelah `rounds` putaran. Setelah 70 putaran, teksnya akan lebih panjang dari
        semua buku di dunia.
    Example / Contoh: plant_size("F", {"F": "F[+F]", "+": "-"}, 2)   -> 4
    """
    pass


def read_other_message(first, second, word):
    """
    Task 3 / Soal 3
    EN: Two secret messages (bytes) were made with the same random key: every byte of the message ^ the byte
        of the key at the same place. You don't know the key, but you think that word (bytes) is somewhere in
        one of the two messages. Try every place where the whole word fits into both messages: if it really is
        there, what does the other message say at this place? Return a list of tuples (place, text) for all
        places where this text only has small letters a to z and spaces.
    ID: Dua pesan rahasia (bytes) dibuat dengan kunci acak yang sama: setiap byte pesan ^ byte kunci di tempat
        yang sama. Kamu tidak tahu kuncinya, tapi kamu menduga bahwa word (bytes) ada di suatu tempat di salah
        satu dari kedua pesan. Coba setiap tempat di mana seluruh kata itu muat di kedua pesan: kalau ia benar
        ada di sana, apa isi pesan yang lain di tempat itu? Kembalikan list berisi tuple (tempat, teks) untuk
        semua tempat di mana teks ini hanya berisi huruf kecil a sampai z dan spasi.
    Example / Contoh: read_other_message(bytes([1, 2, 3]), bytes([1, 3, 1]), b"ab")
        -> [(0, "ac")]   (at place 1 it would be "``" / di tempat 1 hasilnya "``")
    """
    pass


def formula(program):
    """
    Task 4 / Soal 4
    EN: A machine with a stack has these instructions: ("push", 5) puts a number on the stack, ("load", "x")
        puts the value of a variable, and ("add",), ("sub",), ("mul",), ("less",) take two and put back one
        (see SIGNS; the one on top is the right one). Turn the program back into something that people can
        read: every calculation in parentheses, with spaces around the sign. Return None if an instruction
        doesn't find enough on the stack, or if there isn't exactly one result at the end.
    ID: Sebuah mesin dengan stack punya instruksi ini: ("push", 5) meletakkan angka di stack, ("load", "x")
        meletakkan nilai sebuah variabel, dan ("add",), ("sub",), ("mul",), ("less",) mengambil dua dan
        meletakkan kembali satu (lihat SIGNS; yang paling atas adalah yang kanan). Ubah programnya kembali
        menjadi sesuatu yang bisa dibaca manusia: setiap perhitungan di dalam kurung, dengan spasi di sekitar
        tandanya. Kembalikan None kalau sebuah instruksi tidak menemukan cukup isi di stack, atau kalau di
        akhir tidak ada tepat satu hasil.
    Example / Contoh: formula([("push", 9), ("load", "x"), ("push", 2), ("mul",), ("sub",)])   -> "(9 - (x * 2))"
    """
    pass


def who_wrote_this(versions):
    """
    Task 5 / Soal 5
    EN: versions is a list of (author, lines), the oldest version first; lines is a list of texts, and no text
        is twice in the same version. A line belongs to the author who brought it into the file. As long as it
        stays, it doesn't matter who changes the other lines. But if it was deleted and comes back later, it
        belongs to the one who brought it back. Return a list of tuples (author, line) for all lines of the
        last version. There can be 300 versions with 300 lines.
    ID: versions adalah list berisi (author, lines), versi tertua dulu; lines adalah list berisi teks, dan
        tidak ada teks yang muncul dua kali di versi yang sama. Sebuah baris adalah milik penulis yang
        memasukkannya ke file. Selama baris itu tetap ada, tidak penting siapa yang mengubah baris lain. Tapi
        kalau baris itu dihapus lalu kembali lagi, ia menjadi milik yang mengembalikannya. Kembalikan list
        berisi tuple (author, line) untuk semua baris di versi terakhir. Bisa ada 300 versi berisi 300 baris.
    Example / Contoh: who_wrote_this([("Ani", ["a", "b"]), ("Budi", ["a", "c"]), ("Cici", ["a", "b", "c"])])
        -> [("Ani", "a"), ("Cici", "b"), ("Budi", "c")]
    """
    pass


def smallest_stack(tree):
    """
    Task 6 / Soal 6
    EN: tree is a calculation: a number, the name of a variable (a text), or a tuple (sign, left, right) with
        two trees again. A machine calculates it with a stack: first one side, then the other one, and the
        first result waits on the stack during this time. Then the sign takes both and puts back one. A number
        or a variable needs one place. A clever compiler may choose for every sign which side it calculates
        first. Return how many places on the stack are enough. (Small devices only have a few.)
    ID: tree adalah sebuah perhitungan: angka, nama variabel (teks), atau tuple (sign, left, right) dengan
        lagi-lagi dua tree. Sebuah mesin menghitungnya dengan stack: pertama satu sisi, lalu sisi lainnya, dan
        hasil pertama menunggu di stack selama itu. Lalu tandanya mengambil keduanya dan meletakkan kembali
        satu. Angka atau variabel butuh satu tempat. Compiler yang pintar boleh memilih untuk setiap tanda
        sisi mana yang dihitung dulu. Kembalikan berapa tempat di stack yang cukup. (Perangkat kecil hanya
        punya sedikit.)
    Example / Contoh: smallest_stack(("+", 1, ("*", 2, "x")))   -> 2   (first / dulu 2 * x)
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


def _test_links(t):
    for entries, expected in (([('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757'), ('teh 5000', 'abc')], [1]), ([('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757'), ('teh ☕ 5000', 'a33f5ffc9b61b49837f07444eccfdac5a8f93f01fbf112bbcec1af3ce3371ef1'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10')], []), ([('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757'), ('teh ☕ 500', 'a33f5ffc9b61b49837f07444eccfdac5a8f93f01fbf112bbcec1af3ce3371ef1'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10')], [1]), ([('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757'), ('teh ☕ 500', '5579689c66718f710e9498831c3280286bd882adfc468f4b69bfb7a32cd91e6d'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10')], [2]), ([('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10')], [1]), ([('kopi 8000', 'abc'), ('teh ☕ 5000', 'a33f5ffc9b61b49837f07444eccfdac5a8f93f01fbf112bbcec1af3ce3371ef1'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10')], [0, 1]), ([], []), ([('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('teh ☕ 5000', 'a33f5ffc9b61b49837f07444eccfdac5a8f93f01fbf112bbcec1af3ce3371ef1'), ('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757')], [0, 1, 2, 3]), ([('kopi 8000', '5bb491f0e43de2f7deaf1314db723ddd33b42a577d30a3d67323edd0c7e07757'), ('teh ☕ 5000', 'a33f5ffc9b61b49837f07444eccfdac5a8f93f01fbf112bbcec1af3ce3371ef1'), ('roti 12000', '6252f9dd9efd60f924e3b5f25bc24c5c10dade036df3601ae5a40340323d9a43'), ('air 3000', '64ad73c779a2206373adc477b50e78d2fe9250583845c3c4e713f4765eebde10'), ('x', '2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881')], [4])):
        t.case(f"broken_links({entries})", broken_links, (entries,), expected)


def _test_plant(t):
    for start, rules, rounds, expected in (('F', {'F': 'F[+F]', '+': '-'}, 2, 4), ('F', {'F': 'FF'}, 0, 1), ('X', {'X': 'F+[[X]-X]', 'F': 'FF'}, 5, 80), ('AB', {'A': 'B', 'B': 'AF'}, 3, 3), ('F', {'F': ''}, 1, 0), ('', {'F': 'FF'}, 9, 0), ('G', {'G': 'F', 'F': 'G'}, 7, 1), ('GFG', {'G': 'F', 'F': 'FG'}, 70, 688846502588399), ('X', {'X': 'F[X]Y', 'Y': 'XF'}, 50, 53316291171)):
        t.case(f"plant_size({start!r}, {rules}, {rounds})", plant_size, (start, rules, rounds), expected)


def _test_other(t):
    for first, second, word, expected in ((b'\x01\x02\x03', b'\x01\x03\x01', b'ab', [(0, 'ac')]), (b'>[\x96\xc4\x11E\x8a\x9d:\x9c\xb7\x81\xee\x10\xe0\x1c\xc4<\n"\x1c\x0b\xceG\x98\x07\xb9\xf4w\xce\xbc\x19\xba\xdf\xab\xe6\xfaW\xf1', b'6_\x8b\xcc\x1b\x0b\xda\x9e<\x82\xf6\xca\xf7\x0b\xefO\xc35X2\x18\x08\x9b\x03\x9d\x1a\xf8\xe9d\x8f\xbc\x15\xa1\xd5\xe2\xf8\xf2[\xfe\xd49\x9c8\x00', b' stasiun ', [(26, 'ang sendi')]), (b'6_\x8b\xcc\x1b\x0b\xda\x9e<\x82\xf6\xca\xf7\x0b\xefO\xc35X2\x18\x08\x9b\x03\x9d\x1a\xf8\xe9d\x8f\xbc\x15\xa1\xd5\xe2\xf8\xf2[\xfe\xd49\x9c8\x00', b'>[\x96\xc4\x11E\x8a\x9d:\x9c\xb7\x81\xee\x10\xe0\x1c\xc4<\n"\x1c\x0b\xceG\x98\x07\xb9\xf4w\xce\xbc\x19\xba\xdf\xab\xe6\xfaW\xf1', b'stasiun lama', [(27, 'ng sendirian')]), (b'>[\x96\xc4\x11E\x8a\x9d:\x9c\xb7\x81\xee\x10\xe0\x1c\xc4<\n"\x1c\x0b\xceG\x98\x07\xb9\xf4w\xce\xbc\x19\xba\xdf\xab\xe6\xfaW\xf1', b'6_\x8b\xcc\x1b\x0b\xda\x9e<\x82\xf6\xca\xf7\x0b\xefO\xc35X2\x18\x08\x9b\x03\x9d\x1a\xf8\xe9d\x8f\xbc\x15\xa1\xd5\xe2\xf8\xf2[\xfe\xd49\x9c8\x00', b'ponsel', [(12, 'ita be')]), (b'>[\x96\xc4', b'6_\x8b\xcc\x1b\x0b\xda\x9e<\x82\xf6\xca\xf7\x0b\xefO\xc35X2\x18\x08\x9b\x03\x9d\x1a\xf8\xe9d\x8f\xbc\x15\xa1\xd5\xe2\xf8\xf2[\xfe\xd49\x9c8\x00', b'besok', []), (b'\x17Q\x95\xc2ZV\x82', b'([\x8d\x8b\x1e\x10\x9b', b'teh dua', []), (b'=U\x90', b'7_\x88\xde', b'aku', [(0, 'kam')]), (b'=U\x90', b'7_\x88\xde', b'kam', [(0, 'aku')]), (b'\x05\x05\x05', b'\x05\x05', b'ab', [(0, 'ab')]), (b'\x05\x05', b'\x05\x05\x05', b'ab', [(0, 'ab')]), (b'\x05\x05\x05', b'\x05\x05\x05', b'abcd', []), (b'\x05\x05\x05', b'\x05\x05\x05', b'a b', [(0, 'a b')]), (b'\x00\x00\x00\x00', b'\x00\x00\x00\x00', b'abc', [(0, 'abc'), (1, 'abc')]), (b'\x00\x00\x00\x00', b'    ', b'abc', []), (b'\x00\x00\x00\x00', b'  \x00\x00', b'ab', [(2, 'ab')])):
        t.case(f"read_other_message({first}, {second}, {word})", read_other_message, (first, second, word), expected)


def _test_formula(t):
    for program, expected in (([('push', 9), ('load', 'x'), ('push', 2), ('mul',), ('sub',)], '(9 - (x * 2))'), ([('push', 9), ('load', 'x'), ('sub',), ('push', 2), ('sub',)], '((9 - x) - 2)'), ([('push', 7)], '7'), ([('load', 'x')], 'x'), ([('load', 'total'), ('push', 4), ('add',), ('load', 'total'), ('load', 'total'), ('less',), ('less',), ('load', 'x'), ('load', 'total'), ('load', 'x'), ('less',), ('add',), ('mul',), ('load', 'total'), ('load', 'x'), ('sub',), ('load', 'x'), ('load', 'total'), ('add',), ('sub',), ('less',)], '((((total + 4) < (total < total)) * (x + (total < x))) < ((total - x) - (x + total)))'), ([('load', 'total'), ('push', 13), ('sub',), ('push', 0), ('mul',), ('load', 'x'), ('load', 'x'), ('add',), ('load', 'x'), ('load', 'total'), ('less',), ('add',), ('sub',), ('load', 'x'), ('load', 'x'), ('add',), ('push', 0), ('less',), ('load', 'x'), ('load', 'total'), ('load', 'x'), ('mul',), ('less',), ('add',), ('mul',)], '((((total - 13) * 0) - ((x + x) + (x < total))) * (((x + x) < 0) + (x < (total * x))))'), ([], None), ([('push', 1), ('add',)], None), ([('push', 1), ('push', 2)], None), ([('push', 1), ('sub',), ('push', 2), ('push', 3), ('add',)], None), ([('push', 1), ('push', 2), ('add',), ('mul',), ('push', 3)], None)):
        t.case(f"formula({program})", formula, (program,), expected)


def _test_who(t):
    for versions, expected in (([('Ani', ['a', 'b']), ('Budi', ['a', 'c']), ('Cici', ['a', 'b', 'c'])], [('Ani', 'a'), ('Cici', 'b'), ('Budi', 'c')]), ([('Ani', ['a', 'b', 'c'])], [('Ani', 'a'), ('Ani', 'b'), ('Ani', 'c')]), ([('Ani', ['a', 'b', 'c', 'd']), ('Budi', ['a', 'c', 'd']), ('Ani', ['a', 'X', 'c', 'd']), ('Cici', ['a', 'X', 'c', 'd', 'Y'])], [('Ani', 'a'), ('Ani', 'X'), ('Ani', 'c'), ('Ani', 'd'), ('Cici', 'Y')]), ([('Ani', ['x = 1', 'print(x)']), ('Budi', ['import os', 'x = 1', 'print(x)']), ('Cici', ['import os', 'x = 2', 'print(x)']), ('Budi', ['import os', 'x = 1', 'print(x)'])], [('Budi', 'import os'), ('Budi', 'x = 1'), ('Ani', 'print(x)')]), ([('Ani', ['a', 'b', 'c']), ('Budi', []), ('Cici', ['b', 'c'])], [('Cici', 'b'), ('Cici', 'c')]), ([('Ani', ['m', 'n', 'o']), ('Budi', ['m', 'n', 'o']), ('Budi', ['k', 'm', 'n', 'o', 'p'])], [('Budi', 'k'), ('Ani', 'm'), ('Ani', 'n'), ('Ani', 'o'), ('Budi', 'p')]), ([('Ani', ['a', 'b', 'c']), ('Budi', ['c', 'a', 'b'])], [('Ani', 'c'), ('Ani', 'a'), ('Ani', 'b')]), ([('Ani', ['a']), ('Budi', [])], [])):
        t.case(f"who_wrote_this({versions})", who_wrote_this, (versions,), expected)
    names = ["Ani", "Budi", "Cici"]
    big = [(names[number % 3], [f"line {place}" for place in range(number, number + 300)]) for number in range(300)]
    t.case("300 versions with 300 lines / 300 versi berisi 300 baris", who_wrote_this, (big,), [(names[max(0, place - 299) % 3], f"line {place}") for place in range(299, 599)])


def _test_stack(t):
    for tree, expected in ((('+', 1, ('*', 2, 'x')), 2), (5, 1), ('x', 1), (('+', 1, 1), 2), (('+', ('+', ('+', ('+', 1, 1), ('+', 1, 1)), ('+', ('+', 1, 1), ('+', 1, 1))), ('+', ('+', ('+', 1, 1), ('+', 1, 1)), ('+', ('+', 1, 1), ('+', 1, 1)))), 5), (('*', 'x', ('*', 'x', ('*', 'x', ('*', 'x', ('*', 'x', ('*', 'x', ('*', 'x', ('*', 'x', ('*', 'x', 1))))))))), 2), (('-', ('-', ('-', ('-', ('-', ('-', ('-', ('-', ('-', 1, 2), 2), 2), 2), 2), 2), 2), 2), 2), 2), (('+', ('+', ('+', 1, 1), ('+', 1, 1)), ('+', ('+', ('+', 1, 1), ('+', 1, 1)), ('+', ('+', 1, 1), ('+', 1, 1)))), 4), (('+', ('*', ('+', ('+', 1, 1), ('+', 1, 1)), 1), ('-', 2, ('+', ('+', 1, 1), ('+', 1, 1)))), 4), (('-', ('+', ('+', ('*', 14, ('<', 'total', 'x')), ('*', ('+', 'total', 20), ('-', -9, 'total'))), ('+', ('*', ('-', 'total', 1), ('-', 'total', 'x')), 'total')), ('-', ('-', ('-', ('<', 'total', ('+', 'x', 'total')), ('+', 'total', ('-', -9, 0))), 'total'), ('+', ('-', ('<', ('-', 'x', 'total'), ('*', -5, 'total')), ('*', ('*', -3, 'total'), ('-', 3, 'x'))), ('*', ('-', ('+', 'x', 'x'), ('<', 2, 'x')), ('-', ('-', 'total', -3), ('-', 'x', -5)))))), 5), (('-', ('-', ('*', ('*', ('*', 'x', 'x'), ('<', 'x', 'x')), ('+', ('-', 12, 'x'), ('*', 16, 6))), ('<', ('*', ('<', 0, 'total'), 'total'), ('<', 10, ('*', 'x', 'x')))), ('+', ('*', ('-', ('<', ('<', 9, 'total'), 'total'), ('*', ('<', 'total', 'total'), ('*', 'total', 12))), ('+', ('-', ('-', 'total', 6), ('*', 'x', 17)), ('*', ('*', 'total', 'x'), ('+', 'x', 'x')))), ('-', ('+', ('-', 12, 'x'), ('+', ('-', 'x', 'x'), 'x')), ('+', ('-', ('*', 'x', 'total'), ('<', -7, 'total')), ('+', ('*', 10, 'x'), ('+', 'total', 17)))))), 5), (('-', 'x', ('*', ('-', ('<', ('+', 'total', ('+', 'x', 'total')), ('+', 'total', ('+', 'x', 17))), ('+', ('-', ('+', 1, 'x'), ('-', -3, 'x')), ('-', ('+', 'total', 'x'), ('-', 'x', 'total')))), ('-', ('<', ('*', ('-', 'total', 3), ('*', 'total', 11)), ('*', ('-', 'x', 13), 13)), ('<', 'total', ('*', ('*', 'x', 20), ('-', 'total', 'total')))))), 5)):
        t.case(f"smallest_stack({tree!r})", smallest_stack, (tree,), expected)


if __name__ == "__main__":
    _check_all("Checkpoint 18", [
        (broken_links, _test_links, (), ()),
        (plant_size, _test_plant, (), ()),
        (read_other_message, _test_other, (), ()),
        (formula, _test_formula, (), ("eval", "exec")),
        (who_wrote_this, _test_who, (), ()),
        (smallest_stack, _test_stack, (), ()),
    ])
