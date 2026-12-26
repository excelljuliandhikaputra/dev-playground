"""
Topic 78 - Simulate the World Exercises (UNSOLVED)
Topik 78 - Latihan Simulasi Dunia (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python simulation_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python simulation_exercises_solved.py --world
       Your Exercises 3, 5, and 6 show an epidemic, a queue, and a traffic jam that nobody caused.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python simulation_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python simulation_exercises_solved.py --world
       Soal 3, 5, dan 6 buatanmu menampilkan epidemi, antrean, dan kemacetan yang tidak disebabkan siapa pun.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Round only the result, never in the middle of a simulation.
      Bulatkan hasilnya saja, jangan pernah di tengah simulasi.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as simulation_exercises_solved.py. / Simpan jawabanmu sebagai simulation_exercises_solved.py.
"""

import heapq
import random
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def dice(seed, count):
    """
    Exercise 1 / Soal 1: A computer can't throw dice.
    EN: It can only calculate numbers that look like luck. Start with x = seed. For every throw, first
        calculate the new
            x = (1103515245 * x + 12345) % 2147483648
        and then the die: x // 65536 % 6 + 1. Return the list of the first `count` dice. (The same seed always
        gives the same dice. That is how you repeat a simulation exactly.)
    ID: Komputer hanya bisa menghitung angka yang terlihat seperti kebetulan. Mulai dengan x = seed. Untuk
        setiap lemparan, pertama hitung
            x = (1103515245 * x + 12345) % 2147483648
        yang baru, lalu dadunya: x // 65536 % 6 + 1. Kembalikan list berisi `count` dadu pertama. (Seed yang
        sama selalu memberi dadu yang sama. Begitulah caranya mengulang simulasi dengan tepat.)
    Example / Contoh: dice(1, 5)   -> [3, 5, 4, 2, 2]
    """
    pass


def pick(weights, lucky):
    """
    Exercise 2 / Soal 2: The wheel of fortune.
    EN: weights is a dictionary: name -> weight, for example {"sun": 5, "rain": 3, "fog": 2}. Imagine a wheel
        on which "sun" has 5 of 10 parts, then comes "rain" with 3 parts, then "fog". lucky is a number from 0
        up to (but not including) 1: how far the wheel turned. Return the name where it stops. The border
        between two parts belongs to the second one.
    ID: weights adalah dictionary: nama -> bobot, misalnya {"sun": 5, "rain": 3, "fog": 2}. Bayangkan sebuah
        roda yang "sun"-nya punya 5 dari 10 bagian, lalu "rain" dengan 3 bagian, lalu "fog". lucky adalah
        angka dari 0 sampai (tapi tidak termasuk) 1: seberapa jauh roda itu berputar. Kembalikan nama tempat
        roda itu berhenti. Batas di antara dua bagian termasuk bagian yang kedua.
    Example / Contoh: pick({"sun": 5, "rain": 3, "fog": 2}, 0.7)   -> "rain",   pick({"sun": 5, "rain": 3,
        "fog": 2}, 0.5)
        -> "rain"
    """
    pass


