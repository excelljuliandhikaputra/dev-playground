"""
Topic 64 - Optimization Exercises (UNSOLVED)
Topik 64 - Latihan Optimasi (BELUM DIKERJAKAN)
==============================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python optimize_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python optimize_exercises_solved.py --counters     how many counters does the canteen
       need? (Exercise 1)
                    python optimize_exercises_solved.py --route        a delivery route gets shorter and
                    shorter (Exercises 6, 7)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python optimize_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python optimize_exercises_solved.py --counters     berapa loket yang dibutuhkan kantin? (Soal 1)
                     python optimize_exercises_solved.py --route        rute pengantaran menjadi makin pendek
                     (Soal 6, 7)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Some tests are big: trying out everything is too slow, and the checker stops it.
      Beberapa tesnya besar: mencoba semuanya terlalu lambat, dan checker menghentikannya.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as optimize_exercises_solved.py. / Simpan jawabanmu sebagai optimize_exercises_solved.py.
"""

import math
import random
import sys
from fractions import Fraction
from itertools import combinations, permutations


def route_length(cities, order):
    """Finished / Sudah jadi: the length of a round trip. / panjang perjalanan pulang-pergi. cities: list of
    (x, y), order: list of city numbers."""
    return sum(math.dist(cities[order[place - 1]], cities[order[place]]) for place in range(len(order)))


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def average_wait(customers, counters):
    """
    Exercise 1 / Soal 1: The line at the canteen.
    EN: customers is a list of tuples (arrives, minutes), in the order in which they arrive. There is one line
        and `counters` counters (at least 1). The first in the line always goes to the counter that is free
        earliest, and stays there for `minutes`. Return how long the customers wait in the line on average, 0
        if there are no customers.
    ID: customers adalah list berisi tuple (tiba, menit), sesuai urutan kedatangannya. Ada satu antrean dan
        `counters` loket (minimal 1). Yang terdepan selalu pergi ke loket yang paling cepat kosong, dan berada
        di sana selama `menit`. Kembalikan rata-rata lama pelanggan menunggu di antrean, 0 kalau tidak ada
        pelanggan.
    Example / Contoh: average_wait([(0, 5), (1, 5), (2, 5)], 1)   -> 4.0   (0, 4 and 8 minutes; with 2 counters: 1.0)
    """
    pass


def how_many_to_bake(demand, cost, price):
    """
    Exercise 2 / Soal 2: How many cakes for tomorrow?
    EN: demand is a list: how many cakes people wanted on each of the last days. One cake costs you `cost` and
        is sold for `price` (more than cost). What isn't sold is thrown away in the evening, and you can't
        sell more than you baked. Return how many cakes per day would have given the highest profit over all
        these days, if you bake the same number every day. If there are several best numbers, return the
        smallest.
    ID: demand adalah list: berapa kue yang ingin dibeli orang di setiap hari sebelumnya. Satu kue butuh biaya
        `cost` dan dijual seharga `price` (lebih dari cost). Yang tidak terjual dibuang di malam hari, dan
        kamu tidak bisa menjual lebih dari yang dibuat. Kembalikan berapa kue per hari yang akan memberi
        keuntungan terbesar selama semua hari itu, kalau kamu membuat jumlah yang sama setiap hari. Kalau ada
        beberapa jumlah terbaik, kembalikan yang terkecil.
    Example / Contoh: how_many_to_bake([10, 20, 30], 1, 10)   -> 30        how_many_to_bake([10, 20, 30], 8,
        10)
        -> 10
    """
    pass


