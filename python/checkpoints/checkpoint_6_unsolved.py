"""
Checkpoint 6 - Forecasts, Recommendations & Clever Classes (UNSOLVED)
Checkpoint 6 - Ramalan, Rekomendasi & Class yang Cerdas (BELUM DIKERJAKAN)
==========================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 41-44 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_6_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 41-44. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_6_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive. No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
Save your answers as checkpoint_6_solved.py. / Simpan jawabanmu sebagai checkpoint_6_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

from functools import wraps


def quiet_weeks(sales, share):
    """
    Task 1 / Soal 1
    EN: sales is a Series with dates as index. The first date is a Monday, the last one a Sunday, but on
        days when the shop was closed there is no row: that means 0. A week (Monday to Sunday) is quiet if
        its total is smaller than share * the average total of the 4 weeks before it. The first 4 weeks
        can't be judged. Return a list with the Sundays of all quiet weeks, as text like "2026-12-27".
    ID: sales adalah Series dengan tanggal sebagai index. Tanggal pertamanya hari Senin, yang terakhir hari
        Minggu, tapi saat toko tutup barisnya tidak ada: itu berarti 0. Sebuah minggu (Senin sampai Minggu)
        disebut sepi kalau totalnya lebih kecil dari share * rata-rata total 4 minggu sebelumnya. Empat
        minggu pertama tidak bisa dinilai. Kembalikan list berisi hari Minggu dari semua minggu yang sepi,
        sebagai teks seperti "2026-12-27".
    """
    pass


def compare_guesses(sales, first):
    """
    Task 2 / Soal 2
    EN: sales has every day exactly once, in order. Pretend that every evening you guess the next day, in two
        ways: "yesterday" (the value of the day before) and "weekday" (the average of the same weekday 1, 2
        and 3 weeks earlier). Judge both on all days from position `first` on (`first` is at least 21).
        Return a dict with the two names, in this order, and their average absolute error, rounded to 2
        decimals.
    ID: sales punya setiap hari tepat sekali, berurutan. Berpura-puralah setiap malam menebak hari berikutnya
        dengan dua cara: "yesterday" (nilai hari sebelumnya) dan "weekday" (rata-rata dari hari yang sama 1,
        2, dan 3 minggu sebelumnya). Nilai keduanya pada semua hari mulai posisi `first` (`first` minimal 21).
        Kembalikan dict berisi kedua nama itu, dengan urutan ini, dan rata-rata error absolutnya, dibulatkan
        2 desimal.
    """
    pass


def similar_dishes(df, dish, n):
    """
    Task 3 / Soal 3
    EN: "Customers who like this also like..." df has the columns "student", "dish" and "rating" (every
        student rates a dish at most once). First subtract from every rating the average of that student.
        Two dishes are similar if the same students like them: compare the numbers of all students who rated
        BOTH, with cosine similarity. Return a list with the names of the n most similar other dishes, the
        most similar first. Ignore dishes with fewer than 3 students in common, and similarities of 0 or less.
    ID: "Pelanggan yang suka ini juga suka..." df punya kolom "student", "dish", dan "rating" (setiap
        mahasiswa menilai sebuah menu paling banyak sekali). Pertama, kurangi setiap rating dengan rata-rata
        mahasiswa itu. Dua menu disebut mirip kalau disukai mahasiswa yang sama: bandingkan angka semua
        mahasiswa yang menilai KEDUANYA, dengan cosine similarity. Kembalikan list berisi nama n menu lain
        yang paling mirip, yang paling mirip dulu. Abaikan menu dengan kurang dari 3 mahasiswa yang sama,
        dan similarity 0 atau kurang.
    """
    pass


def remember(func):
    """
    Task 4 / Soal 4
    EN: Write a decorator for slow functions. If the new function is called again with the same arguments, it
        returns the saved result, without running func again. Any result can be saved, None too. The attribute
        `runs` counts how often func really ran, and starts at 0. If func raises an exception, that comes
        through, and nothing is saved. Name and docstring of func survive. All arguments are numbers or texts,
        and are given without a name (no keyword arguments).
    ID: Tulis decorator untuk fungsi yang lambat. Kalau fungsi barunya dipanggil lagi dengan argumen yang sama,
        ia mengembalikan hasil yang tersimpan, tanpa menjalankan func lagi. Hasil apa pun bisa disimpan, None
        juga. Atribut `runs` menghitung berapa kali func benar-benar berjalan, mulai dari 0. Kalau func
        memunculkan exception, exception itu diteruskan dan tidak ada yang disimpan. Nama dan docstring func
        bertahan. Semua argumen berupa angka atau teks, dan diberikan tanpa nama (tanpa keyword argument).
    """
    pass


class Diary:
    """
    Task 5 / Soal 5
    EN: Diary(entries) keeps study times. entries is a list of tuples (day, minutes), for example
        [("2026-12-24", 30), ("2026-12-25", 45), ("2026-12-24", 20)]. A day can appear several times.
            len(diary)              the number of DIFFERENT days (2)
            diary["2026-12-24"]     all minutes of that day together (50), and 0 for an unknown day
            diary + other           a new Diary with the entries of both
            diary.longest           without ( ): the day with the most minutes in total. Equal: the earliest
                                    day. Without entries: None
        If somebody changes the list `entries` later, the diary must not notice.
    ID: Diary(entries) menyimpan waktu belajar. entries adalah list berisi tuple (day, minutes), seperti contoh
        di atas. Satu hari bisa muncul beberapa kali.
            len(diary)              jumlah hari yang BERBEDA (2)
            diary["2026-12-24"]     semua menit hari itu dijumlahkan (50), dan 0 untuk hari yang tidak ada
            diary + other           Diary baru dengan isi keduanya
            diary.longest           tanpa ( ): hari dengan total menit terbanyak. Kalau sama: hari yang paling
                                    awal. Tanpa isi: None
        Kalau ada yang mengubah list `entries` setelahnya, diary-nya tidak boleh ikut berubah.
    """
    pass


def influences(made_from, end):
    """
    Task 6 / Soal 6
    EN: made_from is a dict: name -> list of tuples (part, slope). For example
            {"price": [("dough", 2.0), ("cheese", 1.0)], "dough": [("flour", 3.0), ("cheese", 0.5)]}
        means: if dough gets 1 more expensive, price goes up by 2. A name that isn't a key of the dict is a
        raw material. How much does `end` change if a raw material gets 1 more expensive, over all roads
        together? Return a dict: raw material -> influence, the biggest first (without looking at the sign),
        equal ones from A to Z. In the example, for "price": {"flour": 6.0, "cheese": 2.0}
        If `end` itself is a raw material, its influence on itself is 1.0. There are no circles.
    ID: made_from adalah dict: nama -> list berisi tuple (bagian, slope), seperti contoh di atas. Artinya: kalau
        dough naik 1, price naik 2. Nama yang bukan key di dict adalah bahan mentah. Seberapa besar `end`
        berubah kalau sebuah bahan mentah naik 1, lewat semua jalan sekaligus? Kembalikan dict: bahan mentah
        -> pengaruhnya, yang terbesar dulu (tanpa melihat tandanya), yang sama besar urut A sampai Z. Di contoh
        itu, untuk "price": {"flour": 6.0, "cheese": 2.0}
        Kalau `end` sendiri adalah bahan mentah, pengaruhnya pada dirinya sendiri 1.0. Tidak ada lingkaran.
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


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _sales(days, seed, closed=0.0):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2026-03-02", periods=days)
    values = rng.integers(20, 60, days) + 25 * (dates.day_of_week.to_numpy() < 5)
    sales = pd.Series(values, index=dates)
    keep = rng.random(days) >= closed
    keep[[0, -1]] = True
    return sales[keep]


