"""
Topic 81 - Fair for Everyone? Exercises (UNSOLVED)
Topik 81 - Latihan Adil untuk Semua? (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python fair_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python fair_exercises_solved.py --lunch
       55 people choose where to eat. Your Exercises 1, 2, 4, and 5 count the same votes, and your Exercise 10
       finds out whether being nice pays off.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python fair_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python fair_exercises_solved.py --lunch
       55 orang memilih tempat makan. Soal 1, 2, 4, dan 5 buatanmu menghitung suara yang sama, dan Soal 10
       buatanmu mencari tahu apakah bersikap baik itu menguntungkan.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as fair_exercises_solved.py. / Simpan jawabanmu sebagai fair_exercises_solved.py.
"""

import math
import sys
from itertools import combinations, permutations

# In Exercises 1, 2, 4, and 5, ballots is a list with one list per person: all options, the best one first.
# Everybody puts all options in order.
# Di Soal 1, 2, 4, dan 5, ballots adalah list berisi satu list per orang: semua pilihan, yang terbaik dulu.
# Semua orang mengurutkan semua pilihan.


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def most_first_places(ballots):
    """
    Exercise 1 / Soal 1: The usual way. (plurality)
    EN: Return the option that is in first place most often. If several are equal, return the first one in
        alphabetical order.
    ID: Kembalikan pilihan yang paling sering ada di tempat pertama. Kalau beberapa sama, kembalikan yang
        pertama menurut alfabet.
    Example / Contoh: most_first_places([["Soto", "Sate"], ["Sate", "Soto"], ["Soto", "Sate"]])   -> "Soto"
    """
    pass


def points_for_places(ballots):
    """
    Exercise 2 / Soal 2: Second place counts too. (Borda count)
    EN: On every ballot the last option gets 0 points, the one before it 1 point, the one before that 2
        points, and so on. Return a dictionary option -> sum of its points, the most points first. If several
        are equal, in alphabetical order.
    ID: Di setiap surat suara, pilihan terakhir mendapat 0 poin, yang sebelumnya 1 poin, yang sebelumnya lagi
        2 poin, dan seterusnya. Kembalikan dictionary pilihan -> jumlah poinnya, poin terbanyak dulu. Kalau
        beberapa sama, menurut alfabet.
    Example / Contoh: points_for_places([["Soto", "Sate", "Pecel"], ["Sate", "Pecel", "Soto"]])
        -> {"Sate": 3, "Soto": 2, "Pecel": 1}
    """
    pass