def epidemic(people, sick, infect, recover, days):
    """
    Exercise 3 / Soal 3: Why does it explode, and why does it stop? (the SIR model)
    EN: At the beginning, `sick` of the `people` are sick, all others are healthy. Every day, calculate both
        numbers from the evening before:
            new sick people  = infect * healthy * sick / people
            people who get well = recover * sick
        New sick people aren't healthy any more. People who got well can't get sick again. Work with decimal
        numbers, a "half" sick person is fine. Return a tuple of three whole numbers: the day with the most
        sick people (the beginning is day 0; if two days are equal, the earlier one), how many are sick on
        this day, and how many people were never sick after `days` days. Use round() for the last two.
    ID: Di awal, `sick` dari `people` orang sakit, yang lain sehat. Setiap hari, hitung kedua angka ini dari
        malam sebelumnya:
            orang yang baru sakit = infect * healthy * sick / people
            orang yang sembuh = recover * sick
        Orang yang baru sakit tidak lagi sehat. Orang yang sudah sembuh tidak bisa sakit lagi. Bekerjalah
        dengan angka desimal, orang sakit "setengah" tidak apa-apa. Kembalikan tuple berisi tiga bilangan
        bulat: hari dengan orang sakit terbanyak (awalnya adalah hari 0; kalau dua hari sama, yang lebih
        awal), berapa yang sakit di hari itu, dan berapa orang yang tidak pernah sakit setelah `days` hari.
        Pakai round() untuk dua yang terakhir.
    Example / Contoh: epidemic(1000, 10, 0.5, 0.1, 100)   -> (17, 509, 4)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def life_step(alive):
    """
    Exercise 4 / Soal 4: The Game of Life.
    EN: The world is an endless grid. alive is a set of tuples (row, column): the cells that are alive. Every
        cell has 8 neighbors. In the next step, a cell is alive if it has exactly 3 living neighbors, or if it
        is alive now and has exactly 2. All other cells are dead. Return the new set. (From these two rules
        come gliders, oscillators, and even whole computers.)
    ID: Dunianya adalah kotak-kotak tanpa ujung. alive adalah set berisi tuple (row, column): sel yang hidup.
        Setiap sel punya 8 tetangga. Di langkah berikutnya, sebuah sel hidup kalau punya tepat 3 tetangga
        hidup, atau kalau sel itu sekarang hidup dan punya tepat 2. Semua sel lain mati. Kembalikan set yang
        baru. (Dari dua aturan ini muncul glider, osilator, dan bahkan komputer utuh.)
    Example / Contoh: life_step({(1, 0), (1, 1), (1, 2)})   -> {(0, 1), (1, 1), (2, 1)}
    """
    pass


def waiting_times(customers, desks):
    """
    Exercise 5 / Soal 5: One more cash desk?
    EN: customers is a list of tuples (arrival, minutes), in the order in which they arrive: when somebody
        comes, and how long the cash desk needs for them. There is one line for all `desks` cash desks. The
        first person in the line goes to the desk that is free first. Return a list: how long each customer
        waits in the line.
    ID: customers adalah list berisi tuple (arrival, minutes), sesuai urutan kedatangan: kapan seseorang
        datang, dan berapa lama kasir membutuhkan waktu untuknya. Ada satu antrean untuk semua `desks` kasir.
        Orang pertama di antrean pergi ke kasir yang paling dulu kosong. Kembalikan list: berapa lama setiap
        pelanggan menunggu di antrean.
    Example / Contoh: waiting_times([(0, 5), (1, 5), (2, 1)], 1)   -> [0, 4, 8],   waiting_times([(0, 5), (1,
        5), (2, 1)], 2)
        -> [0, 0, 3]
    """
    pass


def traffic_step(road, top, slow):
    """
    Exercise 6 / Soal 6: A traffic jam out of nothing.
    EN: road is a ring road: a list in which every place is None (empty) or the speed of the car there. Cars
        drive to the right, and after the last place comes the first one again. Calculate the new speed of
        every car in these three steps:
            1. It gets 1 faster, but not faster than `top`.
            2. It isn't faster than the number of empty places before the next car.
            3. If its place (index) is in the set `slow`, the driver isn't paying attention: 1 slower, but not
               below 0.
        Then all cars move at the same time, as many places as their new speed. Return the new road.
    ID: road adalah jalan melingkar: list yang setiap tempatnya berisi None (kosong) atau kecepatan mobil di
        sana. Mobil berjalan ke kanan, dan setelah tempat terakhir kembali ke tempat pertama. Hitung kecepatan
        baru setiap mobil dalam tiga langkah ini:
            1. Mobil itu menjadi 1 lebih cepat, tapi tidak lebih cepat dari `top`.
            2. Mobil itu tidak lebih cepat dari jumlah tempat kosong sebelum mobil berikutnya.
            3. Kalau tempatnya (index) ada di set `slow`, sopirnya sedang melamun: 1 lebih lambat, tapi tidak
               di bawah 0.
        Lalu semua mobil bergerak pada saat yang sama, sebanyak kecepatan barunya. Kembalikan jalan yang baru.
    Example / Contoh: traffic_step([1, None, None, 0, None], 5, set())   -> [None, None, 2, None, 1]
    """
    pass


def long_run(table):
    """
    Exercise 7 / Soal 7: The weather in a thousand days (Markov chain).
    EN: table says what comes after what, for example {"sun": {"sun": 0.8, "rain": 0.2}, "rain": {"sun": 0.4,
        "rain": 0.6}}: after a sunny day, the next day is rainy with a chance of 0.2. A state that isn't in
        the inner dictionary has the chance 0. Begin with the same share for every state. In every step, each
        state gives its share to the next states, divided by the chances. Do 1000 steps and return a
        dictionary: state -> share, rounded to 4 places, in the order of table.
    ID: table mengatakan apa yang datang setelah apa, misalnya {"sun": {"sun": 0.8, "rain": 0.2}, "rain":
        {"sun": 0.4, "rain": 0.6}}: setelah hari cerah, hari berikutnya hujan dengan peluang 0.2. Keadaan yang
        tidak ada di dictionary bagian dalam punya peluang 0. Mulai dengan bagian yang sama untuk setiap
        keadaan. Di setiap langkah, setiap keadaan memberikan bagiannya ke keadaan berikutnya, dibagi menurut
        peluangnya. Lakukan 1000 langkah dan kembalikan dictionary: keadaan -> bagian, dibulatkan 4 angka,
        sesuai urutan table.
    Example / Contoh: long_run({"sun": {"sun": 0.8, "rain": 0.2}, "rain": {"sun": 0.4, "rain": 0.6}})
        -> {"sun": 0.6667, "rain": 0.3333}
    """
    pass


def run_stock(start, demand, order_point, order_size, delivery):
    """
    Exercise 8 / Soal 8: Never sell out, never drown in boxes.
    EN: A shop has `start` pieces. demand is a list: how many pieces the customers want on each day. Every
        day, this happens in this order:
            1. Orders that are due today arrive.
            2. Customers buy. If there isn't enough, they buy what is there, and the rest is lost.
            3. In the evening, count the stock and everything that is still on its way. If this is
               `order_point` or less, order `order_size` pieces. They arrive `delivery` days later (1 =
               tomorrow).
        Return a tuple: how many pieces were lost altogether, how often you ordered, and the stock after the
        last day (without what is on its way).
    ID: Sebuah toko punya `start` buah. demand adalah list: berapa buah yang diinginkan pelanggan di setiap
        hari. Setiap hari, ini terjadi dengan urutan ini:
            1. Pesanan yang jatuh tempo hari ini datang.
            2. Pelanggan membeli. Kalau tidak cukup, mereka membeli yang ada, dan sisanya hilang.
            3. Di malam hari, hitung stok dan semua yang masih di jalan. Kalau jumlahnya `order_point` atau
               kurang, pesan `order_size` buah. Pesanan itu datang `delivery` hari kemudian (1 = besok).
        Kembalikan tuple: berapa buah yang hilang seluruhnya, berapa kali kamu memesan, dan stok setelah hari
        terakhir (tanpa yang masih di jalan).
    Example / Contoh: run_stock(5, [3, 3, 3], 2, 10, 1)   -> (0, 1, 6)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def find_loop(step, start):
    """
    Exercise 9 / Soal 9 (Challenge): Haven't we been here before?
    EN: step is a function: it gets a state and returns the next one. If the world has only a limited number
        of states, it must come back to an old state some time, and from there everything repeats. Return a
        tuple: how many steps after the start the loop begins, and how long the loop is. States are things
        that can be the key of a dictionary. There can be 200,000 steps.
    ID: step adalah fungsi: menerima sebuah keadaan dan mengembalikan yang berikutnya. Kalau dunianya hanya
        punya jumlah keadaan yang terbatas, suatu saat dunia itu pasti kembali ke keadaan lama, dan dari sana
        semuanya berulang. Kembalikan tuple: berapa langkah setelah awal sampai putarannya dimulai, dan
        seberapa panjang putarannya. Keadaan adalah sesuatu yang bisa menjadi key di dictionary. Bisa ada
        200.000 langkah.
    Example / Contoh: find_loop(lambda x: x * 2 % 12, 1)   -> (2, 2)   (1, 2, 4, 8, 4, 8, ...)
    """
    pass


