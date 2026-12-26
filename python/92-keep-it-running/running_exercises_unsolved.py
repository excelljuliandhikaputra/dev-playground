"""
Topic 92 - Keep It Running Exercises (UNSOLVED)
Topik 92 - Latihan Menjaga Tetap Berjalan (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python running_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python running_exercises_solved.py --watch server.log
       Reads the log of a web server and shows how it is doing. Without a file name it invents a day with a
       problem in it.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python running_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python running_exercises_solved.py --watch server.log
       Membaca log sebuah web server dan menunjukkan keadaannya. Tanpa nama file, ia mengarang satu hari yang
       berisi masalah.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as running_exercises_solved.py. / Simpan jawabanmu sebagai running_exercises_solved.py.
"""

import random
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def downtime(percent, days):
    """
    Exercise 1 / Soal 1: What does "99.9 % online" mean?
    EN: A company promises that its service works percent of the time. Return for how many minutes it may be
        broken during these days without breaking the promise.
    ID: Sebuah perusahaan berjanji layanannya berfungsi selama percent persen dari waktu. Kembalikan berapa
        menit layanan itu boleh rusak selama days hari tanpa melanggar janjinya.
    Example / Contoh: downtime(99.9, 30)   -> 43.2
    """
    pass


def read_line(line):
    """
    Exercise 2 / Soal 2: One line of a log
    EN: A web server writes one line for every request: address, two names (often "-"),
        [day:hour:minute:second zone], "METHOD address-of-the-page protocol", status, size (or "-"), and how
        many seconds it took. Return a dictionary like in the example: status is an int, seconds a float, and
        path is the address of the page without the "?" and what follows it. If a line doesn't look exactly
        like this (logs contain half lines), return None.
    ID: Sebuah web server menulis satu baris untuk setiap permintaan: alamat, dua nama (sering "-"),
        [hari:jam:menit:detik zona], "METODE alamat-halaman protokol", status, ukuran (atau "-"), dan berapa
        detik lamanya. Kembalikan dictionary seperti di contoh: status berupa int, seconds berupa float, dan
        path adalah alamat halaman tanpa "?" dan yang mengikutinya. Kalau sebuah baris tidak persis seperti
        ini (log bisa berisi baris yang terpotong), kembalikan None.
    Example / Contoh: read_line('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu?day=5 HTTP/1.1" 200 512 0.034')
        -> {"time": "19:02:11", "method": "GET", "path": "/menu", "status": 200, "seconds": 0.034}
    """
    pass


