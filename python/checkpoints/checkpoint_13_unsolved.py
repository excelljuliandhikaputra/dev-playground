"""
Checkpoint 13 - Pictures, Design, Safety & Search (UNSOLVED)
Checkpoint 13 - Gambar, Desain, Keamanan & Pencarian (BELUM DIKERJAKAN)
=======================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 65-68 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_13_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 65-68. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_13_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_13_solved.py. / Simpan jawabanmu sebagai checkpoint_13_solved.py.
"""

import html
import json
import math
import random


def clicked(shapes, point):
    """
    Task 1 / Soal 1
    EN: A drawing program has a list of shapes, in the order in which they were drawn, so later ones cover
        earlier ones:
            ("circle", name, (x, y), radius)
            ("polygon", name, corners)      corners is a list of (x, y), one after the other, and it can have dents
        Somebody clicks at point, a tuple (x, y). Return the name of the shape that you see there, or None if there is
        none. The point is never exactly on an edge.
    ID: Sebuah program gambar punya list bentuk, sesuai urutan digambarnya, jadi yang belakangan menutupi yang
        sebelumnya:
            ("circle", name, (x, y), radius)
            ("polygon", name, corners)      corners adalah list berisi (x, y) secara berurutan, dan bisa punya lekukan
        Seseorang mengeklik di point, tuple (x, y). Kembalikan nama bentuk yang terlihat di sana, atau None
        kalau tidak
        ada. Titiknya tidak pernah tepat di sebuah sisi.
    """
    pass


def places_on_paper(commands):
    """
    Task 2 / Soal 2
    EN: A robot arm draws on paper. Every command changes the coordinate system for everything that comes after it:
            ("move", dx, dy)       the new origin is at (dx, dy) of the system until now
            ("turn", degrees)      the system turns around its origin, counterclockwise
            ("scale", factor)      one step in the new system is `factor` steps of the system until now
            ("save",)              remember the system
            ("back",)              return to the system that was remembered last, and forget it (like brackets)
            ("point", name, x, y)  the pen touches the paper at (x, y) of the system now
        At the beginning, the system is the one of the paper. Return a dict: name -> (x, y) on the paper.
    ID: Sebuah lengan robot menggambar di kertas. Setiap perintah mengubah sistem koordinat untuk semua yang
        datang setelahnya:
            ("move", dx, dy)       titik asal yang baru ada di (dx, dy) dari sistem sebelumnya
            ("turn", degrees)      sistemnya berputar di titik asalnya, berlawanan arah jarum jam
            ("scale", factor)      satu langkah di sistem baru adalah `factor` langkah di sistem sebelumnya
            ("save",)              ingat sistemnya
            ("back",)              kembali ke sistem yang terakhir diingat, lalu lupakan (seperti kurung)
            ("point", name, x, y)  penanya menyentuh kertas di (x, y) dari sistem saat ini
        Awalnya, sistemnya adalah sistem kertas itu sendiri. Kembalikan dict: name -> (x, y) di kertas.
    Example / Contoh: places_on_paper([("move", 10, 0), ("turn", 90), ("point", "a", 5, 0)])   -> {"a": (10.0, 5.0)}
    """
    pass


class Settings:
    """
    Task 3 / Soal 3
    EN: The settings of an app. Write these methods:
            Settings()          empty
            get(key)            the value, or None if this key isn't set
            set(key, value)     change it. If it already has this value, nothing at all happens
            undo()              take back the last change that isn't taken back yet, and return True. Return
                                False if there is none. If the key wasn't set before this change, it isn't set
                                afterwards
            listen(func)        from now on, call func(key, old, new) after every real change, also after an
                                undo. old and new are the values before and after it, None if the key wasn't
                                set. Several functions are possible; all of them are called, in the order in
                                which they came
        Nobody sets the value None. When func is called, get(key) already gives the new value.
    ID: Pengaturan sebuah aplikasi. Tulis method berikut:
            Settings()          kosong
            get(key)            nilainya, atau None kalau key ini belum diatur
            set(key, value)     ubah nilainya. Kalau nilainya memang sudah itu, tidak terjadi apa-apa sama sekali
            undo()              batalkan perubahan terakhir yang belum dibatalkan, lalu kembalikan True.
                                Kembalikan False kalau tidak ada. Kalau key-nya belum diatur sebelum perubahan
                                itu, sesudahnya juga tidak
            listen(func)        mulai sekarang, panggil func(key, old, new) setelah setiap perubahan nyata,
                                juga setelah undo. old dan new adalah nilai sebelum dan sesudahnya, None kalau
                                key-nya belum diatur. Bisa ada beberapa fungsi; semuanya dipanggil, sesuai
                                urutan datangnya
        Tidak ada yang mengatur nilai None. Saat func dipanggil, get(key) sudah memberi nilai yang baru.
    """
    pass


