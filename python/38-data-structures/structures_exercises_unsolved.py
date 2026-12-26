"""
Topic 38 - Data Structures Exercises (UNSOLVED)
Topik 38 - Latihan Struktur Data (BELUM DIKERJAKAN)
===================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python structures_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python structures_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use Topic 01-38 material. / Hanya pakai materi Topik 01-38.
    - Draw it first: nodes as boxes, `next`, `left` and `right` as arrows.
      Gambar dulu: node sebagai kotak, `next`, `left`, dan `right` sebagai panah.
    - Always think of the empty case: head or tree is None.
      Selalu pikirkan kasus kosong: head atau tree adalah None.
    - Don't rename anything and don't edit the checker.
      Jangan ganti nama apa pun dan jangan ubah checker.

An endless loop? / Loop tidak berhenti?
    EN: Press Ctrl + C. Usually `node = node.next` is missing.
    ID: Tekan Ctrl + C. Biasanya `node = node.next` terlupa.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as structures_exercises_solved.py.
Simpan jawabanmu sebagai structures_exercises_solved.py.
"""

import heapq


# ---------------------------------------------------------------------------
# GIVEN CODE - use it, don't change it / KODE YANG DIBERIKAN - pakai, jangan diubah
# ---------------------------------------------------------------------------
class Node:
    """One value of a linked list. The arrow `next` points to the next Node, or is None."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class TreeNode:
    """One value of a binary search tree: smaller values to the left, bigger ones to the right."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def bucket_number(key, size):
    """The bucket where this key belongs, from 0 to size - 1."""
    number = 0
    for character in key:
        number = number * 31 + ord(character)
    return number % size


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def to_list(head):
    """
    Exercise 1 / Soal 1: Follow the arrows.
    EN: Return all values of the linked list as a normal Python list.
    ID: Kembalikan semua nilai linked list sebagai list Python biasa.
    Examples / Contoh:
        to_list(Node(3, Node(1)))   -> [3, 1]
        to_list(None)               -> []
    """
    pass


def add_front(head, value):
    """
    Exercise 2 / Soal 2: A new first node.
    EN: Put value in front of the list and return the new head. Don't walk through the list.
    ID: Taruh value di depan list dan kembalikan head yang baru. Jangan menyusuri list-nya.
    Examples / Contoh:
        5 -> 7, add_front(head, 2)      -> 2 -> 5 -> 7
        add_front(None, 2)              -> 2
    """
    pass