def emergency(patients, doctors):
    """
    Exercise 10 / Soal 10 (Challenge): The emergency room.
    EN: patients is a list of tuples (arrival, urgency, minutes), in the order in which they arrive. Urgency 1
        is the worst. When a doctor is free, they take the most urgent patient who is already there; if two
        are equally urgent, the one who is earlier in the list. A doctor always finishes a patient before the
        next one. If patients arrive at the same moment in which a doctor gets free, they are already there.
        Return a list: at what time the treatment of each patient begins, in the order of patients. There can
        be 20,000 patients.
    ID: patients adalah list berisi tuple (arrival, urgency, minutes), sesuai urutan kedatangan. Urgency 1
        adalah yang paling parah. Saat seorang dokter kosong, dokter itu mengambil pasien paling mendesak yang
        sudah ada di sana; kalau dua pasien sama mendesaknya, yang lebih dulu di list. Dokter selalu
        menyelesaikan satu pasien sebelum yang berikutnya. Kalau pasien datang tepat pada saat seorang dokter
        kosong, mereka sudah ada di sana. Kembalikan list: jam berapa perawatan setiap pasien dimulai, sesuai
        urutan patients. Bisa ada 20.000 pasien.
    Example / Contoh: emergency([(0, 3, 10), (1, 3, 5), (2, 1, 5)], 1)   -> [0, 15, 10]
    """
    pass


