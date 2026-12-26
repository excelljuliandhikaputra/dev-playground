"""
Topic 85 - Programs That Make Art Exercises (UNSOLVED)
Topik 85 - Latihan Program yang Membuat Karya (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python art_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python art_exercises_solved.py --draw 7
       Your functions make output_art.html with a plant, a star, a maze, and mountains, and they tell a story.
       Another number makes other pictures. Open the file in your browser.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python art_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python art_exercises_solved.py --draw 7
       Fungsi buatanmu membuat output_art.html berisi tanaman, bintang, labirin, dan pegunungan, lalu
       menceritakan sebuah kisah. Angka lain membuat gambar lain. Buka file-nya di browser.

Rules / Aturan:
    - Only use the standard library, but not the module turtle. / Hanya pakai library standar, tapi bukan
      modul turtle.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as art_exercises_solved.py. / Simpan jawabanmu sebagai art_exercises_solved.py.
"""

import math
import random
import re
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def star_corners(corners, step):
    """
    Exercise 1 / Soal 1: A star without lifting the pen.
    EN: The corners 0, 1, 2, ... lie on a circle. Begin at corner 0 and always go `step` corners further,
        around the circle. Return the list of the corners in the order in which you reach them, until you come
        back to 0 (the last 0 isn't in the list).
    ID: Sudut 0, 1, 2, ... terletak di sebuah lingkaran. Mulai di sudut 0 dan selalu maju `step` sudut,
        mengelilingi lingkaran. Kembalikan list berisi sudut sesuai urutan kamu mencapainya, sampai kamu
        kembali ke 0 (angka 0 terakhir tidak masuk list).
    Example / Contoh: star_corners(5, 2)   -> [0, 2, 4, 1, 3],   star_corners(6, 2)   -> [0, 2, 4]
    """
    pass


def rhythm(beats, steps):
    """
    Exercise 2 / Soal 2: A rhythm from a division.
    EN: Spread the beats over the steps as evenly as possible: beat number k (counted from 0) falls on step k
        * steps / beats, rounded up (also counted from 0). Return a text with one sign per step: x = beat, . =
        silence. There are never more beats than steps, but there can be 0 beats. (Many rhythms of the world
        look like this: 3 beats in 8 steps is one of the best-known ones.)
    ID: Sebarkan ketukan (beats) di langkah-langkahnya (steps) serata mungkin: ketukan nomor k (dihitung dari
        0) jatuh di langkah k * steps / beats, dibulatkan ke atas (juga dihitung dari 0). Kembalikan teks
        dengan satu tanda per langkah: x = ketukan, . = diam. Ketukannya tidak pernah lebih banyak dari
        langkahnya, tapi bisa ada 0 ketukan. (Banyak ritme di dunia terlihat seperti ini: 3 ketukan di 8
        langkah adalah salah satu yang paling terkenal.)
    Example / Contoh: rhythm(3, 8)   -> "x..x..x."
    """
    pass


