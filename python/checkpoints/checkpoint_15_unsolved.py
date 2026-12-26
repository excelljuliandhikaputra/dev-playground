"""
Checkpoint 15 - Games, Sensors, Projects & Research (UNSOLVED)
Checkpoint 15 - Game, Sensor, Proyek & Penelitian (BELUM DIKERJAKAN)
=====================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 73-76 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_15_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 73-76. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_15_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_15_solved.py. / Simpan jawabanmu sebagai checkpoint_15_solved.py.
"""

import heapq
import random
import re
import statistics


def heating(values, low, high):
    """
    Task 1 / Soal 1
    EN: A sensor in a greenhouse sends the temperature every minute. values is the list. Some messages got
        lost (None), and some values are nonsense, but never two nonsense values next to each other.
            1. Replace every None by the last real value before it. If there is none before it, take the first
               real value of the list.
            2. Then replace every value by the median of itself and its two neighbors (the values from step
               1). The first and the last value stay as they are.
            3. The heater is off at the beginning. Below `low` it goes on, above `high` it goes off, otherwise
               nothing changes.
        Return a tuple: in how many minutes the heater was on, and how many times it was switched on. If there
        is no real value at all, return (0, 0).
    ID: Sebuah sensor di rumah kaca mengirim suhu setiap menit. values adalah list-nya. Beberapa pesan hilang
        (None), dan beberapa nilai tidak masuk akal, tapi tidak pernah ada dua nilai yang tidak masuk akal
        bersebelahan.
            1. Ganti setiap None dengan nilai nyata terakhir sebelumnya. Kalau tidak ada sebelumnya, ambil
               nilai nyata pertama di list.
            2. Lalu ganti setiap nilai dengan median dari dirinya dan dua tetangganya (nilai dari langkah 1).
               Nilai pertama dan terakhir tetap.
            3. Pemanasnya mati di awal. Di bawah `low` ia menyala, di atas `high` ia mati, selain itu tidak
               ada yang berubah.
        Kembalikan tuple: berapa menit pemanasnya menyala, dan berapa kali ia dinyalakan. Kalau tidak ada
        nilai nyata sama sekali, kembalikan (0, 0).
    """
    pass


def release_notes(version, messages):
    """
    Task 2 / Soal 2
    EN: Write the news for a new version. version is the last one, like "1.4.2", and messages are the commits
        since then, one line each: "type: text" or "type(part): text", with a "!" before the ":" if old
        programs may stop working. Return a list of lines:
            - first the new version: the first number + 1 if there is a "!" anywhere, otherwise the second + 1
              if there is a feat, otherwise the third + 1 if there is a fix. The numbers behind it become 0.
              If there is none of these three, return an empty list,
            - then "Breaking:" and all messages with "!" (of any type), then "New:" and all other feat, then
              "Fixed:" and all other fix. Leave out a heading if nothing belongs under it.
            - A message is written as "- text" or "- part: text", in the original order. Ignore all other
              messages, also those without such a form.
    ID: Tulis berita untuk versi baru. version adalah yang terakhir, seperti "1.4.2", dan messages adalah
        commit sejak itu, masing-masing satu baris: "type: teks" atau "type(bagian): teks", dengan "!" sebelum
        ":" kalau program lama mungkin berhenti berfungsi. Kembalikan list berisi baris:
            - pertama versi barunya: angka pertama + 1 kalau ada "!" di mana pun, kalau tidak angka kedua + 1
              kalau ada feat, kalau tidak angka ketiga + 1 kalau ada fix. Angka-angka di belakangnya menjadi
              0. Kalau tidak ada satu pun dari ketiganya, kembalikan list kosong,
            - lalu "Breaking:" dan semua pesan dengan "!" (type apa pun), lalu "New:" dan semua feat lainnya,
              lalu "Fixed:" dan semua fix lainnya. Hilangkan judulnya kalau tidak ada isinya.
            - Sebuah pesan ditulis sebagai "- teks" atau "- bagian: teks", dalam urutan aslinya. Abaikan semua
              pesan lain, juga yang bentuknya tidak seperti itu.
    Example / Contoh: release_notes("1.4.2", ["fix: typo", "feat(login): stay signed in", "docs: more"])
                      -> ["1.5.0", "New:", "- login: stay signed in", "Fixed:", "- typo"]
    """
    pass