def pack_boxes(sizes, limit):
    """
    Exercise 3 / Soal 3: As few boxes as possible (first fit decreasing).
    EN: sizes is a list of whole numbers, none bigger than limit. A box has room for a total size of `limit`.
        Finding the perfect answer can take very long, but this simple rule is never far away from it: take
        the things from the biggest to the smallest, and put each one into the first box where it still fits.
        If it fits nowhere, open a new box. Return a list of boxes, each one a list of sizes in the order in
        which you put them in.
    ID: sizes adalah list berisi bilangan bulat, tidak ada yang lebih besar dari limit. Sebuah kotak punya
        tempat untuk ukuran total `limit`. Mencari jawaban sempurna bisa butuh waktu sangat lama, tapi aturan
        sederhana ini tidak pernah jauh darinya: ambil barang dari yang terbesar ke terkecil, dan masukkan
        masing-masing ke kotak pertama yang masih muat. Kalau tidak muat di mana pun, buka kotak baru.
        Kembalikan list berisi kotak, masing-masing list berisi ukuran sesuai urutan memasukkannya.
    Example / Contoh: pack_boxes([2, 5, 4, 7, 1, 3], 10)   -> [[7, 3], [5, 4, 1], [2]]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def best_corner(goal, limits):
    """
    Exercise 4 / Soal 4: Tables and chairs (linear programming with a drawing).
    EN: You make x tables and y chairs, both 0 or more, and halves are allowed. goal = (a, b): the profit is a
        * x + b * y. limits is a list of tuples (p, q, r), each one means p * x + q * y <= r. Return the best
        point as a tuple (x, y). If several are equally good, any of them is fine. You can be sure that at
        least one point is allowed, and that the profit can't grow forever. The secret: a corner is always
        among the best points. A corner is where two border lines cross, and x = 0 and y = 0 are border lines
        too.
    ID: Kamu membuat x meja dan y kursi, keduanya 0 atau lebih, dan setengah boleh. goal = (a, b):
        keuntungannya a * x + b * y. limits adalah list berisi tuple (p, q, r), masing-masing berarti p * x +
        q * y <= r. Kembalikan titik terbaik sebagai tuple (x, y). Kalau ada beberapa yang sama bagusnya, yang
        mana pun boleh. Dijamin minimal satu titik diperbolehkan, dan keuntungannya tidak bisa naik selamanya.
        Rahasianya: selalu ada sudut di antara titik-titik terbaik. Sudut adalah tempat dua garis batas
        berpotongan, dan x = 0 dan y = 0 juga garis batas.
    Example / Contoh: best_corner((3, 2), [(1, 1, 4), (1, 0, 3)])   -> (3.0, 1.0)   (profit 11)
    Two lines (p1, q1, r1) and (p2, q2, r2) cross at / berpotongan di:   d = p1 * q2 - p2 * q1,   x = (r1 * q2
    - r2 * q1) / d,   y = (p1 * r2 - p2 * r1) / d      (d = 0: parallel / sejajar)
    """
    pass


def cheapest_first(supply, demand, costs):
    """
    Exercise 5 / Soal 5: From the warehouses to the shops (least cost method).
    EN: supply[i] is how much warehouse i has, demand[j] how much shop j needs, costs[i][j] what one piece
        costs on the way from i to j. The warehouses have enough for all shops. Rule: take the cheapest way
        where the warehouse still has something and the shop still needs something, and send as much as
        possible. Repeat until all shops have enough. With equal costs, the lower warehouse number comes
        first, then the lower shop number. Return a tuple: a dict (i, j) -> amount for all ways that are used,
        and the total cost.
    ID: supply[i] adalah berapa banyak yang dimiliki gudang i, demand[j] berapa yang dibutuhkan toko j,
        costs[i][j] biaya satu barang dalam perjalanan dari i ke j. Gudangnya punya cukup untuk semua toko.
        Aturan: ambil jalur termurah di mana gudangnya masih punya dan tokonya masih butuh, lalu kirim
        sebanyak mungkin. Ulangi sampai semua toko cukup. Kalau biayanya sama, nomor gudang yang lebih kecil
        lebih dulu, lalu nomor toko yang lebih kecil. Kembalikan tuple: dict (i, j) -> jumlah untuk semua
        jalur yang dipakai, dan total biayanya.
    Example / Contoh: cheapest_first([5, 5], [4, 6], [[1, 3], [2, 5]])
        -> ({(0, 0): 4, (0, 1): 1, (1, 1): 5}, 32)   (cheap at first, expensive at the end)
    """
    pass


def untangle(cities, order):
    """
    Exercise 6 / Soal 6: Untangle the route (2-opt).
    EN: order is a round trip through all cities (at the end back to the first). If two parts of the way cross
        each other, it gets shorter when you turn around the section between them: [0, 3, 2, 1, 4] with the
        section at the places 1 to 3 turned around is [0, 1, 2, 3, 4]. Turn sections around as long as you
        find one that makes the trip shorter (by more than 0.000001). Return the new order. Any order is right
        if no single turn makes it shorter anymore. There can be 60 cities: calculate only the two connections
        that change, not the whole route.
    ID: order adalah perjalanan pulang-pergi melewati semua kota (di akhir kembali ke yang pertama). Kalau dua
        bagian jalannya bersilangan, rutenya menjadi lebih pendek kalau kamu membalik bagian di antaranya: [0,
        3, 2, 1, 4] dengan bagian di tempat 1 sampai 3 dibalik menjadi [0, 1, 2, 3, 4]. Balik bagian-bagian
        selama kamu menemukan yang membuat perjalanannya lebih pendek (lebih dari 0.000001). Kembalikan urutan
        barunya. Urutan apa pun benar kalau tidak ada satu pembalikan pun yang membuatnya lebih pendek lagi.
        Kotanya bisa 60: hitung hanya dua sambungan yang berubah, bukan seluruh rutenya.
    """
    pass


def cool_down(start, cost, change, heat, cooling, steps, rng):
    """
    Exercise 7 / Soal 7: Sometimes a step back (simulated annealing).
    EN: If you only accept better solutions, you get stuck in the first small valley. So accept worse ones
        too, often at the beginning and almost never at the end. Begin with `start`. In each of the `steps`
        steps:
            1. new = change(current, rng)
            2. If cost(new) isn't higher than cost(current), take new. Otherwise take it only if rng.random()
               < math.exp((cost(current) - cost(new)) / heat). Call rng.random() only in this case.
            3. heat = heat * cooling
        Return the solution with the lowest cost that you have ever seen, not the last one.
    ID: Kalau kamu hanya menerima solusi yang lebih baik, kamu terjebak di lembah kecil pertama. Jadi terima
        juga yang lebih buruk, sering di awal dan hampir tidak pernah di akhir. Mulai dengan `start`. Di
        setiap langkah dari `steps` langkah:
            1. new = change(current, rng)
            2. Kalau cost(new) tidak lebih tinggi dari cost(current), ambil new. Kalau lebih tinggi, ambil
               hanya kalau rng.random() < math.exp((cost(current) - cost(new)) / heat). Panggil rng.random()
               hanya di kasus ini.
            3. heat = heat * cooling
        Kembalikan solusi dengan biaya terendah yang pernah kamu lihat, bukan yang terakhir.
    """
    pass


def best_team(hours):
    """
    Exercise 8 / Soal 8: Who does what? (assignment problem)
    EN: hours[person][task] is how long this person needs for this task. There are as many tasks as persons,
        and everybody gets exactly one. Return a list: the task of person 0, of person 1, ... so that the
        total is as low as possible (if there are several best answers, any of them). With 14 persons there
        are 87 billion ways, so you can't try them all. But after the first k persons it only matters WHICH
        tasks are taken, not by whom.
    ID: hours[orang][tugas] adalah berapa lama orang ini butuh untuk tugas ini. Jumlah tugasnya sama dengan
        jumlah orangnya, dan setiap orang mendapat tepat satu. Kembalikan list: tugas orang 0, orang 1, ...
        sehingga totalnya serendah mungkin (kalau ada beberapa jawaban terbaik, yang mana pun boleh). Dengan
        14 orang ada 87 miliar cara, jadi kamu tidak bisa mencoba semuanya. Tapi setelah k orang pertama, yang
        penting hanya tugas MANA yang sudah diambil, bukan oleh siapa.
    Example / Contoh: best_team([[4, 1], [2, 8]])   -> [1, 0]   (1 + 2 = 3)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def simplex(goal, limits, most):
    """
    Exercise 9 / Soal 9 (Challenge): More than two products (the simplex method).
    EN: Like Exercise 4, but with any number of products, so a drawing doesn't help anymore. goal[j] is the
        profit of product j. limits[i][j] is how much product j needs of material i, and most[i] (0 or more)
        how much of it you have. All amounts are 0 or more. Return a tuple: the highest profit, and a list
        with the amount of every product. If the profit can grow forever, return None. If several plans are
        equally good, any of them is fine.
    ID: Seperti Soal 4, tapi dengan berapa pun jumlah produknya, jadi gambar tidak membantu lagi. goal[j]
        adalah keuntungan produk j. limits[i][j] adalah berapa banyak bahan i yang dibutuhkan produk j, dan
        most[i] (0 atau lebih) berapa banyak yang kamu punya. Semua jumlah 0 atau lebih. Kembalikan tuple:
        keuntungan tertinggi, dan list berisi jumlah setiap produk. Kalau keuntungannya bisa naik selamanya,
        kembalikan None. Kalau beberapa rencana sama bagusnya, yang mana pun boleh.
    Example / Contoh: simplex([3, 2], [[1, 1], [1, 0]], [4, 3])   -> (11.0, [3.0, 1.0])
    The steps are in part 6 of the lesson. / Langkah-langkahnya ada di bagian 6 materi.
    """
    pass