def kaleidoscope(rows):
    """
    Exercise 3 / Soal 3: Two mirrors.
    EN: rows is a list of texts, a small picture. Put a mirror at its right side, and then a mirror below the
        whole. Return the new list of texts: twice as wide and twice as high.
    ID: rows adalah list berisi teks, sebuah gambar kecil. Letakkan cermin di sisi kanannya, lalu cermin di
        bawah semuanya. Kembalikan list teks yang baru: dua kali lebih lebar dan dua kali lebih tinggi.
    Example / Contoh: kaleidoscope(["ab", "cd"])   -> ["abba", "cddc", "cddc", "abba"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def grow(start, rules, steps):
    """
    Exercise 4 / Soal 4: How a plant grows. (L-system)
    EN: start is a text, rules is a dictionary: sign -> text. In every step, all signs of the text are
        replaced at the same time by their text in rules. A sign that isn't in rules stays. Return the text
        after `steps` steps.
    ID: start adalah teks, rules adalah dictionary: tanda -> teks. Di setiap langkah, semua tanda di teks
        diganti pada saat yang sama dengan teksnya di rules. Tanda yang tidak ada di rules tetap. Kembalikan
        teks setelah `steps` langkah.
    Example / Contoh: grow("A", {"A": "AB", "B": "A"}, 3)   -> "ABAAB"   (A, AB, ABA, ABAAB)
    """
    pass


def draw(commands, angle):
    """
    Exercise 5 / Soal 5: The turtle with a pen.
    EN: A turtle stands at (0, 0) and looks up. It reads the text commands sign by sign:
            F = go 1 step forward and draw a line,   + = turn left by `angle` degrees,   - = turn right by
                                                     `angle` degrees,
            [ = remember the place and the direction,   ] = jump back to what was remembered last (without a
                                                        line) and forget it.
        All other signs do nothing. Return the list of all lines, each as ((x1, y1), (x2, y2)), rounded to 3 places.
    ID: Seekor kura-kura berdiri di (0, 0) dan menghadap ke atas. Ia membaca teks commands tanda demi tanda:
            F = maju 1 langkah dan menggambar garis,   + = belok kiri sebesar `angle` derajat,   - = belok
                                                       kanan sebesar `angle` derajat,
            [ = ingat tempat dan arahnya,   ] = lompat kembali ke yang terakhir diingat (tanpa garis) dan lupakan.
        Semua tanda lain tidak melakukan apa-apa. Kembalikan list berisi semua garis, masing-masing sebagai
        ((x1, y1), (x2, y2)), dibulatkan 3 angka.
    Example / Contoh: draw("F-F", 90)   -> [((0, 0), (0, 1)), ((0, 1), (1, 1))]
    """
    pass


def fit(lines, size):
    """
    Exercise 6 / Soal 6: Onto the page.
    EN: lines is a list of lines like in Exercise 5, in which y goes up. A web page needs numbers from 0 to
        size, and there y goes DOWN from the top edge. Move and enlarge (or shrink) the picture so that its
        longer side fills the whole square. The proportions stay the same, and in the shorter direction the
        picture is in the middle. Return the new list of lines, rounded to 2 places. (There are always two
        points that are different.)
    ID: lines adalah list berisi garis seperti di Soal 5, dengan y ke atas. Halaman web butuh angka dari 0
        sampai size, dan di sana y ke BAWAH dari tepi atas. Geser dan perbesar (atau perkecil) gambarnya
        supaya sisi panjangnya memenuhi seluruh persegi. Proporsinya tetap, dan di arah yang lebih pendek
        gambarnya ada di tengah. Kembalikan list garis yang baru, dibulatkan 2 angka. (Selalu ada dua titik
        yang berbeda.)
    Example / Contoh: fit([((0, 0), (0, 4)), ((0, 4), (2, 4))], 100)   -> [((25, 100), (25, 0)), ((25, 0), (75, 0))]
    """
    pass


def followers(text):
    """
    Exercise 7 / Soal 7: What comes next? (Markov chain)
    EN: Split the text into words at the spaces and new lines. Return a dictionary: word -> list of all words
        that come directly after it, in the order of the text, also repeated ones. The keys are in the order
        in which they appear for the first time. The last word of the text has no follower at this place.
        Capital letters and punctuation marks stay.
    ID: Potong teksnya menjadi kata di spasi dan baris baru. Kembalikan dictionary: kata -> list berisi semua
        kata yang muncul langsung setelahnya, sesuai urutan teks, juga yang berulang. Key-nya sesuai urutan
        kemunculan pertama. Kata terakhir di teks tidak punya pengikut di tempat ini. Huruf besar dan tanda
        baca tetap.
    Example / Contoh: followers("I am here and I am happy")
        -> {"I": ["am", "am"], "am": ["here", "happy"], "here": ["and"], "and": ["I"]}
    """
    pass


def tell(text, rules, rng):
    """
    Exercise 8 / Soal 8: A new story every time.
    EN: text contains gaps like "#animal#". rules is a dictionary: name -> list of texts for this gap; they
        can contain gaps too. Always fill the first gap that is left in the text, with rng.choice(list of this
        gap), exactly one call for each gap, until there is none left. Return the text. (rng is a random
        generator, like random.Random(7). A name consists of letters.)
    ID: text berisi celah seperti "#hewan#". rules adalah dictionary: nama -> list berisi teks untuk celah
        ini; teks itu juga bisa berisi celah. Selalu isi celah pertama yang tersisa di teks, dengan
        rng.choice(list celah ini), tepat satu panggilan untuk setiap celah, sampai tidak ada yang tersisa.
        Kembalikan teksnya. (rng adalah pembuat angka acak, seperti random.Random(7). Sebuah nama terdiri dari
        huruf.)
    Example / Contoh: tell("#who# sleeps.", {"who": ["The #size# cat"], "size": ["tiny"]}, random.Random(1))
        -> "The tiny cat sleeps."
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def mountains(values, x, layers):
    """
    Exercise 9 / Soal 9 (Challenge): Nature isn't smooth. (noise)
    EN: values is a list of random numbers. Imagine a line that has the height values[0] at place 0, values[1]
        at place 1, and so on; after the last value it begins again with the first one. Between two places
        with the heights a and b, the height is a + (b - a) * (3 * t ** 2 - 2 * t ** 3), where t goes from 0
        to 1 on the way. This is layer 1. Layer 2 is twice as fine and half as high: at place x it has half
        the height that layer 1 has at place 2 * x. Layer 3: a quarter of the height of layer 1 at place 4 *
        x. And so on. Return the sum of all layers at place x (0 or larger), rounded to 4 places.
    ID: values adalah list berisi angka acak. Bayangkan garis yang tingginya values[0] di tempat 0, values[1]
        di tempat 1, dan seterusnya; setelah nilai terakhir ia mulai lagi dari yang pertama. Di antara dua
        tempat dengan tinggi a dan b, tingginya adalah a + (b - a) * (3 * t ** 2 - 2 * t ** 3), dengan t
        berjalan dari 0 sampai 1 di sepanjang jalannya. Ini lapisan 1. Lapisan 2 dua kali lebih halus dan
        setengah lebih rendah: di tempat x tingginya setengah dari tinggi lapisan 1 di tempat 2 * x. Lapisan
        3: seperempat dari tinggi lapisan 1 di tempat 4 * x. Dan seterusnya. Kembalikan jumlah semua lapisan
        di tempat x (0 atau lebih besar), dibulatkan 4 angka.
    Example / Contoh: mountains([0, 1], 0.5, 1)   -> 0.5,   mountains([0, 1], 0.5, 2)   -> 1.0
    """
    pass


