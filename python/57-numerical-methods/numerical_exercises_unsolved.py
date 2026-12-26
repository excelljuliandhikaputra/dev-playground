"""
Topic 57 - Numerical Methods Exercises (UNSOLVED)
Topik 57 - Latihan Metode Numerik (BELUM DIKERJAKAN)
====================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python numerical_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python numerical_exercises_solved.py --virus     shows how a disease spreads (Exercise 8)
                    python numerical_exercises_solved.py --ball      finds the best angle for a throw
                    (Exercises 4 and 10)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python numerical_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python numerical_exercises_solved.py --virus     menampilkan penyebaran sebuah penyakit (Soal 8)
                     python numerical_exercises_solved.py --ball      mencari sudut lemparan terbaik (Soal 4 dan 10)

Rules / Aturan:
    - Only use the standard library and Topic 01-12 and 57 material. / Hanya pakai library standar dan materi
      Topik 01-12 dan 57.
    - f is always a function that you receive and call: f(3.5). The checker counts the calls, because in real
      life one call can take minutes. f selalu berupa fungsi yang kamu terima lalu kamu panggil: f(3.5).
      Checker menghitung panggilannya, karena di dunia nyata satu panggilan bisa butuh beberapa menit.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as numerical_exercises_solved.py. / Simpan jawabanmu sebagai numerical_exercises_solved.py.
"""

import math
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def roots(a, b, c):
    """
    Exercise 1 / Soal 1: The school formula is right, and still wrong.
    EN: Return a sorted list of all real solutions of a * x ** 2 + b * x + c == 0 (a isn't 0): two, one or
        none. Every solution must have 9 correct digits, also if b is huge. For roots(1, 10 ** 9, 1), the
        school formula says 0.0 for one of them, because it subtracts two almost equal numbers. Calculate the
        solution without such a subtraction first. The other one follows from it, because x1 * x2 == c / a.
    ID: Kembalikan list terurut berisi semua solusi real dari a * x ** 2 + b * x + c == 0 (a bukan 0): dua,
        satu, atau tidak ada. Setiap solusi harus punya 9 digit yang benar, juga kalau b sangat besar. Untuk
        roots(1, 10 ** 9, 1), rumus sekolah menghasilkan 0.0 untuk salah satunya, karena mengurangkan dua
        angka yang hampir sama. Hitung dulu solusi yang tidak butuh pengurangan seperti itu. Yang satunya
        didapat darinya, karena x1 * x2 == c / a.
    Example / Contoh: roots(1, -3, 2)   -> [1.0, 2.0]      roots(1, 0, 1)   -> []
    """
    pass


def find_root(f, low, high, tolerance):
    """
    Exercise 2 / Soal 2: Higher or lower?
    EN: f has no jumps, and f(low) and f(high) have different signs, so somewhere between them f is 0. Halve
        the area again and again, and return a number that is at most `tolerance` away from such a place. If f
        is 0 at low or high, return that number. If both signs are the same, raise a ValueError. Never call f
        outside of low and high. Compare the signs, don't multiply the values: 1e-200 * 1e-200 is 0.0 for a
        computer.
    ID: f tidak punya lompatan, dan f(low) dan f(high) berbeda tanda, jadi di suatu tempat di antaranya f
        bernilai 0. Belah dua daerahnya berulang kali, dan kembalikan angka yang jaraknya paling jauh
        `tolerance` dari tempat itu. Kalau f bernilai 0 di low atau high, kembalikan angka itu. Kalau tandanya
        sama, hasilkan ValueError. Jangan pernah memanggil f di luar low dan high. Bandingkan tandanya, jangan
        kalikan nilainya: 1e-200 * 1e-200 adalah 0.0 bagi komputer.
    """
    pass


