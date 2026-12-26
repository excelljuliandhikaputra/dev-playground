"""
Checkpoint 17 - Fairness, Time, Testing & Indonesian (UNSOLVED)
Checkpoint 17 - Keadilan, Waktu, Testing & Bahasa Indonesia (BELUM DIKERJAKAN)
=====================================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 81-84 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_17_unsolved.py
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 81-84. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_17_unsolved.py
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Only use the standard library. Never change the data you receive. No hardcoding. Don't edit the checker.
      Hanya pakai library standar. Jangan ubah data yang kamu terima. Jangan hardcode. Jangan ubah checker.
    - Some tests are big. A right answer that is too slow gets stopped.
      Beberapa tesnya besar. Jawaban benar yang terlalu lambat akan dihentikan.
Save your answers as checkpoint_17_solved.py. / Simpan jawabanmu sebagai checkpoint_17_solved.py.
"""

import random
import re
from datetime import datetime, timedelta
from itertools import combinations

HOURS = ["satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas", "dua belas"]
MINUTES = {"lima": 5, "sepuluh": 10, "seperempat": 15, "dua puluh": 20, "dua puluh lima": 25}
# part of the day -> (first hour, hour in which it is over); 28 = 4:00 in the next morning
# bagian hari -> (jam pertama, jam saat ia berakhir); 28 = 4:00 pagi berikutnya
PARTS = {"pagi": (1, 11), "siang": (10, 16), "sore": (15, 19), "malam": (18, 28)}


def night_minutes(begin, end):
    """
    Task 1 / Soal 1
    EN: Whoever works at night gets more money. begin and end are texts like "2026-12-26T20:30". Return how
        many minutes between them are at night, that is from 22:00 to 06:00. A guard's shift can last several
        days, and a machine can run for many years.
    ID: Siapa yang bekerja di malam hari mendapat uang lebih. begin dan end adalah teks seperti
        "2026-12-26T20:30". Kembalikan berapa menit di antaranya yang termasuk malam, yaitu dari 22:00 sampai
        06:00. Shift seorang penjaga bisa berlangsung beberapa hari, dan sebuah mesin bisa berjalan
        bertahun-tahun.
    Example / Contoh: night_minutes("2026-12-26T20:30", "2026-12-26T23:15")   -> 75
    """
    pass


def pantun(text):
    """
    Task 2 / Soal 2
    EN: Is this a pantun? Look at each line of the text that contains letters:
            - Its number of syllables: every vowel (a, e, i, o, u, also as a capital letter) counts as one.
            - Its sound at the end: the letters of its last word, from the last vowel of this word to its end
              ("ikan," -> "an").
        Lines with the same sound get the same letter: the first sound is A, the next new one is B, and so on.
        Return a tuple: list of the numbers of syllables, all letters as one text, and True or False. It is a
        pantun if there are 4 lines, each with 8 to 12 syllables, and the letters are ABAB. (Every last word
        has a vowel, and there are at most 26 sounds.)
    ID: Apakah ini pantun? Lihat setiap baris dari teks yang berisi huruf:
            - Jumlah suku katanya: setiap vokal (a, e, i, o, u, juga sebagai huruf besar) dihitung satu.
            - Bunyi akhirnya: huruf-huruf dari kata terakhirnya, dari vokal terakhir kata ini sampai akhir
              ("ikan," -> "an").
        Baris dengan bunyi yang sama mendapat huruf yang sama: bunyi pertama adalah A, bunyi baru berikutnya
        B, dan seterusnya. Kembalikan tuple: list berisi jumlah suku kata, semua hurufnya sebagai satu teks,
        dan True atau False. Itu pantun kalau ada 4 baris, masing-masing 8 sampai 12 suku kata, dan hurufnya
        ABAB. (Setiap kata terakhir punya vokal, dan paling banyak ada 26 bunyi.)
    Example / Contoh: pantun("Beli ikan,\\nmakan roti.\\n\\nBukan!")   -> ([4, 4, 2], "ABA", False)
    """
    pass