def percentile(values, percent):
    """
    Exercise 3 / Soal 3: How long do the unlucky ones wait?
    EN: Return the smallest value from the list for which at least percent % of all values are smaller or
        equal. percent is a whole number from 1 to 100, and the list isn't sorted. With 95 this is the famous
        "p95": 95 of 100 visitors waited this long or shorter. Careful: 0.07 * 100 is a bit more than 7 on a
        computer, so calculate with whole numbers.
    ID: Kembalikan nilai terkecil dari list itu yang membuat paling sedikit percent % dari semua nilai lebih
        kecil atau sama dengannya. percent adalah bilangan bulat dari 1 sampai 100, dan list-nya tidak
        terurut. Dengan 95, inilah "p95" yang terkenal: 95 dari 100 pengunjung menunggu selama ini atau lebih
        singkat. Hati-hati: 0.07 * 100 sedikit lebih dari 7 di komputer, jadi hitung dengan bilangan bulat.
    Example / Contoh: percentile([30, 10, 40, 20], 50)   -> 20
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - PRACTICE
# ---------------------------------------------------------------------------

def per_minute(times):
    """
    Exercise 4 / Soal 4: Silence is also a signal
    EN: times are the times of all requests of one day as "HH:MM:SS", in any order. Return a list of (minute,
        number of requests) from the first to the last minute, for example ("19:02", 3). Minutes without any
        request must be in the list too, with 0: maybe the server was broken. No times: an empty list.
    ID: times adalah waktu semua permintaan dalam satu hari sebagai "HH:MM:SS", dalam urutan apa pun.
        Kembalikan list berisi (menit, jumlah permintaan) dari menit pertama sampai terakhir, misalnya
        ("19:02", 3). Menit tanpa permintaan juga harus ada di list, dengan 0: mungkin server-nya sedang
        rusak. Tanpa waktu sama sekali: list kosong.
    Example / Contoh: per_minute(["19:02:11", "19:00:59", "19:02:50"])   -> [("19:00", 1), ("19:01", 0), ("19:02", 2)]
    """
    pass


def same_problem(messages):
    """
    Exercise 5 / Soal 5: 5000 errors, or one error 5000 times?
    EN: Many messages differ only in a number or a name. First replace every text in double quotes, together
        with the quotes, by *. Then replace every word that contains a digit by # (a word is made of letters,
        digits, and _, so "10.5" becomes "#.#" and "a7f" becomes "#"). Return a list of (pattern, how often),
        the most frequent first; with the same number, in alphabetical order.
    ID: Banyak pesan hanya berbeda pada sebuah angka atau nama. Pertama ganti setiap teks dalam tanda kutip
        dua, beserta tanda kutipnya, dengan *. Lalu ganti setiap kata yang mengandung digit dengan # (sebuah
        kata terdiri dari huruf, digit, dan _, jadi "10.5" menjadi "#.#" dan "a7f" menjadi "#"). Kembalikan
        list berisi (pola, berapa kali), yang paling sering dulu; kalau jumlahnya sama, urut abjad.
    Example / Contoh: same_problem(['no user 17', 'no file "a1.txt"', 'no user 9'])
        -> [("no user #", 2), ("no file *", 1)]
    """
    pass


def alerts(values, limit, minutes):
    """
    Exercise 6 / Soal 6: An alarm that doesn't cry wolf
    EN: values has one number per minute, for example the share of errors. One bad minute shouldn't wake
        anybody up. The alarm begins in the minute in which the value is above limit for the minutes-th time
        in a row. It ends in the minute in which the value is NOT above limit for the minutes-th time in a
        row. Then it can begin again. Return a list of (begin, end) with the positions in the list; an alarm
        that is still on at the end has the end None.
    ID: values berisi satu angka per menit, misalnya persentase error. Satu menit yang buruk tidak perlu
        membangunkan siapa pun. Alarm mulai pada menit di mana nilainya berada di atas limit untuk ke-minutes
        kalinya berturut-turut. Alarm berakhir pada menit di mana nilainya TIDAK di atas limit untuk
        ke-minutes kalinya berturut-turut. Setelah itu ia bisa mulai lagi. Kembalikan list berisi (mulai,
        akhir) dengan posisi di list; alarm yang masih menyala di akhir punya akhir None.
    Example / Contoh: alerts([0, 9, 0, 9, 9, 9, 0, 9, 0, 0], 5, 2)   -> [(4, 9)]
    """
    pass


def chance_up(parts):
    """
    Exercise 7 / Soal 7: Chains and spare parts
    EN: A service needs all of its parts at the same time. A part is either a number, the chance that it works
        (0.99), or a list of numbers: several copies of the same part, and it's enough if one of them works.
        All of them break independently. Return the chance that the whole service works.
    ID: Sebuah layanan butuh semua bagiannya pada saat yang sama. Satu bagian bisa berupa angka, yaitu peluang
        ia berfungsi (0.99), atau list berisi angka: beberapa salinan dari bagian yang sama, dan cukup kalau
        salah satunya berfungsi. Semuanya rusak tanpa saling memengaruhi. Kembalikan peluang seluruh layanan
        itu berfungsi.
    Example / Contoh: chance_up([0.9, [0.8, 0.5]])   -> 0.81
    """
    pass


def suspect(requests, least):
    """
    Exercise 8 / Soal 8: What do the broken requests have in common?
    EN: requests is a list of dictionaries, all with the same keys, for example {"version": "2.1", "city":
        "Surabaya", "ok": False}. "ok" tells whether it worked. For every other key and every value of it,
        compare: the share of failed requests with this value, minus the share of failed requests without it.
        Return the (key, value) with the largest difference. Skip values with fewer than least requests
        (chance!), and values that all requests have (nothing to compare with). If nothing is left: None.
        There are no ties.
    ID: requests adalah list berisi dictionary, semuanya dengan key yang sama, misalnya {"version": "2.1",
        "city": "Surabaya", "ok": False}. "ok" memberi tahu apakah permintaan itu berhasil. Untuk setiap key
        lain dan setiap nilainya, bandingkan: bagian permintaan yang gagal dengan nilai ini, dikurangi bagian
        permintaan yang gagal tanpa nilai ini. Kembalikan (key, nilai) dengan selisih terbesar. Lewati nilai
        dengan kurang dari least permintaan (kebetulan!), dan nilai yang dimiliki semua permintaan (tidak ada
        pembandingnya). Kalau tidak ada yang tersisa: None. Tidak ada yang seri.
    Example / Contoh: suspect([{"v": 1, "ok": True}, {"v": 1, "ok": True}, {"v": 2, "ok": False}], 1)   -> ("v", 2)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def own_time(spans):
    """
    Exercise 9 / Soal 9: Who is the slow one? (challenge / tantangan)
    EN: A trace shows what happened during one request. Every span is (name, parent, start, end) in
        milliseconds; parent is the name of the span that started it, or None. Return {name: own time} in the
        order of the list: how long a span worked itself, that is its length minus the time during which at
        least one of its direct children was running. Children can run at the same time (count this time only
        once), and a child can go on after its parent has ended (only the part inside the parent counts).
    ID: Sebuah trace menunjukkan apa yang terjadi selama satu permintaan. Setiap span adalah (nama, induk,
        mulai, akhir) dalam milidetik; induk adalah nama span yang memulainya, atau None. Kembalikan {nama:
        waktu sendiri} sesuai urutan list: berapa lama sebuah span bekerja sendiri, yaitu panjangnya dikurangi
        waktu saat paling sedikit satu anak langsungnya sedang berjalan. Anak-anak bisa berjalan bersamaan
        (hitung waktu itu sekali saja), dan seorang anak bisa terus berjalan setelah induknya selesai (hanya
        bagian di dalam induk yang dihitung).
    Example / Contoh: own_time([("page", None, 0, 100), ("login", "page", 10, 40), ("menu", "page", 30, 60)])
        -> {"page": 50, "login": 30, "menu": 30}
    """
    pass