def rename_note(text, user, notes):
    """
    Task 4 / Soal 4
    EN: A website lets people rename their notes. text is what the browser sent, user is the name of the person who is
        logged in, or None. notes is a dict: id (a whole number) -> name of the owner. Return a tuple (status,
        page), and
        check in this order:
            (401, "")     nobody is logged in
            (400, "")     text isn't an object in JSON with exactly the keys "id" and "title", or "id" isn't a
                          whole number (true isn't one), or "title" isn't a text, or without the spaces around
                          it, the title doesn't have 1 to 40 characters
            (404, "")     this note doesn't exist, or it belongs to somebody else. (Both give the same answer,
                          so nobody learns which notes exist.)
            (200, page)   everything is fine. page is <h1>TITLE</h1>, without the spaces around the title, and
                          safe also if the title contains HTML (html.escape)
    ID: Sebuah website membolehkan orang mengganti nama catatannya. text adalah yang dikirim browser, user
        adalah nama orang yang sedang login, atau None. notes adalah dict: id (bilangan bulat) -> nama
        pemiliknya. Kembalikan tuple (status, page), dan periksa dalam urutan ini:
            (401, "")     tidak ada yang login
            (400, "")     text bukan objek JSON dengan tepat key "id" dan "title", atau "id" bukan bilangan
                          bulat (true juga bukan), atau "title" bukan teks, atau tanpa spasi di sekelilingnya,
                          judulnya tidak berisi 1 sampai 40 karakter
            (404, "")     catatan ini tidak ada, atau milik orang lain. (Keduanya memberi jawaban yang sama,
                          supaya tidak ada yang tahu catatan mana yang ada.)
            (200, page)   semuanya baik. page adalah <h1>JUDUL</h1>, tanpa spasi di sekeliling judulnya, dan
                          aman juga kalau judulnya berisi HTML (html.escape)
    """
    pass


def in_all(packed):
    """
    Task 5 / Soal 5
    EN: A search engine saved for every word in which texts it is. packed is a list with one bytes object per
        word, at least one. Each one contains a sorted list of text numbers, saved like this: only the gaps
        (the first number, then always the difference to the number before), and every gap in pieces of 7
        bits, the lowest piece first. A byte of 128 or more means that this gap goes on in the next byte.
        Example: the numbers 5, 8, 400 are the bytes 5, 3, 136, 3. Return a sorted list with the numbers that
        are in ALL of them. There can be a million bytes.
    ID: Sebuah mesin pencari menyimpan untuk setiap kata di teks mana saja ia ada. packed adalah list berisi
        satu objek bytes per kata, minimal satu. Masing-masing berisi list terurut berisi nomor teks, disimpan
        seperti ini: hanya selisihnya (angka pertama, lalu selalu selisih dengan angka sebelumnya), dan setiap
        selisih dalam potongan 7 bit, potongan terendah dulu. Byte bernilai 128 atau lebih berarti selisih ini
        berlanjut di byte berikutnya. Contoh: angka 5, 8, 400 menjadi byte 5, 3, 136, 3. Kembalikan list
        terurut berisi angka yang ada di SEMUANYA. Isinya bisa satu juta byte.
    """
    pass