def nobody_moves(table):
    """
    Exercise 3 / Soal 3: What if the other one does that? (Nash equilibrium)
    EN: Two people decide at the same time. The first one chooses a row, the second one a column, and
        table[row][column] is a tuple: (points for the first, points for the second). Return the list of all
        places (row, column) where nobody would get more points by changing only their own decision. Order:
        row by row, from left to right.
    ID: Dua orang memutuskan pada saat yang sama. Orang pertama memilih baris, orang kedua memilih kolom, dan
        table[row][column] adalah tuple: (poin untuk yang pertama, poin untuk yang kedua). Kembalikan list
        berisi semua tempat (row, column) di mana tidak ada yang mendapat poin lebih banyak dengan mengubah
        hanya keputusannya sendiri. Urutan: baris demi baris, dari kiri ke kanan.
    Example / Contoh: nobody_moves([[(3, 3), (0, 5)], [(5, 0), (1, 1)]])   -> [(1, 1)]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def wins_every_duel(ballots):
    """
    Exercise 4 / Soal 4: One against one. (Condorcet winner)
    EN: In a duel between two options, the one wins that more people put before the other. Return the option
        that wins its duel against each other option. If there is no such option, return None.
    ID: Dalam duel antara dua pilihan, yang menang adalah yang oleh lebih banyak orang ditempatkan sebelum
        yang lain. Kembalikan pilihan yang memenangkan duel melawan setiap pilihan lain. Kalau tidak ada,
        kembalikan None.
    Example / Contoh: wins_every_duel([["A", "B", "C"], ["B", "C", "A"], ["C", "B", "A"]])   -> "B"
    """
    pass


def one_by_one(ballots):
    """
    Exercise 5 / Soal 5: Who leaves the island? (instant runoff)
    EN: Count how often each option is in first place. If one of them has more than half of the ballots, it
        wins. Otherwise the option with the fewest first places (it can be 0) is crossed out on all ballots;
        if several are equal, the last one of them in alphabetical order. Then count again. Return the list of
        the options that were crossed out, in this order, and the winner at the end.
    ID: Hitung seberapa sering setiap pilihan ada di tempat pertama. Kalau salah satunya punya lebih dari
        setengah surat suara, ia menang. Kalau tidak, pilihan dengan tempat pertama paling sedikit (bisa 0)
        dicoret dari semua surat suara; kalau beberapa sama, yang terakhir di antaranya menurut alfabet. Lalu
        hitung lagi. Kembalikan list berisi pilihan yang dicoret, sesuai urutannya, dan pemenangnya di akhir.
    Example / Contoh: one_by_one([["A", "B", "C"], ["A", "C", "B"], ["B", "C", "A"], ["B", "A", "C"], ["C",
        "B", "A"]])
        -> ["C", "B"]
    """
    pass


def share_seats(members, seats):
    """
    Exercise 6 / Soal 6: Half a person can't sit on a chair. (Sainte-Lague)
    EN: The student council has `seats` seats, and members is a dictionary: faculty -> number of students.
        Give away the seats one after the other: each seat goes to the faculty with the largest value of
        students / (2 * seats it already has + 1). If several are equal, to the one with more students; then
        to the first one in alphabetical order. Return a dictionary faculty -> seats, in the same order as
        members.
    ID: Dewan mahasiswa punya `seats` kursi, dan members adalah dictionary: fakultas -> jumlah mahasiswa.
        Bagikan kursinya satu per satu: setiap kursi diberikan ke fakultas dengan nilai terbesar dari
        mahasiswa / (2 * kursi yang sudah dimiliki + 1). Kalau beberapa sama, ke yang mahasiswanya lebih
        banyak; lalu ke yang pertama menurut alfabet. Kembalikan dictionary fakultas -> kursi, dengan urutan
        yang sama seperti members.
    Example / Contoh: share_seats({"Law": 500, "Math": 300, "Art": 100}, 5)   -> {"Law": 3, "Math": 2, "Art": 0}
    """
    pass


def new_ratings(ratings, games):
    """
    Exercise 7 / Soal 7: Beating the champion is worth more. (Elo rating)
    EN: ratings is a dictionary: player -> number. games is a list of tuples (a, b, result): 1 = a won, 0 = b
        won, 0.5 = a draw. A player who isn't in ratings begins with 1500. For every game, one after the
        other:
            - a is expected to get 1 / (1 + 10 ** ((rating of b - rating of a) / 400)).
            - change = 32 * (result - expected). a gets this change added, and b loses it.
        The next game uses the new numbers. Return a new dictionary with all players and their ratings,
        rounded to 1 place only at the end, the highest first. If several are equal after rounding, in
        alphabetical order.
    ID: ratings adalah dictionary: pemain -> angka. games adalah list berisi tuple (a, b, result): 1 = a
        menang, 0 = b menang, 0.5 = seri. Pemain yang tidak ada di ratings mulai dengan 1500. Untuk setiap
        pertandingan, satu per satu:
            - a diharapkan mendapat 1 / (1 + 10 ** ((rating b - rating a) / 400)).
            - change = 32 * (result - yang diharapkan). a ditambah change ini, dan b dikurangi.
        Pertandingan berikutnya memakai angka yang baru. Kembalikan dictionary baru berisi semua pemain dan
        rating-nya, dibulatkan 1 angka hanya di akhir, yang tertinggi dulu. Kalau beberapa sama setelah
        dibulatkan, menurut alfabet.
    Example / Contoh: new_ratings({"Ani": 1900, "Budi": 1500}, [("Budi", "Ani", 1)])
        -> {"Ani": 1870.9, "Budi": 1529.1}
    """
    pass


def pair_up(students, companies):
    """
    Exercise 8 / Soal 8: Who gets which internship? (stable matching)
    EN: Every company takes one student. students is a dictionary: student -> list of companies, the favorite
        first. companies is a dictionary: company -> list of the students that it would take, the best first.
        It works like this:
            - Every student without a place asks the next company on their list.
            - A company that wouldn't take the student at all says no. Otherwise it keeps the better one of
              the new student and the one it has so far, and sends the other one away. That one asks the next
              company on their own list.
            - This goes on until everybody has a place or has asked all companies on their list.
        Return a dictionary student -> company (or None), in the same order as students. There can be 600 students.
    ID: Setiap perusahaan menerima satu mahasiswa. students adalah dictionary: mahasiswa -> list perusahaan,
        favoritnya dulu. companies adalah dictionary: perusahaan -> list mahasiswa yang mau ia terima, yang
        terbaik dulu. Caranya seperti ini:
            - Setiap mahasiswa yang belum punya tempat bertanya ke perusahaan berikutnya di list-nya.
            - Perusahaan yang sama sekali tidak mau menerima mahasiswa itu menjawab tidak. Kalau mau, ia
              menyimpan yang lebih baik dari mahasiswa baru dan yang sudah ia punya, dan melepas yang lain.
              Yang dilepas bertanya ke perusahaan berikutnya di list-nya sendiri.
            - Ini berlanjut sampai semua punya tempat atau sudah bertanya ke semua perusahaan di list-nya.
        Kembalikan dictionary mahasiswa -> perusahaan (atau None), dengan urutan yang sama seperti students.
        Bisa ada 600 mahasiswa.
    Example / Contoh: pair_up({"Ani": ["X", "Y"], "Budi": ["X", "Y"]}, {"X": ["Budi", "Ani"], "Y": ["Ani",
        "Budi"]})
        -> {"Ani": "Y", "Budi": "X"}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def fair_share(names, price):
    """
    Exercise 9 / Soal 9 (Challenge): Who pays how much for the taxi? (Shapley value)
    EN: Some friends share something, for example a taxi. names is a text with one letter per friend. price is
        a dictionary: group -> what it would cost for exactly this group. A group is a text with its letters
        in alphabetical order, and "" costs 0. Imagine that the friends join one after the other. Everybody
        pays by how much the price rises when they join. But the order isn't fair, so take the average over
        all possible orders. Return a dictionary name -> share, rounded to 2 places, in the same order as
        names. There can be 8 friends.
    ID: Beberapa teman berbagi sesuatu, misalnya taksi. names adalah teks dengan satu huruf per teman. price
        adalah dictionary: kelompok -> biaya untuk tepat kelompok ini. Kelompok adalah teks berisi
        huruf-hurufnya menurut alfabet, dan "" biayanya 0. Bayangkan teman-teman itu bergabung satu per satu.
        Setiap orang membayar sebesar kenaikan harga saat ia bergabung. Tapi urutannya tidak adil, jadi ambil
        rata-rata dari semua urutan yang mungkin. Kembalikan dictionary nama -> bagian, dibulatkan 2 angka,
        dengan urutan yang sama seperti names. Bisa ada 8 teman.
    Example / Contoh: fair_share("AB", {"": 0, "A": 20, "B": 50, "AB": 50})   -> {"A": 10.0, "B": 40.0}
    """
    pass


