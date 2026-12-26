"""
Topic 58 - Graphs and Fast Search Exercises (UNSOLVED)
Topik 58 - Latihan Graf dan Pencarian Cepat (BELUM DIKERJAKAN)
==============================================================
EN - How to use:
    1. Replace every `pass` with your own code. In a class, `pass` stands for all the methods in the description.
    2. Run:  python graphs_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python graphs_exercises_solved.py --type        suggests words while you type (Exercise 4)
                    python graphs_exercises_solved.py --project     draws the plan of a project (Exercises 1 and 8)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Di dalam class, `pass` mewakili semua method yang ada di
       deskripsinya.
    2. Jalankan:  python graphs_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python graphs_exercises_solved.py --type        menyarankan kata saat kamu mengetik (Soal 4)
                     python graphs_exercises_solved.py --project     menggambar rencana sebuah proyek (Soal 1 dan 8)

Rules / Aturan:
    - Only use the standard library and Topic 01-12 and 58 material. / Hanya pakai library standar dan materi
      Topik 01-12 dan 58.
    - Many tests have 50000 or more items. A right answer that looks at all of them every time is too slow,
      and the checker stops it. Banyak tes punya 50000 item atau lebih. Jawaban benar yang setiap kali melihat
      semuanya terlalu lambat, dan checker menghentikannya.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as graphs_exercises_solved.py. / Simpan jawabanmu sebagai graphs_exercises_solved.py.
"""

import bisect
import heapq
import random
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def study_order(needs):
    """
    Exercise 1 / Soal 1: First things first.
    EN: needs: course -> list of the courses that you must finish before it. Some courses only appear in these
        lists; they need nothing. Return a list with all courses in an order that works. If several courses
        are possible next, take the first one in the alphabet. If it is impossible because the courses wait
        for each other in a circle, raise a ValueError.
    ID: needs: mata kuliah -> list mata kuliah yang harus selesai sebelumnya. Beberapa mata kuliah hanya
        muncul di dalam list itu; mereka tidak butuh apa-apa. Kembalikan list berisi semua mata kuliah dalam
        urutan yang bisa dijalani. Kalau ada beberapa yang mungkin berikutnya, ambil yang pertama menurut
        alfabet. Kalau mustahil karena mata kuliahnya saling menunggu dalam lingkaran, hasilkan ValueError.
    Example / Contoh: study_order({"ML": ["Stats", "Python"], "Stats": ["Math"]})
        -> ["Math", "Python", "Stats", "ML"]
    """
    pass


class Teams:
    """
    Exercise 2 / Soal 2: Who belongs together?
    EN: At the beginning, everybody is alone, also people whose name you have never heard. Write these methods:
            Teams()         a new object without any joins
            join(a, b)      the teams of a and b become one team. Return True, or False if they were already
                            in the same team
            same(a, b)      True if a and b are in the same team
            size(a)         how many people are in the team of a (at least 1)
    ID: Awalnya semua orang sendirian, juga orang yang namanya belum pernah kamu dengar. Tulis method berikut:
            Teams()         objek baru tanpa penggabungan apa pun
            join(a, b)      tim a dan tim b menjadi satu tim. Kembalikan True, atau False kalau mereka sudah satu tim
            same(a, b)      True kalau a dan b satu tim
            size(a)         berapa orang di tim a (minimal 1)
    """
    pass


