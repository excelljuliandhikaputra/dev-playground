"""
Checkpoint 5 - Data, Databases & Apps (UNSOLVED)
Checkpoint 5 - Data, Database & Aplikasi (BELUM DIKERJAKAN)
============================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 34-40 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_5_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
    - Task 4 starts with [FAIL], because that function is already written, but broken.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 34-40. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_5_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.
    - Soal 4 mulai dengan [FAIL], karena fungsinya sudah ditulis, tapi rusak.

Rules / Aturan:
    - Never change the data you receive (except Task 3). No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima (kecuali Soal 3). Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_5_solved.py. / Simpan jawabanmu sebagai checkpoint_5_solved.py.
"""

import json
import re
import sqlite3


class Node:
    """One element of a linked list. / Satu elemen linked list."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def read_orders(chat):
    """
    Task 1 / Soal 1
    EN: chat is the text of a group chat in which people order food. An order is a whole number, directly
        followed by x or X, then one or more spaces, then the dish. The dish ends at a comma or at the end
        of the line. Return a dict: dish -> how many in total. Dishes in lowercase, without spaces at the
        ends. Most ordered dish first, equal numbers from A to Z.
    ID: chat adalah teks grup chat tempat orang memesan makanan. Sebuah pesanan adalah bilangan bulat,
        langsung diikuti x atau X, lalu satu spasi atau lebih, lalu nama menunya. Nama menu berakhir di
        koma atau di akhir baris. Kembalikan dict: menu -> jumlah totalnya. Nama menu dalam huruf kecil,
        tanpa spasi di ujungnya. Yang paling banyak dipesan dulu, jumlah yang sama dari A ke Z.
    Example / Contoh:
        read_orders("[10.15] Ani: 2x nasi goreng, 1x es teh\\n[10.16] Budi: 3X Es Teh\\n[10.17] Ani: ok!")
        -> {"es teh": 4, "nasi goreng": 2}
    """
    pass


def top_customers(conn):
    """
    Task 2 / Soal 2
    EN: The database has two tables: customers (id, name) and orders (id, customer_id, day, total), with
        days like "2026-12-25". Who spent the most money in each month? Return a list of tuples
        (month, name, money), for example ("2026-12", "Ani", 45000), sorted by month. If several customers
        share the first place in a month, return all of them, sorted by name.
    ID: Database-nya punya dua tabel: customers (id, name) dan orders (id, customer_id, day, total), dengan
        tanggal seperti "2026-12-25". Siapa yang paling banyak berbelanja di setiap bulan? Kembalikan list
        berisi tuple (bulan, nama, uang), misalnya ("2026-12", "Ani", 45000), diurutkan menurut bulan.
        Kalau beberapa pelanggan berbagi tempat pertama di satu bulan, kembalikan semuanya, urut nama.
    """
    pass


def merge(first, second):
    """
    Task 3 / Soal 3
    EN: first and second are the first nodes of two sorted linked lists (or None for an empty list). Join
        them into ONE sorted linked list and return its first node. Only move the arrows: don't create new
        nodes for the values, and don't use a Python list. (One extra helper node is allowed.)
    ID: first dan second adalah node pertama dari dua linked list yang sudah terurut (atau None untuk list
        kosong). Gabungkan menjadi SATU linked list terurut dan kembalikan node pertamanya. Cukup pindahkan
        panahnya: jangan membuat node baru untuk nilainya, dan jangan memakai list Python. (Satu node
        pembantu tambahan boleh.)
    Example / Contoh:
        1 -> 4 -> 6   and   2 -> 4   become   1 -> 2 -> 4 -> 4 -> 6
    """
    pass


def study_report(minutes, goal):
    """
    Task 4 / Soal 4
    EN: This function is broken. It should get a list with the study minutes of every day, and return a dict:
            "total":   all minutes together
            "average": minutes per day, rounded to 1 decimal (0 if the list is empty)
            "streak":  the longest row of days, one after the other, with AT LEAST goal minutes
            "best":    the number of the day with the most minutes. The first day is number 1. If two days
                       are equal, the earlier one. None if the list is empty
        A user writes: "My goal is 60. I studied 30, 60 and 90 minutes, and it says that my streak is 0 and
        that day 2 was my best day. And on the very first day, with an empty list, it crashed."
        Find all the mistakes and change as little as possible.
    ID: Fungsi ini rusak. Seharusnya ia menerima list berisi menit belajar setiap hari, dan mengembalikan dict:
            "total":   jumlah semua menit
            "average": menit per hari, dibulatkan 1 desimal (0 kalau list-nya kosong)
            "streak":  deretan hari berturut-turut terpanjang dengan MINIMAL goal menit
            "best":    nomor hari dengan menit terbanyak. Hari pertama bernomor 1. Kalau dua hari sama,
                       yang lebih awal. None kalau list-nya kosong
        Seorang pengguna menulis: "Targetku 60. Aku belajar 30, 60, dan 90 menit, tapi katanya streak-ku 0 dan
        hari terbaikku hari ke-2. Dan di hari paling pertama, dengan list kosong, programnya crash."
        Temukan semua kesalahannya dan ubah sesedikit mungkin.
    """
    total = 0
    streak = longest = 0
    best = 0
    for day, amount in enumerate(minutes):
        total += amount
        if amount > goal:
            streak += 1
        else:
            longest = max(longest, streak)
            streak = 0
        if amount > minutes[best]:
            best = day
    average = round(total / len(minutes), 1)
    return {"total": total, "average": average, "streak": longest, "best": best}


def best_question(rows, labels):
    """
    Task 5 / Soal 5
    EN: rows is a list of dicts with the same keys and numbers as values, labels is a list with a 0 or 1 for
        every row. Find the one question "is row[key] <= limit?" that separates the labels best. Both groups
        (yes and no) answer with their most common label; everybody with the other label is a mistake.
        Possible limits lie exactly in the middle between two neighbouring different values of that key.
        Return (key, limit, mistakes) with the fewest mistakes. If questions are equally good: the key that
        comes first in the dicts, then the smallest limit. Return None if there is no possible question.
    ID: rows adalah list berisi dict dengan key yang sama dan nilai berupa angka, labels adalah list berisi 0
        atau 1 untuk setiap baris. Cari satu pertanyaan "apakah row[key] <= limit?" yang paling baik memisahkan
        labelnya. Kedua kelompok (ya dan tidak) menjawab dengan label terbanyaknya; semua yang berlabel lain
        dihitung sebagai kesalahan. Limit yang mungkin terletak tepat di tengah antara dua nilai berbeda yang
        bertetangga dari key itu. Kembalikan (key, limit, kesalahan) dengan kesalahan paling sedikit. Kalau
        sama baiknya: key yang muncul lebih dulu di dict, lalu limit terkecil. Kembalikan None kalau tidak ada
        pertanyaan yang mungkin.
    Example / Contoh:
        rows = [{"hours": 1, "age": 20}, {"hours": 2, "age": 19}, {"hours": 5, "age": 20}, {"hours": 7, "age": 21}]
        best_question(rows, [0, 0, 1, 1])   -> ("hours", 3.5, 0)
    """
    pass


def change_stock(conn, method, path, body):
    """
    Task 6 / Soal 6
    EN: One small part of the API of a book shop. The table books has the columns id, title and stock. The
        request PATCH /books/3 with the body '{"stock": 12}' changes the stock of book 3. Return a tuple
        (status, dict). Check in this order:
            the path isn't /books/ and a whole number    404, {"error": "Not found."}
            another method than PATCH                    405, {"error": "Method not allowed."}
            there is no book with this id                404, {"error": "Not found."}
            the body isn't a JSON object with a stock that is a whole number from 0 up
                                                         400, {"error": "stock must be a whole number."}
            everything is right                          200, {"id": 3, "title": "Bumi", "stock": 12}
        The new stock must still be there after a restart. Ignore other keys in the body.
    ID: Satu bagian kecil dari API sebuah toko buku. Tabel books punya kolom id, title, dan stock. Request
        PATCH /books/3 dengan body '{"stock": 12}' mengubah stok buku 3. Kembalikan tuple (status, dict).
        Periksa dengan urutan seperti daftar di atas: path bukan /books/ dan bilangan bulat (404), method
        selain PATCH (405), tidak ada buku dengan id ini (404), body bukan object JSON dengan stock berupa
        bilangan bulat mulai dari 0 (400), semuanya benar (200). Stok barunya harus tetap ada setelah
        aplikasi dijalankan ulang. Abaikan key lain di body.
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