def get(table, key):
    """
    Exercise 3 / Soal 3: Look into one bucket.
    EN: table is a list of buckets, a bucket is a list of [key, value] pairs. Return the value of key,
        or None if it is not there. Only look into the bucket where the key belongs.
    ID: table adalah list berisi bucket, bucket adalah list berisi pasangan [key, value]. Kembalikan
        nilai dari key, atau None kalau tidak ada. Lihat hanya bucket tempat key itu seharusnya.
    Example / Contoh:
        table = [[], [["Ani", 90]], [], []]      # bucket_number("Ani", 4) is 1
        get(table, "Ani")   -> 90
        get(table, "Budi")  -> None
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def put(table, key, value):
    """
    Exercise 4 / Soal 4: Fill the hash table.
    EN: Change the table: if the key is already in its bucket, give it the new value. Otherwise append
        a new [key, value] pair to the bucket. (Nothing to return.)
    ID: Ubah table-nya: kalau key sudah ada di bucket-nya, beri nilai baru. Kalau belum, tambahkan
        pasangan [key, value] baru ke bucket itu. (Tidak perlu return.)
    Example / Contoh:
        table = [[], [], [], []]
        put(table, "Ani", 90)    -> table is [[], [["Ani", 90]], [], []]
        put(table, "Ani", 95)    -> table is [[], [["Ani", 95]], [], []]
    """
    pass


def remove_value(head, value):
    """
    Exercise 5 / Soal 5: Take one node out.
    EN: Remove the FIRST node with this value and return the head. If the value is not there, nothing
        changes. Move arrows: don't build new nodes.
    ID: Hapus node PERTAMA yang berisi nilai ini lalu kembalikan head. Kalau nilainya tidak ada, tidak
        ada yang berubah. Pindahkan panah: jangan membuat node baru.
    Examples / Contoh:
        4 -> 9 -> 4, remove_value(head, 9)   -> 4 -> 4
        4 -> 9 -> 4, remove_value(head, 4)   -> 9 -> 4
    """
    pass


def insert(tree, value):
    r"""
    Exercise 6 / Soal 6: Grow a binary search tree.
    EN: Put value at its place in the binary search tree and return the tree. An empty tree (None)
        becomes a new TreeNode. A value that is already there is not added again.
    ID: Taruh value di tempatnya di binary search tree lalu kembalikan tree-nya. Tree kosong (None)
        menjadi TreeNode baru. Nilai yang sudah ada tidak ditambahkan lagi.
    Example / Contoh:
        50                    50
          \     insert 60       \
           70       ->           70
                                /
                              60
    """
    pass


def in_order(tree):
    """
    Exercise 7 / Soal 7: Sorted for free.
    EN: Return all values of the binary search tree from small to big, without sorting: first the left
        tree, then the node, then the right tree.
    ID: Kembalikan semua nilai binary search tree dari kecil ke besar, tanpa mengurutkan: pertama tree
        kiri, lalu node-nya, lalu tree kanan.
    Example / Contoh:
        TreeNode(50, TreeNode(30), TreeNode(70))   -> [30, 50, 70]
        None                                       -> []
    """
    pass


def reachable(graph, start):
    """
    Exercise 8 / Soal 8: Everybody you can reach.
    EN: graph is a dict: name -> list of neighbours. Return a set with everyone you can reach from
        start, also over several steps, and start itself. There can be circles!
    ID: graph adalah dict: nama -> list tetangga. Kembalikan set berisi semua yang bisa dicapai dari
        start, juga lewat beberapa langkah, dan start sendiri. Bisa ada lingkaran!
    Example / Contoh:
        graph = {"Ani": ["Budi"], "Budi": ["Ani", "Citra"], "Citra": [], "Dimas": ["Ani"]}
        reachable(graph, "Ani")   -> {"Ani", "Budi", "Citra"}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def reverse(head):
    """
    Exercise 9 / Soal 9 (Challenge): Turn every arrow around.
    EN: Reverse the linked list and return the new head. Use the same nodes, build no new ones, and go
        through the list only once. A classic in job interviews.
    ID: Balik urutan linked list lalu kembalikan head yang baru. Pakai node yang sama, jangan membuat
        yang baru, dan susuri list-nya sekali saja. Soal klasik di wawancara kerja.
    Example / Contoh:
        1 -> 2 -> 3   becomes / menjadi   3 -> 2 -> 1
    """
    pass