# ---------------------------------------------------------------------------
# --world: three small worlds / tiga dunia kecil
# ---------------------------------------------------------------------------

def show_world():
    print("An epidemic with 1000 people / Epidemi dengan 1000 orang")
    for infect in (0.5, 0.3, 0.2, 0.1):
        day, most, never = epidemic(1000, 10, infect, 0.1, 400)
        print(f"   infect {infect}: day/hari {day:>3} {'#' * (most // 15):<30} {most:>3} sick/sakit, never/tidak pernah: {never}")
    rng = random.Random(3)
    customers, time = [], 0
    for _ in range(300):
        time += rng.randint(1, 5)
        customers.append((time, rng.randint(2, 9)))
    print("\n300 customers / pelanggan")
    for desks in (1, 2, 3):
        waits = waiting_times(customers, desks)
        print(f"   {desks} desks/kasir: {sum(waits) / len(waits):>6.1f} minutes on average / menit rata-rata, longest/terlama {max(waits)}")
    print("\nA ring road from above, time goes down / Jalan melingkar dari atas, waktu berjalan ke bawah")
    road = [0 if place % 4 == 0 else None for place in range(76)]
    for step in range(48):
        if step >= 24:
            print("   " + "".join("." if speed is None else str(speed) for speed in road))
        road = traffic_step(road, 5, {place for place in range(len(road)) if rng.random() < 0.25})
    print("   0 = standing / berhenti. The jam moves backwards! / Kemacetannya bergerak mundur!")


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


def _test_dice(t):
    for seed, count, expected in ((1, 5, [3, 5, 4, 2, 2]), (42, 12, [2, 6, 6, 4, 3, 2, 4, 5, 2, 2, 3, 1]), (0, 3, [1, 1, 5]), (2147483647, 6, [6, 6, 5, 1, 2, 3]), (7, 0, []), (12345678, 1, [4])):
        t.case(f"dice({seed}, {count})", dice, (seed, count), expected)


def _test_pick(t):
    weather = {"sun": 5, "rain": 3, "fog": 2}
    for weights, lucky, expected in ((weather, 0.7, "rain"), (weather, 0.5, "rain"), (weather, 0, "sun"), (weather, 0.49, "sun"), (weather, 0.99, "fog"), (weather, 0.81, "fog"), ({"a": 1}, 0.999, "a"), ({"a": 0, "b": 2}, 0, "b"), ({"a": 1, "b": 0, "c": 1}, 0.5, "c"), ({"a": 0.25, "b": 0.25, "c": 0.5}, 0.25, "b"), ({"a": 30, "b": 10}, 0.75, "b"), ({"a": 30, "b": 10}, 0.74, "a")):
        t.case(f"pick({weights}, {lucky})", pick, (weights, lucky), expected)


