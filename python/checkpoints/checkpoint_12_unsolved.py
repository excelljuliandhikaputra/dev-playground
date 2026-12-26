"""
Checkpoint 12 - Signals, Mining, Systems & Plans (UNSOLVED)
Checkpoint 12 - Sinyal, Mining, Sistem & Rencana (BELUM DIKERJAKAN)
===================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 61-64 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_12_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 61-64. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_12_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_12_solved.py. / Simpan jawabanmu sebagai checkpoint_12_solved.py.
"""

import math
import random
from fractions import Fraction


def count_claps(signal, size, limit):
    """
    Task 1 / Soal 1
    EN: Somebody claps to switch on the light. signal is a list of numbers from a microphone. Cut it into blocks of
        `size` numbers; what is left at the end and doesn't fill a block is ignored. The loudness of a block
        is the root
        of the mean of its squares. A block is loud if its loudness is at least `limit`. Loud blocks directly
        after each
        other are one clap. Return the number of claps.
    ID: Seseorang bertepuk tangan untuk menyalakan lampu. signal adalah list angka dari mikrofon. Potong menjadi blok
        berisi `size` angka; sisa di akhir yang tidak memenuhi satu blok diabaikan. Kerasnya sebuah blok
        adalah akar dari
        rata-rata kuadratnya. Sebuah blok keras kalau kerasnya minimal `limit`. Blok keras yang langsung
        berurutan adalah
        satu tepukan. Kembalikan jumlah tepukan.
    Example / Contoh: count_claps([0, 0, 5, -5, 4, 4, 0, 1, -6, 6], 2, 3)   -> 2
    """
    pass


def closed_fields(picture):
    """
    Task 2 / Soal 2
    EN: An O has one hole, a B has two, a C has none. picture is a list of strings of the same length, "#" is ink and
        "." is paper. Paper belongs together if it touches at a side (not only at a corner). Return how many pieces of
        paper are completely surrounded by ink, so that they don't reach the edge of the picture. The picture can have
        300 x 300 characters.
    ID: Huruf O punya satu lubang, B punya dua, C tidak punya. picture adalah list berisi string yang sama
        panjang, "#" adalah tinta dan "." adalah kertas. Kertas termasuk satu bagian kalau bersentuhan di
        sisinya (bukan hanya di sudutnya). Kembalikan berapa bagian kertas yang sepenuhnya dikelilingi tinta,
        jadi tidak mencapai tepi gambar. Gambarnya bisa 300 x 300 karakter.
    Example / Contoh: closed_fields(["###.", "#.#.", "###."])   -> 1
    """
    pass


def suggest(baskets, cart, least):
    """
    Task 3 / Soal 3
    EN: baskets is a list of sets: what earlier customers bought together. cart is the set of a new customer. Which
        product should the shop suggest? Only look at products that are not in the cart and that are in at
        least `least`
        baskets together with the WHOLE cart. Return the one with the highest lift: its share among the
        baskets with the
        whole cart, divided by its share among all baskets. With equal lift, the first one in the alphabet.
        None if there
        is no such product.
    ID: baskets adalah list berisi set: apa yang dibeli bersamaan oleh pelanggan sebelumnya. cart adalah set milik
        pelanggan baru. Produk mana yang sebaiknya disarankan toko? Lihat hanya produk yang tidak ada di cart
        dan ada di
        minimal `least` keranjang bersama SELURUH isi cart. Kembalikan yang lift-nya tertinggi: bagiannya di antara
        keranjang yang berisi seluruh cart, dibagi bagiannya di antara semua keranjang. Kalau lift-nya sama,
        yang pertama
        menurut alfabet. None kalau tidak ada produk seperti itu.
    Example / Contoh: suggest([{"tea", "milk", "rice"}, {"tea", "milk", "rice"}, {"rice"}, {"rice"}], {"tea"},
        2)
        -> "milk"
    """
    pass


def same_person(accounts):
    """
    Task 4 / Soal 4
    EN: accounts is a dict: account name -> list of details (phone numbers, addresses, devices). Two accounts
        belong to the same person if they share at least one detail, also through other accounts: if a and b
        share a phone, and b and c share an address, then a, b and c are one person. Return all persons with
        at least two accounts: a sorted list, each person a sorted list of names. There can be 30000 accounts.
    ID: accounts adalah dict: nama akun -> list detail (nomor telepon, alamat, perangkat). Dua akun milik
        orang yang sama kalau minimal satu detailnya sama, juga lewat akun lain: kalau a dan b punya telepon
        yang sama, dan b dan c punya alamat yang sama, maka a, b, dan c adalah satu orang. Kembalikan semua
        orang dengan minimal dua akun: list terurut, setiap orang adalah list nama yang terurut. Akunnya bisa
        30000.
    Example / Contoh: same_person({"x": ["0812"], "a": ["0812", "Jl. Mawar"], "k": ["0857"]})   -> [["a", "x"]]
    """
    pass