def breaker(requests, limit, pause):
    """
    Exercise 10 / Soal 10: Stop asking (challenge / tantangan)
    EN: If a server is ill, thousands of repeated questions make it worse. A circuit breaker is like a fuse.
        requests is a list of (time in seconds, whether the server would answer), in the order of time. Return
        a list with one word for each: Normally every request is sent: "ok" or "failed". After limit failures
        in a row, the breaker opens at the time of the last one. While it is open, requests are "blocked":
        they aren't sent, so we don't know what the server would have said. The first request at least pause
        seconds after opening is sent as a test. If it is "ok", everything is normal again, and the counting
        starts at 0. If it is "failed", the breaker opens again at this time.
    ID: Kalau sebuah server sedang sakit, ribuan pertanyaan berulang membuatnya makin parah. Circuit breaker
        mirip sekring. requests adalah list berisi (waktu dalam detik, apakah server akan menjawab), sesuai
        urutan waktu. Kembalikan list berisi satu kata untuk masing-masing: Biasanya setiap permintaan
        dikirim: "ok" atau "failed". Setelah limit kegagalan berturut-turut, breaker terbuka pada waktu
        kegagalan terakhir. Selama terbuka, permintaan menjadi "blocked": tidak dikirim, jadi kita tidak tahu
        apa jawaban server-nya. Permintaan pertama yang datang paling sedikit pause detik setelah terbuka
        dikirim sebagai percobaan. Kalau hasilnya "ok", semuanya normal lagi, dan hitungannya mulai dari 0.
        Kalau "failed", breaker terbuka lagi pada waktu itu.
    Example / Contoh: breaker([(0, False), (1, False), (2, True), (11, True), (12, True)], 2, 10)
        -> ["failed", "failed", "blocked", "ok", "ok"]
    """
    pass


# ---------------------------------------------------------------------------
# DEMO: python running_exercises_solved.py --watch [FILE]
# ---------------------------------------------------------------------------

def _invent():
    dice = random.Random(92)
    lines = []
    for minute in range(19 * 60, 19 * 60 + 25):
        ill = 19 * 60 + 9 <= minute < 19 * 60 + 17
        for _ in range(0 if minute == 19 * 60 + 13 else dice.randint(6, 14)):
            path = dice.choice(["/menu", "/menu?day=5", "/order", "/login"])
            broken = ill and path == "/order" and dice.random() < 0.9
            seconds = dice.uniform(2, 5) if broken else dice.uniform(0.02, 0.2)
            lines.append(f'10.0.0.{dice.randint(1, 99)} - - [26/Dec/2026:{minute // 60}:{minute % 60:02}:{dice.randint(0, 59):02} +0700] "GET {path} HTTP/1.1" {500 if broken else 200} 512 {seconds:.3f}')
    return lines