def best_load(things, limit):
    """
    Exercise 10 / Soal 10 (Challenge): Don't look where nothing can be (branch and bound).
    EN: things is a list of tuples (weight, value), whole numbers above 0. Return the highest total value of
        things that weigh at most `limit` together, everything at most once. In Topic 45 you did this with a
        table over all weights, but here the weights go up to a billion. And 40 things have 10**12
        combinations. So stop early: imagine that you may cut things into pieces. Then the best is easy to
        calculate (highest value per weight first), and it is never too low. If even this isn't better than
        your best answer so far, you don't have to look any further.
    ID: things adalah list berisi tuple (berat, nilai), bilangan bulat di atas 0. Kembalikan nilai total
        tertinggi dari barang yang beratnya bersama-sama paling banyak `limit`, setiap barang paling banyak
        sekali. Di Topik 45 kamu melakukannya dengan tabel semua berat, tapi di sini beratnya sampai satu
        miliar. Dan 40 barang punya 10**12 kombinasi. Jadi berhenti lebih awal: bayangkan kamu boleh memotong
        barang. Maka yang terbaik mudah dihitung (nilai per berat tertinggi dulu), dan hasilnya tidak pernah
        terlalu rendah. Kalau itu pun tidak lebih baik dari jawaban terbaikmu sejauh ini, kamu tidak perlu
        mencari lebih jauh.
    Example / Contoh: best_load([(4, 40), (3, 28), (2, 15)], 5)   -> 43
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def show_counters():
    rng, customers, time = random.Random(4), [], 0
    for _ in range(2000):
        time += rng.expovariate(1 / 2)
        customers.append((time, rng.expovariate(1 / 5)))
    print("every 2 minutes a customer, everyone needs 5 minutes / setiap 2 menit satu pelanggan, masing-masing butuh 5 menit\n")
    for counters in range(2, 8):
        wait = average_wait(customers, counters)
        print(f"{counters} counters / loket: {wait:>8.1f} minutes / menit {'#' * min(60, round(wait))}")


def show_route():
    rng = random.Random(7)
    cities = [(rng.randrange(100), rng.randrange(100)) for _ in range(40)]
    order = list(range(40))
    print(f"{'any order / urutan apa saja':<48}{route_length(cities, order):>7.0f}")
    near, left = [0], set(range(1, 40))
    while left:
        near.append(min(left, key=lambda city: math.dist(cities[near[-1]], cities[city])))
        left.remove(near[-1])
    print(f"{'always the nearest city / selalu kota terdekat':<48}{route_length(cities, near):>7.0f}")
    print(f"{'any order, then untangle':<48}{route_length(cities, untangle(cities, order)):>7.0f}")
    print(f"{'nearest city, then untangle':<48}{route_length(cities, untangle(cities, near)):>7.0f}")

    def turn(route, rng):
        i, j = sorted(rng.sample(range(40), 2))
        return route[:i] + route[i:j + 1][::-1] + route[j + 1:]
    cold = cool_down(order, lambda route: route_length(cities, route), turn, 40, 0.9997, 30000, rng)
    print(f"{'cool_down, 30000 steps, then untangle':<48}{route_length(cities, untangle(cities, cold)):>7.0f}")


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


def _test_wait(t):
    rng = random.Random(3)
    cases = [([(0, 5), (1, 5), (2, 5)], 1), ([(0, 5), (1, 5), (2, 5)], 2), ([(0, 5), (1, 5), (2, 5)], 3), ([], 2), ([(4, 1), (9, 1)], 1), ([(0, 10), (0, 2), (0, 2), (0, 2)], 2)]
    for _ in range(6):
        times = sorted(rng.randrange(20) for _ in range(9))
        cases.append(([(time, rng.randrange(1, 9)) for time in times], rng.randrange(1, 4)))
    for customers, counters in cases:
        minute, line, busy, waited = 0, list(customers), [], 0
        while line:
            busy = [end for end in busy if end > minute]
            while line and line[0][0] <= minute and len(busy) < counters:
                arrives, minutes = line.pop(0)
                waited += minute - arrives
                busy.append(minute + minutes)
            minute += 1
        t.case(f"average_wait({customers}, {counters})", average_wait, (customers, counters), waited / max(1, len(customers)))


def _test_bake(t):
    rng = random.Random(4)
    for demand, cost, price in [([10, 20, 30], 1, 10), ([10, 20, 30], 8, 10), ([10, 20], 5, 10), ([0, 0], 1, 2), ([7], 3, 4)] + [([rng.randrange(30) for _ in range(7)], rng.randrange(1, 9), rng.randrange(9, 14)) for _ in range(6)]:
        profits = []
        for number in range(max(demand) + 1):
            profits.append(-cost * number * len(demand))
            for wanted in demand:
                profits[-1] += price * (wanted if wanted < number else number)
        t.case(f"how_many_to_bake({demand}, {cost}, {price})", how_many_to_bake, (demand, cost, price), profits.index(max(profits)))


def _test_corner(t):
    cases = [((3, 2), [(1, 1, 4), (1, 0, 3)], 11), ((5, 4), [(6, 4, 24), (1, 2, 6)], 21), ((1, 1), [(1, 0, 2), (0, 1, 3)], 5), ((-1, -1), [(1, 1, 4)], 0), ((1, 0), [(1, 1, 4), (-1, -1, -2)], 4), ((-1, -2), [(-1, -1, -3), (1, 0, 5)], -3), ((2, 2), [(1, 1, 5), (1, 2, 8)], 10), ((1, 3), [(1, 1, 4), (2, 2, 6), (0, 1, 2)], 7), ((4, 3), [(2, 1, 10), (1, 1, 7), (1, 3, 18)], 24)]
    for goal, limits, best in cases:
        label = f"best_corner({goal}, {limits})"
        got = t.call(label, best_corner, goal, limits)
        t.ok(label, isinstance(got, tuple) and len(got) == 2, f"expected a tuple (x, y), got {got!r}")
        if t.problem:
            return
        x, y = got
        broken = [limit for limit in limits + [(-1, 0, 0), (0, -1, 0)] if limit[0] * x + limit[1] * y > limit[2] + 1e-6]
        t.ok(label, not broken, f"the point {got} isn't allowed, it breaks the limit {broken and broken[0]}")
        t.ok(label, abs(goal[0] * x + goal[1] * y - best) < 1e-6, f"the best profit is {best}, but {got} has the profit {goal[0] * x + goal[1] * y}")


def _test_cheapest(t):
    rng = random.Random(5)
    cases = [([5, 5], [4, 6], [[1, 3], [2, 5]]), ([10], [3, 4], [[2, 1]]), ([3, 3], [3, 3], [[1, 1], [1, 1]]), ([2, 9], [5], [[1], [4]]), ([4], [0, 4], [[1, 2]])]
    for _ in range(6):
        demand = [rng.randrange(1, 9) for _ in range(4)]
        cases.append(([sum(demand) // 2, sum(demand) // 3 + 1, sum(demand) // 4 + 2], demand, [[rng.randrange(1, 7) for _ in range(4)] for _ in range(3)]))
    for supply, demand, costs in cases:
        have, need, plan, total = list(supply), list(demand), {}, 0
        while any(need):
            price, i, j = min((costs[i][j], i, j) for i in range(len(have)) for j in range(len(need)) if have[i] and need[j])
            plan[i, j] = min(have[i], need[j])
            have[i], need[j], total = have[i] - plan[i, j], need[j] - plan[i, j], total + price * plan[i, j]
        label = f"cheapest_first({supply}, {demand}, {costs})"
        got = t.call(label, cheapest_first, supply, demand, costs)
        t.ok(label, got == (plan, total), f"expected {(plan, total)}, got {got!r}")


def _test_untangle(t):
    rng = random.Random(6)
    cases = [([(0, 0), (1, 1), (1, 0), (0, 1)], [0, 1, 2, 3]), ([(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1)], [0, 3, 2, 1, 4, 5]), ([(0, 0), (4, 0), (0, 3)], [2, 0, 1]), ([(0, 0), (5, 5)], [1, 0])]
    cases += [([(rng.randrange(50), rng.randrange(50)) for _ in range(count)], rng.sample(range(count), count)) for count in (5, 6, 8, 12, 60)]
    for cities, order in cases:
        label = f"untangle({cities}, {order})" if len(order) < 13 else "untangle(60 cities)"
        got = t.call(label, untangle, cities, order)
        t.ok(label, isinstance(got, list) and sorted(got) == sorted(order), f"expected a list with every city once, got {got!r}")
        if t.problem:
            return
        now = route_length(cities, got)
        t.ok(label, now <= route_length(cities, order) + 1e-9, "the route is longer than before")
        for i, j in combinations(range(len(got)), 2):
            turned = got[:i] + got[i:j + 1][::-1] + got[j + 1:]
            t.ok(label, route_length(cities, turned) > now - 2e-6, f"got {got}, but if you turn the places {i} to {j} around, it is still shorter")


def _test_cool(t):
    hills = [5, 4, 3, 4, 6, 7, 5, 2, 1, 2, 4, 8, 9, 6, 3, 0, 3]

    def step(place, rng):
        return min(len(hills) - 1, max(0, place + rng.choice((-1, 1))))
    for seed in range(25):
        for heat, cooling, steps in ((3, 0.98, 120), (0.5, 0.9, 30), (6, 1, 15)):
            rng, place, warm = random.Random(seed), 0, heat
            seen = [0]
            for _ in range(steps):
                other = step(place, rng)
                if hills[other] <= hills[place] or rng.random() < math.e ** ((hills[place] - hills[other]) / warm):
                    place = other
                    seen.append(place)
                warm = warm * cooling
            label = f"cool_down(0, cost, change, {heat}, {cooling}, {steps}, random.Random({seed})) in the landscape {hills}"
            t.current = label
            got = cool_down(0, lambda place: hills[place], step, heat, cooling, steps, random.Random(seed))
            t.ok(label, got in range(len(hills)) and hills[got] == min(hills[place] for place in seen), f"the best place on the way costs {min(hills[place] for place in seen)}, but you returned the place {got!r}" + (f", which costs {hills[got]}" if got in range(len(hills)) else ""))


def _test_team(t):
    rng = random.Random(8)
    for count in (1, 2, 3, 4, 5, 5, 5):
        hours = [[rng.randrange(1, 20) for _ in range(count)] for _ in range(count)] if count != 2 else [[4, 1], [2, 8]]
        best = min(sum(hours[person][task] for person, task in enumerate(order)) for order in permutations(range(count)))
        label = f"best_team({hours})"
        got = t.call(label, best_team, hours)
        t.ok(label, isinstance(got, list) and sorted(got) == list(range(count)), f"expected a list with every task once, got {got!r}")
        if t.problem:
            return
        t.ok(label, sum(hours[person][task] for person, task in enumerate(got)) == best, f"the lowest total is {best}, but {got} needs {sum(hours[person][task] for person, task in enumerate(got))}")
    secret, person_part, task_part = rng.sample(range(14), 14), [rng.randrange(9) for _ in range(14)], [rng.randrange(9) for _ in range(14)]
    hours = [[person_part[i] + task_part[j] + (0 if secret[i] == j else rng.randrange(1, 12)) for j in range(14)] for i in range(14)]
    got = t.call("best_team(14 persons)", best_team, hours)
    t.ok("best_team(14 persons)", got == secret, f"expected {secret}, got {got!r}")


def _highest(goal, limits, most):
    """Try every corner with exact fractions."""
    size = len(goal)
    rows = [([Fraction(value) for value in row], Fraction(top)) for row, top in zip(limits, most)] + [([Fraction(-(i == j)) for j in range(size)], Fraction(0)) for i in range(size)]
    best = None
    for chosen in combinations(rows, size):
        matrix = [row[:] + [top] for row, top in chosen]
        for i in range(size):
            pivot = next((k for k in range(i, size) if matrix[k][i]), None)
            if pivot is None:
                break
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            matrix[i] = [value / matrix[i][i] for value in matrix[i]]
            for k in range(size):
                if k != i:
                    matrix[k] = [a - matrix[k][i] * b for a, b in zip(matrix[k], matrix[i])]
        else:
            point = [row[-1] for row in matrix]
            if all(sum(a * b for a, b in zip(row, point)) <= top for row, top in rows):
                value = sum(a * b for a, b in zip(goal, point))
                best = value if best is None else max(best, value)
    return float(best)


def _test_simplex(t):
    rng = random.Random(9)
    cases = [([3, 2], [[1, 1], [1, 0]], [4, 3]), ([5, 4, 3], [[2, 3, 1], [4, 1, 2], [3, 4, 2]], [5, 11, 8]), ([1], [[2]], [7]), ([-1, -2], [[1, 1]], [4]), ([1, 1], [[1, 0]], [4]), ([2, 1], [[1, -1]], [1]), ([1, 1], [[1, 1], [1, 0]], [0, 5]), ([0, 3], [[1, 2]], [8]), ([1, -5], [[1, -1], [1, 0]], [2, 9])]
    cases += [([rng.randrange(-2, 9) for _ in range(size)], [[rng.randrange(1, 8) for _ in range(size)] for _ in range(count)], [rng.randrange(5, 40) for _ in range(count)]) for size, count in ((2, 3), (3, 2), (3, 4), (4, 3), (4, 4), (3, 5))]
    forever = (4, 5)
    for number, (goal, limits, most) in enumerate(cases):
        label = f"simplex({goal}, {limits}, {most})"
        got = t.call(label, simplex, goal, limits, most)
        if number in forever:
            t.ok(label, got is None, f"the profit can grow forever, expected None, got {got!r}")
            continue
        t.ok(label, isinstance(got, tuple) and len(got) == 2 and len(got[1]) == len(goal), f"expected a tuple (profit, list with {len(goal)} amounts), got {got!r}")
        if t.problem:
            return
        profit, amounts = got
        best = _highest(goal, limits, most)
        t.ok(label, abs(profit - best) < 1e-6, f"the highest profit is {best}, got {profit}")
        t.ok(label, min(amounts) > -1e-6 and all(sum(a * b for a, b in zip(row, amounts)) <= top + 1e-6 for row, top in zip(limits, most)), f"the amounts {amounts} aren't allowed")
        t.ok(label, abs(sum(a * b for a, b in zip(goal, amounts)) - profit) < 1e-6, f"the amounts {amounts} don't give the profit {profit}")


def _test_load(t):
    rng = random.Random(10)
    cases = [([(4, 40), (3, 28), (2, 15)], 5), ([], 9), ([(5, 9)], 4), ([(5, 9)], 5), ([(1, 2), (10, 19)], 10), ([(3, 3), (3, 3), (3, 3)], 8)]
    cases += [([(rng.randrange(1, 12), rng.randrange(1, 20)) for _ in range(8)], rng.randrange(10, 40)) for _ in range(6)]
    big = [(rng.randrange(10 ** 8, 10 ** 9), rng.randrange(20, 99)) for _ in range(40)]
    for things, limit in cases + [(big, 9 * 10 ** 9)]:
        lightest = {0: 0}
        for weight, value in things:
            for total, heavy in list(lightest.items()):
                if heavy + weight <= min(limit, lightest.get(total + value, limit)):
                    lightest[total + value] = heavy + weight
        t.case(f"best_load({things}, {limit})" if len(things) < 40 else "best_load(40 things, 9000000000)", best_load, (things, limit), max(lightest))


if __name__ == "__main__":
    if "--counters" in sys.argv:
        show_counters()
        raise SystemExit
    if "--route" in sys.argv:
        show_route()
        raise SystemExit
    _check_all("Topic 64", [
        (average_wait, _test_wait, (), ()),
        (how_many_to_bake, _test_bake, (), ()),
        (pack_boxes, _cases(pack_boxes, "pack_boxes", [(([2, 5, 4, 7, 1, 3], 10), [[7, 3], [5, 4, 1], [2]]), (([], 5), []), (([5, 5], 5), [[5], [5]]), (([1, 1, 1, 1], 2), [[1, 1], [1, 1]]), (([4, 8, 1, 4, 2, 1], 10), [[8, 2], [4, 4, 1, 1]]), (([6, 6, 5, 5, 4, 4], 15), [[6, 6], [5, 5, 4], [4]]), (([3, 9, 6, 7, 1, 4], 10), [[9, 1], [7, 3], [6, 4]])]), (), ()),
        (best_corner, _test_corner, (), ()),
        (cheapest_first, _test_cheapest, (), ()),
        (untangle, _test_untangle, (), ()),
        (cool_down, _test_cool, (), ()),
        (best_team, _test_team, (), ()),
        (simplex, _test_simplex, (), ()),
        (best_load, _test_load, (), ()),
    ])
