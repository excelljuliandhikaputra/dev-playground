"""
Topic 82 - Time Is Complicated Exercises (UNSOLVED)
Topik 82 - Latihan Waktu Itu Rumit (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python time_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python time_exercises_solved.py --born 2005-03-14
       Write your own birthday. Your functions tell you the weekday, the weton, and on which day you will be
       10,000 days old. Nothing is saved.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python time_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python time_exercises_solved.py --born 2005-03-14
       Tulis tanggal lahirmu sendiri. Fungsi buatanmu memberi tahu harinya, wetonnya, dan kapan umurmu tepat
       10.000 hari. Tidak ada yang disimpan.

Rules / Aturan:
    - Only use the standard library, but not the module calendar. / Hanya pakai library standar, tapi bukan
      modul calendar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as time_exercises_solved.py. / Simpan jawabanmu sebagai time_exercises_solved.py.
"""

import sys
from datetime import date, datetime, timedelta, timezone

DAYS = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
MARKET_DAYS = ["Legi", "Pahing", "Pon", "Wage", "Kliwon"]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def month_length(year, month):
    """
    Exercise 1 / Soal 1: Thirty days has September.
    EN: How many days does this month have? April, June, September, and November have 30. February has 28, but
        29 in a leap year. A year is a leap year if it can be divided by 4, but not if it can be divided by
        100, except if it can be divided by 400.
    ID: Ada berapa hari di bulan ini? April, Juni, September, dan November punya 30. Februari punya 28, tapi
        29 di tahun kabisat. Sebuah tahun adalah kabisat kalau habis dibagi 4, tapi tidak kalau habis dibagi
        100, kecuali kalau habis dibagi 400.
    Example / Contoh: month_length(2024, 2)   -> 29,   month_length(1900, 2)   -> 28
    """
    pass


def time_ago(seconds):
    """
    Exercise 2 / Soal 2: "Posted 3 hours ago".
    EN: Turn a number of seconds into a text, as apps do. Less than 60 seconds: "just now". Otherwise take the
        largest unit that fits at least once: minute, hour (60 minutes), day (24 hours), week (7 days), month
        (30 days), year (365 days). Cut off the rest, don't round up. Write "1 hour ago", but "2 hours ago".
    ID: Ubah jumlah detik menjadi teks, seperti di aplikasi. Kurang dari 60 detik: "just now". Selain itu
        ambil satuan terbesar yang muat minimal sekali: minute, hour (60 menit), day (24 jam), week (7 hari),
        month (30 hari), year (365 hari). Buang sisanya, jangan dibulatkan ke atas. Tulis "1 hour ago", tapi
        "2 hours ago".
    Example / Contoh: time_ago(7300)   -> "2 hours ago",   time_ago(100)   -> "1 minute ago"
    """
    pass


