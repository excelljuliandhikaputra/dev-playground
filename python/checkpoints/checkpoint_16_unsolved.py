"""
Checkpoint 16 - Shops, Simulations, Decisions & Texts (UNSOLVED)
Checkpoint 16 - Toko, Simulasi, Keputusan & Teks (BELUM DIKERJAKAN)
=====================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 77-80 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_16_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 77-80. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_16_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library, but not difflib. Never change the data you receive. No hardcoding. Don't
      edit the checker. Hanya pakai library standar, tapi bukan difflib. Jangan ubah data yang kamu terima.
      Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_16_solved.py. / Simpan jawabanmu sebagai checkpoint_16_solved.py.
"""

import heapq
import random
import re


def swapped_digits(amounts, counted):
    """
    Task 1 / Soal 1
    EN: In the evening, the cash book doesn't fit. amounts is the list of all entries in the book: positive =
        money came in, negative = money went out. counted is what is really in the cash desk (it was 0 in the
        morning). Probably somebody swapped two digits next to each other in exactly one entry, for example
        5400 instead of 4500. Return the list of the places (indexes) of all entries for which this would
        explain the difference. The sign of an entry is always right, and a number never begins with 0. If the
        book fits, return an empty list.
    ID: Di malam hari, buku kasnya tidak cocok. amounts adalah list berisi semua catatan di buku: positif =
        uang masuk, negatif = uang keluar. counted adalah yang benar-benar ada di kasir (di pagi hari 0).
        Mungkin seseorang menukar dua angka yang bersebelahan di tepat satu catatan, misalnya 5400 padahal
        4500. Kembalikan list berisi tempat (index) semua catatan yang bisa menjelaskan selisih itu. Tanda
        sebuah catatan selalu benar, dan sebuah angka tidak pernah dimulai dengan 0. Kalau bukunya cocok,
        kembalikan list kosong.
    Example / Contoh: swapped_digits([5400, -1200, 310], 3610)
        -> [0, 1]   (4500 - 1200 + 310, or / atau 5400 - 2100 + 310)
    """
    pass


def too_long(customers, desks, patience):
    """
    Task 2 / Soal 2
    EN: customers is a list of tuples (arrival, minutes) in the order in which they arrive. There is one line
        for all `desks` desks, and the first one in the line goes to the desk that is free first. But a
        customer who would have to wait longer than `patience` minutes sees this at once and goes home (and
        needs no desk). Return a tuple: how many went home, and the longest time that one of the others waited
        (0 if there is nobody). There can be 50,000 customers and 500 desks.
    ID: customers adalah list berisi tuple (arrival, minutes) sesuai urutan kedatangan. Ada satu antrean untuk
        semua `desks` kasir, dan yang pertama di antrean pergi ke kasir yang paling dulu kosong. Tapi
        pelanggan yang harus menunggu lebih dari `patience` menit langsung melihatnya dan pulang (dan tidak
        butuh kasir). Kembalikan tuple: berapa yang pulang, dan waktu terlama yang ditunggu salah satu dari
        yang lain (0 kalau tidak ada siapa pun). Bisa ada 50.000 pelanggan dan 500 kasir.
    Example / Contoh: too_long([(0, 10), (1, 10), (2, 5), (12, 1)], 1, 9)   -> (1, 9)   (the third one would wait 18)
    """
    pass


def opinions(ring):
    """
    Task 3 / Soal 3
    EN: People sit in a circle. ring is a string of "A" and "B" (at least 3 people): what each of them thinks.
        Every minute, all people at the same time look at three opinions: their own and those of their two
        neighbors, and take the one that at least two of them have. Return a tuple: after how many minutes
        nothing changes any more (0 if nothing changes at all), and the ring then. If it changes forever,
        return None.
    ID: Orang-orang duduk melingkar. ring adalah string berisi "A" dan "B" (minimal 3 orang): pendapat
        masing-masing. Setiap menit, semua orang pada saat yang sama melihat tiga pendapat: pendapatnya
        sendiri dan pendapat kedua tetangganya, lalu mengambil yang dimiliki minimal dua di antaranya.
        Kembalikan tuple: setelah berapa menit tidak ada lagi yang berubah (0 kalau tidak ada yang berubah
        sama sekali), dan ring saat itu. Kalau berubah selamanya, kembalikan None.
    Example / Contoh: opinions("AABABBB")   -> (1, "AAABBBB")
    """
    pass