def _test_epidemic(t):
    for people, sick, infect, recover, days, expected in ((1000, 10, 0.5, 0.1, 100, (17, 509, 4)), (1000, 10, 0.05, 0.1, 50, (0, 10, 981)), (100, 1, 0.9, 0.2, 10, (10, 50, 17)), (50000, 3, 0.3, 0.12, 365, (60, 12134, 4977)), (1000, 10, 0.5, 0.1, 0, (0, 10, 990)), (10, 10, 0.5, 0.5, 5, (0, 10, 0)), (1000, 5, 0.4, 0, 30, (30, 999, 1)), (1000, 100, 0.2, 0.18, 40, (0, 100, 559))):
        t.case(f"epidemic({people}, {sick}, {infect}, {recover}, {days})", epidemic, (people, sick, infect, recover, days), expected)


def _test_life(t):
    for alive, expected in (({(1, 0), (1, 1), (1, 2)}, {(0, 1), (1, 1), (2, 1)}), (set(), set()), ({(0, 0)}, set()), ({(0, 1), (1, 0), (1, 1), (0, 0)}, {(0, 1), (1, 0), (1, 1), (0, 0)}), ({(0, 1), (1, 2), (2, 1), (2, 2), (2, 0)}, {(1, 2), (2, 1), (3, 1), (2, 2), (1, 0)}), ({(0, 1), (0, 0)}, set()), ({(0, 2), (2, 2), (0, 0), (1, 1), (2, 0)}, {(0, 1), (1, 0), (1, 2), (2, 1)}), ({(0, 1), (4, 0), (1, 2), (1, 5), (1, 1), (3, 0), (3, 3), (2, 2), (1, 0), (3, 2), (2, 5), (1, 3), (3, 5)}, {(0, 1), (3, 4), (0, 0), (4, 1), (2, 0), (1, 4), (3, 3), (2, 6), (1, 0), (3, 2), (2, 5), (1, 3)}), ({(2, 1), (-1, 4), (-3, 7), (-3, 1), (-2, 1), (0, 3), (2, 0), (-3, 0), (1, 4), (0, 6), (-2, 0), (2, 6), (2, 5), (-3, 6), (2, 2), (-2, 6), (-1, 2), (-3, 5)}, {(3, 1), (-3, 0), (-3, 6), (0, 5), (1, 6), (2, 5), (1, 3), (-1, 1), (-2, 7), (-3, 5), (1, 2), (0, 4), (2, 1), (-2, 0), (-4, 6), (-1, 3), (-2, 6), (-2, 2), (-3, 1), (-3, 7), (1, 1), (0, 3), (1, 4), (-1, 2), (-1, 5)})):
        t.case(f"life_step({alive})", life_step, (alive,), expected)


def _test_waiting(t):
    for customers, desks, expected in (([(0, 5), (1, 5), (2, 1)], 1, [0, 4, 8]), ([(0, 5), (1, 5), (2, 1)], 2, [0, 0, 3]), ([], 3, []), ([(4, 2), (10, 2)], 1, [0, 0]), ([(0, 3), (0, 3), (0, 3), (0, 1)], 2, [0, 0, 3, 3]), ([(0, 10), (1, 2), (2, 2), (3, 2)], 2, [0, 0, 1, 2]), ([(1, 2), (2, 6), (3, 5), (4, 4), (4, 1), (4, 2), (5, 4), (5, 4), (5, 1), (5, 5), (5, 3), (6, 2)], 2, [0, 0, 0, 4, 4, 5, 6, 7, 10, 11, 11, 13]), ([(0, 6), (1, 4), (1, 8), (1, 2), (1, 7), (1, 8), (1, 6), (2, 4), (3, 1), (4, 2), (5, 3), (6, 8), (6, 8), (7, 6)], 3, [0, 0, 0, 4, 5, 6, 8, 11, 12, 11, 11, 11, 11, 12]), ([(3, 1)], 5, [0])):
        t.case(f"waiting_times({customers}, {desks})", waiting_times, (customers, desks), expected)