def guilty_pairs(runs):
    """
    Task 3 / Soal 3
    EN: An app only crashes if two settings come together, and you don't know which ones. runs is a list of
        tuples (settings, worked): settings is a dictionary setting -> value (both are texts), worked is True
        or False. A pair consists of two settings with their values. It is suspicious if it is part of every
        run that didn't work, and of no run that worked. Return the sorted list of all suspicious pairs. A
        pair looks like (("browser", "Edge"), ("language", "id")), with the settings in alphabetical order. If
        every run worked, return an empty list.
    ID: Sebuah aplikasi hanya crash kalau dua pengaturan bertemu, dan kamu tidak tahu yang mana. runs adalah
        list berisi tuple (settings, worked): settings adalah dictionary pengaturan -> nilai (keduanya teks),
        worked bernilai True atau False. Sebuah pasangan terdiri dari dua pengaturan dengan nilainya. Ia
        mencurigakan kalau menjadi bagian dari setiap percobaan yang gagal, dan tidak ada di percobaan mana
        pun yang berhasil. Kembalikan list urut berisi semua pasangan yang mencurigakan. Sebuah pasangan
        terlihat seperti (("browser", "Edge"), ("language", "id")), dengan pengaturan menurut alfabet. Kalau
        semua percobaan berhasil, kembalikan list kosong.
    Example / Contoh: guilty_pairs([({"browser": "Edge", "dark": "on", "language": "id"}, False), ({"browser":
    "Edge", "dark": "on", "language": "en"}, True), ({"browser": "Opera", "dark": "on", "language": "id"},
    True)])
                      -> [(("browser", "Edge"), ("language", "id"))]
    """
    pass


def read_clock(text):
    """
    Task 4 / Soal 4
    EN: Turn a spoken time in small letters into "HH:MM". It is built like this:
            - perhaps "jam" or "pukul",
            - then "setengah" and an hour ("setengah delapan" is 7:30, half an hour BEFORE eight), or an hour,
              perhaps followed by "lewat" (after) or "kurang" (before) and minutes,
            - then the part of the day.
        The lists HOURS, MINUTES, and PARTS are at the top of this file. The hours 1 to 12 come twice a day:
        take the time that is in this part of the day (the last hour in PARTS isn't part of it any more). If
        there is none, return None.
    ID: Ubah waktu yang diucapkan, dengan huruf kecil, menjadi "HH:MM". Susunannya seperti ini:
            - mungkin "jam" atau "pukul",
            - lalu "setengah" dan sebuah jam ("setengah delapan" adalah 7:30, setengah jam SEBELUM delapan),
              atau sebuah jam, mungkin diikuti "lewat" atau "kurang" dan menit,
            - lalu bagian harinya.
        Daftar HOURS, MINUTES, dan PARTS ada di bagian atas file ini. Jam 1 sampai 12 muncul dua kali sehari:
        ambil waktu yang ada di bagian hari ini (jam terakhir di PARTS sudah tidak termasuk). Kalau tidak ada,
        kembalikan None.
    Example / Contoh: read_clock("jam setengah delapan malam")   -> "19:30",   read_clock("dua belas lewat
        lima siang")   -> "12:05",   read_clock("jam tujuh siang")
        -> None
    """
    pass


def boss_can_choose(ballots):
    """
    Task 5 / Soal 5
    EN: ballots is a list of lists: each person puts all options in order, the favorite first. The number of
        people is odd. The boss lets them vote like this: the first option against the second one, then the
        winner against the third one, and so on; whoever wins the last vote is chosen. In each vote, the
        option wins that more people put before the other one. The boss doesn't vote, but decides in which
        order the options come. Return the sorted list of all options that can win if the boss chooses a
        suitable order. There can be 40 options, so you can't try all orders.
    ID: ballots adalah list berisi list: setiap orang mengurutkan semua pilihan, yang favorit dulu. Jumlah
        orangnya ganjil. Bos membiarkan mereka memilih seperti ini: pilihan pertama melawan yang kedua, lalu
        pemenangnya melawan yang ketiga, dan seterusnya; yang memenangkan pemungutan suara terakhir terpilih.
        Di setiap pemungutan suara, yang menang adalah pilihan yang oleh lebih banyak orang diletakkan sebelum
        yang lain. Bos tidak ikut memilih, tapi menentukan urutan pilihannya. Kembalikan list urut berisi
        semua pilihan yang bisa menang kalau bos memilih urutan yang cocok. Bisa ada 40 pilihan, jadi kamu
        tidak bisa mencoba semua urutan.
    Example / Contoh: boss_can_choose([["beach", "city", "lake", "zoo"], ["city", "lake", "beach", "zoo"],
        ["lake", "beach", "city", "zoo"]])
        -> ["beach", "city", "lake"]
    """
    pass


