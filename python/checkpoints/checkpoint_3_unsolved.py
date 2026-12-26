"""
Checkpoint 3 - Clean Code, Algorithms & More AI (UNSOLVED)
Checkpoint 3 - Kode Rapi, Algoritma & AI Lanjutan (BELUM DIKERJAKAN)
============================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 23-28 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_3_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 23-28. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_3_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_3_solved.py. / Simpan jawabanmu sebagai checkpoint_3_solved.py.
"""

import numpy as np
import pandas as pd
from collections import deque
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import silhouette_score
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler


def check_median(func):
    """
    Task 1 / Soal 1
    EN: func(numbers) should return the median of a list: the middle number of the sorted list, or the
        average of the two middle numbers. It must not change the list, and [] gives None. Return True
        if func is right and False if it is broken. The checker sends you several broken versions.
    ID: func(numbers) harusnya mengembalikan median sebuah list: angka tengah dari list yang terurut, atau
        rata-rata dua angka tengahnya. List-nya tidak boleh berubah, dan [] menghasilkan None. Kembalikan
        True kalau func benar dan False kalau rusak. Checker mengirimkan beberapa versi yang rusak.
    """
    pass


def first_at_least(numbers, target):
    """
    Task 2 / Soal 2
    EN: numbers is sorted from small to large and can contain duplicates. Return the position of the FIRST
        number that is at least target, or len(numbers) if there is none. The list can be very long: you
        may look at about 40 numbers, not at all of them.
    ID: numbers terurut dari kecil ke besar dan bisa berisi duplikat. Kembalikan posisi angka PERTAMA yang
        minimal target, atau len(numbers) kalau tidak ada. List-nya bisa sangat panjang: kamu boleh
        melihat sekitar 40 angka, bukan semuanya.
    Example / Contoh:
        first_at_least([1, 3, 3, 8], 3)   -> 1
    """
    pass


def island_size(grid, row, column):
    """
    Task 3 / Soal 3
    EN: grid is a list of equally long texts: "#" is land, "." is water. Return how many land places you
        can reach from (row, column) by walking up, down, left and right over land, including the start.
        If you start in the water, return 0.
    ID: grid adalah list teks yang sama panjang: "#" adalah daratan, "." adalah air. Kembalikan berapa
        tempat daratan yang bisa dicapai dari (row, column) dengan berjalan ke atas, bawah, kiri, dan kanan
        di daratan, termasuk titik awalnya. Kalau mulai di air, kembalikan 0.
    """
    pass


def natural_groups(df, columns, ks):
    """
    Task 4 / Soal 4
    EN: Standardize the columns and cluster the rows with KMeans(n_clusters=k, n_init=10, random_state=0)
        for every k in ks. Choose the k with the best silhouette score. Return a tuple (k, sizes): sizes is
        the list of cluster sizes, biggest first.
    ID: Standardisasi kolom-kolomnya dan kelompokkan barisnya dengan KMeans(n_clusters=k, n_init=10,
        random_state=0) untuk setiap k di ks. Pilih k dengan silhouette score terbaik. Kembalikan tuple
        (k, sizes): sizes adalah list ukuran cluster, yang terbesar lebih dulu.
    """
    pass


def answer(question, questions, answers, minimum):
    """
    Task 5 / Soal 5
    EN: A tiny help bot. questions[i] belongs to answers[i]. Find the known question that is most similar
        to `question` (TfidfVectorizer fitted on questions, cosine similarity) and return its answer. If
        the similarity is below `minimum`, return None.
    ID: Bot bantuan kecil. questions[i] berpasangan dengan answers[i]. Cari pertanyaan yang paling mirip
        dengan `question` (TfidfVectorizer yang dilatih dengan questions, cosine similarity) lalu kembalikan
        jawabannya. Kalau kemiripannya di bawah `minimum`, kembalikan None.
    """
    pass


