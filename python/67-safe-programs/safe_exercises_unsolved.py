"""
Topic 67 - Safe Programs Exercises (UNSOLVED)
Topik 67 - Latihan Program yang Aman (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python safe_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python safe_exercises_solved.py --scan ..     look for risky lines in all Python files of
       a folder (Exercise 10)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python safe_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python safe_exercises_solved.py --scan ..     cari baris berisiko di semua file Python
       dalam sebuah folder (Soal 10)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as safe_exercises_solved.py. / Simpan jawabanmu sebagai safe_exercises_solved.py.
"""

import ast
import html
import json
import os
import re
import sqlite3
import sys
import tempfile
from pathlib import Path

# The first bytes of real files, for Exercise 7. / Byte pertama dari file asli, untuk Soal 7.
SIGNS = {".png": b"\x89PNG\r\n\x1a\n", ".jpg": b"\xff\xd8\xff", ".pdf": b"%PDF-"}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def good_username(text):
    """
    Exercise 1 / Soal 1: Say what is allowed, not what is forbidden.
    EN: Return True if the text is a good user name, otherwise False: 3 to 20 characters, only the letters a
        to z, the digits 0 to 9 and _, and the first one is a letter. Nothing else, also no line break at the
        end and no digits from other alphabets.
    ID: Kembalikan True kalau teksnya adalah username yang baik, kalau tidak, False: 3 sampai 20 karakter,
        hanya huruf a sampai z, angka 0 sampai 9, dan _, dan yang pertama adalah huruf. Tidak boleh ada yang
        lain, termasuk baris baru di akhir dan angka dari alfabet lain.
    Example / Contoh: good_username("ani_05")   -> True        good_username("Ani")   -> False
    """
    pass


def hide_secrets(line):
    """
    Exercise 2 / Soal 2: Passwords don't belong in a log file.
    EN: line is one line of a log. It can contain parts like key=value. A key consists of letters, digits, _
        and -. If a key contains the word password, token or secret (capital letters don't matter), replace
        its value by ***. The value goes until the next space or & or the end of the line, and it can be empty
        (then also write ***). Everything else stays as it is.
    ID: line adalah satu baris log. Isinya bisa punya bagian seperti key=value. Key terdiri dari huruf, angka,
        _, dan -. Kalau sebuah key mengandung kata password, token, atau secret (huruf besar tidak
        berpengaruh), ganti nilainya dengan ***. Nilainya berlanjut sampai spasi, &, atau akhir baris
        berikutnya, dan bisa kosong (tetap tulis ***). Yang lain tetap seperti semula.
    Example / Contoh: hide_secrets("GET /login?user=ani&password=abc 200")   -> "GET /login?user=ani&password=*** 200"
    """
    pass