def coin_row(coins):
    """
    Task 6 / Soal 6 (Challenge)
    EN: Coins lie in a row; coins is the list of their values. Two players take turns, and each time a player
        takes either the first or the last coin of the row, until none is left. Both play as well as possible.
        Return how much the player who begins gets. There can be 600 coins.
    ID: Koin-koin terletak berjajar; coins adalah list berisi nilainya. Dua pemain bergantian, dan setiap kali
        seorang pemain mengambil koin pertama atau koin terakhir dari barisan, sampai tidak ada yang tersisa.
        Keduanya bermain sebaik mungkin. Kembalikan berapa yang didapat pemain yang mulai. Bisa ada 600 koin.
    Example / Contoh: coin_row([5, 100, 20, 10])
        -> 110   (first 10; then the other one must open the way to the 100 / pertama 10; lalu yang lain harus
           membuka jalan ke 100)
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


def _test_night(t):
    for begin, end, expected in (('2026-12-26T20:30', '2026-12-26T23:15', 75), ('2026-12-26T08:00', '2026-12-26T17:00', 0), ('2026-12-26T01:10', '2026-12-26T05:50', 280), ('2026-12-26T01:10', '2026-12-26T09:00', 290), ('2026-12-31T21:00', '2027-01-01T07:00', 480), ('2026-12-26T22:00', '2026-12-27T06:00', 480), ('2026-12-26T06:00', '2026-12-26T22:00', 0), ('2028-02-27T23:30', '2028-03-02T00:45', 1515), ('2026-05-05T05:05', '2026-05-05T05:05', 0), ('2026-01-10T03:00', '2026-01-13T23:00', 1680), ('1990-04-01T00:00', '2026-12-26T12:00', 6441000)):
        t.case(f"night_minutes({begin!r}, {end!r})", night_minutes, (begin, end), expected)


def _test_pantun(t):
    for text, expected in (('Beli ikan,\nmakan roti.\n\nBukan!', ([4, 4, 2], 'ABA', False)), ('Pergi ke pasar membeli ikan,\nIkan dibakar di atas bara;\nKalau soalnya susah dikerjakan,\nCoba sedikit lalu bicara.', ([10, 10, 12, 10], 'ABAB', True)), ('Pergi ke pasar membeli ikan,\nIkan dibakar di atas bara;\nKalau soalnya susah dikerjakan,\nCoba sedikit lalu berhenti.', ([10, 10, 12, 10], 'ABAC', False)), ('Pergi ke pasar membeli ikan,\nIkan dibakar di atas bara;\nKalau soalnya susah dikerjakan,\nCoba sedikit lalu bicara.\nPergi ke pasar membeli ikan,', ([10, 10, 12, 10, 10], 'ABABA', False)), ('  PERGI KE PASAR MEMBELI IKAN,\n\n --- \nIKAN DIBAKAR DI ATAS BARA;\n\n --- \nKALAU SOALNYA SUSAH DIKERJAKAN,\n\n --- \nCOBA SEDIKIT LALU BICARA.', ([10, 10, 12, 10], 'ABAB', True)), ('', ([], '', False)), ('Jalan-jalan ke kota tua,\nNaik kereta duduk di depan;\nBelajar coding bersama semua,\nError hilang karena kesabaran.', ([9, 10, 11, 11], 'ABAB', True)), ('Pergi ke pasar membeli ikan,\nIkan dibakar di atas bara;\nKalau soalnya susah dikerjakan,\nCoba bicara.', ([10, 10, 12, 5], 'ABAB', False)), ('Naik perahu ke Bali,\nIkan dibakar di atas bara;\nSatu dua tiga kali,\nCoba sedikit lalu bicara.', ([8, 10, 8, 10], 'ABAB', True)), ('Naik kapal ke Bali,\nIkan dibakar di atas bara;\nSatu dua tiga kali,\nCoba sedikit lalu bicara.', ([7, 10, 8, 10], 'ABAB', False)), ('Makan roti\nburung terbang\nsetiap pagi\nbunyi gong', ([4, 4, 5, 3], 'ABAC', False)), ('Ini\nItu\nApa\nIni', ([2, 2, 2, 2], 'ABCA', False)), ('Pergi ke pasar membeli ikan yang segar,\nIkan dibakar di atas bara;\nJangan mudah menyerah saat belajar,\nCoba sedikit lalu bicara.', ([13, 10, 12, 10], 'ABAB', False))):
        t.case(f"pantun({text!r})", pantun, (text,), expected)


def _test_pairs(t):
    for runs, expected in (([({'browser': 'Edge', 'dark': 'on', 'language': 'id'}, False), ({'browser': 'Edge', 'dark': 'on', 'language': 'en'}, True), ({'browser': 'Opera', 'dark': 'on', 'language': 'id'}, True)], [(('browser', 'Edge'), ('language', 'id'))]), ([], []), ([({'browser': 'Edge', 'dark': 'on', 'language': 'en'}, True)], []), ([({'browser': 'Edge', 'dark': 'on', 'language': 'id'}, False)], [(('browser', 'Edge'), ('dark', 'on')), (('browser', 'Edge'), ('language', 'id')), (('dark', 'on'), ('language', 'id'))]), ([({'browser': 'Edge', 'dark': 'on', 'language': 'id'}, False), ({'browser': 'Opera', 'dark': 'on', 'language': 'id'}, False)], [(('dark', 'on'), ('language', 'id'))]), ([({'browser': 'Edge', 'dark': 'on', 'language': 'id'}, False), ({'browser': 'Edge', 'dark': 'on', 'language': 'id'}, True)], []), ([({'size': 'large', 'network': '4G', 'browser': 'Firefox', 'language': 'en', 'dark': 'off'}, True), ({'size': 'large', 'browser': 'Edge', 'language': 'en', 'dark': 'off', 'network': '4G'}, True), ({'dark': 'on', 'network': 'wifi', 'language': 'id', 'browser': 'Edge', 'size': 'large'}, True), ({'size': 'small', 'dark': 'off', 'browser': 'Opera', 'language': 'id', 'network': '4G'}, False), ({'size': 'large', 'network': 'wifi', 'dark': 'on', 'browser': 'Opera', 'language': 'en'}, True), ({'size': 'small', 'network': '4G', 'dark': 'on', 'browser': 'Edge', 'language': 'id'}, False), ({'size': 'large', 'browser': 'Firefox', 'network': '4G', 'dark': 'on', 'language': 'en'}, True), ({'network': 'wifi', 'size': 'small', 'dark': 'off', 'browser': 'Firefox', 'language': 'en'}, True), ({'dark': 'on', 'language': 'id', 'size': 'large', 'network': '4G', 'browser': 'Opera'}, True), ({'network': 'wifi', 'browser': 'Opera', 'size': 'small', 'dark': 'off', 'language': 'en'}, True), ({'language': 'en', 'size': 'large', 'network': '4G', 'dark': 'on', 'browser': 'Edge'}, True), ({'dark': 'off', 'network': '4G', 'language': 'en', 'size': 'large', 'browser': 'Firefox'}, True), ({'language': 'id', 'browser': 'Edge', 'dark': 'off', 'size': 'small', 'network': '4G'}, False), ({'browser': 'Firefox', 'language': 'en', 'network': 'wifi', 'size': 'large', 'dark': 'off'}, True)], [(('language', 'id'), ('size', 'small')), (('network', '4G'), ('size', 'small'))]), ([({'network': '4G', 'browser': 'Edge', 'size': 'small', 'dark': 'off', 'language': 'id'}, True), ({'browser': 'Firefox', 'size': 'small', 'dark': 'off', 'network': 'wifi', 'language': 'en'}, True), ({'browser': 'Firefox', 'language': 'id', 'network': 'wifi', 'dark': 'on', 'size': 'small'}, False), ({'dark': 'on', 'network': '4G', 'browser': 'Opera', 'size': 'small', 'language': 'en'}, True), ({'dark': 'off', 'network': 'wifi', 'size': 'small', 'browser': 'Opera', 'language': 'en'}, True), ({'language': 'en', 'network': '4G', 'dark': 'on', 'size': 'small', 'browser': 'Edge'}, True), ({'language': 'en', 'dark': 'on', 'network': 'wifi', 'size': 'large', 'browser': 'Firefox'}, True), ({'dark': 'off', 'network': '4G', 'size': 'large', 'language': 'en', 'browser': 'Opera'}, True), ({'network': '4G', 'browser': 'Firefox', 'size': 'small', 'dark': 'off', 'language': 'en'}, True)], [(('browser', 'Firefox'), ('language', 'id')), (('dark', 'on'), ('language', 'id')), (('language', 'id'), ('network', 'wifi'))]), ([({'b': '1'}, False)], []), ([({'b': '1', 'a': '1'}, False), ({'a': '1', 'b': '1', 'c': '2'}, False), ({'a': '1'}, True)], [(('a', '1'), ('b', '1'))]), ([({'a': '1', 'b': '2'}, False), ({'a': '2', 'b': '1'}, False)], [])):
        t.case(f"guilty_pairs({runs})", guilty_pairs, (runs,), expected)


def _test_clock(t):
    for text, expected in (('jam setengah delapan malam', '19:30'), ('dua belas lewat lima siang', '12:05'), ('jam tujuh siang', None), ('pukul dua belas malam', '00:00'), ('jam satu kurang lima malam', '00:55'), ('jam setengah satu siang', '12:30'), ('setengah satu malam', '00:30'), ('jam enam sore', '18:00'), ('jam tujuh sore', None), ('pukul empat pagi', '04:00'), ('jam empat malam', None), ('jam tiga lewat dua puluh lima malam', '03:25'), ('sebelas pagi', None), ('jam sebelas kurang seperempat pagi', '10:45'), ('jam dua kurang dua puluh siang', '13:40'), ('pukul lima lewat seperempat sore', '17:15'), ('jam satu pagi', '01:00'), ('jam dua belas kurang dua puluh lima malam', '23:35'), ('setengah empat sore', '15:30'), ('jam setengah sebelas malam', '22:30'), ('jam sepuluh lewat sepuluh siang', '10:10'), ('jam enam malam', '18:00'), ('jam satu kurang seperempat pagi', None)):
        t.case(f"read_clock({text!r})", read_clock, (text,), expected)


def _test_boss(t):
    for ballots, expected in (([['beach', 'city', 'lake', 'zoo'], ['city', 'lake', 'beach', 'zoo'], ['lake', 'beach', 'city', 'zoo']], ['beach', 'city', 'lake']), ([['a']], ['a']), ([['p', 't', 'r', 'q', 's'], ['t', 's', 'p', 'q', 'r'], ['s', 'q', 'p', 't', 'r']], ['p', 's', 't']), ([['q', 's', 'p', 't', 'r'], ['t', 'p', 'q', 'r', 's'], ['s', 'p', 't', 'q', 'r']], ['p', 'q', 's', 't']), ([['r', 't', 'q', 'u', 'p', 's'], ['p', 's', 'r', 'q', 't', 'u'], ['u', 'q', 't', 'p', 'r', 's'], ['t', 'r', 's', 'u', 'p', 'q'], ['q', 'u', 's', 'p', 't', 'r']], ['p', 'q', 'r', 't', 'u']), ([['p', 't', 's', 'q', 'r'], ['t', 'r', 'p', 's', 'q'], ['s', 'r', 'p', 't', 'q']], ['p', 'r', 's', 't']), ([['b', 'a']], ['b']), ([['a', 'b', 'c'], ['c', 'b', 'a'], ['b', 'a', 'c']], ['b']), ([['p', 'r', 'q', 's'], ['r', 's', 'q', 'p'], ['s', 'q', 'r', 'p']], ['r']), ([['p', 't', 's', 'q', 'r'], ['s', 'p', 'r', 't', 'q'], ['s', 't', 'q', 'p', 'r']], ['s']), ([['u', 'p', 'r', 'q', 's', 't'], ['p', 's', 'u', 'r', 't', 'q'], ['u', 'r', 't', 'q', 'p', 's'], ['p', 'u', 't', 'r', 's', 'q'], ['s', 'u', 'p', 'r', 'q', 't']], ['u']), ([['u', 'p', 's', 'q', 't', 'r'], ['s', 't', 'q', 'r', 'p', 'u'], ['q', 'r', 't', 'u', 'p', 's']], ['p', 'q', 'r', 's', 't', 'u']), ([['s', 't', 'q', 'u', 'r', 'p'], ['t', 'u', 'p', 'q', 'r', 's'], ['q', 'p', 't', 'u', 's', 'r'], ['q', 'u', 't', 'r', 'p', 's'], ['p', 'u', 's', 'r', 't', 'q'], ['u', 't', 'q', 'p', 'r', 's'], ['t', 's', 'p', 'r', 'q', 'u']], ['t']), ([['s', 'r', 'q', 'p', 't'], ['p', 'q', 'r', 't', 's'], ['t', 'q', 'p', 's', 'r'], ['r', 's', 'p', 't', 'q'], ['p', 's', 'r', 't', 'q']], ['p']), ([['r', 'u', 't', 'q', 's', 'p'], ['q', 'p', 'r', 'u', 's', 't'], ['r', 'p', 't', 's', 'u', 'q']], ['r'])):
        t.case(f"boss_can_choose({ballots})", boss_can_choose, (ballots,), expected)
    names = [f"option {number:02}" for number in range(40)]
    ballots = [names, names[1:20] + names[:1] + names[20:], names[2:20] + names[:2] + names[20:][::-1]]
    t.case("40 options / 40 pilihan", boss_can_choose, (ballots,), ['option 00', 'option 01', 'option 02', 'option 03', 'option 04', 'option 05', 'option 06', 'option 07', 'option 08', 'option 09', 'option 10', 'option 11', 'option 12', 'option 13', 'option 14', 'option 15', 'option 16', 'option 17', 'option 18', 'option 19'])


def _test_coins(t):
    for coins, expected in (([5, 100, 20, 10], 110), ([], 0), ([7], 7), ([1, 2], 2), ([1, 100, 1], 2), ([3, 9, 1, 2], 11), ([8, 15, 3, 7], 22), ([2, 2, 2, 2, 2], 6), ([12, 7, 15, 29, 9, 5], 46), ([14, 30, 25, 15, 15, 8, 4], 58), ([29, 21, 2, 2, 2, 17, 17, 8, 29, 29], 85), ([29, 21, 9, 15, 8, 22, 6, 30, 4, 21, 16], 72)):
        t.case(f"coin_row({coins})", coin_row, (coins,), expected)
    rng = random.Random(17)
    t.case("600 coins / koin", coin_row, ([rng.randrange(1, 1000) for _ in range(600)],), 153967)


if __name__ == "__main__":
    _check_all("Checkpoint 17", [
        (night_minutes, _test_night, (), ()),
        (pantun, _test_pantun, (), ()),
        (guilty_pairs, _test_pairs, (), ()),
        (read_clock, _test_clock, (), ()),
        (boss_can_choose, _test_boss, (), ()),
        (coin_row, _test_coins, (), ()),
    ])
