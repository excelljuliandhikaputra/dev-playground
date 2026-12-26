"""
Topic 54 - From Script to Tool Exercises (UNSOLVED)
Topik 54 - Latihan Dari Skrip Menjadi Alat (BELUM DIKERJAKAN)
=============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python tool_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When Exercise 10 passes:  python tool_exercises_solved.py --project
       Shows the project that your function creates, and starts it.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python tool_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau Soal 10 sudah benar:  python tool_exercises_solved.py --project
       Menampilkan proyek yang dibuat fungsimu, lalu menjalankannya.

Rules / Aturan:
    - Only use the standard library and Topic 01-54 material. / Hanya pakai library standar dan materi Topik 01-54.
    - Never change the data you receive (only Exercise 9 does), don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima (kecuali di Soal 9), jangan ganti nama apa pun, jangan ubah checker.
    - You need Python 3.11 or newer. / Kamu butuh Python 3.11 atau lebih baru.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as tool_exercises_solved.py. / Simpan jawabanmu sebagai tool_exercises_solved.py.
"""

import argparse
import contextlib
import copy
import io
import json
import logging
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from datetime import datetime, timedelta
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def next_version(released, changes):
    """
    Exercise 1 / Soal 1: 1.10 comes after 1.9.
    EN: released is a list of version numbers like "1.9.2", in any order. changes is a list of the words
        "fix", "feature" and "breaking". Take the newest version and return the next one as text:
            only fixes: the last number + 1     at least one feature: the middle number + 1, then 0
                                                something breaking: the first number + 1, then 0.0
        Without changes, return the newest version itself.
    ID: released adalah list nomor versi seperti "1.9.2", urutannya acak. changes adalah list berisi kata
        "fix", "feature", dan "breaking". Ambil versi terbaru dan kembalikan versi berikutnya sebagai teks:
            hanya fix: angka terakhir + 1     minimal satu feature: angka tengah + 1, lalu 0     ada yang
                                              breaking: angka pertama + 1, lalu 0.0
        Kalau tidak ada perubahan, kembalikan versi terbarunya sendiri.
    Example / Contoh: next_version(["1.9.2", "1.10.0"], ["fix", "feature"])   -> "1.11.0"
    """
    pass