def cheapest_route(roads, start, goal):
    """
    Exercise 10 / Soal 10 (Challenge): Dijkstra.
    EN: roads is a dict: place -> {neighbour: minutes}. Return the smallest total number of minutes from
        start to goal, or -1 if there is no way. Use heappush and heappop.
    ID: roads adalah dict: tempat -> {tetangga: menit}. Kembalikan total menit terkecil dari start ke
        goal, atau -1 kalau tidak ada jalan. Pakai heappush dan heappop.
    Example / Contoh:
        roads = {"Campus": {"Station": 20, "Market": 5}, "Market": {"Station": 8}, "Station": {}}
        cheapest_route(roads, "Campus", "Station")   -> 13      # over the market / lewat pasar
        cheapest_route(roads, "Station", "Campus")   -> -1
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


def _chain(values):
    """[1, 2] -> Node(1, Node(2)), and all nodes in a list."""
    nodes = [Node(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    return (nodes[0] if nodes else None), nodes


def _arrows(values):
    return " -> ".join(map(str, values)) or "None"


def _nodes(t, label, head):
    """All nodes behind head. Reports a circle or something that is not a Node."""
    found = []
    while head is not None:
        if not isinstance(head, Node):
            t.fail(label, f"expected a Node or None, got {head!r}")
            return found
        if any(head is node for node in found):
            t.fail(label, f"your list is a circle: {_arrows([node.value for node in found])} -> {head.value} again")
            return found
        found.append(head)
        head = head.next
    return found


def _chain_test(func, inputs):
    """inputs: list of (values, extra arguments, expected values, same nodes only)."""
    def test(t):
        for values, extra, expected, reuse in inputs:
            label = f"{func.__name__}({', '.join([_arrows(values), *map(repr, extra)])})"
            t.current = label
            head, nodes = _chain(values)
            result = func(head, *extra)
            if result is None and expected:
                t.fail(label, "your function returned None (did you forget `return`?)")
            found = _nodes(t, label, result)
            got = [node.value for node in found]
            t.ok(label, got == expected, f"expected {_arrows(expected)}, got {_arrows(got)}")
            if reuse:
                t.ok(label, all(any(node is old for old in nodes) for node in found), "you built new nodes. Only move the arrows of the old ones.")
    return test


def _test_to_list(t):
    for values in ([3, 1], [], ["Ani"], [None, 0, ""], list(range(30))):
        label = f"to_list({textwrap.shorten(_arrows(values), 50)})"
        t.case(label, lambda head: to_list(head), (_chain(values)[0],), values)
    head, nodes = _chain([1, 2, 3])
    to_list(head)
    t.ok("to_list(1 -> 2 -> 3)", [node.next for node in nodes] == [nodes[1], nodes[2], None], "your function changed the arrows of the list")


def _test_get(t):
    table = [[] for _ in range(4)]
    for number, name in enumerate(("Ani", "Budi", "Citra", "Dimas", "Eka", "Fajar", "Gita")):
        table[bucket_number(name, 4)].append([name, number])
    for number, name in enumerate(("Ani", "Budi", "Citra", "Dimas", "Eka", "Fajar", "Gita")):
        t.case(f"get(table, {name!r}), 7 names in 4 buckets", get, (table, name), number)
    t.ok("get(table, 'Hana')", get(table, "Hana") is None, f"expected None, got {get(table, 'Hana')!r}")
    wrong = [[["Ani", "wrong bucket"]] for _ in range(5)]
    wrong[bucket_number("Ani", 5)] = [["Budi", 1], ["Ani", "right"]]
    t.case("get(table, 'Ani'), with 'Ani' also in the wrong buckets", get, (wrong, "Ani"), "right")


def _test_put(t):
    for size in (4, 1, 7):
        table = [[] for _ in range(size)]
        expected = [[] for _ in range(size)]
        for key, value in (("Ani", 90), ("Budi", 70), ("Citra", 80), ("Ani", 95), ("Dimas", 60), ("Dimas", 0), ("Eka", 75)):
            label = f"put(table, {key!r}, {value}), {size} buckets"
            t.current = label
            put(table, key, value)
            bucket = expected[bucket_number(key, size)]
            old = [pair for pair in bucket if pair[0] == key]
            if old:
                old[0][1] = value
            else:
                bucket.append([key, value])
            t.ok(label, table == expected, f"expected the table {expected}, got {table}")


def _shape(tree):
    """TreeNode(2, TreeNode(1)) -> "2(1, -)" """
    if tree is None:
        return "-"
    if not isinstance(tree, TreeNode):
        return f"{tree!r} (not a TreeNode)"
    if tree.left is None and tree.right is None:
        return str(tree.value)
    return f"{tree.value}({_shape(tree.left)}, {_shape(tree.right)})"


def _grow(values):
    """The right tree for these values, built without your functions."""
    root = None
    for value in values:
        parent, node = None, root
        while node is not None and node.value != value:
            parent, node = node, (node.left if value < node.value else node.right)
        if root is None:
            root = TreeNode(value)
        elif node is None:
            setattr(parent, "left" if value < parent.value else "right", TreeNode(value))
    return root


def _test_insert(t):
    for values in ([50], [50, 70, 60], [50, 30, 70, 20, 40, 60, 80], [1, 2, 3, 4], [5, 5, 3, 5, 3], ["fig", "apple", "pear"], [0, -5, 2.5]):
        tree = None
        for position, value in enumerate(values):
            label = f"insert({_shape(tree)}, {value!r})"
            t.current = label
            result = insert(tree, value)
            t.ok(label, result is not None, "your function returned None (did you forget `return`?)")
            if t.problem is not None:
                return
            t.ok(label, tree is None or result is tree, "return the tree you received, not one of its branches")
            t.ok(label, _shape(result) == _shape(_grow(values[:position + 1])), f"expected {_shape(_grow(values[:position + 1]))}, got {_shape(result)}")
            tree = _grow(values[:position + 1])


def _test_in_order(t):
    for values in ([], [50, 30, 70], [5, 1, 4, 2, 3], [1, 2, 3], [3, 2, 1], ["fig", "apple", "pear"], [(number * 37) % 101 for number in range(60)]):
        tree = _grow(values)
        t.case(f"in_order({textwrap.shorten(_shape(tree), 60)})", lambda tree: in_order(tree), (tree,), sorted(values))


if __name__ == "__main__":
    _no = ("sorted", ".sort")
    _friends = {"Ani": ["Budi"], "Budi": ["Ani", "Citra"], "Citra": [], "Dimas": ["Ani", "Eka"], "Eka": ["Dimas"]}
    _ring = {number: [(number + 1) % 300] for number in range(300)}
    _map = {"Campus": {"Station": 20, "Market": 5}, "Market": {"Station": 8, "Campus": 5}, "Station": {"Airport": 30}, "Airport": {}, "Island": {"Campus": 1}}
    _trap = {"A": {"B": 1, "C": 10, "D": 2}, "B": {"C": 7, "A": 1}, "D": {"E": 2}, "E": {"C": 2, "A": 1}, "C": {"A": 1}}
    _check_all("Topic 38 - Data Structures Exercises", [
        (to_list, _test_to_list, (), ()),
        (add_front, _chain_test(add_front, [([5, 7], (2,), [2, 5, 7], False), ([], (2,), [2], False), ([1], (1,), [1, 1], False)]), (), ("while", "for")),
        (get, _test_get, ("bucket_number",), ()),
        (put, _test_put, ("bucket_number",), ()),
        (remove_value, _chain_test(remove_value, [
            ([4, 9, 4], (9,), [4, 4], True), ([4, 9, 4], (4,), [9, 4], True), ([], (1,), [], True), ([1], (1,), [], True), ([1], (2,), [1], True),
            ([1, 2, 3], (3,), [1, 2], True), ([1, 2, 3], (7,), [1, 2, 3], True), ([1, 2, 2, 3], (2,), [1, 2, 3], True)]), (), ()),
        (insert, _test_insert, (), ()),
        (in_order, _test_in_order, (), _no),
        (reachable, _cases(reachable, "reachable", [
            ((_friends, "Ani"), {"Ani", "Budi", "Citra"}), ((_friends, "Citra"), {"Citra"}), ((_friends, "Dimas"), set(_friends)),
            (({"A": ["A"]}, "A"), {"A"}), ((_ring, 7), set(range(300)))]), (), ()),
        (reverse, _chain_test(reverse, [([1, 2, 3], (), [3, 2, 1], True), ([], (), [], True), ([1], (), [1], True), ([1, 2], (), [2, 1], True),
                                        (list(range(12)), (), list(range(11, -1, -1)), True)]), (), ("append", "insert")),
        (cheapest_route, _cases(cheapest_route, "cheapest_route", [
            ((_map, "Campus", "Station"), 13), ((_map, "Station", "Campus"), -1), ((_map, "Campus", "Airport"), 43), ((_map, "Campus", "Campus"), 0),
            ((_map, "Campus", "Island"), -1), ((_trap, "A", "C"), 6), ((_trap, "C", "E"), 5)]), ("heappush", "heappop"), ()),
    ])
