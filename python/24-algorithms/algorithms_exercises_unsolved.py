"""
Topic 24 - Algorithms & Data Structures Exercises (UNSOLVED)
Topik 24 - Latihan Algoritma & Struktur Data (BELUM DIKERJAKAN)
===============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python algorithms_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python algorithms_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use Topic 01-24 material. / Hanya pakai materi Topik 01-24.
    - Build the algorithm yourself: sorted(), min(), max(), .sort(), .index() and .count()
      are forbidden.
      Buat algoritmanya sendiri: sorted(), min(), max(), .sort(), .index(), dan .count()
      dilarang.
    - Never change a list you receive. / Jangan ubah list yang kamu terima.
    - Don't rename anything and don't edit the checker.
      Jangan ganti nama apa pun dan jangan ubah checker.

An endless loop? / Loop tidak berhenti?
    EN: Press Ctrl + C in the terminal and look at your while loop.
    ID: Tekan Ctrl + C di terminal, lalu periksa loop while-mu.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as algorithms_exercises_solved.py.
Simpan jawabanmu sebagai algorithms_exercises_solved.py.
"""

from collections import deque


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def first_position(items, target):
    """
    Exercise 1 / Soal 1: Linear search.
    EN: Return the position (index) of the FIRST item equal to target, or -1 if there is none.
    ID: Kembalikan posisi (index) item PERTAMA yang sama dengan target, atau -1 kalau tidak ada.
    Examples / Contoh:
        first_position(["b", "a", "c", "a"], "a")   -> 1
        first_position([], 5)                       -> -1
    """
    pass