def find_texts(texts, typed):
    """
    Task 6 / Soal 6
    EN: texts is a dict: name -> text. The texts contain only small letters and single spaces. typed is what
        somebody typed into the search box, parts with one space between them:
            rice             the text has to contain this word (the whole word, not only a part: "ice" isn't
                             in "rice")
            -spicy           the text must not contain this word
            "fried rice"     the text has to contain these words directly after each other
            -"fried rice"    the text must not contain these words directly after each other
        Return a sorted list with the names of all texts that fit to every part. If nothing was typed, all of
        them fit.
    ID: texts adalah dict: name -> teks. Teksnya hanya berisi huruf kecil dan spasi tunggal. typed adalah yang
        diketik seseorang di kotak pencarian, bagian-bagian dengan satu spasi di antaranya:
            rice             teksnya harus mengandung kata ini (kata utuh, bukan hanya sebagian: "ice" tidak
                             ada di "rice")
            -spicy           teksnya tidak boleh mengandung kata ini
            "fried rice"     teksnya harus mengandung kata-kata ini langsung berurutan
            -"fried rice"    teksnya tidak boleh mengandung kata-kata ini langsung berurutan
        Kembalikan list terurut berisi nama semua teks yang cocok dengan setiap bagian. Kalau tidak ada yang diketik,
        semuanya cocok.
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


def _test_clicked(t):
    moon = [(0, 0), (8, 0), (8, 8), (4, 2), (0, 8)]
    shapes = [("polygon", "moon", moon), ("circle", "sun", (8, 8), 3), ("polygon", "tile", [(1, 1), (3, 1), (3, 3), (1, 3)]), ("circle", "dot", (2, 2), 0.5)]
    for point, expected in (((2, 2.1), "dot"), ((1.2, 1.3), "tile"), ((5, 1), "moon"), ((4, 5), None), ((7, 7), "sun"), ((7.8, 4.1), "moon"), ((0.3, 7), "moon"), ((-1, 3), None), ((9, 9.5), "sun"), ((20, 20), None), ((3.5, 2.5), "moon"), ((10.5, 10.5), None)):
        t.case(f"clicked({shapes}, {point})", clicked, (shapes, point), expected)
        turned = [("polygon", "back", [(-50, -50), (50, -50), (50, 50), (-50, 50)])] + shapes[::-1]
        t.case(f"clicked({turned}, {point})", clicked, (turned, point), {"dot": "moon", "tile": "moon", None: "back"}.get(expected, "sun" if point == (7, 7) else expected))
    t.case("clicked([], (1, 1))", clicked, ([], (1, 1)), None)


def _test_paper(t):
    rng = random.Random(1)
    cases = [[("move", 10, 0), ("turn", 90), ("point", "a", 5, 0)], [("turn", 90), ("move", 10, 0), ("point", "a", 5, 0)], [("point", "p", 3, 4)], [],
             [("scale", 2), ("move", 3, 1), ("point", "a", 1, 1), ("scale", 3), ("point", "b", 1, 1)],
             [("move", 1, 1), ("save",), ("turn", 180), ("save",), ("scale", 5), ("point", "a", 1, 0), ("back",), ("point", "b", 1, 0), ("back",), ("point", "c", 1, 0)]]
    for _ in range(6):
        commands, depth = [], 0
        for number in range(14):
            kind = rng.choice(["move", "turn", "scale", "save", "point"] + ["back"] * (depth > 0))
            depth += {"save": 1, "back": -1}.get(kind, 0)
            commands.append((kind, *{"move": (rng.randrange(-5, 6), rng.randrange(-5, 6)), "turn": (rng.randrange(-180, 180),), "scale": (rng.choice([0.5, 2, 3]),), "point": (f"p{number}", rng.randrange(-5, 6), rng.randrange(-5, 6))}.get(kind, ())))
        cases.append(commands + [("point", "end", 1, 2)])
    for commands in cases:
        origin, step, saved, expected = 0, 1, [], {}
        for kind, *data in commands:
            if kind == "move":
                origin += step * complex(*data)
            elif kind == "turn":
                step *= complex(math.cos(data[0] * math.pi / 180), math.sin(data[0] * math.pi / 180))
            elif kind == "scale":
                step *= data[0]
            elif kind == "save":
                saved.append((origin, step))
            elif kind == "back":
                origin, step = saved.pop()
            else:
                place = origin + step * complex(*data[1:])
                expected[data[0]] = (place.real, place.imag)
        t.case(f"places_on_paper({commands})", places_on_paper, (commands,), expected)


def _test_settings(t):
    settings, heard = Settings(), []
    label = "a new Settings()"
    t.current = label
    t.ok(label, settings.get("color") is None and settings.undo() is False, "get should give None and undo should give False")
    settings.listen(lambda key, old, new: heard.append((key, old, new, settings.get(key))))
    steps = [("set", "color", "red", ("color", None, "red")), ("set", "size", 12, ("size", None, 12)), ("set", "color", "blue", ("color", "red", "blue")), ("set", "color", "blue", None), ("undo", ("color", "blue", "red")), ("undo", ("size", 12, None)), ("set", "sound", 0, ("sound", None, 0)), ("set", "sound", 0, None), ("undo", ("sound", 0, None)), ("undo", ("color", "red", None)), ("undo", None), ("set", "color", "red", ("color", None, "red"))]
    values, past = {}, []
    for kind, *data, change in steps:
        past.append(f"undo()" if kind == "undo" else f"set({data[0]!r}, {data[1]!r})")
        label = "a new Settings(), listen(func), then: " + ", ".join(past)
        t.current = label
        heard.clear()
        if kind == "undo":
            got = settings.undo()
            t.ok(label, got is (change is not None), f"undo should return {change is not None}, got {got!r}")
        else:
            settings.set(*data)
        if change:
            values[change[0]] = change[2]
        t.ok(label, heard == ([(*change, change[2])] if change else []), f"func should be called with {change or 'nothing (no call)'}, but the calls (key, old, new, get(key)) were {heard}")
        for key in ("color", "size", "sound"):
            t.ok(label, settings.get(key) == values.get(key), f"get({key!r}) should be {values.get(key)!r}, got {settings.get(key)!r}")
    order = []
    other = Settings()
    t.current = "a second Settings() with two functions"
    other.listen(lambda *change: order.append("first"))
    other.listen(lambda *change: order.append("second"))
    other.set("x", 1)
    t.ok(t.current, order == ["first", "second"] and other.get("color") is None, f"both functions should be called in order, and nothing is shared with the first object; got {order}, color = {other.get('color')!r}")


def _test_rename(t):
    notes = {1: "ani", 2: "budi", 30: "ani"}
    good = {"id": 1, "title": "Week 1"}
    for sent, user, expected in (
            (good, "ani", (200, "<h1>Week 1</h1>")), (good, None, (401, "")), ("{broken", None, (401, "")), ("{broken", "ani", (400, "")), ("[]", "ani", (400, "")), ("5", "ani", (400, "")), ("", "ani", (400, "")),
            (good, "budi", (404, "")), ({"id": 99, "title": "x"}, "ani", (404, "")), ({"id": 30, "title": "  a < b & c "}, "ani", (200, "<h1>a &lt; b &amp; c</h1>")), ({"id": 2, "title": "<script>"}, "budi", (200, "<h1>&lt;script&gt;</h1>")),
            ({"id": True, "title": "x"}, "ani", (400, "")), ({"id": "1", "title": "x"}, "ani", (400, "")), ({"id": 1.0, "title": "x"}, "ani", (400, "")), ({"id": 1}, "ani", (400, "")), ({"title": "x"}, "ani", (400, "")),
            ({**good, "owner": "eve"}, "ani", (400, "")), ({"id": 1, "title": "   "}, "ani", (400, "")), ({"id": 1, "title": "x" * 41}, "ani", (400, "")), ({"id": 1, "title": " " + "&" * 40}, "ani", (200, "<h1>" + "&amp;" * 40 + "</h1>")),
            ({"id": 1, "title": None}, "ani", (400, "")), ({"id": 1, "title": ["x"]}, "ani", (400, "")), ({"id": 2, "title": ""}, "ani", (400, "")), ({"id": 1, "title": "x"}, "", (404, ""))):
        text = sent if isinstance(sent, str) else json.dumps(sent)
        t.case(f"rename_note({text!r}, {user!r}, {notes})", rename_note, (text, user, notes), expected)


def _squeeze(numbers):
    data, before = bytearray(), 0
    for number in numbers:
        gap, before = number - before, number
        while True:
            gap, piece = divmod(gap, 128)
            data.append(piece + 128 * (gap > 0))
            if not gap:
                break
    return bytes(data)


def _test_in_all(t):
    rng = random.Random(2)
    cases = [[[5, 8, 400]], [[5, 8, 400], [8, 400, 401]], [[1, 2], [3]], [[], [1]], [[0, 128, 16384], [0, 16384]], [[2097151, 2097152], [7, 2097152]]]
    cases += [[sorted(rng.sample(range(600), 250)) for _ in range(3)] for _ in range(3)]
    for lists in cases:
        packed = [_squeeze(numbers) for numbers in lists]
        shown = [list(data) for data in packed]
        t.case(f"in_all of bytes{shown}", in_all, (packed,), sorted(set(lists[0]).intersection(*lists)))
    lists = [sorted(rng.sample(range(3 * 10**6), 300000)) for _ in range(3)]
    t.current = "three words with 300000 texts each"
    got = in_all([_squeeze(numbers) for numbers in lists])
    t.ok(t.current, got == sorted(set(lists[0]).intersection(*lists)), "the result is wrong")


def _test_find(t):
    texts = {"d": "fried rice with egg", "a": "spicy fried rice", "c": "rice and fried egg", "b": "price of ice", "e": "egg fried rice and spicy fried egg", "f": ""}
    for typed, expected in (("rice", "acde"), ("ice", "b"), ("", "abcdef"), ("rice -spicy", "cd"), ('"fried rice"', "ade"), ('"fried rice" -spicy', "d"), ('-"fried rice"', "bcf"), ('-"fried rice" egg', "c"), ('egg "fried rice" -"fried egg"', "d"), ("-rice -ice", "f"), ("pizza", ""), ('"egg" rice', "cde"), ('-"egg" rice -spicy', ""), ('rice "egg" -spicy', "cd"), ("-pizza rice egg", "cde"), ('"egg"', "cde"), ('"rice and" "fried egg"', "ce"), ('"spicy fried egg" -"with egg"', "e"), ('"ice with"', ""), ('"fried rice with egg"', "d")):
        t.case(f"find_texts({texts}, {typed!r})", find_texts, (texts, typed), list(expected))


if __name__ == "__main__":
    _check_all("Checkpoint 13", [
        (clicked, _test_clicked, (), ()),
        (places_on_paper, _test_paper, (), ()),
        (Settings, _test_settings, (), ()),
        (rename_note, _test_rename, (), ("eval",)),
        (in_all, _test_in_all, (), ()),
        (find_texts, _test_find, (), ()),
    ])
