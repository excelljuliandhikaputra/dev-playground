"""
Checkpoint 14 - Databases, Maps, Many Computers & People (UNSOLVED)
Checkpoint 14 - Database, Peta, Banyak Komputer & Manusia (BELUM DIKERJAKAN)
=============================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 69-72 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_14_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 69-72. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_14_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_14_solved.py. / Simpan jawabanmu sebagai checkpoint_14_solved.py.
"""

import math
from html.parser import HTMLParser


def run_report(track):
    """
    Task 1 / Soal 1
    EN: A sports watch saves a list of tuples (lat, lon, seconds) while you run, sorted by time, never the
        same time twice. Between tall buildings, GPS jumps: a point is wrong if you would have needed more
        than 12 meters per second to get there from the last right point. The first point is always right.
        Ignore all wrong points, and return a tuple: the length of the run in whole meters (rounded at the
        end), and the highest speed between two neighboring right points in meters per second, rounded to 1
        decimal. With fewer than 2 right points, return (0, 0). The earth is a ball with a radius of 6371 km.
    ID: Sebuah jam olahraga menyimpan list berisi tuple (lat, lon, seconds) saat kamu berlari, terurut menurut
        waktu, tidak pernah ada waktu yang sama dua kali. Di antara gedung tinggi, GPS meloncat: sebuah titik
        salah kalau kamu butuh lebih dari 12 meter per detik untuk sampai ke sana dari titik benar terakhir.
        Titik pertama selalu benar. Abaikan semua titik yang salah, dan kembalikan tuple: panjang larinya
        dalam meter bulat (dibulatkan di akhir), dan kecepatan tertinggi di antara dua titik benar yang
        bertetangga dalam meter per detik, dibulatkan 1 desimal. Kalau ada kurang dari 2 titik benar,
        kembalikan (0, 0). Bumi adalah bola dengan jari-jari 6371 km.
    """
    pass


def sync(copies):
    """
    Task 2 / Soal 2
    EN: Your notes are on several devices, and each device could change them while it was offline. copies is a
        dict: device -> its notes. The notes are a dict: title -> (time, text). If a note was deleted, its
        text is None. For every title, the entry with the largest time is right (different entries of a title
        never have the same time). Return a tuple with two dicts:
            1. title -> text of all notes that exist now, sorted by title
            2. device -> sorted list of the titles for which this device doesn't have the right entry yet
               (deleted notes, too). Every device is in it, in the order of copies.
    ID: Catatanmu ada di beberapa perangkat, dan setiap perangkat bisa mengubahnya saat offline. copies adalah
        dict: perangkat -> catatannya. Catatannya berupa dict: judul -> (waktu, teks). Kalau sebuah catatan
        dihapus, teksnya None. Untuk setiap judul, entri dengan waktu terbesar yang benar (entri berbeda dari
        satu judul tidak pernah punya waktu yang sama). Kembalikan tuple berisi dua dict:
            1. judul -> teks dari semua catatan yang ada sekarang, terurut menurut judul
            2. perangkat -> list terurut berisi judul yang entri benarnya belum dimiliki perangkat ini
               (termasuk catatan yang dihapus). Setiap perangkat ada di dalamnya, sesuai urutan copies.
    """
    pass


def between(read_page, root, low, high):
    """
    Task 3 / Soal 3
    EN: The index of a database is a tree of pages on a slow disk. read_page(number) reads one page, and root
        is the number of the first one. A page is one of these tuples:
            ("inner", keys, children)   children are page numbers, one more than keys. Everything smaller than
                                        keys[0] is below children[0], everything from keys[0] on but smaller
                                        than keys[1] is below children[1], and so on. Below the last child is
                                        everything from the last key on.
            ("leaf", entries, after)    entries is a sorted list of tuples (key, value), and after is the
                                        number of the leaf with the next larger keys, or None
        Return a list of the values of all keys from low to high (both included), sorted by key. Read as few
        pages as possible: go down to the first leaf that you need, then from leaf to leaf, and stop as soon
        as you see a key that is too large.
    ID: Indeks sebuah database adalah pohon berisi halaman di disk yang lambat. read_page(number) membaca satu
        halaman, dan root adalah nomor halaman pertama. Sebuah halaman adalah salah satu dari tuple ini:
            ("inner", keys, children)   children adalah nomor halaman, satu lebih banyak dari keys. Semua yang
                                        lebih kecil dari keys[0] ada di bawah children[0], semua mulai dari
                                        keys[0] tapi lebih kecil dari keys[1] ada di bawah children[1], dan
                                        seterusnya. Di bawah anak terakhir ada semua mulai dari key terakhir.
            ("leaf", entries, after)    entries adalah list terurut berisi tuple (key, value), dan after
                                        adalah nomor leaf dengan key yang lebih besar berikutnya, atau None
        Kembalikan list berisi nilai semua key dari low sampai high (keduanya termasuk), terurut menurut key.
        Baca sesedikit mungkin halaman: turun ke leaf pertama yang kamu butuhkan, lalu dari leaf ke leaf, dan
        berhenti begitu kamu melihat key yang terlalu besar.
    """
    pass