def age(born, today):
    """
    Exercise 3 / Soal 3: How old are you?
    EN: born and today are dates. Return the age in whole years on that day. On the birthday itself you are
        already one year older. A person born on 29 February becomes older on 1 March if the year has no 29
        February.
    ID: born dan today adalah date. Kembalikan umurnya dalam tahun penuh pada hari itu. Tepat di hari ulang
        tahun, umurnya sudah bertambah satu. Orang yang lahir 29 Februari bertambah umurnya pada 1 Maret kalau
        tahun itu tidak punya 29 Februari.
    Example / Contoh: age(date(2005, 3, 14), date(2026, 3, 13))   -> 20
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def day_number(year, month, day):
    """
    Exercise 4 / Soal 4: Every day gets a number.
    EN: 1 January of the year 1 is day 1, 2 January is day 2, and so on, always with the leap years from
        Exercise 1. Return the number of the given day. Don't use the module datetime here: this is how it
        works inside.
    ID: 1 Januari tahun 1 adalah hari ke-1, 2 Januari hari ke-2, dan seterusnya, selalu dengan tahun kabisat
        dari Soal 1. Kembalikan nomor dari hari yang diberikan. Jangan pakai modul datetime di sini: beginilah
        cara kerjanya di dalam.
    Example / Contoh: day_number(1, 2, 1)   -> 32,   day_number(2000, 1, 1)   -> 730120
    """
    pass


def weton(day):
    """
    Exercise 5 / Soal 5: Two calendars at once.
    EN: The Javanese calendar combines the 7 days of the week with 5 market days: Legi, Pahing, Pon, Wage,
        Kliwon, and then Legi again. Both go on by one every day. 17 August 1945 was a Jumat Legi. day is a
        date, also before 1945. Return the text "day market day" with the names from the lists DAYS and
        MARKET_DAYS at the top of this file.
    ID: Kalender Jawa menggabungkan 7 hari dalam seminggu dengan 5 hari pasaran: Legi, Pahing, Pon, Wage,
        Kliwon, lalu Legi lagi. Keduanya maju satu setiap hari. 17 Agustus 1945 adalah Jumat Legi. day adalah
        date, juga sebelum 1945. Kembalikan teks "hari pasaran" dengan nama dari list DAYS dan MARKET_DAYS di
        bagian atas file ini.
    Example / Contoh: weton(date(1945, 8, 18))   -> "Sabtu Pahing"
    """
    pass


def add_months(day, months):
    """
    Exercise 6 / Soal 6: "One month later" is not 30 days later.
    EN: Return the date `months` months later, with the same day of the month. If that month is too short,
        take its last day. months can be larger than 12, and it can be negative.
    ID: Kembalikan tanggal `months` bulan kemudian, dengan tanggal yang sama. Kalau bulan itu terlalu pendek,
        ambil hari terakhirnya. months bisa lebih dari 12, dan bisa negatif.
    Example / Contoh: add_months(date(2026, 1, 31), 1)   -> date(2026, 2, 28)
    """
    pass


def deadline(start, work_days, holidays):
    """
    Exercise 7 / Soal 7: "Your documents will be ready in 5 working days."
    EN: Return the date that is `work_days` working days after start. The first one that counts is the day
        after start. Saturdays, Sundays, and the dates in the list holidays don't count.
    ID: Kembalikan tanggal yang jaraknya `work_days` hari kerja setelah start. Yang pertama dihitung adalah
        hari setelah start. Sabtu, Minggu, dan tanggal di list holidays tidak dihitung.
    Example / Contoh: deadline(date(2026, 8, 13), 2, [date(2026, 8, 17)])
        -> date(2026, 8, 18)   (Friday 14, Tuesday 18 / Jumat 14, Selasa 18)
    """
    pass


def same_moment(text, places):
    """
    Exercise 8 / Soal 8: The match begins at 20:00. But where?
    EN: text is a moment with its time zone, like "2026-07-19T15:00-04:00" (15:00 at a place that is 4 hours
        behind UTC). places is a dictionary: place -> hours ahead of UTC (it can be negative or have a half,
        like 5.5). Return a dictionary place -> date and time there, like "2026-07-20 02:00".
    ID: text adalah sebuah saat dengan zona waktunya, seperti "2026-07-19T15:00-04:00" (pukul 15:00 di tempat
        yang 4 jam di belakang UTC). places adalah dictionary: tempat -> berapa jam di depan UTC (bisa negatif
        atau punya setengah, seperti 5.5). Kembalikan dictionary tempat -> tanggal dan waktu di sana, seperti
        "2026-07-20 02:00".
    Example / Contoh: same_moment("2026-07-19T15:00-04:00", {"Surabaya": 7, "Delhi": 5.5})
        -> {"Surabaya": "2026-07-20 02:00", "Delhi": "2026-07-20 00:30"}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def every_month(year, weekday, which):
    """
    Exercise 9 / Soal 9 (Challenge): Always on the second Tuesday.
    EN: Return the list of all dates in this year that are the `which`-th given weekday of their month (0 =
        Monday, ..., 6 = Sunday). which is 1 to 5, or -1 for the last one of the month. Not every month has a
        fifth one: leave these months out.
    ID: Kembalikan list berisi semua tanggal di tahun ini yang merupakan hari `weekday` ke-`which` di bulannya
        (0 = Senin, ..., 6 = Minggu). which adalah 1 sampai 5, atau -1 untuk yang terakhir di bulan itu. Tidak
        setiap bulan punya yang kelima: lewati bulan-bulan itu.
    Example / Contoh: every_month(2026, 1, 2)[:2]   -> [date(2026, 1, 13), date(2026, 2, 10)]
    """
    pass


