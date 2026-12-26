"""
Topic 74 - Sensors and Small Devices Exercises (UNSOLVED)
Topik 74 - Latihan Sensor dan Perangkat Kecil (BELUM DIKERJAKAN)
=================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python sensor_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python sensor_exercises_solved.py --room
       Your Exercises 4 and 8 heat the same cold room. Which one does it better?
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python sensor_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python sensor_exercises_solved.py --room
       Soal 4 dan 8 buatanmu memanaskan kamar dingin yang sama. Mana yang lebih baik?

Rules / Aturan:
    - Only use the standard library. You don't need any device. / Hanya pakai library standar. Kamu tidak
      butuh perangkat apa pun.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Decimal numbers may be off by a tiny bit. / Angka desimal boleh meleset sedikit sekali.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as sensor_exercises_solved.py. / Simpan jawabanmu sebagai sensor_exercises_solved.py.
"""

import random
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def to_unit(raw, bits, low, high):
    """
    Exercise 1 / Soal 1: The sensor says 2048. Is that warm? (analog to digital)
    EN: A sensor sends a whole number from 0 to 2 ** bits - 1. 0 means `low` (for example -40 degrees), the
        largest number means `high`, and everything between them is evenly spread. Return the value in the
        real unit. But if a cable is broken, you get exactly 0 or exactly the largest number: return None
        then.
    ID: Sebuah sensor mengirim bilangan bulat dari 0 sampai 2 ** bits - 1. 0 berarti `low` (misalnya -40
        derajat), angka terbesar berarti `high`, dan semua di antaranya tersebar merata. Kembalikan nilainya
        dalam satuan sebenarnya. Tapi kalau kabelnya putus, kamu mendapat tepat 0 atau tepat angka terbesar:
        kembalikan None dalam kasus itu.
    Example / Contoh: to_unit(50, 8, 0, 510)   -> 100.0
    """
    pass


def count_presses(signal, need):
    """
    Exercise 2 / Soal 2: Pressed once, counted seven times (debouncing).
    EN: The metal in a button bounces for some milliseconds, so one press looks like 0 1 0 1 1 0 1 1 1 1.
        signal is a list with one 0 or 1 for every millisecond. The button is up (0) at the beginning. Only
        believe in a change after you have seen the other number `need` times in a row. Return how many times
        the button was pressed (changes from up to down).
    ID: Logam di dalam tombol memantul selama beberapa milidetik, jadi satu tekanan terlihat seperti 0 1 0 1 1
        0 1 1 1 1. signal adalah list berisi satu 0 atau 1 untuk setiap milidetik. Di awal tombolnya tidak
        ditekan (0). Percayai sebuah perubahan hanya setelah kamu melihat angka yang lain itu `need` kali
        berturut-turut. Kembalikan berapa kali tombolnya ditekan (perubahan dari tidak ditekan ke ditekan).
    Example / Contoh: count_presses([0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1], 3)   -> 1
    """
    pass