def _test_quiet(t):
    for days, seed, closed, share in ((56, 1, 0.0, 0.95), (84, 2, 0.25, 0.9), (70, 3, 0.4, 1.0), (28, 4, 0.1, 2.0)):
        sales = _sales(days, seed, closed)
        totals = [0] * (days // 7)
        for date, value in sales.items():
            totals[(date - pd.Timestamp("2026-03-02")).days // 7] += int(value)
        expected = [str((pd.Timestamp("2026-03-08") + pd.Timedelta(days=7 * week)).date()) for week in range(4, len(totals))
                    if totals[week] < share * sum(totals[week - 4:week]) / 4]
        t.case(f"quiet_weeks({days // 7} weeks, {len(sales)} days open, {share})", quiet_weeks, (sales, share), expected)
    even = pd.Series(10, index=pd.date_range("2026-03-02", periods=35))
    t.case("quiet_weeks(5 equal weeks, 1)", quiet_weeks, (even, 1), [])


def _test_guesses(t):
    for days, seed, first in ((40, 5, 21), (60, 6, 45), (30, 7, 29)):
        sales = _sales(days, seed)
        values = sales.tolist()
        places = range(first, days)
        expected = {"yesterday": round(sum(abs(values[p] - values[p - 1]) for p in places) / len(places), 2),
                    "weekday": round(sum(abs(values[p] - (values[p - 7] + values[p - 14] + values[p - 21]) / 3) for p in places) / len(places), 2)}
        t.case(f"compare_guesses({days} days, {first})", compare_guesses, (sales, first), expected)


def _ratings(seed):
    rng = np.random.default_rng(seed)
    students, dishes = [f"S{n}" for n in range(1, 10)], ["bakso", "klepon", "pecel", "rawon", "rujak", "sate", "soto", "tahu"]
    rows = [(student, dish, int(rng.integers(1, 6))) for student in students for dish in dishes if rng.random() < 0.6]
    rows += [("S1", "gudeg", 5), ("S2", "gudeg", 4)]
    order = rng.permutation(len(rows))
    return pd.DataFrame([rows[place] for place in order], columns=["student", "dish", "rating"])


def _slow_similar(df, dish, n):
    rows = df.values.tolist()
    names = {row[0] for row in rows}
    means = {name: sum(row[2] for row in rows if row[0] == name) / sum(row[0] == name for row in rows) for name in names}
    taste = {}
    for name, food, stars in rows:
        taste.setdefault(food, {})[name] = stars - means[name]
    found = []
    for other in sorted(taste):
        same = [name for name in taste[dish] if name in taste[other]]
        if other != dish and len(same) >= 3:
            size = math.sqrt(sum(taste[dish][name] ** 2 for name in same) * sum(taste[other][name] ** 2 for name in same))
            value = sum(taste[dish][name] * taste[other][name] for name in same) / size if size > 1e-12 else 0
            if value > 1e-9:
                found.append((-value, other))
    return [other for value, other in sorted(found)[:n]]


def _test_similar(t):
    for seed, dish, n in ((14, "bakso", 9), (1, "bakso", 3), (2, "soto", 2), (3, "rawon", 9), (4, "pecel", 1), (5, "sate", 9), (1, "gudeg", 3), (6, "tahu", 9)):
        df = _ratings(seed)
        t.case(f"similar_dishes({len(df)} ratings, {dish!r}, {n})", similar_dishes, (df, dish, n), _slow_similar(df, dish, n))


def _test_remember(t):
    log = []

    def find(name, times=1):
        """Looks for something."""
        log.append(name)
        if name == "bad":
            raise ValueError("no such name")
        return None if name == "nothing" else name * times

    def other(x):
        return x

    t.current = "remember(find)"
    quick, second = remember(find), remember(other)
    t.ok("remember(find)", callable(quick), f"expected a function, got {quick!r}")
    if t.problem:
        return
    _show(t, "find.runs before the first call", 0, quick.runs)
    for args, expected, runs in ((("ab", 2), "abab", 1), (("ab", 2), "abab", 1), (("ab", 3), "ababab", 2), (("ab",), "ab", 3), (("nothing",), None, 4), (("nothing",), None, 4), (("ab", 2), "abab", 4)):
        t.current = f"find{args}"
        _show(t, t.current, expected, quick(*args))
        _show(t, t.current + ": runs", runs, quick.runs)
        _show(t, t.current + ": how often the real function ran", runs, len(log))
    for number in (1, 2):
        t.current = f"find('bad'), call {number}"
        try:
            quick("bad")
            t.ok(t.current, False, "the exception must come through")
        except ValueError:
            _show(t, t.current + ": how often the real function ran", 4 + number, len(log))
    _show(t, "a second function has its own memory", (7, 1), (second(7), second.runs))
    _show(t, "name and docstring", ("find", "Looks for something."), (quick.__name__, quick.__doc__))


def _test_diary(t):
    entries = [("2026-12-24", 30), ("2026-12-25", 45), ("2026-12-24", 20)]
    t.current = f"Diary({entries})"
    diary, other, empty = Diary(entries), Diary([("2026-12-20", 50), ("2026-12-25", 1)]), Diary([])
    entries.append(("2026-12-31", 999))
    _show(t, "len(diary)   (the list was changed afterwards)", 2, len(diary))
    _show(t, 'diary["2026-12-24"]', 50, diary["2026-12-24"])
    _show(t, 'diary["2026-12-31"]', 0, diary["2026-12-31"])
    _show(t, "diary.longest", "2026-12-24", diary.longest)
    t.current = "diary + other"
    both = diary + other
    t.ok("diary + other", isinstance(both, Diary), f"expected a Diary, got {type(both).__name__}")
    if t.problem:
        return
    _show(t, "len(diary + other)", 3, len(both))
    _show(t, '(diary + other)["2026-12-25"]', 46, both["2026-12-25"])
    _show(t, "(diary + other).longest   (two days with 50 minutes)", "2026-12-20", both.longest)
    _show(t, "diary and other after diary + other", (2, 45, 2), (len(diary), diary["2026-12-25"], len(other)))
    _show(t, "Diary([]): len, longest, a day", (0, None, 0), (len(empty), empty.longest, empty["2026-12-24"]))
    _show(t, "a day with 0 minutes still counts", (1, "2026-12-01"), (len(Diary([("2026-12-01", 0)])), Diary([("2026-12-01", 0)]).longest))


def _roads(made_from, start, goal):
    return 1.0 if start == goal else sum(slope * _roads(made_from, part, goal) for part, slope in made_from.get(start, []))


def _test_influences(t):
    webs = [({"price": [("dough", 2.0), ("cheese", 1.0)], "dough": [("flour", 3.0), ("cheese", 0.5)]}, "price"),
            ({"a": [("b", 1.0), ("c", -2.0)], "b": [("c", 3.0), ("x", 1.0)], "c": [("y", -4.0), ("x", 0.5), ("z", 1.0)]}, "a"),
            ({"a": [("b", 1.0), ("c", -2.0)], "c": [("y", -4.0), ("x", 0.5)]}, "c"),
            ({"a": [("x", 2.0), ("x", 2.0), ("k", -4.0), ("n", 0.0)]}, "a"), ({"a": [("x", 1.0)]}, "salt")]
    rng = np.random.default_rng(4)
    for _ in range(3):
        names = [f"n{number}" for number in range(9)]
        webs.append(({name: [(names[rng.integers(place + 1, 9)], float(rng.integers(-3, 4))) for _ in range(rng.integers(1, 4))]
                      for place, name in enumerate(names[:6])}, "n0"))
    for made_from, end in webs:
        reached, waiting = set(), [end]
        while waiting:
            name = waiting.pop()
            reached.add(name)
            waiting.extend(part for part, slope in made_from.get(name, []))
        values = {name: _roads(made_from, end, name) for name in reached if name not in made_from}
        expected = dict(sorted(values.items(), key=lambda pair: (-abs(pair[1]), pair[0])))
        label = f"influences({made_from}, {end!r})"
        got = t.call(label, influences, made_from, end)
        _show(t, label, expected, got)
        if t.problem is None:
            t.ok(label, list(got) == list(expected), f"wrong order: expected {list(expected)}, got {list(got)}")


if __name__ == "__main__":
    _check_all("Checkpoint 6", [
        (quiet_weeks, _test_quiet, (), ()),
        (compare_guesses, _test_guesses, (), ()),
        (similar_dishes, _test_similar, (), ()),
        (remember, _test_remember, (), ()),
        (Diary, _test_diary, (), ()),
        (influences, _test_influences, (), ()),
    ])