def _database_case(t, label, func, args, expected):
    """Like t.case, for arguments that can't be copied (a connection)."""
    if t.problem is None:
        t.current = label
        problem = _difference(expected, func(*args))
        if problem:
            t.fail(label, problem)


def _test_customers(t):
    many = [(1, 1, "2026-11-30", 20000), (2, 2, "2026-11-02", 15000), (3, 2, "2026-11-20", 10000), (4, 1, "2026-12-01", 5000),
            (5, 3, "2026-12-24", 30000), (6, 1, "2026-12-25", 25000), (7, 2, "2026-12-31", 29000), (8, 2, "2027-01-01", 1000)]
    twins = [(1, 1, "2026-05-01", 7000), (2, 4, "2026-05-02", 9000), (3, 2, "2026-05-03", 8000)]
    for label, orders, expected in (
            ("three months", many, [("2026-11", "Budi", 25000), ("2026-12", "Ani", 30000), ("2026-12", "Citra", 30000), ("2027-01", "Budi", 1000)]),
            ("two customers are called Ani", twins, [("2026-05", "Ani", 9000)]),
            ("the same month in two years", [(1, 1, "2025-12-01", 1), (2, 2, "2026-12-01", 2)], [("2025-12", "Ani", 1), ("2026-12", "Budi", 2)]),
            ("no orders", [], [])):
        conn = sqlite3.connect(":memory:")
        conn.executescript("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, day TEXT, total INTEGER);")
        conn.executemany("INSERT INTO customers VALUES (?, ?)", [(1, "Ani"), (2, "Budi"), (3, "Citra"), (4, "Ani")])
        conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders)
        _database_case(t, f"top_customers(conn), {label}", top_customers, (conn,), expected)
        conn.close()


