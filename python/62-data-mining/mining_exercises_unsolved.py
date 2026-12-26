"""
Topic 62 - Data Mining Exercises (UNSOLVED)
Topik 62 - Latihan Data Mining (BELUM DIKERJAKAN)
=================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python mining_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python mining_exercises_solved.py --canteen     what do people buy together? (Exercises 1, 4)
                    python mining_exercises_solved.py --copies      who copied the homework? (Exercises 2, 6, 7)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python mining_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python mining_exercises_solved.py --canteen     apa yang dibeli orang bersamaan? (Soal 1, 4)
                     python mining_exercises_solved.py --copies      siapa yang menyalin tugas? (Soal 2, 6, 7)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Some tests are big. A right answer that compares everything with everything is too slow, and the checker
      stops it. Beberapa tesnya besar. Jawaban benar yang membandingkan semua dengan semua terlalu lambat, dan
      checker menghentikannya.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as mining_exercises_solved.py. / Simpan jawabanmu sebagai mining_exercises_solved.py.
"""

import math
import random
import sys
import zlib
from collections import Counter
from itertools import combinations


def number_for(seed, word):
    """Finished / Sudah jadi: a random-looking number for a word. The same seed and word always give the same
    number."""
    return zlib.crc32(f"{word}|{seed}".encode()) * 2654435761 % 2 ** 32


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def rule_quality(baskets, first, second):
    """
    Exercise 1 / Soal 1: Who buys this also buys that.
    EN: baskets is a list of sets, one set of products per customer. Both products appear at least once.
        Return a tuple with three numbers:
            support      the share of all baskets that contain both products
            confidence   the share of the baskets with `first` that also contain `second`
            lift         confidence / the share of all baskets that contain `second` (above 1: they really
                         belong together)
    ID: baskets adalah list berisi set, satu set produk per pelanggan. Kedua produk muncul minimal satu kali.
        Kembalikan tuple berisi tiga angka:
            support      bagian dari semua keranjang yang berisi kedua produk
            confidence   bagian dari keranjang berisi `first` yang juga berisi `second`
            lift         confidence / bagian dari semua keranjang yang berisi `second` (di atas 1: keduanya
                         memang berkaitan)
    Example / Contoh: rule_quality([{"tea", "rice"}, {"tea"}, {"rice"}, {"egg"}], "tea", "rice")   -> (0.25, 0.5, 1.0)
    """
    pass


def similarity(a, b):
    """
    Exercise 2 / Soal 2: How much do they have in common? (Jaccard)
    EN: a and b are two sets. Return the number of items that are in both, divided by the number of items that
        are in at least one of them. Two empty sets have the similarity 0.
    ID: a dan b adalah dua set. Kembalikan jumlah item yang ada di keduanya, dibagi jumlah item yang ada di
        minimal salah satunya. Dua set kosong punya kemiripan 0.
    Example / Contoh: similarity({1, 2, 3}, {2, 3, 4})   -> 0.5
    """
    pass