def battery_days(capacity, sleep, jobs, pause):
    """
    Exercise 3 / Soal 3: Will the battery last until the harvest? (duty cycle)
    EN: A device in a rice field does its jobs, sleeps for `pause` seconds, does its jobs again, and so on.
        jobs is a list of tuples (current, seconds): how much current a job needs, in mA, and how long it
        takes. While it sleeps, it needs `sleep` mA. The battery has `capacity` mAh: with 1 mA, it lasts for
        `capacity` hours. Return for how many days the battery lasts.
    ID: Sebuah perangkat di sawah mengerjakan tugas-tugasnya, tidur selama `pause` detik, mengerjakan tugasnya
        lagi, dan seterusnya. jobs adalah list berisi tuple (arus, detik): berapa arus yang dibutuhkan sebuah
        tugas, dalam mA, dan berapa lama. Saat tidur, ia butuh `sleep` mA. Baterainya punya `capacity` mAh:
        dengan 1 mA, baterai itu bertahan `capacity` jam. Kembalikan berapa hari baterainya bertahan.
    Example / Contoh: battery_days(2400, 0, [(100, 1), (20, 5)], 194)
        -> 100.0   (200 mA-seconds in 200 seconds: 1 mA on average)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def thermostat(temperatures, low, high):
    """
    Exercise 4 / Soal 4: The heater goes click, click, click (hysteresis).
    EN: With only one limit, a heater is switched on and off every few seconds. So use two: below `low` it
        goes on, above `high` it goes off, and in all other cases it stays as it is. At the beginning, it is
        off. Return a list with True (on) or False (off) after each temperature.
    ID: Dengan hanya satu batas, pemanas dinyalakan dan dimatikan setiap beberapa detik. Jadi pakai dua: di
        bawah `low` ia menyala, di atas `high` ia mati, dan di semua kasus lain ia tetap seperti semula. Di
        awal, ia mati. Kembalikan list berisi True (menyala) atau False (mati) setelah setiap suhu.
    Example / Contoh: thermostat([20, 18, 20, 22, 20], 19, 21)   -> [False, True, True, False, False]
    """
    pass


def without_spikes(values, size):
    """
    Exercise 5 / Soal 5: 21, 22, 850, 22 degrees (median filter).
    EN: An average would spread the wrong 850 over its neighbors. The median just ignores it. For every
        position, take the values from `size` positions before it to `size` positions after it (fewer at the
        beginning and at the end of the list), and return the list of their medians. The median is the middle
        one of the sorted values; if there are two in the middle, take their average.
    ID: Rata-rata akan menyebarkan angka 850 yang salah ke tetangganya. Median mengabaikannya begitu saja.
        Untuk setiap posisi, ambil nilai dari `size` posisi sebelumnya sampai `size` posisi setelahnya (lebih
        sedikit di awal dan akhir list), lalu kembalikan list berisi mediannya. Median adalah yang di tengah
        dari nilai yang diurutkan; kalau ada dua di tengah, ambil rata-ratanya.
    Example / Contoh: without_spikes([21, 22, 850, 22, 24], 1)   -> [21.5, 22, 22, 24, 23.0]
    """
    pass


def matches(pattern, topic):
    """
    Exercise 6 / Soal 6: Who wants to know this? (MQTT topics)
    EN: Small devices often send their messages with MQTT. Every message has a topic like
        "home/kitchen/temperature", and every program tells the server which topics it wants, with a pattern:
            +   stands for exactly one part (between two "/", it can be empty)
            #   only at the end: stands for all parts from here on, also for none at all. So "home/#" fits to
                "home/kitchen/door", and to "home", too
        Everything else has to be exactly the same. Return True if the pattern fits to the topic, else False.
    ID: Perangkat kecil sering mengirim pesannya dengan MQTT. Setiap pesan punya topic seperti
        "home/kitchen/temperature", dan setiap program memberi tahu server topic mana yang diinginkannya,
        dengan sebuah pola:
            +   mewakili tepat satu bagian (di antara dua "/", boleh kosong)
            #   hanya di akhir: mewakili semua bagian mulai dari sini, juga kalau tidak ada sama sekali. Jadi
                "home/#" cocok dengan "home/kitchen/door", dan juga dengan "home"
        Semua yang lain harus sama persis. Kembalikan True kalau polanya cocok dengan topic-nya, kalau tidak False.
    Example / Contoh: matches("home/+/temperature", "home/kitchen/temperature")   -> True
    """
    pass


def believe(readings, start, doubt, noise, drift):
    """
    Exercise 7 / Soal 7: Do I believe the sensor or myself? (Kalman filter)
    EN: You have an estimate (at first `start`) and a number that says how unsure you are about it (at first
        `doubt`). `noise` says how unsure the sensor is. For every reading:
            1. Time has passed, so you are less sure: add `drift` to your doubt.
            2. trust = doubt / (doubt + noise)          (near 1: believe the sensor, near 0: believe yourself)
            3. Move the estimate towards the reading: by trust * (reading - estimate).
            4. Now you know more: multiply your doubt by (1 - trust).
        If a reading is None, the message got lost: do only step 1. Return a list with a tuple (estimate,
        doubt) after each reading.
    ID: Kamu punya sebuah perkiraan (awalnya `start`) dan angka yang mengatakan seberapa ragu kamu tentangnya
        (awalnya `doubt`). `noise` mengatakan seberapa ragu sensornya. Untuk setiap pembacaan:
            1. Waktu berlalu, jadi kamu makin ragu: tambahkan `drift` ke keraguanmu.
            2. trust = doubt / (doubt + noise)          (dekat 1: percaya sensor, dekat 0: percaya diri sendiri)
            3. Gerakkan perkiraannya ke arah pembacaan: sejauh trust * (pembacaan - perkiraan).
            4. Sekarang kamu tahu lebih banyak: kalikan keraguanmu dengan (1 - trust).
        Kalau sebuah pembacaan bernilai None, pesannya hilang: lakukan langkah 1 saja. Kembalikan list berisi
        tuple (perkiraan, keraguan) setelah setiap pembacaan.
    Example / Contoh: believe([30, None], 20, 3, 4, 1)   -> [(25.0, 2.0), (25.0, 3.0)]
    """
    pass


class Pid:
    """
    Exercise 8 / Soal 8: Not too much, not too little (PID controller).
    EN: A drone, a 3D printer, and cruise control in a car all use this. Pid(p, i, d) gets three numbers.
        control(target, value, seconds) is called again and again, `seconds` after the last time, and returns
        how much power is needed now, from 0 to 100:
            error  = target - value
            total  = the total until now + error * seconds          (starts with 0)
            change = (error - the last error) / seconds             (0 in the first call)
            power  = p * error + i * total + d * change
        If the power is below 0 or above 100, return 0 or 100, and in this case the new total is forgotten
        (the old one stays). Otherwise the total would grow and grow while the heater can't do more anyway.
    ID: Drone, printer 3D, dan cruise control di mobil semuanya memakai ini. Pid(p, i, d) mendapat tiga angka.
        control(target, value, seconds) dipanggil berulang-ulang, `seconds` setelah yang terakhir, dan
        mengembalikan berapa tenaga yang dibutuhkan sekarang, dari 0 sampai 100:
            error  = target - value
            total  = total sampai sekarang + error * seconds        (mulai dari 0)
            change = (error - error terakhir) / seconds             (0 di panggilan pertama)
            power  = p * error + i * total + d * change
        Kalau power-nya di bawah 0 atau di atas 100, kembalikan 0 atau 100, dan dalam kasus ini total yang
        baru dilupakan (yang lama tetap). Kalau tidak, totalnya akan terus membesar padahal pemanasnya memang
        tidak bisa lebih kuat lagi.
    Example / Contoh: pid = Pid(10, 1, 5), then pid.control(20, 18, 2)   -> 24   (10 * 2 + 1 * 4 + 5 * 0)
                      and then pid.control(20, 19, 2)                  -> 13.5   (10 * 1 + 1 * 6 + 5 * -0.5)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def find_steps(values, limit, gap):
    """
    Exercise 9 / Soal 9 (Challenge): 10,000 steps a day (peak detection).
    EN: values is the strength of the movement that a phone measured, 50 times per second. A peak is a value
        above `limit` that is larger than the value before it and not smaller than the value after it (the
        first and the last value are never peaks). But a foot makes several peaks when it touches the ground,
        and nobody makes two steps within `gap` positions. So go through the peaks from the largest to the
        smallest (the same size: the earlier one first), and take a peak only if no peak that you already took
        is less than `gap` positions away. Return the sorted list of the positions that you took. There can be
        200,000 values.
    ID: values adalah kekuatan gerakan yang diukur sebuah ponsel, 50 kali per detik. Puncak adalah nilai di
        atas `limit` yang lebih besar dari nilai sebelumnya dan tidak lebih kecil dari nilai setelahnya (nilai
        pertama dan terakhir tidak pernah menjadi puncak). Tapi kaki membuat beberapa puncak saat menyentuh
        tanah, dan tidak ada yang melangkah dua kali dalam `gap` posisi. Jadi periksa puncaknya dari yang
        terbesar ke yang terkecil (kalau sama besar: yang lebih awal dulu), dan ambil sebuah puncak hanya
        kalau tidak ada puncak yang sudah kamu ambil yang jaraknya kurang dari `gap` posisi. Kembalikan list
        terurut berisi posisi yang kamu ambil. Bisa ada 200.000 nilai.
    Example / Contoh: find_steps([0, 5, 1, 7, 2, 0, 6, 0], 3, 3)   -> [3, 6]
    """
    pass