def free_time(busy, start, end, minutes):
    """
    Exercise 10 / Soal 10 (Challenge): When do we all have time?
    EN: busy is a dictionary: person -> list of appointments (begin, end). All times are texts with a time
        zone, like "2026-12-28T09:00+07:00", and different people can live in different time zones.
        Appointments can overlap, and they can begin before start or finish after end. Return the list of all
        gaps (begin, end) between start and end in which nobody has an appointment and that are at least
        `minutes` long, in order. Write the times in the same form and in the time zone of start.
    ID: busy adalah dictionary: orang -> list janji (begin, end). Semua waktu adalah teks dengan zona waktu,
        seperti "2026-12-28T09:00+07:00", dan orang yang berbeda bisa tinggal di zona waktu yang berbeda.
        Janji bisa tumpang tindih, dan bisa mulai sebelum start atau selesai setelah end. Kembalikan list
        berisi semua celah (begin, end) di antara start dan end di mana tidak ada yang punya janji dan yang
        panjangnya minimal `minutes` menit, secara berurutan. Tulis waktunya dalam bentuk yang sama dan di
        zona waktu dari start.
    Example / Contoh: free_time({"Ani": [("2026-12-28T10:00+07:00", "2026-12-28T11:00+07:00")], "Budi":
    [("2026-12-28T12:00+09:00", "2026-12-28T14:00+09:00")]},
                                "2026-12-28T09:00+07:00", "2026-12-28T13:00+07:00", 60)
                      -> [("2026-12-28T09:00+07:00", "2026-12-28T10:00+07:00"), ("2026-12-28T12:00+07:00",
                      "2026-12-28T13:00+07:00")]
    """
    pass


# ---------------------------------------------------------------------------
# --born YEAR-MONTH-DAY / --born TAHUN-BULAN-TANGGAL
# ---------------------------------------------------------------------------

