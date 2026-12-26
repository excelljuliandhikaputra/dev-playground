"""
Topic 72 - Programs for People Exercises (UNSOLVED)
Topik 72 - Latihan Program untuk Manusia (BELUM DIKERJAKAN)
===========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python people_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python people_exercises_solved.py --check FILE.html
       It looks for problems in a real web page with your Exercise 9.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python people_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python people_exercises_solved.py --check FILE.html
       Ini mencari masalah di halaman web sungguhan dengan Soal 9 buatanmu.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Decimal numbers may be off by a tiny bit. / Angka desimal boleh meleset sedikit sekali.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as people_exercises_solved.py. / Simpan jawabanmu sebagai people_exercises_solved.py.
"""

import itertools
import math
import random
import sys
from html.parser import HTMLParser
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def contrast(one, two):
    """
    Exercise 1 / Soal 1: Light gray on white looks nice, but who can read it? (contrast)
    EN: one and two are colors like "#1a2b3c": two hexadecimal digits each for red, green, and blue (00 to
        ff). Return the contrast between text and background, rounded to 2 decimals:
            1. Divide each of the three numbers by 255. If the result c is at most 0.04045, take c / 12.92,
               else ((c + 0.055) / 1.055) ** 2.4.
            2. brightness = 0.2126 * red + 0.7152 * green + 0.0722 * blue
            3. contrast = (brightness of the lighter color + 0.05) / (brightness of the darker color + 0.05)
        The rules for accessible web pages (WCAG) ask for at least 4.5 for normal text.
    ID: one dan two adalah warna seperti "#1a2b3c": masing-masing dua digit heksadesimal untuk merah, hijau,
        dan biru (00 sampai ff). Kembalikan kontras antara teks dan latarnya, dibulatkan 2 desimal:
            1. Bagi masing-masing dari ketiga angka dengan 255. Kalau hasilnya c paling banyak 0.04045, ambil
               c / 12.92, kalau tidak ((c + 0.055) / 1.055) ** 2.4.
            2. brightness = 0.2126 * merah + 0.7152 * hijau + 0.0722 * biru
            3. kontras = (brightness warna yang lebih terang + 0.05) / (brightness warna yang lebih gelap + 0.05)
        Aturan halaman web yang ramah untuk semua orang (WCAG) meminta minimal 4.5 untuk teks biasa.
    Example / Contoh: contrast("#777777", "#ffffff")   -> 4.48
    """
    pass


def usability(people):
    """
    Exercise 2 / Soal 2: Ten questions, one number (System Usability Scale).
    EN: Everybody who tried your app answered 10 questions with 1 (no) to 5 (yes). Questions 1, 3, 5, 7, 9 are
        nice ("easy to use"), questions 2, 4, 6, 8, 10 are not ("too complicated"). people is a list with one
        list of 10 answers for every person. The points of one person: for the nice questions answer - 1, for
        the others 5 - answer, and the sum times 2.5. Return the average of all people. (68 is usual for real
        programs.)
    ID: Semua orang yang mencoba aplikasimu menjawab 10 pertanyaan dengan 1 (tidak) sampai 5 (ya). Pertanyaan
        1, 3, 5, 7, 9 itu positif ("mudah dipakai"), pertanyaan 2, 4, 6, 8, 10 negatif ("terlalu rumit").
        people adalah list berisi satu list dengan 10 jawaban untuk setiap orang. Poin satu orang: untuk
        pertanyaan positif jawaban - 1, untuk yang lain 5 - jawaban, lalu jumlahnya dikali 2.5. Kembalikan
        rata-rata semua orang. (68 itu biasa untuk program sungguhan.)
    Example / Contoh: usability([[5, 1, 5, 1, 5, 1, 5, 1, 5, 1], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3]])   -> 75.0
    """
    pass


SECONDS = {"K": 0.28, "P": 1.1, "B": 0.1, "H": 0.4, "M": 1.35}


