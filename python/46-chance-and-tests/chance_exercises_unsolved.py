"""
Topic 46 - Chance and Tests Exercises (UNSOLVED)
Topik 46 - Latihan Peluang dan Pengujian (BELUM DIKERJAKAN)
===========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python chance_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python chance_exercises_solved.py --race
       Two ways to test three posters race against each other, with YOUR functions.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python chance_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python chance_exercises_solved.py --race
       Dua cara menguji tiga poster berlomba, memakai fungsi BUATANMU.

Words / Istilah:
    rng = a finished random generator, for example np.random.default_rng(1). Use it for everything random.
          Results of a simulation only have to be close to the truth, so your way of using rng is free.
          Generator acak yang sudah jadi. Pakai untuk semua yang acak. Hasil simulasi cukup mendekati nilai
          sebenarnya, jadi cara kamu memakai rng bebas.
    All chances are numbers from 0 to 1, not rounded. / Semua peluang berupa angka 0 sampai 1, tanpa pembulatan.

Rules / Aturan:
    - Only use NumPy, math and Topic 01-46 material. / Hanya pakai NumPy, math, dan materi Topik 01-46.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as chance_exercises_solved.py.
Simpan jawabanmu sebagai chance_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

import math
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def at_least(n, k, p):
    """
    Exercise 1 / Soal 1: Only guessing.
    EN: You try something n times, and every time it works with the chance p. How big is the chance that it
        works AT LEAST k times? Calculate it exactly, without a simulation.
    ID: Kamu mencoba sesuatu n kali, dan setiap kali berhasil dengan peluang p. Seberapa besar peluang
        berhasil MINIMAL k kali? Hitung dengan tepat, tanpa simulasi.
    Example / Contoh: 10 questions with 4 choices each, only guessing, at least 5 right / 10 soal dengan 4
    pilihan, hanya
        menebak, minimal 5 benar:  at_least(10, 5, 0.25)   -> 0.0781 (about / sekitar)
    """
    pass


def after_alarm(share, found, false_alarm):
    """
    Exercise 2 / Soal 2: The alarm rings. Now what?
    EN: `share` of all files have a virus. The scanner rings for `found` of the files with a virus, but also
        for `false_alarm` of the clean files. The scanner rings: how big is the chance that this file really
        has a virus?
    ID: Sebanyak `share` dari semua file berisi virus. Scanner berbunyi untuk `found` dari file yang bervirus,
        tapi juga untuk `false_alarm` dari file yang bersih. Scanner berbunyi: seberapa besar peluang file ini
        benar-benar bervirus?
    Example / Contoh: after_alarm(0.01, 0.9, 0.05)   -> 0.1538 (about / sekitar)   Surprised? / Kaget?
    """
    pass


def update(beliefs, chances):
    """
    Exercise 3 / Soal 3: Change your mind a little.
    EN: beliefs is a dict: explanation -> how much you believe in it (together 1). Now you see something new.
        chances says how likely this was under every explanation. Return a new dict with the new beliefs,
        together 1 again, in the same order.
    ID: beliefs adalah dict: penjelasan -> seberapa besar kamu memercayainya (totalnya 1). Sekarang kamu
        melihat hal baru. chances berisi seberapa mungkin hal itu terjadi menurut setiap penjelasan.
        Kembalikan dict baru berisi keyakinan yang baru, totalnya 1 lagi, dengan urutan yang sama.
    Example / Contoh: update({"fair": 0.5, "trick": 0.5}, {"fair": 0.5, "trick": 1.0})
        -> {"fair": 0.333..., "trick": 0.666...}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def same_birthday(people, tries, rng):
    """
    Exercise 4 / Soal 4: Two with the same birthday.
    EN: How big is the chance that at least two of `people` people have the same birthday? Don't calculate it,
        try it: make `tries` random groups (every person has a random day from 365), and return the share of
        groups with a double day.
    ID: Seberapa besar peluang minimal dua dari `people` orang berulang tahun di hari yang sama? Jangan
        dihitung, coba saja: buat `tries` kelompok acak (setiap orang mendapat hari acak dari 365), dan
        kembalikan proporsi kelompok yang punya hari kembar.
    """
    pass


def bootstrap_interval(values, repeats, rng):
    """
    Exercise 5 / Soal 5: How sure is this average?
    EN: values is a list of measurements. Draw, `repeats` times, a new sample from it: just as many values,
        with repetition. Take the average of each sample. Return a tuple (low, high): the middle 95% of these
        averages lie between them (the percentiles 2.5 and 97.5).
    ID: values adalah list hasil pengukuran. Ambil sampel baru darinya sebanyak `repeats` kali: jumlah
        nilainya sama, dengan pengulangan. Hitung rata-rata setiap sampel. Kembalikan tuple (low, high): 95%
        bagian tengah dari rata-rata itu ada di antaranya (persentil 2.5 dan 97.5).
    """
    pass