def wake_up_times(jobs):
    """
    Exercise 10 / Soal 10 (Challenge): Wake up as rarely as possible.
    EN: Waking up costs more battery than the work itself. jobs is a list of tuples (earliest, latest): each
        job can be done at any time from earliest to latest (both included), and when the device is awake, it
        can do any number of jobs at once. Return a sorted list of times, as short as possible, so that every
        job can be done at one of these times. If several lists are equally short, any of them is right. There
        can be 50,000 jobs.
    ID: Bangun menghabiskan lebih banyak baterai daripada pekerjaannya sendiri. jobs adalah list berisi tuple
        (earliest, latest): setiap tugas bisa dikerjakan kapan saja dari earliest sampai latest (keduanya
        termasuk), dan saat perangkatnya bangun, ia bisa mengerjakan berapa pun tugas sekaligus. Kembalikan
        list terurut berisi waktu, sependek mungkin, sehingga setiap tugas bisa dikerjakan di salah satu waktu
        itu. Kalau beberapa list sama pendeknya, semuanya benar. Bisa ada 50.000 tugas.
    Example / Contoh: wake_up_times([(1, 5), (4, 9), (8, 12), (5, 6)])   -> for example [5, 12]
    """
    pass


# ---------------------------------------------------------------------------
# --room: two ways to heat a cold room / dua cara memanaskan kamar dingin
# ---------------------------------------------------------------------------