def contents(page):
    """
    Task 4 / Soal 4
    EN: Blind people often jump from heading to heading to find out what is on a page. page is the HTML text
        of a page. Return a list with one text for every heading (h1 to h6), in the order of the page: 2
        spaces for every level below h1 (h2 gets 2, h3 gets 4), then what can be read in it:
            - all text inside of it, also inside of other tags in it, and the alt text of images
            - with one space instead of several spaces or line breaks, and none at the beginning and the end
            - nothing from tags with the attribute hidden and from everything inside of them
        Leave out headings without anything to read. All tags get closed, only <img> doesn't.
    ID: Orang tunanetra sering melompat dari heading ke heading untuk mengetahui isi sebuah halaman. page
        adalah teks HTML dari sebuah halaman. Kembalikan list berisi satu teks untuk setiap heading (h1 sampai
        h6), sesuai urutan di halaman: 2 spasi untuk setiap tingkat di bawah h1 (h2 dapat 2, h3 dapat 4), lalu
        yang bisa dibaca di dalamnya:
            - semua teks di dalamnya, juga di dalam tag lain di dalamnya, dan teks alt dari gambar
            - dengan satu spasi sebagai ganti beberapa spasi atau baris baru, dan tanpa spasi di awal dan akhir
            - tidak ada yang berasal dari tag dengan atribut hidden dan dari semua yang ada di dalamnya
        Lewati heading tanpa apa pun yang bisa dibaca. Semua tag ditutup, hanya <img> yang tidak.
    Example / Contoh: contents("<h1>My <b>shop</b></h1><p>Hi</p><h2>Prices</h2>")   -> ["My shop", "  Prices"]
    """
    pass


def safe_entries(terms, stored, now):
    """
    Task 5 / Soal 5
    EN: The leader of a group of servers sends its log to the others. An entry may only be used when it is
        safe, because then it can't get lost any more. terms is a list with the term of every entry of the
        leader's log (it never goes down), stored is a list with one number for each of the other servers: how
        many entries, from the beginning, it has already saved. now is the term of the leader. An entry is
        safe if
            - more than half of all servers have saved it (the leader has saved all of its entries, and it
              counts, too), and the entry is from the term now,
            - or if a later entry is safe.
        Return how many entries are safe.
    ID: Pemimpin sekelompok server mengirim log-nya ke yang lain. Sebuah entri hanya boleh dipakai kalau sudah
        aman, karena setelah itu tidak bisa hilang lagi. terms adalah list berisi term dari setiap entri di
        log pemimpin (tidak pernah turun), stored adalah list berisi satu angka untuk setiap server lainnya:
        berapa banyak entri, dari awal, yang sudah disimpannya. now adalah term pemimpinnya. Sebuah entri aman
        kalau
            - lebih dari setengah semua server sudah menyimpannya (pemimpinnya sudah menyimpan semua entrinya,
              dan ikut dihitung), dan entrinya dari term now,
            - atau kalau entri setelahnya aman.
        Kembalikan berapa banyak entri yang aman.
    Example / Contoh: safe_entries([1, 1, 2, 2], [3, 1, 4, 0], 2)   -> 3
    """
    pass