def show_birthday(text):
    born, today = date.fromisoformat(text), date.today()
    days = day_number(today.year, today.month, today.day) - day_number(born.year, born.month, born.day)
    print(f"{born} was a / adalah {weton(born)}")
    print(f"You are {age(born, today)} years old, that is {days:,} days. / Umurmu {age(born, today)} tahun, yaitu {days:,} hari.")
    round_number = (days // 1000 + 1) * 1000
    then = born + timedelta(days=round_number)
    print(f"{round_number:,} days old on / Tepat {round_number:,} hari pada: {then} ({weton(then)}), in / dalam {round_number - days} days / hari")
    left = -days % 35
    print(f"Next / Berikutnya {weton(born)}: {today + timedelta(days=left)}, in / dalam {left} days / hari")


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


def _test_month(t):
    for year, month, expected in ((2024, 2, 29), (1900, 2, 28), (2000, 2, 29), (2023, 2, 28), (2100, 2, 28), (2026, 1, 31), (2026, 4, 30), (2026, 6, 30), (2026, 7, 31), (2026, 8, 31), (2026, 9, 30), (2026, 11, 30), (2026, 12, 31), (4, 2, 29)):
        t.case(f"month_length({year}, {month})", month_length, (year, month), expected)


def _test_ago(t):
    for seconds, expected in ((7300, '2 hours ago'), (100, '1 minute ago'), (0, 'just now'), (59, 'just now'), (60, '1 minute ago'), (119, '1 minute ago'), (120, '2 minutes ago'), (3599, '59 minutes ago'), (3600, '1 hour ago'), (7199, '1 hour ago'), (86399, '23 hours ago'), (86400, '1 day ago'), (172800, '2 days ago'), (604799, '6 days ago'), (604800, '1 week ago'), (1209599, '1 week ago'), (2591999, '4 weeks ago'), (2592000, '1 month ago'), (31535999, '12 months ago'), (31536000, '1 year ago'), (63072000, '2 years ago'), (400000000, '12 years ago')):
        t.case(f"time_ago({seconds})", time_ago, (seconds,), expected)


def _test_age(t):
    for born, today, expected in (('2005-03-14', '2026-03-13', 20), ('2005-03-14', '2026-03-14', 21), ('2005-03-14', '2026-03-15', 21), ('2004-02-29', '2025-02-28', 20), ('2004-02-29', '2025-03-01', 21), ('2004-02-29', '2024-02-29', 20), ('2005-12-31', '2026-01-01', 20), ('2005-01-20', '2026-03-05', 21), ('2005-03-05', '2026-01-20', 20), ('2026-05-05', '2026-05-05', 0)):
        t.case(f"age({born}, {today})", age, (date.fromisoformat(born), date.fromisoformat(today)), expected)


def _test_number(t):
    for year, month, day, expected in ((1, 1, 1, 1), (1, 2, 1, 32), (2000, 1, 1, 730120), (401, 1, 1, 146098), (2001, 1, 1, 730486), (4, 2, 29, 1155), (4, 3, 1, 1156), (100, 12, 31, 36524), (400, 12, 31, 146097), (1900, 3, 1, 693655), (2024, 12, 31, 739251), (2025, 1, 1, 739252), (9999, 12, 31, 3652059), (2372, 9, 7, 866240), (8276, 5, 29, 3022531), (2943, 3, 27, 1074629), (4271, 3, 22, 1559666)):
        t.case(f"day_number({year}, {month}, {day})", day_number, (year, month, day), expected)


def _test_weton(t):
    for day, expected in (('1945-08-18', 'Sabtu Pahing'), ('1945-08-17', 'Jumat Legi'), ('1945-08-16', 'Kamis Kliwon'), ('1945-08-21', 'Selasa Kliwon'), ('1901-06-06', 'Kamis Pon'), ('2000-01-01', 'Sabtu Legi'), ('2026-12-26', 'Sabtu Pahing'), ('1945-09-21', 'Jumat Legi'), ('1817-08-10', 'Minggu Pon'), ('2041-10-26', 'Sabtu Kliwon'), ('1850-04-12', 'Jumat Legi'), ('1957-10-14', 'Senin Pahing')):
        t.case(f"weton({day})", weton, (date.fromisoformat(day),), expected)


def _test_add(t):
    for day, months, expected in (('2026-01-31', 1, '2026-02-28'), ('2024-01-31', 1, '2024-02-29'), ('2026-12-05', 1, '2027-01-05'), ('2026-01-15', -1, '2025-12-15'), ('2026-03-31', -1, '2026-02-28'), ('2026-05-31', 18, '2027-11-30'), ('2024-02-29', 12, '2025-02-28'), ('2024-02-29', -48, '2020-02-29'), ('2026-11-30', 3, '2027-02-28'), ('2026-06-10', 0, '2026-06-10'), ('2026-06-10', 6, '2026-12-10'), ('2026-12-31', -13, '2025-11-30'), ('2026-01-31', 300, '2051-01-31')):
        t.case(f"add_months({day}, {months})", add_months, (date.fromisoformat(day), months), date.fromisoformat(expected))


def _test_deadline(t):
    for start, work_days, holidays, expected in (('2026-08-13', 2, ['2026-08-17'], '2026-08-18'), ('2026-12-26', 1, [], '2026-12-28'), ('2026-12-25', 1, [], '2026-12-28'), ('2026-12-23', 5, ['2026-12-25', '2027-01-01'], '2026-12-31'), ('2026-12-21', 0, [], '2026-12-21'), ('2026-03-02', 10, ['2026-03-07', '2026-03-19', '2026-03-20'], '2026-03-16'), ('2026-06-05', 60, ['2026-06-16', '2026-08-17'], '2026-09-01'), ('2026-12-24', 1, ['2026-12-25', '2026-12-26', '2026-12-28'], '2026-12-29')):
        t.case(f"deadline({start}, {work_days}, {holidays})", deadline, (date.fromisoformat(start), work_days, [date.fromisoformat(day) for day in holidays]), date.fromisoformat(expected))


def _test_moment(t):
    for text, places, expected in (('2026-07-19T15:00-04:00', {'Surabaya': 7, 'Delhi': 5.5}, {'Surabaya': '2026-07-20 02:00', 'Delhi': '2026-07-20 00:30'}), ('2026-12-31T23:30+07:00', {'Jayapura': 9, 'London': 0, 'Honolulu': -10, 'Kathmandu': 5.75}, {'Jayapura': '2027-01-01 01:30', 'London': '2026-12-31 16:30', 'Honolulu': '2026-12-31 06:30', 'Kathmandu': '2026-12-31 22:15'}), ('2026-03-01T00:15+00:00', {'New York': -5, "St. John's": -3.5}, {'New York': '2026-02-28 19:15', "St. John's": '2026-02-28 20:45'}), ('2024-02-28T20:00-08:00', {'Tokyo': 9}, {'Tokyo': '2024-02-29 13:00'}), ('2026-01-01T12:00+07:00', {}, {})):
        t.case(f"same_moment({text!r}, {places})", same_moment, (text, places), expected)


def _test_every(t):
    for year, weekday, which, expected in ((2026, 1, 2, ['2026-01-13', '2026-02-10', '2026-03-10', '2026-04-14', '2026-05-12', '2026-06-09', '2026-07-14', '2026-08-11', '2026-09-08', '2026-10-13', '2026-11-10', '2026-12-08']), (2026, 0, 1, ['2026-01-05', '2026-02-02', '2026-03-02', '2026-04-06', '2026-05-04', '2026-06-01', '2026-07-06', '2026-08-03', '2026-09-07', '2026-10-05', '2026-11-02', '2026-12-07']), (2026, 4, -1, ['2026-01-30', '2026-02-27', '2026-03-27', '2026-04-24', '2026-05-29', '2026-06-26', '2026-07-31', '2026-08-28', '2026-09-25', '2026-10-30', '2026-11-27', '2026-12-25']), (2024, 3, 5, ['2024-02-29', '2024-05-30', '2024-08-29', '2024-10-31']), (2026, 6, 5, ['2026-03-29', '2026-05-31', '2026-08-30', '2026-11-29']), (2027, 2, 4, ['2027-01-27', '2027-02-24', '2027-03-24', '2027-04-28', '2027-05-26', '2027-06-23', '2027-07-28', '2027-08-25', '2027-09-22', '2027-10-27', '2027-11-24', '2027-12-22']), (2026, 5, -1, ['2026-01-31', '2026-02-28', '2026-03-28', '2026-04-25', '2026-05-30', '2026-06-27', '2026-07-25', '2026-08-29', '2026-09-26', '2026-10-31', '2026-11-28', '2026-12-26']), (2023, 6, 1, ['2023-01-01', '2023-02-05', '2023-03-05', '2023-04-02', '2023-05-07', '2023-06-04', '2023-07-02', '2023-08-06', '2023-09-03', '2023-10-01', '2023-11-05', '2023-12-03'])):
        t.case(f"every_month({year}, {weekday}, {which})", every_month, (year, weekday, which), [date.fromisoformat(day) for day in expected])


def _test_free(t):
    for busy, start, end, minutes, expected in (({'Ani': [('2026-12-28T10:00+07:00', '2026-12-28T11:00+07:00')], 'Budi': [('2026-12-28T12:00+09:00', '2026-12-28T14:00+09:00')]}, '2026-12-28T09:00+07:00', '2026-12-28T13:00+07:00', 60, [('2026-12-28T09:00+07:00', '2026-12-28T10:00+07:00'), ('2026-12-28T12:00+07:00', '2026-12-28T13:00+07:00')]), ({}, '2026-12-28T09:00+07:00', '2026-12-28T10:00+07:00', 60, [('2026-12-28T09:00+07:00', '2026-12-28T10:00+07:00')]), ({'Ani': []}, '2026-12-28T09:00+07:00', '2026-12-28T10:00+07:00', 61, []), ({'Ani': [('2026-12-28T08:00+07:00', '2026-12-28T17:00+07:00'), ('2026-12-28T09:00+07:00', '2026-12-28T10:00+07:00')]}, '2026-12-28T09:00+07:00', '2026-12-28T18:00+07:00', 30, [('2026-12-28T17:00+07:00', '2026-12-28T18:00+07:00')]), ({'Ani': [('2026-12-28T10:00+07:00', '2026-12-28T11:00+07:00')], 'Budi': [('2026-12-28T11:00+07:00', '2026-12-28T12:00+07:00')]}, '2026-12-28T10:00+07:00', '2026-12-28T12:00+07:00', 1, []), ({'Ani': [('2026-12-27T10:00+07:00', '2026-12-27T11:00+07:00'), ('2026-12-29T10:00+07:00', '2026-12-29T11:00+07:00')]}, '2026-12-28T09:00+07:00', '2026-12-28T12:00+07:00', 15, [('2026-12-28T09:00+07:00', '2026-12-28T12:00+07:00')]), ({'Ani': [('2026-12-28T15:30+08:00', '2026-12-28T15:45+08:00')], 'Budi': [('2026-12-28T16:45+09:00', '2026-12-28T17:00+09:00'), ('2026-12-28T16:45+09:00', '2026-12-28T17:15+09:00'), ('2026-12-28T09:00+09:00', '2026-12-28T09:30+09:00')], 'Citra': [('2026-12-28T09:15+09:00', '2026-12-28T10:30+09:00'), ('2026-12-28T14:45+09:00', '2026-12-28T16:00+09:00'), ('2026-12-28T20:15+09:00', '2026-12-28T22:00+09:00')]}, '2026-12-28T08:00+07:00', '2026-12-28T18:00+07:00', 45, [('2026-12-28T08:30+07:00', '2026-12-28T12:45+07:00'), ('2026-12-28T15:15+07:00', '2026-12-28T18:00+07:00')]), ({'Ani': [('2026-12-28T10:00+05:30', '2026-12-28T11:30+05:30'), ('2026-12-28T11:45+05:30', '2026-12-28T13:15+05:30'), ('2026-12-28T09:30+05:30', '2026-12-28T09:45+05:30'), ('2026-12-28T11:00+05:30', '2026-12-28T11:45+05:30')], 'Budi': [('2026-12-28T11:45+07:00', '2026-12-28T12:00+07:00'), ('2026-12-28T10:15+07:00', '2026-12-28T12:00+07:00')], 'Citra': [('2026-12-28T08:45+07:00', '2026-12-28T10:15+07:00'), ('2026-12-28T08:00+07:00', '2026-12-28T09:15+07:00'), ('2026-12-28T18:00+07:00', '2026-12-28T18:45+07:00')]}, '2026-12-28T08:00+07:00', '2026-12-28T18:00+07:00', 30, [('2026-12-28T14:45+07:00', '2026-12-28T18:00+07:00')]), ({'Ani': [('2026-12-28T05:30+05:30', '2026-12-28T06:15+05:30'), ('2026-12-28T11:00+05:30', '2026-12-28T12:45+05:30'), ('2026-12-28T14:15+05:30', '2026-12-28T16:00+05:30'), ('2026-12-28T08:30+05:30', '2026-12-28T10:00+05:30')], 'Budi': [('2026-12-28T13:45+07:00', '2026-12-28T14:00+07:00'), ('2026-12-28T08:30+07:00', '2026-12-28T09:45+07:00'), ('2026-12-28T13:30+07:00', '2026-12-28T15:00+07:00'), ('2026-12-28T12:45+07:00', '2026-12-28T14:00+07:00')], 'Citra': [('2026-12-28T10:45+05:30', '2026-12-28T11:00+05:30')]}, '2026-12-28T08:00+07:00', '2026-12-28T18:00+07:00', 60, []), ({'Ani': [('2026-12-28T11:45+05:30', '2026-12-28T12:45+05:30'), ('2026-12-28T11:00+05:30', '2026-12-28T12:15+05:30'), ('2026-12-28T06:00+05:30', '2026-12-28T07:30+05:30'), ('2026-12-28T15:30+05:30', '2026-12-28T17:00+05:30')], 'Budi': [('2026-12-28T02:15-03:30', '2026-12-28T04:00-03:30'), ('2026-12-28T00:15-03:30', '2026-12-28T01:45-03:30'), ('2026-12-28T04:30-03:30', '2026-12-28T04:45-03:30'), ('2026-12-27T21:00-03:30', '2026-12-27T22:00-03:30')], 'Citra': [('2026-12-28T08:30+05:30', '2026-12-28T09:00+05:30'), ('2026-12-28T12:15+05:30', '2026-12-28T13:45+05:30'), ('2026-12-28T12:15+05:30', '2026-12-28T13:30+05:30')]}, '2026-12-28T08:00+07:00', '2026-12-28T18:00+07:00', 30, [('2026-12-28T09:00+07:00', '2026-12-28T10:00+07:00'), ('2026-12-28T15:15+07:00', '2026-12-28T17:00+07:00')])):
        t.case(f"free_time({busy}, {start!r}, {end!r}, {minutes})", free_time, (busy, start, end, minutes), expected)


if __name__ == "__main__":
    if "--born" in sys.argv:
        show_birthday(sys.argv[sys.argv.index("--born") + 1])
        raise SystemExit
    _check_all("Topic 82", [
        (month_length, _test_month, (), ("monthrange", "isleap")),
        (time_ago, _test_ago, (), ()),
        (age, _test_age, (), ()),
        (day_number, _test_number, (), ("toordinal", "date", "datetime")),
        (weton, _test_weton, (), ()),
        (add_months, _test_add, (), ()),
        (deadline, _test_deadline, (), ()),
        (same_moment, _test_moment, (), ()),
        (every_month, _test_every, (), ("monthcalendar", "Calendar")),
        (free_time, _test_free, (), ()),
    ])