def show_room():
    outside, target = 8, 21
    simple, clever = [12.0], 12.0
    pid, power, clicks, wrong = Pid(40, 0.05, 200), 0, 0, [0, 0]
    print("One # is 1 degree above 10 / Satu # adalah 1 derajat di atas 10\n")
    print("minute   thermostat (20 to 22)               PID (21)")
    for minute in range(241):
        states = thermostat(simple, 20, 22)
        clicks += len(states) > 1 and states[-1] != states[-2]
        power = pid.control(target, clever, 60)
        if minute % 15 == 0:
            print(f"{minute:>6}   {simple[-1]:5.1f} {'on ' if states[-1] else 'off'} {'#' * round(simple[-1] - 10):<14}          {clever:5.1f} {power:>4.0f}% {'#' * round(clever - 10)}")
        if minute > 120:
            wrong[0] += abs(simple[-1] - target)
            wrong[1] += abs(clever - target)
        simple.append(simple[-1] + 0.45 * states[-1] - 0.02 * (simple[-1] - outside))
        clever += 0.45 * power / 100 - 0.02 * (clever - outside)
    print(f"\nThermostat: {clicks} clicks, on average {wrong[0] / 120:.2f} degrees wrong in the last two hours")
    print(f"PID:        on average {wrong[1] / 120:.2f} degrees wrong in the last two hours")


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


def _test_unit(t):
    for raw, bits, low, high, expected in ((50, 8, 0, 510, 100.0), (2048, 12, -40, 125, -40 + 165 * 2048 / 4095), (0, 8, 0, 510, None), (255, 8, 0, 510, None), (255, 10, 0, 1023, 255.0), (1, 10, 0, 1023, 1.0), (1022, 10, 0, 1023, 1022.0), (1, 2, 100, 40, 80.0), (4095, 12, 0, 1, None), (4095, 16, -65535, 0, -61440.0)):
        t.case(f"to_unit({raw}, {bits}, {low}, {high})", to_unit, (raw, bits, low, high), expected)


def _test_presses(t):
    for text, need, expected in (("0101101111011", 3, 1), ("", 3, 0), ("111", 3, 1), ("11", 3, 0), ("1110001110111", 3, 2), ("111011101110", 3, 1), ("11100111", 3, 1), ("10101010", 1, 4), ("1100110011", 2, 3), ("0000", 1, 0), ("11110000111100001111", 4, 3), ("1111000111100001111", 4, 2), ("110110110111", 3, 1)):
        signal = [int(one) for one in text]
        t.case(f"count_presses({signal}, {need})", count_presses, (signal, need), expected)


def _test_battery(t):
    for capacity, sleep, jobs, pause, expected in ((2400, 0, [(100, 1), (20, 5)], 194, 100.0), (240, 1, [], 60, 10.0), (3000, 0.01, [(80, 2), (240, 1.5)], 896.5, 212.68), (1200, 5, [(5, 10)], 10, 10.0), (4800, 0.5, [(200, 3), (50, 7)], 590, 96.39), (1000, 2, [(12, 30)], 0, 3.4722)):
        t.case(f"battery_days({capacity}, {sleep}, {jobs}, {pause})", battery_days, (capacity, sleep, jobs, pause), expected, 0.006)