def maze(width, height, rng):
    """
    Exercise 10 / Soal 10 (Challenge): Get lost.
    EN: Make a random maze with width * height cells. A cell is (x, y), with x from 0 to width - 1 and y from
        0 to height - 1. Between two neighboring cells (left and right, or above and below) there can be a
        door. Return the set of all doors, each as (cell, cell) with the smaller cell first, like ((0, 1), (1,
        1)). From every cell to every other cell there must be exactly one way that doesn't use a door twice.
        Use rng for all random decisions, so that another rng makes another maze. There can be 10,000 cells.
        (Many answers are right.)
    ID: Buat labirin acak dengan width * height sel. Sebuah sel adalah (x, y), dengan x dari 0 sampai width -
        1 dan y dari 0 sampai height - 1. Di antara dua sel yang bertetangga (kiri dan kanan, atau atas dan
        bawah) bisa ada pintu. Kembalikan set berisi semua pintu, masing-masing sebagai (sel, sel) dengan sel
        yang lebih kecil dulu, seperti ((0, 1), (1, 1)). Dari setiap sel ke setiap sel lain harus ada tepat
        satu jalan yang tidak memakai pintu dua kali. Pakai rng untuk semua keputusan acak, supaya rng lain
        membuat labirin lain. Bisa ada 10.000 sel. (Banyak jawaban yang benar.)
    Example / Contoh: maze(2, 1, random.Random(1))   -> {((0, 0), (1, 0))}
    """
    pass