def newton(f, slope, start, tolerance):
    """
    Exercise 3 / Soal 3: Slide down the tangent.
    EN: Begin at x = start and repeat: new x = x - f(x) / slope(x). slope is the derivative of f. Stop as soon
        as a step is at most `tolerance` long, and return the new x. This usually needs only about 5 steps,
        but it can fail: if the slope is 0, or if there is no end after 50 steps, raise a ValueError.
    ID: Mulai dari x = start lalu ulangi: x baru = x - f(x) / slope(x). slope adalah turunan dari f. Berhenti
        begitu satu langkah panjangnya paling jauh `tolerance`, dan kembalikan x yang baru. Biasanya hanya
        butuh kira-kira 5 langkah, tapi bisa gagal: kalau kemiringannya 0, atau belum selesai setelah 50
        langkah, hasilkan ValueError.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def lowest(f, low, high, tolerance):
    """
    Exercise 4 / Soal 4: The bottom of the valley.
    EN: Between low and high, f only goes down until some place, and from there it only goes up. (This place
        can also be low or high.) Return a number that is at most `tolerance` away from it. You don't know the
        slope, so call f at two places inside: which side can't contain the bottom? At most 200 calls.
    ID: Di antara low dan high, f hanya turun sampai suatu tempat, lalu dari sana hanya naik. (Tempat ini bisa
        juga low atau high.) Kembalikan angka yang jaraknya paling jauh `tolerance` dari tempat itu. Kamu
        tidak tahu kemiringannya, jadi panggil f di dua tempat di dalamnya: sisi mana yang tidak mungkin
        berisi dasarnya? Maksimal 200 panggilan.
    """
    pass


def curve_through(points, x):
    """
    Exercise 5 / Soal 5: One curve through all points.
    EN: points is a list of tuples (x, y) with different x. Exactly one polynomial of the lowest possible
        degree goes through all of them. Return its value at the place x. Lagrange's idea: for every point,
        build a product that is 1 at this point and 0 at all others. Then add y * product for all points.
    ID: points adalah list berisi tuple (x, y) dengan x yang berbeda-beda. Tepat satu polinomial dengan
        derajat serendah mungkin melewati semuanya. Kembalikan nilainya di tempat x. Ide Lagrange: untuk
        setiap titik, buat hasil kali yang bernilai 1 di titik ini dan 0 di semua titik lain. Lalu jumlahkan y
        * hasil kali untuk semua titik.
    Example / Contoh: curve_through([(0, 0), (1, 1), (2, 4)], 3)   -> 9.0
    """
    pass


def simpson(f, low, high, parts):
    """
    Exercise 6 / Soal 6: The area under a curve.
    EN: Divide the way from low to high into `parts` equal parts of the width h. That gives parts + 1 places,
        and Simpson's rule is: h / 3 * (first + 4 * second + 2 * third + 4 * fourth + ... + 4 * second to last
        + last). Return this number. Call f at most parts + 1 times. If parts isn't an even number above 0,
        raise a ValueError.
    ID: Bagi jalan dari low ke high menjadi `parts` bagian yang sama dengan lebar h. Hasilnya parts + 1
        tempat, dan aturan Simpson adalah: h / 3 * (pertama + 4 * kedua + 2 * ketiga + 4 * keempat + ... + 4 *
        kedua dari belakang + terakhir). Kembalikan angka ini. Panggil f maksimal parts + 1 kali. Kalau parts
        bukan bilangan genap di atas 0, hasilkan ValueError.
    """
    pass


def settle(matrix, right, tolerance):
    """
    Exercise 7 / Soal 7: Guess, correct, repeat.
    EN: Solve a system of equations by repeating (Gauss-Seidel). Row i means: matrix[i][0] * x[0] +
        matrix[i][1] * x[1] + ... == right[i]. Begin with all x = 0.0. In one round, go through the rows and
        set x[i] so that row i is right, with the newest values of all other x. Stop after the first round in
        which no x changed by more than `tolerance`, and return the list x. If that hasn't happened after 1000
        rounds, raise a ValueError. matrix[i][i] is never 0.
    ID: Selesaikan sistem persamaan dengan mengulang (Gauss-Seidel). Baris i berarti: matrix[i][0] * x[0] +
        matrix[i][1] * x[1] + ... == right[i]. Mulai dengan semua x = 0.0. Dalam satu putaran, lewati semua
        baris dan atur x[i] supaya baris i benar, dengan nilai terbaru dari semua x lainnya. Berhenti setelah
        putaran pertama di mana tidak ada x yang berubah lebih dari `tolerance`, dan kembalikan list x. Kalau
        itu belum terjadi setelah 1000 putaran, hasilkan ValueError. matrix[i][i] tidak pernah 0.
    """
    pass


def runge_kutta(change, time, values, end, steps):
    """
    Exercise 8 / Soal 8: Predict the future in small steps.
    EN: values is a list of numbers that change all the time. change(time, values) returns a list: how fast
        each of them changes at that moment (per unit of time). Go from `time` to `end` in `steps` equal steps
        of the length h, and return the values at the end (floats). One step (Runge-Kutta) looks at four
        speeds:
            k1 = change(time, values)                          k2 = change(time + h / 2, values + h / 2 * k1)
            k3 = change(time + h / 2, values + h / 2 * k2)     k4 = change(time + h, values + h * k3)
            new values = values + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        The formulas are meant for every number in the lists. The lists that you receive must not change.
    ID: values adalah list berisi angka yang terus berubah. change(time, values) mengembalikan list: seberapa
        cepat masing-masing berubah saat itu (per satuan waktu). Berjalanlah dari `time` ke `end` dalam
        `steps` langkah yang sama panjang, yaitu h, dan kembalikan nilainya di akhir (float). Satu langkah
        (Runge-Kutta) melihat empat kecepatan, dengan rumus di atas. Rumusnya berlaku untuk setiap angka di
        dalam list. List yang kamu terima tidak boleh berubah.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def area(f, low, high, tolerance):
    """
    Exercise 9 / Soal 9 (Challenge): Work only where it is difficult.
    EN: Return the area under f from low to high with an error of about `tolerance`. Some curves are calm
        almost everywhere and have one sharp peak. Equal parts would need millions of calls, you get 20000.
        The idea: calculate the area once with simpson(f, low, high, 2), and once as the sum of both halves.
        If the two results differ by at most 15 * tolerance, the sum of the halves is good enough. If not,
        call area for each half, with half of the tolerance.
    ID: Kembalikan luas di bawah f dari low ke high dengan kesalahan kira-kira `tolerance`. Beberapa kurva
        tenang hampir di semua tempat dan punya satu puncak yang tajam. Bagian yang sama lebar butuh jutaan
        panggilan, kamu mendapat 20000. Idenya: hitung luasnya sekali dengan simpson(f, low, high, 2), dan
        sekali sebagai jumlah dari kedua paruhnya. Kalau kedua hasilnya berbeda maksimal 15 * tolerance,
        jumlah kedua paruhnya sudah cukup baik. Kalau tidak, panggil area untuk setiap paruh, dengan setengah
        dari tolerance-nya.
    """
    pass