def _test_traffic(t):
    for road, top, slow, expected in (([1, None, None, 0, None], 5, set(), [None, None, 2, None, 1]), ([None, None, None, None], 3, {1}, [None, None, None, None]), ([2, None, None, None, None, None], 5, set(), [None, None, None, 3, None, None]), ([5, None, None, None], 5, set(), [None, None, None, 3]), ([0, 0, 0], 5, {1}, [0, 0, 0]), ([None, 3, None, None, None, None, None, None], 3, set(), [None, None, None, None, 3, None, None, None]), ([None, 3, None, None, None, None, None, None], 3, {1, 2}, [None, None, None, 2, None, None, None, None]), ([None, None, None, 4, None, 2], 5, {3}, [None, None, 3, 0, None, None]), ([1, None, 2, None, None, None, None, None, None, None, None, None, None, 1, None, 0], 5, {0, 3, 7, 9, 12}, [0, None, None, None, None, 3, None, None, None, None, None, None, None, None, 1, 0]), ([None, 3, 4, None, None, None, None, None, None, None, None, None, 2, None, None, None, None, 1], 4, set(), [1, 0, None, None, None, None, 4, None, None, None, None, None, None, None, None, 3, None, None]), ([2, None, None, None, 0, None, 2, None, 0, 2, None, None, 2, None], 2, {1, 2, 3, 4}, [None, None, 2, None, 0, None, None, 1, 0, None, None, 2, None, 1]), ([None, 0, None, None], 1, {1}, [None, 0, None, None])):
        t.case(f"traffic_step({road}, {top}, {slow})", traffic_step, (road, top, slow), expected)


def _test_long_run(t):
    for table, expected in (({'sun': {'sun': 0.8, 'rain': 0.2}, 'rain': {'sun': 0.4, 'rain': 0.6}}, {'sun': 0.6667, 'rain': 0.3333}), ({'a': {'a': 1}}, {'a': 1.0}), ({'sun': {'sun': 0.7, 'rain': 0.2, 'fog': 0.1}, 'rain': {'sun': 0.3, 'rain': 0.5, 'fog': 0.2}, 'fog': {'sun': 0.5, 'fog': 0.5}}, {'sun': 0.5682, 'rain': 0.2273, 'fog': 0.2045}), ({'home': {'campus': 0.9, 'home': 0.1}, 'campus': {'home': 0.6, 'cafe': 0.4}, 'cafe': {'home': 1}}, {'home': 0.4425, 'campus': 0.3982, 'cafe': 0.1593}), ({'play': {'play': 0.5, 'win': 0.2, 'lose': 0.3}, 'win': {'win': 1}, 'lose': {'play': 0.25, 'lose': 0.75}}, {'play': 0.0, 'win': 1.0, 'lose': 0.0})):
        t.case(f"long_run({table})", long_run, (table,), expected)


def _test_stock(t):
    for start, demand, order_point, order_size, delivery, expected in ((5, [3, 3, 3], 2, 10, 1, (0, 1, 6)), (10, [], 5, 5, 1, (0, 0, 10)), (0, [4, 4, 4], 0, 10, 2, (8, 1, 6)), (20, [7, 2, 9, 4, 6, 8, 1, 5], 8, 12, 3, (10, 2, 0)), (6, [2, 2, 2, 2, 2, 2], 4, 4, 2, (0, 3, 2)), (3, [5], 3, 1, 1, (2, 1, 0)), (30, [9, 4, 0, 7, 10, 0, 12, 8, 0, 9, 3, 9, 5, 4, 2, 11, 11, 11, 12, 7, 7, 7, 8, 2, 12], 18, 25, 4, (26, 6, 11)), (10, [10, 3, 3, 3], 0, 3, 1, (0, 4, 0)), (2, [1, 1, 1, 1], 100, 1, 1, (0, 4, 1)), (9, [4, 4, 4, 4], 5, 6, 1, (0, 3, 5))):
        t.case(f"run_stock({start}, {demand}, {order_point}, {order_size}, {delivery})", run_stock, (start, demand, order_point, order_size, delivery), expected)