def how_strange(points, k):
    """
    Exercise 3 / Soal 3: Something is wrong here.
    EN: points is a list of tuples (x, y). A point is strange if its neighbors are far away. Return a list:
        for every point, the distance to its k-th nearest OTHER point (math.dist). Another point can be at the
        same place, then the distance is 0. There are always more than k points.
    ID: points adalah list berisi tuple (x, y). Sebuah titik itu aneh kalau tetangganya jauh. Kembalikan
        sebuah list: untuk setiap titik, jarak ke titik LAIN terdekat yang ke-k (math.dist). Titik lain bisa
        berada di tempat yang sama, maka jaraknya 0. Titiknya selalu lebih dari k.
    Example / Contoh: how_strange([(0, 0), (0, 1), (0, 2), (9, 0)], 1)   -> [1.0, 1.0, 1.0, 9.0]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def frequent_sets(baskets, least):
    """
    Exercise 4 / Soal 4: Everything that is often bought together (Apriori).
    EN: Return a dict: frozenset of products -> in how many baskets all of them are, for every set with at
        least one product that is in `least` or more baskets. There can be 2000 different products, so you
        can't try every combination. The trick: if {tea, rice} is rare, {tea, rice, egg} can't be frequent. So
        begin with single products, and build bigger sets only from frequent smaller ones.
    ID: Kembalikan dict: frozenset berisi produk -> ada di berapa keranjang semuanya bersama, untuk setiap set
        dengan minimal satu produk yang ada di `least` keranjang atau lebih. Produknya bisa 2000 macam, jadi
        kamu tidak bisa mencoba setiap kombinasi. Triknya: kalau {teh, nasi} jarang, {teh, nasi, telur} tidak
        mungkin sering. Jadi mulai dari produk tunggal, dan bentuk set yang lebih besar hanya dari set lebih
        kecil yang sering.
    Example / Contoh: frequent_sets([{"a", "b"}, {"a", "b"}, {"a", "c"}], 2)
        -> {frozenset({"a"}): 3, frozenset({"b"}): 2, frozenset({"a", "b"}): 2}
    """
    pass


def important_pages(links, stay, rounds):
    """
    Exercise 5 / Soal 5: How a search engine sorts its results (PageRank).
    EN: links: page -> list of the pages it links to (no page twice, every page is a key). A visitor clicks
        around at random. At the beginning, every page has the same chance: 1 / number of pages. In every
        round, calculate all new chances from the old ones:
            - every page gives stay * its chance away, in equal parts to the pages it links to. A page without
              links gives it in equal parts to ALL pages, itself included
            - in addition, every page receives (1 - stay) / number of pages
        Return a dict page -> chance after this many rounds.
    ID: links: halaman -> list halaman yang ditautnya (tidak ada yang dobel, setiap halaman adalah key).
        Seorang pengunjung mengklik secara acak. Di awal, setiap halaman punya peluang yang sama: 1 / jumlah
        halaman. Di setiap putaran, hitung semua peluang baru dari yang lama:
            - setiap halaman membagikan stay * peluangnya, sama rata ke halaman yang ditautnya. Halaman tanpa
              tautan membagikannya sama rata ke SEMUA halaman, termasuk dirinya sendiri
            - selain itu, setiap halaman menerima (1 - stay) / jumlah halaman
        Kembalikan dict halaman -> peluang setelah sekian putaran.
    """
    pass


def fingerprint(words, size):
    """
    Exercise 6 / Soal 6: A short fingerprint for a long text (MinHash).
    EN: words is a set with at least one word. Return a list of `size` numbers: number i is the lowest
        number_for(i, word) of all words. The surprising part: the share of places where two fingerprints
        agree is about the similarity (Exercise 2) of the two sets, no matter how long the texts are.
    ID: words adalah set berisi minimal satu kata. Kembalikan list berisi `size` angka: angka nomor i adalah
        number_for(i, kata) terendah dari semua kata. Yang mengejutkan: bagian tempat di mana dua sidik jari
        sama kira-kira sebesar kemiripan (Soal 2) kedua set itu, sepanjang apa pun teksnya.
    """
    pass


def possible_twins(prints, band):
    """
    Exercise 7 / Soal 7: Find the copies without comparing everything (LSH).
    EN: prints: name -> fingerprint, all of the same length. Cut every fingerprint into pieces of `band`
        numbers (the length can be divided by band). Two texts are possible twins if they agree in at least
        one whole piece at the same position. Return a set of tuples (name, name) with the smaller name first.
        There can be 20000 texts, so don't compare each with each: put texts with the same piece into the same
        box.
    ID: prints: nama -> sidik jari, semuanya sama panjang. Potong setiap sidik jari menjadi bagian berisi
        `band` angka (panjangnya bisa dibagi band). Dua teks mungkin kembar kalau minimal satu bagian utuh di
        posisi yang sama persis sama. Kembalikan set berisi tuple (nama, nama) dengan nama yang lebih kecil di
        depan. Teksnya bisa 20000, jadi jangan membandingkan semua dengan semua: masukkan teks dengan bagian
        yang sama ke kotak yang sama.
    Example / Contoh: possible_twins({"a": [1, 2, 3, 4], "b": [1, 2, 9, 9], "c": [3, 4, 1, 2]}, 2)   -> {("a", "b")}
    """
    pass


def fair_sample(stream, k, rng):
    """
    Exercise 8 / Soal 8: A fair choice from an endless line (reservoir sampling).
    EN: stream gives you items one after the other, you don't know how many, and they are too many for the
        memory. Return a list of k of them, so that every item has the same chance. If there are only k or
        fewer, return all of them. How: keep the first k. For item number n (from 1, n > k): rng.randrange(n)
        gives a place from 0 to n - 1. If it is lower than k, replace the item at this place in your list.
    ID: stream memberimu item satu per satu, kamu tidak tahu berapa banyak, dan terlalu banyak untuk disimpan
        di memori. Kembalikan list berisi k di antaranya, sehingga setiap item punya peluang yang sama. Kalau
        jumlahnya hanya k atau kurang, kembalikan semuanya. Caranya: simpan k yang pertama. Untuk item nomor n
        (mulai dari 1, n > k): rng.randrange(n) memberi tempat dari 0 sampai n - 1. Kalau lebih kecil dari k,
        ganti item di tempat itu di list-mu.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def dense_groups(points, radius, least):
    """
    Exercise 9 / Soal 9 (Challenge): Groups of any shape (DBSCAN).
    EN: Two points are neighbors if their distance is <= radius; every point is also its own neighbor. A point
        with `least` or more neighbors is a core point. Core points that are neighbors belong to the same
        group. A point that isn't a core point, but has a core point as a neighbor, belongs to the group of
        one of them (any). All others are noise. Return a list with one number per point: -1 for noise,
        otherwise the number of its group. The groups can have any numbers from 0, but every group its own.
    ID: Dua titik bertetangga kalau jaraknya <= radius; setiap titik juga tetangga dirinya sendiri. Titik
        dengan `least` tetangga atau lebih adalah titik inti. Titik inti yang bertetangga termasuk kelompok
        yang sama. Titik yang bukan titik inti, tapi punya titik inti sebagai tetangga, termasuk kelompok
        salah satunya (bebas). Semua yang lain adalah noise. Kembalikan list berisi satu angka per titik: -1
        untuk noise, kalau tidak, nomor kelompoknya. Kelompoknya boleh bernomor berapa saja mulai dari 0, tapi
        setiap kelompok punya nomornya sendiri.
    """
    pass


