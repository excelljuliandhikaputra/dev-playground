"""
Topic 42 - Recommender Systems from Scratch Exercises (UNSOLVED)
Topik 42 - Latihan Sistem Rekomendasi dari Nol (BELUM DIKERJAKAN)
=================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python recommender_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python recommender_exercises_solved.py --compare
       This hides one fifth of 2150 ratings and lets YOUR functions guess them.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python recommender_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python recommender_exercises_solved.py --compare
       Perintah ini menyembunyikan seperlima dari 2150 rating dan membiarkan fungsi BUATANMU menebaknya.

Words / Istilah:
    table    = a DataFrame: one row per student, one column per dish, ratings from 1 to 5,
               NaN = this student hasn't rated this dish.
               DataFrame: satu baris per mahasiswa, satu kolom per menu, rating 1 sampai 5,
               NaN = mahasiswa ini belum menilai menu itu.
    centered = the same table, but every rating minus the average of that student (Exercise 3).
               tabel yang sama, tapi setiap rating dikurangi rata-rata mahasiswa itu (Soal 3).

Rules / Aturan:
    - Only use NumPy, pandas and Topic 01-42 material. / Hanya pakai NumPy, pandas, dan materi Topik 01-42.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as recommender_exercises_solved.py.
Simpan jawabanmu sebagai recommender_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def rating_table(df):
    """
    Exercise 1 / Soal 1: From a long list to a table.
    EN: df has the columns "student", "dish" and "rating", one row per rating. Return the table: students as
        index, dishes as columns. If a student rated the same dish more than once, use the average.
    ID: df punya kolom "student", "dish", dan "rating", satu baris per rating. Kembalikan tabelnya: mahasiswa
        sebagai index, menu sebagai kolom. Kalau seorang mahasiswa menilai menu yang sama lebih dari sekali,
        pakai rata-ratanya.
    """
    pass


def popular(table, minimum, n):
    """
    Exercise 2 / Soal 2: What everybody likes.
    EN: Return a list with the names of the n dishes with the highest average rating. Only dishes with at least
        `minimum` ratings count: one single 5 says nothing. Equal averages: in the order of the alphabet.
    ID: Kembalikan list berisi nama n menu dengan rata-rata rating tertinggi. Hanya menu dengan minimal `minimum`
        rating yang dihitung: satu nilai 5 saja tidak berarti apa-apa. Rata-rata yang sama: urut abjad.
    """
    pass


def center(table):
    """
    Exercise 3 / Soal 3: Strict and friendly students.
    EN: A 4 from someone who always gives 5 is a complaint. Return a new table in which the average of the student
        is subtracted from each of their ratings. Then + means "better than usual for me". NaN stays NaN.
    ID: Nilai 4 dari orang yang selalu memberi 5 adalah keluhan. Kembalikan tabel baru yang setiap rating-nya
        dikurangi rata-rata mahasiswa itu sendiri. Maka + berarti "lebih enak dari biasanya bagiku". NaN tetap NaN.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def similarity(a, b):
    """
    Exercise 4 / Soal 4: Do we like the same things?
    EN: a and b are two rows of the centered table (Series). Return their cosine similarity as a float, but only use
        the dishes that BOTH have rated. If there are fewer than 2 such dishes, or one of the two has only zeros
        there, return 0.0.
    ID: a dan b adalah dua baris dari tabel centered (Series). Kembalikan cosine similarity-nya sebagai float, tapi
        hanya pakai menu yang dinilai KEDUANYA. Kalau menu seperti itu kurang dari 2, atau salah satunya hanya
        berisi nol di sana, kembalikan 0.0.
    """
    pass


def neighbours(centered, student):
    """
    Exercise 5 / Soal 5: People like you.
    EN: Return a list of tuples (name, similarity) with all OTHER students whose similarity with this student is
        greater than 0, the most similar first. Equal similarity: in the order of the alphabet.
    ID: Kembalikan list berisi tuple (nama, similarity) dari semua mahasiswa LAIN yang similarity-nya dengan
        mahasiswa ini lebih dari 0, yang paling mirip dulu. Similarity sama: urut abjad.
    """
    pass