def group_choice(options, kinds, people):
    """
    Task 4 / Soal 4
    EN: Some friends want to choose one hotel. options is a dictionary: hotel -> one number per criterion (all
        larger than 0), kinds says for each criterion "more" or "less" (what is better), and people is a list
        with the weights of each friend (one weight per criterion).
            - The points of a hotel for one friend: in each criterion the hotel gets value / largest value
              ("more") or smallest value / value ("less"), times the weight of this friend; then add
              everything up.
            - Each friend puts the hotels in order: place 1 for the most points, and so on. (No friend gives
              two hotels the same points.)
            - The hotel with the smallest sum of places wins. If several are equal, the one that has place 1
              more often; then the first one in alphabetical order.
        Return the list of all hotels, the best one first.
    ID: Beberapa teman ingin memilih satu hotel. options adalah dictionary: hotel -> satu angka per kriteria
        (semua lebih besar dari 0), kinds mengatakan untuk setiap kriteria "more" atau "less" (yang mana yang
        lebih baik), dan people adalah list berisi bobot setiap teman (satu bobot per kriteria).
            - Poin sebuah hotel untuk satu teman: di setiap kriteria hotel itu mendapat nilai / nilai terbesar
              ("more") atau nilai terkecil / nilai ("less"), dikali bobot teman ini; lalu jumlahkan semuanya.
            - Setiap teman mengurutkan hotelnya: peringkat 1 untuk poin terbanyak, dan seterusnya. (Tidak ada
              teman yang memberi dua hotel poin yang sama.)
            - Hotel dengan jumlah peringkat terkecil menang. Kalau beberapa sama, yang lebih sering mendapat
              peringkat 1; lalu yang pertama menurut alfabet.
        Kembalikan list berisi semua hotel, yang terbaik dulu.
    Example / Contoh: group_choice({"Sea": [9, 80], "City": [6, 40]}, ["more", "less"], [[1, 1], [1, 2], [5,
        1]])
        -> ["City", "Sea"]
    """
    pass


def word_errors(said, heard):
    """
    Task 5 / Soal 5
    EN: How good is a program that writes down what people say? said is the right text, heard is what the
        program wrote. Only words count (letters and digits), and capital letters don't matter. A word can be
        wrong, missing, or too much. Return the smallest number of such mistakes that explains the difference,
        divided by the number of words in said, rounded to 4 places. There is always at least one word in
        said, and there can be 400.
    ID: Seberapa bagus program yang menuliskan apa yang dikatakan orang? said adalah teks yang benar, heard
        adalah yang ditulis programnya. Hanya kata yang dihitung (huruf dan angka), dan huruf besar tidak
        berpengaruh. Sebuah kata bisa salah, hilang, atau berlebih. Kembalikan jumlah terkecil dari kesalahan
        seperti itu yang menjelaskan perbedaannya, dibagi jumlah kata di said, dibulatkan 4 angka. Selalu ada
        minimal satu kata di said, dan bisa ada 400.
    Example / Contoh: word_errors("Saya mau pesan kopi.", "saya mau pisang dan kopi")   -> 0.5   (2 of 4 / dari 4)
    """
    pass