def _test_merge(t):
    for one, two in (([1, 4, 6], [2, 4]), ([], [3, 5]), ([3, 5], []), ([], []), ([7], [1, 2, 3]), ([1, 1], [1]), ([1, 2], [8, 9, 10])):
        nodes, heads = [], []
        for values in (one, two):
            line = [Node(value) for value in values]
            for left, right in zip(line, line[1:]):
                left.next = right
            nodes += line
            heads.append(line[0] if line else None)
        label = f"merge({' -> '.join(map(str, one)) or None}, {' -> '.join(map(str, two)) or None})"
        node, got = t.call(label, merge, *heads), []
        while isinstance(node, Node) and len(got) <= len(nodes):
            got.append(node)
            node = node.next
        t.ok(label, len(got) <= len(nodes), "your list is too long, or its arrows go round in a circle")
        want = " -> ".join(map(str, sorted(one + two))) or None
        have = " -> ".join(str(item.value) for item in got) or None
        t.ok(label, have == want, f"expected {want}, got {have}")
        t.ok(label, {id(item) for item in got} == {id(item) for item in nodes}, "move the old nodes, don't create new ones")


def _test_stock(t):
    missing, wrong = (404, {"error": "Not found."}), (400, {"error": "stock must be a whole number."})
    refused = (405, {"error": "Method not allowed."})
    for method, path, body, expected in (
            ("PATCH", "/books/3", '{"stock": 12}', (200, {"id": 3, "title": "Bumi", "stock": 12})),
            ("PATCH", "/books/12", '{"stock": 0, "title": "x"}', (200, {"id": 12, "title": "Hujan", "stock": 0})),
            ("PATCH", "/books/4", '{"stock": 1}', missing), ("PATCH", "/books/", '{"stock": 1}', missing), ("PATCH", "/books/3/x", '{"stock": 1}', missing),
            ("PATCH", "/books/3 OR 1=1", '{"stock": 1}', missing), ("GET", "/authors/3", "", missing), ("PATCH", "/authors/3", '{"stock": 1}', missing),
            ("DELETE", "/books/3", "", refused), ("GET", "/books/99", "", refused), ("PATCH", "/books/99", "?", missing),
            *(("PATCH", "/books/3", body, wrong) for body in ("", "stock=5", "[12]", "12", "{}", '{"stock": "12"}', '{"stock": -1}', '{"stock": 1.5}', '{"stock": true}', '{"stock": null}'))):
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, stock INTEGER)")
        conn.executemany("INSERT INTO books VALUES (?, ?, ?)", [(3, "Bumi", 5), (12, "Hujan", 6)])
        conn.commit()
        label = f"change_stock(conn, {method!r}, {path!r}, {body!r})"
        _database_case(t, label, change_stock, (conn, method, path, body), expected)
        t.ok(label, not conn.in_transaction, "the change isn't saved yet: it would be gone after a restart")
        stocks = dict(conn.execute("SELECT id, stock FROM books"))
        want = {3: 5, 12: 6} | ({expected[1]["id"]: expected[1]["stock"]} if expected[0] == 200 else {})
        t.ok(label, stocks == want, f"afterwards the stocks (id: stock) should be {want}, but they are {stocks}")
        conn.close()