def chance_of_difference(a, b, repeats, rng):
    """
    Exercise 6 / Soal 6: Real, or only luck?
    EN: Two groups, a and b (lists of numbers), have different averages. Suppose the groups mean nothing. Then
        you could shuffle all numbers and deal them out again. Do that `repeats` times, with groups of the
        same sizes. Return the share of shuffles in which the distance between the two averages is at least as
        big as the real one (in either direction). This is the p-value. Tip: compare with the real distance -
        0.000001, because decimal numbers are not perfectly exact.
    ID: Dua kelompok, a dan b (list berisi angka), punya rata-rata yang berbeda. Misalkan pembagian
        kelompoknya tidak berarti apa-apa. Maka semua angka boleh dikocok dan dibagikan ulang. Lakukan itu
        `repeats` kali, dengan ukuran kelompok yang sama. Kembalikan proporsi kocokan yang jarak kedua
        rata-ratanya minimal sebesar jarak yang asli (ke arah mana pun). Inilah p-value. Tips: bandingkan
        dengan jarak asli - 0.000001, karena angka desimal tidak benar-benar tepat.
    """
    pass


def looks_real(clicks_a, clicks_b, n):
    """
    Exercise 7 / Soal 7: The quick test for clicks.
    EN: Page A and page B were each shown to n visitors. Return True if the difference looks real, else False:
            both  = the click rate of all 2 * n visitors together
            error = square root of ( both * (1 - both) * 2 / n )
            real, if the distance between the two click rates is larger than 1.96 * error
        This is the usual 5% rule: without any real difference, it is wrong about 5 times in 100.
    ID: Halaman A dan halaman B masing-masing ditampilkan ke n pengunjung. Kembalikan True kalau perbedaannya
        tampak nyata, selain itu False:
            both  = click rate dari semua 2 * n pengunjung sekaligus
            error = akar dari ( both * (1 - both) * 2 / n )
            nyata, kalau jarak kedua click rate lebih besar dari 1.96 * error
        Ini aturan 5% yang umum: tanpa perbedaan nyata, aturan ini keliru sekitar 5 kali dari 100.
    """
    pass