def tournament(players, rounds):
    """
    Exercise 10 / Soal 10 (Challenge): Nice or mean? (the repeated prisoner's dilemma)
    EN: players is a dictionary: name -> function. Every player plays against each other player once, for
        `rounds` rounds. In every round, both decide at the same time: "C" = work together, "D" = take
        advantage. The function is called with two new lists: its own decisions so far and the decisions of
        the other one so far, and it returns "C" or "D". Points per round: both "C": 3 each, both "D": 1 each,
        otherwise 5 for the "D" and 0 for the "C". Return a list of tuples (name, points), the most points
        first. If several are equal, in alphabetical order.
    ID: players adalah dictionary: nama -> fungsi. Setiap pemain bermain melawan setiap pemain lain satu kali,
        selama `rounds` ronde. Di setiap ronde, keduanya memutuskan pada saat yang sama: "C" = bekerja sama,
        "D" = mengambil keuntungan. Fungsinya dipanggil dengan dua list baru: keputusannya sendiri sejauh ini
        dan keputusan lawannya sejauh ini, lalu mengembalikan "C" atau "D". Poin per ronde: keduanya "C":
        masing-masing 3, keduanya "D": masing-masing 1, selain itu 5 untuk yang "D" dan 0 untuk yang "C".
        Kembalikan list berisi tuple (nama, poin), poin terbanyak dulu. Kalau beberapa sama, menurut alfabet.
    Example / Contoh: tournament({"nice": nice, "mean": mean}, 10)   -> [("mean", 50), ("nice", 0)]
    """
    pass


# ---------------------------------------------------------------------------
# Players for Exercise 10 / Pemain untuk Soal 10 (nothing to do here / tidak ada yang perlu dikerjakan)
# ---------------------------------------------------------------------------

def nice(mine, theirs):
    return "C"


def mean(mine, theirs):
    return "D"


def copycat(mine, theirs):      # begins nicely, then does what the other one did last / mulai baik, lalu meniru lawannya
    return theirs[-1] if theirs else "C"


def grudge(mine, theirs):       # never forgives / tidak pernah memaafkan
    return "D" if "D" in theirs else "C"


def sneaky(mine, theirs):       # like copycat, but tries a "D" every fifth time / seperti copycat, tapi mencoba "D" setiap kali kelima
    return "D" if len(mine) % 5 == 4 else copycat(mine, theirs)


# ---------------------------------------------------------------------------
# --lunch: one vote, many winners / satu pemungutan suara, banyak pemenang
# ---------------------------------------------------------------------------

def show_lunch():
    groups = [(18, "Bakso Rawon Pecel Soto Sate"), (12, "Sate Pecel Rawon Soto Bakso"), (10, "Soto Sate Pecel Rawon Bakso"),
              (9, "Rawon Soto Pecel Sate Bakso"), (4, "Pecel Sate Rawon Soto Bakso"), (2, "Pecel Soto Rawon Sate Bakso")]
    ballots = [text.split() for count, text in groups for _ in range(count)]
    print(f"{len(ballots)} people, one lunch / {len(ballots)} orang, satu makan siang\n")
    for count, text in groups:
        print(f"  {count:>2} x  {' > '.join(text.split())}")
    print(f"\n  Most first places / tempat pertama terbanyak : {most_first_places(ballots)}")
    print(f"  Points for places / poin untuk tempat        : {next(iter(points_for_places(ballots)))}")
    print(f"  Wins every duel   / menang di setiap duel    : {wins_every_duel(ballots)}")
    print(f"  One by one        / satu per satu            : {one_by_one(ballots)[-1]}")
    print("\nNobody changed their mind. Only the counting is different.\nTidak ada yang berubah pikiran. Hanya cara menghitungnya yang berbeda.")
    friendly = {"nice": nice, "mean": mean, "copycat": copycat, "copycat2": copycat, "grudge": grudge, "sneaky": sneaky}
    print("\n200 rounds each / masing-masing 200 ronde:")
    for name, points in tournament(friendly, 200):
        print(f"  {name:<9}{points:>6}  {'#' * (points // 80)}")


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


def _test_first(t):
    for ballots, expected in (([['Soto', 'Sate'], ['Sate', 'Soto'], ['Soto', 'Sate']], 'Soto'), ([['Sate']], 'Sate'), ([['Sate', 'Pecel', 'Bakso'], ['Pecel', 'Bakso', 'Sate'], ['Bakso', 'Pecel', 'Sate'], ['Bakso', 'Pecel', 'Sate'], ['Sate', 'Bakso', 'Pecel']], 'Bakso'), ([['Soto', 'Bakso', 'Rawon', 'Pecel'], ['Rawon', 'Soto', 'Pecel', 'Bakso'], ['Pecel', 'Rawon', 'Bakso', 'Soto'], ['Soto', 'Bakso', 'Pecel', 'Rawon'], ['Rawon', 'Bakso', 'Soto', 'Pecel']], 'Rawon'), ([['Soto', 'Pecel', 'Sate', 'Bakso'], ['Bakso', 'Sate', 'Soto', 'Pecel'], ['Soto', 'Bakso', 'Sate', 'Pecel'], ['Sate', 'Pecel', 'Bakso', 'Soto']], 'Soto'), ([['Bakso', 'Rawon', 'Pecel', 'Soto'], ['Bakso', 'Rawon', 'Pecel', 'Soto'], ['Soto', 'Pecel', 'Rawon', 'Bakso'], ['Rawon', 'Bakso', 'Soto', 'Pecel'], ['Soto', 'Rawon', 'Pecel', 'Bakso']], 'Bakso'), ([['Sate', 'Bakso', 'Rawon', 'Pecel'], ['Bakso', 'Rawon', 'Pecel', 'Sate'], ['Bakso', 'Pecel', 'Sate', 'Rawon'], ['Pecel', 'Bakso', 'Sate', 'Rawon'], ['Pecel', 'Sate', 'Bakso', 'Rawon'], ['Pecel', 'Sate', 'Bakso', 'Rawon']], 'Pecel')):
        t.case(f"most_first_places({ballots})", most_first_places, (ballots,), expected)


