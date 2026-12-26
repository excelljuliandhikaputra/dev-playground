"""
Topic 89 - How a Browser Thinks Exercises (UNSOLVED)
Topik 89 - Latihan Cara Browser Berpikir (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python browser_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python browser_exercises_solved.py --open page.html
       Your own small browser shows a page as text in the terminal. Without a file name it shows an example.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python browser_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python browser_exercises_solved.py --open page.html
       Browser kecil buatanmu menampilkan sebuah halaman sebagai teks di terminal. Tanpa nama file, ia
       menampilkan sebuah contoh.

Rules / Aturan:
    - Only use the standard library, but not html.parser and not urllib. / Hanya pakai library standar, tapi
      bukan html.parser dan bukan urllib.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as browser_exercises_solved.py. / Simpan jawabanmu sebagai browser_exercises_solved.py.
"""

import re
import sys
from pathlib import Path

ALONE = {"br", "hr", "img", "input", "link", "meta"}     # tags that never have content / tag yang tidak pernah punya isi


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def specificity(selector):
    """
    Exercise 1 / Soal 1: Why is my CSS ignored?
    EN: If several CSS rules fit an element, the most specific one wins. Count in the selector: how many ids
        ("#menu"), how many classes (".item"; something like ":hover" also counts here), and how many tag
        names ("a", "h1"). "*" and ">" count nothing. Return a tuple with the three numbers.
    ID: Kalau beberapa aturan CSS cocok dengan sebuah elemen, yang paling spesifik menang. Hitung di dalam
        selector: berapa id ("#menu"), berapa class (".item"; yang seperti ":hover" juga dihitung di sini),
        dan berapa nama tag ("a", "h1"). "*" dan ">" tidak dihitung. Kembalikan tuple berisi ketiga angkanya.
    Example / Contoh: specificity("#menu li.item > a:hover")   -> (1, 2, 2)
    """
    pass


def break_lines(words, space, width):
    """
    Exercise 2 / Soal 2: Where does the next line begin?
    EN: words is a list with the width of every word in pixels, space is the width of a space, width is the
        width of the page. Put as many words as possible on each line, with one space between two words. A
        word that is wider than the page gets its own line. Return the list of the lines, each a list of
        widths.
    ID: words adalah list berisi lebar setiap kata dalam piksel, space adalah lebar sebuah spasi, width adalah
        lebar halaman. Letakkan kata sebanyak mungkin di setiap baris, dengan satu spasi di antara dua kata.
        Kata yang lebih lebar dari halaman mendapat barisnya sendiri. Kembalikan list berisi baris-barisnya,
        masing-masing sebuah list lebar.
    Example / Contoh: break_lines([30, 40, 20, 50], 5, 75)   -> [[30, 40], [20, 50]]
    """
    pass