# ---------------------------------------------------------------------------
# --draw NUMBER: output_art.html
# ---------------------------------------------------------------------------

STORY = {
    "opening": ["Di #place#, #hero# menemukan #thing#.", "Malam itu #hero# tidak bisa tidur karena #thing# bersinar di #place#."],
    "place": ["perpustakaan kampus", "stasiun yang kosong", "warung kopi di ujung gang"], "hero": ["seekor kucing #mood#", "penjaga malam", "mahasiswa yang #mood#"],
    "mood": ["penasaran", "mengantuk", "terlalu berani"], "thing": ["laptop tanpa layar", "peta dari tahun 3000", "pintu kecil di dinding"],
    "ending": ["Besoknya semua orang menulis kode sambil tertawa.", "Sejak itu tidak ada lagi yang lupa menyimpan file."]}
DIARY = """hari ini aku belajar python dan hari ini hujan turun lagi . aku membuat kopi lalu aku membuat program kecil .
program kecil itu menggambar bunga dan bunga itu tumbuh lagi . besok aku menggambar kota lalu kota itu hujan ."""
PAGE = """<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Art</title>
<style>body { margin: 24px; background: #faf7f0; color: #222; font-family: sans-serif; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px }
figure { margin: 0; text-align: center }</style>"""


def picture(lines, color, width):
    marks = "".join(f"M{x1} {y1}L{x2} {y2}" for (x1, y1), (x2, y2) in fit(lines, 400))
    return f'<svg viewBox="-10 -10 420 420" role="img"><path d="{marks}" stroke="{color}" stroke-width="{width}" fill="none" stroke-linecap="round"/></svg>'


