"""
Topic 75 - Software Projects Exercises (UNSOLVED)
Topik 75 - Latihan Proyek Software (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python project_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python project_exercises_solved.py --forecast
       Your Exercise 9 plays a group project thousands of times. When will it really be finished?
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python project_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python project_exercises_solved.py --forecast
       Soal 9 buatanmu memainkan sebuah proyek kelompok ribuan kali. Kapan proyeknya benar-benar selesai?

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Decimal numbers may be off by a tiny bit. / Angka desimal boleh meleset sedikit sekali.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as project_exercises_solved.py. / Simpan jawabanmu sebagai project_exercises_solved.py.
"""

import itertools
import math
import random
import re
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def estimate(tasks):
    """
    Exercise 1 / Soal 1: Three guesses are better than one (PERT).
    EN: Nobody knows how long a task will take. So ask for three numbers: tasks is a list of tuples (best,
        likely, worst), in days. For one task, the expected time is (best + 4 * likely + worst) / 6, and the
        uncertainty is (worst - best) / 6. The tasks are done one after another. For the whole project, add up
        the expected times. But don't add up the uncertainties: too long and too short partly cancel each
        other out, so add up their squares and take the square root. Return the tuple (expected, uncertainty)
        of the whole project.
    ID: Tidak ada yang tahu berapa lama sebuah tugas akan berlangsung. Jadi minta tiga angka: tasks adalah
        list berisi tuple (best, likely, worst), dalam hari. Untuk satu tugas, waktu yang diharapkan adalah
        (best + 4 * likely + worst) / 6, dan ketidakpastiannya (worst - best) / 6. Tugas-tugasnya dikerjakan
        satu per satu. Untuk seluruh proyek, jumlahkan waktu yang diharapkan. Tapi jangan jumlahkan
        ketidakpastiannya: terlalu lama dan terlalu cepat sebagian saling menghapus, jadi jumlahkan kuadratnya
        lalu ambil akarnya. Kembalikan tuple (expected, uncertainty) untuk seluruh proyek.
    Example / Contoh: estimate([(1, 4, 19), (2, 5, 26)])
        -> (14.0, 5.0)   (6 + 8 days, and the root of 3 * 3 + 4 * 4)
    """
    pass


def sprints_left(finished, points):
    """
    Exercise 2 / Soal 2: "How long will it take?" (velocity)
    EN: Many teams work in sprints of two weeks, and give every task points for its size. finished is a list:
        how many points the team finished in each sprint until now (at least one sprint). `points` are left.
        Return a tuple with three whole numbers, always rounded up: how many more sprints the team needs
            1. if every sprint is like the best one until now,
            2. if every sprint is like the average of the last three (or of all, if there are fewer than three),
            3. if every sprint is like the worst one until now.
        If a speed is 0, the team never gets there: put None in this place.
    ID: Banyak tim bekerja dalam sprint dua mingguan, dan memberi setiap tugas poin sesuai ukurannya. finished
        adalah list: berapa poin yang diselesaikan tim di setiap sprint sampai sekarang (minimal satu sprint).
        Masih tersisa `points` poin. Kembalikan tuple berisi tiga bilangan bulat, selalu dibulatkan ke atas:
        berapa sprint lagi yang dibutuhkan tim
            1. kalau setiap sprint seperti yang terbaik sampai sekarang,
            2. kalau setiap sprint seperti rata-rata tiga sprint terakhir (atau semuanya, kalau kurang dari tiga),
            3. kalau setiap sprint seperti yang terburuk sampai sekarang.
        Kalau kecepatannya 0, tim tidak pernah sampai: isi None di tempat itu.
    Example / Contoh: sprints_left([20, 35, 25, 30], 100)   -> (3, 4, 5)
    """
    pass