def _test_points(t):
    for ballots, expected in (([['Soto', 'Sate', 'Pecel'], ['Sate', 'Pecel', 'Soto']], {'Sate': 3, 'Soto': 2, 'Pecel': 1}), ([['Sate']], {'Sate': 0}), ([['Sate', 'Pecel', 'Rawon', 'Bakso'], ['Rawon', 'Sate', 'Pecel', 'Bakso'], ['Rawon', 'Pecel', 'Bakso', 'Sate'], ['Sate', 'Pecel', 'Rawon', 'Bakso'], ['Bakso', 'Pecel', 'Rawon', 'Sate'], ['Bakso', 'Pecel', 'Sate', 'Rawon']], {'Pecel': 11, 'Rawon': 9, 'Sate': 9, 'Bakso': 7}), ([['Pecel', 'Bakso', 'Rawon', 'Sate'], ['Rawon', 'Bakso', 'Sate', 'Pecel'], ['Bakso', 'Pecel', 'Rawon', 'Sate']], {'Bakso': 7, 'Pecel': 5, 'Rawon': 5, 'Sate': 1}), ([['Pecel', 'Soto', 'Rawon', 'Bakso'], ['Rawon', 'Bakso', 'Soto', 'Pecel'], ['Soto', 'Rawon', 'Bakso', 'Pecel'], ['Pecel', 'Rawon', 'Bakso', 'Soto'], ['Pecel', 'Soto', 'Rawon', 'Bakso']], {'Pecel': 9, 'Rawon': 9, 'Soto': 8, 'Bakso': 4}), ([['Pecel', 'Bakso', 'Rawon', 'Soto'], ['Soto', 'Pecel', 'Rawon', 'Bakso'], ['Soto', 'Rawon', 'Pecel', 'Bakso'], ['Soto', 'Bakso', 'Pecel', 'Rawon'], ['Soto', 'Bakso', 'Rawon', 'Pecel'], ['Pecel', 'Bakso', 'Rawon', 'Soto']], {'Soto': 12, 'Pecel': 10, 'Bakso': 8, 'Rawon': 6}), ([['Pecel', 'Sate', 'Rawon'], ['Pecel', 'Sate', 'Rawon'], ['Pecel', 'Rawon', 'Sate'], ['Pecel', 'Sate', 'Rawon'], ['Pecel', 'Sate', 'Rawon']], {'Pecel': 10, 'Sate': 4, 'Rawon': 1})):
        t.case(f"points_for_places({ballots})", points_for_places, (ballots,), expected)


def _test_moves(t):
    for table, expected in (([[(3, 3), (0, 5)], [(5, 0), (1, 1)]], [(1, 1)]), ([[(2, 1), (0, 0)], [(0, 0), (1, 2)]], [(0, 0), (1, 1)]), ([[(1, -1), (-1, 1)], [(-1, 1), (1, -1)]], []), ([[(4, 4)]], [(0, 0)]), ([[(1, 1), (1, 1)], [(1, 1), (1, 1)]], [(0, 0), (0, 1), (1, 0), (1, 1)]), ([[(3, 6), (4, 6), (0, 1)], [(5, 2), (4, 6), (2, 5)]], [(0, 1), (1, 1)]), ([[(1, 4), (1, 4), (1, 2)], [(4, 3), (1, 6), (2, 1)], [(0, 3), (2, 4), (3, 0)], [(0, 5), (5, 4), (0, 2)]], []), ([[(1, 1), (1, 5), (3, 6)], [(4, 3), (1, 5), (6, 0)], [(5, 0), (3, 6), (1, 2)], [(5, 0), (3, 0), (3, 6)]], [(2, 1)]), ([[(2, 1), (0, 0), (1, 2)], [(2, 1), (5, 6), (1, 4)]], [(0, 2), (1, 1)])):
        t.case(f"nobody_moves({table})", nobody_moves, (table,), expected)


def _test_duel(t):
    for ballots, expected in (([['A', 'B', 'C'], ['B', 'C', 'A'], ['C', 'B', 'A']], 'B'), ([['A', 'B', 'C'], ['B', 'C', 'A'], ['C', 'A', 'B']], None), ([['Sate']], 'Sate'), ([['A', 'B'], ['B', 'A']], None), ([['Pecel', 'Rawon', 'Bakso', 'Sate'], ['Rawon', 'Sate', 'Bakso', 'Pecel'], ['Bakso', 'Pecel', 'Sate', 'Rawon'], ['Bakso', 'Pecel', 'Sate', 'Rawon'], ['Rawon', 'Pecel', 'Bakso', 'Sate'], ['Rawon', 'Pecel', 'Sate', 'Bakso'], ['Sate', 'Pecel', 'Bakso', 'Rawon']], 'Pecel'), ([['Bakso', 'Soto', 'Sate'], ['Sate', 'Soto', 'Bakso'], ['Soto', 'Sate', 'Bakso'], ['Sate', 'Soto', 'Bakso'], ['Sate', 'Bakso', 'Soto'], ['Soto', 'Sate', 'Bakso'], ['Bakso', 'Soto', 'Sate']], 'Soto'), ([['Sate', 'Bakso', 'Pecel', 'Soto'], ['Pecel', 'Bakso', 'Sate', 'Soto'], ['Sate', 'Pecel', 'Soto', 'Bakso'], ['Soto', 'Pecel', 'Bakso', 'Sate'], ['Pecel', 'Soto', 'Bakso', 'Sate'], ['Bakso', 'Pecel', 'Soto', 'Sate'], ['Soto', 'Pecel', 'Sate', 'Bakso'], ['Bakso', 'Soto', 'Sate', 'Pecel']], 'Pecel'), ([['Soto', 'Pecel', 'Sate', 'Bakso'], ['Pecel', 'Soto', 'Sate', 'Bakso'], ['Sate', 'Bakso', 'Soto', 'Pecel'], ['Pecel', 'Sate', 'Soto', 'Bakso']], None), ([['Bakso', 'Pecel', 'Rawon', 'Soto'], ['Soto', 'Bakso', 'Rawon', 'Pecel'], ['Rawon', 'Bakso', 'Soto', 'Pecel'], ['Soto', 'Bakso', 'Pecel', 'Rawon'], ['Bakso', 'Rawon', 'Soto', 'Pecel'], ['Soto', 'Bakso', 'Rawon', 'Pecel'], ['Pecel', 'Rawon', 'Bakso', 'Soto'], ['Pecel', 'Soto', 'Bakso', 'Rawon']], None)):
        t.case(f"wins_every_duel({ballots})", wins_every_duel, (ballots,), expected)