def predict_rating(table, student, dish, n):
    """
    Exercise 6 / Soal 6: What would you give?
    EN: Guess the rating of a student for a dish. Take the n most similar neighbours who HAVE rated this dish.
        The guess is the average rating of the student, plus the weighted average of the neighbours' centered
        ratings for the dish, with the similarity as weight. If no neighbour has rated the dish, the guess is
        only the average of the student. Never below 1 or above 5. Return a float, not rounded.
    ID: Tebak rating seorang mahasiswa untuk sebuah menu. Ambil n tetangga paling mirip yang SUDAH menilai menu ini.
        Tebakannya adalah rata-rata rating mahasiswa itu, ditambah rata-rata berbobot dari rating centered
        para tetangga
        untuk menu itu, dengan similarity sebagai bobot. Kalau tidak ada tetangga yang menilai menunya,
        tebakannya cukup
        rata-rata mahasiswa itu. Tidak pernah di bawah 1 atau di atas 5. Kembalikan float, tanpa pembulatan.
    Example / Contoh:
        average 3.0, neighbours +1.0 (similarity 0.9) and -0.5 (similarity 0.3)
        3.0 + (0.9 * 1.0 + 0.3 * -0.5) / (0.9 + 0.3)   = 3.625
    """
    pass


def recommend(table, student, n, how_many):
    """
    Exercise 7 / Soal 7: You might also like...
    EN: Return a list with the names of the `how_many` dishes with the highest predicted rating (with n neighbours).
        Only dishes that the student has NOT rated yet. Equal guesses: in the order of the alphabet.
    ID: Kembalikan list berisi nama `how_many` menu dengan tebakan rating tertinggi (dengan n tetangga). Hanya
        menu yang BELUM dinilai mahasiswa itu. Tebakan yang sama: urut abjad.
    """
    pass