def landing(speed, angle, drag):
    """
    Exercise 10 / Soal 10 (Challenge): Where does the ball come down?
    EN: A ball is thrown from the ground with `speed` (meters per second) and `angle` (degrees above the
        ground, more than 0). Two things change its velocity (vx, vy) per second: gravity, vy by -9.81, and
        the air, vx by -drag * v * vx and vy by -drag * v * vy. Here v is the speed at this moment,
        math.hypot(vx, vy). Return a tuple (distance, time) for the moment when it is back at the height 0.
        Both must be exact to 0.001. Use runge_kutta with small steps for the values [x, y, vx, vy]. The ball
        never lands exactly at the end of a step, so take care of the last one.
    ID: Sebuah bola dilempar dari tanah dengan `speed` (meter per detik) dan `angle` (derajat di atas tanah,
        lebih dari 0). Dua hal mengubah kecepatannya (vx, vy) per detik: gravitasi, vy sebesar -9.81, dan
        udara, vx sebesar -drag * v * vx dan vy sebesar -drag * v * vy. Di sini v adalah kelajuan saat itu,
        math.hypot(vx, vy). Kembalikan tuple (jarak, waktu) untuk saat bola kembali di ketinggian 0. Keduanya
        harus tepat sampai 0.001. Pakai runge_kutta dengan langkah kecil untuk nilai [x, y, vx, vy]. Bola
        tidak pernah mendarat tepat di akhir sebuah langkah, jadi perhatikan langkah terakhirnya.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def virus():
    """10000 people, one of them is ill. / 10000 orang, satu di antaranya sakit."""
    people, meets, days_ill = 10000, 0.35, 7

    def change(day, values):
        healthy, ill, _ = values
        new = meets * ill * healthy / people
        return [-new, new - ill / days_ill, ill / days_ill]

    values = [people - 1.0, 1.0, 0.0]
    print("day / hari   ill / sakit")
    for day in range(0, 121, 5):
        print(f"{day:>10}   {values[1]:>6.0f}  {'#' * round(values[1] / 50)}")
        values = runge_kutta(change, day, values, day + 5, 20)
    print(f"\nNever ill / Tidak pernah sakit: {values[0]:.0f}\nChange `meets` (0.2 = less contact) and watch the peak. / Ubah `meets` (0.2 = lebih jarang bertemu) dan lihat puncaknya.")


def ball():
    """The best angle isn't always 45 degrees. / Sudut terbaik tidak selalu 45 derajat."""
    for name, drag in (("no air / tanpa udara", 0), ("a football / bola sepak", 0.013), ("a shuttlecock / kok bulu tangkis", 0.2)):
        best = lowest(lambda angle: -landing(30, angle, drag)[0], 5, 85, 0.05)
        distance, time = landing(30, best, drag)
        print(f"{name:<34} {best:5.1f} degrees / derajat, {distance:5.1f} m, {time:4.1f} s   {'-' * round(distance / 2)}o")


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