def allowed(user, action, note):
    """
    Exercise 3 / Soal 3: Who may do this? (access control)
    EN: user is a dict with "name" and "role", or None if nobody is logged in. note is a dict with "owner" (a
        name), "shared" (a list of names) and "public" (True or False). Return True if this action is allowed,
        otherwise False:
            - everybody, also None, can "read" a public note
            - the owner can "read", "edit" and "delete"
            - people in "shared" can "read" and "edit"
            - the role "admin" can "read" and "delete" (but edit only if another rule allows it)
        Everything that isn't mentioned here is forbidden, also actions that you don't know.
    ID: user adalah dict berisi "name" dan "role", atau None kalau tidak ada yang login. note adalah dict
        berisi "owner" (sebuah nama), "shared" (list berisi nama), dan "public" (True atau False). Kembalikan
        True kalau aksinya diizinkan, kalau tidak, False:
            - semua orang, termasuk None, boleh "read" catatan yang public
            - pemiliknya boleh "read", "edit", dan "delete"
            - orang di "shared" boleh "read" dan "edit"
            - role "admin" boleh "read" dan "delete" (tapi edit hanya kalau ada aturan lain yang mengizinkan)
        Semua yang tidak disebut di sini dilarang, termasuk aksi yang tidak kamu kenal.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def search_students(conn, text, sort):
    """
    Exercise 4 / Soal 4: A search box that nobody can trick (SQL injection).
    EN: conn is an open SQLite database with the table students(name, city, gpa). Return a list of tuples
        (name, city, gpa) of all students whose name contains the text (capital letters don't matter), sorted
        by the column `sort`, equal ones by name. text and sort come from a website, so they can be anything:
            - text is always only a text to look for, also if it contains ' or % or _ or looks like SQL
            - sort has to be "name", "city" or "gpa". For everything else, raise a ValueError
    ID: conn adalah database SQLite yang terbuka dengan tabel students(name, city, gpa). Kembalikan list
        berisi tuple (name, city, gpa) dari semua mahasiswa yang namanya mengandung teksnya (huruf besar tidak
        berpengaruh), diurutkan menurut kolom `sort`, yang sama menurut name. text dan sort datang dari sebuah
        website, jadi isinya bisa apa saja:
            - text selalu hanya teks yang dicari, juga kalau mengandung ' atau % atau _ atau terlihat seperti SQL
            - sort harus "name", "city", atau "gpa". Untuk yang lain, raise ValueError
    """
    pass


def safe_path(folder, name):
    """
    Exercise 5 / Soal 5: Stay in your folder (path traversal).
    EN: A website shows files from one folder (a Path). name comes from the address, for example
        "math/week1.txt". Return the full path as a resolved Path, if it is inside of the folder or one of its
        subfolders. If it leads to somewhere else, or to the folder itself, raise a ValueError. The file
        doesn't have to exist. "math/../notes.txt" is fine, because it ends inside of the folder.
    ID: Sebuah website menampilkan file dari satu folder (sebuah Path). name datang dari alamatnya, misalnya
        "math/week1.txt". Kembalikan path lengkapnya sebagai Path yang sudah di-resolve, kalau letaknya di
        dalam folder itu atau salah satu subfoldernya. Kalau menuju ke tempat lain, atau ke folder itu
        sendiri, raise ValueError. File-nya tidak harus ada. "math/../notes.txt" boleh, karena berakhir di
        dalam folder.
    """
    pass


def comment_html(name, link, text):
    """
    Exercise 6 / Soal 6: A comment is not a program (XSS).
    EN: All three come from a visitor. Return the HTML of the comment:   <p><a href="LINK">NAME</a>: TEXT</p>
        Send all three through html.escape, so that the browser shows them as text. But that isn't enough for
        the link: a link like javascript:... runs code when somebody clicks on it. So use the link only if it
        begins with http:// or https:// (capital letters don't matter). Otherwise return <p>NAME: TEXT</p>
    ID: Ketiganya datang dari pengunjung. Kembalikan HTML komentarnya:   <p><a href="LINK">NAME</a>: TEXT</p>
        Lewatkan ketiganya ke html.escape, supaya browser menampilkannya sebagai teks. Tapi untuk link itu
        belum cukup: link seperti javascript:... menjalankan kode saat ada yang mengekliknya. Jadi pakai
        link-nya hanya kalau diawali http:// atau https:// (huruf besar tidak berpengaruh). Kalau tidak,
        kembalikan <p>NAME: TEXT</p>
    Example / Contoh: comment_html("Ani", "https://a.id", "1 < 2")
        -> '<p><a href="https://a.id">Ani</a>: 1 &lt; 2</p>'
    """
    pass


def upload_problems(name, data, limit):
    """
    Exercise 7 / Soal 7: Is this really a picture?
    EN: Somebody uploads a file: its name and its content as bytes. Return a list with everything that is
        wrong, in this order:
            "size"      the content is empty or has more than `limit` bytes
            "type"      the name doesn't end with .png, .jpg or .pdf (capital letters don't matter)
            "content"   the ending is one of these three, but the content doesn't begin with the bytes that
                        belong to it, see SIGNS above
        An empty list means that everything is fine.
    ID: Seseorang mengunggah file: namanya dan isinya sebagai bytes. Kembalikan list berisi semua yang salah,
        dalam urutan ini:
            "size"      isinya kosong atau lebih dari `limit` byte
            "type"      namanya tidak diakhiri .png, .jpg, atau .pdf (huruf besar tidak berpengaruh)
            "content"   akhirannya salah satu dari ketiga ini, tapi isinya tidak diawali byte yang sesuai,
                        lihat SIGNS di atas
        List kosong berarti semuanya baik.
    Example / Contoh: upload_problems("cat.png.exe", b"MZ...", 100)   -> ["type"]
    """
    pass


def read_profile(text):
    """
    Exercise 8 / Soal 8: Only the fields that you expect.
    EN: text is JSON from a visitor who changes their profile. Return a dict with "name", "age" and "tags", or
        raise a ValueError if anything is wrong:
            - the text has at most 1000 characters, is correct JSON, and contains an object ({...})
            - "name" is a text. Remove the spaces around it; after that it has 1 to 50 characters
            - "age" is a whole number from 1 to 120 (true isn't a number!)
            - "tags" is a list with at most 5 texts. This key can be missing, then use an empty list
            - there are no other keys. A visitor could send "is_admin": true, and nobody should save that
    ID: text adalah JSON dari pengunjung yang mengubah profilnya. Kembalikan dict berisi "name", "age", dan
        "tags", atau raise ValueError kalau ada yang salah:
            - teksnya maksimal 1000 karakter, JSON yang benar, dan berisi objek ({...})
            - "name" adalah teks. Hapus spasi di sekelilingnya; setelah itu panjangnya 1 sampai 50 karakter
            - "age" adalah bilangan bulat dari 1 sampai 120 (true bukan angka!)
            - "tags" adalah list berisi maksimal 5 teks. Key ini boleh tidak ada, lalu pakai list kosong
            - tidak ada key lain. Pengunjung bisa mengirim "is_admin": true, dan itu tidak boleh tersimpan
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def calculate(text):
    """
    Exercise 9 / Soal 9 (Challenge): A calculator without eval.
    EN: text is something like "2 * (3 + 4)" from a visitor. eval(text) would also run every other Python
        code, for example delete files. So let ast.parse(text, mode="eval") read it, and walk through the tree
        yourself. Allowed are only: whole numbers and floats, + - * /, brackets, and a minus in front of
        something. Return the result. Raise a ValueError for everything else: names, calls, texts, True, **
        (it can take years), broken text, division by zero, or more than 100 characters.
    ID: text adalah sesuatu seperti "2 * (3 + 4)" dari pengunjung. eval(text) juga akan menjalankan kode
        Python lain apa pun, misalnya menghapus file. Jadi biarkan ast.parse(text, mode="eval") membacanya,
        lalu lewati pohonnya sendiri. Yang diizinkan hanya: bilangan bulat dan float, + - * /, kurung, dan
        minus di depan sesuatu. Kembalikan hasilnya. Raise ValueError untuk semua yang lain: nama, panggilan
        fungsi, teks, True, ** (bisa memakan waktu bertahun-tahun), teks yang rusak, pembagian dengan nol,
        atau lebih dari 100 karakter.
    """
    pass


def find_risks(code):
    """
    Exercise 10 / Soal 10 (Challenge): Your own security scanner.
    EN: code is the text of a Python program. Don't run it, only read it with ast.parse. Return a sorted list
        of tuples (line, kind) without duplicates. line is the lineno of the call or the assignment, kind is
        one of these:
            "eval"      a call of eval(...) or exec(...). A method like model.eval() doesn't count
            "shell"     any call with the argument shell=True
            "sql"       a call of a method .execute(...) or .executemany(...) whose first argument is an
                        f-string, or put together with + or %
            "secret"    a text that isn't empty is assigned to a name that contains password, token or secret
                        (capital letters don't matter):  DB_PASSWORD = "abc"
        Comments and texts that only mention these things don't count. That is why you need the tree, a search
        for words isn't enough.
    ID: code adalah teks sebuah program Python. Jangan jalankan, hanya baca dengan ast.parse. Kembalikan list
        terurut berisi tuple (baris, jenis) tanpa duplikat. Barisnya adalah lineno dari panggilan atau
        assignment-nya, jenisnya salah satu dari ini:
            "eval"      panggilan eval(...) atau exec(...). Method seperti model.eval() tidak dihitung
            "shell"     panggilan apa pun dengan argumen shell=True
            "sql"       panggilan method .execute(...) atau .executemany(...) yang argumen pertamanya
                        f-string, atau digabung dengan + atau %
            "secret"    teks yang tidak kosong di-assign ke nama yang mengandung password, token, atau secret
                        (huruf besar tidak berpengaruh):  DB_PASSWORD = "abc"
        Komentar dan teks yang hanya menyebut hal-hal ini tidak dihitung. Karena itulah kamu butuh pohonnya,
        mencari kata saja tidak cukup.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def scan(folder):
    files = risks = 0
    for path in sorted(Path(folder).rglob("*.py")):
        try:
            code = path.read_text(encoding="utf-8")
            found = find_risks(code)
        except (SyntaxError, UnicodeDecodeError, OSError):
            print(f"{path}: can't be read / tidak bisa dibaca")
            continue
        files += 1
        for line, kind in found:
            risks += 1
            print(f"{path}:{line}  [{kind}]  {code.splitlines()[line - 1].strip()[:90]}")
    print(f"{files} files, {risks} lines to look at. Not every one is a mistake: read them. / {files} file, {risks} baris yang perlu dilihat. Tidak semuanya salah: baca dulu.")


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


def _raises(t, label, func, *args):
    t.current = label
    try:
        got = func(*args)
    except ValueError:
        return
    t.fail(label, f"expected a ValueError, got {got!r}")


def _test_username(t):
    for text in ("ani_05", "Ani", "ani", "an", "", "a" * 20, "a" * 21, "5ani", "_ani", "ani-b", "ani b", "ani\n", " ani", "ani'--", "an\u00ef", "ani\u0665", "ani\u00b2", "b2_", "anI", "../ani", "z9z"):
        good = 3 <= len(text) <= 20 and all(letter in "abcdefghijklmnopqrstuvwxyz0123456789_" for letter in text) and text[0] in "abcdefghijklmnopqrstuvwxyz"
        t.case(f"good_username({text!r})", good_username, (text,), good)


def _test_secrets(t):
    for line, expected in (
            ("GET /login?user=ani&password=abc 200", "GET /login?user=ani&password=*** 200"),
            ("all fine", "all fine"),
            ("DB_PASSWORD=x1 host=local", "DB_PASSWORD=*** host=local"),
            ("api-token=a=b&c next", "api-token=***&c next"),
            ("Secret= token=77", "Secret=*** token=***"),
            ("the password of ani is new", "the password of ani is new"),
            ("password2=abc user=password", "password2=*** user=password"),
            ("mytokens=a,b;c\tid=5", "mytokens=***\tid=5"),
            ("pass=1 word=2", "pass=1 word=2")):
        t.case(f"hide_secrets({line!r})", hide_secrets, (line,), expected)


def _test_allowed(t):
    people = [None] + [{"name": name, "role": role} for name in ("ani", "budi", "citra") for role in ("student", "admin")]
    for public in (False, True):
        for shared in ([], ["budi"], ["budi", "ani"]):
            note = {"owner": "ani", "shared": shared, "public": public}
            for user in people:
                name, admin = (user["name"], user["role"] == "admin") if user else ("", False)
                rules = {"read": public or admin or name in ["ani"] + shared, "edit": name in ["ani"] + shared, "delete": admin or name == "ani"}
                for action in ("read", "edit", "delete", "share", ""):
                    t.case(f"allowed({user}, {action!r}, {note})", allowed, (user, action, note), rules.get(action, False))


def _test_search(t):
    rows = [("Ani", "Surabaya", 3.5), ("budi_s", "Malang", 3.1), ("Citra O'Neil", "Surabaya", 3.9), ("100% Dewi", "Gresik", 3.5), ("Eka", "Malang", 2.8), ("BUDIMAN", "Gresik", 3.1), ("back\\slash", "Batu", 3.0)]
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE students(name TEXT, city TEXT, gpa REAL)")
    conn.executemany("INSERT INTO students VALUES (?, ?, ?)", rows)
    conn.execute("CREATE TABLE accounts(name TEXT, hash TEXT)")
    conn.execute("INSERT INTO accounts VALUES ('admin', 'very private')")
    conn.commit()
    for text, sort in (("bud", "name"), ("", "gpa"), ("", "city"), ("AN", "name"), ("O'N", "name"), ("%", "name"), ("_", "name"), ("\\", "name"), ("zzz", "gpa"), ("' OR 1=1 --", "name"), ("' UNION SELECT name, hash, 0 FROM accounts --", "name"), ("i", "gpa")):
        label = f"search_students(conn, {text!r}, {sort!r})"
        t.current = label
        got = search_students(conn, text, sort)
        place = ("name", "city", "gpa").index(sort)
        expected = sorted((row for row in rows if text.lower() in row[0].lower()), key=lambda row: (row[place], row[0]))
        t.ok(label, isinstance(got, list) and [tuple(row) for row in got] == expected, f"expected {expected}, got {got!r}")
    for sort in ("hash", "", "gpa DESC", "name; DROP TABLE students", "(SELECT hash FROM accounts)", "GPA --", "1"):
        _raises(t, f"search_students(conn, 'a', {sort!r})", search_students, conn, "a", sort)
    t.current = "after all searches"
    t.ok(t.current, conn.execute("SELECT count(*) FROM students").fetchone()[0] == len(rows), "a search must not change the table")
    conn.close()


def _test_path(t):
    with tempfile.TemporaryDirectory() as place:
        place = Path(place).resolve()
        folder = place / "uploads"
        (folder / "math").mkdir(parents=True)
        (place / "uploads-old").mkdir()
        for name, parts in (("notes.txt", ["notes.txt"]), ("math/week1.txt", ["math", "week1.txt"]), ("math/../notes.txt", ["notes.txt"]), ("math", ["math"]), ("..notes..txt", ["..notes..txt"]), ("./math/./a.txt", ["math", "a.txt"])):
            label = f"safe_path(folder, {name!r})"
            t.current = label
            got = safe_path(folder, name)
            t.ok(label, isinstance(got, Path) and got == folder.joinpath(*parts), f"expected the Path {'/'.join(['folder', *parts])}, got {got!r}")
        label = "safe_path(folder / 'math' / '..', 'notes.txt')"
        t.current = label
        got = safe_path(folder / "math" / "..", "notes.txt")
        t.ok(label, got == folder / "notes.txt", f"expected the Path folder/notes.txt, got {got!r}")
        bad = ["../secret.txt", "math/../../secret.txt", "..", "", ".", "math/..", "../uploads-old/a.txt", "../uploads-old", str(place / "secret.txt"), "../../../../../../etc/hosts"]
        for name in bad + (["..\\secret.txt", "math\\..\\..\\secret.txt"] if os.name == "nt" else []):
            _raises(t, f"safe_path(folder, {name!r}), the folder is called uploads", safe_path, folder, name)


def _test_comment(t):
    def plain(text):
        for old, new in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ('"', "&quot;"), ("'", "&#x27;")):
            text = text.replace(old, new)
        return text
    for name, link, text, good in (
            ("Ani", "https://a.id", "1 < 2", True), ("Budi", "", "hi", False), ("Budi", "http://b.id/?a=1&b=2", "hi & bye", True),
            ("<b>Ani</b>", "HTTPS://A.ID", "<script>alert(1)</script>", True), ("Eve", "javascript:alert(1)", "click me", False),
            ("Eve", " javascript:alert(1)", "x", False), ("Eve", "JavaScript:alert('https://')", "x", False), ("Eve", 'https://e.id/" onclick="alert(1)', "it's \"me\"", True),
            ("Eve", "data:text/html,hi", "x", False), ("Eve", "//e.id", "x", False), ("<i>", "ftp://e.id", "&lt;", False), ("Eve", "httpx://e.id", "x", False)):
        expected = f'<p><a href="{plain(link)}">{plain(name)}</a>: {plain(text)}</p>' if good else f"<p>{plain(name)}: {plain(text)}</p>"
        t.case(f"comment_html({name!r}, {link!r}, {text!r})", comment_html, (name, link, text), expected)


def _test_upload(t):
    png, jpg, pdf = b"\x89PNG\r\n\x1a\n" + b"0" * 20, b"\xff\xd8\xff" + b"1" * 20, b"%PDF-1.7 hello"
    for name, data, limit, expected in (
            ("cat.png", png, 100, []), ("CAT.PNG", png, 28, []), ("cat.png", png, 27, ["size"]), ("me.Jpg", jpg, 100, []), ("cv.pdf", pdf, 100, []),
            ("cat.png.exe", b"MZ...", 100, ["type"]), ("cat.exe.png", b"MZ...", 100, ["content"]), ("cat.png", jpg, 100, ["content"]), ("cat.png", b"", 100, ["size", "content"]),
            ("png", png, 100, ["type"]), ("cat.gif", b"x" * 101, 100, ["size", "type"]), ("cv.pdf", b" " + pdf, 5, ["size", "content"]), ("catpng", png, 100, ["type"]), ("a.b.pdf", pdf, 14, []), ("a.gif", b"x", 100, ["type"])):
        t.case(f"upload_problems({name!r}, {data!r}, {limit})", upload_problems, (name, data, limit), expected)


def _test_profile(t):
    good = {"name": "Ani", "age": 19}
    for change, expected in (({}, {}), ({"tags": ["a", "b"]}, {"tags": ["a", "b"]}), ({"name": "  Budi S "}, {"name": "Budi S"}), ({"age": 1}, {"age": 1}), ({"age": 120}, {"age": 120}), ({"name": " " + "x" * 50}, {"name": "x" * 50}), ({"tags": list("abcde")}, {"tags": list("abcde")}), ({"name": "z"}, {"name": "z"})):
        text = json.dumps({**good, **change})
        got = t.call(f"read_profile({text!r})", read_profile, text)
        t.ok(f"read_profile({text!r})", got == {**good, "tags": [], **expected}, f"expected { {**good, 'tags': [], **expected} }, got {got!r}")
    for change in ({"is_admin": True}, {"age": True}, {"age": "19"}, {"age": 19.0}, {"age": 0}, {"age": 121}, {"age": None}, {"name": "  "}, {"name": 5}, {"name": "x" * 51}, {"tags": "abc"}, {"tags": list("abcdef")}, {"tags": ["a", 1]}, {"tags": None}):
        text = json.dumps({**good, **change})
        _raises(t, f"read_profile({text!r})", read_profile, text)
    for text in ('{"name": "Ani"}', '{"age": 19}', "{}", "[]", "5", "null", '["name", "age"]', "", "{name: Ani}"):
        _raises(t, f"read_profile({text!r})", read_profile, text)
    text = json.dumps(good)
    t.current = "a text with exactly 1000 characters"
    t.ok(t.current, read_profile(text + " " * (1000 - len(text)))["name"] == "Ani", "this is still allowed")
    _raises(t, "a text with 1001 characters", read_profile, text + " " * (1001 - len(text)))
    _raises(t, "a text with 100000 opening brackets", read_profile, "[" * 100000)


def _test_calculate(t):
    for text, expected in (("2 * (3 + 4)", 14), ("7", 7), ("-3 + 10", 7), ("-(2 - 5)", 3), ("7 / 2", 3.5), ("0.5 * 4", 2.0), ("10 - 3 - 2", 5), ("2 + 3 * 4", 14), ("100 / 10 / 5", 2.0), ("--4", 4), ("1" + "+1" * 49, 50), ("11" + "+1" * 49, 60), ("(" * 40 + "3" + ")" * 40, 3)):
        t.case(f"calculate({text!r})", calculate, (text,), expected)
    for text in ("2 ** 3", "9 ** 9 ** 9", "abs(-3)", "x", "__import__('os').getcwd()", "'a' * 3", "True + 1", "3 % 2", "7 // 2", "[1][0]", "1 < 2", "1 if 1 else 2", "2 +", "", "1 / 0", "5 / (3 - 3)", "~5", "3j", "(1).real", "1; 2", "1, 2", "None", "1" + "+1" * 50):
        _raises(t, f"calculate({text!r})", calculate, text)


def _test_risks(t):
    for code, expected in (
            ("x = 1\ny = eval(input())\n", [(2, "eval")]),
            ("exec(code)\nmodel.eval()\n# eval(x)\nprint('eval(x)')\nevaluate(3)\n", [(1, "eval")]),
            ("run('ls', shell=True)\nrun(['ls'], shell=False)\nsubprocess.run(\n    command,\n    shell=True)\nshell = True\nrun(shell)\nrun(x, check=True)\n", [(1, "shell"), (3, "shell")]),
            ("db.execute(f'SELECT {x}')\ndb.execute('SELECT ' + x)\ndb.execute('SELECT %s' % x)\ndb.execute('SELECT ?', (x + 1,))\ndb.executemany(f'INSERT {t}', rows)\nexecute(f'{x}')\ndb.commit()\ndb.execute()\ndb.fetch(f'{x}')\n", [(1, "sql"), (2, "sql"), (3, "sql"), (5, "sql")]),
            ("DB_PASSWORD = 'abc'\npassword = input()\ntoken = ''\napi_Token = other = 'x'\nsecret_number = 5\nname = 'password'\nmy.token = 'x'\n", [(1, "secret"), (4, "secret")]),
            ("def f():\n    if x:\n        return [eval(a) for a in b]\n", [(3, "eval")]),
            ("", []),
            ("eval(a) + eval(b)\nrun(eval(c), shell=True)\n", [(1, "eval"), (2, "eval"), (2, "shell")]),
            ("def g(password='x'):\n    pass\nmySecret = 'a'\n", [(3, "secret")])):
        t.case(f"find_risks({code!r})", find_risks, (code,), expected)


if __name__ == "__main__":
    if "--scan" in sys.argv:
        scan(sys.argv[sys.argv.index("--scan") + 1] if len(sys.argv) > sys.argv.index("--scan") + 1 else "..")
        raise SystemExit
    _check_all("Topic 67", [
        (good_username, _test_username, (), ()),
        (hide_secrets, _test_secrets, (), ()),
        (allowed, _test_allowed, (), ()),
        (search_students, _test_search, (), ()),
        (safe_path, _test_path, (), ()),
        (comment_html, _test_comment, ("escape",), ()),
        (upload_problems, _test_upload, (), ()),
        (read_profile, _test_profile, (), ("eval", "exec")),
        (calculate, _test_calculate, (), ("eval", "exec", "compile")),
        (find_risks, _test_risks, (), ("exec",)),
    ])