def _show_log(lines):
    requests = [request for request in map(read_line, lines) if request]
    print(f"{len(lines)} lines, {len(lines) - len(requests)} unreadable / {len(lines)} baris, {len(lines) - len(requests)} tidak terbaca")
    if not requests:
        return
    times = [request["seconds"] for request in requests]
    print("waiting time / waktu tunggu: " + ", ".join(f"p{p} {percentile(times, p):.3f} s" for p in (50, 95, 99)))
    minutes = per_minute([request["time"] for request in requests])
    shares = []
    print("\nEach # is one request, each ! a failed one. / Setiap # adalah satu permintaan, setiap ! satu yang gagal.")
    for minute, number in minutes[-120:]:
        failed = sum(request["status"] >= 500 for request in requests if request["time"].startswith(minute))
        shares.append(100 * failed / number if number else 100)
        print(f"  {minute} {'!' * min(failed, 60)}{'#' * min(number - failed, 60)}")
    for begin, end in alerts(shares, 10, 3):
        until = minutes[-120:][end][0] if end is not None else "now / sekarang"
        print(f"\nALARM from {minutes[-120:][begin][0]} until {until} (more than 10 % failed) / ALARM (lebih dari 10 % gagal)")
    guess = suspect([{"path": request["path"], "method": request["method"], "ok": request["status"] < 500} for request in requests], 10)
    if guess and any(request["status"] >= 500 for request in requests):
        print(f"Look here first / Lihat ini dulu: {guess[0]} = {guess[1]}")


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah di bawah garis ini
# ---------------------------------------------------------------------------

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


def _test_downtime(t):
    for percent, days, expected in ((99.9, 30, 43.2), (99, 7, 100.8), (100, 365, 0), (99.99, 365, 52.56), (0, 1, 1440)):
        t.case(f"downtime({percent}, {days})", downtime, (percent, days), expected)