def make_art(number):
    rng = random.Random(number)
    plant = draw(grow("X", {"X": rng.choice(["F+[[X]-X]-F[-FX]+X", "F[+X][-X]FX", "F[+X]F[-X]+X"]), "F": "FF"}, 5), rng.randrange(18, 30))
    corners = rng.choice([7, 9, 11, 13, 17])
    path = star_corners(corners, corners // 2 - rng.randrange(2)) + [0]
    place = [(math.sin(2 * math.pi * corner / corners), math.cos(2 * math.pi * corner / corners)) for corner in range(corners)]
    star = [(place[one], place[two]) for one, two in zip(path, path[1:])]
    size, doors = 18, maze(18, 18, rng)
    walls = [((x + 1, y), (x + 1, y + 1)) for x in range(size) for y in range(size) if ((x, y), (x + 1, y)) not in doors and (x, y) != (size - 1, 0)]
    walls += [((x, y + 1), (x + 1, y + 1)) for x in range(size) for y in range(size) if ((x, y), (x, y + 1)) not in doors]
    walls += [((0, y), (0, y + 1)) for y in range(size - 1)] + [((x, 0), (x + 1, 0)) for x in range(size)]
    ridges = []
    for ridge in range(3):
        values = [rng.random() for _ in range(16)]
        hills = [(step / 25, 1.6 * mountains(values, step / 25, 6) - 1.5 * ridge) for step in range(151)]
        ridges += zip(hills, hills[1:])
    parts = [("Plant / Tanaman", picture(plant, "#2e7d4f", 1)), ("Star / Bintang", picture(star, "#b3541e", 2)), ("Maze / Labirin", picture(walls, "#2b2d42", 3)),
             ("Mountains / Pegunungan", picture(ridges, "#3d5a80", 2))]
    figures = "".join(f"<figure>{svg}<figcaption>{name}</figcaption></figure>" for name, svg in parts)
    with open("output_art.html", "w", encoding="utf-8") as file:
        file.write(PAGE + figures + "</html>")
    print("Story / kisah  :", tell("#opening# #ending#", STORY, rng))
    chain, words = followers(DIARY), ["hari"]
    while len(words) < 25 and words[-1] in chain:
        words.append(rng.choice(chain[words[-1]]))
    print("Diary / buku harian:", " ".join(words))
    for beats in (3, 5, 7):
        print(f"Rhythm / ritme {beats}: {rhythm(beats, 16)}")
    print(*kaleidoscope(["".join(rng.choice(" .o*") for _ in range(12)) for _ in range(4)]), sep="\n")
    print("Saved / tersimpan: output_art.html")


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


def _test_star(t):
    for corners, step, expected in ((5, 2, [0, 2, 4, 1, 3]), (6, 2, [0, 2, 4]), (7, 3, [0, 3, 6, 2, 5, 1, 4]), (8, 3, [0, 3, 6, 1, 4, 7, 2, 5]), (9, 6, [0, 6, 3]), (3, 1, [0, 1, 2]), (10, 4, [0, 4, 8, 2, 6]), (5, 7, [0, 2, 4, 1, 3]), (12, 12, [0]), (1, 1, [0])):
        t.case(f"star_corners({corners}, {step})", star_corners, (corners, step), expected)


def _test_rhythm(t):
    for beats, steps, expected in ((3, 8, 'x..x..x.'), (5, 8, 'x.x.xx.x'), (4, 16, 'x...x...x...x...'), (0, 5, '.....'), (5, 16, 'x...x..x..x..x..'), (7, 12, 'x.x.x.xx.x.x'), (1, 4, 'x...'), (6, 6, 'xxxxxx'), (5, 13, 'x..x..x.x..x.'), (2, 5, 'x..x.'), (49, 50, 'x.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')):
        t.case(f"rhythm({beats}, {steps})", rhythm, (beats, steps), expected)


def _test_kaleidoscope(t):
    for rows, expected in ((['ab', 'cd'], ['abba', 'cddc', 'cddc', 'abba']), (['x'], ['xx', 'xx']), (['abc'], ['abccba', 'abccba']), (['a', 'b', 'c'], ['aa', 'bb', 'cc', 'cc', 'bb', 'aa']), ([' .o*', 'o  .', '**..'], [' .o**o. ', 'o  ..  o', '**....**', '**....**', 'o  ..  o', ' .o**o. ']), ([], [])):
        t.case(f"kaleidoscope({rows})", kaleidoscope, (rows,), expected)


def _test_grow(t):
    for start, rules, steps, expected in (('A', {'A': 'AB', 'B': 'A'}, 3, 'ABAAB'), ('A', {'A': 'AB', 'B': 'A'}, 0, 'A'), ('F', {'F': 'F+F--F+F'}, 2, 'F+F--F+F+F+F--F+F--F+F--F+F+F+F--F+F'), ('X', {'X': 'F[+X][-X]FX', 'F': 'FF'}, 2, 'FF[+F[+X][-X]FX][-F[+X][-X]FX]FFF[+X][-X]FX'), ('abc', {'b': ''}, 1, 'ac'), ('ab', {'a': 'b', 'b': 'a'}, 3, 'ba'), ('', {'a': 'b'}, 4, ''), ('-A-', {}, 2, '-A-'), ('A', {'A': 'AB', 'B': 'A'}, 12, 'ABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABAABAABABAABAABABAABABAABAABABAABABA')):
        t.case(f"grow({start!r}, {rules}, {steps})", grow, (start, rules, steps), expected)


def _test_draw(t):
    for commands, angle, expected in (('F-F', 90, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (1.0, 1.0))]), ('', 45, []), ('F+F', 30, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (-0.5, 1.866))]), ('F[+F]F', 25, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (-0.423, 1.906)), ((0.0, 1.0), (0.0, 2.0))]), ('F[+F[-F]F]-F', 60, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (-0.866, 1.5)), ((-0.866, 1.5), (-0.866, 2.5)), ((-0.866, 1.5), (-1.732, 2.0)), ((0.0, 1.0), (0.866, 1.5))]), ('XF+Yf-F', 120, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (0.0, 2.0))]), ('--F', 45, [((0.0, 0.0), (1.0, 0.0))]), ('F+F+F+F', 90, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (-1.0, 1.0)), ((-1.0, 1.0), (-1.0, 0.0)), ((-1.0, 0.0), (0.0, 0.0))]), ('[F][+F][++F]', 120, [((0.0, 0.0), (0.0, 1.0)), ((0.0, 0.0), (-0.866, -0.5)), ((0.0, 0.0), (0.866, -0.5))])):
        t.case(f"draw({commands!r}, {angle})", draw, (commands, angle), expected, 0.0011)