def cheapest_cables(cables):
    """
    Exercise 3 / Soal 3: Internet for the whole campus.
    EN: cables is a list of tuples (cost, building, building): all cables that could be laid. Choose some of
        them, so that every building in the list is connected with every other one (directly or through other
        buildings) and the total cost is as low as possible. Return the chosen cables as a list, cheapest
        first. If it is impossible, return None.
    ID: cables adalah list berisi tuple (biaya, gedung, gedung): semua kabel yang bisa dipasang. Pilih
        sebagian, sehingga setiap gedung di list terhubung dengan semua gedung lain (langsung atau lewat
        gedung lain) dan total biayanya serendah mungkin. Kembalikan kabel yang dipilih sebagai list, dari
        yang termurah. Kalau mustahil, kembalikan None.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

class Autocomplete:
    """
    Exercise 4 / Soal 4: It knows what you want to type.
    EN: Write these methods:
            Autocomplete(words)       words: word -> how often people typed it
            suggest(start, count)     a list of the `count` most typed words that begin with `start`, most
                                      typed first, equal ones in the order of the alphabet. If there are fewer
                                      words, return all of them
        A test has 50000 words and asks 3000 times. Prepare something in __init__, so that suggest doesn't
        have to look at every word.
    ID: Tulis method berikut:
            Autocomplete(words)       words: kata -> seberapa sering orang mengetiknya
            suggest(start, count)     list berisi `count` kata yang paling sering diketik dan diawali `start`,
                                      yang tersering dulu, yang sama menurut alfabet. Kalau katanya lebih
                                      sedikit, kembalikan semuanya
        Salah satu tes punya 50000 kata dan bertanya 3000 kali. Siapkan sesuatu di __init__, supaya suggest
        tidak perlu melihat setiap kata.
    """
    pass


def find_melody(notes, melody):
    """
    Exercise 5 / Soal 5: Where have I heard this before?
    EN: notes and melody are lists of numbers, melody has at least one. Return a list of all places where
        melody begins inside notes; they may overlap. Songs can have 100000 notes and melodies 50000, so don't
        begin again from zero after every wrong note: the notes that you have already compared tell you where
        to go on (Knuth-Morris-Pratt).
    ID: notes dan melody adalah list berisi angka, melody minimal punya satu. Kembalikan list berisi semua
        tempat di mana melody dimulai di dalam notes; boleh tumpang tindih. Lagu bisa punya 100000 nada dan
        melodi 50000, jadi jangan mulai lagi dari nol setelah setiap nada yang salah: nada yang sudah kamu
        bandingkan memberi tahu dari mana kamu bisa melanjutkan (Knuth-Morris-Pratt).
    Example / Contoh: find_melody([1, 2, 1, 2, 1], [1, 2, 1])   -> [0, 2]
    """
    pass


class Sales:
    """
    Exercise 6 / Soal 6: The total changes all the time.
    EN: A shop writes down its sales for the days 0, 1, ..., days - 1. Write these methods:
            Sales(days)             a new object, every day has 0
            add(day, amount)        amount (can be negative) is added to this day
            total(first, last)      the sum of all days from first to last, both included
        A test has 100000 days, 50000 calls of add and 50000 calls of total, mixed. A list makes total slow, a
        list of running totals makes add slow. You need something in between: sums of blocks.
    ID: Sebuah toko mencatat penjualannya untuk hari 0, 1, ..., days - 1. Tulis method berikut:
            Sales(days)             objek baru, setiap hari bernilai 0
            add(day, amount)        amount (boleh negatif) ditambahkan ke hari ini
            total(first, last)      jumlah semua hari dari first sampai last, keduanya termasuk
        Salah satu tes punya 100000 hari, 50000 panggilan add dan 50000 panggilan total, bercampur. List biasa
        membuat total lambat, list jumlah berjalan membuat add lambat. Kamu butuh sesuatu di tengahnya: jumlah
        per blok.
    """
    pass


class Memory:
    """
    Exercise 7 / Soal 7: Remember only what is still in use (LRU cache).
    EN: load is a slow function, for example one that reads from the internet. Write these methods:
            Memory(size, load)     size: how many answers fit into the memory (at least 1)
            get(key)               returns load(key), but calls load only if the answer isn't in the memory.
                                   If the memory is full, forget the answer that nobody has asked for the
                                   longest
        All steps must be fast, also with 20000 answers in the memory. A dict remembers the order in which the
        keys were put in.
    ID: load adalah fungsi yang lambat, misalnya yang membaca dari internet. Tulis method berikut:
            Memory(size, load)     size: berapa jawaban yang muat di dalam ingatan (minimal 1)
            get(key)               mengembalikan load(key), tapi memanggil load hanya kalau jawabannya tidak
                                   ada di ingatan. Kalau ingatannya penuh, lupakan jawaban yang paling lama
                                   tidak ditanyakan
        Semua langkahnya harus cepat, juga dengan 20000 jawaban di dalam ingatan. Dict mengingat urutan key
        dimasukkan.
    """
    pass


def critical_path(tasks):
    """
    Exercise 8 / Soal 8: Which delay hurts?
    EN: tasks: name -> (days, list of the tasks that must be finished before). Tasks that don't wait for each
        other can run at the same time. Return a tuple (days, critical): how many days the whole project needs
        at least, and a sorted list of the critical tasks. A task is critical if the whole project takes
        longer as soon as this task takes one day longer. There are no circles, every name in the lists is
        also a key, and every task takes at least 1 day.
    ID: tasks: nama -> (hari, list berisi tugas yang harus selesai sebelumnya). Tugas yang tidak saling
        menunggu bisa berjalan bersamaan. Kembalikan tuple (hari, kritis): minimal berapa hari seluruh
        proyeknya, dan list terurut berisi tugas yang kritis. Sebuah tugas kritis kalau seluruh proyek menjadi
        lebih lama begitu tugas ini lebih lama satu hari. Tidak ada lingkaran, setiap nama di dalam list juga
        merupakan key, dan setiap tugas butuh minimal 1 hari.
    Example / Contoh: critical_path({"buy": (2, []), "cook": (3, ["buy"]), "clean": (1, ["buy"])})
        -> (5, ["buy", "cook"])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def assign(wishes):
    """
    Exercise 9 / Soal 9 (Challenge): Everybody gets a job, if possible.
    EN: wishes: person -> list of the jobs that this person can do. Every person gets at most one job, and
        every job at most one person. Return a dict person -> job with as many persons as possible; every best
        solution counts. If a job is already taken, ask the one who has it: could you take another one?
    ID: wishes: orang -> list pekerjaan yang bisa dilakukan orang itu. Setiap orang mendapat maksimal satu
        pekerjaan, dan setiap pekerjaan maksimal satu orang. Kembalikan dict orang -> pekerjaan dengan orang
        sebanyak mungkin; setiap solusi terbaik diterima. Kalau sebuah pekerjaan sudah diambil, tanyakan ke
        yang memilikinya: bisakah kamu mengambil yang lain?
    Example / Contoh: assign({"Ani": ["lab", "library"], "Budi": ["lab"]})   -> {"Ani": "library", "Budi": "lab"}
    """
    pass