def often_seen(stream, memory):
    """
    Exercise 10 / Soal 10 (Challenge): Find the most frequent ones with almost no memory (Misra-Gries).
    EN: stream gives you millions of items, but you may only remember `memory` counters. For every item:
            - if it has a counter, add 1
            - otherwise, if fewer than `memory` counters exist, give it a new one with 1
            - otherwise subtract 1 from ALL counters and remove those that are now 0 (the new item gets nothing)
        Return the dict item -> counter at the end. Every item that makes up more than 1 / (memory + 1) of the
        stream is surely in it.
    ID: stream memberimu jutaan item, tapi kamu hanya boleh mengingat `memory` penghitung. Untuk setiap item:
            - kalau sudah punya penghitung, tambahkan 1
            - kalau belum, dan penghitungnya masih kurang dari `memory`, beri penghitung baru bernilai 1
            - kalau tidak, kurangi SEMUA penghitung dengan 1 dan hapus yang sekarang 0 (item barunya tidak
              mendapat apa-apa)
        Kembalikan dict item -> penghitung di akhir. Setiap item yang jumlahnya lebih dari 1 / (memory + 1)
        bagian dari stream pasti ada di dalamnya.
    Example / Contoh: often_seen("aabcada", 2)
        -> {"a": 3, "d": 1}   (a a b, then c takes 1 from a and b, then a d a)
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def canteen():
    rng = random.Random(5)
    menu = {"nasi goreng": 0.3, "mie ayam": 0.25, "soto": 0.15, "es teh": 0.35, "kopi": 0.2, "gorengan": 0.2, "air putih": 0.25, "pisang": 0.1}
    baskets = []
    for _ in range(3000):
        basket = {item for item, chance in menu.items() if rng.random() < chance}
        if "kopi" in basket and rng.random() < 0.7:
            basket.add("gorengan")
        if "nasi goreng" in basket and rng.random() < 0.5:
            basket.add("es teh")
        baskets.append(basket or {"air putih"})
    print("3000 made-up receipts / struk rekaan\n\nthe most frequent sets / set yang paling sering:")
    frequent = frequent_sets(baskets, 90)
    for items, count in sorted(frequent.items(), key=lambda pair: -pair[1]):
        if len(items) > 1 and count > 300:
            print(f"  {count:>5}  {' + '.join(sorted(items))}")
    print("\nthe strongest rules / aturan terkuat:")
    rules = [(rule_quality(baskets, first, second), first, second) for items in frequent if len(items) == 2 for first, second in (tuple(items), tuple(items)[::-1])]
    for (support, confidence, lift), first, second in sorted(rules, key=lambda rule: -rule[0][2])[:4]:
        print(f"  {first} -> {second}: {confidence:.0%} of them / dari mereka, lift {lift:.2f}")


def copies():
    texts = {
        "Ani": "Bubble sort membandingkan dua angka yang bersebelahan lalu menukarnya kalau urutannya salah. Ini diulang sampai tidak ada lagi yang ditukar. Algoritma ini mudah dipahami tapi lambat untuk data yang besar.",
        "Budi": "Bubble sort membandingkan dua angka yang bersebelahan lalu menukarnya kalau urutannya salah. Ini diulang sampai tidak ada lagi yang ditukar. Menurut saya algoritma ini mudah dipahami tapi lambat untuk data yang besar.",
        "Citra": "Merge sort membagi list menjadi dua bagian, mengurutkan masing-masing, lalu menggabungkannya kembali. Untuk data yang besar cara ini jauh lebih cepat.",
        "Dedi": "Pada bubble sort, angka terbesar bergerak ke belakang seperti gelembung udara yang naik di dalam air. Jumlah langkahnya kira-kira kuadrat dari jumlah data.",
    }
    pieces = {name: {" ".join(words[place:place + 3]) for place in range(len(words) - 2)} for name, words in ((name, text.lower().split()) for name, text in texts.items())}
    prints = {name: fingerprint(parts, 60) for name, parts in pieces.items()}
    print("possible twins / mungkin kembar:", possible_twins(prints, 3) or "-")
    for a, b in combinations(texts, 2):
        same = sum(x == y for x, y in zip(prints[a], prints[b])) / 60
        print(f"  {a:<6}{b:<6} fingerprints / sidik jari {same:>4.0%}   exact / tepat {similarity(pieces[a], pieces[b]):>4.0%}")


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


def _baskets(seed, count, products, chance):
    rng = random.Random(seed)
    return [{product for product in products if rng.random() < chance} for _ in range(count)]


def _test_rule(t):
    cases = [([{"tea", "rice"}, {"tea"}, {"rice"}, {"egg"}], "tea", "rice"), ([{"a", "b"}, {"a", "b"}, {"b"}], "a", "b"), ([{"a", "b"}, {"a", "b"}, {"b"}], "b", "a"), ([{"a"}, {"b"}], "a", "b")]
    cases += [(_baskets(seed, 12, "abc", 0.5), "a", "c") for seed in (1, 2, 3)]
    for baskets, first, second in cases:
        n1, n2, both = (len([basket for basket in baskets if wanted <= basket]) for wanted in ({first}, {second}, {first, second}))
        t.case(f"rule_quality({[sorted(basket) for basket in baskets]} as sets, {first!r}, {second!r})", rule_quality, (baskets, first, second), (both / len(baskets), both / n1, both * len(baskets) / n1 / n2))


def _test_strange(t):
    rng = random.Random(4)
    for points, k in (([(0, 0), (0, 1), (0, 2), (9, 0)], 1), ([(0, 0), (0, 1), (0, 2), (9, 0)], 3), ([(1, 1), (1, 1), (4, 5)], 1), ([(1, 1), (1, 1), (4, 5)], 2), ([(rng.randrange(20), rng.randrange(20)) for _ in range(12)], 4)):
        expected = []
        for number, (x, y) in enumerate(points):
            expected.append(sorted(((x - a) ** 2 + (y - b) ** 2) ** 0.5 for a, b in points[:number] + points[number + 1:])[k - 1])
        t.case(f"how_strange({points}, {k})", how_strange, (points, k), expected)


def _test_frequent(t):
    cases = [([{"a", "b"}, {"a", "b"}, {"a", "c"}], 2), ([], 1), ([{"a"}, {"b"}], 2), ([{"a", "b", "c", "d"}] * 3, 3), ([{"a", "b"}, {"b", "c"}, {"a", "c"}, {"a", "b", "c"}], 2), ([set(), {"x"}], 1)]
    cases += [(_baskets(seed, 15, "abcdef", 0.6), least) for seed, least in ((1, 5), (2, 7), (3, 3))]
    for baskets, least in cases:
        products = sorted(set().union(*baskets))
        label = f"frequent_sets({[sorted(basket) for basket in baskets]} as sets, {least})"
        got = t.call(label, frequent_sets, baskets, least)
        t.ok(label, isinstance(got, dict) and all(isinstance(items, frozenset) for items in got), f"expected a dict with a frozenset as every key, got {str(got)[:120]}")
        if t.problem:
            return
        for size in range(1, len(products) + 1):
            for items in combinations(products, size):
                count = sum(set(items) <= basket for basket in baskets)
                expected = count if count >= least else None
                t.ok(label, got.get(frozenset(items)) == expected, f"{set(items)} is in {count} baskets, so {f'its value should be {count}' if expected else 'it should not be in the result'}, but it is {got.get(frozenset(items), 'missing')}")
        t.ok(label, all(items and items <= set(products) for items in got), "the result contains an empty set or an unknown product")
    rng = random.Random(6)
    baskets = [{rng.randrange(2000) for _ in range(12)} for _ in range(3000)]
    for number, basket in enumerate(baskets):
        basket -= {5000, 5001, 5002}
        if number % 10 == 0:
            basket |= {5000, 5001, 5002}
    label = "frequent_sets(3000 baskets with 2000 different products, 100)"
    got = t.call(label, frequent_sets, baskets, 100)
    family = {frozenset(items): 300 for size in (1, 2, 3) for items in combinations((5000, 5001, 5002), size)}
    t.ok(label, got == family, f"expected the 7 sets that you can build from the products 5000, 5001 and 5002 (300 times each), got {str(got)[:120]}")


def _test_pages(t):
    rng = random.Random(7)
    cases = [({"a": ["b"], "b": ["a"]}, 0.85, 5), ({"a": ["b"], "b": [], "c": ["b", "a"]}, 0.85, 1), ({"a": ["b"], "b": [], "c": ["b", "a"]}, 0.85, 30), ({"a": []}, 0.5, 3), ({"a": ["b"], "b": ["c"], "c": ["a", "b"]}, 0.7, 0), ({"a": ["a", "b"], "b": ["a"]}, 1, 4)]
    cases += [({page: rng.sample("abcdef", rng.randrange(4)) for page in "abcdef"}, 0.85, 20)]
    for links, stay, rounds in cases:
        pages = list(links)
        row = [1 / len(pages)] * len(pages)
        for _ in range(rounds):
            row = [sum(row[k] * ((1 - stay) / len(pages) + stay * ((goal in links[page]) / len(links[page]) if links[page] else 1 / len(pages))) for k, page in enumerate(pages)) for goal in pages]
        t.case(f"important_pages({links}, {stay}, {rounds})", important_pages, (links, stay, rounds), dict(zip(pages, row)))


def _test_print(t):
    for words, size in (({"tea"}, 3), ({"tea", "rice", "egg"}, 5), ({"a", "b"}, 1), ({str(number) for number in range(60)}, 20)):
        rows = [sorted((zlib.crc32(f"{word}|{seed}".encode()) * 2654435761) % 4294967296 for word in words) for seed in range(size)]
        t.case(f"fingerprint({words if len(words) < 9 else '60 words'}, {size})", fingerprint, (words, size), [row[0] for row in rows])


def _test_twins(t):
    rng = random.Random(2)
    cases = [({"a": [1, 2, 3, 4], "b": [1, 2, 9, 9], "c": [3, 4, 1, 2]}, 2), ({"b": [1, 1], "a": [1, 1], "c": [1, 2]}, 1), ({"b": [1, 1], "a": [1, 1], "c": [1, 2]}, 2), ({}, 2), ({"a": [1]}, 1), ({"a": [1, 12], "b": [11, 2]}, 2)]
    cases += [({name: [rng.randrange(3) for _ in range(6)] for name in "hgfedcba"}, band) for band in (1, 2, 3, 6)]
    for prints, band in cases:
        expected = {(a, b) for a, b in combinations(sorted(prints), 2) if any(prints[a][k:k + band] == prints[b][k:k + band] for k in range(0, len(prints[a]), band))}
        t.case(f"possible_twins({prints}, {band})", possible_twins, (prints, band), expected)
    prints = {f"t{number:05}": [number * 20 + place for place in range(20)] for number in range(20000)}
    prints["t00007"][8:12] = prints["t19000"][8:12]
    t.case("possible_twins(20000 fingerprints, 4)", possible_twins, (prints, 4), {("t00007", "t19000")})


def _test_sample(t):
    for items, k in (([1, 2, 3], 3), ([1, 2], 5), ([], 2)):
        t.case(f"fair_sample({items}, {k}, rng)", lambda *args: sorted(fair_sample(*args)), (items, k, random.Random(1)), items)
    for n, k in ((6, 2), (10, 1), (5, 4)):
        rng, counts = random.Random(n), Counter()
        label = f"6000 times fair_sample(a generator with the numbers 0 to {n - 1}, {k}, rng)"
        t.current = label
        for _ in range(6000):
            got = fair_sample((number for number in range(n)), k, rng)
            if not isinstance(got, list) or len(set(got)) != k:
                t.fail(label, f"expected a list with {k} different items, got {got!r}")
                return
            counts.update(got)
        for number in range(n):
            t.ok(label, abs(counts[number] / 6000 - k / n) < 0.035, f"every item should be chosen in {k / n:.0%} of all cases, but {number} was chosen in {counts[number] / 6000:.0%}")


def _test_dense(t):
    rng = random.Random(3)
    line = [(number, 0) for number in range(6)]
    cases = [(line + [(20, 0)], 1, 2), (line + [(20, 0)], 1, 3), (line, 0.5, 2), (line, 0.5, 1), ([(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2.5, 9)], 1, 3), ([], 1, 1), ([(5, 5)], 1, 1), ([(0, 0), (1, 0), (2, 0), (4, 0), (5, 0), (6, 0), (3, 0)], 1, 4), ([(0, 0), (0, 1), (0, -1), (1, 0), (2, 0), (3, 0), (3, 1), (3, -1)], 1, 4)]
    cases += [([(rng.randrange(14), rng.randrange(14)) for _ in range(40)], radius, least) for radius, least in ((1.5, 3), (2, 4), (2.3, 5))]
    for points, radius, least in cases:
        label = f"dense_groups({points}, {radius}, {least})"
        got = t.call(label, dense_groups, points, radius, least)
        t.ok(label, isinstance(got, list) and len(got) == len(points), f"expected a list with {len(points)} numbers, got {got!r}")
        if t.problem:
            return
        size = range(len(points))
        near = [{b for b in size if math.dist(points[a], points[b]) <= radius} for a in size]
        core = [a for a in size if len(near[a]) >= least]
        team = {a: a for a in core}
        for _ in core:
            for a in core:
                team[a] = min(team[b] for b in near[a] if b in team)
        for a in size:
            around = [b for b in near[a] if b in team]
            if not around:
                t.ok(label, got[a] == -1, f"point {points[a]} is noise, expected -1, got {got[a]}")
            else:
                t.ok(label, got[a] != -1 and any(got[a] == got[b] for b in around), f"point {points[a]} has a core point as a neighbor, but got {got[a]}" if a not in team else f"the core point {points[a]} should be in a group, got {got[a]}")
        for a, b in combinations(core, 2):
            t.ok(label, (got[a] == got[b]) == (team[a] == team[b]), f"the core points {points[a]} and {points[b]} should be in {'the same group' if team[a] == team[b] else 'different groups'}, got {got[a]} and {got[b]}")


def _test_often(t):
    def slow(items, memory):
        table = []
        for item in items:
            keys = [key for key, _ in table]
            if item in keys:
                table[keys.index(item)][1] += 1
            elif len(table) < memory:
                table.append([item, 1])
            else:
                table = [[key, count - 1] for key, count in table if count - 1 > 0]
        return {key: count for key, count in table}
    rng = random.Random(11)
    for text, memory in (("aabcada", 2), ("", 2), ("abc", 1), ("aaab", 1), ("abcabcabc", 3), ("abcd", 3), *(("".join(rng.choice("aaabbcdef") for _ in range(30)), memory) for memory in (1, 2, 3, 4))):
        t.case(f"often_seen({text!r}, {memory})", often_seen, (text, memory), slow(text, memory))
    label = "often_seen(a generator with 300000 numbers, 3)"
    t.current = label
    got = often_seen((7 if number % 3 == 0 else number for number in range(300000)), 3)
    t.ok(label, 7 in got and len(got) <= 3, f"7 is a third of the stream, so it must be in the result, got {got}")


if __name__ == "__main__":
    if "--canteen" in sys.argv:
        canteen()
        raise SystemExit
    if "--copies" in sys.argv:
        copies()
        raise SystemExit
    _check_all("Topic 62", [
        (rule_quality, _test_rule, (), ()),
        (similarity, _cases(similarity, "similarity", [(({1, 2, 3}, {2, 3, 4}), 0.5), ((set(), set()), 0), (({1}, set()), 0), (({1, 2}, {1, 2}), 1), (({"a", "b", "c", "d"}, {"d"}), 0.25)]), (), ()),
        (how_strange, _test_strange, (), ()),
        (frequent_sets, _test_frequent, (), ()),
        (important_pages, _test_pages, (), ()),
        (fingerprint, _test_print, ("number_for",), ()),
        (possible_twins, _test_twins, (), ()),
        (fair_sample, _test_sample, (), ()),
        (dense_groups, _test_dense, (), ()),
        (often_seen, _test_often, (), ()),
    ])
