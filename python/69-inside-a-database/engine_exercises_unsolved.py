"""
Topic 69 - Inside a Database Exercises (UNSOLVED)
Topik 69 - Latihan Isi Dalam Database (BELUM DIKERJAKAN)
========================================================
EN - How to use:
    1. Replace every `pass` with your own code. For a class, write all its methods in place of `pass`.
    2. Run:  python engine_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python engine_exercises_solved.py --speed     SQLite with and without an index, and your
       B-tree (Exercise 9)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Untuk class, tulis semua method-nya di tempat `pass`.
    2. Jalankan:  python engine_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python engine_exercises_solved.py --speed     SQLite dengan dan tanpa index, dan B-tree
       buatanmu (Soal 9)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive (only Exercise 9 may change its tree), don't rename anything, don't
      edit the checker. Jangan ubah data yang kamu terima (hanya Soal 9 yang boleh mengubah pohonnya), jangan
      ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as engine_exercises_solved.py. / Simpan jawabanmu sebagai engine_exercises_solved.py.
"""

import hashlib
import heapq
import itertools
import random
import sqlite3
import sys
import time


def spots(text, size, count):
    """Finished / Sudah jadi: `count` places from 0 to size - 1 that belong to this text, always the same
    ones. / `count` tempat dari 0 sampai size - 1 milik teks ini, selalu sama."""
    return [int.from_bytes(hashlib.sha256(f"{number}:{text}".encode()).digest()[:8], "big") % size for number in range(count)]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def read_row(page, number):
    """
    Exercise 1 / Soal 1: A table is only bytes.
    EN: page is a bytes object with the rows of a table, one after the other. Every row has 18 bytes: 4 bytes
        for the id, 12 bytes for the name (UTF-8, filled up with zero bytes at the end), 2 bytes for the GPA
        times 100. The numbers are saved with the biggest byte first ("big"). Return row `number` (the first
        one is 0) as a tuple (id, name, gpa), or None if the page doesn't have this row.
    ID: page adalah objek bytes berisi baris-baris sebuah tabel secara berurutan. Setiap baris punya 18 byte:
        4 byte untuk id, 12 byte untuk nama (UTF-8, diisi byte nol di akhirnya), 2 byte untuk IPK dikali 100.
        Angkanya disimpan dengan byte terbesar dulu ("big"). Kembalikan baris nomor `number` (yang pertama 0)
        sebagai tuple (id, name, gpa), atau None kalau halamannya tidak punya baris ini.
    """
    pass


def pages_to_read(ranges, low, high):
    """
    Exercise 2 / Soal 2: The fastest page is the one you don't read (zone map).
    EN: For every page of a table, the database remembers the smallest and the largest value: ranges is a list
        of tuples (smallest, largest), or None for an empty page. Somebody looks for all values from low to
        high (both included). Return a list with the numbers of all pages that could contain one (the first
        page is 0).
    ID: Untuk setiap halaman sebuah tabel, database mengingat nilai terkecil dan terbesarnya: ranges adalah
        list berisi tuple (terkecil, terbesar), atau None untuk halaman kosong. Seseorang mencari semua nilai
        dari low sampai high (termasuk keduanya). Kembalikan list berisi nomor semua halaman yang mungkin
        mengandungnya (halaman pertama 0).
    Example / Contoh: pages_to_read([(1, 5), (6, 9), None, (4, 7)], 5, 5)   -> [0, 3]
    """
    pass