def bounce(room, place, direction, steps):
    """
    Task 3 / Soal 3
    EN: room is a list of strings of the same length: "#" is a wall, everything else is free, and there are
        walls all around. A ball is at place (row, column) and flies diagonally: direction is a tuple (down,
        right), each 1 or -1. In every step, the ball first moves by one place to the side (right or left). If
        there is a wall, it stays where it is and turns around its sideways direction instead. Then it does
        the same up or down, beginning from its new place. Return the place (row, column) after `steps` steps.
        There can be 10 ** 15 steps.
    ID: room adalah list berisi string yang sama panjang: "#" adalah tembok, yang lain kosong, dan di
        sekelilingnya ada tembok. Sebuah bola ada di place (baris, kolom) dan terbang diagonal: direction
        adalah tuple (down, right), masing-masing 1 atau -1. Di setiap langkah, bolanya pertama bergerak satu
        tempat ke samping (kanan atau kiri). Kalau ada tembok, ia tetap di tempatnya dan membalik arah
        sampingnya. Lalu ia melakukan hal yang sama ke atas atau ke bawah, mulai dari tempat barunya.
        Kembalikan tempat (baris, kolom) setelah `steps` langkah. Bisa ada 10 ** 15 langkah.
    Example / Contoh: bounce(["#####", "#   #", "#   #", "#####"], (1, 1), (1, 1), 2)   -> (2, 3)
    """
    pass


def weakest(rows, negative, highest):
    """
    Task 4 / Soal 4
    EN: rows are the answers to a survey: one list per person, with at least 3 questions, answered from 1 to
        `highest`. negative is a list with the positions of the questions that are asked the other way round:
        there, 1 means the best and `highest` the worst. Which question fits worst to the others? Leave out
        one question at a time, and look at which one makes the reliability of the rest the largest. Return
        its position, but only if the rest is more reliable than all questions together. Otherwise return
        None.
            reliability = k / (k - 1) * (1 - (variances of the k questions, added up) / (variance of the sums
            of the people))
    ID: rows adalah jawaban sebuah survei: satu list per orang, dengan minimal 3 pertanyaan, dijawab dari 1
        sampai `highest`. negative adalah list berisi posisi pertanyaan yang ditanyakan terbalik: di sana, 1
        berarti yang terbaik dan `highest` yang terburuk. Pertanyaan mana yang paling tidak cocok dengan yang
        lain? Hilangkan satu pertanyaan setiap kali, dan lihat yang mana membuat reliabilitas sisanya paling
        besar. Kembalikan posisinya, tapi hanya kalau sisanya lebih reliabel dari semua pertanyaan
        bersama-sama. Kalau tidak, kembalikan None.
            reliabilitas = k / (k - 1) * (1 - (varians dari k pertanyaan, dijumlahkan) / (varians dari jumlah
            nilai orang-orang))
    """
    pass