def _test_one(t):
    for ballots, expected in (([['A', 'B', 'C'], ['A', 'C', 'B'], ['B', 'C', 'A'], ['B', 'A', 'C'], ['C', 'B', 'A']], ['C', 'B']), ([['Sate']], ['Sate']), ([['B', 'A'], ['A', 'B']], ['B', 'A']), ([['Bakso', 'Pecel', 'Soto'], ['Soto', 'Bakso', 'Pecel'], ['Soto', 'Pecel', 'Bakso'], ['Pecel', 'Bakso', 'Soto']], ['Pecel', 'Soto', 'Bakso']), ([['Sate', 'Rawon', 'Bakso', 'Soto'], ['Bakso', 'Rawon', 'Sate', 'Soto'], ['Rawon', 'Bakso', 'Sate', 'Soto'], ['Sate', 'Soto', 'Rawon', 'Bakso'], ['Soto', 'Sate', 'Rawon', 'Bakso'], ['Rawon', 'Bakso', 'Soto', 'Sate'], ['Soto', 'Rawon', 'Sate', 'Bakso'], ['Sate', 'Rawon', 'Soto', 'Bakso']], ['Bakso', 'Soto', 'Sate', 'Rawon']), ([['Rawon', 'Sate', 'Bakso', 'Soto'], ['Bakso', 'Sate', 'Rawon', 'Soto'], ['Soto', 'Sate', 'Rawon', 'Bakso']], ['Sate', 'Soto', 'Rawon']), ([['Bakso', 'Pecel', 'Soto', 'Sate'], ['Sate', 'Bakso', 'Soto', 'Pecel'], ['Soto', 'Bakso', 'Pecel', 'Sate'], ['Pecel', 'Bakso', 'Soto', 'Sate'], ['Bakso', 'Soto', 'Pecel', 'Sate'], ['Pecel', 'Bakso', 'Sate', 'Soto']], ['Soto', 'Sate', 'Bakso']), ([['Pecel', 'Soto', 'Bakso', 'Rawon'], ['Bakso', 'Rawon', 'Soto', 'Pecel'], ['Bakso', 'Rawon', 'Pecel', 'Soto'], ['Bakso', 'Pecel', 'Soto', 'Rawon'], ['Bakso', 'Rawon', 'Soto', 'Pecel'], ['Rawon', 'Bakso', 'Soto', 'Pecel'], ['Pecel', 'Soto', 'Rawon', 'Bakso'], ['Rawon', 'Pecel', 'Bakso', 'Soto']], ['Soto', 'Rawon', 'Bakso']), ([['Pecel', 'Bakso', 'Rawon', 'Sate'], ['Bakso', 'Rawon', 'Sate', 'Pecel'], ['Bakso', 'Rawon', 'Pecel', 'Sate'], ['Sate', 'Bakso', 'Rawon', 'Pecel']], ['Rawon', 'Sate', 'Bakso'])):
        t.case(f"one_by_one({ballots})", one_by_one, (ballots,), expected)


def _test_seats(t):
    for members, seats, expected in (({'Law': 500, 'Math': 300, 'Art': 100}, 5, {'Law': 3, 'Math': 2, 'Art': 0}), ({'Law': 500}, 3, {'Law': 3}), ({'Math': 30, 'Law': 10}, 0, {'Math': 0, 'Law': 0}), ({'Math': 100, 'Law': 300, 'Art': 100}, 2, {'Math': 0, 'Law': 2, 'Art': 0}), ({'Math': 100, 'Art': 100, 'Law': 100}, 4, {'Math': 1, 'Art': 2, 'Law': 1}), ({'Law': 300, 'Art': 100, 'Math': 60}, 3, {'Law': 2, 'Art': 1, 'Math': 0}), ({'Art': 100, 'Law': 300}, 2, {'Art': 0, 'Law': 2}), ({'Science': 5300, 'Law': 2400, 'Art': 1450, 'Medicine': 850}, 10, {'Science': 5, 'Law': 2, 'Art': 2, 'Medicine': 1}), ({'Science': 5300, 'Law': 2400, 'Art': 1450, 'Medicine': 850}, 47, {'Science': 25, 'Law': 11, 'Art': 7, 'Medicine': 4}), ({'A': 0, 'B': 7}, 3, {'A': 0, 'B': 3})):
        t.case(f"share_seats({members}, {seats})", share_seats, (members, seats), expected)