def stack_blocks(blocks):
    """
    Exercise 3 / Soal 3: The margin that disappears. (margin collapsing)
    EN: Blocks stand under each other in a box. blocks is a list of tuples (height, top margin, bottom
        margin). Between two blocks the margins are NOT added: only the larger one counts. With negative
        margins: if both are negative, only the smaller one counts (-10 and -4 give -10); if one is negative,
        both are added. Above the first and below the last block, the margin counts normally. Return a tuple:
        (list with the place of the upper edge of each block, height of the whole box).
    ID: Blok-blok berdiri di bawah satu sama lain di dalam sebuah kotak. blocks adalah list berisi tuple
        (tinggi, margin atas, margin bawah). Di antara dua blok, margin TIDAK dijumlahkan: hanya yang lebih
        besar yang berlaku. Dengan margin negatif: kalau keduanya negatif, hanya yang lebih kecil yang berlaku
        (-10 dan -4 menjadi -10); kalau salah satunya negatif, keduanya dijumlahkan. Di atas blok pertama dan
        di bawah blok terakhir, margin berlaku biasa. Kembalikan tuple: (list berisi tempat tepi atas setiap
        blok, tinggi seluruh kotak).
    Example / Contoh: stack_blocks([(100, 10, 20), (50, 30, 5)])   -> ([10, 140], 195)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def follow_link(page, link):
    """
    Exercise 4 / Soal 4: Where does href="../img/a.png" lead?
    EN: page is the complete address of the page, like "https://kampus.id/a/b.html?x=1#top". link is what is
        written in the href. Return the complete address:
            with "://" in it:  the link itself            "//cdn.id/x":  "https:" (or "http:", as in page) + link
            "#part":           page without its own "#..." + link
            "?q=2":            page without its "?..." and "#..." + link
            "/x/y":            only the server of the page + link
            otherwise:         the folder of the page (everything up to the last "/" of its path) + link
        In the last two cases, "." and ".." in the path (without "?..." and "#...") must disappear: "." is
        this folder, ".." is the folder above. Above the top folder there is nothing: there, ".." does
        nothing.
    ID: page adalah alamat lengkap halamannya, seperti "https://kampus.id/a/b.html?x=1#top". link adalah yang
        tertulis di href. Kembalikan alamat lengkapnya:
            ada "://" di dalamnya:  link itu sendiri      "//cdn.id/x":  "https:" (atau "http:", seperti di
                                    page) + link
            "#part":           page tanpa "#..." miliknya + link
            "?q=2":            page tanpa "?..." dan "#..." miliknya + link
            "/x/y":            hanya server dari halamannya + link
            selain itu:        folder halamannya (semua sampai "/" terakhir di path-nya) + link
        Di dua kasus terakhir, "." dan ".." di dalam path (tanpa "?..." dan "#...") harus hilang: "." adalah
        folder ini, ".." adalah folder di atasnya. Di atas folder teratas tidak ada apa-apa: di sana ".."
        tidak berpengaruh.
    Example / Contoh: follow_link("https://kampus.id/a/b/c.html?x=1", "../img/./x.png")
        -> "https://kampus.id/a/img/x.png"
    """
    pass


def read_tags(html):
    """
    Exercise 5 / Soal 5: From text to tags. (tokenizer)
    EN: Return a list with one tuple for each part of the page, in order:
            ("open", name, attributes)    for <a href="x.html" hidden>: ("open", "a", {"href": "x.html",
                                          "hidden": ""})
            ("close", name)               for </a>
            ("text", text)                for the text between the tags: without spaces at the ends, and with
                                          one space instead of several spaces or line breaks. Leave out empty
                                          texts.
        Tag names become small letters. Comments (<!-- ... -->, they can contain tags) and <!DOCTYPE ...> are
        left out. Attribute names are small letters, digits, and "-"; values always stand in "..." and can
        contain a >.
    ID: Kembalikan list berisi satu tuple untuk setiap bagian halaman, sesuai urutan:
            ("open", name, attributes)    untuk <a href="x.html" hidden>: ("open", "a", {"href": "x.html",
                                          "hidden": ""})
            ("close", name)               untuk </a>
            ("text", text)                untuk teks di antara tag: tanpa spasi di ujungnya, dan dengan satu
                                          spasi sebagai ganti beberapa spasi atau baris baru. Lewati teks
                                          kosong.
        Nama tag dijadikan huruf kecil. Komentar (<!-- ... -->, bisa berisi tag) dan <!DOCTYPE ...> dilewati.
        Nama atribut terdiri dari huruf kecil, angka, dan "-"; nilainya selalu ada di dalam "..." dan bisa
        berisi >.
    Example / Contoh: read_tags("<P>Hi  <b>you</b>")
        -> [("open", "p", {}), ("text", "Hi"), ("open", "b", {}), ("text", "you"), ("close", "b")]
    """
    pass


def build_tree(tags):
    """
    Exercise 6 / Soal 6: The page is a tree. (DOM)
    EN: tags is a list as in Exercise 5. Return the tree: every element is a tuple (name, list of everything
        in it), a text stays a text, and around everything is ("page", [...]). An element of the set ALONE
        (top of this file) never has content. "close" ends the last opened element with this name, and with it
        all elements that are still open inside. If no element with this name is open, nothing happens. At the
        end, everything is closed.
    ID: tags adalah list seperti di Soal 5. Kembalikan tree-nya: setiap elemen adalah tuple (name, list berisi
        semua di dalamnya), teks tetap teks, dan di sekeliling semuanya ada ("page", [...]). Elemen dari set
        ALONE (bagian atas file ini) tidak pernah punya isi. "close" mengakhiri elemen terakhir yang dibuka
        dengan nama ini, dan dengan itu semua elemen yang masih terbuka di dalamnya. Kalau tidak ada elemen
        terbuka dengan nama ini, tidak terjadi apa-apa. Di akhir, semuanya ditutup.
    Example / Contoh: build_tree([("open", "p", {}), ("text", "Hi"), ("open", "br", {}), ("close", "p")])
        -> ("page", [("p", ["Hi", ("br", [])])])
    """
    pass


def cascade(rules):
    """
    Exercise 7 / Soal 7: Five rules, one color. (the C in CSS)
    EN: rules is a list of tuples (selector, declarations) in the order of the CSS file; all of them fit the
        same element. declarations is a dictionary: property -> value. For every property one value wins:
        first those whose value ends with " !important", then the higher specificity (Exercise 1), then the
        later rule. Return the dictionary property -> value (without " !important"), sorted by property.
    ID: rules adalah list berisi tuple (selector, declarations) sesuai urutan di file CSS; semuanya cocok
        dengan elemen yang sama. declarations adalah dictionary: property -> value. Untuk setiap property,
        satu nilai menang: pertama yang nilainya diakhiri " !important", lalu specificity yang lebih tinggi
        (Soal 1), lalu aturan yang lebih belakang. Kembalikan dictionary property -> value (tanpa "
        !important"), diurutkan menurut property.
    Example / Contoh: cascade([(".big", {"color": "red"}), ("p", {"color": "blue", "top": "1px"})])
        -> {"color": "red", "top": "1px"}
    """
    pass


def place_box(parent, style):
    """
    Exercise 8 / Soal 8: Why isn't my box in the middle? (box model)
    EN: parent is the width of the parent in pixels. style is a dictionary that can contain: "width" (a
        number, a text like "50%", or "auto"), "margin-left" and "margin-right" (a number or "auto"),
        "padding" and "border" (numbers, for each side), and "box-sizing" ("content-box" or "border-box").
        What is missing: "auto" for width, 0 for margins, padding, and border, "content-box" for box-sizing.
            - The whole width: with a number or percent (of parent), width + padding and border on both sides;
              with "border-box", padding and border are already in the width. With "auto", the box takes what
              the margins leave (here "auto" margins are 0).
            - The whole width is never smaller than padding and border on both sides together.
            - If the width isn't "auto" and there is still space left in the parent, the "auto" margins share
              it equally. Without space left, they are 0.
        Return a tuple: (distance between the left edge of the parent and the box, whole width of the box).
    ID: parent adalah lebar induknya dalam piksel. style adalah dictionary yang bisa berisi: "width" (angka,
        teks seperti "50%", atau "auto"), "margin-left" dan "margin-right" (angka atau "auto"), "padding" dan
        "border" (angka, untuk setiap sisi), dan "box-sizing" ("content-box" atau "border-box"). Yang tidak
        ada: "auto" untuk width, 0 untuk margin, padding, dan border, "content-box" untuk box-sizing.
            - Lebar seluruhnya: dengan angka atau persen (dari parent), width + padding dan border di kedua
              sisi; dengan "border-box", padding dan border sudah termasuk di width. Dengan "auto", kotaknya
              mengambil yang disisakan margin (di sini margin "auto" bernilai 0).
            - Lebar seluruhnya tidak pernah lebih kecil dari padding dan border di kedua sisi bersama-sama.
            - Kalau width bukan "auto" dan masih ada tempat tersisa di induknya, margin "auto" membaginya sama
              rata. Tanpa sisa tempat, nilainya 0.
        Kembalikan tuple: (jarak antara tepi kiri induknya dan kotaknya, lebar seluruh kotaknya).
    Example / Contoh: place_box(500, {"width": 200, "padding": 10, "margin-left": "auto", "margin-right":
        "auto"})
        -> (140, 220)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def flex_widths(total, gap, items):
    """
    Exercise 9 / Soal 9 (Challenge): What does "flex: 1" really mean?
    EN: Boxes stand next to each other in a row with the width total, with gap pixels between two of them.
        items is a list of tuples (basis, grow, shrink). First every box gets its basis. free = what is left
        of the row (it can be negative).
            - free > 0: the boxes share it in proportion to grow. (Is the sum of all grow numbers less than 1?
              Then they only share free * this sum.)
            - free < 0: every box gives something back, in proportion to shrink * basis. (If this is 0 for
              all, nothing happens. No box will get smaller than 0 here, and the sum of all shrink numbers is
              0 or at least 1.)
        Return the list of the widths.
    ID: Kotak-kotak berdiri berdampingan di sebuah baris dengan lebar total, dengan jarak gap piksel di antara
        dua kotak. items adalah list berisi tuple (basis, grow, shrink). Pertama setiap kotak mendapat
        basis-nya. free = yang tersisa dari barisnya (bisa negatif).
            - free > 0: kotak-kotak membaginya sebanding dengan grow. (Apakah jumlah semua angka grow kurang
              dari 1? Maka mereka hanya membagi free * jumlah ini.)
            - free < 0: setiap kotak mengembalikan sebagian, sebanding dengan shrink * basis. (Kalau ini 0
              untuk semua, tidak terjadi apa-apa. Di sini tidak ada kotak yang menjadi lebih kecil dari 0, dan
              jumlah semua angka shrink adalah 0 atau minimal 1.)
        Kembalikan list berisi lebarnya.
    Example / Contoh: flex_widths(600, 0, [(100, 1, 1), (100, 3, 1)])   -> [200, 400]
    """
    pass


def fits(selector, path):
    """
    Exercise 10 / Soal 10 (Challenge): Does ".menu > li a" fit this link?
    EN: path is the list of the elements from the top of the page down to the element that is meant, each a
        tuple (tag, id, list of classes); without an id it is "". selector has parts like "li", ".item",
        "#top", "li.item.big", or "*", with a space (somewhere above) or " > " (directly above) between them.
        The last part must fit the last element, and every other part must fit an element above it, in the
        right order. A part fits if everything in it fits: tag, id, and all classes. Return True or False.
        (Careful: the nearest element that fits isn't always the right one.)
    ID: path adalah list berisi elemen dari paling atas halaman sampai elemen yang dimaksud, masing-masing
        tuple (tag, id, list class); tanpa id isinya "". selector punya bagian seperti "li", ".item", "#top",
        "li.item.big", atau "*", dengan spasi (di suatu tempat di atasnya) atau " > " (tepat di atasnya) di
        antaranya. Bagian terakhir harus cocok dengan elemen terakhir, dan setiap bagian lain harus cocok
        dengan elemen di atasnya, dengan urutan yang benar. Sebuah bagian cocok kalau semua di dalamnya cocok:
        tag, id, dan semua class. Kembalikan True atau False. (Hati-hati: elemen terdekat yang cocok tidak
        selalu yang tepat.)
    Example / Contoh: fits("nav > a", [("nav", "", []), ("p", "", []), ("a", "", ["big"])])   -> False,
        fits("nav a.big", ...)
        -> True
    """
    pass


# ---------------------------------------------------------------------------
# --open: your own small browser / browser kecil buatanmu
# ---------------------------------------------------------------------------

EXAMPLE = """<!DOCTYPE html><html><head><title>Kantin Kampus</title></head><body><!-- a secret --><h1>Kantin   Kampus</h1>
<p>Hari ini ada <b>nasi goreng</b>, soto, dan kopi. Kantin buka dari jam tujuh pagi sampai jam lima sore, dan pada hari Jumat hanya sampai jam dua siang.</p>
<ul><li>Lihat <a href="menu/hari-ini.html">menu hari ini</a><li>Kirim <a href="/saran?dari=web">saran</a></ul></body></html>"""


def show_page(html, address):
    links, words = [], []

    def flush():
        if words:
            for line in break_lines([len(word) for word in words], 1, 70):
                print("  " + " ".join(words.pop(0) for _ in line))
            print()

    for kind, value, *more in read_tags(html):
        if kind == "text":
            words.extend(value.split())
        elif value in ("p", "h1", "h2", "h3", "li", "ul", "div", "title", "br"):
            flush()
            words.extend(["*"] if (kind, value) == ("open", "li") else ["##"] if kind == "open" and value[0] == "h" else [])
        if kind == "open" and value == "a":
            links.append(follow_link(address, more[0].get("href", "")))
            words.append(f"[{len(links)}]")
    flush()
    for number, link in enumerate(links, start=1):
        print(f"  [{number}] {link}")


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


def _test_specificity(t):
    for selector, expected in (('#menu li.item > a:hover', (1, 2, 2)), ('p', (0, 0, 1)), ('*', (0, 0, 0)), ('.a.b .c', (0, 3, 0)), ('#a #b', (2, 0, 0)), ('ul > li', (0, 0, 2)), ('main h1.big-title', (0, 1, 2)), ('nav#top.wide a.link:hover', (1, 3, 2)), ('* > *', (0, 0, 0))):
        t.case(f"specificity({selector!r})", specificity, (selector,), expected)


def _test_lines(t):
    for words, space, width, expected in (([30, 40, 20, 50], 5, 75, [[30, 40], [20, 50]]), ([], 5, 100, []), ([50, 50], 0, 100, [[50, 50]]), ([30, 2, 4, 3, 3, 5, 7, 6, 6], 1, 27, [[30], [2, 4, 3, 3, 5], [7, 6, 6]]), ([10, 60, 30, 45], 5, 110, [[10, 60, 30], [45]]), ([9, 1, 1, 3, 12, 3, 4, 6], 1, 20, [[9, 1, 1, 3], [12, 3], [4, 6]]), ([40, 45, 40, 45, 30, 15, 55, 35, 160], 5, 145, [[40, 45, 40], [45, 30, 15], [55, 35], [160]]), ([30, 55, 20, 25, 15, 25, 45, 35, 45], 5, 130, [[30, 55, 20], [25, 15, 25, 45], [35, 45]]), ([12, 12, 7, 1, 4, 11, 11, 8, 12, 10], 1, 25, [[12, 12], [7, 1, 4], [11, 11], [8, 12], [10]]), ([48, 8, 20, 40, 92, 4, 4, 28, 40, 44], 4, 80, [[48, 8], [20, 40], [92], [4, 4, 28], [40], [44]]), ([60, 5, 20, 50, 50, 5, 15, 20], 5, 105, [[60, 5, 20], [50, 50], [5, 15, 20]])):
        t.case(f"break_lines({words}, {space}, {width})", break_lines, (words, space, width), expected)


def _test_blocks(t):
    for blocks, expected in (([(100, 10, 20), (50, 30, 5)], ([10, 140], 195)), ([(10, 0, 0)], ([0], 10)), ([(10, 5, 20), (10, 20, 5), (10, 1, 9)], ([5, 35, 50], 69)), ([(40, 8, -10), (40, -4, 8)], ([8, 38], 86)), ([(40, 8, 30), (40, -12, 8)], ([8, 66], 114)), ([(40, 8, -15), (40, 20, 8)], ([8, 53], 101)), ([(20, -5, 3), (20, 3, -6)], ([-5, 18], 32)), ([(35, 8, -12), (24, 7, -18), (48, 0, 13), (49, -14, 6), (35, 9, 12), (15, -7, 14)], ([8, 38, 44, 91, 149, 189], 218))):
        t.case(f"stack_blocks({blocks})", stack_blocks, (blocks,), expected)


def _test_link(t):
    for page, link, expected in (('https://kampus.id/a/b/c.html?x=1', '../img/./x.png', 'https://kampus.id/a/img/x.png'), ('https://kampus.id/a/b/c.html?x=1#top', 'd.html', 'https://kampus.id/a/b/d.html'), ('https://kampus.id/a/b/c.html?x=1#top', '/x/y', 'https://kampus.id/x/y'), ('https://kampus.id/a/b/c.html?x=1#top', '#part', 'https://kampus.id/a/b/c.html?x=1#part'), ('https://kampus.id/a/b/c.html?x=1#top', '?q=2', 'https://kampus.id/a/b/c.html?q=2'), ('https://kampus.id/a/b/c.html?x=1#top', '//cdn.id/x.js', 'https://cdn.id/x.js'), ('http://a.id/x', '//cdn.id/x.js', 'http://cdn.id/x.js'), ('https://kampus.id/a/b/c.html?x=1#top', 'http://b.id/z', 'http://b.id/z'), ('https://kampus.id/a/b/c.html?x=1#top', '../../../../up.html', 'https://kampus.id/up.html'), ('https://kampus.id/a/b/c.html?x=1#top', './', 'https://kampus.id/a/b/'), ('https://kampus.id/a/b/c.html?x=1#top', '..', 'https://kampus.id/a/'), ('https://kampus.id/a/b/c.html?x=1#top', 'img/../y.html?back=../z#a/../b', 'https://kampus.id/a/b/y.html?back=../z#a/../b'), ('https://kampus.id/', 'a.html', 'https://kampus.id/a.html'), ('https://kampus.id/a/b/c.html?x=1#top', '/x/../y/./z/', 'https://kampus.id/y/z/'), ('https://kampus.id/a/b/c.html?x=1#top', '/go?to=a/../b', 'https://kampus.id/go?to=a/../b'), ('http://localhost:8000/a/b?u=/x/y', 'c', 'http://localhost:8000/a/c'), ('https://kampus.id/a/b/c.html', 'img/.', 'https://kampus.id/a/b/img/')):
        t.case(f"follow_link({page!r}, {link!r})", follow_link, (page, link), expected)


def _test_tags(t):
    for html, expected in (('<P>Hi  <b>you</b>', [('open', 'p', {}), ('text', 'Hi'), ('open', 'b', {}), ('text', 'you'), ('close', 'b')]), ('<!DOCTYPE html>\n<h1 class="big blue" id="t">A\n  B</h1>', [('open', 'h1', {'class': 'big blue', 'id': 't'}), ('text', 'A B'), ('close', 'h1')]), ('<a href="x.html" hidden>go</a><br>', [('open', 'a', {'href': 'x.html', 'hidden': ''}), ('text', 'go'), ('close', 'a'), ('open', 'br', {})]), ('<!-- <b>no</b> > --> yes <!-- a\nb -->!', [('text', 'yes'), ('text', '!')]), ('<img alt="a > b" src="i.png"><INPUT disabled data-x="1">', [('open', 'img', {'alt': 'a > b', 'src': 'i.png'}), ('open', 'input', {'disabled': '', 'data-x': '1'})]), ('plain  text\n', [('text', 'plain text')]), ('', []), ('<ul><li>a</li>\n <li>b</ul>', [('open', 'ul', {}), ('open', 'li', {}), ('text', 'a'), ('close', 'li'), ('open', 'li', {}), ('text', 'b'), ('close', 'ul')]), ('<H2>x</H2>', [('open', 'h2', {}), ('text', 'x'), ('close', 'h2')])):
        t.case(f"read_tags({html!r})", read_tags, (html,), expected)


def _test_tree(t):
    for tags, expected in (([('open', 'p', {}), ('text', 'Hi'), ('open', 'br', {}), ('close', 'p')], ('page', [('p', ['Hi', ('br', [])])])), ([], ('page', [])), ([('open', 'ul', {}), ('open', 'li', {}), ('text', 'a'), ('open', 'li', {}), ('text', 'b'), ('close', 'ul'), ('text', 'c')], ('page', [('ul', [('li', ['a', ('li', ['b'])])]), 'c'])), ([('open', 'b', {}), ('open', 'i', {}), ('text', 'x'), ('close', 'b'), ('text', 'y'), ('close', 'i'), ('text', 'z')], ('page', [('b', [('i', ['x'])]), 'y', 'z'])), ([('close', 'p'), ('text', 'a'), ('open', 'div', {}), ('open', 'div', {}), ('text', 'b'), ('close', 'div'), ('text', 'c'), ('close', 'div'), ('text', 'd')], ('page', ['a', ('div', [('div', ['b']), 'c']), 'd'])), ([('open', 'div', {}), ('open', 'p', {}), ('text', 'a'), ('open', 'div', {}), ('text', 'b'), ('close', 'p'), ('text', 'c'), ('close', 'div'), ('text', 'd'), ('close', 'div'), ('text', 'e')], ('page', [('div', [('p', ['a', ('div', ['b'])]), 'c']), 'd', 'e'])), ([('open', 'p', {}), ('text', 'open'), ('open', 'b', {}), ('text', 'end')], ('page', [('p', ['open', ('b', ['end'])])])), ([('open', 'img', {}), ('close', 'img'), ('text', 'x'), ('open', 'p', {}), ('open', 'br', {}), ('text', 'y'), ('close', 'br'), ('close', 'p')], ('page', [('img', []), 'x', ('p', [('br', []), 'y'])]))):
        t.case(f"build_tree({tags})", build_tree, (tags,), expected)


def _test_cascade(t):
    for rules, expected in (([('.big', {'color': 'red'}), ('p', {'color': 'blue', 'top': '1px'})], {'color': 'red', 'top': '1px'}), ([('p', {'color': 'red'}), ('p', {'color': 'blue'})], {'color': 'blue'}), ([('#x', {'color': 'red'}), ('.big.a', {'color': 'blue'}), ('p.big', {'color': 'green !important'})], {'color': 'green'}), ([('#x', {'color': 'red !important'}), ('p', {'color': 'blue !important'}), ('#x.big', {'color': 'green'})], {'color': 'red'}), ([('html p.a', {'top': '1px', 'left': '2px'}), ('p.a.big', {'top': '3px'}), ('body p.a', {'top': '4px', 'left': '5px'}), ('*', {'z': '9'})], {'left': '5px', 'top': '3px', 'z': '9'}), ([('.a.big', {'m': '1'}), ('html body p', {'m': '2'}), ('*', {'m': '3'})], {'m': '1'}), ([], {}), ([('p', {'color': 'a !important'}), ('p', {'color': 'b !important'}), ('p', {'color': 'c'})], {'color': 'b'})):
        t.case(f"cascade({rules})", cascade, (rules,), expected)


def _test_box(t):
    for parent, style, expected in ((500, {'width': 200, 'padding': 10, 'margin-left': 'auto', 'margin-right': 'auto'}, (140, 220)), (500, {}, (0, 500)), (500, {'padding': 20, 'border': 5, 'margin-left': 30}, (30, 470)), (500, {'width': '50%', 'padding': 10, 'border': 2}, (0, 274)), (500, {'width': '50%', 'padding': 10, 'border': 2, 'box-sizing': 'border-box', 'margin-left': 7}, (7, 250)), (500, {'width': 300, 'margin-left': 'auto', 'margin-right': 40}, (160, 300)), (500, {'width': 300, 'margin-left': 40, 'margin-right': 'auto'}, (40, 300)), (300, {'width': 400, 'margin-left': 'auto', 'margin-right': 'auto'}, (0, 400)), (400, {'margin-left': 'auto', 'margin-right': 50, 'width': 'auto'}, (0, 350)), (400, {'width': 20, 'padding': 30, 'box-sizing': 'border-box', 'margin-left': 'auto', 'margin-right': 'auto'}, (170, 60)), (300, {'width': 280, 'margin-left': 'auto', 'margin-right': 50}, (0, 280)), (50, {'padding': 40, 'margin-left': 10}, (10, 80)), (640, {'width': '12.5%', 'margin-left': 'auto'}, (560, 80)), (500, {'width': 100, 'box-sizing': 'content-box', 'border': 1}, (0, 102))):
        t.case(f"place_box({parent}, {style})", place_box, (parent, style), expected, 0.05)


def _test_flex(t):
    for total, gap, items, expected in ((600, 0, [(100, 1, 1), (100, 3, 1)], [200, 400]), (600, 10, [(100, 1, 1), (100, 1, 1), (200, 0, 1)], [190, 190, 200]), (300, 0, [(200, 0, 1), (200, 1, 1)], [150, 150]), (300, 0, [(100, 1, 1), (300, 1, 1)], [75, 225]), (500, 20, [(100, 0, 1), (100, 0, 1)], [100, 100]), (500, 0, [(100, 0.2, 1), (100, 0.3, 1)], [160, 190]), (300, 0, [(200, 1, 0), (200, 1, 0)], [200, 200]), (300, 10, [(200, 1, 0), (200, 1, 2)], [200, 90]), (400, 0, [(200, 5, 1), (200, 1, 1)], [200, 200]), (700, 5, [(0, 1, 1), (0, 2, 1), (50, 1, 1)], [160, 320, 210]), (320, 0, [(100, 1, 1)], [320]), (400, 10, [(300, 0, 1), (150, 0, 2), (50, 0, 1)], [244.62, 94.61, 40.77])):
        t.case(f"flex_widths({total}, {gap}, {items})", flex_widths, (total, gap, items), expected, 0.05)


def _test_fits(t):
    for selector, path, expected in (('nav > a', [('nav', '', []), ('p', '', []), ('a', '', ['big'])], False), ('nav a.big', [('nav', '', []), ('p', '', []), ('a', '', ['big'])], True), ('.x > p span', [('div', '', ['x']), ('p', '', []), ('div', '', []), ('p', '', []), ('span', '', [])], True), ('.x > p > span', [('div', '', ['x']), ('p', '', []), ('div', '', []), ('p', '', []), ('span', '', [])], False), ('div > p > span', [('div', '', ['x']), ('p', '', []), ('div', '', []), ('p', '', []), ('span', '', [])], True), ('div div span', [('div', '', ['x']), ('p', '', []), ('div', '', []), ('p', '', []), ('span', '', [])], True), ('div div div span', [('div', '', ['x']), ('p', '', []), ('div', '', []), ('p', '', []), ('span', '', [])], False), ('p p span', [('div', '', ['x']), ('p', '', []), ('div', '', []), ('p', '', []), ('span', '', [])], True), ('#m li', [('ul', 'm', []), ('li', '', [])], True), ('#m li', [('ul', 'n', []), ('li', '', [])], False), ('ul#m > li.a.b', [('ul', 'm', []), ('li', '', ['b', 'c', 'a'])], True), ('li.a.b', [('ul', '', []), ('li', '', ['a'])], False), ('*', [('p', '', [])], True), ('* > p', [('p', '', [])], False), ('ul', [('ul', '', []), ('li', '', [])], False), ('li ul', [('ul', '', []), ('li', '', [])], False), ('body * a', [('body', '', []), ('a', '', [])], False), ('body * a', [('body', '', []), ('p', '', []), ('a', '', [])], True), ('.a .a', [('p', '', ['a'])], False), ('section > ul > li a', [('section', '', []), ('ul', '', []), ('li', '', []), ('ul', '', []), ('li', '', []), ('a', '', [])], True), ('section > ul > li > a', [('section', '', []), ('ul', '', []), ('li', '', []), ('ul', '', []), ('li', '', []), ('a', '', [])], False), ('a', [('nav', '', []), ('a', 'a', ['a'])], True), ('em', [('b', '', ['em'])], False)):
        t.case(f"fits({selector!r}, {path})", fits, (selector, path), expected)


if __name__ == "__main__":
    if "--open" in sys.argv:
        files = sys.argv[sys.argv.index("--open") + 1:]
        show_page(Path(files[0]).read_text(encoding="utf-8") if files else EXAMPLE, "https://kantin.example/kampus/index.html")
        raise SystemExit
    _check_all("Topic 89", [
        (specificity, _test_specificity, (), ()),
        (break_lines, _test_lines, (), ()),
        (stack_blocks, _test_blocks, (), ()),
        (follow_link, _test_link, (), ("urljoin", "urllib")),
        (read_tags, _test_tags, (), ("HTMLParser",)),
        (build_tree, _test_tree, (), ()),
        (cascade, _test_cascade, (), ()),
        (place_box, _test_box, (), ()),
        (flex_widths, _test_flex, (), ()),
        (fits, _test_fits, (), ()),
    ])