def _test_line(t):
    for line, expected in [('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu?day=5 HTTP/1.1" 200 512 0.034', {'time': '19:02:11', 'method': 'GET', 'path': '/menu', 'status': 200, 'seconds': 0.034}), ('203.0.113.9 - budi [26/Dec/2026:00:00:00 +0700] "POST /order HTTP/1.1" 500 - 12.5', {'time': '00:00:00', 'method': 'POST', 'path': '/order', 'status': 500, 'seconds': 12.5}), ('2001:db8::1 - - [26/Dec/2026:23:59:59 +0700] "DELETE /a/b-c.html?x=1?y=/z HTTP/1.1" 404 0 3', {'time': '23:59:59', 'method': 'DELETE', 'path': '/a/b-c.html', 'status': 404, 'seconds': 3.0}), ('h.example - - [26/Dec/2026:07:08:09 +0700] "GET / HTTP/1.1" 304 - 0.0', {'time': '07:08:09', 'method': 'GET', 'path': '/', 'status': 304, 'seconds': 0.0}), ('', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.1" 200 512', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.1" 2x0 512 0.034', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] GET /menu HTTP/1.1" 200 512 0.034', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.1" 200 -5 0.034', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.1" 200 512 0.034 extra', None), ('10.0.0.7 - - [] "GET /menu HTTP/1.1" 200 512 0.034', None), ('error 10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.1" 200 512 0.034', None), ('10.0.0.7 - - [26/Dec/2026:19:02:11 +0700] "GET /menu HTTP/1.1" 200 512 fast', None)]:
        t.case(f"read_line({line!r})", read_line, (line,), expected)


def _test_percentile(t):
    for values, percent, expected in [([30, 10, 40, 20], 50, 20), ([30, 10, 40, 20], 51, 30), ([30, 10, 40, 20], 100, 40), ([30, 10, 40, 20], 1, 10), ([7], 95, 7), ([5, 5, 5, 900], 75, 5), ([5, 5, 5, 900], 76, 900), ([53, 73, 75, 42, 81, 23, 95, 74, 37, 51, 20, 41, 10, 88, 30, 64, 67, 34, 86, 5, 77, 61, 85, 80, 92, 57, 62, 76, 90, 47, 19, 36, 33, 98, 83, 84, 94, 63, 40, 56, 69, 45, 66, 39, 8, 28, 16, 2, 72, 32, 25, 4, 68, 93, 46, 13, 3, 52, 89, 96, 26, 70, 59, 97, 12, 54, 29, 27, 38, 14, 50, 9, 91, 17, 15, 7, 31, 82, 21, 55, 58, 22, 49, 6, 99, 71, 43, 11, 78, 100, 65, 44, 1, 87, 24, 18, 35, 48, 79, 60], 7, 7), ([53, 73, 75, 42, 81, 23, 95, 74, 37, 51, 20, 41, 10, 88, 30, 64, 67, 34, 86, 5, 77, 61, 85, 80, 92, 57, 62, 76, 90, 47, 19, 36, 33, 98, 83, 84, 94, 63, 40, 56, 69, 45, 66, 39, 8, 28, 16, 2, 72, 32, 25, 4, 68, 93, 46, 13, 3, 52, 89, 96, 26, 70, 59, 97, 12, 54, 29, 27, 38, 14, 50, 9, 91, 17, 15, 7, 31, 82, 21, 55, 58, 22, 49, 6, 99, 71, 43, 11, 78, 100, 65, 44, 1, 87, 24, 18, 35, 48, 79, 60], 95, 95), ([53, 73, 75, 42, 81, 23, 95, 74, 37, 51, 20, 41, 10, 88, 30, 64, 67, 34, 86, 5, 77, 61, 85, 80, 92, 57, 62, 76, 90, 47, 19, 36, 33, 98, 83, 84, 94, 63, 40, 56, 69, 45, 66, 39, 8, 28, 16, 2, 72, 32, 25, 4, 68, 93, 46, 13, 3, 52, 89, 96, 26, 70, 59, 97, 12, 54, 29, 27, 38, 14, 50, 9, 91, 17, 15, 7, 31, 82, 21, 55, 58, 22, 49, 6, 99, 71, 43, 11, 78, 100, 65, 44, 1, 87, 24, 18, 35, 48, 79, 60], 29, 29), ([53, 73, 75, 42, 81, 23, 95, 74, 37, 51, 20, 41, 10, 88, 30, 64, 67, 34, 86, 5, 77, 61, 85, 80, 92, 57, 62, 76, 90, 47, 19, 36, 33, 98, 83, 84, 94, 63, 40, 56, 69, 45, 66, 39, 8, 28, 16, 2, 72, 32, 25, 4, 68, 93, 46, 13, 3, 52, 89, 96, 26, 70, 59, 97, 12, 54, 29, 27, 38, 14, 50, 9, 91, 17, 15, 7, 31, 82, 21, 55, 58, 22, 49, 6, 99, 71, 43, 11, 78, 100, 65, 44, 1, 87, 24, 18, 35, 48, 79, 60], 14, 14), ([0.2, 0.1, 3.5, 0.4, 0.1], 90, 3.5), ([3, 1, 2], 33, 1), ([3, 1, 2], 34, 2)]:
        t.case(f"percentile({values}, {percent})", percentile, (values, percent), expected)
    t.case("percentile(list(range(300, 0, -1)), 95)", percentile, (list(range(300, 0, -1)), 95), 285)


def _test_minute(t):
    for times, expected in [(['19:02:11', '19:00:59', '19:02:50'], [('19:00', 1), ('19:01', 0), ('19:02', 2)]), ([], []), (['08:59:59', '09:01:00', '08:58:00', '09:01:59'], [('08:58', 1), ('08:59', 1), ('09:00', 0), ('09:01', 2)]), (['00:00:00'], [('00:00', 1)]), (['23:59:01', '23:57:59'], [('23:57', 1), ('23:58', 0), ('23:59', 1)]), (['09:58:00', '10:02:30', '10:00:00'], [('09:58', 1), ('09:59', 0), ('10:00', 1), ('10:01', 0), ('10:02', 1)])]:
        t.case(f"per_minute({times})", per_minute, (times,), expected)


def _test_same(t):
    for messages, expected in [(['no user 17', 'no file "a1.txt"', 'no user 9'], [('no user #', 2), ('no file *', 1)]), (['took 10.5s', 'took 3s', 'took 11.25s', 'disk full', 'cpu hot'], [('took #.#', 2), ('cpu hot', 1), ('disk full', 1), ('took #', 1)]), (['b 1', 'a 2', 'c "x" "y 2"', 'c "q" ""'], [('c * *', 2), ('a #', 1), ('b #', 1)]), (['id a7f_2 at 10.0.0.7:80', 'id 9 at 10.0.0.9:443', 'Id 9 at 1.1.1.1:1'], [('id # at #.#.#.#:#', 2), ('Id # at #.#.#.#:#', 1)]), ([], []), (['timeout "db 1" after 30', 'timeout "" after 5', 'timeout db after 5'], [('timeout * after #', 2), ('timeout db after #', 1)])]:
        t.case(f"same_problem({messages})", same_problem, (messages,), expected)


def _test_alerts(t):
    for values, limit, minutes, expected in [([0, 9, 0, 9, 9, 9, 0, 9, 0, 0], 5, 2, [(4, 9)]), ([9, 9, 9], 5, 3, [(2, None)]), ([9, 9], 5, 3, []), ([5, 5, 5, 6], 5, 1, [(3, None)]), ([9, 0, 9, 0, 9], 5, 1, [(0, 1), (2, 3), (4, None)]), ([], 5, 2, []), ([9, 9, 9, 0, 0, 9, 0, 0, 0, 9, 9, 9, 9], 5, 3, [(2, 8), (11, None)]), ([2, 2, 9, 9, 2, 5, 1, 6, 1, 9, 1, 6, 1, 9, 5, 9, 5, 9, 2, 6, 6, 5], 5, 2, [(3, 5), (20, None)]), ([5, 2, 1, 5, 9, 9, 9, 9, 2, 2, 9, 9, 9, 9, 2, 1, 9, 9, 9, 5, 9, 9], 5, 2, [(5, 9), (11, 15), (17, None)]), ([2, 5, 2, 2, 1, 2, 2, 1, 2, 9, 5, 9, 9, 9, 2, 1, 9, 9, 9, 9, 2, 1], 5, 3, [(13, None)])]:
        t.case(f"alerts({values}, {limit}, {minutes})", alerts, (values, limit, minutes), expected)


def _test_chance(t):
    for parts, expected in [([0.9, [0.8, 0.5]], 0.81), ([0.99, 0.99, 0.99], 0.970299), ([[0.9, 0.9, 0.9]], 0.999), ([1, [0.5, 0], 0.5], 0.25), ([[0.7]], 0.7), ([], 1.0), ([0.95, [0.6, 0.7], [0.5, 0.5, 0.5]], 0.7315), ([0.9, 0], 0.0)]:
        t.case(f"chance_up({parts})", chance_up, (parts,), expected)


def _test_suspect(t):
    for keys, rows, least, expected in [(('v', 'ok'), [(1, True), (1, True), (2, False)], 1, ('v', 2)), (('version', 'city', 'device', 'ok'), [('2.0', 'Surabaya', 'phone', True), ('2.0', 'Surabaya', 'phone', False), ('2.1', 'Kediri', 'laptop', False), ('2.0', 'Malang', 'phone', True), ('2.0', 'Malang', 'laptop', True), ('2.1', 'Malang', 'phone', False), ('2.1', 'Kediri', 'phone', False), ('2.0', 'Surabaya', 'phone', True), ('2.0', 'Surabaya', 'phone', True), ('2.0', 'Malang', 'phone', True), ('2.1', 'Kediri', 'phone', False), ('2.0', 'Surabaya', 'phone', True), ('2.0', 'Surabaya', 'laptop', True), ('2.0', 'Surabaya', 'laptop', False), ('2.1', 'Malang', 'laptop', False), ('2.0', 'Kediri', 'phone', True), ('2.0', 'Malang', 'phone', True), ('2.1', 'Malang', 'phone', True), ('2.1', 'Surabaya', 'phone', False), ('2.0', 'Malang', 'laptop', True), ('2.1', 'Malang', 'laptop', False), ('2.1', 'Malang', 'laptop', False), ('2.1', 'Malang', 'laptop', False), ('2.1', 'Surabaya', 'laptop', False)], 3, ('version', '2.1')), (('version', 'city', 'device', 'ok'), [('2.1', 'Kediri', 'phone', False), ('2.1', 'Kediri', 'phone', True), ('2.0', 'Malang', 'laptop', True), ('2.1', 'Surabaya', 'laptop', False), ('2.1', 'Malang', 'phone', True), ('2.1', 'Kediri', 'phone', False), ('2.0', 'Malang', 'phone', False), ('2.0', 'Malang', 'phone', False), ('2.1', 'Surabaya', 'phone', True), ('2.1', 'Kediri', 'laptop', False), ('2.0', 'Kediri', 'laptop', False), ('2.1', 'Surabaya', 'laptop', True), ('2.0', 'Kediri', 'phone', False), ('2.0', 'Malang', 'phone', True), ('2.1', 'Surabaya', 'laptop', True), ('2.1', 'Malang', 'phone', True), ('2.0', 'Kediri', 'laptop', False), ('2.0', 'Kediri', 'laptop', True), ('2.0', 'Kediri', 'phone', False), ('2.0', 'Malang', 'phone', True), ('2.0', 'Malang', 'phone', True), ('2.1', 'Surabaya', 'phone', True), ('2.1', 'Malang', 'laptop', False), ('2.1', 'Malang', 'laptop', True)], 3, ('city', 'Kediri')), (('version', 'city', 'device', 'ok'), [('2.0', 'Kediri', 'phone', True), ('2.0', 'Malang', 'laptop', True), ('2.1', 'Kediri', 'phone', False), ('2.0', 'Kediri', 'laptop', True), ('2.0', 'Surabaya', 'phone', False), ('2.0', 'Kediri', 'laptop', True), ('2.0', 'Malang', 'laptop', True), ('2.0', 'Malang', 'phone', False), ('2.0', 'Malang', 'phone', False), ('2.0', 'Kediri', 'laptop', True), ('2.0', 'Malang', 'phone', True), ('2.1', 'Surabaya', 'laptop', True), ('2.0', 'Kediri', 'phone', False), ('2.1', 'Kediri', 'laptop', True), ('2.1', 'Kediri', 'phone', True), ('2.0', 'Kediri', 'laptop', True), ('2.0', 'Surabaya', 'phone', False), ('2.0', 'Malang', 'laptop', True), ('2.0', 'Surabaya', 'laptop', True), ('2.1', 'Kediri', 'laptop', True)], 4, ('device', 'phone')), (('ok', 'city'), [(False, 'Kediri'), (False, 'Malang'), (True, 'Malang'), (True, 'Malang'), (True, 'Surabaya'), (True, 'Surabaya')], 2, ('city', 'Malang')), (('a', 'ok'), [], 1, None), (('app', 'ok'), [('a', False), ('a', True)], 1, None), (('a', 'ok'), [('x', True), ('y', False)], 2, None), (('a', 'b', 'ok'), [('x', 'p', True), ('x', 'q', True), ('x', 'q', True), ('y', 'q', True), ('y', 'p', False), ('x', 'p', True)], 2, ('a', 'y')), (('version', 'city', 'ok'), [('2.1', 'Kediri', False), ('2.1', 'Kediri', False), ('2.1', 'Malang', False), ('2.1', 'Malang', False), ('2.1', 'Malang', False), ('2.1', 'Malang', False), ('2.1', 'Malang', False), ('2.1', 'Malang', False), ('2.1', 'Malang', True), ('2.1', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True), ('2.0', 'Malang', True)], 2, ('version', '2.1')), (('device', 'ok'), [('phone', False), ('phone', False), ('phone', False), ('phone', False), ('phone', False), ('phone', False), ('phone', False), ('phone', False), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('phone', True), ('laptop', False), ('laptop', False), ('laptop', False), ('laptop', True)], 3, ('device', 'laptop'))]:
        requests = [dict(zip(keys, row)) for row in rows]
        t.case(f"suspect({requests}, {least})", suspect, (requests, least), expected)


def _test_own(t):
    for spans, expected in [([('page', None, 0, 100), ('login', 'page', 10, 40), ('menu', 'page', 30, 60)], {'page': 50, 'login': 30, 'menu': 30}), ([('a', None, 5, 50), ('b', 'a', 10, 30), ('c', 'b', 12, 20), ('d', 'a', 30, 70)], {'a': 5, 'b': 12, 'c': 8, 'd': 40}), ([('x', None, 0, 10)], {'x': 10}), ([('p', None, 0, 100), ('k1', 'p', 10, 90), ('k2', 'p', 20, 30), ('k3', 'p', 85, 95), ('k4', 'p', 40, 50), ('k5', 'p', 0, 5)], {'p': 10, 'k1': 80, 'k2': 10, 'k3': 10, 'k4': 10, 'k5': 5}), ([('late', 'p', 120, 150), ('p', None, 20, 100), ('early', 'p', 0, 30), ('z', 'late', 120, 150)], {'late': 0, 'p': 70, 'early': 30, 'z': 30}), ([('r', None, 0, 60), ('s', 'r', 0, 20), ('t', 'r', 20, 40), ('u', 't', 20, 40)], {'r': 20, 's': 20, 't': 0, 'u': 20})]:
        t.case(f"own_time({spans})", own_time, (spans,), expected)


def _test_breaker(t):
    for requests, limit, pause, expected in [([(0, False), (1, False), (2, True), (11, True), (12, True)], 2, 10, ['failed', 'failed', 'blocked', 'ok', 'ok']), ([(0, False), (1, True), (2, False), (3, False), (4, True)], 2, 5, ['failed', 'ok', 'failed', 'failed', 'blocked']), ([(0, False), (1, False), (6, False), (7, True), (10, True), (11, False), (12, True), (13, False), (14, False), (15, True)], 2, 5, ['failed', 'failed', 'failed', 'blocked', 'blocked', 'failed', 'blocked', 'blocked', 'blocked', 'blocked']), ([(0, False), (3, True), (4, True)], 1, 3, ['failed', 'ok', 'ok']), ([], 2, 5, []), ([(0, False), (1, False), (2, False), (12, True), (13, False), (14, False), (15, False), (16, True)], 3, 10, ['failed', 'failed', 'failed', 'ok', 'failed', 'failed', 'failed', 'blocked']), ([(1, False), (2, True), (3, True), (4, True), (7, True), (9, False), (12, False), (13, False), (16, True), (17, True), (20, True), (23, False), (25, False), (26, False), (28, False), (31, False), (32, True), (35, True), (37, True), (39, False), (42, True), (43, True)], 2, 5, ['failed', 'ok', 'ok', 'ok', 'ok', 'failed', 'failed', 'blocked', 'blocked', 'ok', 'ok', 'failed', 'failed', 'blocked', 'blocked', 'failed', 'blocked', 'blocked', 'ok', 'failed', 'ok', 'ok']), ([(2, False), (5, False), (7, True), (9, True), (11, False), (14, True), (17, True), (20, False), (22, False), (24, True), (26, True), (27, False), (29, True), (30, True), (33, True), (34, False), (35, True), (38, True), (41, True), (42, False), (43, False), (46, True)], 3, 4, ['failed', 'failed', 'ok', 'ok', 'failed', 'ok', 'ok', 'failed', 'failed', 'ok', 'ok', 'failed', 'ok', 'ok', 'ok', 'failed', 'ok', 'ok', 'ok', 'failed', 'failed', 'ok']), ([(3, True), (4, True), (6, True), (9, False), (12, False), (14, False), (17, False), (19, True), (22, False), (24, False), (25, True), (28, True), (30, True), (33, False), (36, False), (38, False), (39, False), (40, False), (42, False), (43, False), (46, False), (49, True)], 1, 6, ['ok', 'ok', 'ok', 'failed', 'blocked', 'blocked', 'failed', 'blocked', 'blocked', 'failed', 'blocked', 'blocked', 'ok', 'failed', 'blocked', 'blocked', 'failed', 'blocked', 'blocked', 'blocked', 'failed', 'blocked'])]:
        t.case(f"breaker({requests}, {limit}, {pause})", breaker, (requests, limit, pause), expected)


if __name__ == "__main__":
    if "--watch" in sys.argv:
        file = sys.argv[sys.argv.index("--watch") + 1:]
        if file and not Path(file[0]).is_file():
            print(f"There is no file {file[0]}. / Tidak ada file {file[0]}.")
        else:
            _show_log(Path(file[0]).read_text(encoding="utf-8", errors="replace").splitlines() if file else _invent())
        raise SystemExit
    _check_all("Topic 92", [
        (downtime, _test_downtime, (), ()),
        (read_line, _test_line, (), ()),
        (percentile, _test_percentile, (), ()),
        (per_minute, _test_minute, (), ()),
        (same_problem, _test_same, (), ()),
        (alerts, _test_alerts, (), ()),
        (chance_up, _test_chance, (), ()),
        (suspect, _test_suspect, (), ()),
        (own_time, _test_own, (), ()),
        (breaker, _test_breaker, (), ()),
    ])