def _test_elo(t):
    for ratings, games, expected in (({'Ani': 1900, 'Budi': 1500}, [('Budi', 'Ani', 1)], {'Ani': 1870.9, 'Budi': 1529.1}), ({}, [], {}), ({'Citra': 1500, 'Ani': 1500}, [], {'Ani': 1500.0, 'Citra': 1500.0}), ({}, [('Dewi', 'Citra', 0.5)], {'Citra': 1500.0, 'Dewi': 1500.0}), ({'Ani': 1600}, [('Budi', 'Ani', 0), ('Ani', 'Citra', 0.5), ('Citra', 'Budi', 1)], {'Ani': 1606.6, 'Citra': 1520.2, 'Budi': 1473.2}), ({'Ani': 1200, 'Budi': 2000, 'Citra': 1700}, [('Ani', 'Dewi', 0), ('Budi', 'Citra', 0), ('Dewi', 'Citra', 0), ('Citra', 'Budi', 1), ('Citra', 'Dewi', 0), ('Budi', 'Ani', 1), ('Budi', 'Dewi', 0.5), ('Citra', 'Budi', 1), ('Citra', 'Dewi', 0.5), ('Citra', 'Dewi', 0.5), ('Citra', 'Ani', 0.5), ('Budi', 'Dewi', 0.5)], {'Budi': 1897.6, 'Citra': 1725.8, 'Dewi': 1567.2, 'Ani': 1209.4}), ({'Ani': 1200, 'Budi': 2000}, [('Ani', 'Budi', 1), ('Ani', 'Budi', 1), ('Ani', 'Budi', 1), ('Ani', 'Budi', 1), ('Ani', 'Budi', 1), ('Ani', 'Budi', 1)], {'Budi': 1813.5, 'Ani': 1386.5})):
        t.case(f"new_ratings({ratings}, {games})", new_ratings, (ratings, games), expected)


def _test_pair(t):
    for students, companies, expected in (({'Ani': ['X', 'Y'], 'Budi': ['X', 'Y']}, {'X': ['Budi', 'Ani'], 'Y': ['Ani', 'Budi']}, {'Ani': 'Y', 'Budi': 'X'}), ({}, {}, {}), ({'Ani': ['X'], 'Budi': ['X']}, {'X': ['Ani', 'Budi'], 'Y': ['Ani']}, {'Ani': 'X', 'Budi': None}), ({'Ani': ['X', 'Y'], 'Budi': ['Y']}, {'X': ['Budi'], 'Y': ['Budi', 'Ani']}, {'Ani': None, 'Budi': 'Y'}), ({'Ani': []}, {'X': ['Ani']}, {'Ani': None}), ({'Ani': ['X', 'Y'], 'Budi': ['Y', 'X']}, {'X': ['Budi', 'Ani'], 'Y': ['Ani', 'Budi']}, {'Ani': 'X', 'Budi': 'Y'}), ({'Ani': ['W', 'X', 'Y'], 'Budi': ['X', 'V', 'Z', 'W'], 'Dewi': ['Y', 'V', 'X'], 'Eko': ['Y', 'V', 'Z'], 'Citra': ['W', 'Z', 'V', 'Y', 'X']}, {'X': ['Citra', 'Dewi', 'Budi', 'Ani', 'Eko'], 'Y': ['Eko', 'Budi', 'Ani', 'Dewi', 'Citra'], 'Z': ['Ani', 'Citra', 'Budi', 'Eko', 'Dewi'], 'W': ['Citra', 'Eko', 'Dewi', 'Budi'], 'V': ['Budi', 'Ani', 'Eko', 'Citra', 'Dewi']}, {'Ani': None, 'Budi': 'X', 'Dewi': 'V', 'Eko': 'Y', 'Citra': 'W'}), ({'Eko': ['Y', 'V', 'X', 'W'], 'Dewi': ['W', 'X', 'Y', 'Z'], 'Ani': ['Z', 'W', 'Y'], 'Budi': ['Y', 'Z', 'X', 'W', 'V'], 'Citra': ['X', 'W', 'Y']}, {'X': ['Ani', 'Citra', 'Dewi'], 'Y': ['Eko', 'Citra', 'Ani', 'Dewi', 'Budi'], 'Z': ['Dewi', 'Eko', 'Citra', 'Ani'], 'W': ['Eko', 'Ani', 'Citra', 'Dewi'], 'V': ['Budi', 'Ani', 'Eko']}, {'Eko': 'Y', 'Dewi': 'W', 'Ani': 'Z', 'Budi': 'V', 'Citra': 'X'}), ({'Ani': ['X', 'W', 'V', 'Y'], 'Dewi': ['W', 'V', 'Y', 'X', 'Z'], 'Eko': ['Y', 'Z'], 'Budi': ['V', 'Y'], 'Citra': ['X', 'W', 'Y', 'Z']}, {'X': ['Eko', 'Dewi', 'Citra', 'Ani', 'Budi'], 'Y': ['Eko', 'Budi', 'Ani', 'Citra', 'Dewi'], 'Z': ['Ani', 'Citra', 'Dewi'], 'W': ['Ani', 'Budi', 'Eko', 'Citra'], 'V': ['Citra', 'Ani', 'Dewi', 'Eko', 'Budi']}, {'Ani': 'W', 'Dewi': 'V', 'Eko': 'Y', 'Budi': None, 'Citra': 'X'}), ({'Budi': ['X', 'Y', 'V'], 'Eko': ['Y', 'Z', 'X'], 'Dewi': ['W', 'Y'], 'Ani': ['V', 'X', 'W', 'Z'], 'Citra': ['X', 'Y']}, {'X': ['Budi', 'Eko', 'Citra'], 'Y': ['Eko', 'Citra', 'Ani', 'Budi'], 'Z': ['Eko', 'Budi', 'Citra', 'Dewi', 'Ani'], 'W': ['Citra', 'Budi', 'Eko', 'Ani', 'Dewi'], 'V': ['Ani', 'Dewi', 'Eko', 'Citra', 'Budi']}, {'Budi': 'X', 'Eko': 'Y', 'Dewi': 'W', 'Ani': 'V', 'Citra': None}), ({'Budi': ['W', 'Y'], 'Dewi': ['W', 'V'], 'Ani': ['Z', 'Y', 'V', 'X'], 'Eko': ['Z', 'V'], 'Citra': ['V', 'Z']}, {'X': ['Eko', 'Dewi', 'Citra', 'Ani'], 'Y': ['Dewi', 'Ani', 'Eko'], 'Z': ['Citra', 'Ani', 'Dewi'], 'W': ['Dewi', 'Ani', 'Eko', 'Budi', 'Citra'], 'V': ['Ani', 'Eko', 'Citra', 'Dewi', 'Budi']}, {'Budi': None, 'Dewi': 'W', 'Ani': 'Y', 'Eko': 'V', 'Citra': 'Z'})):
        t.case(f"pair_up({students}, {companies})", pair_up, (students, companies), expected)
    names, places = [f"s{number}" for number in range(600)], [f"c{number}" for number in range(600)]
    label = "600 students with the same list / 600 mahasiswa dengan list yang sama"
    got = t.call(label, pair_up, {name: places for name in names}, {place: names for place in places})
    t.ok(label, got == dict(zip(names, places)), "the best student should get the best company, and so on / mahasiswa terbaik mendapat perusahaan terbaik, dan seterusnya")