def recommend_anyone(table, student, how_many):
    """
    Exercise 8 / Soal 8: The new student.
    EN: Somebody who isn't in the table, or who has fewer than 3 ratings, has no useful neighbours. Give them popular
        dishes (with at least 2 ratings) that they haven't rated yet. Everybody else gets recommend with 10
        neighbours.
        Return a list with at most `how_many` names.
    ID: Orang yang tidak ada di tabel, atau punya kurang dari 3 rating, tidak punya tetangga yang berguna.
        Beri mereka menu populer (dengan minimal 2 rating) yang belum mereka nilai. Yang lain mendapat
        recommend dengan 10 tetangga. Kembalikan list berisi paling banyak `how_many` nama.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def hide_ratings(df, share, seed):
    """
    Exercise 9 / Soal 9 (Challenge): A fair exam.
    EN: To test a recommender, hide some ratings and let it guess them. Return a tuple (train, test) of DataFrames.
        Choose int(share * number of rows) random rows for test with
            np.random.default_rng(seed).permutation(len(df))
        The first positions of this permutation are the test rows. But a hidden rating of a student or a dish that
        doesn't appear in train AT ALL can't be guessed: remove those rows from test (they are in neither part).
        Keep the rows in both parts in the original order.
    ID: Untuk menguji sebuah recommender, sembunyikan beberapa rating dan biarkan ia menebaknya. Kembalikan tuple
        (train, test) berisi DataFrame. Pilih int(share * jumlah baris) baris acak untuk test dengan
            np.random.default_rng(seed).permutation(len(df))
        Posisi-posisi pertama dari permutasi ini adalah baris test. Tapi rating tersembunyi dari mahasiswa
        atau menu yang
        SAMA SEKALI tidak muncul di train tidak bisa ditebak: buang baris itu dari test (tidak masuk bagian mana pun).
        Baris di kedua bagian tetap dalam urutan aslinya.
    """
    pass


def learn_tastes(R, size, rate, steps, seed):
    """
    Exercise 10 / Soal 10 (Challenge): Tastes without names.
    EN: R is a centered table as a 2D array, with NaN for unknown ratings. Give every student and every dish `size`
        numbers, so that  students @ dishes.T  comes close to the known ratings. Nobody tells the program what
                          the numbers
        mean, but often one of them turns out to be something like "spicy".
            rng = np.random.default_rng(seed)
            students = rng.normal(0, 0.1, (rows, size)), then dishes = rng.normal(0, 0.1, (columns, size))
        Every step: E = students @ dishes.T - R, but 0 where R is unknown. Then both at the same time:
            students - rate * E @ dishes      dishes - rate * E.T @ students (the OLD students)
        Return the tuple (students, dishes).
    ID: R adalah tabel centered sebagai array 2D, dengan NaN untuk rating yang tidak diketahui. Beri setiap
        mahasiswa dan
        setiap menu `size` angka, supaya  students @ dishes.T  mendekati rating yang diketahui. Tidak ada yang
                                          memberi tahu
        program arti angka-angkanya, tapi sering kali salah satunya ternyata semacam "pedas".
            rng, students, dan dishes dibuat seperti di atas, dengan urutan itu.
        Setiap langkah: E = students @ dishes.T - R, tapi 0 di tempat R tidak diketahui. Lalu ubah keduanya bersamaan,
        seperti rumus di atas (dengan students yang LAMA). Kembalikan tuple (students, dishes).
    """
    pass


# ---------------------------------------------------------------------------
# THE COMPARISON (finished) / PERBANDINGAN (sudah jadi)
# EN/ID: python recommender_exercises_solved.py --compare
# ---------------------------------------------------------------------------

def compare_canteen():
    df = pd.read_csv(Path(__file__).with_name("canteen_ratings.csv"))
    train, test = hide_ratings(df, 0.2, 0)
    table = rating_table(train)
    print(f"{len(df)} ratings, {table.shape[0]} students, {table.shape[1]} dishes, {len(test)} hidden. This takes less than a minute...\n")
    centered, means = center(table), table.mean(axis=1)
    students, dishes = learn_tastes(centered.to_numpy(), 4, 0.01, 400, 0)
    learned = pd.DataFrame(students @ dishes.T, index=table.index, columns=table.columns).add(means, axis=0).clip(1, 5)
    guesses = {"average of everybody": [], "average of the dish": [], "average of the student": [], "20 neighbours": [], "learned tastes": []}
    everybody, per_dish = train["rating"].mean(), table.mean()
    for student, dish in zip(test["student"], test["dish"]):
        for name, guess in zip(guesses, (everybody, per_dish[dish], means[student], predict_rating(table, student, dish, 20), learned.loc[student, dish])):
            guesses[name].append(guess)
    print("Average error in stars")
    for name, values in guesses.items():
        print(f"  {name:<24}{np.abs(test['rating'].to_numpy() - np.array(values)).mean():.3f}")
    student = "S001"
    print(f"\n{student} likes:", ", ".join(table.loc[student].dropna().sort_values(ascending=False).index[:4]))
    print("You might also like:", ", ".join(recommend_anyone(table, student, 4)))
    print("A new student gets: ", ", ".join(recommend_anyone(table, "S999", 4)))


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


def _small():
    nan = float("nan")
    return pd.DataFrame({"bakso": [5, 4, 1, nan, 3], "klepon": [1, nan, 5, 4, 3], "pecel": [nan, 2, 4, 5, 3], "rawon": [4, 5, nan, 1, nan], "soto": [nan, nan, 2, 2, nan]},
                        index=["Ani", "Budi", "Citra", "Dewi", "Eka"])


def _random(rows, columns, seed, share=0.35):
    rng = np.random.default_rng(seed)
    values = rng.integers(1, 6, size=(rows, columns)).astype(float)
    values[rng.random((rows, columns)) < share] = np.nan
    values[:, 0] = rng.integers(1, 6, size=rows)
    return pd.DataFrame(values, index=[f"S{number + 1:02}" for number in range(rows)], columns=[f"dish {letter}" for letter in "abcdefghijkl"[:columns]])


def _slow_similarity(a, b):
    pairs = [(x, y) for x, y in zip(a, b) if x == x and y == y]
    size = math.sqrt(sum(x * x for x, y in pairs)) * math.sqrt(sum(y * y for x, y in pairs))
    return sum(x * y for x, y in pairs) / size if len(pairs) >= 2 and size else 0.0


def _slow_center(table):
    rows = []
    for row in table.to_numpy().tolist():
        known = [value for value in row if value == value]
        rows.append([value - sum(known) / len(known) for value in row])
    return rows


def _slow_neighbours(table, student):
    rows, names = _slow_center(table), table.index.tolist()
    me = rows[names.index(student)]
    found = [(-_slow_similarity(me, row), name) for name, row in zip(names, rows) if name != student]
    return [(name, -value) for value, name in sorted(found) if value < 0]


def _slow_guess(table, student, dish, n):
    rows, place = dict(zip(table.index, _slow_center(table))), table.columns.tolist().index(dish)
    near = [(rows[name][place], weight) for name, weight in _slow_neighbours(table, student) if rows[name][place] == rows[name][place]][:n]
    known = [value for value in table.loc[student].tolist() if value == value]
    guess = sum(known) / len(known) + (sum(value * weight for value, weight in near) / sum(weight for value, weight in near) if near else 0)
    return min(5.0, max(1.0, guess))


def _slow_recommend(table, student, n, how_many):
    new = [dish for dish in table.columns if math.isnan(table.loc[student, dish])]
    return [dish for guess, dish in sorted((-round(_slow_guess(table, student, dish, n), 9), dish) for dish in new)][:how_many]


def _same_table(t, label, expected, got):
    t.ok(label, isinstance(got, pd.DataFrame), f"expected a DataFrame, got a {type(got).__name__}")
    if t.problem is None:
        t.ok(label, got.index.tolist() == expected.index.tolist(), f"index: expected {expected.index.tolist()[:8]}, got {got.index.tolist()[:8]}")
        problem = _difference(expected, got)
        t.ok(label, problem is None, problem)


def _test_table(t):
    for rows in ([("Budi", "soto", 4), ("Ani", "pecel", 2), ("Ani", "soto", 5)], [("Ani", "soto", 5), ("Ani", "soto", 2), ("Citra", "bakso", 1), ("Ani", "bakso", 3)]):
        names, dishes = sorted({row[0] for row in rows}), sorted({row[1] for row in rows})
        given = {(name, dish): [row[2] for row in rows if row[:2] == (name, dish)] for name in names for dish in dishes}
        expected = pd.DataFrame([[sum(given[name, dish]) / len(given[name, dish]) if given[name, dish] else float("nan") for dish in dishes] for name in names], names, dishes)
        label = f"rating_table({rows})"
        _same_table(t, label, expected, t.call(label, rating_table, pd.DataFrame(rows, columns=["student", "dish", "rating"])))


def _test_center(t):
    for name, table in (("the small table", _small()), ("6 students", _random(6, 5, 1))):
        label = f"center({name})"
        _same_table(t, label, pd.DataFrame(_slow_center(table), table.index, table.columns), t.call(label, center, table))


def _test_similarity(t):
    nan = float("nan")
    for a, b in (([1, -1, nan, 2], [2, -2, 5, nan]), ([1, -1, 2], [-1, 1, -2]), ([1, nan, 2], [3, 4, nan]), ([0, 0, 1], [1, 2, nan]), ([1, 2, -3], [0.5, -1, 0.5]), ([nan, 1], [1, nan]),
                 ([1, 0.5, nan, -2], [1, 1, 1, -1])):
        t.case(f"similarity({a}, {b})", similarity, (pd.Series(a, dtype=float), pd.Series(b, dtype=float)), float(_slow_similarity(a, b)))


def _test_neighbours(t):
    twins = pd.DataFrame([[5, 1, 3], [4, 2, 3], [4, 2, 3], [1, 5, 3]], ["Budi", "Dewi", "Ani", "Citra"], ["a", "b", "c"], dtype=float)
    for table in (_small(), twins, _random(9, 7, 2)):
        rows = pd.DataFrame(_slow_center(table), table.index, table.columns)
        for student in table.index[:3]:
            expected = [(name, value) for name, value in _slow_neighbours(table, student)]
            label = f"neighbours(centered, {student!r})"
            got = t.call(label, neighbours, rows, student)
            t.ok(label, isinstance(got, list) and all(isinstance(pair, tuple) and len(pair) == 2 for pair in got), f"expected a list of tuples (name, similarity), got {str(got)[:80]}")
            if t.problem is None:
                t.ok(label, sorted(pair[0] for pair in got) == sorted(pair[0] for pair in expected), f"expected {[pair[0] for pair in expected]}, got {[pair[0] for pair in got]}")
                keys = [(-round(value, 9), name) for name, value in got]
                t.ok(label, keys == sorted(keys), f"wrong order: {[pair[0] for pair in got]}")
                t.ok(label, all(math.isclose(value, dict(expected)[name], abs_tol=1e-6) for name, value in got), f"a similarity is wrong: expected {expected}, got {got}")


def _test_predict(t):
    for name, table, n in (("the small table", _small(), 2), ("9 students", _random(9, 7, 3), 1), ("9 students", _random(9, 7, 4), 3), ("12 students", _random(12, 8, 5, 0.7), 4)):
        for student in table.index[:4]:
            for dish in table.columns[1:5]:
                t.case(f"predict_rating({name}, {student!r}, {dish!r}, {n})", predict_rating, (table, student, dish, n), _slow_guess(table, student, dish, n))


def _test_recommend(t):
    for name, table, n, how_many in (("the small table", _small(), 2, 3), ("9 students", _random(9, 9, 6, 0.5), 3, 2), ("7 students", _random(7, 10, 7, 0.6), 2, 4)):
        for student in table.index[:4]:
            t.case(f"recommend({name}, {student!r}, {n}, {how_many})", recommend, (table, student, n, how_many), _slow_recommend(table, student, n, how_many))


def _test_anyone(t):
    table = _random(12, 9, 8, 0.5)
    table.iloc[3, 1:] = np.nan
    table.iloc[4, 1:] = [np.nan] * 6 + [4, np.nan]
    table.iloc[5, 1:] = [np.nan] * 5 + [2, 4, np.nan]
    table["dish y"] = [5.0, np.nan, np.nan, 5.0] + [np.nan] * 8
    table["dish z"] = [5.0] + [np.nan] * 11
    ranking = sorted((-sum(known) / len(known), dish) for dish in table.columns if len(known := [value for value in table[dish].tolist() if value == value]) >= 2)
    for student in ("Zaki", *table.index[3:7]):
        row = table.loc[student] if student in table.index else pd.Series(dtype=float)
        expected = [dish for mean, dish in ranking if dish not in row.dropna().index][:3] if row.count() < 3 else _slow_recommend(table, student, 10, 3)
        t.case(f"recommend_anyone(12 students, {student!r}, 3)   ({row.count()} ratings)", recommend_anyone, (table, student, 3), expected)


def _test_hide(t):
    for size, share, seed in ((30, 0.2, 1), (12, 0.5, 2), (9, 0.35, 3)):
        rng = np.random.default_rng(seed + 50)
        df = pd.DataFrame({"student": rng.choice(["Ani", "Budi", "Citra", "Dewi", "Eka"], size), "dish": rng.choice(["soto", "bakso", "pecel", "rawon"], size), "rating": rng.integers(1, 6, size)})
        order = np.random.default_rng(seed).permutation(size).tolist()
        rows, hidden = df.values.tolist(), set(order[:int(share * size)])
        shown = [place for place in range(size) if place not in hidden]
        fair = [place for place in sorted(hidden) if any(rows[place][0] == rows[p][0] for p in shown) and any(rows[place][1] == rows[p][1] for p in shown)]
        label = f"hide_ratings({size} rows, {share}, {seed})"
        got = t.call(label, hide_ratings, df, share, seed)
        t.ok(label, isinstance(got, tuple) and len(got) == 2 and all(isinstance(part, pd.DataFrame) for part in got), "expected a tuple of two DataFrames")
        if t.problem is None:
            for name, places, part in (("train", shown, got[0]), ("test", fair, got[1])):
                t.ok(label, part.values.tolist() == [rows[place] for place in places], f"{name}: expected the rows {places}, got {part.index.tolist()}")


def _test_tastes(t):
    for rows, columns, size, steps, seed in ((4, 3, 2, 0, 1), (4, 3, 2, 1, 1), (5, 6, 3, 12, 2)):
        R = np.array(_slow_center(_random(rows, columns, seed + 20)))
        rng = np.random.default_rng(seed)
        S, D = rng.normal(0, 0.1, (rows, size)).tolist(), rng.normal(0, 0.1, (columns, size)).tolist()
        for step in range(steps):
            E = [[0.0 if math.isnan(R[i][j]) else sum(S[i][k] * D[j][k] for k in range(size)) - R[i][j] for j in range(columns)] for i in range(rows)]
            new_S = [[S[i][k] - 0.05 * sum(E[i][j] * D[j][k] for j in range(columns)) for k in range(size)] for i in range(rows)]
            D = [[D[j][k] - 0.05 * sum(E[i][j] * S[i][k] for i in range(rows)) for k in range(size)] for j in range(columns)]
            S = new_S
        t.case(f"learn_tastes(R {rows} x {columns}, {size}, 0.05, {steps}, {seed})", learn_tastes, (R, size, 0.05, steps, seed), (np.array(S), np.array(D)))


if __name__ == "__main__":
    if "--compare" in sys.argv:
        compare_canteen()
        raise SystemExit
    _table = _small()
    _check_all("Topic 42", [
        (rating_table, _test_table, (), ("for", "while")),
        (popular, _cases(popular, "popular", [((_table, 3, 2), ["pecel", "rawon"]), ((_table, 1, 9), ["pecel", "rawon", "bakso", "klepon", "soto"]), ((_table, 4, 3), ["pecel", "bakso", "klepon"]), ((_table, 6, 3), [])]), (), ()),
        (center, _test_center, (), ("for", "while")),
        (similarity, _test_similarity, (), ()),
        (neighbours, _test_neighbours, ("similarity",), ()),
        (predict_rating, _test_predict, (), ()),
        (recommend, _test_recommend, ("predict_rating",), ()),
        (recommend_anyone, _test_anyone, ("popular", "recommend"), ()),
        (hide_ratings, _test_hide, (), ()),
        (learn_tastes, _test_tastes, (), ()),
    ])