def biggest_flow(pipes, source, sink):
    """
    Exercise 10 / Soal 10 (Challenge): How much water fits through the city?
    EN: pipes: (from, to) -> how many liters per second fit through this pipe, a whole number, only in this
        direction. Water starts at source and must arrive at sink. In all other places, as much flows in as
        out. Return how many liters per second can arrive at most. Look for a way with free space, and send as
        much as fits. This also creates free space BACKWARD in the same pipes: a later way may send water
        back, which only means that less flows forward. Always take the shortest way, then a few rounds are
        enough.
    ID: pipes: (dari, ke) -> berapa liter per detik yang muat di pipa ini, bilangan bulat, hanya ke arah ini.
        Air mulai dari source dan harus sampai di sink. Di semua tempat lain, yang masuk sama banyak dengan
        yang keluar. Kembalikan maksimal berapa liter per detik yang bisa sampai. Cari jalan yang masih punya
        ruang, lalu kirim sebanyak yang muat. Ini juga menciptakan ruang ke arah SEBALIKNYA di pipa yang sama:
        jalan berikutnya boleh mengirim air kembali, yang hanya berarti lebih sedikit air yang mengalir maju.
        Selalu ambil jalan terpendek, maka beberapa putaran sudah cukup.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

WORDS = {"makan": 90, "makanan": 60, "malam": 80, "mahasiswa": 75, "mahal": 40, "main": 70, "mana": 85, "mandi": 30, "belajar": 95, "besok": 88, "beli": 66, "berapa": 77, "besar": 50, "python": 65, "pagi": 72, "pasar": 35, "kampus": 81, "kantin": 58, "kapan": 79, "kuliah": 92, "kopi": 68, "tugas": 97, "tidur": 83, "teman": 74, "tempat": 45}


def type_words():
    machine = Autocomplete(WORDS)
    while True:
        start = input("Type a few letters (empty = stop) / Ketik beberapa huruf (kosong = berhenti): ").strip().lower()
        if not start:
            return
        print("  " + (", ".join(machine.suggest(start, 3)) or "-"))


def project():
    tasks = {"ide": (2, []), "desain": (4, ["ide"]), "database": (3, ["ide"]), "halaman web": (5, ["desain"]), "server": (6, ["database"]), "logo": (2, ["desain"]), "gabungkan": (2, ["halaman web", "server"]), "uji coba": (3, ["gabungkan", "logo"]), "poster": (3, ["logo"])}
    days, critical = critical_path(tasks)
    print(f"{days} days / hari. # = critical, a delay hurts / kritis, keterlambatan terasa\n")
    ends = {}
    for name in study_order({name: before for name, (_, before) in tasks.items()}):
        long, before = tasks[name]
        begin = max((ends[other] for other in before), default=0)
        ends[name] = begin + long
        print(f"{name:<12} {' ' * begin}{('#' if name in critical else '-') * long}")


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


def _test_order(t):
    for needs, expected in (({"ML": ["Stats", "Python"], "Stats": ["Math"]}, ["Math", "Python", "Stats", "ML"]), ({}, []), ({"c": [], "a": [], "b": []}, ["a", "b", "c"]), ({"a": ["z"], "b": []}, ["b", "z", "a"]), ({"d": ["b", "c"], "b": ["a"], "c": ["a"]}, ["a", "b", "c", "d"]), ({"b": ["a", "a"], "c": ["b"]}, ["a", "b", "c"]), ({"a": ["m"], "m": ["x"], "c": []}, ["c", "x", "m", "a"])):
        t.case(f"study_order({needs})", study_order, (needs,), expected)
    long = {f"c{number:05}": [f"c{number + 1:05}"] for number in range(20000)}
    t.case("study_order(20001 courses in a chain)", study_order, (long,), [f"c{number:05}" for number in range(20000, -1, -1)])
    for needs in ({"a": ["b"], "b": ["a"]}, {"a": ["a"]}, {"x": [], "a": ["c", "x"], "b": ["a"], "c": ["b"]}):
        label = f"study_order({needs})"
        try:
            got = t.call(label, study_order, needs)
        except ValueError:
            continue
        t.fail(label, f"there is a circle, expected a ValueError, got {got!r}")


def _steps(t, thing, steps):
    """Call the methods one after the other and compare every answer."""
    done = ""
    for method, args, expected in steps:
        done += f".{method}({', '.join(map(repr, args))})" if len(done) < 150 else "."
        t.current = f"...{done[-150:]}"
        got = getattr(thing, method)(*args)
        if expected != "-":
            problem = _difference(expected, got)
            if problem:
                t.fail(t.current, problem)
                return


def _test_teams(t):
    t.current = "Teams()"
    _steps(t, Teams(), [("same", ("Ani", "Budi"), False), ("same", ("Ani", "Ani"), True), ("size", ("Ani",), 1), ("join", ("Ani", "Budi"), True), ("same", ("Budi", "Ani"), True), ("size", ("Budi",), 2), ("join", ("Budi", "Ani"), False), ("size", ("Ani",), 2), ("join", ("Citra", "Dedi"), True), ("same", ("Ani", "Citra"), False), ("join", ("Dedi", "Budi"), True), ("same", ("Ani", "Citra"), True), ("size", ("Citra",), 4), ("join", ("Ani", "Dedi"), False), ("join", ("Eka", "Eka"), False), ("size", ("Eka",), 1), ("size", ("Ani",), 4)])
    _steps(t, Teams(), [("same", ("Ani", "Budi"), False), ("size", ("Ani",), 1)])
    if t.problem:
        return
    for name, pairs in (("a chain", [(number, number + 1) for number in range(60000)]), ("the other way", [(number + 1, number) for number in range(60000)]), ("around person 0", [(0, number) for number in range(1, 60001)])):
        teams = Teams()
        t.current = f"60000 calls of join   ({name})"
        t.ok(t.current, all([teams.join(a, b) for a, b in pairs]), "every one of these calls should return True")
        t.ok(t.current, all(teams.same(0, number) for number in range(0, 60001, 3)) and teams.size(77) == 60001, "now all 60001 people should be in one team")


def _connected(cables, chosen):
    beside = {}
    for _, a, b in chosen:
        beside.setdefault(a, []).append(b)
        beside.setdefault(b, []).append(a)
    places = {place for _, a, b in cables for place in (a, b)}
    row = [next(iter(places))] if places else []
    seen = set(row)
    for place in row:
        for other in beside.get(place, []):
            if other not in seen:
                seen.add(other)
                row.append(other)
    return seen == places


def _prim(cables):
    """The lowest cost, found by growing one network."""
    beside = {}
    for cost, a, b in cables:
        beside.setdefault(a, []).append((cost, b))
        beside.setdefault(b, []).append((cost, a))
    begin = next(iter(beside))
    seen, total, heap = {begin}, 0, list(beside[begin])
    heapq.heapify(heap)
    while heap:
        cost, place = heapq.heappop(heap)
        if place not in seen:
            seen.add(place)
            total += cost
            for more in beside[place]:
                heapq.heappush(heap, more)
    return total


def _test_cables(t):
    rng = random.Random(2)
    many = [(rng.randrange(1, 1000), number, rng.randrange(number)) for number in range(1, 5000)] + [(rng.randrange(1, 1000), *rng.sample(range(5000), 2)) for _ in range(20000)]
    for name, cables in (("", [(3, "A", "B"), (1, "B", "C"), (2, "A", "C")]), ("", [(5, "A", "B")]), ("", [(1, "A", "B"), (1, "C", "D"), (9, "A", "D"), (8, "B", "C"), (7, "A", "B")]), ("", [(4, "A", "B"), (4, "B", "C"), (4, "C", "D"), (4, "D", "A"), (3, "A", "C")]), ("", []), ("24999 cables", many)):
        label = f"cheapest_cables({name or cables})"
        got = t.call(label, cheapest_cables, cables)
        t.ok(label, isinstance(got, list), f"expected a list of cables, got {got!r}")
        if t.problem:
            return
        known = set(cables)
        strange = next((cable for cable in got if cable not in known), None)
        t.ok(label, strange is None, f"the result contains a cable that doesn't exist: {strange}")
        if t.problem:
            return
        t.ok(label, _connected(cables, got), f"with these cables, not all buildings are connected: {str(got)[:120]}")
        cost, best = sum(cable[0] for cable in got), _prim(cables) if cables else 0
        t.ok(label, cost == best, f"it costs {cost}, but {best} is possible")
        t.ok(label, [cable[0] for cable in got] == sorted(cable[0] for cable in got), "the cheapest cable should come first")
    for cables in ([(1, "A", "B"), (1, "C", "D")], [(2, "A", "B"), (3, "B", "A"), (1, "X", "Y")]):
        t.case(f"cheapest_cables({cables})", cheapest_cables, (cables,), None)


def _test_autocomplete(t):
    small = {"makan": 9, "malam": 7, "makanan": 9, "main": 2, "tugas": 12, "ma": 1}
    copy_of = dict(small)
    t.current = f"Autocomplete({small})"
    machine = Autocomplete(small)
    _steps(t, machine, [("suggest", ("ma", 3), ["makan", "makanan", "malam"]), ("suggest", ("mak", 5), ["makan", "makanan"]), ("suggest", ("ma", 9), ["makan", "makanan", "malam", "main", "ma"]), ("suggest", ("x", 3), []), ("suggest", ("tugasku", 3), []), ("suggest", ("", 2), ["tugas", "makan"]), ("suggest", ("ma", 1), ["makan"]), ("suggest", ("z", 1), []), ("suggest", ("ma", 3), ["makan", "makanan", "malam"])])
    t.ok("Autocomplete(words)", small == copy_of, "your class CHANGED the dict it received")
    rng = random.Random(9)
    words = {"".join(rng.choice("abcdefgh") for _ in range(8)): rng.randrange(1000) for _ in range(50000)}
    t.current = "Autocomplete(50000 words)"
    machine = Autocomplete(words)
    groups = {}
    for word in words:
        groups.setdefault(word[:4], []).append(word)
    for start in rng.sample(sorted(groups), 3000):
        t.current = f"suggest({start!r}, 3) with 50000 words"
        expected = sorted(groups[start], key=lambda word: (-words[word], word))[:3]
        got = machine.suggest(start, 3)
        if got != expected:
            t.fail(t.current, f"expected {expected}, got {got!r}")
            return


def _test_melody(t):
    rng = random.Random(1)
    for notes, melody in (([1, 2, 1, 2, 1], [1, 2, 1]), ([5, 5, 5, 5], [5, 5]), ([1, 2, 3], [4]), ([1, 2, 3], [3]), ([], [1]), ([1, 2], [1, 2, 3]), ([1, 1, 2, 1, 1, 1, 2], [1, 1, 2]), ([1, 1, 1, 2, 1, 1, 2, 2], [1, 1, 2, 2]), ([7, 7, 8, 7, 7, 7, 8, 7, 7, 8], [7, 7, 8, 7, 7, 8]), *(([rng.randrange(2) for _ in range(40)], [rng.randrange(2) for _ in range(size)]) for size in (1, 2, 3, 4, 5, 6) for _ in range(6))):
        t.case(f"find_melody({notes}, {melody})", find_melody, (notes, melody), [place for place in range(len(notes) - len(melody) + 1) if notes[place:place + len(melody)] == melody])
    for name, notes, melody, expected in (("the last note is different", [1] * 100000, [1] * 50000 + [2], []), ("always the same note", [1] * 100000, [1] * 50000, list(range(50001))), ("one other note at the start", [1] * 100000, [2] + [1] * 50000, [])):
        label = f"find_melody(100000 notes, {len(melody)} notes)   ({name})"
        got = t.call(label, find_melody, notes, melody)
        t.ok(label, got == expected, f"expected a list with {len(expected)} places, got {str(got)[:80]}")


def _test_sales(t):
    t.current = "Sales(5)"
    _steps(t, Sales(5), [("total", (0, 4), 0), ("add", (1, 10), "-"), ("add", (4, 5), "-"), ("total", (0, 4), 15), ("total", (1, 1), 10), ("total", (2, 3), 0), ("add", (1, -4), "-"), ("total", (0, 1), 6), ("add", (0, 1), "-"), ("total", (0, 0), 1), ("total", (0, 3), 7), ("total", (4, 4), 5), ("add", (3, 2), "-"), ("total", (3, 4), 7)])
    if t.problem:
        return
    _steps(t, Sales(1), [("add", (0, 3), "-"), ("total", (0, 0), 3)])
    rng, plain, shop = random.Random(7), [0] * 40, Sales(40)
    for _ in range(400):
        day, amount = rng.randrange(40), rng.randrange(-5, 20)
        plain[day] += amount
        shop.add(day, amount)
        first = rng.randrange(40)
        last = rng.randrange(first, 40)
        t.current = f"total({first}, {last}) after many calls of add"
        t.ok(t.current, shop.total(first, last) == sum(plain[first:last + 1]), f"expected {sum(plain[first:last + 1])}, got {shop.total(first, last)}")
    t.current = "Sales(100000) with 50000 calls of add and total"
    shop, added = Sales(100000), 0
    for number in range(50000):
        shop.add(99999 - number, 2)
        added += 2
        if t.problem is None and shop.total(number, 99999) != added:
            t.fail(t.current, f"total({number}, 99999) should be {added}, got {shop.total(number, 99999)}")
            return


def _test_memory(t):
    calls = []

    def load(key):
        calls.append(key)
        return None if key == "nothing" else f"answer {key}"
    for size, asked, loaded in ((2, "ababcab", "abcab"), (2, "abacbab", "abcba"), (1, "aabba", "aba"), (3, "abcadbae", "abcdbe"), (3, "aaaa", "a")):
        calls.clear()
        t.current = f"Memory({size}, load)"
        memory = Memory(size, load)
        for number, key in enumerate(asked):
            t.current = f"Memory({size}, load), then get for each letter of {asked[:number + 1]!r}"
            got = memory.get(key)
            t.ok(t.current, got == f"answer {key}", f"get({key!r}) should return 'answer {key}', got {got!r}")
        t.ok(t.current, "".join(calls) == loaded, f"load should be called for {loaded!r}, but it was called for {''.join(calls)!r}")
        if t.problem:
            return
    calls.clear()
    memory = Memory(2, load)
    t.current = "get('nothing') twice, load returns None"
    t.ok(t.current, [memory.get("nothing"), memory.get("nothing")] == [None, None] and len(calls) == 1, f"None is also an answer, so load should be called once, but it was called {len(calls)} times")
    calls.clear()
    memory = Memory(20000, load)
    t.current = "Memory(20000, load), then 120000 calls of get"
    for number in range(20000):
        memory.get(number)
    for number in range(100000):
        memory.get(19999 - number % 2)
    t.ok(t.current, len(calls) == 20000, f"load should be called 20000 times, but it was called {len(calls)} times")


def _test_critical(t):
    def plain(tasks):
        known = {}

        def end(name):
            if name not in known:
                known[name] = tasks[name][0] + max((end(other) for other in tasks[name][1]), default=0)
            return known[name]
        return max((end(name) for name in tasks), default=0)
    rng = random.Random(3)
    plans = [{"buy": (2, []), "cook": (3, ["buy"]), "clean": (1, ["buy"])}, {"a": (1, [])}, {}, {"a": (2, []), "b": (2, [])}, {"a": (2, []), "b": (3, [])}, {"a": (1, []), "b": (4, ["a"]), "c": (2, ["a"]), "d": (2, ["c"]), "e": (1, ["b", "d"])}, {"z": (1, ["y"]), "y": (1, ["x"]), "x": (1, []), "w": (2, ["x"]), "v": (1, ["x", "y"])}]
    for _ in range(8):
        plans.append({name: (rng.randrange(1, 6), rng.sample("abcdefghi"[:number], rng.randrange(min(number, 3) + 1))) for number, name in enumerate("abcdefghi")})
    for tasks in plans:
        total = plain(tasks)
        t.case(f"critical_path({tasks})", critical_path, (tasks,), (total, sorted(name for name, (days, before) in tasks.items() if plain({**tasks, name: (days + 1, before)}) > total)))


def _test_assign(t):
    def most(people, taken=frozenset()):
        if not people:
            return 0
        return max([most(people[1:], taken)] + [1 + most(people[1:], taken | {job}) for job in people[0] if job not in taken])
    rng = random.Random(12)
    cases = [{"Ani": ["lab", "library"], "Budi": ["lab"]}, {}, {"Ani": []}, {"Ani": ["a"], "Budi": ["a"], "Citra": ["a", "b"]}, {"A": [1, 2], "B": [1, 3], "C": [1], "D": [3, 4]}]
    cases += [{person: rng.sample(range(6), rng.randrange(1, 4)) for person in "ABCDEFG"} for _ in range(12)]
    count = 300
    domino = {number: [number + 1, number] if number + 1 < count else [number, 0] for number in range(count)}
    domino[count] = [0]
    for wishes, best in [(wishes, most(list(wishes.values()))) for wishes in cases] + [(domino, count)]:
        label = f"assign({wishes if len(wishes) < 9 else '301 people, 300 jobs'})"
        got = t.call(label, assign, wishes)
        t.ok(label, isinstance(got, dict), f"expected a dict person -> job, got {got!r}")
        if t.problem:
            return
        wrong = next((person for person, job in got.items() if person not in wishes or job not in wishes[person]), None)
        t.ok(label, wrong is None, f"{wrong} can't do the job {got.get(wrong)!r}")
        t.ok(label, len(set(got.values())) == len(got), "two people have the same job")
        t.ok(label, len(got) == best, f"{len(got)} people have a job, but {best} are possible: {str(got)[:100]}")


def _test_flow(t):
    def smallest_cut(pipes, source, sink):
        others = sorted({place for pipe in pipes for place in pipe} - {source, sink})
        best = None
        for number in range(2 ** len(others)):
            side = {source} | {place for bit, place in enumerate(others) if number >> bit & 1}
            cut = sum(liters for (a, b), liters in pipes.items() if a in side and b not in side)
            best = cut if best is None else min(best, cut)
        return best
    rng = random.Random(5)
    cases = [{("s", "a"): 3, ("a", "t"): 2}, {("s", "t"): 5, ("s", "a"): 4, ("a", "t"): 9}, {("s", "a"): 1, ("s", "b"): 1, ("a", "b"): 1, ("a", "t"): 1, ("b", "t"): 1}, {("a", "s"): 5, ("t", "a"): 5}, {("s", "a"): 5, ("b", "t"): 5}, {("s", "a"): 4, ("a", "b"): 3, ("b", "a"): 2, ("b", "t"): 6, ("s", "b"): 1},
             {("s", "a"): 10 ** 9, ("s", "b"): 10 ** 9, ("a", "b"): 1, ("a", "t"): 10 ** 9, ("b", "t"): 10 ** 9}, {("s", "a"): 1, ("s", "b"): 1, ("a", "c"): 1, ("a", "d"): 1, ("b", "c"): 1, ("c", "t"): 1, ("d", "t"): 1},
             {("s", "a"): 2, ("a", "d"): 2, ("d", "t"): 2, ("a", "x"): 2, ("x", "y"): 2, ("y", "t"): 2, ("s", "p"): 2, ("p", "q"): 2, ("q", "d"): 2}]      # the shortest way is a trap / jalan terpendeknya jebakan
    cases += [{(a, b): rng.randrange(1, 9) for a in "sabcdt" for b in "sabcdt" if a != b and rng.random() < 0.45} for _ in range(15)]
    for pipes in cases:
        t.case(f"biggest_flow({pipes}, 's', 't')", biggest_flow, (pipes, "s", "t"), smallest_cut(pipes, "s", "t"))


if __name__ == "__main__":
    if "--type" in sys.argv:
        type_words()
        raise SystemExit
    if "--project" in sys.argv:
        project()
        raise SystemExit
    _check_all("Topic 58", [
        (study_order, _test_order, (), ()),
        (Teams, _test_teams, (), ()),
        (cheapest_cables, _test_cables, (), ()),
        (Autocomplete, _test_autocomplete, (), ()),
        (find_melody, _test_melody, (), ()),
        (Sales, _test_sales, (), ()),
        (Memory, _test_memory, (), ()),
        (critical_path, _test_critical, (), ()),
        (assign, _test_assign, (), ()),
        (biggest_flow, _test_flow, (), ()),
    ])