def binary_search(items, target):
    """
    Exercise 2 / Soal 2: Binary search.
    EN: items is sorted from small to large, without duplicates. Return the position of target or
        -1. The checker counts how often you look into the list: for 1000 items about 10-20 times
        is fine, 1000 times is not.
    ID: items terurut dari kecil ke besar, tanpa duplikat. Kembalikan posisi target atau -1.
        Checker menghitung berapa kali kamu melihat isi list: untuk 1000 item, sekitar 10-20 kali
        boleh, 1000 kali tidak.
    Example / Contoh:
        binary_search([10, 20, 30, 40, 50], 40)   -> 3
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def pair_with_sum(numbers, total):
    """
    Exercise 3 / Soal 3: Remember what you have seen.
    EN: Find two numbers at different positions that together make `total`. Return their positions
        as a tuple (first, second), where second is as small as possible. No pair -> None. Use ONE
        loop and a dict (number -> position); a loop inside a loop is forbidden. If a number occurs
        twice, remember its first position.
    ID: Cari dua angka di posisi berbeda yang jumlahnya `total`. Kembalikan posisinya sebagai tuple
        (pertama, kedua), dengan posisi kedua sekecil mungkin. Tidak ada -> None. Pakai SATU loop
        dan sebuah dict (angka -> posisi); loop di dalam loop dilarang. Kalau sebuah angka muncul
        dua kali, ingat posisi pertamanya.
    Examples / Contoh:
        pair_with_sum([4, 9, 1, 6], 10)   -> (1, 2)     (9 + 1)
        pair_with_sum([5, 1], 10)         -> None       (you can't use the 5 twice)
    """
    pass


def is_balanced(text):
    """
    Exercise 4 / Soal 4: Check brackets with a stack.
    EN: Return True if every ( [ { is closed by the right bracket in the right order. Ignore all
        other characters. This is what VS Code does when it marks a wrong bracket red.
    ID: Kembalikan True kalau setiap ( [ { ditutup oleh kurung yang benar dengan urutan yang benar.
        Abaikan karakter lain. Inilah yang dilakukan VS Code saat menandai kurung yang salah.
    Examples / Contoh:
        is_balanced("print(items[0])")   -> True
        is_balanced("(]")                -> False
        is_balanced("([)]")              -> False
        is_balanced("((")                -> False
    """
    pass


def finish_order(tasks, turn):
    """
    Exercise 5 / Soal 5: Taking turns with a queue.
    EN: One printer, several people. tasks is a list of (name, pages). The first one in the queue may
        print at most `turn` pages. Pages left? Then they go to the BACK of the queue. Return a list
        of the names in the order in which they finish. (Your operating system shares the processor
        between programs in the same way.)
    ID: Satu printer, beberapa orang. tasks adalah list berisi (nama, halaman). Yang paling depan
        boleh mencetak maksimal `turn` halaman. Masih ada sisa? Ia pindah ke BELAKANG antrean.
        Kembalikan list nama sesuai urutan selesainya. (Sistem operasimu membagi prosesor untuk
        program-program dengan cara yang sama.)
    Example / Contoh:
        finish_order([("Ani", 5), ("Budi", 2), ("Citra", 3)], 2)   -> ['Budi', 'Citra', 'Ani']
    """
    pass


def selection_sort(items):
    """
    Exercise 6 / Soal 6: Sort it yourself.
    EN: Return a NEW list with the items from small to large, with the method of section 7. Start
        with a copy: items[:]. It must also work for text and for [].
    ID: Kembalikan list BARU berisi item dari kecil ke besar, dengan cara di bagian 7. Mulai dengan
        salinan: items[:]. Harus bisa juga untuk teks dan untuk [].
    Example / Contoh:
        selection_sort([3, 1, 2, 1])   -> [1, 1, 2, 3]
    """
    pass


def folder_size(folder):
    """
    Exercise 7 / Soal 7: Folders inside folders (recursion).
    EN: folder is a dict: name -> size (a number) for a file, or name -> another dict for a folder.
        Return the total size of all files, at every depth. An empty folder has size 0.
    ID: folder adalah dict: nama -> ukuran (angka) untuk file, atau nama -> dict lain untuk folder.
        Kembalikan total ukuran semua file, di semua kedalaman. Folder kosong berukuran 0.
    Example / Contoh:
        folder_size({"a.txt": 5, "photos": {"1.jpg": 20, "old": {"2.jpg": 30}}, "empty": {}})   -> 55
    """
    pass


def merge(left, right):
    """
    Exercise 8 / Soal 8: Merge two sorted lists.
    EN: left and right are already sorted. Return ONE sorted list with all items. Keep one position
        for each list; compare the two front items and take the smaller one. When one list is
        finished, add the rest of the other.
    ID: left dan right sudah terurut. Kembalikan SATU list terurut berisi semua item. Simpan satu
        posisi untuk setiap list; bandingkan dua item terdepan dan ambil yang lebih kecil. Kalau
        satu list habis, tambahkan sisa list yang lain.
    Example / Contoh:
        merge([1, 5], [2, 3, 9])   -> [1, 2, 3, 5, 9]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def merge_sort(items):
    """
    Exercise 9 / Soal 9 (Challenge): Divide and conquer.
    EN: Return a new sorted list. Base case: a list with 0 or 1 items is already sorted (return a
        copy). Otherwise: cut it in the middle, call merge_sort() on both halves, and combine them
        with your merge().
    ID: Kembalikan list baru yang terurut. Base case: list berisi 0 atau 1 item sudah terurut
        (kembalikan salinannya). Selain itu: potong di tengah, panggil merge_sort() untuk kedua
        bagian, lalu gabungkan dengan merge() buatanmu.
    Example / Contoh:
        merge_sort([5, 1, 3, 2])   -> [1, 2, 3, 5]
    """
    pass


def shortest_path(maze):
    """
    Exercise 10 / Soal 10 (Challenge): Out of the maze.
    EN: maze is a list of equally long texts: S = start, G = goal, # = wall, . = free. You can walk
        up, down, left and right. Return the smallest number of steps from S to G, or -1 if it is
        impossible. Use the BFS of section 10.
    ID: maze adalah list teks yang sama panjang: S = mulai, G = tujuan, # = tembok, . = kosong. Kamu
        bisa berjalan ke atas, bawah, kiri, dan kanan. Kembalikan jumlah langkah terkecil dari S ke
        G, atau -1 kalau tidak mungkin. Pakai BFS dari bagian 10.
    Example / Contoh:
        shortest_path(["S.#",
                       "..#",
                       "#.G"])   -> 4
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


class _CountingList(list):
    """A list that counts how often you look at an item."""
    looks = 0

    def __getitem__(self, key):
        self.looks += len(range(*key.indices(len(self)))) if isinstance(key, slice) else 1
        return super().__getitem__(key)

    def __iter__(self):
        for item in super().__iter__():
            self.looks += 1
            yield item

    def __contains__(self, item):
        self.looks += len(self)
        return super().__contains__(item)


def _nested_loop(func):
    loops = (ast.For, ast.While, ast.comprehension)
    for node in ast.walk(_tree(func) or ast.Module([], [])):
        if isinstance(node, (ast.For, ast.While)):
            if any(isinstance(inner, loops) for inner in ast.walk(node) if inner is not node):
                return True
    return False


def _test_binary(t):
    for items, target, expected in (([10, 20, 30, 40, 50], 40, 3), ([10, 20, 30, 40, 50], 10, 0), ([10, 20, 30, 40, 50], 50, 4),
                                    ([10, 20, 30, 40, 50], 35, -1), ([10, 20], 5, -1), ([10, 20], 99, -1), ([], 1, -1), ([7], 7, 0)):
        t.case(f"binary_search({items}, {target})", binary_search, (items, target), expected)
    for target, expected in ((1998, 999), (0, 0), (731, -1)):
        items = _CountingList(range(0, 2000, 2))
        label = f"binary_search(1000 even numbers, {target})"
        t.current = label
        result = binary_search(items, target)
        t.ok(label, result == expected, f"expected {expected}, got {result!r}")
        t.ok(label, items.looks <= 40, f"you looked {items.looks} times into the list, that is not a binary search")


def _test_pair(t):
    for args, expected in ((([4, 9, 1, 6], 10), (1, 2)), (([5, 1], 10), None), (([5, 1, 5], 10), (0, 2)), (([], 3), None),
                           (([2, 2, 8], 10), (0, 2)), (([-3, 7, 10, 3], 0), (0, 3)), (([1, 2, 3, 4], 5), (1, 2))):
        t.case(f"pair_with_sum{args}", pair_with_sum, args, expected)
    t.ok("your code", not _nested_loop(pair_with_sum), "use one loop and a dict, not a loop inside a loop")


def _test_sort(func):
    def test(t):
        for items in ([3, 1, 2, 1], [], [1], [2, 1], [5, 4, 3, 2, 1, 0], ["pear", "apple", "fig"], [-1, 2.5, 0], [(i * 37) % 101 for i in range(100)]):
            t.case(f"{func.__name__}({textwrap.shorten(repr(items), 60)})", func, (items,), sorted(items))
            t.ok(f"{func.__name__}({textwrap.shorten(repr(items), 60)})", func(items) is not items, "return a NEW list, not the list you received")
    return test


if __name__ == "__main__":
    _no = ("sorted", "min", "max", ".sort", ".index", ".count")
    _files = {"a.txt": 5, "photos": {"1.jpg": 20, "old": {"2.jpg": 30}}, "empty": {}}
    _check_all("Topic 24 - Algorithms Exercises", [
        (first_position, _cases(first_position, "first_position", [
            ((["b", "a", "c", "a"], "a"), 1), (([], 5), -1), (([7, 8, 9], 9), 2), (([7, 8], 7), 0), (([7, 8], 1), -1)]), (), _no),
        (binary_search, _test_binary, ("while",), _no),
        (pair_with_sum, _test_pair, (), _no),
        (is_balanced, _cases(is_balanced, "is_balanced", [
            (("print(items[0])",), True), (("(]",), False), (("([)]",), False), (("((",), False), (("",), True), ((")(",), False),
            (("{[()()]}",), True), (("no brackets",), True), (("())",), False)]), ("pop",), (".count", ".replace")),
        (finish_order, _cases(finish_order, "finish_order", [
            (([("Ani", 5), ("Budi", 2), ("Citra", 3)], 2), ["Budi", "Citra", "Ani"]), (([("Ani", 5), ("Budi", 2)], 10), ["Ani", "Budi"]),
            (([], 3), []), (([("A", 4), ("B", 4), ("C", 1)], 1), ['C', 'A', 'B']),
            (([("A", 9), ("B", 6), ("C", 7)], 3), ['B', 'A', 'C'])]), ("popleft",), ()),
        (selection_sort, _test_sort(selection_sort), (), _no),
        (folder_size, _cases(folder_size, "folder_size", [
            ((_files,), 55), (({},), 0), (({"a": 1, "b": 2},), 3), (({"a": {"b": {"c": {"d": 7}}}, "e": 1},), 8)]), ("folder_size",), ()),
        (merge, _cases(merge, "merge", [
            (([1, 5], [2, 3, 9]), [1, 2, 3, 5, 9]), (([], [1, 2]), [1, 2]), (([1, 2], []), [1, 2]), (([], []), []),
            (([1, 1, 4], [1, 4]), [1, 1, 1, 4, 4]), (([7, 8], [1, 2]), [1, 2, 7, 8])]), (), _no),
        (merge_sort, _test_sort(merge_sort), ("merge_sort", "merge"), _no),
        (shortest_path, _cases(shortest_path, "shortest_path", [
            ((["S.#", "..#", "#.G"],), 4), ((["SG"],), 1), ((["S#G"],), -1), ((["G...", "###.", "S..."],), 8),
            ((["....", ".S..", "....", "...G"],), 4), ((["S..#...", ".#.#.#.", ".#...#G"],), 12)]),
         ("popleft",), ()),
    ])