def _test_share(t):
    for names, price, expected in (('AB', {'': 0, 'A': 20, 'B': 50, 'AB': 50}, {'A': 10.0, 'B': 40.0}), ('A', {'': 0, 'A': 7}, {'A': 7.0}), ('CAB', {'': 0, 'A': 60, 'B': 30, 'C': 90, 'AB': 60, 'AC': 90, 'BC': 90, 'ABC': 90}, {'C': 55.0, 'A': 25.0, 'B': 10.0}), ('BA', {'': 0, 'A': 10, 'B': 10, 'AB': 35}, {'B': 17.5, 'A': 17.5}), ('BCA', {'': 0, 'A': 11, 'B': 39, 'C': 15, 'AB': 72, 'AC': 80, 'BC': 22, 'ABC': 48}, {'B': 13.67, 'C': 5.67, 'A': 28.67}), ('DBCA', {'': 0, 'A': 29, 'B': 28, 'C': 12, 'D': 29, 'AB': 40, 'AC': 50, 'AD': 46, 'BC': 44, 'BD': 66, 'CD': 48, 'ABC': 99, 'ABD': 120, 'ACD': 45, 'BCD': 72, 'ABCD': 160}, {'D': 38.67, 'B': 54.67, 'C': 23.0, 'A': 43.67}), ('HGFEDCBA', {'': 0, 'A': 12, 'B': 14, 'C': 30, 'D': 37, 'E': 15, 'F': 36, 'G': 29, 'H': 20, 'AB': 22, 'AC': 32, 'AD': 74, 'AE': 24, 'AF': 28, 'AG': 36, 'AH': 42, 'BC': 54, 'BD': 34, 'BE': 62, 'BF': 28, 'BG': 30, 'BH': 72, 'CD': 32, 'CE': 60, 'CF': 56, 'CG': 72, 'CH': 60, 'DE': 44, 'DF': 58, 'DG': 42, 'DH': 70, 'EF': 30, 'EG': 74, 'EH': 52, 'FG': 38, 'FH': 72, 'GH': 38, 'ABC': 81, 'ABD': 93, 'ABE': 48, 'ABF': 108, 'ABG': 78, 'ABH': 60, 'ACD': 36, 'ACE': 51, 'ACF': 48, 'ACG': 51, 'ACH': 117, 'ADE': 30, 'ADF': 87, 'ADG': 114, 'ADH': 93, 'AEF': 63, 'AEG': 93, 'AEH': 48, 'AFG': 66, 'AFH': 111, 'AGH': 39, 'BCD': 84, 'BCE': 78, 'BCF': 111, 'BCG': 117, 'BCH': 87, 'BDE': 63, 'BDF': 99, 'BDG': 57, 'BDH': 81, 'BEF': 117, 'BEG': 84, 'BEH': 72, 'BFG': 66, 'BFH': 102, 'BGH': 45, 'CDE': 90, 'CDF': 87, 'CDG': 63, 'CDH': 51, 'CEF': 111, 'CEG': 75, 'CEH': 72, 'CFG': 42, 'CFH': 51, 'CGH': 120, 'DEF': 69, 'DEG': 81, 'DEH': 93, 'DFG': 93, 'DFH': 72, 'DGH': 36, 'EFG': 111, 'EFH': 114, 'EGH': 51, 'FGH': 57, 'ABCD': 40, 'ABCE': 88, 'ABCF': 108, 'ABCG': 48, 'ABCH': 152, 'ABDE': 160, 'ABDF': 96, 'ABDG': 112, 'ABDH': 60, 'ABEF': 80, 'ABEG': 48, 'ABEH': 160, 'ABFG': 88, 'ABFH': 56, 'ABGH': 80, 'ACDE': 156, 'ACDF': 88, 'ACDG': 104, 'ACDH': 48, 'ACEF': 56, 'ACEG': 124, 'ACEH': 104, 'ACFG': 108, 'ACFH': 140, 'ACGH': 120, 'ADEF': 120, 'ADEG': 120, 'ADEH': 136, 'ADFG': 140, 'ADFH': 56, 'ADGH': 136, 'AEFG': 96, 'AEFH': 48, 'AEGH': 52, 'AFGH': 152, 'BCDE': 56, 'BCDF': 64, 'BCDG': 160, 'BCDH': 64, 'BCEF': 148, 'BCEG': 108, 'BCEH': 108, 'BCFG': 56, 'BCFH': 144, 'BCGH': 156, 'BDEF': 56, 'BDEG': 108, 'BDEH': 148, 'BDFG': 136, 'BDFH': 108, 'BDGH': 108, 'BEFG': 144, 'BEFH': 80, 'BEGH': 104, 'BFGH': 68, 'CDEF': 148, 'CDEG': 56, 'CDEH': 84, 'CDFG': 68, 'CDFH': 48, 'CDGH': 44, 'CEFG': 48, 'CEFH': 40, 'CEGH': 148, 'CFGH': 104, 'DEFG': 40, 'DEFH': 44, 'DEGH': 132, 'DFGH': 104, 'EFGH': 60, 'ABCDE': 145, 'ABCDF': 125, 'ABCDG': 75, 'ABCDH': 80, 'ABCEF': 155, 'ABCEG': 120, 'ABCEH': 95, 'ABCFG': 55, 'ABCFH': 200, 'ABCGH': 140, 'ABDEF': 120, 'ABDEG': 200, 'ABDEH': 180, 'ABDFG': 100, 'ABDFH': 95, 'ABDGH': 165, 'ABEFG': 165, 'ABEFH': 160, 'ABEGH': 155, 'ABFGH': 95, 'ACDEF': 200, 'ACDEG': 85, 'ACDEH': 135, 'ACDFG': 110, 'ACDFH': 190, 'ACDGH': 145, 'ACEFG': 100, 'ACEFH': 105, 'ACEGH': 185, 'ACFGH': 170, 'ADEFG': 75, 'ADEFH': 70, 'ADEGH': 90, 'ADFGH': 65, 'AEFGH': 130, 'BCDEF': 200, 'BCDEG': 160, 'BCDEH': 185, 'BCDFG': 135, 'BCDFH': 200, 'BCDGH': 105, 'BCEFG': 110, 'BCEFH': 145, 'BCEGH': 175, 'BCFGH': 80, 'BDEFG': 75, 'BDEFH': 75, 'BDEGH': 195, 'BDFGH': 195, 'BEFGH': 105, 'CDEFG': 70, 'CDEFH': 130, 'CDEGH': 65, 'CDFGH': 175, 'CEFGH': 135, 'DEFGH': 60, 'ABCDEF': 216, 'ABCDEG': 60, 'ABCDEH': 174, 'ABCDFG': 198, 'ABCDFH': 228, 'ABCDGH': 174, 'ABCEFG': 210, 'ABCEFH': 132, 'ABCEGH': 174, 'ABCFGH': 90, 'ABDEFG': 210, 'ABDEFH': 210, 'ABDEGH': 114, 'ABDFGH': 174, 'ABEFGH': 60, 'ACDEFG': 90, 'ACDEFH': 60, 'ACDEGH': 180, 'ACDFGH': 96, 'ACEFGH': 102, 'ADEFGH': 126, 'BCDEFG': 174, 'BCDEFH': 90, 'BCDEGH': 126, 'BCDFGH': 102, 'BCEFGH': 228, 'BDEFGH': 180, 'CDEFGH': 228, 'ABCDEFG': 252, 'ABCDEFH': 196, 'ABCDEGH': 77, 'ABCDFGH': 238, 'ABCEFGH': 161, 'ABDEFGH': 91, 'ACDEFGH': 280, 'BCDEFGH': 161, 'ABCDEFGH': 240}, {'H': 19.55, 'G': 24.55, 'F': 45.61, 'E': 21.04, 'D': 35.35, 'C': 45.18, 'B': 21.91, 'A': 26.8})):
        t.case(f"fair_share({names!r}, {price})" if len(names) < 5 else f"{len(names)} friends / teman", fair_share, (names, price), expected)