def best_income(seats, days, offers):
    """
    Task 6 / Soal 6 (Challenge)
    EN: You have `seats` seats in a bus that leaves in `days` days. Every day you choose one of the prices,
        and then luck decides: offers is a list of tuples (price, chance), and with this chance you sell
        exactly one seat on this day for this price; otherwise you sell none. You may choose a different price
        every day, and you know how many seats are left. Seats that are left at the end are worth nothing.
        Return the largest income that you can expect on average, rounded to 2 places. There can be 60 seats
        and 365 days.
    ID: Kamu punya `seats` kursi di bus yang berangkat dalam `days` hari. Setiap hari kamu memilih salah satu
        harga, lalu kebetulan yang memutuskan: offers adalah list berisi tuple (price, chance), dan dengan
        peluang ini kamu menjual tepat satu kursi di hari itu dengan harga ini; kalau tidak, kamu tidak
        menjual apa pun. Kamu boleh memilih harga yang berbeda setiap hari, dan kamu tahu berapa kursi yang
        tersisa. Kursi yang tersisa di akhir tidak bernilai apa-apa. Kembalikan pendapatan terbesar yang bisa
        kamu harapkan secara rata-rata, dibulatkan 2 angka. Bisa ada 60 kursi dan 365 hari.
    Example / Contoh: best_income(1, 2, [(100, 0.5), (60, 1)])   -> 80.0   (first try 100, on the last day take 60)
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


def _test_swapped(t):
    for amounts, counted, expected in (([5400, -1200, 310], 3610, [0, 1]), ([100, -50], 50, []), ([], 0, []), ([105, 200], 215, []), ([105, 210], 225, [1]), ([210, -100], 101, [0]), ([120, 340], 550, [0, 1]), ([-540, 1000], 550, [0]), ([54, 540, -45, 5400], 5940, [0, 2]), ([1234, 2234, -3243], 1215, []), ([10, 20], 3, []), ([900, 90], 990, []), ([4321, -1243, 8765, -5678, 2121, 1212], 9408, [0, 2, 3, 5]), ([7070, 707], 8407, [0])):
        t.case(f"swapped_digits({amounts}, {counted})", swapped_digits, (amounts, counted), expected)


def _test_too_long(t):
    for customers, desks, patience, expected in (([(0, 10), (1, 10), (2, 5), (12, 1)], 1, 9, (1, 9)), ([], 2, 5, (0, 0)), ([(5, 3)], 1, 0, (0, 0)), ([(0, 5), (5, 5), (9, 1)], 1, 0, (1, 0)), ([(0, 9), (0, 9), (0, 9), (0, 9)], 2, 8, (2, 0)), ([(1, 8), (2, 5), (3, 4), (4, 1), (5, 5), (5, 4), (5, 5), (6, 6), (8, 3), (10, 5), (10, 4), (12, 5), (12, 3), (14, 1)], 1, 6, (10, 6)), ([(1, 8), (2, 4), (3, 6), (4, 7), (4, 6), (5, 7), (5, 5), (5, 5), (5, 1), (6, 4), (7, 3), (8, 5), (9, 8), (10, 2), (10, 8), (10, 8)], 2, 5, (10, 5)), ([(1, 1), (2, 12), (2, 8), (2, 8), (2, 3), (2, 7), (3, 1), (3, 11), (4, 10), (5, 8), (5, 4), (6, 2), (6, 9), (6, 4), (6, 7)], 3, 4, (9, 4)), ([(0, 5), (1, 5), (2, 5)], 1, 4, (1, 4))):
        t.case(f"too_long({customers}, {desks}, {patience})", too_long, (customers, desks, patience), expected)
    many = [(number // 50, 10 + number % 4) for number in range(50000)]
    t.case("50,000 customers, 500 desks, patience 3 / 50.000 pelanggan", too_long, (many, 500, 3), (6336, 3))


def _test_opinions(t):
    for ring, expected in (('AABABBB', (1, 'AAABBBB')), ('AAA', (0, 'AAA')), ('ABA', (1, 'AAA')), ('ABAB', None), ('ABABAB', None), ('AABB', (0, 'AABB')), ('ABABA', (2, 'AAAAA')), ('AABABABABABB', (4, 'AAAAAABBBBBB')), ('ABBABABAABAB', (2, 'BBBBBAAAAAAB')), ('AAAAAAAAABBB', (0, 'AAAAAAAAABBB')), ('ABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABA', (60, 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA')), ('ABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABABAB', None), ('AAABABAAAAAAAABBBABBBBBAAAABBB', (2, 'AAAAAAAAAAAAAABBBBBBBBBAAAABBB'))):
        t.case(f"opinions({ring!r})", opinions, (ring,), expected)


def _test_group(t):
    for options, kinds, people, expected in (({'Sea': [9, 80], 'City': [6, 40]}, ['more', 'less'], [[1, 1], [1, 2], [5, 1]], ['City', 'Sea']), ({'Solo': [1]}, ['less'], [[1]], ['Solo']), ({'Hill': [6, 80, 531], 'Sea': [6, 62, 349], 'Palm': [5, 72, 758]}, ['more', 'less', 'more'], [[7, 3, 1], [4, 3, 1], [2, 9, 4]], ['Sea', 'Palm', 'Hill']), ({'Hill': [5, 23, 514], 'Palm': [3, 97, 898], 'Luna': [8, 80, 130], 'Mawar': [7, 79, 615]}, ['more', 'more', 'more'], [[1, 9, 7], [9, 1, 4], [2, 8, 1]], ['Palm', 'Mawar', 'Luna', 'Hill']), ({'Hill': [4, 60, 833], 'Luna': [6, 43, 259], 'Sea': [8, 59, 293], 'Mawar': [2, 36, 607], 'City': [2, 24, 578]}, ['more', 'less', 'more'], [[1, 9, 7], [9, 4, 2], [3, 5, 5]], ['City', 'Hill', 'Sea', 'Mawar', 'Luna']), ({'Palm': [5, 93], 'City': [6, 89], 'Hill': [9, 33], 'Sea': [7, 65]}, ['more', 'more'], [[4, 8], [4, 8], [5, 3], [2, 5], [8, 3]], ['City', 'Palm', 'Sea', 'Hill']), ({'Palm': [1, 74, 361], 'Hill': [4, 68, 337], 'Sea': [9, 62, 777], 'City': [9, 79, 608]}, ['more', 'more', 'less'], [[8, 8, 4], [1, 7, 2]], ['City', 'Hill', 'Palm', 'Sea']), ({'City': [9, 30], 'Palm': [4, 95], 'Sea': [3, 79], 'Hill': [2, 53]}, ['less', 'less'], [[9, 3], [8, 7], [9, 8], [7, 4], [3, 2]], ['Hill', 'Sea', 'City', 'Palm']), ({'Luna': [4, 50], 'Hill': [5, 72], 'Sea': [3, 54]}, ['less', 'less'], [[1, 8], [4, 4], [2, 9], [2, 4]], ['Luna', 'Sea', 'Hill'])):
        t.case(f"group_choice({options}, {kinds}, {people})", group_choice, (options, kinds, people), expected)


def _test_words(t):
    for said, heard, expected in (('Saya mau pesan kopi.', 'saya mau pisang dan kopi', 0.5), ('one', 'one', 0.0), ('one two three', '', 1.0), ('one', 'one two three four', 3.0), ('Tea, please!', 'TEA please', 0.0), ('a b c d e', 'b c d e a', 0.4), ('the cat sat on the mat', 'the cat sat the mat', 0.1667), ('we meet at 7 today', 'we meet at 11 to day', 0.6), ('satu dua tiga', 'tiga dua satu', 0.6667)):
        t.case(f"word_errors({said!r}, {heard!r})", word_errors, (said, heard), expected)
    rng = random.Random(16)
    words = [f"w{rng.randrange(50)}" for _ in range(400)]
    t.case("400 words, 40 missing at the beginning / 400 kata, 40 hilang di awal", word_errors, (" ".join(words), " ".join(words[40:])), 0.1)


def _test_income(t):
    for seats, days, offers, expected in ((1, 2, [(100, 0.5), (60, 1)], 80.0), (0, 5, [(10, 0.5)], 0.0), (3, 0, [(10, 0.5)], 0.0), (2, 3, [(50, 1)], 100.0), (5, 2, [(50, 0.4), (30, 0.6)], 40.0), (1, 10, [(200, 0.1), (100, 0.3), (50, 0.7)], 137.37), (4, 9, [(90, 0.35), (70, 0.5), (40, 0.9)], 271.95), (60, 365, [(120000, 0.05), (90000, 0.15), (60000, 0.3), (30000, 0.6)], 5006684.56), (3, 3, [(10, 0)], 0.0)):
        t.case(f"best_income({seats}, {days}, {offers})", best_income, (seats, days, offers), expected)


if __name__ == "__main__":
    _check_all("Checkpoint 16", [
        (swapped_digits, _test_swapped, (), ()),
        (too_long, _test_too_long, (), ()),
        (opinions, _test_opinions, (), ()),
        (group_choice, _test_group, (), ()),
        (word_errors, _test_words, (), ("SequenceMatcher",)),
        (best_income, _test_income, (), ()),
    ])