def _test_thermostat(t):
    for temperatures, low, high, text in (([20, 18, 20, 22, 20], 19, 21, "01100"), ([], 19, 21, ""), ([19, 18.9, 19, 21, 21.1, 21, 19, 18], 19, 21, "01110001"), ([25, 15, 25, 15], 19, 21, "0101"), ([20, 20, 20], 19, 21, "000"), ([10, 20, 20, 20, 30, 20, 20], 19, 21, "1111000"), ([5, 6, 7], 6, 6, "110")):
        t.case(f"thermostat({temperatures}, {low}, {high})", thermostat, (temperatures, low, high), [one == "1" for one in text])


def _test_spikes(t):
    for values, size, expected in (([21, 22, 850, 22, 24], 1, [21.5, 22, 22, 24, 23.0]), ([], 2, []), ([7], 3, [7]), ([1, 9, 2, 8, 3], 2, [2, 5.0, 3, 5.5, 3]), ([5, 4, 3, 2, 1], 0, [5, 4, 3, 2, 1]), ([1, 100, 100, 1, 1, 1], 1, [50.5, 100, 100, 1, 1, 1.0]), ([1, 100, 100, 1, 1, 1], 2, [100, 50.5, 1, 1, 1, 1]), ([-5, 3, -8, 0], 9, [-2.5] * 4)):
        t.case(f"without_spikes({values}, {size})", without_spikes, (values, size), expected)


def _test_matches(t):
    for pattern, topic, expected in (("home/+/temperature", "home/kitchen/temperature", True), ("home/+/temperature", "home/kitchen/oven/temperature", False), ("home/#", "home/kitchen/door", True), ("home/#", "home", True), ("home/#", "homes/a", False), ("#", "a/b/c", True), ("#", "a", True), ("+", "a", True), ("+", "a/b", False), ("+/+", "a/b", True), ("+/+", "/b", True), ("home/+", "home", False), ("home/+", "home/", True),
                                     ("a/b", "a/b", True), ("a/b", "a/b/c", False), ("a/b/c", "a/b", False), ("a/+/#", "a", False), ("a/+/#", "a/b", True), ("a/+/#", "a/b/c/d", True), ("a/+/c/#", "a/b/d/e", False), ("Home/door", "home/door", False), ("a/b+", "a/bc", False), ("a.c/+", "abc/d", False), ("+/door", "home/doors", False), ("home/#", "home/", True), ("a/b/#", "x/b/c", False)):
        t.case(f"matches({pattern!r}, {topic!r})", matches, (pattern, topic), expected)


def _test_believe(t):
    for readings, start, doubt, noise, drift, expected in (([30, None], 20, 3, 4, 1, [(25.0, 2.0), (25.0, 3.0)]), ([], 1, 1, 1, 1, []), ([None, None], 5, 1, 9, 0.5, [(5, 1.5), (5, 2.0)]), ([10, 10, 10], 0, 1, 1, 0, [(5.0, 0.5), (20 / 3, 1 / 3), (7.5, 0.25)]), ([4, None, 8], 0, 2, 6, 1, [(4 / 3, 2.0), (4 / 3, 3.0), (4.0, 2.4)]), ([7], 3, 5, 0, 0, [(7.0, 0.0)]), ([0, 4], 8, 1, 1, 1, [(8 / 3, 2 / 3), (3.5, 0.625)])):
        t.case(f"believe({readings}, {start}, {doubt}, {noise}, {drift})", believe, (readings, start, doubt, noise, drift), expected)


def _test_pid(t):
    for numbers, calls, expected in (((10, 1, 5), [(20, 18, 2), (20, 19, 2)], [24, 13.5]), ((10, 0, 0), [(20, 5, 1), (20, 15, 1), (20, 30, 1)], [100, 50, 0]), ((1, 2, 0), [(100, 40, 10), (100, 95, 1), (100, 95, 1), (100, 120, 1), (100, 90, 2)], [100, 15, 25, 0, 70]),
                                     ((0, 0, 3), [(5, 0, 1), (5, 5, 1), (9, 0, 0.5), (9, 4, 4)], [0, 0, 54.0, 0]), ((0, 1, 0), [(10, 0, 5), (10, 0, 5), (10, 0, 1), (10, 5, 1), (10, 40, 1), (10, 40, 2)], [50, 100, 100, 100, 70, 10]), ((2, 0, 1), [(50, 0, 1), (50, 10, 1), (50, 10, 1)], [100, 70, 80])):
        t.current = f"pid = Pid{numbers}, then control{calls[0]}"
        pid, other = Pid(*numbers), Pid(*numbers)
        for number, (call, right) in enumerate(zip(calls, expected)):
            t.current = f"pid = Pid{numbers}, then " + ", ".join(f"control{one}" for one in calls[:number + 1])
            got = pid.control(*call)
            other.control(0, 7, 1)
            t.ok(t.current, isinstance(got, (int, float)) and abs(got - right) < 1e-6, f"the last power should be {right}, got {got!r}")