def network_guess(X, network):
    """
    Task 6 / Soal 6
    EN: A trained network for 3 or more classes: "W1" (inputs, hidden), "b1" (hidden,), "W2" (hidden,
        classes), "b2" (classes,). The hidden layer uses ReLU. The output has one number per class and no
        activation: the class with the highest number wins. Return a tuple of two 1D arrays: the class of
        every row, and the lead (highest number minus second highest).
        Tip: np.sort(table, axis=1) sorts every row from small to large.
    ID: Network terlatih untuk 3 kelas atau lebih: "W1" (input, hidden), "b1" (hidden,), "W2" (hidden,
        kelas), "b2" (kelas,). Hidden layer memakai ReLU. Output-nya satu angka per kelas tanpa aktivasi:
        kelas dengan angka tertinggi menang. Kembalikan tuple berisi dua array 1D: kelas setiap baris, dan
        selisihnya (angka tertinggi dikurangi tertinggi kedua).
        Tips: np.sort(table, axis=1) mengurutkan setiap baris dari kecil ke besar.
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


_SECONDS = [15]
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
            words.add(item.attr)
        elif isinstance(item, ast.For):
            words.add("for")
        elif isinstance(item, ast.While):
            words.add("while")
    return words


def _plain(value):
    return value.item() if isinstance(value, np.generic) else value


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
    expected, got = _plain(expected), _plain(got)
    if isinstance(expected, pd.DataFrame):
        if not isinstance(got, pd.DataFrame):
            return f"expected a DataFrame, got a {type(got).__name__}"
        if got.columns.tolist() != expected.columns.tolist():
            return f"columns: expected {expected.columns.tolist()}, got {got.columns.tolist()}"
        if len(got) != len(expected):
            return f"number of rows: expected {len(expected)}, got {len(got)}"
        for column in expected.columns:
            problem = _difference(expected[column].tolist(), got[column].tolist(), tol)
            if problem:
                return f"column {column!r}, {problem}"
        return None
    if isinstance(expected, pd.Series):
        if not isinstance(got, pd.Series):
            return f"expected a Series, got a {type(got).__name__}"
        if got.index.tolist() != expected.index.tolist():
            return f"index: expected {expected.index.tolist()[:8]}, got {got.index.tolist()[:8]}"
        return _difference(expected.tolist(), got.tolist(), tol)
    if isinstance(expected, np.ndarray):
        if not isinstance(got, np.ndarray):
            return f"expected a NumPy array, got a {type(got).__name__}"
        if got.shape != expected.shape:
            return f"shape: expected {expected.shape}, got {got.shape}"
        return _difference(expected.ravel().tolist(), got.ravel().tolist(), tol)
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
            digits = 1 if tol > 0.05 else 2 if tol > 0.005 else 3 if tol > 0.001 else None
            if digits is None or math.isclose(got, round(got, digits), rel_tol=1e-12, abs_tol=1e-12):
                return None
            return f"expected {round(expected, digits)!r}, got {got!r} (rounded to {digits} decimals?)"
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
        data = (pd.DataFrame, pd.Series, np.ndarray, list, dict)
        before = [copy.deepcopy(arg) if isinstance(arg, data) else None for arg in args]
        result = func(*args)
        for old, arg in zip(before, args):
            if isinstance(arg, (pd.DataFrame, pd.Series, np.ndarray)) and _difference(old, arg):
                self.fail(label, "your function CHANGED the data it received. Work on a copy: .copy()")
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


def _show(value):
    """How an input looks in the line "check:"."""
    if isinstance(value, pd.DataFrame):
        return f"<table with {len(value)} rows: {', '.join(map(str, value.columns[:6]))}{', ...' * (value.shape[1] > 6)}>"
    if isinstance(value, (pd.Series, np.ndarray)):
        kind = "np.array" if isinstance(value, np.ndarray) else "pd.Series"
        return f"{kind}({value.tolist()})" if value.size <= 12 else f"<{kind} with the shape {value.shape}>"
    if callable(value) and hasattr(value, "__name__"):
        return value.__name__
    return textwrap.shorten(repr(value), 60)


def _cases(func, name, inputs, tol=1e-6):
    """inputs: list of (args, expected)."""
    def test(t):
        for args, expected in inputs:
            shown = ", ".join(_show(a) for a in args)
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


def _good_median(numbers):
    data = sorted(numbers)
    middle = len(data) // 2
    if not data:
        return None
    return data[middle] if len(data) % 2 else (data[middle - 1] + data[middle]) / 2


def _test_median(t):
    def changes_list(numbers):
        numbers.sort()
        return _good_median(numbers)

    broken = [("it forgets to sort", lambda n: _good_median(n) if len(n) % 2 == 0 else n[len(n) // 2]),
              ("an even number of items gives only one of the two middle numbers", lambda n: sorted(n)[len(n) // 2] if n else None),
              ("it returns the average", lambda n: sum(n) / len(n) if n else None), ("an empty list gives 0", lambda n: _good_median(n) if n else 0),
              ("an empty list crashes", lambda n: _good_median(n) if n[0] is not None else None), ("it changes the list", changes_list),
              ("it removes duplicates first", lambda n: _good_median(set(n))), ("it rounds down", lambda n: _good_median(n) if len(n) % 2 else (_good_median(n) // 1 if n else None))]
    label = "check_median(a correct function)"
    t.ok(label, t.call(label, check_median, _good_median) is True, "your test must return True for a correct function")
    for text, func in broken:
        label = "check_median(a broken function)"
        t.ok(label, t.call(label, check_median, func) is False, f"you did not catch this bug: {text}")


def _test_first(t):
    for numbers, target, expected in (([1, 3, 3, 8], 3, 1), ([1, 3, 3, 8], 4, 3), ([1, 3, 3, 8], 9, 4), ([], 5, 0), ([2, 2, 2], 2, 0), ([2, 2, 2], 1, 0)):
        t.case(f"first_at_least({numbers}, {target})", first_at_least, (numbers, target), expected)
    for numbers, target, expected in ((range(0, 4000, 2), 2001, 1001), ([5] * 1500 + [6] * 1500, 6, 1500), ([5] * 3000, 5, 0)):
        numbers = _CountingList(numbers)
        label = f"first_at_least(a list with {len(numbers)} numbers, {target})"
        t.current = label
        result = first_at_least(numbers, target)
        t.ok(label, result == expected, f"expected {expected}, got {result!r}")
        t.ok(label, numbers.looks <= 60, f"you looked {numbers.looks} times into the list")


def _test_groups(t):
    rng = np.random.default_rng(6)
    centers = np.array([[1, 900], [9, 100], [9, 950], [1, 100]])
    sizes = [40, 25, 30, 12]
    points = np.vstack([center + rng.normal(size=(size, 2)) * [0.6, 45] for center, size in zip(centers, sizes)])
    df = pd.DataFrame({"visits": points[:, 0], "money": points[:, 1], "noise": rng.normal(size=len(points))})
    t.case("natural_groups(df, ['visits', 'money'], [2, 3, 4, 5, 6])", natural_groups, (df, ["visits", "money"], [2, 3, 4, 5, 6]), (4, sorted(sizes, reverse=True)))
    t.case("natural_groups(first 65 rows, ['visits', 'money'], [4, 2, 3])", natural_groups, (df.iloc[:65], ["visits", "money"], [4, 2, 3]), (2, [40, 25]))


def _test_network(t):
    for n, inputs, hidden, classes, seed in ((3, 2, 4, 3, 1), (6, 5, 3, 10, 2)):
        rng = np.random.default_rng(seed)
        net = {"W1": rng.normal(size=(inputs, hidden)), "b1": rng.normal(size=hidden), "W2": rng.normal(size=(hidden, classes)), "b2": rng.normal(size=classes)}
        X = rng.normal(size=(n, inputs))
        winners, leads = [], []
        for row in X:
            layer = [max(0.0, sum(row[i] * net["W1"][i, j] for i in range(inputs)) + net["b1"][j]) for j in range(hidden)]
            numbers = [sum(layer[j] * net["W2"][j, k] for j in range(hidden)) + net["b2"][k] for k in range(classes)]
            best = sorted(numbers, reverse=True)
            winners.append(numbers.index(best[0]))
            leads.append(float(best[0] - best[1]))
        t.case(f"network_guess({n} rows, network with {classes} classes)", network_guess, (X, net), (np.array(winners), np.array(leads)))


if __name__ == "__main__":
    _questions = ["bagaimana cara reset password portal", "kapan batas pembayaran ukt", "di mana ruang ujian kalkulus", "cara pinjam buku di perpustakaan"]
    _answers = ["Klik Lupa Password.", "Tanggal 15.", "Gedung B.", "Bawa kartu mahasiswa."]
    _map = ["##..#", "#..##", "....#", "##.#."]
    _check_all("Checkpoint 3", [
        (check_median, _test_median, (), ()),
        (first_at_least, _test_first, (), ("bisect_left", "index")),
        (island_size, _cases(island_size, "island_size", [
            ((_map, 0, 0), 3), ((_map, 0, 4), 4), ((_map, 3, 1), 2), ((_map, 0, 2), 0), ((["#"], 0, 0), 1), ((["###", "#.#", "###"], 1, 0), 8)]), (), ()),
        (natural_groups, _test_groups, (), ()),
        (answer, _cases(answer, "answer", [
            (("lupa password portal", _questions, _answers, 0.2), "Klik Lupa Password."), (("ujian kalkulus di mana ya", _questions, _answers, 0.2), "Gedung B."),
            (("resep soto ayam", _questions, _answers, 0.2), None), (("cara makan", _questions, _answers, 0.9), None),
            (("mau pinjam buku", _questions[2:], _answers[2:], 0.1), "Bawa kartu mahasiswa.")]), (), ()),
        (network_guess, _test_network, (), ("for", "while")),
    ])