def convert(text, example):
    """
    Exercise 2 / Soal 2: "false" is not False.
    EN: Settings from the environment are always texts. Turn the text into the same type as `example`: str,
        int, float, bool or list. For bool, "1", "true", "yes" and "on" mean True, "0", "false", "no" and
        "off" mean False (capital letters don't matter). For a list, split at the commas and remove the spaces
        around every part; empty parts don't count. A text that doesn't fit raises a ValueError.
    ID: Pengaturan dari environment selalu berupa teks. Ubah teksnya menjadi tipe yang sama dengan `example`:
        str, int, float, bool, atau list. Untuk bool, "1", "true", "yes", dan "on" berarti True, "0", "false",
        "no", dan "off" berarti False (huruf besar tidak berpengaruh). Untuk list, pisahkan di koma dan buang
        spasi di pinggir setiap bagian; bagian kosong tidak dihitung. Teks yang tidak cocok menghasilkan
        ValueError.
    Example / Contoh: convert("off", True)   -> False      convert("teh, kopi", [])   -> ["teh", "kopi"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def load_settings(text, environment, defaults):
    """
    Exercise 3 / Soal 3: Who has the last word?
    EN: Return a dict with the same keys as `defaults`. The value of a key comes from the first place that has it:
            1. environment, a dict of texts: the key "port" is called "KANTIN_PORT" there (use convert)
            2. text, the content of a TOML file
            3. defaults
        Raise a ValueError with the name of the key in the message if the file has a key that isn't in
        defaults, or a value with another type than the default.
    ID: Kembalikan dict dengan key yang sama seperti `defaults`. Nilai sebuah key diambil dari tempat pertama
        yang punya:
            1. environment, dict berisi teks: key "port" di sana bernama "KANTIN_PORT" (pakai convert)
            2. text, isi sebuah file TOML
            3. defaults
        Hasilkan ValueError yang pesannya berisi nama key-nya kalau file punya key yang tidak ada di defaults,
        atau nilai yang tipenya berbeda dari nilai default-nya.
    """
    pass


def make_logger(path, loud=False):
    """
    Exercise 4 / Soal 4: A diary for your program.
    EN: Return the logger with the name "kantin". Every message from DEBUG on goes into the file `path`
        (utf-8), one line each, like "WARNING: the milk is empty". On the screen (stderr) only messages from
        WARNING on appear, or from INFO on if loud is True. If make_logger is called again, no message may
        appear twice: remove and close the old handlers first.
    ID: Kembalikan logger bernama "kantin". Setiap pesan mulai dari DEBUG masuk ke file `path` (utf-8),
        masing-masing satu baris, seperti "WARNING: the milk is empty". Di layar (stderr) hanya muncul pesan
        mulai dari WARNING, atau mulai dari INFO kalau loud bernilai True. Kalau make_logger dipanggil lagi,
        tidak boleh ada pesan yang muncul dua kali: lepas dan tutup dulu handler yang lama.
    """
    pass


def save_safely(path, data):
    """
    Exercise 5 / Soal 5: The power goes out while you save.
    EN: Save data as JSON (utf-8) in the file `path`. First write everything into a new file in the same
        folder, then put it in the place of the old one with os.replace. So `path` always contains the
        complete old or the complete new data. If something goes wrong (for example, data can't be written as
        JSON), the error comes out as usual, the old file is unchanged, and no other file stays behind.
    ID: Simpan data sebagai JSON (utf-8) di file `path`. Tulis dulu semuanya ke file baru di folder yang sama,
        lalu letakkan di tempat file lama dengan os.replace. Jadi `path` selalu berisi data lama yang lengkap
        atau data baru yang lengkap. Kalau ada yang salah (misalnya data tidak bisa ditulis sebagai JSON),
        error-nya tetap keluar seperti biasa, file lama tidak berubah, dan tidak ada file lain yang
        tertinggal.
    """
    pass


def upgrade(data, steps):
    """
    Exercise 6 / Soal 6: Old files meet a new program.
    EN: Your program saves dicts with a "version". Files from the very beginning don't have one, they are
        version 1. steps is a list of functions: steps[0] turns a dict of version 1 into version 2, steps[1]
        turns 2 into 3, and so on. Every step returns the new dict, and some of them also change the dict they
        receive. Return the data in the newest version, with the right "version" in it. If the data is newer
        than your program, raise a ValueError. The dict you receive must not change.
    ID: Programmu menyimpan dict dengan "version". File dari awal sekali belum punya, jadi itu versi 1. steps
        adalah list berisi fungsi: steps[0] mengubah dict versi 1 menjadi versi 2, steps[1] mengubah 2 menjadi
        3, dan seterusnya. Setiap langkah mengembalikan dict barunya, dan beberapa di antaranya juga mengubah
        dict yang diterima. Kembalikan datanya dalam versi terbaru, dengan "version" yang benar di dalamnya.
        Kalau datanya lebih baru dari programmu, hasilkan ValueError. Dict yang kamu terima tidak boleh
        berubah.
    """
    pass


def try_again(action, times, sleep):
    """
    Exercise 7 / Soal 7: The network is only sometimes broken.
    EN: Call action() and return its result. If it raises a ConnectionError or a TimeoutError, wait and try
        again, at most `times` calls in total. Wait with sleep(seconds): 1 second after the first failure,
        then 2, 4, 8, ... If the last call fails, too, its error comes out, without another sleep. Every other
        error comes out immediately.
    ID: Panggil action() dan kembalikan hasilnya. Kalau menghasilkan ConnectionError atau TimeoutError, tunggu
        lalu coba lagi, maksimal `times` panggilan seluruhnya. Tunggu dengan sleep(detik): 1 detik setelah
        kegagalan pertama, lalu 2, 4, 8, ... Kalau panggilan terakhir juga gagal, error-nya keluar, tanpa
        sleep lagi. Error lain langsung keluar.
    """
    pass


def send_reminders(tasks, now, send, logger):
    """
    Exercise 8 / Soal 8: Don't wait until tomorrow to test it.
    EN: Every task is a dict with "name", "title", "due" (a datetime) and "done". For every task that isn't
        done and is due in the next 24 hours (now and exactly 24 hours count, too late tasks don't), call
        send(name, text) with a text like "Homework 3: 5 h left" (whole hours, rounded down). If send raises
        an Exception, log it with logger.error (the title must be in the message) and go on with the next
        task. Return how many reminders were really sent. `now` and `send` come from outside. That's why the
        checker can test this function without a clock and without sending anything.
    ID: Setiap tugas adalah dict dengan "name", "title", "due" (datetime), dan "done". Untuk setiap tugas yang
        belum selesai dan jatuh tempo dalam 24 jam ke depan (sekarang dan tepat 24 jam ikut dihitung, yang
        sudah lewat tidak), panggil send(name, text) dengan teks seperti "Homework 3: 5 h left" (jam bulat,
        dibulatkan ke bawah). Kalau send menghasilkan Exception, catat dengan logger.error (judulnya harus ada
        di pesannya) dan lanjutkan ke tugas berikutnya. Kembalikan berapa pengingat yang benar-benar terkirim.
        `now` dan `send` datang dari luar. Karena itu checker bisa menguji fungsi ini tanpa jam dan tanpa
        mengirim apa pun.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def main(arguments, menu):
    """
    Exercise 9 / Soal 9 (Challenge): 0 means that everything is fine.
    EN: The command line of a small program. arguments is a list of texts (without the name of the program),
        menu is a dict name -> price that you change. Build it with argparse:
            add NAME PRICE     puts it on the menu (PRICE: int)
            remove NAME        takes it off the menu
            list               prints one line per item, sorted by name: "teh 5000"
        Return the exit code: 0 if everything is fine, 1 if it can't be done (the price isn't positive, or
        NAME isn't on the menu). Then print one line to sys.stderr that begins with "error:" and change
        nothing. Wrong usage gives 2 and --help gives 0: argparse prints the text itself and
        raises a SystemExit. Return its code, so that main never raises an error.
    ID: Command line sebuah program kecil. arguments adalah list teks (tanpa nama programnya), menu adalah
        dict nama -> harga yang kamu ubah. Buat dengan argparse:
            add NAME PRICE     memasukkannya ke menu (PRICE: int)
            remove NAME        mengeluarkannya dari menu
            list               mencetak satu baris per item, terurut berdasarkan nama: "teh 5000"
        Kembalikan exit code: 0 kalau semuanya baik, 1 kalau tidak bisa dilakukan (harganya tidak positif,
        atau NAME tidak ada di menu). Dalam kasus itu, cetak satu baris ke sys.stderr yang diawali "error:"
        dan jangan ubah apa pun. Pemakaian yang salah menghasilkan 2 dan --help menghasilkan 0: argparse
        mencetak teksnya sendiri dan menghasilkan SystemExit. Kembalikan code-nya, supaya main tidak pernah
        menghasilkan error.
    """
    pass


def make_project(folder, name):
    """
    Exercise 10 / Soal 10 (Challenge): A home for the next project.
    EN: Create a new project in `folder` (a Path). For name = "kantin-teknik" it looks like this. In Python,
        the package has _ instead of -, because "import kantin-teknik" would be a minus:
            README.md                               begins with "# kantin-teknik"
            pyproject.toml                          [build-system], [project] with name, version "0.1.0" and
                                                    requires-python, [project.scripts] with kantin-teknik =
                                                    "kantin_teknik.main:main"
            src/kantin_teknik/__init__.py           can be empty
            src/kantin_teknik/main.py               a function main() that prints "Hello from kantin-teknik!"
                                                    and returns 0
            src/kantin_teknik/__main__.py           makes `python -m kantin_teknik` work
            tests/test_main.py                      at least one unittest that calls main() and passes
        If folder already contains something, raise a FileExistsError and change nothing. If it doesn't exist,
        create it.
    ID: Buat proyek baru di `folder` (sebuah Path). Untuk name = "kantin-teknik" bentuknya seperti di atas. Di
        Python, package-nya memakai _ sebagai ganti -, karena "import kantin-teknik" berarti pengurangan.
        README.md diawali "# kantin-teknik"; pyproject.toml berisi [build-system], [project] dengan name,
        version "0.1.0", dan requires-python, lalu [project.scripts]; __init__.py boleh kosong; main.py berisi
        fungsi main() yang mencetak "Hello from kantin-teknik!" dan mengembalikan 0; __main__.py membuat
        `python -m kantin_teknik` berjalan; tests/test_main.py berisi minimal satu unittest yang memanggil
        main() dan lolos. Kalau folder sudah berisi sesuatu, hasilkan FileExistsError dan jangan ubah apa pun.
        Kalau belum ada, buat foldernya.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def _start(folder, *arguments):
    """Run Python inside a project folder, with src on the search path."""
    return subprocess.run([sys.executable, *arguments], cwd=folder, env={**os.environ, "PYTHONPATH": str(Path(folder) / "src"), "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}, capture_output=True, text=True, encoding="utf-8", timeout=30)


def show_project():
    """Create a project with your function, show all files, and start it. / Buat proyek dengan fungsimu,
    tampilkan semua file, lalu jalankan."""
    with tempfile.TemporaryDirectory() as home:
        folder = Path(home) / "kantin-teknik"
        make_project(folder, "kantin-teknik")
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                print(f"--- {path.relative_to(folder).as_posix()}\n{path.read_text(encoding='utf-8')}")
        for command in (["-m", "kantin_teknik"], ["-m", "unittest", "discover", "-s", "tests"]):
            result = _start(folder, *command)
            print(f"> python {' '.join(command)}\n{result.stdout}{result.stderr}exit code: {result.returncode}\n")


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


def _raises(t, label, func, args, kind, word=""):
    """The function must raise this kind of error, and the message must contain the word."""
    try:
        got = t.call(label, func, *args)
    except kind as error:
        t.ok(label, word in str(error), f"the message must contain {word!r}, got {str(error)!r}")
    else:
        t.fail(label, f"expected a {kind.__name__}, but got {got!r}")


def _same(t, label, func, args, expected):
    """Like t.case, but the order of the keys doesn't matter."""
    got = t.call(label, func, *args)
    if isinstance(got, dict) and set(got) == set(expected):
        got = {key: got[key] for key in expected}
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _test_version(t):
    for released, changes, expected in ((["1.9.2", "1.10.0"], ["fix", "feature"], "1.11.0"), (["0.1.0"], ["fix"], "0.1.1"), (["2.3.9", "2.3.10", "2.3.1"], ["fix", "fix"], "2.3.11"), (["9.9.9", "10.0.0"], [], "10.0.0"), (["1.4.7", "0.9.9"], ["fix", "breaking", "feature"], "2.0.0"), (["3.7.5"], ["feature"], "3.8.0")):
        t.case(f"next_version({released}, {changes})", next_version, (released, changes), expected)


def _test_convert(t):
    for text, example, expected in (("off", True, False), ("teh, kopi", [], ["teh", "kopi"]), ("8080", 1, 8080), ("False", False, False), ("Yes", False, True), ("1", True, True), ("0", False, False), ("no", True, False), ("on", False, True), ("TRUE", False, True), ("2.5", 1.0, 2.5), ("3", 0.5, 3.0), ("12", "x", "12"), (" a ,, b c, ,", ["z"], ["a", "b c"]), ("", ["z"], []), ("-4", 7, -4)):
        label = f"convert({text!r}, {example!r})"
        t.case(label, convert, (text, example), expected)
        if t.problem is None:
            got = convert(text, example)
            t.ok(label, type(got) is type(example), f"the type must be {type(example).__name__}, got {type(got).__name__}")
    for text, example in (("maybe", True), ("8o80", 1), ("", False), ("2,5", 1.0), ("2", True)):
        _raises(t, f"convert({text!r}, {example!r})", convert, (text, example), ValueError)


def _test_settings(t):
    defaults = {"shop": "Kantin", "port": 8000, "debug": False, "tax": 0.1, "days": ["mon"]}
    text = '# my settings\nport = 9000\nshop = "Kopi Ani"\ndays = ["sat", "sun"]\n'
    for file, environment, changed in (("", {}, {}), (text, {}, {"port": 9000, "shop": "Kopi Ani", "days": ["sat", "sun"]}), (text, {"KANTIN_PORT": "7000", "PORT": "1", "KANTIN_DEBUG": "yes", "HOME": "/x"}, {"port": 7000, "shop": "Kopi Ani", "days": ["sat", "sun"], "debug": True}),
                                       ("debug = true\ntax = 0.0", {"KANTIN_DEBUG": "false", "KANTIN_SHOP": "", "KANTIN_COLOR": "red"}, {"debug": False, "tax": 0.0, "shop": ""})):
        _same(t, f"load_settings({file!r}, {environment}, defaults)", load_settings, (file, environment, defaults), {**defaults, **changed})
    for file, word in (("prot = 9000", "prot"), ('port = "9000"', "port"), ("port = true", "port"), ("debug = 1", "debug")):
        _raises(t, f"load_settings({file!r}, {{}}, defaults)", load_settings, (file, {}, defaults), ValueError, word)


def _test_logger(t):
    with tempfile.TemporaryDirectory() as folder:
        for number, (loud, times) in enumerate(((False, 1), (True, 1), (False, 3))):
            path, screen = Path(folder) / f"diary{number}.log", io.StringIO()
            label = f"make_logger(path{', loud=True' if loud else ''})" + (f" called {times} times" if times > 1 else "")
            t.current = label
            try:
                with contextlib.redirect_stderr(screen):
                    earlier = []
                    for _ in range(times):
                        logger = make_logger(path, loud) if loud else make_logger(path)
                        t.ok(label, all(handler.stream is None for handler in earlier), "the old FileHandler is still open: old.close()")
                        earlier += [handler for handler in getattr(logger, "handlers", []) if isinstance(handler, logging.FileHandler)]
                    t.ok(label, isinstance(logger, logging.Logger) and logger.name == "kantin", f"expected the logger 'kantin', got {logger!r}")
                    if t.problem:
                        return
                    logger.debug("price of %s", "teh")
                    logger.info("open")
                    logger.warning("susu habis: 0 °C")
                    logger.error("crash")
            finally:
                for handler in list(logging.getLogger("kantin").handlers):
                    logging.getLogger("kantin").removeHandler(handler)
                    handler.close()
            lines = ["DEBUG: price of teh", "INFO: open", "WARNING: susu habis: 0 °C", "ERROR: crash"]
            written = path.read_text(encoding="utf-8").splitlines() if path.exists() else "no file"
            t.ok(label, written == lines, f"the file should contain {lines}, got {written}")
            shown = screen.getvalue().splitlines()
            t.ok(label, shown == lines[1 if loud else 2:], f"the screen should show {lines[1 if loud else 2:]}, got {shown}")


def _test_save(t):
    with tempfile.TemporaryDirectory() as home:
        folder, real, seen = Path(home), os.replace, []
        path = folder / "menu.json"

        def replace(source, target, **more):
            seen.append((Path(source).resolve().parent == folder.resolve(), Path(source).read_text(encoding="utf-8"), path.read_text(encoding="utf-8") if path.exists() else None))
            return real(source, target, **more)

        os.replace = replace
        try:
            for data in ({"teh": 5000}, {"café ☕": [1, None, True], "teh": 6000}, []):
                label = f"save_safely('menu.json', {data})"
                before = path.read_text(encoding="utf-8") if path.exists() else None
                t.call(label, save_safely, path, data)
                t.ok(label, path.exists(), "the file menu.json doesn't exist")
                if t.problem:
                    return
                t.ok(label, json.loads(path.read_text(encoding="utf-8")) == data, f"the file contains {path.read_text(encoding='utf-8')!r}")
                t.ok(label, len(seen) > 0, "os.replace wasn't called")
                if t.problem:
                    return
                same_folder, new, old = seen.pop()
                t.ok(label, same_folder, "write the new file into the same folder. os.replace can't move files between two drives")
                t.ok(label, old == before, "the old file was changed before os.replace")
                t.ok(label, new == path.read_text(encoding="utf-8"), "the new file wasn't complete when you called os.replace. Did you close it first?")
                t.ok(label, [file.name for file in folder.iterdir()] == ["menu.json"], f"only menu.json should be in the folder, got {sorted(file.name for file in folder.iterdir())}")
            label = "save_safely('menu.json', {'a': 1, 'b': {1, 2}})   (a set can't be written as JSON)"
            before = path.read_text(encoding="utf-8")
            _raises(t, label, save_safely, (path, {"a": 1, "b": {1, 2}}), TypeError)
            t.ok(label, path.exists() and path.read_text(encoding="utf-8") == before, "the old file was changed or is gone")
            t.ok(label, [file.name for file in folder.iterdir()] == ["menu.json"], f"only menu.json should be in the folder, got {sorted(file.name for file in folder.iterdir())}")
        finally:
            os.replace = real


def _test_upgrade(t):
    def with_prices(data):
        return {"menu": {name: 0 for name in data["menu"]}}

    def with_shop(data):
        data["shop"] = "Kantin"
        data["menu"]["air"] = 1000
        return data

    def without_zero(data):
        return {**data, "menu": {name: price for name, price in data["menu"].items() if price}}

    steps = [with_prices, with_shop, without_zero]
    for data, count, expected in (({"menu": ["teh"]}, 3, {"menu": {"air": 1000}, "shop": "Kantin", "version": 4}), ({"menu": ["teh"], "version": 1}, 1, {"menu": {"teh": 0}, "version": 2}), ({"menu": {"teh": 5}, "version": 2}, 2, {"menu": {"teh": 5, "air": 1000}, "shop": "Kantin", "version": 3}),
                                  ({"menu": {"teh": 0}, "version": 4}, 3, {"menu": {"teh": 0}, "version": 4}), ({"menu": []}, 0, {"menu": [], "version": 1}), ({"menu": {"teh": 0, "es": 2}, "version": 3}, 3, {"menu": {"es": 2}, "version": 4})):
        _same(t, f"upgrade({data}, {count} steps)", upgrade, (data, steps[:count]), expected)
    _raises(t, "upgrade({'version': 5}, 3 steps)", upgrade, ({"version": 5}, steps), ValueError)


def _test_again(t):
    def play(label, times, errors, expected, waits, kind=None):
        calls, slept, left = [], [], list(errors)

        def action():
            calls.append(1)
            if left:
                raise left.pop(0)
            return expected
        if kind:
            _raises(t, label, try_again, (action, times, slept.append), kind, str(errors[len(waits)]))
        else:
            t.case(label, try_again, (action, times, slept.append), expected)
        t.ok(label, len(calls) == len(waits) + 1, f"action should be called {len(waits) + 1} times, got {len(calls)}")
        t.ok(label, slept == waits, f"sleep should get {waits}, got {slept}")

    play("try_again(works immediately, 3, sleep)", 3, [], "ok", [])
    play("try_again(returns None, 3, sleep)", 3, [], None, [])
    play("try_again(fails 3 times, then works, 5, sleep)", 5, [ConnectionError("a"), TimeoutError("b"), ConnectionError("c")], 42, [1, 2, 4])
    play("try_again(always fails, 4, sleep)", 4, [ConnectionError(f"number {i}") for i in range(9)], None, [1, 2, 4], ConnectionError)
    play("try_again(always fails, 1, sleep)", 1, [TimeoutError("slow")] * 3, None, [], TimeoutError)
    play("try_again(ConnectionError, then ValueError, 5, sleep)", 5, [ConnectionError("x"), ValueError("bad"), ValueError("bad")], None, [1], ValueError)


class _Notes:
    """A logger that only remembers. Every way to log an error counts."""

    def __init__(self):
        self.lines = []

    def error(self, message, *values, **more):
        self.lines.append(str(message) % values if values else str(message))

    exception = error


def _test_reminders(t):
    now = datetime(2026, 12, 31, 20, 0)
    plan = (("Ani", "Homework 3", 5.99, False), ("Budi", "Essay", 24, False), ("Citra", "Quiz", 0, False), ("Dewi", "Lab", 24.02, False), ("Eka", "Old", -0.02, False), ("Fajar", "Done", 3, True), ("Gita", "Slides", 1, False))
    tasks = [{"name": name, "title": title, "due": now + timedelta(hours=hours), "done": done} for name, title, hours, done in plan]
    for broken in ((), ("Ani",), ("Budi", "Gita"), ("Ani", "Budi", "Citra", "Gita")):
        sent, notes = [], _Notes()

        def send(name, text):
            if name in broken:
                raise OSError(f"no phone number of {name}")
            sent.append((name, text))
        label = "send_reminders(7 tasks, now, send, logger)" + (f"   (send fails for {', '.join(broken)})" if broken else "")
        expected = [pair for pair in (("Ani", "Homework 3: 5 h left"), ("Budi", "Essay: 24 h left"), ("Citra", "Quiz: 0 h left"), ("Gita", "Slides: 1 h left")) if pair[0] not in broken]
        got = t.call(label, send_reminders, tasks, now, send, notes)
        problem = _difference(expected, sent)
        t.ok(label, problem is None, f"sent messages: {problem}")
        t.ok(label, got == len(expected) and got is not None, f"expected {len(expected)}, got {got!r}")
        titles = [title for name, title, _, _ in plan if name in broken]
        t.ok(label, len(notes.lines) == len(titles) and all(title in line for title, line in zip(titles, notes.lines)), f"logger.error should be called for {titles}, got {notes.lines}")


def _test_main(t):
    def play(arguments, menu, code, after=None, lines=(), problem=""):
        label, before = f"main({arguments}, {menu})", dict(menu)
        out, err = io.StringIO(), io.StringIO()
        t.current = label
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                got = main(list(arguments), menu)
            except SystemExit as stop:
                got = f"a SystemExit({stop.code})"
        t.ok(label, got == code and got is not False, f"expected the exit code {code}, got {got}")
        t.ok(label, menu == (before if after is None else after), f"the menu should be {before if after is None else after}, got {menu}")
        shown = out.getvalue().splitlines()
        if code != 0 or lines:
            t.ok(label, shown == list(lines), f"stdout should be {list(lines)}, got {shown}")
        text = err.getvalue()
        if code == 1:
            t.ok(label, text.startswith("error:") and text.count("\n") == 1, f"stderr should be one line that begins with 'error:', got {text!r}")
        elif code == 2:
            t.ok(label, "usage" in text, f"argparse should show how to use it on stderr, got {text!r}")
        else:
            t.ok(label, text == "", f"stderr should be empty, got {text!r}")

    play(["add", "teh", "5000"], {}, 0, {"teh": 5000})
    play(["add", "teh", "6000"], {"teh": 5000, "es": 1}, 0, {"teh": 6000, "es": 1})
    play(["add", "permen", "1"], {"es": 1}, 0, {"es": 1, "permen": 1})
    play(["remove", "teh"], {"teh": 5000, "es": 1}, 0, {"es": 1})
    play(["list"], {"teh": 5000, "es jeruk": 7000, "kopi": 9000}, 0, None, ["es jeruk 7000", "kopi 9000", "teh 5000"])
    play(["list"], {}, 0)
    play(["remove", "susu"], {"teh": 5000}, 1)
    play(["add", "susu", "0"], {"teh": 5000}, 1)
    play(["add", "teh", "mahal"], {"teh": 5000}, 2)
    play(["add", "teh"], {}, 2)
    play(["buy", "teh"], {"teh": 5000}, 2)
    play([], {"teh": 5000}, 2)
    play(["--help"], {"teh": 5000}, 0)


def _test_project(t):
    with tempfile.TemporaryDirectory() as home:
        for name, inside in (("kantin-teknik", "new"), ("bot", "")):
            folder = Path(home) / inside / name
            if not inside:
                folder.mkdir()
            package, label = name.replace("-", "_"), f"make_project(folder, {name!r})"
            t.call(label, make_project, folder, name)
            for file in ("README.md", "pyproject.toml", f"src/{package}/__init__.py", f"src/{package}/main.py", f"src/{package}/__main__.py", "tests/test_main.py"):
                t.ok(label, (folder / file).is_file(), f"{file} is missing")
            if t.problem:
                return
            t.ok(label, (folder / "README.md").read_text(encoding="utf-8").startswith(f"# {name}"), f"README.md should begin with '# {name}'")
            try:
                table = tomllib.loads((folder / "pyproject.toml").read_text(encoding="utf-8"))
            except tomllib.TOMLDecodeError as error:
                t.fail(label, f"pyproject.toml isn't valid TOML: {error}")
                return
            project = table.get("project", {})
            t.ok(label, {"requires", "build-backend"} <= set(table.get("build-system", {})), "pyproject.toml: [build-system] needs requires and build-backend")
            t.ok(label, (project.get("name"), project.get("version")) == (name, "0.1.0"), f"pyproject.toml: name and version should be {name!r} and '0.1.0', got {project.get('name')!r} and {project.get('version')!r}")
            t.ok(label, bool(re.match(r">=\s*3\.\d+", str(project.get("requires-python")))), f"pyproject.toml: requires-python should look like '>=3.11', got {project.get('requires-python')!r}")
            t.ok(label, project.get("scripts") == {name: f"{package}.main:main"}, f"pyproject.toml: [project.scripts] should be {name} = \"{package}.main:main\", got {project.get('scripts')}")
            if t.problem:
                return
            for command in (["-m", package], ["-c", f"import sys; from {package}.main import main; sys.exit(main())"]):
                result = _start(folder, *command)
                what = "python " + " ".join(command)
                t.ok(label, result.returncode == 0, f"`{what}` ended with exit code {result.returncode}: {result.stderr.strip()[-160:]}")
                t.ok(label, result.stdout.strip() == f"Hello from {name}!", f"`{what}` should print 'Hello from {name}!', got {result.stdout!r}")
            imported = _start(folder, "-c", f"import {package}.main")
            t.ok(label, imported.stdout == "", f"`import {package}.main` shouldn't print anything. Only main() prints.")
            tests = _start(folder, "-m", "unittest", "discover", "-s", "tests")
            t.ok(label, tests.returncode == 0 and re.search(r"Ran [1-9]", tests.stderr) is not None, f"the tests don't run: {tests.stderr.strip()[-200:]}")
            t.ok(label, "main(" in (folder / "tests/test_main.py").read_text(encoding="utf-8"), "tests/test_main.py should call main()")
        full = Path(home) / "full"
        full.mkdir()
        (full / "notes.txt").write_text("important", encoding="utf-8")
        label = "make_project(a folder that contains notes.txt, 'bot')"
        _raises(t, label, make_project, (full, "bot"), FileExistsError)
        t.ok(label, [path.name for path in full.iterdir()] == ["notes.txt"], f"nothing may be created in it, got {sorted(path.name for path in full.iterdir())}")


if __name__ == "__main__":
    if "--project" in sys.argv:
        show_project()
        raise SystemExit
    _check_all("Topic 54", [
        (next_version, _test_version, (), ()),
        (convert, _test_convert, (), ("eval", "literal_eval")),
        (load_settings, _test_settings, ("tomllib", "convert"), ()),
        (make_logger, _test_logger, (), ("print",)),
        (save_safely, _test_save, (), ()),
        (upgrade, _test_upgrade, (), ()),
        (try_again, _test_again, (), ()),
        (send_reminders, _test_reminders, (), ()),
        (main, _test_main, ("ArgumentParser",), ()),
        (make_project, _test_project, (), ()),
    ])