def burndown(points, events, days):
    """
    Exercise 3 / Soal 3: Why does the line go up again? (burndown chart)
    EN: At the beginning of a sprint, `points` points are open. events is a list of tuples (day, kind, size):
        kind "done" means that a task of this size was finished on this day, "added" means that somebody added
        a task, and "reopened" means that a finished task came back because of a bug. The events are in any
        order. Return a list with the open points at the end of day 1, day 2, ..., until day `days`.
    ID: Di awal sprint, ada `points` poin yang terbuka. events adalah list berisi tuple (day, kind, size):
        kind "done" berarti sebuah tugas sebesar ini selesai pada hari itu, "added" berarti seseorang menambah
        tugas, dan "reopened" berarti tugas yang sudah selesai kembali karena ada bug. Urutan events bebas.
        Kembalikan list berisi poin yang masih terbuka di akhir hari 1, hari 2, ..., sampai hari `days`.
    Example / Contoh: burndown(20, [(1, "done", 3), (2, "added", 5), (4, "done", 8)], 4)   -> [17, 22, 22, 14]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def next_version(version, messages):
    """
    Exercise 4 / Soal 4: From commits to a version number (semantic versioning).
    EN: A version like "2.4.1" has three numbers: major.minor.patch. messages are the commit messages since
        this version. Many teams write them like this:  type: text  or  type(part): text  for example "fix:
        wrong total" or "feat(login): stay signed in".
            - A "!" before the ":" ("feat!: ..." or "refactor(api)!: ..."), or a line that begins with
              "BREAKING CHANGE:", means that old programs may stop working: major + 1, minor and patch become
              0.
            - The type feat is a new feature: minor + 1, and patch becomes 0.
            - The type fix is a repaired bug: patch + 1.
            - Everything else (docs, test, "Merge branch ...") changes nothing.
        Only the most important change counts, and it counts once. Return the new version.
    ID: Versi seperti "2.4.1" punya tiga angka: major.minor.patch. messages adalah pesan commit sejak versi
        ini. Banyak tim menulisnya seperti ini:  type: teks  atau  type(bagian): teks  misalnya "fix: wrong
        total" atau "feat(login): stay signed in".
            - Tanda "!" sebelum ":" ("feat!: ..." atau "refactor(api)!: ..."), atau baris yang dimulai dengan
              "BREAKING CHANGE:", berarti program lama mungkin berhenti berfungsi: major + 1, minor dan patch
              menjadi 0.
            - Type feat adalah fitur baru: minor + 1, dan patch menjadi 0.
            - Type fix adalah bug yang diperbaiki: patch + 1.
            - Yang lain (docs, test, "Merge branch ...") tidak mengubah apa-apa.
        Hanya perubahan yang paling penting yang dihitung, dan dihitung satu kali. Kembalikan versi yang baru.
    Example / Contoh: next_version("2.4.1", ["fix: wrong total", "feat(login): stay signed in", "fix: typo"])
        -> "2.5.0"
    """
    pass


def sort_versions(versions):
    """
    Exercise 5 / Soal 5: Is 1.10 newer than 1.9?
    EN: Return the versions sorted from the oldest to the newest. Compare major, then minor, then patch as
        numbers. A version can also have a "-" with a pre-release behind it, like "2.0.0-beta.2":
            - It is older than the same version without it: 2.0.0-beta.2 comes before 2.0.0.
            - For two pre-releases of the same version, compare the parts between the dots from left to right.
              If both parts are numbers, compare them as numbers. If both are texts, compare them as texts. A
              number comes before a text.
            - If all parts are the same until one of them ends, the shorter one comes first: beta comes before beta.2.
    ID: Kembalikan versi-versinya, diurutkan dari yang paling lama ke yang paling baru. Bandingkan major, lalu
        minor, lalu patch sebagai angka. Versi juga bisa punya "-" dengan pre-release di belakangnya, seperti
        "2.0.0-beta.2":
            - Ia lebih lama dari versi yang sama tanpa itu: 2.0.0-beta.2 datang sebelum 2.0.0.
            - Untuk dua pre-release dari versi yang sama, bandingkan bagian di antara titik dari kiri ke
              kanan. Kalau kedua bagian berupa angka, bandingkan sebagai angka. Kalau keduanya teks,
              bandingkan sebagai teks. Angka datang sebelum teks.
            - Kalau semua bagian sama sampai salah satunya habis, yang lebih pendek datang dulu: beta datang
              sebelum beta.2.
    Example / Contoh: sort_versions(["1.10.0", "1.9.3", "1.10.0-rc.1"])   -> ["1.9.3", "1.10.0-rc.1", "1.10.0"]
    """
    pass


def flow(tasks, days):
    """
    Exercise 6 / Soal 6: Everything is started, nothing is finished (Little's law).
    EN: tasks is a list of tuples (start, end): the times, in days, when the work on a task began and when it
        was finished. end is None if it isn't finished yet. We watched the team from time 0 to time `days`,
        and every start and end is in this period. Return a tuple with three numbers:
            1. lead: how many days a finished task took on average (None if no task is finished),
            2. rate: how many tasks were finished per day,
            3. open: how many tasks were in progress at the same time, on average over all days. (Add up for
               how long each task was in progress, and divide by the days.)
        If the team works steadily, lead is about open / rate. So if you start less at the same time,
        everything is finished faster.
    ID: tasks adalah list berisi tuple (start, end): waktu, dalam hari, saat sebuah tugas mulai dikerjakan dan
        saat selesai. end bernilai None kalau belum selesai. Kita mengamati tim dari waktu 0 sampai waktu
        `days`, dan setiap start dan end ada di dalam periode ini. Kembalikan tuple berisi tiga angka:
            1. lead: berapa hari rata-rata yang dibutuhkan tugas yang selesai (None kalau tidak ada yang selesai),
            2. rate: berapa tugas yang selesai per hari,
            3. open: berapa tugas yang sedang dikerjakan pada saat yang sama, rata-rata di semua hari.
               (Jumlahkan berapa lama setiap tugas sedang dikerjakan, lalu bagi dengan jumlah hari.)
        Kalau timnya bekerja stabil, lead kira-kira open / rate. Jadi kalau kamu memulai lebih sedikit
        sekaligus, semuanya selesai lebih cepat.
    Example / Contoh: flow([(0, 4), (2, 5), (3, None)], 5)   -> (3.5, 0.4, 1.8)
    """
    pass


def bus_factor(knows):
    """
    Exercise 7 / Soal 7: What if Ani gets sick? (bus factor)
    EN: knows is a dictionary: for every file, a list of the people who understand it. Return the smallest
        number of people who only have to be away at the same time, so that nobody is left for more than half
        of the files. There is at least one file, and there are at most 12 people.
    ID: knows adalah dictionary: untuk setiap file, list berisi orang-orang yang memahaminya. Kembalikan
        jumlah orang terkecil yang cukup tidak hadir pada saat yang sama, supaya lebih dari separuh file tidak
        punya siapa-siapa lagi. Minimal ada satu file, dan paling banyak ada 12 orang.
    Example / Contoh: bus_factor({"login.py": ["Ani"], "cart.py": ["Ani", "Budi"], "pay.py": ["Budi", "Citra",
        "Dewi"]})
        -> 2
    """
    pass


def worth_it(risks):
    """
    Exercise 8 / Soal 8: Which worry deserves money? (risk management)
    EN: risks is a list of tuples (name, chance, damage, price, chance_after). Without doing anything, a
        problem comes with a probability of `chance` percent and costs `damage`. You can pay `price` now, and
        then the probability is only `chance_after` percent. A risk is worth its price if this makes the
        expected damage smaller by more than the price. (Expected damage: 20 percent of 500 is 100.) Return
        the names of these risks, the one that saves the most first. If two save the same, sort them by name.
    ID: risks adalah list berisi tuple (name, chance, damage, price, chance_after). Tanpa berbuat apa-apa,
        sebuah masalah datang dengan peluang `chance` persen dan menghabiskan `damage`. Kamu bisa membayar
        `price` sekarang, lalu peluangnya hanya `chance_after` persen. Sebuah risiko layak dibayar kalau
        kerugian yang diharapkan berkurang lebih banyak daripada price-nya. (Kerugian yang diharapkan: 20
        persen dari 500 adalah 100.) Kembalikan nama risiko-risiko ini, yang paling menghemat dulu. Kalau dua
        risiko menghemat sama banyak, urutkan menurut nama.
    Example / Contoh: worth_it([("no backup", 10, 5000, 100, 1), ("rain", 50, 20, 15, 0)])
        -> ["no backup"]   (saves 450 for 100; the other one saves 10 for 15)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def finish_chance(tasks, deadline, rounds):
    """
    Exercise 9 / Soal 9 (Challenge): Play the project 20,000 times (Monte Carlo).
    EN: tasks is a dictionary: name -> (best, likely, worst, needs). needs is a list with the names of the
        tasks that have to be finished before this one can start. There are enough people, so everything that
        can start does start immediately. In every round, give each task a random duration with
        random.triangular(best, worst, likely), and find out when the last task is finished. Return the share
        of the rounds (0.0 to 1.0) in which this was not later than `deadline`. The tasks can be in any order
        in the dictionary, and there are no circles.
    ID: tasks adalah dictionary: nama -> (best, likely, worst, needs). needs adalah list berisi nama tugas
        yang harus selesai sebelum tugas ini bisa mulai. Orangnya cukup, jadi semua yang bisa mulai langsung
        mulai. Di setiap putaran, beri setiap tugas durasi acak dengan random.triangular(best, worst, likely),
        dan cari tahu kapan tugas terakhir selesai. Kembalikan bagian dari putaran (0.0 sampai 1.0) yang
        selesainya tidak lebih lambat dari `deadline`. Urutan tugas di dictionary bebas, dan tidak ada yang
        melingkar.
    Example / Contoh: finish_chance({"code": (2, 2, 2, []), "test": (1, 1, 1, ["code"])}, 3, 100)   -> 1.0
    """
    pass


def merge(base, mine, yours):
    """
    Exercise 10 / Soal 10 (Challenge): Your own git merge.
    EN: Two people changed the same file. base is the old file, mine and yours are the two new ones, all as
        lists of lines. To make it easier: no line occurs twice in a file, and nobody changed the order of
        lines. Lines that are in all three files are fixed points. Look at each piece between two fixed points
        (also before the first and after the last one), and compare the three versions of this piece:
            - If mine is the same as base, take yours. If yours is the same as base, take mine. If mine and
              yours are the same, take it once.
            - Otherwise it is a conflict. Then put these lines into the result: "<<<<<<< mine", the lines of
              mine, "=======", the lines of yours, ">>>>>>> yours".
        Return the list of all lines of the merged file.
    ID: Dua orang mengubah file yang sama. base adalah file lama, mine dan yours adalah dua yang baru,
        semuanya berupa list berisi baris. Supaya lebih mudah: tidak ada baris yang muncul dua kali dalam satu
        file, dan tidak ada yang mengubah urutan baris. Baris yang ada di ketiga file adalah titik tetap.
        Periksa setiap potongan di antara dua titik tetap (juga sebelum yang pertama dan setelah yang
        terakhir), dan bandingkan ketiga versi potongan ini:
            - Kalau mine sama dengan base, ambil yours. Kalau yours sama dengan base, ambil mine. Kalau mine
              dan yours sama, ambil satu kali.
            - Selain itu, terjadi conflict. Masukkan baris-baris ini ke hasilnya: "<<<<<<< mine", baris-baris
              mine, "=======", baris-baris yours, ">>>>>>> yours".
        Kembalikan list berisi semua baris file gabungannya.
    Example / Contoh: merge(["a", "b", "c"], ["a", "B", "c"], ["a", "b", "c", "d"])   -> ["a", "B", "c", "d"]
    """
    pass


# ---------------------------------------------------------------------------
# --forecast: when will the group project be finished? / kapan proyek kelompoknya selesai?
# ---------------------------------------------------------------------------

GROUP_PROJECT = {"idea": (1, 2, 5, []), "design": (2, 3, 8, ["idea"]), "database": (2, 4, 10, ["idea"]), "pages": (3, 5, 14, ["design"]), "login": (1, 2, 7, ["database"]),
                 "connect": (2, 3, 9, ["pages", "login"]), "test": (1, 3, 8, ["connect"]), "slides": (1, 1, 3, ["design"]), "report": (2, 4, 9, ["test"])}


def show_forecast():
    print("Every task takes as long as you think: finished on day 20 / Setiap tugas selama perkiraanmu: selesai di hari 20\n")
    print(" day   chance to be finished / peluang sudah selesai")
    for day in range(18, 45, 2):
        chance = finish_chance(GROUP_PROJECT, day, 4000)
        print(f"{day:>4}   {chance:>4.0%} {'#' * round(40 * chance)}")
    print("\nWhich day would you promise to your lecturer? / Hari mana yang akan kamu janjikan ke dosenmu?")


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


def _test_estimate(t):
    for tasks, expected in (([(1, 4, 19), (2, 5, 26)], (14.0, 5.0)), ([], (0, 0.0)), ([(3, 3, 3)], (3.0, 0.0)), ([(1, 2, 9)], (3.0, 4 / 3)), ([(0, 6, 12)] * 4, (24.0, 4.0)), ([(1, 1, 7), (2, 5, 8), (4, 4, 16)], (13.0, 6 ** 0.5))):
        t.case(f"estimate({tasks})", estimate, (tasks,), expected)


def _test_sprints(t):
    for finished, points, expected in (([20, 35, 25, 30], 100, (3, 4, 5)), ([10], 95, (10, 10, 10)), ([10, 20], 60, (3, 4, 6)), ([50, 0, 10, 20, 30], 120, (3, 6, None)), ([0, 0, 0], 5, (None, None, None)), ([8, 16, 40], 0, (0, 0, 0)), ([40, 10, 10, 10], 41, (2, 5, 5)), ([0], 9, (None, None, None)), ([25, 25, 25], 100, (4, 4, 4))):
        t.case(f"sprints_left({finished}, {points})", sprints_left, (finished, points), expected)


def _test_burndown(t):
    for points, events, days, expected in ((20, [(1, "done", 3), (2, "added", 5), (4, "done", 8)], 4, [17, 22, 22, 14]), (5, [], 3, [5, 5, 5]), (30, [(3, "done", 10), (1, "done", 5), (3, "reopened", 5), (5, "done", 20)], 5, [25, 25, 20, 20, 0]), (8, [(2, "done", 8), (9, "added", 3)], 2, [8, 0]), (4, [(1, "done", 1), (1, "done", 1), (1, "added", 7)], 1, [9]), (4, [(1, "done", 4)], 0, [])):
        t.case(f"burndown({points}, {events}, {days})", burndown, (points, events, days), expected)


def _test_next(t):
    for version, messages, expected in (("2.4.1", ["fix: wrong total", "feat(login): stay signed in", "fix: typo"], "2.5.0"), ("2.4.1", ["fix: wrong total", "fix(cart): empty cart"], "2.4.2"), ("2.4.1", ["docs: new README", "Merge branch 'feat'"], "2.4.1"), ("2.4.1", [], "2.4.1"), ("1.9.9", ["feat!: new file format", "feat: colors"], "2.0.0"), ("0.9.12", ["feat: search"], "0.10.0"),
                                        ("3.1.4", ["fix: faster\n\nBREAKING CHANGE: needs Python 3.12", "feat: x"], "4.0.0"), ("3.1.4", ["refactor(api)!: shorter names"], "4.0.0"), ("1.2.3", ["feature: x", "fixed: y", "prefix: z", "fix the feat: a"], "1.2.3"), ("1.2.3", ["docs: explain fix: and feat: in the README", "test(fix): more"], "1.2.3"), ("1.2.3", ["fix: works now!: really"], "1.2.4"),
                                        ("1.2.3", ["docs: write about BREAKING CHANGE: lines"], "1.2.3"), ("9.99.9", ["fix: a", "docs!: b"], "10.0.0"), ("1.2.9", ["feat(shop cart): sums", "docs: x"], "1.3.0")):
        t.case(f"next_version({version!r}, {messages})", next_version, (version, messages), expected)


def _test_sort(t):
    rng = random.Random(4)
    for right in (["1.9.3", "1.10.0-rc.1", "1.10.0"], [], ["1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta", "1.0.0-beta.2", "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0"], ["0.0.9", "0.0.10", "0.2.0", "0.10.0", "2.0.0", "10.0.0"], ["3.0.0-1", "3.0.0-2", "3.0.0-10", "3.0.0-a", "3.0.0", "3.0.1-1"], ["1.0.0-rc.1.1", "1.0.0-rc.1.x", "1.0.0-rc.2"], ["1.2.3-a-z.1", "1.2.3-b-y.1", "1.2.3-b-y.2", "1.2.3"]):
        versions = right[:]
        rng.shuffle(versions)
        if right and right[0] == "1.9.3":
            versions = ["1.10.0", "1.9.3", "1.10.0-rc.1"]
        t.case(f"sort_versions({versions})", sort_versions, (versions,), right)


def _test_flow(t):
    for tasks, days, expected in (([(0, 4), (2, 5), (3, None)], 5, (3.5, 0.4, 1.8)), ([], 10, (None, 0.0, 0.0)), ([(1, None), (3, None)], 5, (None, 0.0, 1.2)), ([(0, 1), (1, 2), (2, 3), (3, 4)], 4, (1.0, 1.0, 1.0)), ([(0, 0.5), (0, 2)], 8, (1.25, 0.25, 0.3125)), ([(2, 2), (0, 10)], 10, (5.0, 0.2, 1.0)), ([(0, 0), (0, None)], 4, (0.0, 0.25, 1.0))):
        t.case(f"flow({tasks}, {days})", flow, (tasks, days), expected)


def _test_bus(t):
    for knows, expected in (({"login.py": ["Ani"], "cart.py": ["Ani", "Budi"], "pay.py": ["Budi", "Citra", "Dewi"]}, 2), ({"a": ["Ani"]}, 1), ({"a": ["Ani"], "b": ["Budi"]}, 2), ({"a": ["Ani"], "b": ["Ani"], "c": ["Budi", "Citra"]}, 1), ({"a": [], "b": [], "c": ["Ani"]}, 0), ({"a": [], "b": ["Ani"], "c": ["Ani", "Budi"], "d": ["Budi"]}, 2), ({"a": ["A", "B", "C", "D"]}, 4), ({'f0.py': ['A', 'E'], 'f1.py': ['C', 'E', 'F'], 'f2.py': ['B', 'D'], 'f3.py': ['A', 'C'], 'f4.py': ['D'], 'f5.py': ['B', 'C', 'F'], 'f6.py': ['A', 'F']}, 4), ({'f0.py': ['A', 'B', 'F'], 'f1.py': ['A', 'C'], 'f2.py': ['C', 'D'], 'f3.py': ['C', 'E'], 'f4.py': ['D', 'E'], 'f5.py': ['C']}, 3),
                            ({str(n): [chr(65 + n), chr(65 + (n + 1) % 12)] for n in range(12)}, 8)):
        t.case(f"bus_factor({knows})", bus_factor, (knows,), expected)


def _test_worth(t):
    for risks, expected in (([("no backup", 10, 5000, 100, 1), ("rain", 50, 20, 15, 0)], ["no backup"]), ([], []), ([("b", 50, 100, 10, 0), ("a", 60, 100, 20, 0), ("c", 100, 100, 5, 0)], ["c", "a", "b"]), ([("even", 20, 500, 100, 0), ("just", 20, 501, 100, 0)], ["just"]), ([("tiny", 1, 101, 1, 0), ("nothing", 1, 100, 1, 0)], ["tiny"]), ([("big", 5, 10000, 450, 0), ("small", 90, 100, 5, 10)], ["small", "big"]), ([("worse", 10, 100, 0, 20), ("free", 10, 100, 0, 9)], ["free"]),
                            ([("x", 30, 1000, 200, 5), ("y", 30, 1000, 200, 0), ("z", 90, 1000, 860, 0)], ["y", "x", "z"])):
        t.case(f"worth_it({risks})", worth_it, (risks,), expected)


def _test_chance(t):
    fixed = {"d": (2, 2, 2, ["b", "c"]), "b": (3, 3, 3, ["a"]), "c": (5, 5, 5, ["a"]), "a": (1, 1, 1, []), "e": (4, 4, 4, [])}
    group = {"report": (2, 4, 9, ["test"]), "test": (1, 3, 8, ["pages", "login"]), "pages": (3, 5, 14, []), "login": (1, 6, 7, [])}
    twins = {name: (0, 1, 10, []) for name in "abcde"}
    for tasks, deadline, rounds, expected in (({"code": (2, 2, 2, []), "test": (1, 1, 1, ["code"])}, 3, 100, 1.0), (fixed, 8, 50, 1.0), (fixed, 7.9, 50, 0.0), ({"a": (0, 5, 10, [])}, 5, 20000, 0.5), ({"a": (0, 0, 10, [])}, 5, 20000, 0.75), ({"a": (0, 10, 10, [])}, 5, 20000, 0.25), (twins, 6, 20000, 0.376), (group, 15, 20000, 0.335), (group, 19, 20000, 0.791)):
        label = f"finish_chance({tasks}, {deadline}, {rounds})"
        got = t.call(label, finish_chance, tasks, deadline, rounds)
        t.ok(label, isinstance(got, (int, float)) and abs(got - expected) <= (0.02 if rounds > 100 else 0), f"expected {'about ' if rounds > 100 else ''}{expected}, got {got!r}")


def _test_merge(t):
    def conflict(first, second):
        return ["<<<<<<< mine", *first, "=======", *second, ">>>>>>> yours"]

    for base, mine, yours, expected in (("abc", "aBc", "abcd", list("aBcd")), ("abc", "abc", "abc", list("abc")), ("abc", "aXc", "aXc", list("aXc")), ("abc", "aXc", "aYc", ["a", *conflict("X", "Y"), "c"]), ("abcd", "acd", "abcD", list("acD")), ("abc", "ac", "aBc", ["a", *conflict("", "B"), "c"]), ("", "x", "", ["x"]), ("", "", "yz", ["y", "z"]), ("", "x", "y", conflict("x", "y")), ("", "", "", []),
                                        ("ab", "Xab", "abY", list("XabY")), ("ab", "ab1", "ab2", ["a", "b", *conflict("1", "2")]), ("ab", "1ab", "2ab", [*conflict("1", "2"), "a", "b"]), ("abcde", "aBcde", "abcDEe", list("aBcDEe")), ("abcdef", "abXYcdef", "abcdeZ", list("abXYcdeZ")), ("abc", "", "abc", []), ("abc", "", "aBc", conflict("", "aBc")), ("ab", "aXYb", "aXb", ["a", *conflict("XY", "X"), "b"]), ("abcdef", "aBcdEf", "aCcdef", ["a", *conflict("B", "C"), *"cdEf"])):
        base, mine, yours = list(base), list(mine), list(yours)
        t.case(f"merge({base}, {mine}, {yours})", merge, (base, mine, yours), expected)


if __name__ == "__main__":
    if "--forecast" in sys.argv:
        show_forecast()
        raise SystemExit
    _check_all("Topic 75", [
        (estimate, _test_estimate, (), ()),
        (sprints_left, _test_sprints, (), ()),
        (burndown, _test_burndown, (), ()),
        (next_version, _test_next, (), ()),
        (sort_versions, _test_sort, (), ()),
        (flow, _test_flow, (), ()),
        (bus_factor, _test_bus, (), ()),
        (worth_it, _test_worth, (), ()),
        (finish_chance, _test_chance, ("triangular",), ()),
        (merge, _test_merge, (), ("difflib",)),
    ])