if __name__ == "__main__":
    _rows = [{"hours": 1, "age": 20}, {"hours": 2, "age": 19}, {"hours": 5, "age": 20}, {"hours": 7, "age": 21}]
    _check_all("Checkpoint 5", [
        (read_orders, _cases(read_orders, "read_orders", [
            (("[10.15] Ani: 2x nasi goreng, 1x es teh\n[10.16] Budi: 3X Es Teh\n[10.17] Ani: ok!",), {"es teh": 4, "nasi goreng": 2}),
            (("12x  soto ,1x teh\nplease 1x Soto",), {"soto": 13, "teh": 1}),
            (("1x mie 2\n1x bakso, 1x ayam",), {"ayam": 1, "bakso": 1, "mie 2": 1}), (("1x bakso, 1x ayam\n2x soto, 1x soto",), {"soto": 3, "ayam": 1, "bakso": 1}),
            (("Budi: at 10.30? max is a friend, 5 x teh, 3xteh",), {}), (("",), {})]), (), ()),
        (top_customers, _test_customers, (), ()),
        (merge, _test_merge, (), ("list", "sorted", "append")),
        (study_report, _cases(study_report, "study_report", [
            (([30, 60, 90], 60), {"total": 180, "average": 60.0, "streak": 2, "best": 3}),
            (([], 60), {"total": 0, "average": 0, "streak": 0, "best": None}),
            (([90, 70, 10, 90], 60), {"total": 260, "average": 65.0, "streak": 2, "best": 1}),
            (([10, 80, 80, 80, 20, 60], 60), {"total": 330, "average": 55.0, "streak": 3, "best": 2}),
            (([0, 0, 10], 30), {"total": 10, "average": 3.3, "streak": 0, "best": 3}),
            (([45], 45), {"total": 45, "average": 45.0, "streak": 1, "best": 1})]), (), ()),
        (best_question, _cases(best_question, "best_question", [
            ((_rows, [0, 0, 1, 1]), ("hours", 3.5, 0)), ((_rows, [1, 0, 1, 1]), ("age", 19.5, 0)), ((_rows, [1, 1, 0, 0]), ("hours", 3.5, 0)),
            ((_rows, [1, 1, 1, 1]), ("hours", 1.5, 0)), ((_rows, [0, 1, 0, 1]), ("hours", 1.5, 1)),
            (([{"a": 1, "b": 5}, {"a": 1, "b": 5}], [0, 1]), None), (([{"a": 1, "b": 5}, {"a": 1, "b": 6}], [0, 1]), ("b", 5.5, 0)),
            (([{"x": value} for value in (3, 1, 2, 5, 4, 6)], [0, 0, 0, 1, 1, 0]), ("x", 3.5, 1)), (([{"x": value} for value in (100, 9, 50, 33)], [1, 0, 1, 0]), ("x", 41.5, 0)), (([], []), None)]), (), ()),
        (change_stock, _test_stock, (), ()),
    ])