def split_pages(items, height):
    """
    Task 6 / Soal 6
    EN: A program makes a book. items is a list of tuples (lines, heading): how many lines the item needs, and
        True for a heading, False for a paragraph. Put them on pages with `height` lines each, in the same
        order, without cutting an item. A heading must not be the last item of a page, unless it is the last
        item of the book. Every page except the last one costs (free lines) ** 2, and you want the smallest
        sum. Return a list with the number of items on every page. If several ways are equally good, any of
        them is right. There is always a way. There can be 3000 items.
    ID: Sebuah program membuat buku. items adalah list berisi tuple (lines, heading): berapa baris yang
        dibutuhkan, dan True untuk heading, False untuk paragraf. Masukkan ke halaman dengan masing-masing
        `height` baris, dengan urutan yang sama, tanpa memotong sebuah item. Heading tidak boleh menjadi item
        terakhir di sebuah halaman, kecuali kalau itu item terakhir di bukunya. Setiap halaman kecuali yang
        terakhir punya biaya (baris kosong) ** 2, dan kamu mau jumlah terkecil. Kembalikan list berisi jumlah
        item di setiap halaman. Kalau beberapa cara sama baiknya, semuanya benar. Selalu ada cara. Bisa ada
        3000 item.
    Example / Contoh: split_pages([(4, False), (4, False), (1, True), (6, False), (3, False)], 10)   -> [2, 3]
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


def _test_run(t):
    start = (-7.2575, 112.7521, 0)
    run = [start, (-7.2572, 112.7523, 10), (-7.2568, 112.7526, 20), (-7.2650, 112.7600, 25), (-7.2563, 112.7530, 32), (-7.2560, 112.7534, 40), (-7.1, 112.7, 41), (-7.1001, 112.7001, 42), (-7.2555, 112.7535, 50)]
    for track, expected in ((run, (278, 6.9)), (run[:2], (40, 4.0)), ([], (0, 0)), ([start], (0, 0)), ([start, (-8, 112, 5)], (0, 0)), ([start, (*start[:2], 60)], (0, 0)),
                            ([(0, 179.9999, 0), (0, -179.9999, 4), (0.0001, -179.9998, 9)], (38, 5.6)), ([(60, 10, 0), (60, 10.001, 6), (60, 10.0032, 16), (60, 10.0032, 20), (60.0001, 10.0032, 21)], (189, 11.1))):
        t.case(f"run_report({track})", run_report, (track,), expected)


def _test_sync(t):
    laptop, phone, pc = {"todo": (5, "buy tea"), "ideas": (2, "app"), "old": (1, "x")}, {"todo": (7, "buy milk"), "old": (4, None), "trip": (3, "Bali")}, {"ideas": (6, ""), "trip": (3, "Bali")}
    for copies, exist, missing in (
            ({"laptop": laptop, "phone": phone, "pc": pc}, {"ideas": "", "todo": "buy milk", "trip": "Bali"}, {"laptop": ["ideas", "old", "todo", "trip"], "phone": ["ideas"], "pc": ["old", "todo"]}),
            ({"pc": pc, "laptop": laptop}, {"ideas": "", "old": "x", "todo": "buy tea", "trip": "Bali"}, {"pc": ["old", "todo"], "laptop": ["ideas", "trip"]}),
            ({"phone": phone}, {"todo": "buy milk", "trip": "Bali"}, {"phone": []}), ({"new": {}, "phone": phone}, {"todo": "buy milk", "trip": "Bali"}, {"new": ["old", "todo", "trip"], "phone": []}),
            ({"b": {"n": (9, None)}, "a": {"n": (10, "back again")}, "c": {"n": (8, "first")}}, {"n": "back again"}, {"b": ["n"], "a": [], "c": ["n"]}), ({}, {}, {}), ({"a": {}}, {}, {"a": []})):
        t.case(f"sync({copies})", sync, (copies,), (exist, missing))


def _test_between(t):
    pages = {7: ("inner", [40, 80], [2, 9, 4]), 2: ("inner", [10, 25], [11, 12, 13]), 9: ("inner", [60], [14, 15]), 4: ("inner", [95], [16, 17]),
             11: ("leaf", [(1, "a"), (4, "b"), (9, "c")], 12), 12: ("leaf", [(10, "d"), (17, "e")], 13), 13: ("leaf", [(25, "f"), (31, "g"), (39, "h")], 14), 14: ("leaf", [(40, "i"), (52, "j")], 15),
             15: ("leaf", [(60, "k"), (61, "l"), (79, "m")], 16), 16: ("leaf", [(80, "n"), (90, "o")], 17), 17: ("leaf", [(95, "p"), (99, "q")], None), 30: ("leaf", [(5, "only")], None), 31: ("leaf", [], None)}
    for root, low, high, expected, most in ((7, 10, 31, "defg", 4), (7, 0, 200, "abcdefghijklmnopq", 9), (7, 40, 40, "i", 3), (7, 26, 30, "", 3), (7, 39, 60, "hijk", 5), (7, 5, 9, "c", 4), (7, 81, 94, "o", 4), (7, 99, 150, "q", 3), (7, 100, 150, "", 3), (7, -5, 0, "", 3), (7, 25, 25, "f", 3), (7, 24, 24, "", 4), (7, 79, 80, "mn", 4), (30, 1, 9, ["only"], 1), (30, 6, 9, "", 1), (31, 1, 9, "", 1)):
        label, read = f"between(read_page, {root}, {low}, {high})", []

        def read_page(number):
            read.append(number)
            return pages[number]
        t.case(label + f" with the pages {pages}", between, (read_page, root, low, high), list(expected))
        t.ok(label, len(read) <= most, f"{most} pages are enough, but you read {len(read)}: {read}")


def _test_contents(t):
    for page, expected in (
            ("<h1>My <b>shop</b></h1><p>Hi</p><h2>Prices</h2>", ["My shop", "  Prices"]), ("", []), ("<p>no headings</p>", []), ("<h3>\n  A\n  <i>big</i>   day </h3>", ["    A big day"]),
            ('<h1><img src="x.png" alt="Logo"> News</h1>\n<h2><img src="y.png"></h2>\n<h2><img src="z.png" alt=""> B</h2>', ["Logo News", "  B"]),
            ("<div hidden><h1>A</h1><div><h2>B</h2></div></div><h2>C</h2>", ["  C"]), ("<h1>Open <span hidden>secret <b>very</b> secret</span>today</h1>", ["Open today"]), ('<h1 hidden="">A</h1><h1>B</h1>', ["B"]),
            ('<h2>A <img src="a.png" alt="cat" hidden> B</h2><h6>C</h6>', ["  A B", "          C"]), ("<header>Top</header><h1></h1><h4>Fish &amp; Chips</h4><hr2>x</hr2>", ["      Fish & Chips"]),
            ("<section hidden><section>x</section><h1>A</h1></section><h1>B<em> C</em></h1><p hidden>z</p><h2>D</h2>", ["B C", "  D"]), ("<h1>un<b>believ</b>able</h1> after <h1>next</h1>", ["unbelievable", "next"])):
        t.case(f"contents({page!r})", contents, (page,), expected)


def _test_safe(t):
    for terms, stored, now, expected in (([1, 1, 2, 2], [3, 1, 4, 0], 2, 3), ([1, 1, 2, 2], [2, 2, 2, 2], 2, 0), ([1, 1, 2, 2], [3, 3, 0, 0], 2, 3), ([1, 1, 2, 2], [3, 0, 0, 0], 2, 0), ([1, 1], [2, 2], 2, 0), ([], [0, 0], 1, 0), ([3], [], 3, 1), ([3], [], 4, 0), ([1, 1, 1], [3, 0], 1, 3), ([1, 1, 1], [1, 0], 1, 1), ([2, 2, 2], [2, 2, 1], 2, 2), ([2, 2, 2], [3, 1, 1], 2, 1), ([1, 3, 3, 4, 4, 4], [6, 5, 3, 2, 6, 4], 4, 5), ([1, 3, 3, 4, 4, 4], [6, 3, 3, 3, 3, 6], 4, 0), ([1, 3, 3, 4, 4, 4], [4, 4, 4, 0, 0, 0], 4, 4), ([5, 5, 5, 5], [4, 3, 2, 1], 5, 3)):
        t.case(f"safe_entries({terms}, {stored}, {now})", safe_entries, (terms, stored, now), expected)


def _test_pages(t):
    def book(count, most, step):
        return [(1 + number % 2, True) if number % step == 0 else (1 + (number * number * 7 + 3 * number) % most, False) for number in range(count)]
    for items, height, smallest in (([(4, False), (4, False), (1, True), (6, False), (3, False)], 10, 4), ([], 10, 0), ([(3, False)], 5, 0), ([(3, True)], 5, 0), ([(5, False), (2, True), (3, False), (5, False), (1, True)], 7, 8), ([(6, False), (4, False), (4, False), (9, False)], 10, 20), (book(12, 9, 4), 15, 13), (book(25, 13, 5), 20, 347), (book(30, 6, 3), 12, 5), (book(40, 9, 5), 20, 92), (book(60, 11, 7), 30, 37), (book(3000, 17, 6), 45, 28199), (book(3000, 7, 5), 60, 1547)):
        label = f"split_pages({items}, {height})" if len(items) < 50 else f"a book with {len(items)} items, {height} lines on a page"
        got = t.call(label, split_pages, items, height)
        good = isinstance(got, list) and all(type(count) is int and count > 0 for count in got) and sum(got) == len(items)
        t.ok(label, good, f"expected a list of positive numbers with the sum {len(items)}, got {str(got)[:200]}")
        if t.problem:
            return
        cost = first = 0
        for count in got:
            page, first = items[first:first + count], first + count
            free = height - sum(lines for lines, _ in page)
            t.ok(label, free >= 0, f"a page has {height} lines, but the items {page} need {height - free}")
            t.ok(label, first == len(items) or not page[-1][1], f"a heading is the last item of the page {page}")
            cost += free ** 2 if first < len(items) else 0
        t.ok(label, cost == smallest, f"the cost of {str(got)[:200]} is {cost}, but {smallest} is possible")


if __name__ == "__main__":
    _check_all("Checkpoint 14", [
        (run_report, _test_run, (), ()),
        (sync, _test_sync, (), ()),
        (between, _test_between, (), ()),
        (contents, _test_contents, (), ()),
        (safe_entries, _test_safe, (), ()),
        (split_pages, _test_pages, (), ()),
    ])