def _test_tournament(t):
    def spy(mine, theirs):
        t.ok("both decide at the same time / keduanya memutuskan pada saat yang sama", len(mine) == len(theirs), f"a player got {len(mine)} own decisions, but {len(theirs)} of the other one")
        mine.append("X")
        theirs.append("X")
        return "D" if len(mine) % 3 == 0 else "C"

    def opposite(mine, theirs):
        return "C" if theirs and theirs[-1] == "D" else "D"

    everybody = {"nice": nice, "mean": mean, "copycat": copycat, "grudge": grudge, "sneaky": sneaky, "spy": spy, "opposite": opposite, "also nice": nice}
    for names, rounds, expected in ((['nice', 'mean'], 10, [('mean', 50), ('nice', 0)]), (['nice'], 5, [('nice', 0)]), (['nice', 'mean', 'copycat'], 0, [('copycat', 0), ('mean', 0), ('nice', 0)]), (['nice', 'also nice', 'copycat'], 7, [('also nice', 42), ('copycat', 42), ('nice', 42)]), (['mean', 'copycat'], 5, [('mean', 9), ('copycat', 4)]), (['copycat', 'sneaky'], 12, [('sneaky', 30), ('copycat', 25)]), (['opposite', 'copycat', 'grudge'], 9, [('grudge', 63), ('copycat', 45), ('opposite', 29)]), (['spy', 'mean', 'opposite'], 8, [('mean', 68), ('opposite', 29), ('spy', 10)]), (['sneaky', 'nice', 'mean', 'spy', 'copycat', 'opposite', 'grudge'], 50, [('mean', 844), ('grudge', 832), ('copycat', 655), ('sneaky', 629), ('opposite', 616), ('spy', 532), ('nice', 522)])):
        t.case(f"{', '.join(names)}: {rounds} rounds / ronde", tournament, ({name: everybody[name] for name in names}, rounds), expected)


if __name__ == "__main__":
    if "--lunch" in sys.argv:
        show_lunch()
        raise SystemExit
    _check_all("Topic 81", [
        (most_first_places, _test_first, (), ()),
        (points_for_places, _test_points, (), ()),
        (nobody_moves, _test_moves, (), ()),
        (wins_every_duel, _test_duel, (), ()),
        (one_by_one, _test_one, (), ()),
        (share_seats, _test_seats, (), ()),
        (new_ratings, _test_elo, (), ()),
        (pair_up, _test_pair, (), ()),
        (fair_share, _test_share, (), ()),
        (tournament, _test_tournament, (), ()),
    ])