def _test_find(t):
    for values, limit, gap, expected in (([0, 5, 1, 7, 2, 0, 6, 0], 3, 3, [3, 6]), ([], 1, 2, []), ([9, 1, 9], 0, 1, []), ([0, 5, 5, 0], 1, 1, [1]), ([0, 5, 0, 5, 0, 5, 0], 1, 3, [1, 5]), ([0, 5, 0, 6, 0, 5, 0], 1, 3, [3]), ([0, 5, 0, 6, 0, 5, 0], 1, 2, [1, 3, 5]), ([0, 3, 0, 4, 0], 3, 1, [3]), ([0, 8, 0, 9, 0, 10, 0, 0], 1, 4, [1, 5]), ([0, 4, 0, 0, 7, 0, 0, 9, 0], 1, 4, [1, 7]), ([1, 2, 3, 2, 1], 0, 5, [2])):
        t.case(f"find_steps({values}, {limit}, {gap})", find_steps, (values, limit, gap), expected)
    rng = random.Random(5)
    values, start = [rng.random() for _ in range(200000)], 0
    while start < 199900:
        start += rng.randrange(25, 60)
        values[start] = 5 + rng.random()
        values[start + 2] = 3 + rng.random()
    label = "200000 values, limit 2, gap 20"
    t.ok(label, t.call(label, find_steps, values, 2, 20) == [n for n in range(len(values)) if values[n] >= 5], "every large peak is a step, and the smaller one 2 positions later isn't")


def _test_wake(t):
    rng = random.Random(6)
    big = [(start, start + rng.randrange(0, 3000)) for start in (rng.randrange(1000000) for _ in range(50000))]
    many = [(start, start + rng.randrange(5, 40)) for start in (rng.randrange(300) for _ in range(40))]
    for jobs, count in (([(1, 5), (4, 9), (8, 12), (5, 6)], 2), ([], 0), ([(3, 3)], 1), ([(1, 2), (3, 4), (5, 6)], 3), ([(1, 100), (2, 3), (50, 60), (99, 120)], 3), ([(5, 9), (1, 5)], 1), ([(1, 10), (2, 3), (4, 5), (6, 7)], 3), ([(0, 50), (10, 20), (15, 60), (55, 70), (21, 54)], 3), (many, 12), (big, 3240)):
        label = f"wake_up_times({jobs})" if len(jobs) < 50 else f"{len(jobs)} jobs"
        got = t.call(label, wake_up_times, jobs)
        good = isinstance(got, list) and all(isinstance(time, (int, float)) for time in got) and got == sorted(got)
        t.ok(label, good, f"expected a sorted list of times, got {str(got)[:200]}")
        if t.problem:
            return
        first, missed = 0, None
        for earliest, latest in sorted(jobs):
            while first < len(got) and got[first] < earliest:
                first += 1
            if missed is None and (first == len(got) or got[first] > latest):
                missed = (earliest, latest)
        t.ok(label, missed is None, f"the job {missed} can't be done at any of the times {str(got)[:200]}")
        t.ok(label, len(got) <= count, f"{count} times are enough, but you have {len(got)}: {str(got)[:200]}")


if __name__ == "__main__":
    if "--room" in sys.argv:
        show_room()
        raise SystemExit
    _check_all("Topic 74", [
        (to_unit, _test_unit, (), ()),
        (count_presses, _test_presses, (), ()),
        (battery_days, _test_battery, (), ()),
        (thermostat, _test_thermostat, (), ()),
        (without_spikes, _test_spikes, (), ("statistics", "median")),
        (matches, _test_matches, (), ()),
        (believe, _test_believe, (), ()),
        (Pid, _test_pid, (), ()),
        (find_steps, _test_find, (), ()),
        (wake_up_times, _test_wake, (), ()),
    ])