def _test_loop(t):
    for name, step, start, expected in (("x * 2 % 12", lambda x: x * 2 % 12, 1, (2, 2)), ("x", lambda x: x, 5, (0, 1)), ("(x + 1) % 7", lambda x: (x + 1) % 7, 3, (0, 7)), ("x // 2", lambda x: x // 2, 100, (7, 1)), ("(x * x + 1) % 255", lambda x: (x * x + 1) % 255, 3, (2, 6)),
                                        ("word[1:] + word[0]", lambda word: word[1:] + word[0], "abab", (0, 2)), ("(5 * x + 3) % 131072", lambda x: (5 * x + 3) % 131072, 1, (0, 131072)), ("(x * x + 7) % 1000003", lambda x: (x * x + 7) % 1000003, 2, (1044, 11)), ("max(x - 1, 0)", lambda x: max(x - 1, 0), 200000, (200000, 1))):
        t.case(f"find_loop(lambda x: {name}, {start!r})", find_loop, (step, start), expected)


def _test_emergency(t):
    for patients, doctors, expected in (([(0, 3, 10), (1, 3, 5), (2, 1, 5)], 1, [0, 15, 10]), ([], 2, []), ([(4, 2, 1), (9, 1, 1)], 1, [4, 9]), ([(0, 2, 4), (0, 1, 4), (0, 2, 4), (0, 1, 4)], 1, [8, 0, 12, 4]), ([(0, 3, 5), (1, 3, 5), (5, 1, 5)], 1, [0, 10, 5]), ([(0, 3, 5), (1, 2, 5), (2, 1, 5), (3, 3, 9)], 2, [0, 1, 5, 6]), ([(0, 2, 8), (2, 1, 3), (2, 3, 1), (4, 2, 7), (5, 3, 9), (7, 4, 8), (10, 1, 9), (13, 2, 7), (15, 3, 1), (18, 3, 9), (20, 4, 9), (23, 3, 5)], 1, [0, 8, 34, 20, 35, 59, 11, 27, 44, 45, 67, 54]), ([(1, 2, 7), (2, 4, 9), (3, 3, 3), (3, 1, 1), (3, 3, 8), (4, 3, 6), (5, 2, 6), (5, 2, 6), (6, 3, 8), (7, 1, 6), (8, 1, 3), (10, 4, 1), (10, 3, 2), (12, 3, 7), (13, 4, 8), (14, 3, 4)], 2, [1, 2, 20, 8, 21, 23, 14, 15, 29, 9, 11, 38, 29, 31, 39, 37]), ([(1, 2, 10), (1, 3, 1), (1, 4, 7), (2, 1, 12), (2, 2, 8), (2, 4, 10), (2, 2, 4), (3, 1, 3), (3, 4, 3), (3, 1, 6), (4, 4, 10), (4, 4, 3), (5, 2, 3), (5, 4, 11)], 3, [1, 1, 1, 2, 11, 18, 14, 8, 19, 11, 20, 22, 17, 25])):
        t.case(f"emergency({patients}, {doctors})", emergency, (patients, doctors), expected)
    label = "20,000 patients who all come at the same time / 20.000 pasien yang datang bersamaan"
    many = [(5, number * 7919 % 20000, 2) for number in range(20000)]
    got = t.call(label, emergency, many, 4)
    t.ok(label, got == [5 + number * 7919 % 20000 // 4 * 2 for number in range(20000)], "a wrong time / waktunya salah")


if __name__ == "__main__":
    if "--world" in sys.argv:
        show_world()
        raise SystemExit
    _check_all("Topic 78", [
        (dice, _test_dice, (), ("random", "randint")),
        (pick, _test_pick, (), ("choices",)),
        (epidemic, _test_epidemic, (), ()),
        (life_step, _test_life, (), ()),
        (waiting_times, _test_waiting, (), ()),
        (traffic_step, _test_traffic, (), ()),
        (long_run, _test_long_run, (), ()),
        (run_stock, _test_stock, (), ()),
        (find_loop, _test_loop, (), ()),
        (emergency, _test_emergency, (), ()),
    ])