def wrong_bit(table):
    """
    Task 5 / Soal 5
    EN: Before a table of bits was sent, check bits were added: the last bit of every row makes the number of ones in
        this row even, and the last row does the same for every column. On the way, at most one bit was
        flipped (it can
        also be a check bit). Return its place as a tuple (row, column), counted from 0, or None if everything
        is fine.
    ID: Sebelum sebuah tabel bit dikirim, bit pemeriksa ditambahkan: bit terakhir di setiap baris membuat jumlah angka
        satu di baris itu genap, dan baris terakhir melakukan hal yang sama untuk setiap kolom. Di perjalanan, paling
        banyak satu bit terbalik (bisa juga bit pemeriksa). Kembalikan tempatnya sebagai tuple (baris, kolom),
        dihitung
        dari 0, atau None kalau semuanya baik.
    Example / Contoh: wrong_bit([[1, 0, 1], [1, 0, 0], [1, 1, 0]])   -> (1, 0)
    """
    pass


def calmest_rooms(noise):
    """
    Task 6 / Soal 6
    EN: An even number of students share rooms, always two in one room. noise[a][b] says how much a and b disturb each
        other (the same as noise[b][a]). Return the lowest possible total noise of all rooms. There can be 18
        students:
        that is 34 million ways to put them into rooms, too many to try them all.
    ID: Sejumlah genap mahasiswa berbagi kamar, selalu dua orang per kamar. noise[a][b] mengatakan seberapa
        besar a dan b saling mengganggu (sama dengan noise[b][a]). Kembalikan total gangguan terendah yang
        mungkin dari semua kamar. Mahasiswanya bisa 18: ada 34 juta cara menempatkan mereka, terlalu banyak
        untuk dicoba semua.
    Example / Contoh: calmest_rooms([[0, 1, 2, 9], [1, 0, 9, 2], [2, 9, 0, 9], [9, 2, 9, 0]])
        -> 4   (0 + 2 and 1 + 3)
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


def _test_claps(t):
    rng = random.Random(1)
    cases = [([0, 0, 5, -5, 4, 4, 0, 1, -6, 6], 2, 3), ([], 3, 1), ([9, 9], 3, 1), ([3, 3, 3, 3], 2, 3), ([0, 0, 9], 2, 1), ([-4, 4, 0, 0, 0, 0, 4, -4], 2, 4), ([1, 7], 2, 4.5), ([2, 0, 0, 0, 2, 0, 0, 0], 4, 1)]
    cases += [([rng.randrange(-5, 6) for _ in range(23)], size, limit) for size, limit in ((1, 4), (2, 3.6), (3, 3.3), (4, 3.05))]
    for signal, size, limit in cases:
        letters = "".join("x" if sum(n * n for n in signal[k * size:k * size + size]) >= limit * limit * size - 1e-9 else " " for k in range(len(signal) // size))
        t.case(f"count_claps({signal}, {size}, {limit})", count_claps, (signal, size, limit), len(letters.split()))


def _test_fields(t):
    rng = random.Random(2)
    cases = [(["###.", "#.#.", "###."], 1), (["###", "#.#", "###", "#.#", "###"], 2), (["###", "#..", "###"], 0), (["."], 0), (["#"], 0), (["####", "#.##", "##.#", "####"], 2), (["#####", "#...#", "#.#.#", "#...#", "#####"], 1), (["#####", "#.###", "#..##", "####."], 1), (["#.#", "#.#", "###"], 0), (["###", "#.#", "#.#"], 0)]
    for picture, expected in cases:
        t.case(f"closed_fields({picture})", closed_fields, (picture,), expected)
    for _ in range(6):
        picture = ["".join(rng.choice("##.") for _ in range(9)) for _ in range(7)]
        color = {(y, x): y * 9 + x for y in range(7) for x in range(9) if picture[y][x] == "."}
        for _ in range(63):
            for y, x in color:
                color[y, x] = min(color[near] for near in ((y, x), (y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)) if near in color)
        edge = {number for (y, x), number in color.items() if y in (0, 6) or x in (0, 8)}
        t.case(f"closed_fields({picture})", closed_fields, (picture,), len(set(color.values()) - edge))
    big = ["#" * 300] + ["#" + "." * 298 + "#"] * 148 + ["#" * 300] + ["#" + "." * 298 + "#"] * 149 + ["#" * 300]
    t.case("closed_fields(300 x 300 characters)", closed_fields, (big,), 2)


def _test_suggest(t):
    rng = random.Random(3)
    cases = [([{"tea", "milk", "rice"}, {"tea", "milk", "rice"}, {"rice"}, {"rice"}], {"tea"}, 2), ([{"a", "b"}, {"a", "c"}, {"b"}, {"c"}], {"a"}, 1), ([{"a", "b"}], {"a", "b"}, 1), ([{"a", "b"}], {"z"}, 1), ([], {"a"}, 1), ([{"a", "b", "c"}, {"a", "c"}, {"b"}, {"a", "b", "d"}], {"a", "b"}, 1), ([{"a", "b"}, {"a", "b"}, {"b"}, {"a", "c"}], {"a"}, 2), ([{"a", "b"}, {"a", "b"}, {"b"}, {"a", "c"}], {"a"}, 1)]
    while len(cases) < 18:
        baskets = [{product for product in "abcdef" if rng.random() < 0.5} for _ in range(12)]
        cases.append((baskets, set(rng.sample("abcdef", rng.randrange(1, 3))), rng.randrange(1, 4)))
    for baskets, cart, least in cases:
        ranking = []
        for product in "abcdef" if "tea" not in cart else ("milk", "rice"):
            both, single = sum((cart | {product}) <= basket for basket in baskets), sum(product in basket for basket in baskets)
            if product not in cart and both >= max(1, least):
                ranking.append((-Fraction(both, single), product, both))
        ranking.sort()
        if len({(lift, both) for lift, _, both in ranking if lift == ranking[0][0]}) < 2:
            t.case(f"suggest({[sorted(basket) for basket in baskets]} as sets, {cart}, {least})", suggest, (baskets, cart, least), ranking[0][1] if ranking else None)


def _test_person(t):
    rng = random.Random(4)
    cases = [{"x": ["0812"], "a": ["0812", "Jl. Mawar"], "k": ["0857"]}, {}, {"a": []}, {"a": ["1"], "b": ["2"], "c": ["1", "2"]}, {"d": ["1"], "c": ["2"], "b": ["1"], "a": ["2"]}, {"a": ["1", "1"]}, {"a": ["1"], "b": ["1", "2"], "c": ["2", "3"], "d": ["3"], "e": ["4"]}]
    cases += [{name: [str(rng.randrange(14)) for _ in range(rng.randrange(3))] for name in rng.sample("abcdefghij", 10)} for _ in range(6)]
    for accounts in cases:
        team = {name: name for name in accounts}
        for _ in accounts:
            for a in accounts:
                team[a] = min(team[b] for b in accounts if a == b or set(accounts[a]) & set(accounts[b]))
        groups = [sorted(name for name in accounts if team[name] == leader) for leader in sorted(set(team.values()))]
        t.case(f"same_person({accounts})", same_person, (accounts,), [group for group in groups if len(group) > 1])
    chain = {f"n{number:05}": [f"p{number // 2}", f"q{(number + 1) // 2}"] if number < 20000 else [f"alone{number}"] for number in range(29990)}
    chain.update({f"z{number}": ["shop"] for number in range(9)})
    t.case("same_person(29999 accounts)", same_person, (chain,), [[f"n{number:05}" for number in range(20000)], [f"z{number}" for number in range(9)]])


def _test_bit(t):
    rng = random.Random(5)
    for height, width in ((2, 2), (1, 3), (3, 1), (4, 5)):
        table = [[rng.randrange(2) for _ in range(width)] for _ in range(height)]
        for row in table:
            row.append(row.count(1) % 2)
        table.append([[row[place] for row in table].count(1) % 2 for place in range(width + 1)])
        t.case(f"wrong_bit({table})", wrong_bit, (table,), None)
        for y in range(height + 1):
            for x in range(width + 1):
                broken = [list(row) for row in table]
                broken[y][x] = 1 - broken[y][x]
                t.case(f"wrong_bit({broken})", wrong_bit, (broken,), (y, x))


def _test_rooms(t):
    def slow(left):
        return min((noise[left[0]][b] + slow([c for c in left[1:] if c != b]) for b in left[1:]), default=0)
    rng = random.Random(6)
    for count in (4, 2, 4, 6, 6, 8, 8):
        noise = [[0] * count for _ in range(count)]
        for a in range(count):
            for b in range(a):
                noise[a][b] = noise[b][a] = rng.randrange(1, 30)
        if t.problem is None:
            t.case(f"calmest_rooms({noise})", calmest_rooms, (noise,), slow(list(range(count))))
    order, own = rng.sample(range(18), 18), [rng.randrange(9) for _ in range(18)]
    noise = [[0 if a == b else own[a] + own[b] + (0 if order.index(a) // 2 == order.index(b) // 2 else 1 + (a * b + a + b) % 7) for b in range(18)] for a in range(18)]
    t.case("calmest_rooms(18 students)", calmest_rooms, (noise,), sum(own))


if __name__ == "__main__":
    _check_all("Checkpoint 12", [
        (count_claps, _test_claps, (), ()),
        (closed_fields, _test_fields, (), ()),
        (suggest, _test_suggest, (), ()),
        (same_person, _test_person, (), ()),
        (wrong_bit, _test_bit, (), ()),
        (calmest_rooms, _test_rooms, (), ()),
    ])