class _Counted:
    """A function that counts its calls and knows where it may be called."""

    def __init__(self, f, low=-math.inf, high=math.inf):
        self.f, self.low, self.high, self.calls = f, low, high, 0

    def __deepcopy__(self, memo):
        return self

    def __call__(self, x):
        self.calls += 1
        if not self.low <= x <= self.high:
            raise ValueError(f"f was called at {x}, outside of {self.low} and {self.high}")
        return self.f(x)


def _raises(t, label, func, args, why):
    try:
        got = t.call(label, func, *args)
    except ValueError:
        return
    t.fail(label, f"expected a ValueError ({why}), got {got!r}")


def _near(t, label, got, expected, tolerance):
    t.ok(label, _is_number(got), f"expected a number, got {got!r}")
    if t.problem is None:
        t.ok(label, abs(got - expected) <= tolerance, f"expected {expected!r} (at most {tolerance} away), got {got!r}")


def _test_roots(t):
    for a, b, c, expected in ((1, -3, 2, [1.0, 2.0]), (1, 0, 1, []), (1, -4, 4, [2.0]), (2, -12, 18, [3.0]), (2, 0, -8, [-2.0, 2.0]), (-1, 1, 6, [-2.0, 3.0]), (1, 10 ** 9, 1, [-1e9, -1e-9]), (1, -10 ** 9, 1, [1e-9, 1e9]), (3, 6e8, 5, [-2e8, -8.333333333333334e-09]), (-2, 1e9, 3, [-3e-09, 5e8]), (1, 5, 0, [-5.0, 0.0]), (1, -5, 0, [0.0, 5.0]), (4, 0, 0, [0.0])):
        label = f"roots({a}, {b}, {c})"
        got = t.call(label, roots, a, b, c)
        t.ok(label, isinstance(got, list) and len(got) == len(expected) and all(_is_number(x) for x in got), f"expected {expected}, got {got!r}")
        t.ok(label, t.problem is not None or all(math.isclose(want, have, rel_tol=1e-9) for want, have in zip(expected, got)), f"expected {expected}, got {got!r}")
        if t.problem:
            return