def team_plan(tasks, people):
    """
    Task 5 / Soal 5
    EN: tasks is a list of tuples (name, days, needs), the most important one first. needs is a list with the
        names of the tasks that have to be finished before it can start. There are `people` people, and one
        person works on one task until it is finished. The work begins on day 0. Whenever somebody is free,
        this person takes the first task of the list that nobody has started yet and that can start now. If
        there is none, everybody who is free waits until another task is finished. Return a list with the day
        on which each task is finished, in the order of the list. (There are no circles.)
    ID: tasks adalah list berisi tuple (name, days, needs), yang paling penting dulu. needs adalah list berisi
        nama tugas yang harus selesai sebelum tugas ini bisa mulai. Ada `people` orang, dan satu orang
        mengerjakan satu tugas sampai selesai. Pekerjaannya mulai di hari 0. Setiap kali seseorang bebas,
        orang ini mengambil tugas pertama di list yang belum dimulai siapa pun dan yang bisa mulai sekarang.
        Kalau tidak ada, semua yang bebas menunggu sampai tugas lain selesai. Kembalikan list berisi hari
        selesainya setiap tugas, sesuai urutan list. (Tidak ada yang melingkar.)
    Example / Contoh: team_plan([("test", 2, ["code"]), ("code", 5, []), ("logo", 6, []), ("text", 1, [])], 2)
        -> [7, 5, 6, 7]
    """
    pass