def how_often_found(p_a, p_b, n, tries, rng):
    """
    Exercise 8 / Soal 8: Do I have enough visitors?
    EN: Plan the experiment BEFORE you start it. Pretend that you know the truth: page A is clicked with the
        chance p_a, page B with p_b. Play the experiment `tries` times, with n visitors for each page, and
        return the share of experiments in which looks_real says True. (This share is called power. 0.8 is
        what people usually want.)
    ID: Rencanakan eksperimennya SEBELUM dimulai. Berpura-puralah tahu kebenarannya: halaman A diklik dengan
        peluang p_a, halaman B dengan p_b. Mainkan eksperimennya `tries` kali, dengan n pengunjung untuk
        setiap halaman, dan kembalikan proporsi eksperimen yang membuat looks_real bernilai True. (Proporsi
        ini disebut power. Biasanya orang menginginkan 0.8.)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def peeking(p, step, looks, tries, rng):
    """
    Exercise 9 / Soal 9 (Challenge): Stop as soon as it looks good.
    EN: Both pages are the SAME (chance p), so there is nothing to find. But you are impatient: after every
        `step` new visitors per page, you look at all visitors so far with looks_real. As soon as it says
        True, you stop and shout "found!". You look at most `looks` times. Play this `tries` times and return
        the share in which you shouted. With looks = 1 this is about 0.05. And with 20?
    ID: Kedua halaman SAMA (peluang p), jadi tidak ada yang bisa ditemukan. Tapi kamu tidak sabar: setiap ada
        `step` pengunjung baru per halaman, kamu memeriksa semua pengunjung sejauh ini dengan looks_real.
        Begitu hasilnya True, kamu berhenti dan berseru "ketemu!". Kamu memeriksa paling banyak `looks` kali.
        Mainkan ini `tries` kali dan kembalikan proporsi saat kamu berseru. Dengan looks = 1 hasilnya sekitar
        0.05. Kalau 20?
    """
    pass


def learn_while_showing(chances, visitors, rng):
    """
    Exercise 10 / Soal 10 (Challenge): Don't waste visitors.
    EN: There are several posters. Poster i is clicked with the chance chances[i], but your method may only
        use this to play the click! For every visitor: draw one number per poster with rng.beta(1 + clicks so
        far, 1 + shown without a click so far), show the poster with the largest number, and then the visitor
        clicks or not. Return a list: how often each poster was shown. (This is Thompson sampling. A poster
        that you know little about gets a chance, a bad one is soon left alone.)
    ID: Ada beberapa poster. Poster i diklik dengan peluang chances[i], tapi metodemu hanya boleh memakainya
        untuk memainkan kliknya! Untuk setiap pengunjung: ambil satu angka per poster dengan rng.beta(1 +
        jumlah klik sejauh ini, 1 + jumlah tampil tanpa klik sejauh ini), tampilkan poster dengan angka
        terbesar, lalu pengunjung mengeklik atau tidak. Kembalikan list: berapa kali setiap poster
        ditampilkan. (Ini Thompson sampling. Poster yang belum banyak diketahui mendapat kesempatan, yang
        buruk segera ditinggalkan.)
    """
    pass


# ---------------------------------------------------------------------------
# THE RACE (finished) / PERLOMBAAN (sudah jadi)
# EN/ID: python chance_exercises_solved.py --race
# ---------------------------------------------------------------------------

def race():
    chances, visitors, rounds = [0.05, 0.08, 0.12], 3000, 20
    print(f"Three posters are clicked with the chances {chances}. {visitors} visitors, average of {rounds} rounds.\n")
    rng = np.random.default_rng(1)
    shown = np.mean([learn_while_showing(chances, visitors, rng) for _ in range(rounds)], axis=0)
    for name, share in (("every poster equally often", [visitors / 3] * 3), ("learning while showing", shown), ("if you knew the best one", [0, 0, visitors])):
        print(f"  {name:<28}shown {[round(float(number)) for number in share]!s:<20}{sum(n * p for n, p in zip(share, chances)):>5.0f} clicks")
    print("\nHow many visitors per page to find 5% against 8%?")
    for n in (100, 300, 1000, 2000):
        print(f"  {n:>5} visitors: found in {how_often_found(0.05, 0.08, n, 2000, rng):.0%} of the experiments")
    print("\nTwo equal pages, and you shout as soon as it looks real:")
    for looks in (1, 5, 20):
        print(f"  {looks:>2} looks: wrong in {peeking(0.1, 200, looks, 2000, rng):.0%} of the experiments")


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

import itertools

# Shares from 60000 experiments each / Proporsi dari masing-masing 60000 eksperimen
PEEK = ((0.3, 50, 1, 0.048), (0.3, 50, 5, 0.1445), (0.2, 100, 20, 0.248))
# chances, visitors, rounds, the best poster should get between ... and ... of the visitors
LEARN = (([0.1, 0.5, 0.2], 300, 20, 0.82, 0.98), ([0.5, 0.6], 400, 80, 0.7, 0.93))


def _about(t, label, expected, got, margin):
    """A simulation only has to be close to the truth."""
    number = _plain(got)
    t.ok(label, _is_number(number), f"expected a number, got {got!r}")
    if t.problem is None:
        t.ok(label, abs(number - expected) <= margin, f"expected about {expected:.3f} (+- {margin:.3f}), got {number:.3f}")


def _test_birthday(t):
    for people, tries in ((23, 4000), (10, 4000), (50, 1000), (1, 50), (2, 4000)):
        truth = 1 - math.prod((365 - i) / 365 for i in range(people))
        label = f"same_birthday({people}, {tries}, rng)"
        _about(t, label, truth, t.call(label, same_birthday, people, tries, np.random.default_rng(people)), 4.5 * math.sqrt(truth * (1 - truth) / tries) + 0.001)


def _test_bootstrap(t):
    rng = np.random.default_rng(3)
    for values in ([61, 75, 80, 82, 68, 90, 77, 71], [1, 1, 1, 2, 30], [5, 5, 5], np.random.default_rng(4).normal(100, 15, 60).round(1).tolist()):
        table = np.array(values, dtype=float)[rng.integers(0, len(values), (20000, len(values)))].mean(axis=1)
        low, high = np.percentile(table, [2.5, 97.5])
        label = f"bootstrap_interval({str(values)[:60]}, 3000, rng)"
        got = t.call(label, bootstrap_interval, values, 3000, np.random.default_rng(5))
        t.ok(label, isinstance(got, tuple) and len(got) == 2, f"expected a tuple (low, high), got {got!r}")
        if t.problem:
            return
        _about(t, label + ": low", low, got[0], 0.08 * (high - low) + 0.001)
        _about(t, label + ": high", high, got[1], 0.08 * (high - low) + 0.001)


def _test_shuffle(t):
    for a, b in (([70, 82, 91, 77, 85], [60, 72, 75, 66, 71]), ([5, 6, 7], [6, 5, 7, 6]), ([1, 2, 3, 4], [9, 9, 8, 7, 8]), ([0.1, 0.2, 0.3, 0.7], [0.4, 0.4, 0.6]), ([3], [3, 3])):
        everything, real, hits, ways = [*a, *b], abs(sum(a) / len(a) - sum(b) / len(b)), 0, 0
        for places in itertools.combinations(range(len(everything)), len(a)):
            first = sum(everything[place] for place in places)
            hits += abs(first / len(a) - (sum(everything) - first) / len(b)) >= real - 1e-6
            ways += 1
        label = f"chance_of_difference({a}, {b}, 4000, rng)"
        _about(t, label, hits / ways, t.call(label, chance_of_difference, a, b, 4000, np.random.default_rng(6)), 4.5 * math.sqrt(hits / ways * (1 - hits / ways) / 4000) + 0.001)


def _rule(x, y, n):
    rate = (x + y) / (2 * n)
    return abs(x - y) / n > 1.96 * math.sqrt(rate * (1 - rate) * 2 / n)


def _test_real(t):
    for x, y, n in ((50, 80, 1000), (50, 60, 1000), (60, 50, 1000), (80, 50, 1000), (0, 0, 50), (100, 100, 100), (3, 10, 40), (3, 11, 40), (400, 445, 1000), (400, 443, 1000), (0, 4, 30), (0, 3, 30)):
        t.case(f"looks_real({x}, {y}, {n})", looks_real, (x, y, n), _rule(x, y, n))


def _test_power(t):
    for p_a, p_b, n in ((0.2, 0.4, 60), (0.4, 0.2, 90), (0.3, 0.3, 80), (0.05, 0.3, 40)):
        chance = [[math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(n + 1)] for p in (p_a, p_b)]
        truth = sum(chance[0][x] * chance[1][y] for x in range(n + 1) for y in range(n + 1) if _rule(x, y, n))
        label = f"how_often_found({p_a}, {p_b}, {n}, 3000, rng)"
        _about(t, label, truth, t.call(label, how_often_found, p_a, p_b, n, 3000, np.random.default_rng(7)), 4.5 * math.sqrt(truth * (1 - truth) / 3000))


def _test_peeking(t):
    for p, step, looks, truth in PEEK:
        label = f"peeking({p}, {step}, {looks}, 2000, rng)"
        _about(t, label, truth, t.call(label, peeking, p, step, looks, 2000, np.random.default_rng(8)), 4.5 * math.sqrt(truth * (1 - truth) / 2000))


def _test_learn(t):
    for chances, visitors, rounds, low, high in LEARN:
        label = f"learn_while_showing({chances}, {visitors}, rng)"
        shares = []
        for seed in range(rounds):
            got = _plain(t.call(label, learn_while_showing, chances, visitors, np.random.default_rng(seed)))
            t.ok(label, isinstance(got, list) and len(got) == len(chances) and all(_is_number(number) for number in got), f"expected a list with {len(chances)} numbers, got {got!r}")
            if t.problem:
                return
            t.ok(label, sum(got) == visitors, f"together the posters must be shown {visitors} times, got {got}")
            shares.append(got[chances.index(max(chances))] / visitors)
        share = sum(shares) / rounds
        t.ok(label, low <= share <= high, f"on average the best poster should get {low:.0%} to {high:.0%} of the visitors, got {share:.0%}")


if __name__ == "__main__":
    if "--race" in sys.argv:
        race()
        raise SystemExit
    _check_all("Topic 46", [
        (at_least, _cases(at_least, "at_least", [((10, 5, 0.25), 0.07812690734863281), ((10, 0, 0.25), 1.0), ((3, 3, 0.5), 0.125), ((20, 10, 0.25), 0.013864416943761171), ((5, 1, 0.1), 0.40951), ((4, 5, 0.9), 0)]), (), ()),
        (after_alarm, _cases(after_alarm, "after_alarm", [((0.01, 0.9, 0.05), 0.15384615384615385), ((0.5, 0.9, 0.1), 0.9), ((0.2, 1.0, 0.0), 1.0), ((0.001, 0.99, 0.01), 0.09016393442622951)]), (), ()),
        (update, _cases(update, "update", [(({"fair": 0.5, "trick": 0.5}, {"fair": 0.5, "trick": 1.0}), {"fair": 1 / 3, "trick": 2 / 3}), (({"a": 0.2, "b": 0.3, "c": 0.5}, {"c": 0.0, "b": 0.2, "a": 0.1}), {"a": 0.25, "b": 0.75, "c": 0.0}),
                                           (({"rain": 1.0}, {"rain": 0.3}), {"rain": 1.0})]), (), ()),
        (same_birthday, _test_birthday, (), ()),
        (bootstrap_interval, _test_bootstrap, (), ()),
        (chance_of_difference, _test_shuffle, (), ()),
        (looks_real, _test_real, (), ()),
        (how_often_found, _test_power, ("looks_real",), ()),
        (peeking, _test_peeking, ("looks_real",), ()),
        (learn_while_showing, _test_learn, (), ()),
    ])