def _test_fit(t):
    for lines, size, expected in (([((0, 0), (0, 4)), ((0, 4), (2, 4))], 100, [((25.0, 100.0), (25.0, 0.0)), ((25.0, 0.0), (75.0, 0.0))]), ([((0, 0), (10, 0))], 100, [((0.0, 50.0), (100.0, 50.0))]), ([((-3, -1), (5, 2)), ((5, 2), (1, 7))], 200, [((0.0, 200.0), (200.0, 125.0)), ((200.0, 125.0), (100.0, 0.0))]), ([((100, 100), (300, 200))], 10, [((0.0, 7.5), (10.0, 2.5))]), ([((0.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (-0.423, 1.906)), ((0.0, 1.0), (0.0, 2.0)), ((0.0, 2.0), (0.423, 2.906))], 400, [((200.0, 400.0), (200.0, 262.35)), ((200.0, 262.35), (141.78, 137.65)), ((200.0, 262.35), (200.0, 124.71)), ((200.0, 124.71), (258.22, 0.0))]), ([((0, 0), (1, 1)), ((1, 1), (0.5, 3))], 60, [((20.0, 60.0), (40.0, 40.0)), ((40.0, 40.0), (30.0, 0.0))])):
        t.case(f"fit({lines}, {size})", fit, (lines, size), expected, 0.011)


def _test_followers(t):
    for text, expected in (('I am here and I am happy', {'I': ['am', 'am'], 'am': ['here', 'happy'], 'here': ['and'], 'and': ['I']}), ('', {}), ('one', {}), ('a a a', {'a': ['a', 'a']}), ('The cat. The dog!\nthe cat.  The end', {'The': ['cat.', 'dog!', 'end'], 'cat.': ['The', 'The'], 'dog!': ['the'], 'the': ['cat.']}), ('x y x y z', {'x': ['y', 'y'], 'y': ['x', 'z']})):
        t.case(f"followers({text!r})", followers, (text,), expected)


def _test_tell(t):
    for text, rules, seed, expected in (('#who# sleeps.', {'who': ['The #size# cat'], 'size': ['tiny']}, 1, 'The tiny cat sleeps.'), ('No gaps.', {}, 1, 'No gaps.'), ('#who# eats #food#, #who# eats #food#.', {'who': ['the cat', 'a #mood# robot', '#who# and #who#'], 'mood': ['sad', 'very #mood#', 'tiny'], 'food': ['rice', 'soup']}, 1, 'the cat eats rice, a sad robot eats soup.'), ('#who# eats #food#, #who# eats #food#.', {'who': ['the cat', 'a #mood# robot', '#who# and #who#'], 'mood': ['sad', 'very #mood#', 'tiny'], 'food': ['rice', 'soup']}, 2, 'the cat eats rice, the cat eats soup.'), ('#who# eats #food#, #who# eats #food#.', {'who': ['the cat', 'a #mood# robot', '#who# and #who#'], 'mood': ['sad', 'very #mood#', 'tiny'], 'food': ['rice', 'soup']}, 3, 'the cat eats rice, a tiny robot eats soup.'), ('#who# eats #food#, #who# eats #food#.', {'who': ['the cat', 'a #mood# robot', '#who# and #who#'], 'mood': ['sad', 'very #mood#', 'tiny'], 'food': ['rice', 'soup']}, 8, 'the cat eats soup, a sad robot eats rice.'), ('#food##food#', {'who': ['the cat', 'a #mood# robot', '#who# and #who#'], 'mood': ['sad', 'very #mood#', 'tiny'], 'food': ['rice', 'soup']}, 5, 'soupsoup'), ('#mood# - #who#', {'who': ['the cat', 'a #mood# robot', '#who# and #who#'], 'mood': ['sad', 'very #mood#', 'tiny'], 'food': ['rice', 'soup']}, 11, 'very tiny - a very tiny robot')):
        t.case(f"tell({text!r}, {rules}, random.Random({seed}))", lambda text, rules: tell(text, rules, random.Random(seed)), (text, rules), expected)


def _test_mountains(t):
    for values, x, layers, expected in (([0, 1], 0.5, 1, 0.5), ([0, 1], 0.5, 2, 1.0), ([0, 1], 1, 1, 1.0), ([0.3, 0.9, 0.1, 0.6, 0.45], 0, 1, 0.3), ([0.3, 0.9, 0.1, 0.6, 0.45], 0.25, 1, 0.3937), ([0.3, 0.9, 0.1, 0.6, 0.45], 2.7, 3, 0.957), ([0.3, 0.9, 0.1, 0.6, 0.45], 4.6, 1, 0.3528), ([0.3, 0.9, 0.1, 0.6, 0.45], 13.37, 5, 0.8443), ([0.3, 0.9, 0.1, 0.6, 0.45], 3.1, 0, 0.0), ([0.7], 8.2, 2, 1.05), ([2, -1, 4], 1.9, 4, 4.287)):
        t.case(f"mountains({values}, {x}, {layers})", mountains, (values, x, layers), expected, 0.00011)


def _test_maze(t):
    for width, height, seed in ((2, 1, 1), (1, 1, 1), (1, 6, 2), (3, 3, 3), (7, 4, 4), (12, 12, 5), (100, 100, 6)):
        label = f"maze({width}, {height}, random.Random({seed}))"
        doors = t.call(label, lambda: maze(width, height, random.Random(seed)))
        if not isinstance(doors, set):
            t.fail(label, f"expected a set, got {type(doors).__name__}")
            continue
        cells = {(x, y) for x in range(width) for y in range(height)}
        wrong = next((door for door in doors if not (isinstance(door, tuple) and len(door) == 2 and set(door) <= cells and door[0] < door[1]
                                                     and abs(door[0][0] - door[1][0]) + abs(door[0][1] - door[1][1]) == 1)), None)
        t.ok(label, wrong is None, f"{wrong} isn't a door between two neighbors (smaller cell first)")
        if wrong is not None:
            continue
        beside = {cell: [] for cell in cells}
        for one, two in doors:
            beside[one].append(two)
            beside[two].append(one)
        seen, waiting = {(0, 0)}, [(0, 0)]
        while waiting:
            for cell in beside[waiting.pop()]:
                if cell not in seen:
                    seen.add(cell)
                    waiting.append(cell)
        t.ok(label, seen == cells, f"only {len(seen)} of {len(cells)} cells can be reached from (0, 0)")
        t.ok(label, len(doors) < len(cells), "there are cells with more than one way between them: too many doors / pintunya terlalu banyak")
    label = "maze(12, 12, rng) with different rngs / dengan rng yang berbeda"
    first, again, other = (t.call(label, lambda: maze(12, 12, random.Random(seed))) for seed in (1, 1, 2))
    t.ok(label, first == again, "the same rng must make the same maze: use only rng, not random / rng yang sama harus membuat labirin yang sama")
    t.ok(label, first != other, "another rng must make another maze / rng lain harus membuat labirin lain")


if __name__ == "__main__":
    if "--draw" in sys.argv:
        make_art(int((sys.argv[sys.argv.index("--draw") + 1:] or ["7"])[0]))
        raise SystemExit
    _check_all("Topic 85", [
        (star_corners, _test_star, (), ()),
        (rhythm, _test_rhythm, (), ()),
        (kaleidoscope, _test_kaleidoscope, (), ()),
        (grow, _test_grow, (), ()),
        (draw, _test_draw, (), ()),
        (fit, _test_fit, (), ()),
        (followers, _test_followers, (), ()),
        (tell, _test_tell, (), ()),
        (mountains, _test_mountains, (), ()),
        (maze, _test_maze, (), ()),
    ])