def _test_root(t):
    for name, f, low, high, root, tolerance in (("x ** 2 - 2", lambda x: x * x - 2, 0, 2, math.sqrt(2), 1e-9), ("2 - x ** 2", lambda x: 2 - x * x, 0, 2, math.sqrt(2), 1e-9), ("cos(x) - x", lambda x: math.cos(x) - x, 0, 1, 0.7390851332151607, 1e-6), ("(x - 3) * 1e-200", lambda x: (x - 3) * 1e-200, 0, 10, 3, 1e-6), ("sqrt(x) - 1.5", lambda x: math.sqrt(x) - 1.5, 0, 100, 2.25, 1e-3),
                                                ("x - 1 from 1", lambda x: x - 1, 1, 5, 1, 1e-9), ("1 - x from 1", lambda x: 1 - x, 1, 5, 1, 1e-9), ("x - 5 to 5", lambda x: x - 5, 1, 5, 5, 1e-9), ("x ** 3 + 10", lambda x: x ** 3 + 10, -5, 5, -10 ** (1 / 3), 1e-7), ("x ** 3", lambda x: x ** 3, -1, 1, 0, 1e-3), ("x - 7.3, roughly", lambda x: x - 7.3, 0, 1000, 7.3, 0.5)):
        counted, label = _Counted(f, low, high), f"find_root(f, {low}, {high}, {tolerance})   (f is {name})"
        _near(t, label, t.call(label, find_root, counted, low, high, tolerance), root, tolerance)
        t.ok(label, counted.calls <= math.log2((high - low) / tolerance) + 6, f"you called f {counted.calls} times. Every call should halve the area")
    for name, f in (("x ** 2 + 1", lambda x: x * x + 1), ("-1 - x ** 2", lambda x: -1 - x * x)):
        _raises(t, f"find_root(f, -1, 2, 0.001)   (f is {name})", find_root, (f, -1, 2, 0.001), "the same sign at both ends")


def _test_newton(t):
    for name, f, slope, start, root, most in (("x ** 2 - 2", lambda x: x * x - 2, lambda x: 2 * x, 1, math.sqrt(2), 7), ("x ** 2 - 2", lambda x: x * x - 2, lambda x: 2 * x, -1, -math.sqrt(2), 7), ("cos(x) - x", lambda x: math.cos(x) - x, lambda x: -math.sin(x) - 1, 1, 0.7390851332151607, 7), ("e ** x - 5", lambda x: math.exp(x) - 5, math.exp, 0, math.log(5), 10), ("x - 4", lambda x: x - 4, lambda x: 1, 100, 4, 4),
                                              ("x ** 3", lambda x: x ** 3, lambda x: 3 * x * x, 1, 0, 51)):
        counted, label = _Counted(f), f"newton(f, slope, {start}, 1e-08)   (f is {name})"
        _near(t, label, t.call(label, newton, counted, slope, start, 1e-8), root, 1e-7)
        t.ok(label, counted.calls <= most, f"you called f {counted.calls} times, {most} are enough. Call it once per step")
    label = "newton(f, slope, 100, 60)   (f is x ** 2: the first step is 50 long)"
    _near(t, label, t.call(label, newton, lambda x: x * x, lambda x: 2 * x, 100, 60), 50, 1e-9)
    for name, f, slope, start, why in (("x ** 2 - 1", lambda x: x * x - 1, lambda x: 2 * x, 0, "the slope is 0"), ("x ** 3 - 2 * x + 2", lambda x: x ** 3 - 2 * x + 2, lambda x: 3 * x * x - 2, 0, "it jumps between 0 and 1 forever"), ("x ** 2 + 1", lambda x: x * x + 1, lambda x: 2 * x, 0.7, "there is no solution")):
        _raises(t, f"newton(f, slope, {start}, 1e-08)   (f is {name})", newton, (f, slope, start, 1e-8), why)


def _test_lowest(t):
    for name, f, low, high, bottom, tolerance in (("(x - 3) ** 2", lambda x: (x - 3) ** 2, 0, 10, 3, 1e-3), ("abs(x + 1)", lambda x: abs(x + 1), -5, 20, -1, 1e-6), ("x + 9 / x", lambda x: x + 9 / x, 0.1, 50, 3, 1e-3), ("x (only goes up)", lambda x: x, 2, 9, 2, 1e-4), ("-x (only goes down)", lambda x: -x, 2, 9, 9, 1e-4), ("e ** x - 5 * x", lambda x: math.exp(x) - 5 * x, 0, 5, math.log(5), 1e-3), ("(x - 700) ** 4", lambda x: (x - 700) ** 4, 0, 1000, 700, 0.1)):
        counted, label = _Counted(f, low, high), f"lowest(f, {low}, {high}, {tolerance})   (f is {name})"
        _near(t, label, t.call(label, lowest, counted, low, high, tolerance), bottom, tolerance)
        t.ok(label, counted.calls <= 200, f"you called f {counted.calls} times, 200 are enough")