def join(left, right):
    """
    Exercise 3 / Soal 3: How JOIN really works (hash join).
    EN: left and right are tables, lists of tuples (key, value). Return a sorted list of tuples (key, left
        value, right value) for every pair of rows with the same key. A key can be there several times on both
        sides, then every pair counts. Rows with the key None never fit to anything, just like NULL in SQL.
        Both tables can have 100000 rows, so don't compare every row with every row.
    ID: left dan right adalah tabel, yaitu list berisi tuple (key, value). Kembalikan list terurut berisi
        tuple (key, nilai kiri, nilai kanan) untuk setiap pasangan baris dengan key yang sama. Sebuah key bisa
        muncul beberapa kali di kedua sisi, lalu setiap pasangan dihitung. Baris dengan key None tidak pernah
        cocok dengan apa pun, sama seperti NULL di SQL. Kedua tabel bisa punya 100000 baris, jadi jangan
        membandingkan setiap baris dengan setiap baris.
    Example / Contoh: join([(1, "Ani"), (2, "Budi")], [(1, "SQL"), (1, "Web")])
        -> [(1, "Ani", "SQL"), (1, "Ani", "Web")]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def encode_column(values):
    """
    Exercise 4 / Soal 4: 1 million rows, 3 cities (column store).
    EN: values is one column of a table, a list of texts. Many of them are the same, so save it in two parts.
        Return a tuple (names, runs): names is a sorted list of all different texts. runs is a list of tuples
        (number, count): the text names[number] comes `count` times directly after each other. Two runs next
        to each other never have the same number.
    ID: values adalah satu kolom dari tabel, yaitu list berisi teks. Banyak yang sama, jadi simpan dalam dua
        bagian. Kembalikan tuple (names, runs): names adalah list terurut berisi semua teks yang berbeda. runs
        adalah list berisi tuple (nomor, jumlah): teks names[nomor] muncul `jumlah` kali langsung berurutan.
        Dua run yang bersebelahan tidak pernah punya nomor yang sama.
    Example / Contoh: encode_column(["Malang", "Malang", "Batu", "Malang"])
        -> (["Batu", "Malang"], [(1, 2), (0, 1), (1, 1)])
    """
    pass


class Bloom:
    """
    Exercise 5 / Soal 5: "Surely not" or "maybe" (Bloom filter).
    EN: A small memory of `size` switches, all off at the beginning. It answers in no time whether it is worth
        looking on the disk. Write these methods:
            Bloom(size, count)
            add(text)       switch on all places spots(text, size, count)
            maybe(text)     True if all places of this text are on (maybe it was added, maybe other texts
                            switched them on), False if one is off (it was surely never added)
    ID: Memori kecil berisi `size` sakelar, awalnya semua mati. Ia menjawab seketika apakah ada gunanya
        mencari di disk. Tulis method berikut:
            Bloom(size, count)
            add(text)       nyalakan semua tempat spots(text, size, count)
            maybe(text)     True kalau semua tempat teks ini menyala (mungkin sudah ditambahkan, mungkin teks
                            lain yang menyalakannya), False kalau ada satu yang mati (pasti belum pernah
                            ditambahkan)
    """
    pass


def merge_sorted(parts):
    """
    Exercise 6 / Soal 6: Sort more than fits into the memory (external merge).
    EN: Write a generator (yield). parts is a list of iterables, each of them is already sorted. Give all
        values in sorted order, one after the other. The parts are huge files, some even endless, so never
        read a whole part: remember only the next value of each one. There can be 2000 parts, so don't look at
        all of them for every value; a heap (heapq.heappush, heapq.heappop) knows the smallest one quickly.
        heapq.merge would do everything alone, so it isn't allowed here.
    ID: Tulis sebuah generator (yield). parts adalah list berisi iterable, masing-masing sudah terurut.
        Berikan semua nilainya secara terurut, satu per satu. Bagian-bagiannya adalah file raksasa, bahkan ada
        yang tidak berujung, jadi jangan pernah membaca seluruh bagian: ingat hanya nilai berikutnya dari
        masing-masing. Bisa ada 2000 bagian, jadi jangan melihat semuanya untuk setiap nilai; sebuah heap
        (heapq.heappush, heapq.heappop) tahu yang terkecil dengan cepat. heapq.merge akan melakukan semuanya
        sendiri, jadi di sini tidak boleh dipakai.
    Example / Contoh: list(merge_sorted([[1, 4], [2, 3, 9], []]))   -> [1, 2, 3, 4, 9]
    """
    pass


class Store:
    """
    Exercise 7 / Soal 7: Never change a file, only write new ones (LSM tree).
    EN: Many modern databases work like this. New values go into a small memory. When it is full, it is
        written as a new file. Write these methods:
            Store(limit)       empty. The attribute `files` is a list, the oldest file first. A file is a
                               sorted list of tuples (key, value)
            set(key, value)    put it into the memory (an old value there is replaced). If the memory now has
                               `limit` different keys, add it to files as a new file, and begin with an empty
                               memory
            delete(key)        exactly like set(key, None). None means "deleted"; it is needed because older
                               files can still contain the key
            get(key)           the newest value: first look into the memory, then into the files from the
                               newest to the oldest. None if it isn't there or was deleted
            compact()          make one file out of all files: only the newest value of every key, and no
                               deleted keys. If nothing is left, files is empty. The memory doesn't change
    ID: Banyak database modern bekerja seperti ini. Nilai baru masuk ke memori kecil. Kalau penuh, memorinya
        ditulis sebagai file baru. Tulis method berikut:
            Store(limit)       kosong. Atribut `files` adalah list, file tertua dulu. Sebuah file adalah list
                               terurut berisi tuple (key, value)
            set(key, value)    masukkan ke memori (nilai lama di sana diganti). Kalau memorinya sekarang punya
                               `limit` key berbeda, tambahkan ke files sebagai file baru, dan mulai lagi
                               dengan memori kosong
            delete(key)        persis seperti set(key, None). None berarti "dihapus"; ini dibutuhkan karena
                               file yang lebih tua bisa masih berisi key itu
            get(key)           nilai terbaru: cari dulu di memori, lalu di file dari yang terbaru sampai yang
                               tertua. None kalau tidak ada atau sudah dihapus
            compact()          jadikan semua file satu file: hanya nilai terbaru setiap key, tanpa key yang
                               dihapus. Kalau tidak ada yang tersisa, files kosong. Memorinya tidak berubah
    """
    pass


def serial_order(schedule):
    """
    Exercise 8 / Soal 8: Was this mix of transactions fair? (serializability)
    EN: Several transactions run at the same time. schedule is a list of steps (name, "read" or "write",
        item), in the order in which they really happened. Two steps are in conflict if they belong to
        different transactions, use the same item, and at least one of them is a write. Then the transaction
        of the earlier step has to come before the other one. Return a list with the names of all transactions
        in an order that obeys all conflicts, as if they had run one after the other. If several orders are
        possible, take the first name in the alphabet whenever you have the choice. If no order is possible (a
        circle), return None.
    ID: Beberapa transaksi berjalan bersamaan. schedule adalah list berisi langkah (name, "read" atau "write",
        item), sesuai urutan terjadinya. Dua langkah berkonflik kalau milik transaksi yang berbeda, memakai
        item yang sama, dan minimal salah satunya write. Maka transaksi dari langkah yang lebih awal harus
        datang sebelum yang lain. Kembalikan list berisi nama semua transaksi dalam urutan yang mematuhi semua
        konflik, seolah-olah berjalan satu per satu. Kalau ada beberapa urutan yang mungkin, ambil nama
        pertama menurut alfabet setiap kali ada pilihan. Kalau tidak ada urutan yang mungkin (lingkaran),
        kembalikan None.
    Example / Contoh: serial_order([("B", "write", "x"), ("A", "read", "x")])   -> ["B", "A"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def insert(root, key, limit):
    """
    Exercise 9 / Soal 9 (Challenge): The tree behind every index (B-tree).
    EN: A node is a dict {"keys": sorted list, "children": list}. A leaf has no children: []. Any other node
        has one child more than keys: child 0 has everything smaller than keys[0], child 1 what lies between
        keys[0] and keys[1], and so on. Put the key into the tree and return the root (it can be a new one;
        root is None for an empty tree). You may change the nodes. If the key is already there, nothing
        changes.
            1. Go down to the right leaf and put the key there, sorted.
            2. If a node now has more than `limit` keys, cut it: the key at the position len(keys) // 2 goes
               up into the parent, everything left of it stays in the node, everything right of it becomes a
               new node next to it. The parent can be too full now, so repeat.
            3. If the root was cut, make a new root with one key and two children.
        That is why all leaves are always equally deep.
    ID: Sebuah node adalah dict {"keys": list terurut, "children": list}. Daun tidak punya anak: []. Node lain
        punya anak satu lebih banyak dari keys: anak 0 berisi semua yang lebih kecil dari keys[0], anak 1 yang
        di antara keys[0] dan keys[1], dan seterusnya. Masukkan key ke pohonnya dan kembalikan root-nya (bisa
        jadi yang baru; root adalah None untuk pohon kosong). Kamu boleh mengubah node-nya. Kalau key-nya
        sudah ada, tidak ada yang berubah.
            1. Turun ke daun yang tepat dan masukkan key-nya di sana, tetap terurut.
            2. Kalau sebuah node sekarang punya lebih dari `limit` key, potong: key di posisi len(keys) // 2
               naik ke parent-nya, semua di kirinya tetap di node itu, semua di kanannya menjadi node baru di
               sebelahnya. Parent-nya bisa jadi sekarang terlalu penuh, jadi ulangi.
            3. Kalau root-nya terpotong, buat root baru dengan satu key dan dua anak.
        Karena itu semua daun selalu sama dalamnya.
    """
    pass


def cheapest_plan(sizes, share):
    """
    Exercise 10 / Soal 10 (Challenge): In which order should the tables be joined? (query planner)
    EN: sizes is a list: table number i has sizes[i] rows. share is a dict (a, b) -> which part of all pairs
        of rows survives when tables a and b (a < b) are in the same result. A pair that isn't in share: 1. If
        a set of tables is joined, the result has   all their sizes multiplied * all shares of pairs inside of
        the set multiplied   rows; the order doesn't matter for that. A plan begins with one table and adds
        one more table each time. Its cost is the sum of the rows of all results on the way, from two tables
        up to the final one. Return the cost of the cheapest plan (0 for a single table). There are up to 14
        tables: 14! orders are too many, but there are only 16384 sets.
    ID: sizes adalah list: tabel nomor i punya sizes[i] baris. share adalah dict (a, b) -> bagian mana dari
        semua pasangan baris yang tersisa kalau tabel a dan b (a < b) ada di hasil yang sama. Pasangan yang
        tidak ada di share: 1. Kalau sekumpulan tabel digabung, hasilnya punya   semua ukurannya dikalikan *
        semua share pasangan di dalam kumpulan itu dikalikan   baris; urutannya tidak berpengaruh untuk itu.
        Sebuah rencana mulai dari satu tabel dan menambah satu tabel setiap kali. Biayanya adalah jumlah baris
        semua hasil di sepanjang jalan, dari dua tabel sampai hasil akhir. Kembalikan biaya rencana termurah
        (0 untuk satu tabel). Ada sampai 14 tabel: 14! urutan terlalu banyak, tapi hanya ada 16384 kumpulan.
    Example / Contoh: cheapest_plan([100, 10, 1000], {(0, 1): 0.1, (1, 2): 0.001})
        -> 110   (first 1 with 2: 10 rows, then with 0: 100 rows)
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def show_speed():
    rng = random.Random(1)
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE students(number INTEGER, name TEXT)")
    numbers = rng.sample(range(10**7), 200000)
    conn.executemany("INSERT INTO students VALUES (?, ?)", ((number, f"student {number}") for number in numbers))
    question = "SELECT name FROM students WHERE number = ?"
    for title in ("without an index / tanpa index", "with an index / dengan index"):
        begin = time.perf_counter()
        for number in numbers[:20]:
            conn.execute(question, (number,)).fetchall()
        plan = conn.execute("EXPLAIN QUERY PLAN " + question, (1,)).fetchone()[-1]
        print(f"{title}: {(time.perf_counter() - begin) / 20 * 1000:.3f} ms per question / per pertanyaan   ({plan})")
        conn.execute("CREATE INDEX IF NOT EXISTS by_number ON students(number)")
    root = None
    for number in numbers[:20000]:
        root = insert(root, number, 100)
    levels, node = 1, root
    while node["children"]:
        levels, node = levels + 1, node["children"][0]
    print(f"Your B-tree with 20000 keys has {levels} levels: so many pages to read. / B-tree buatanmu dengan 20000 key punya {levels} tingkat: sebanyak itu halaman yang dibaca.")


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


def _test_row(t):
    rows = [(7, "Ani", 3.5), (70000, "Zo\u00eb \u00d1", 4.0), (1, "Budi Santoso", 2.07), (4294967295, "", 0.0), (256, "Citra", 3.99)]
    page = b""
    for number, name, gpa in rows:
        code = name.encode("utf-8")
        page += bytes([number // 256 ** 3, number // 65536 % 256, number // 256 % 256, number % 256]) + code + bytes(12 - len(code)) + bytes([round(gpa * 100) // 256, round(gpa * 100) % 256])
    for number in (0, 1, 2, 3, 4, 5, 90):
        label = f"read_row({page!r}, {number})"
        if number < 5:
            t.case(label, read_row, (page, number), rows[number])
        else:
            got = t.call(label, read_row, page, number)
            t.ok(label, got is None, f"the page has only 5 rows, expected None, got {got!r}")


def _test_pages(t):
    rng = random.Random(1)
    cases = [([(1, 5), (6, 9), None, (4, 7)], 5, 5), ([(1, 5), (6, 9), None, (4, 7)], 0, 100), ([], 1, 2), ([(0, 0), (1, 1)], 0, 0), ([(10, 20)], 12, 13), ([(10, 20)], 1, 9), ([(10, 20)], 21, 30), ([(10, 20)], 20, 30), ([(10, 20)], 5, 10)]
    for _ in range(6):
        cases.append(([rng.choice([None, tuple(sorted(rng.choices(range(30), k=2)))]) if rng.random() < 0.3 else tuple(sorted(rng.choices(range(30), k=2))) for _ in range(8)], *sorted(rng.choices(range(30), k=2))))
    for ranges, low, high in cases:
        expected = [number for number, page in enumerate(ranges) if page is not None and set(range(page[0], page[1] + 1)) & set(range(low, high + 1))]
        t.case(f"pages_to_read({ranges}, {low}, {high})", pages_to_read, (ranges, low, high), expected)


def _test_join(t):
    rng = random.Random(2)
    cases = [([(1, "Ani"), (2, "Budi")], [(1, "SQL"), (1, "Web")]), ([], [(1, "a")]), ([(1, "a")], []), ([(None, "a"), (3, "b")], [(None, "c"), (3, "d")]), ([(1, "a"), (1, "b"), (0, "z")], [(1, "c"), (1, "d"), (0, "y")]), ([(5, "a"), (5, "a")], [(5, "b")])]
    cases += [([(rng.randrange(6), rng.choice("abc")) for _ in range(8)], [(rng.randrange(6), rng.choice("xyz")) for _ in range(8)]) for _ in range(4)]
    for left, right in cases:
        t.case(f"join({left}, {right})", join, (left, right), sorted((a, x, y) for a, x in left for b, y in right if a == b and a is not None))
    left, right = [(number, "l") for number in range(100000)], [(number, "r") for number in range(99999, 199999)]
    t.current = "two tables with 100000 rows"
    got = join(left, right)
    t.ok(t.current, got == [(99999, "l", "r")], "the result is wrong")


def _test_column(t):
    rng = random.Random(3)
    for values in (["Malang", "Malang", "Batu", "Malang"], [], ["a"], ["b", "a"], ["x"] * 5, rng.choices(["Surabaya", "Gresik", "Batu"], k=15), sorted(rng.choices("abcd", k=20))):
        names, runs = sorted(dict.fromkeys(values)), []
        for value in values:
            if runs and names[runs[-1][0]] == value:
                runs[-1] = (runs[-1][0], runs[-1][1] + 1)
            else:
                runs.append((names.index(value), 1))
        t.case(f"encode_column({values})", encode_column, (values,), (names, runs))
    t.current = "a column with 200000 rows and 20000 different texts"
    values = [f"t{number:05}" for number in range(20000) for _ in range(10)]
    t.ok(t.current, encode_column(values)[1] == [(number, 10) for number in range(20000)], "the result is wrong")


def _test_bloom(t):
    for size, count in ((50, 3), (8, 2), (1000, 5), (20, 1)):
        bloom, on = Bloom(size, count), set()
        for number in range(12):
            for text in ("ani", "word 3", f"word {number}", "budi", "never", "x"):
                label = f"Bloom({size}, {count}) after add of {[f'word {other}' for other in range(number)]}: maybe({text!r})"
                t.current = label
                got, expected = bloom.maybe(text), all(place in on for place in spots(text, size, count))
                t.ok(label, got is expected, f"the places {spots(text, size, count)} belong to {text!r}, and {sorted(on)} are on: expected {expected}, got {got!r}")
            bloom.add(f"word {number}")
            on |= set(spots(f"word {number}", size, count))


def _test_merge(t):
    rng = random.Random(4)
    for parts in ([[1, 4], [2, 3, 9], []], [], [[], []], [[5]], [[1, 1], [1], [0, 1]], [["ani", "eka"], ["budi"]], [sorted(rng.choices(range(50), k=rng.randrange(9))) for _ in range(6)]):
        label = f"list(merge_sorted({parts}))"
        t.current = label
        got = merge_sorted([iter(part) for part in parts])
        t.ok(label, hasattr(got, "__next__"), f"expected a generator (use yield), got {got!r}")
        if t.problem:
            return
        got = list(got)
        expected = sorted(value for part in parts for value in part)
        t.ok(label, got == expected, f"expected {expected}, got {got}")
    read = []

    def slow(number):
        for value in itertools.count(number, 3):
            read.append(value)
            yield value
    t.current = "the first 10 values of 3 endless parts"
    got = list(itertools.islice(merge_sorted([slow(0), slow(1), slow(2)]), 10))
    t.ok(t.current, got == list(range(10)), f"expected {list(range(10))}, got {got}")
    t.ok(t.current, len(read) <= 13, f"13 values are enough to know this, but you read {len(read)}")
    t.current = "2000 parts with 60 values"
    parts = [range(number, 120000, 2000) for number in range(2000)]
    t.ok(t.current, list(merge_sorted(parts)) == list(range(120000)), "the result is wrong")


def _test_store(t):
    rng = random.Random(5)
    for limit, count in ((2, 14), (3, 40), (1, 8), (5, 60)):
        store, past, history = Store(limit), [], []
        memory, files, now = {}, [], {}
        for number in range(count):
            kind, key, value = rng.choice(["set", "set", "set", "delete", "compact"]), rng.choice("abcdefg"), rng.randrange(100)
            past.append({"set": f"set({key!r}, {value})", "delete": f"delete({key!r})", "compact": "compact()"}[kind])
            label = f"Store({limit}), then: {', '.join(past)}"
            t.current = label
            if kind == "compact":
                store.compact()
                files = [[(name, now_value) for name, now_value in sorted({name: other for file in files for name, other in file}.items()) if now_value is not None]]
                files = [file for file in files if file]
            else:
                if kind == "set":
                    store.set(key, value)
                else:
                    store.delete(key)
                memory[key] = now[key] = value if kind == "set" else None
                if len(memory) == limit:
                    files.append(sorted(memory.items()))
                    memory = {}
            t.ok(label, [[tuple(row) for row in file] for file in store.files] == files, f"files should be {files}, got {store.files!r}")
            for name in "abcdefgh":
                t.ok(label, store.get(name) == now.get(name), f"get({name!r}) should be {now.get(name)!r}, got {store.get(name)!r}")
            if t.problem:
                return


def _test_serial(t):
    rng = random.Random(6)
    cases = [[("B", "write", "x"), ("A", "read", "x")], [("B", "read", "x"), ("A", "read", "x")], [("A", "read", "x"), ("B", "write", "x"), ("A", "write", "x")], [], [("C", "write", "x")], [("A", "read", "x"), ("A", "write", "x"), ("B", "read", "y")], [("B", "write", "x"), ("A", "write", "y"), ("C", "write", "x"), ("C", "write", "y")], [("A", "write", "x"), ("B", "read", "x"), ("B", "write", "y"), ("C", "read", "y"), ("C", "write", "z"), ("A", "read", "z")]]
    for _ in range(16):
        cases.append([(rng.choice("ABCD"), rng.choice(["read", "read", "write"]), rng.choice("uvwxyz")) for _ in range(9)])
    for schedule in cases:
        names, expected = sorted({name for name, _, _ in schedule}), None
        for order in itertools.permutations(names):
            if all(not (a[2] == b[2] and a[0] != b[0] and (a[1] == "write" or b[1] == "write") and order.index(a[0]) > order.index(b[0])) for number, a in enumerate(schedule) for b in schedule[number:]):
                expected = list(order)
                break
        label = f"serial_order({schedule})"
        if expected is None:
            got = t.call(label, serial_order, schedule)
            t.ok(label, got is None, f"no order is possible, expected None, got {got!r}")
        else:
            t.case(label, serial_order, (schedule,), expected)


def _test_insert(t):
    def check(node, low, high, top):
        keys, children = node["keys"], node["children"]
        t.ok(t.current, keys == sorted(set(keys)) and all(low < key < high for key in keys), f"these keys are not sorted or in the wrong place: {keys}")
        t.ok(t.current, len(keys) <= limit, f"a node has {len(keys)} keys, but the limit is {limit}: {keys}")
        t.ok(t.current, len(keys) >= (1 if top else limit // 2), f"a node has only {len(keys)} keys: {keys}. Cut at len(keys) // 2")
        t.ok(t.current, len(children) in (0, len(keys) + 1), f"a node with {len(keys)} keys has {len(children)} children")
        if t.problem or not children:
            return 1, len(keys)
        edges = [low, *keys, high]
        below = [check(child, edges[number], edges[number + 1], False) for number, child in enumerate(children)]
        t.ok(t.current, len({depth for depth, _ in below}) == 1, "the leaves are not equally deep")
        return below[0][0] + 1, len(keys) + sum(number for _, number in below)
    rng = random.Random(7)
    for limit, keys in ((2, [5, 3, 8, 1, 4, 7, 9, 2, 6]), (3, list(range(1, 25))), (4, list(range(30, 0, -1))), (3, [5, 5, 3, 3, 8, 5, 1, 1, 9, 8]), (4, rng.sample(range(500), 120)), (100, rng.sample(range(10**6), 5000))):
        root = None
        for number, key in enumerate(keys):
            t.current = f"limit {limit}, insert one after the other: {keys[:number + 1] if len(keys) < 200 else '5000 keys'}"
            root = insert(root, key, limit)
            t.ok(t.current, isinstance(root, dict) and set(root) == {"keys", "children"}, f"expected a node, got {root!r}")
            if t.problem:
                return
            if len(keys) < 200 or number == len(keys) - 1:
                _, size = check(root, -1, 10**9, True)
                t.ok(t.current, size == len(set(keys[:number + 1])), f"the tree should have {len(set(keys[:number + 1]))} keys, but it has {size}")
            if t.problem:
                return


def _test_plan(t):
    rng = random.Random(8)
    cases = [([100, 10, 1000], {(0, 1): 0.1, (1, 2): 0.001}), ([50], {}), ([3, 4], {}), ([3, 4, 5], {})]
    for count in (4, 5, 6, 6):
        cases.append(([rng.randrange(10, 5000) for _ in range(count)], {pair: 1 / rng.choice([2, 10, 100, 1000]) for pair in itertools.combinations(range(count), 2) if rng.random() < 0.6}))

    def rows(tables, sizes, share):
        size = 1
        for table in tables:
            size *= sizes[table]
        for pair in itertools.combinations(sorted(tables), 2):
            size *= share.get(pair, 1)
        return size
    for sizes, share in cases:
        expected = min(sum(rows(order[:length], sizes, share) for length in range(2, len(sizes) + 1)) for order in itertools.permutations(range(len(sizes))))
        label = f"cheapest_plan({sizes}, {share})"
        got = t.call(label, cheapest_plan, sizes, share)
        t.ok(label, isinstance(got, (int, float)) and abs(got - expected) <= 1e-6 * max(1, expected), f"expected {expected}, got {got!r}")
    t.current = "14 tables in a row"
    sizes, share = [10] * 14, {(number, number + 1): 0.1 for number in range(13)}
    got = cheapest_plan(sizes, share)
    t.ok(t.current, isinstance(got, (int, float)) and abs(got - 130) < 1e-6, f"expected 130 (13 results with 10 rows), got {got!r}")


if __name__ == "__main__":
    if "--speed" in sys.argv:
        show_speed()
        raise SystemExit
    _check_all("Topic 69", [
        (read_row, _test_row, (), ()),
        (pages_to_read, _test_pages, (), ()),
        (join, _test_join, (), ()),
        (encode_column, _test_column, (), ()),
        (Bloom, _test_bloom, (), ()),
        (merge_sorted, _test_merge, (), ("merge", "sorted", "sort")),
        (Store, _test_store, (), ()),
        (serial_order, _test_serial, (), ()),
        (insert, _test_insert, (), ()),
        (cheapest_plan, _test_plan, (), ()),
    ])