def task_time(steps):
    """
    Exercise 3 / Soal 3: How long does it take, before anybody has built it? (keystroke-level model)
    EN: steps describes what an experienced person does: K = press a key, P = point with the mouse, B = press
        or release the mouse button, H = move the hand between mouse and keyboard, M = think. The parts have
        spaces between them, and a number in front says how often: "M P 2B H 12K". Return the time in seconds,
        with the values of SECONDS. For any other letter, raise a ValueError.
    ID: steps menjelaskan apa yang dilakukan orang yang sudah berpengalaman: K = menekan tombol keyboard, P =
        menunjuk dengan mouse, B = menekan atau melepas tombol mouse, H = memindahkan tangan antara mouse dan
        keyboard, M = berpikir. Bagian-bagiannya dipisah spasi, dan angka di depannya mengatakan berapa kali:
        "M P 2B H 12K". Kembalikan waktunya dalam detik, dengan nilai dari SECONDS. Untuk huruf lain, raise
        ValueError.
    Example / Contoh: task_time("M P 2B")   -> 2.65
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def ago(seconds):
    """
    Exercise 4 / Soal 4: Nobody wants to read "7384 seconds ago".
    EN: Return a text for people: less than 60 seconds -> "just now" (also for a negative number, because the
        clocks of two computers are never the same). Less than an hour -> "5 minutes ago". Less than a day ->
        "3 hours ago". Otherwise -> "12 days ago". Always round down, and with exactly 1, the word has no s:
        "1 hour ago".
    ID: Kembalikan teks untuk manusia: kurang dari 60 detik -> "just now" (juga untuk angka negatif, karena
        jam dua komputer tidak pernah sama). Kurang dari satu jam -> "5 minutes ago". Kurang dari satu hari ->
        "3 hours ago". Selain itu -> "12 days ago". Selalu bulatkan ke bawah, dan kalau tepat 1, katanya tanpa
        s: "1 hour ago".
    """
    pass


def reading_level(text):
    """
    Exercise 5 / Soal 5: Is my text too hard? (LIX)
    EN: LIX works for many languages, because it only counts:
            words / sentences + 100 * long words / words
        Words have spaces or line breaks between them. A sentence ends with a word that has . ! or ? at its
        end; if the text goes on after the last one, this rest is one more sentence. A long word has more than
        6 letters, without the signs . , ! ? : ; at its beginning or end. Return it rounded to 1 decimal, and
        0 for a text without words. (Below 30 is easy, above 50 is hard.)
    ID: LIX bisa dipakai untuk banyak bahasa, karena hanya menghitung:
            jumlah kata / jumlah kalimat + 100 * jumlah kata panjang / jumlah kata
        Kata dipisah oleh spasi atau baris baru. Sebuah kalimat berakhir dengan kata yang punya . ! atau ? di
        akhirnya; kalau teksnya masih berlanjut setelah yang terakhir, sisanya dihitung satu kalimat lagi.
        Kata panjang punya lebih dari 6 huruf, tanpa tanda . , ! ? : ; di awal atau akhirnya. Kembalikan
        hasilnya dibulatkan 1 desimal, dan 0 untuk teks tanpa kata. (Di bawah 30 mudah, di atas 50 sulit.)
    Example / Contoh: reading_level("Klik tombol ini. Pembayaran dibatalkan!")   -> 42.5
    """
    pass


def pointing_law(trials):
    """
    Exercise 6 / Soal 6: Big and close buttons are faster. How much? (Fitts's law)
    EN: trials is a list of tuples (distance, width, seconds): how long somebody needed to click on a button
        that is `width` pixels wide and `distance` pixels away. Fitts found: seconds = a + b * difficulty,
        with difficulty = log2(distance / width + 1). Find the line that fits best (least squares) and return
        the tuple (a, b):
            b = sum of (difficulty - average difficulty) * (seconds - average seconds) / sum of (difficulty -
            average difficulty) ** 2
            a = average seconds - b * average difficulty
    ID: trials adalah list berisi tuple (distance, width, seconds): berapa lama seseorang butuh untuk
        mengeklik tombol yang lebarnya `width` piksel dan jaraknya `distance` piksel. Fitts menemukan: seconds
        = a + b * difficulty, dengan difficulty = log2(distance / width + 1). Cari garis yang paling cocok
        (least squares) dan kembalikan tuple (a, b):
            b = jumlah dari (difficulty - rata-rata difficulty) * (seconds - rata-rata seconds) / jumlah dari
            (difficulty - rata-rata difficulty) ** 2
            a = rata-rata seconds - b * rata-rata difficulty
    Example / Contoh: pointing_law([(100, 100, 0.5), (300, 100, 0.8), (700, 100, 1.1)])   -> (0.2, 0.3)
    """
    pass


def tab_order(widgets):
    """
    Exercise 7 / Soal 7: Where does the Tab key go next? (reading order)
    EN: Many people use a page only with the keyboard. widgets is a list of tuples (name, left, top, height)
        in pixels; top is 0 at the top of the page and grows downwards. Return a list of the names in reading
        order:
            1. Take the widget that is the highest on the page (the smallest top; with the same top, the one
               with the smallest left).
            2. Its row: all widgets left over whose top is above the middle of this widget, so smaller than
               top + height / 2. It is part of its row, too.
            3. Add this row to the result from left to right, and go on with the widgets that are left over.
        No two widgets of a row have the same left.
    ID: Banyak orang memakai halaman hanya dengan keyboard. widgets adalah list berisi tuple (name, left, top,
        height) dalam piksel; top bernilai 0 di bagian atas halaman dan makin besar ke bawah. Kembalikan list
        berisi namanya sesuai urutan membaca:
            1. Ambil widget yang paling atas di halaman (top terkecil; kalau top-nya sama, yang left-nya terkecil).
            2. Barisnya: semua widget yang tersisa yang top-nya di atas tengah widget ini, jadi lebih kecil
               dari top + height / 2. Widget itu sendiri juga termasuk barisnya.
            3. Tambahkan baris ini ke hasil dari kiri ke kanan, lalu lanjutkan dengan widget yang tersisa.
        Tidak ada dua widget di satu baris yang punya left yang sama.
    Example / Contoh: tab_order([("ok", 200, 12, 20), ("name", 0, 10, 20), ("help", 0, 50, 20)])
        -> ["name", "ok", "help"]
    """
    pass


def build_menu(sortings, count):
    """
    Exercise 8 / Soal 8: Let the users make your menu (card sorting).
    EN: Every person got the same cards (names of pages) and put them into groups that make sense to them.
        sortings is a list with one entry for each person: a list of groups, each group a list of cards. Make
        a menu with `count` groups:
            1. The closeness of two cards is the number of people who put them into the same group.
            2. At first, every card is a group of its own.
            3. The closeness of two groups is the average closeness of all pairs with one card from each. Join
               the two closest groups, until only `count` are left. There is never a tie.
        Return a sorted list of sorted lists.
    ID: Setiap orang mendapat kartu yang sama (nama halaman) dan memasukkannya ke kelompok yang masuk akal
        baginya. sortings adalah list berisi satu entri untuk setiap orang: list berisi kelompok, setiap
        kelompok adalah list berisi kartu. Buat menu dengan `count` kelompok:
            1. Kedekatan dua kartu adalah jumlah orang yang memasukkannya ke kelompok yang sama.
            2. Awalnya, setiap kartu adalah kelompok sendiri.
            3. Kedekatan dua kelompok adalah rata-rata kedekatan semua pasangan dengan satu kartu dari
               masing-masing. Gabungkan dua kelompok terdekat, sampai hanya tersisa `count`. Tidak pernah ada
               seri.
        Kembalikan list terurut berisi list-list terurut.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def check_page(page):
    """
    Exercise 9 / Soal 9 (Challenge): Can a blind person use this page? (accessibility checker)
    EN: A screen reader reads a page aloud. page is the HTML text of a page. Use HTMLParser to find these
        problems, and return a sorted list of tuples (line, problem) with the line where the tag begins
        (self.getpos()[0]):
            "no lang"         <html> without lang, or lang is empty: the reader doesn't know the language
            "no alt"          <img> without alt. (alt="" is fine, it means: only decoration)
            "no label"        <input>, <select>, or <textarea> without a name: no aria-label, not inside of a
                              <label>, and no <label for="..."> anywhere on the page (also after it) with the
                              id of the field. An <input> with the type hidden, submit, or button doesn't need
                              one
            "no text"         <a> or <button> without aria-label and without anything to read inside: only
                              spaces, or an <img> without a text in alt
            "heading jump"    a heading (h1 to h6) that is more than 1 level deeper than the heading before
                              it. Before the first heading, the level is 0
        All tags in the page are closed correctly. An empty aria-label counts as none.
    ID: Screen reader membacakan sebuah halaman dengan suara. page adalah teks HTML dari sebuah halaman. Pakai
        HTMLParser untuk menemukan masalah berikut, dan kembalikan list terurut berisi tuple (line, problem)
        dengan baris tempat tag-nya dimulai (self.getpos()[0]):
            "no lang"         <html> tanpa lang, atau lang-nya kosong: pembacanya tidak tahu bahasanya
            "no alt"          <img> tanpa alt. (alt="" boleh, artinya: hanya hiasan)
            "no label"        <input>, <select>, atau <textarea> tanpa nama: tidak ada aria-label, tidak di
                              dalam <label>, dan tidak ada <label for="..."> di mana pun di halaman (juga
                              setelahnya) dengan id field itu. <input> dengan type hidden, submit, atau button
                              tidak membutuhkannya
            "no text"         <a> atau <button> tanpa aria-label dan tanpa apa pun yang bisa dibaca di
                              dalamnya: hanya spasi, atau <img> tanpa teks di alt
            "heading jump"    heading (h1 sampai h6) yang lebih dari 1 tingkat lebih dalam dari heading
                              sebelumnya. Sebelum heading pertama, tingkatnya 0
        Semua tag di halaman ditutup dengan benar. aria-label yang kosong dianggap tidak ada.
    """
    pass


def wrap_lines(words, width):
    """
    Exercise 10 / Soal 10 (Challenge): Beautiful paragraphs (line breaking).
    EN: Put the words into lines, in the same order, with one space between two words. No line may have more
        than `width` characters (no word is longer than that). Taking as many words as possible for every line
        often gives one line that is much too short. Better: every line except the last one costs (free places
        at its end) ** 2, and you want the smallest sum. Return the list of lines; if several are equally
        good, any of them is right. There can be 3000 words. Idea: go from the last word to the first one, and
        calculate for every word the best way to write everything from here on.
    ID: Masukkan kata-katanya ke dalam baris, dengan urutan yang sama, dengan satu spasi di antara dua kata.
        Tidak ada baris yang boleh punya lebih dari `width` karakter (tidak ada kata yang lebih panjang dari
        itu). Mengambil sebanyak mungkin kata untuk setiap baris sering memberi satu baris yang terlalu
        pendek. Lebih baik: setiap baris kecuali yang terakhir punya biaya (tempat kosong di akhirnya) ** 2,
        dan kamu mau jumlah terkecil. Kembalikan list berisi baris-barisnya; kalau ada beberapa yang sama
        baiknya, semuanya benar. Bisa ada 3000 kata. Ide: jalan dari kata terakhir ke kata pertama, dan hitung
        untuk setiap kata cara terbaik untuk menulis semuanya mulai dari sini.
    Example / Contoh: wrap_lines(["aaa", "bb", "cc", "ddddd"], 6)
        -> ["aaa", "bb cc", "ddddd"]   (cost 9 + 1; the greedy way costs 0 + 16)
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


def _test_contrast(t):
    for one, two, expected in (("#777777", "#ffffff", 4.48), ("#000000", "#ffffff", 21.0), ("#ffffff", "#000000", 21.0), ("#767676", "#ffffff", 4.54), ("#ff0000", "#ffffff", 4.0), ("#0000ff", "#ffffff", 8.59), ("#1a2b3c", "#1a2b3c", 1.0), ("#00ff00", "#000000", 15.3), ("#0a0a0a", "#000000", 1.06), ("#0B0C0A", "#FFFFFF", 19.6), ("#ffff00", "#ffffff", 1.07)):
        t.case(f"contrast({one!r}, {two!r})", contrast, (one, two), expected)


def _test_usability(t):
    rng = random.Random(1)
    cases = [[[5, 1] * 5, [3] * 10], [[1, 5] * 5], [[5] * 10], [[4, 2, 4, 1, 5, 2, 4, 2, 4, 3]]] + [[[rng.randrange(1, 6) for _ in range(10)] for _ in range(size)] for size in (1, 3, 4)]
    for people in cases:
        points = [sum(answer - 1 if number % 2 == 0 else 5 - answer for number, answer in enumerate(answers)) * 2.5 for answers in people]
        t.case(f"usability({people})", usability, (people,), sum(points) / len(points))


def _test_time(t):
    for steps, expected in (("M P 2B", 2.65), ("K", 0.28), ("", 0), ("M P 2B H 12K", 6.41), ("10K 1K", 3.08), ("H  P\n3M", 5.55), ("100B", 10)):
        t.case(f"task_time({steps!r})", task_time, (steps,), expected)
    for steps in ("K X", "3k", "2"):
        t.current = f"task_time({steps!r})"
        try:
            got = task_time(steps)
        except ValueError:
            continue
        t.ok(t.current, False, f"this step is unknown, expected a ValueError, got {got!r}")


def _test_ago(t):
    for seconds, expected in ((0, "just now"), (59, "just now"), (59.9, "just now"), (-500, "just now"), (60, "1 minute ago"), (119, "1 minute ago"), (120, "2 minutes ago"), (3599, "59 minutes ago"), (3600, "1 hour ago"), (7384, "2 hours ago"), (7384.5, "2 hours ago"), (86399, "23 hours ago"), (86400, "1 day ago"), (172800, "2 days ago"), (86400 * 400, "400 days ago")):
        t.case(f"ago({seconds})", ago, (seconds,), expected)


def _test_level(t):
    for text, expected in (("Klik tombol ini. Pembayaran dibatalkan!", 42.5), ("", 0), ("  \n ", 0), ("Halo", 1.0), ("Halo semua. Ini rumah", 2.0), ("Satu dua tiga empat.", 4.0), ("abcdef, abcdefg, abcdefgh.", 69.7), ("Apa? Ya! Tidak.", 1.0), ("Harga: 3.500 rupiah\nper porsi;\nbayarlah nanti.", 21.3), ("menunggu", 101.0), ("Tahun 2.0 tiba... Sekarang!", 27.0)):
        t.case(f"reading_level({text!r})", reading_level, (text,), expected)


def _test_law(t):
    rng = random.Random(2)
    t.case("pointing_law([(100, 100, 0.5), (300, 100, 0.8), (700, 100, 1.1)])", pointing_law, ([(100, 100, 0.5), (300, 100, 0.8), (700, 100, 1.1)],), (0.2, 0.3))
    for _ in range(6):
        trials = [(rng.randrange(50, 1200), rng.choice([10, 20, 40, 80]), round(rng.uniform(0.3, 1.8), 2)) for _ in range(rng.randrange(3, 8))]
        label = f"pointing_law({trials})"
        got = t.call(label, pointing_law, trials)
        good = isinstance(got, tuple) and len(got) == 2 and all(isinstance(value, float) for value in got)
        t.ok(label, good, f"expected a tuple (a, b), got {got!r}")
        if t.problem:
            return
        errors = [seconds - got[0] - got[1] * math.log2(distance / width + 1) for distance, width, seconds in trials]
        lean = sum(error * math.log2(distance / width + 1) for error, (distance, width, _) in zip(errors, trials))
        t.ok(label, abs(sum(errors)) < 1e-6 and abs(lean) < 1e-6, f"the line {got} isn't the best one: at the best line, the errors add up to 0 (here {sum(errors):.4f}), also when each one is multiplied by its difficulty (here {lean:.4f})")


def _test_tab(t):
    rng = random.Random(3)
    cases = [[("ok", 200, 12, 20), ("name", 0, 10, 20), ("help", 0, 50, 20)], [], [("a", 5, 5, 5)], [("b", 0, 10, 10), ("a", 0, 0, 20)], [("b", 0, 9, 10), ("a", 10, 0, 20)], [("x", 0, 8, 40), ("y", 50, 0, 10), ("z", 90, 4, 4)], [("low", 0, 14, 20), ("tall", 100, 0, 30), ("mid", 50, 7, 20)]]
    for _ in range(8):
        lefts = rng.sample(range(0, 400, 10), 7)
        cases.append([(name, left, rng.randrange(0, 90), rng.choice([10, 20, 40])) for name, left in zip("abcdefg", lefts)])
    for widgets in cases:
        rows, used = [], set()
        for name, left, top, height in sorted(widgets, key=lambda widget: (widget[2], widget[1])):
            if name not in used:
                row = {other[1]: other[0] for other in widgets if other[0] not in used and 2 * (other[2] - top) < height}
                used |= set(row.values())
                rows += [row[place] for place in sorted(row)]
        t.case(f"tab_order({widgets})", tab_order, (widgets,), rows)


def _test_menu(t):
    fruit = [[["apple", "pear"], ["bus", "car", "bike"]], [["pear", "apple"], ["car", "bus"], ["bike"]], [["apple", "pear", "bike"], ["bus", "car"]], [["apple"], ["pear"], ["bus", "car", "bike"]], [["car", "bus"], ["apple", "pear"], ["bike"]]]
    for count, expected in ((5, [["apple"], ["bike"], ["bus"], ["car"], ["pear"]]), (4, [["apple"], ["bike"], ["bus", "car"], ["pear"]]), (3, [["apple", "pear"], ["bike"], ["bus", "car"]]), (2, [["apple", "pear"], ["bike", "bus", "car"]]), (1, [["apple", "bike", "bus", "car", "pear"]])):
        t.case(f"build_menu({fruit}, {count})", build_menu, (fruit, count), expected)
    # one strong pair between two groups must not join them: the average counts, not the best pair, the worst
    # pair, or the sum
    five = [[["b", "c", "d", "f"], ["a", "e"]], [["f"], ["b", "e"], ["a", "c", "d"]], [["a", "d", "e", "f"], ["b", "c"]], [["f"], ["a", "b", "d"], ["c", "e"]], [["c"], ["a", "b", "d"], ["e", "f"]]]
    t.case(f"build_menu({five}, 3)", build_menu, (five, 3), [["a", "b", "d"], ["c"], ["e", "f"]])
    t.case(f"build_menu({five}, 2)", build_menu, (five, 2), [["a", "b", "c", "d"], ["e", "f"]])
    people = [[["a", "b", "c", "d"], ["e", "f"]]] * 6 + [[["a", "b"], ["c", "d"], ["e", "f"]]] * 2 + [[["a", "b", "c"], ["d", "e"], ["f"]]] * 5 + [[["a", "b"], ["c"], ["d", "e", "f"]]]
    for count in (4, 3, 2):
        groups = [[card] for card in "abcdef"]
        while len(groups) > count:
            table = sorted((sum(sum(any(x in group and y in group for group in person) for person in people) for x in one for y in two) / len(one) / len(two), one, two) for one, two in itertools.combinations(groups, 2))
            _, one, two = table[-1]
            groups = [group for group in groups if group is not one and group is not two] + [one + two]
        t.case(f"build_menu({people}, {count})", build_menu, (people, count), sorted(sorted(group) for group in groups))


def _test_page(t):
    cases = [
        ('<html lang="id"><h1>Halo</h1></html>', []), ("<html>\n<h1>Halo</h1></html>", [(1, "no lang")]), ('<html lang="">\n</html>', [(1, "no lang")]),
        ('<p>\n<img src="a.png">\n<img src="b.png" alt="">\n<img src="c.png" alt="A cat">', [(2, "no alt")]),
        ('<input id="a">\n<label for="b">B</label><input id="b">\n<input id="c"><label for="c">C</label>\n<label>D <input></label>\n<input>\n<input aria-label="F">\n<input aria-label="">', [(1, "no label"), (5, "no label"), (7, "no label")]),
        ('<input type="hidden">\n<input type="submit">\n<input type="button">\n<input type="text">\n<select></select>\n<textarea></textarea>\n<label>x</label>\n<label>y <b>z</b></label><input>', [(4, "no label"), (5, "no label"), (6, "no label"), (8, "no label")]),
        ('<a href="/">Home</a>\n<a href="/x"> \n </a>\n<button><img src="x.png" alt="Search"></button>\n<button><img src="x.png" alt=""></button>\n<button aria-label="Close"></button>\n<button><b>OK</b></button>\n<a href="/"><img src="y.png"></a>', [(2, "no text"), (5, "no text"), (8, "no alt"), (8, "no text")]),
        ("<h1>A</h1>\n<h2>B</h2>\n<h4>C</h4>\n<h5>D</h5>\n<h1>E</h1>\n<h3>F</h3>\n<h2>G</h2>", [(3, "heading jump"), (6, "heading jump")]), ("<h2>A</h2>", [(1, "heading jump")]), ("<h1>A</h1><h2>B</h2><h3>C</h3><h4>D</h4>\n<h5>E</h5>\n<h6>F</h6>", []), ("<h1>A</h1><h2>B</h2><h3>C</h3><h4>D</h4>\n<h6>F</h6>", [(2, "heading jump")]),
        ('<form>\n  <label for="mail">Mail</label>\n  <input id="email">\n  <button\n   type="submit"></button>\n</form><img src="z.png">', [(3, "no label"), (4, "no text"), (6, "no alt")]), ("just text", []), ("", [])]
    for page, expected in cases:
        t.case(f"check_page({page!r})", check_page, (page,), expected)


def _test_wrap(t):
    rng = random.Random(4)
    text = "setiap baris kecuali yang terakhir punya biaya dan kamu mau jumlah yang paling kecil dari semuanya".split()
    cases = [(["aaa", "bb", "cc", "ddddd"], 6), ([], 5), (["a"], 1), (["ab", "cd"], 5), (["ab", "cd"], 4), (text, 14), (text, 20), (text, 200)] + [(["x" * rng.randrange(1, 8) for _ in range(12)], rng.randrange(8, 16)) for _ in range(6)]
    for words, width in cases + [(["x" * rng.randrange(1, 12) for _ in range(3000)], 60)]:
        label = f"wrap_lines({words}, {width})" if len(words) < 50 else "3000 words, width 60"
        got = t.call(label, wrap_lines, words, width)
        good = isinstance(got, list) and all(isinstance(line, str) for line in got) and [line.split(" ") for line in got if line == ""] == [] and " ".join(got) == " ".join(words)
        t.ok(label, good, f"expected a list of lines with all words in the same order, got {str(got)[:300]}")
        if t.problem:
            return
        t.ok(label, all(len(line) <= width for line in got), f"a line has more than {width} characters: {[line for line in got if len(line) > width][:1]}")
        ends = [0]                                              # ends[n]: the smallest cost if line breaks come after the first n words
        for last in range(1, len(words) + 1):
            ends.append(min((ends[first] + (width - len(" ".join(words[first:last]))) ** 2 for first in range(max(0, last - width), last) if len(" ".join(words[first:last])) <= width), default=math.inf))
        smallest = min((ends[first] for first in range(max(0, len(words) - width), len(words)) if len(" ".join(words[first:])) <= width), default=0)
        cost = sum((width - len(line)) ** 2 for line in got[:-1])
        t.ok(label, cost == smallest, f"the cost of {str(got)[:300]} is {cost}, but {smallest} is possible")


if __name__ == "__main__":
    if "--check" in sys.argv[1:-1]:
        for number, problem in check_page(Path(sys.argv[-1]).read_text(encoding="utf-8")) or [("-", "nothing found / tidak ada masalah")]:
            print(f"line / baris {number}: {problem}")
        raise SystemExit
    _check_all("Topic 72", [
        (contrast, _test_contrast, (), ()),
        (usability, _test_usability, (), ()),
        (task_time, _test_time, (), ()),
        (ago, _test_ago, (), ()),
        (reading_level, _test_level, (), ()),
        (pointing_law, _test_law, (), ()),
        (tab_order, _test_tab, (), ()),
        (build_menu, _test_menu, (), ()),
        (check_page, _test_page, (), ()),
        (wrap_lines, _test_wrap, (), ("textwrap",)),
    ])