def _test_curve(t):
    def cubic(x):
        return x ** 3 - 4 * x + 1
    for points, x, expected in (([(0, 0), (1, 1), (2, 4)], 3, 9.0), ([(1, 2), (3, 8)], 2, 5.0), ([(1, 2), (3, 8)], 5, 14.0), ([(4, 7)], 100, 7.0), ([(x, cubic(x)) for x in (-2, 0, 1, 5)], 3, cubic(3)), ([(x, cubic(x)) for x in (5, -2, 1, 0, 7, 2.5)], -1.5, cubic(-1.5)), ([(0, 5), (1, 5), (2, 5)], 1.7, 5.0), ([(0, 1), (2, 3), (5, -4)], 2, 3.0), ([(0, 0), (1, 1), (2, 0), (3, 1)], 1.5, 0.5)):
        t.case(f"curve_through({points}, {x})", curve_through, (points, x), expected)


def _test_simpson(t):
    for name, f, low, high, parts, expected in (("x ** 2", lambda x: x * x, 0, 3, 2, 9.0), ("x ** 3 - x", lambda x: x ** 3 - x, -1, 3, 2, 16.0), ("sin(x)", math.sin, 0, math.pi, 4, 2.0045597549844207), ("sin(x)", math.sin, 0, math.pi, 100, 2.000000010824504), ("x ** 4", lambda x: x ** 4, 0, 2, 2, 6.666666666666667), ("x ** 4", lambda x: x ** 4, 0, 2, 4, 6.416666666666667), ("7", lambda x: 7, 2, 2.5, 6, 3.5), ("x", lambda x: x, 3, 1, 2, -4.0)):
        counted, label = _Counted(f), f"simpson(f, {low}, {high}, {parts})   (f is {name})"
        t.case(label, simpson, (counted, low, high, parts), expected, 1e-8)
        t.ok(label, counted.calls <= parts + 1, f"you called f {counted.calls} times, {parts + 1} are enough")
    for parts in (3, 0, -2):
        _raises(t, f"simpson(f, 0, 1, {parts})", simpson, (math.sin, 0, 1, parts), "parts must be even and above 0")


def _test_settle(t):
    rod = 12
    chain = [[2.0 if i == j else -1.0 if abs(i - j) == 1 else 0.0 for j in range(rod)] for i in range(rod)]
    heat = [0.0] * (rod - 1) + [100.0]
    for name, matrix, right, tolerance, expected in (("", [[4, 1], [2, 5]], [9, 9], 1e-8, [2.0, 1.0]), ("", [[5]], [20], 1e-6, [4.0]), ("", [[10, 2, 1], [1, 5, 1], [2, 3, 10]], [7, -8, 6], 1e-9, None), ("", [[-3, 1], [1, -2]], [1, 3], 1e-9, [-1.0, -2.0]), ("a rod that is hot at one end", chain, heat, 1e-8, [100 * (i + 1) / (rod + 1) for i in range(rod)])):
        label = f"settle(matrix, right, {tolerance})   ({name})" if name else f"settle({matrix}, {right}, {tolerance})"
        got = t.call(label, settle, matrix, right, tolerance)
        t.ok(label, isinstance(got, list) and len(got) == len(right) and all(_is_number(x) for x in got), f"expected a list with {len(right)} numbers, got {got!r}")
        if t.problem:
            return
        for i, row in enumerate(matrix):
            left = sum(number * x for number, x in zip(row, got))
            t.ok(label, abs(left - right[i]) <= 50 * tolerance, f"row {i} should be {right[i]}, but with your x it is {left}")
        for want, have in zip(expected or got, got):
            t.ok(label, abs(want - have) <= 200 * tolerance, f"expected {want}, got {have}")
    t.case("settle([[4, 1], [2, 5]], [9, 9], 1)   (a rough answer: it stops after round 2)", settle, ([[4, 1], [2, 5]], [9, 9], 1), [2.025, 0.99], 1e-9)
    for matrix in ([[1, 3], [2, 1]], [[1, -1], [1, 1]]):
        _raises(t, f"settle({matrix}, [1, 5], 0.000001)", settle, (matrix, [1, 5], 1e-6), "these numbers never settle")