def cheapest_wake_ups(costs, jobs):
    """
    Task 6 / Soal 6
    EN: A device on a buoy has a solar cell, so waking up is cheap at noon and expensive at night: costs[hour]
        is what it costs to be awake in this hour (never negative). jobs is a list of tuples (earliest,
        latest): in at least one hour from earliest to latest (both included), the device has to be awake. In
        one hour, it can do any number of jobs. Return the smallest possible sum of the costs. There can be
        100,000 hours and 100,000 jobs.
    ID: Sebuah perangkat di atas pelampung punya sel surya, jadi bangun itu murah di siang hari dan mahal di
        malam hari: costs[hour] adalah biaya untuk bangun di jam ini (tidak pernah negatif). jobs adalah list
        berisi tuple (earliest, latest): minimal di satu jam dari earliest sampai latest (keduanya termasuk),
        perangkatnya harus bangun. Dalam satu jam, ia bisa mengerjakan berapa pun tugas. Kembalikan jumlah
        biaya terkecil yang mungkin. Bisa ada 100.000 jam dan 100.000 tugas.
    Example / Contoh: cheapest_wake_ups([9, 2, 7, 3, 1], [(0, 2), (2, 3)])   -> 5   (hours 1 and 3)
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


def _test_heating(t):
    for values, low, high, expected in (([20, 18, None, 850, 18, 22, 23], 19, 21, (3, 1)), ([], 1, 2, (0, 0)), ([24, 24, 18], 19, 21, (1, 1)), ([17, 25, 25], 19, 21, (1, 1)), ([None, None], 1, 2, (0, 0)), ([None, 17, 17], 18, 20, (3, 1)), ([25, 3, 25, 3, 25], 10, 20, (1, 1)), ([10], 15, 20, (1, 1)), ([10, 30, None, None, 9, 9, 30, 30], 15, 20, (3, 2)), ([19, 19, 21, 21, 20], 19, 21, (0, 0)), ([21, 17, 16, None, 99, 17, 22, 22, 24, 18, 18, 18, 30], 19, 21, (7, 2)), ([18, None, -50, 18.5, 19.5, 21.5, 21, 22], 19, 21, (6, 1))):
        t.case(f"heating({values}, {low}, {high})", heating, (values, low, high), expected)


def _test_notes(t):
    for version, messages, expected in (("1.4.2", ["fix: typo", "feat(login): stay signed in", "docs: more"], ["1.5.0", "New:", "- login: stay signed in", "Fixed:", "- typo"]), ("1.4.2", ["docs: x", "Merge branch 'feat'"], []), ("1.4.2", [], []), ("1.4.9", ["fix(cart): empty", "fix: sum: wrong"], ["1.4.10", "Fixed:", "- cart: empty", "- sum: wrong"]),
                                        ("0.9.3", ["feat!: new format", "fix: b", "docs(api)!: gone", "feat: a", "feat(x): c"], ["1.0.0", "Breaking:", "- new format", "- api: gone", "New:", "- a", "- x: c", "Fixed:", "- b"]), ("2.0.7", ["test!: other names"], ["3.0.0", "Breaking:", "- other names"]), ("2.0.7", ["feature: x", "fix : y", "prefix: z"], []), ("2.9.7", ["feat: wow! (really): yes", "fix it: no"], ["2.10.0", "New:", "- wow! (really): yes"])):
        t.case(f"release_notes({version!r}, {messages})", release_notes, (version, messages), expected)


def _test_bounce(t):
    for room, place, direction, steps, expected in ((['#####', '#   #', '#   #', '#####'], (1, 1), (1, 1), 2, (2, 3)), (['#####', '#   #', '#   #', '#####'], (1, 1), (1, 1), 0, (1, 1)), (['#####', '#   #', '#   #', '#####'], (2, 2), (-1, -1), 7, (2, 1)), (['#########', '#   #   #', '# #     #', '#    ## #', '#########'], (1, 1), (1, 1), 5, (3, 4)), (['#########', '#   #   #', '# #     #', '#    ## #', '#########'], (3, 1), (-1, 1), 13, (2, 6)), (['#########', '#   #   #', '# #     #', '#    ## #', '#########'], (1, 5), (1, -1), 29, (2, 7)), (['###', '# #', '###'], (1, 1), (1, 1), 9, (1, 1)), (['#####', '#   #', '#   #', '#####'], (1, 1), (1, 1), 1000000000000000, (1, 2)), (['#########', '#   #   #', '# #     #', '#    ## #', '#########'], (1, 1), (1, 1), 1000000000000000, (2, 3)), (['#################', '#  #            #', '#          #   ##', '#   #   #   #   #', '##  #           #', '# ##            #', '#        ##     #', '### #  #  # # # #', '#     # #  # #  #', '#       #       #', '#################'], (1, 1), (1, 1), 1000000000000000, (5, 13)), (['#################', '#  #            #', '#          #   ##', '#   #   #   #   #', '##  #           #', '# ##            #', '#        ##     #', '### #  #  # # # #', '#     # #  # #  #', '#       #       #', '#################'], (1, 1), (1, 1), 1000, (3, 9))):
        t.case(f"bounce({room}, {place}, {direction}, {steps})", bounce, (room, place, direction, steps), expected)


def _test_weakest(t):
    for rows, negative, highest, expected in (([[4, 2, 1, 4], [4, 2, 1, 5], [1, 4, 3, 2], [3, 3, 2, 2], [4, 3, 3, 4], [2, 3, 2, 2]], [1], 5, 2), ([[3, 3, 3, 3], [4, 5, 4, 4], [4, 4, 4, 4], [4, 5, 5, 4], [2, 3, 3, 2], [1, 1, 1, 1], [3, 3, 3, 3]], [], 5, None), ([[1, 7, 7, 1, 3], [2, 6, 6, 1, 2], [2, 5, 7, 2, 3], [5, 4, 4, 6, 5], [7, 2, 2, 6, 6], [5, 4, 5, 4, 3], [2, 5, 3, 4, 2], [5, 2, 4, 5, 5]], [0, 3], 7, 4), ([[4, 4, 1], [3, 2, 3], [4, 4, 3], [3, 2, 3], [2, 4, 2], [3, 4, 1]], [2], 5, 0), ([[2, 3, 3, 3, 2], [5, 2, 2, 4, 5], [3, 2, 2, 4, 3], [3, 4, 4, 3, 2], [1, 5, 5, 1, 1], [2, 4, 4, 2, 2], [3, 3, 2, 3, 3]], [1, 2], 5, None), ([[4, 2, 3, 1], [4, 2, 4, 6], [5, 5, 4, 2], [3, 2, 2, 1], [4, 4, 4, 2], [4, 4, 3, 6], [5, 4, 4, 3], [2, 3, 3, 3], [3, 3, 3, 3]], [3], 6, 3)):
        t.case(f"weakest({rows}, {negative}, {highest})", weakest, (rows, negative, highest), expected)


def _test_plan(t):
    for tasks, people, expected in (([('test', 2, ['code']), ('code', 5, []), ('logo', 6, []), ('text', 1, [])], 2, [7, 5, 6, 7]), ([], 3, []), ([('a', 3, [])], 1, [3]), ([('a', 1, []), ('b', 2, []), ('c', 3, [])], 1, [1, 3, 6]), ([('a', 1, []), ('b', 2, []), ('c', 3, [])], 9, [1, 2, 3]), ([('z', 4, ['y']), ('y', 1, ['x']), ('x', 2, []), ('w', 3, ['x']), ('v', 3, [])], 2, [7, 3, 2, 6, 3]), ([('a', 2, []), ('b', 2, []), ('c', 1, ['a', 'b']), ('d', 5, []), ('e', 1, ['c'])], 2, [2, 2, 3, 7, 4]), ([('t0', 4, []), ('t1', 4, ['t2', 't3']), ('t2', 1, []), ('t3', 2, ['t2']), ('t4', 2, ['t12']), ('t5', 1, []), ('t6', 5, ['t10', 't3']), ('t7', 2, []), ('t8', 1, []), ('t9', 2, []), ('t10', 2, ['t3']), ('t11', 2, ['t5', 't10']), ('t12', 2, ['t2', 't3']), ('t13', 3, [])], 3, [4, 7, 1, 3, 11, 1, 11, 3, 4, 6, 6, 8, 9, 11])):
        t.case(f"team_plan({tasks}, {people})", team_plan, (tasks, people), expected)


def _test_wake(t):
    for costs, jobs, expected in (([9, 2, 7, 3, 1], [(0, 2), (2, 3)], 5), ([5, 4], [], 0), ([3], [(0, 0)], 3), ([0, 0, 5], [(0, 1), (2, 2)], 5), ([5, 9, 5], [(0, 1), (1, 2)], 9), ([5, 11, 5], [(0, 1), (1, 2)], 10), ([5, 2, 6, 10, 0, 1, 8, 1], [(5, 7), (0, 4), (3, 3), (1, 4), (6, 6), (3, 3)], 18), ([8, 6, 0, 9, 1, 3, 10, 10, 9], [(0, 4), (6, 6), (3, 3), (8, 8), (4, 7), (2, 6)], 28), ([1, 9, 4, 8, 10, 2, 1, 9, 9, 10], [(3, 5), (1, 5), (1, 5), (0, 4), (3, 6), (8, 9)], 12), ([12, 5, 7, 9, 7, 5, 4, 3, 12, 2], [(3, 3), (9, 9), (8, 9), (5, 8), (4, 8), (1, 1)], 19)):
        t.case(f"cheapest_wake_ups({costs}, {jobs})", cheapest_wake_ups, (costs, jobs), expected)
    rng = random.Random(15)
    costs = [rng.randrange(1, 1000) for _ in range(100000)]
    jobs = [(start, min(99999, start + rng.randrange(5, 6000))) for start in (rng.randrange(100000) for _ in range(100000))]
    label = "100000 hours, 100000 jobs"
    got = t.call(label, cheapest_wake_ups, costs, jobs)
    t.ok(label, got == 40319, f"expected 40319, got {got!r}")
    label = "100000 hours, one job from the first to the last hour, and one in the last hour"
    got = t.call(label, cheapest_wake_ups, costs, [(0, 99999), (99999, 99999)])
    t.ok(label, got == costs[-1], f"expected {costs[-1]}, got {got!r}")


if __name__ == "__main__":
    _check_all("Checkpoint 15", [
        (heating, _test_heating, (), ()),
        (release_notes, _test_notes, (), ()),
        (bounce, _test_bounce, (), ()),
        (weakest, _test_weakest, (), ()),
        (team_plan, _test_plan, (), ()),
        (cheapest_wake_ups, _test_wake, (), ()),
    ])