def _test_runge(t):
    for name, change, time, values, end, steps, expected in (("y' = y", lambda time, y: [y[0]], 0, [1.0], 1, 1, [2.7083333333333335]), ("y' = y", lambda time, y: [y[0]], 0, [1.0], 1, 10, [2.718279744135166]), ("y' = time ** 3", lambda time, y: [time ** 3], 1, [5.0], 3, 2, [25.0]), ("y' = time * y", lambda time, y: [time * y[0]], 0, [2.0], 1, 2, [3.29705540339152]),
                                                             ("a pendulum", lambda time, y: [y[1], -y[0]], 0, [1.0, 0.0], math.pi, 20, [-0.9999979199638998, -1.5798265875444084e-05]), ("nothing changes", lambda time, y: [0, 0, 0], 0, [3, 4, 5], 10, 5, [3.0, 4.0, 5.0]), ("backward in time", lambda time, y: [2 * time], 4, [16.0], 1, 3, [1.0])):
        t.case(f"runge_kutta(change, {time}, {values}, {end}, {steps})   ({name})", runge_kutta, (change, time, values, end, steps), expected, 1e-9)
    calls = []
    label = "runge_kutta(change, 0, [1.0], 1, 5)"
    t.call(label, runge_kutta, lambda time, y: calls.append(time) or [1.0], 0, [1.0], 1, 5)
    t.ok(label, len(calls) == 20, f"change should be called 4 times per step, 20 times in total, got {len(calls)}")


def _test_area(t):
    def peak(x):
        return 1 / (1e-8 + (x - 0.3) ** 2)
    for name, f, low, high, expected, tolerance in (("sin(x)", math.sin, 0, math.pi, 2.0, 1e-8), ("x ** 2", lambda x: x * x, 0, 3, 9.0, 1e-6), ("sqrt(x)", math.sqrt, 0, 1, 2 / 3, 1e-7), ("a peak at 0.3", peak, 0, 1, (math.atan(0.7e4) + math.atan(0.3e4)) * 1e4, 1e-3), ("e ** (-x * x)", lambda x: math.exp(-x * x), -6, 5, math.sqrt(math.pi), 1e-8), ("abs(x)", abs, -1, 2, 2.5, 1e-6)):
        counted, label = _Counted(f, low, high), f"area(f, {low}, {high}, {tolerance})   (f is {name})"
        _near(t, label, t.call(label, area, counted, low, high, tolerance), expected, 2 * tolerance)
        t.ok(label, counted.calls <= 20000, f"you called f {counted.calls} times, 20000 are enough")


def _test_landing(t):
    for speed, angle in ((10, 45), (30, 60), (20, 90), (5, 10), (0.05, 45)):
        turn, label = math.radians(angle), f"landing({speed}, {angle}, 0)"
        got = t.call(label, landing, speed, angle, 0)
        t.ok(label, isinstance(got, tuple) and len(got) == 2 and all(_is_number(x) for x in got), f"expected a tuple (distance, time), got {got!r}")
        if t.problem:
            return
        for word, have, want in zip(("distance", "time"), got, (speed ** 2 * math.sin(2 * turn) / 9.81, 2 * speed * math.sin(turn) / 9.81)):
            t.ok(label, abs(have - want) <= 0.001, f"the {word} should be {want:.4f}, got {have:.4f}")
    for speed, angle, drag, expected in ((30, 45, 0.013, (50.42241, 3.59939)), (30, 40, 0.2, (9.71282, 1.72804)), (60, 70, 0.005, (102.40267, 8.70194))):
        t.case(f"landing({speed}, {angle}, {drag})", landing, (speed, angle, drag), expected, 0.001)


if __name__ == "__main__":
    if "--virus" in sys.argv:
        virus()
        raise SystemExit
    if "--ball" in sys.argv:
        ball()
        raise SystemExit
    _check_all("Topic 57", [
        (roots, _test_roots, (), ()),
        (find_root, _test_root, (), ()),
        (newton, _test_newton, (), ()),
        (lowest, _test_lowest, (), ()),
        (curve_through, _test_curve, (), ()),
        (simpson, _test_simpson, (), ()),
        (settle, _test_settle, (), ()),
        (runge_kutta, _test_runge, (), ()),
        (area, _test_area, ("simpson",), ()),
        (landing, _test_landing, ("runge_kutta",), ()),
    ])
