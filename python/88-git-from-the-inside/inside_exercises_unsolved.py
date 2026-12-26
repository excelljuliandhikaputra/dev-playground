"""
Topic 88 - Git from the Inside Exercises (UNSOLVED)
Topik 88 - Latihan Git dari Dalam (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python inside_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python inside_exercises_solved.py --look
       Your functions look at this real repository and are compared with git. This only reads, it changes nothing.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python inside_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python inside_exercises_solved.py --look
       Fungsi buatanmu melihat repository sungguhan ini dan dibandingkan dengan git. Ini hanya membaca, tidak
       mengubah apa pun.

The history in Exercises 2, 3, 5, and 6 / Riwayat di Soal 2, 3, 5, dan 6:
    EN: commits is a dictionary: id -> (time, list of the parents' ids). The first commit has no parents, a
        merge has two. Every commit is newer than its parents, and all times are different.
    ID: commits adalah dictionary: id -> (waktu, list id parent-nya). Commit pertama tidak punya parent, merge
        punya dua. Setiap commit lebih baru dari parent-nya, dan semua waktunya berbeda.

Rules / Aturan:
    - Only use the standard library, and don't call git. / Hanya pakai library standar, dan jangan memanggil git.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as inside_exercises_solved.py. / Simpan jawabanmu sebagai inside_exercises_solved.py.
"""

import difflib
import hashlib
import subprocess
import sys
from fnmatch import fnmatchcase
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def blob_id(content):
    """
    Exercise 1 / Soal 1: Where do these strange names come from?
    EN: Git gives the content of every file a name with 40 characters: the SHA-1 hash (hexadecimal) of the
        bytes "blob ", then the length of the content in bytes as a text, then one zero byte (b"\\0"), then
        the content. content is bytes. Return the name.
    ID: Git memberi isi setiap file sebuah nama berisi 40 karakter: hash SHA-1 (heksadesimal) dari byte "blob
        ", lalu panjang isinya dalam byte sebagai teks, lalu satu byte nol (b"\\0"), lalu isinya. content
        berupa bytes. Kembalikan namanya.
    Example / Contoh: blob_id(b"hello\\n")   -> "ce013625030ba8dba906f756967f9e9ca394464a"
    """
    pass


def history(commits, start):
    """
    Exercise 2 / Soal 2: What does `git log` show?
    EN: Return the list of all commits that you can reach from start through the parents, start included, the
        newest first. Each commit appears only once. There can be 20,000.
    ID: Kembalikan list berisi semua commit yang bisa dicapai dari start lewat parent-nya, termasuk start,
        yang terbaru dulu. Setiap commit hanya muncul sekali. Bisa ada 20.000.
    Example / Contoh: history({"a": (1, []), "b": (2, ["a"]), "c": (3, ["a"])}, "b")   -> ["b", "a"]
    """
    pass


def push(commits, remote, mine):
    """
    Exercise 3 / Soal 3: Why was my push rejected?
    EN: remote is the newest commit on GitHub, mine is the newest one on your computer. Return
            "up to date"     if both are the same commit,
            "fast-forward"   if remote is in the history of mine: GitHub only has to move forward,
            "rejected"       in all other cases: commits on GitHub would get lost.
    ID: remote adalah commit terbaru di GitHub, mine yang terbaru di komputermu. Kembalikan
            "up to date"     kalau keduanya commit yang sama,
            "fast-forward"   kalau remote ada di riwayat mine: GitHub hanya perlu maju,
            "rejected"       di semua kasus lain: commit di GitHub akan hilang.
    Example / Contoh: push({"a": (1, []), "b": (2, ["a"]), "c": (3, ["a"])}, "b", "c")   -> "rejected"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def status(head, index, disk):
    """
    Exercise 4 / Soal 4: The two letters of `git status --short`.
    EN: Git compares three lists, each a dictionary: path -> name of the content. head = the last commit,
        index = what you have added with git add, disk = your folder. For every path in head or index there
        are two letters:
            first letter (head -> index):   "A" only in index, "D" only in head, "M" different, " " the same
            second letter (index -> disk):  "D" in index but not on the disk, "M" different, " " the same or
                                            not in index
        Return a list of texts "XY path", sorted by path, without those that have two spaces. After them come
        all paths that are on the disk but not in index, as "?? path", also sorted.
    ID: Git membandingkan tiga daftar, masing-masing dictionary: path -> nama isinya. head = commit terakhir,
        index = yang sudah kamu tambahkan dengan git add, disk = folder kamu. Untuk setiap path di head atau
        index ada dua huruf:
            huruf pertama (head -> index):  "A" hanya di index, "D" hanya di head, "M" berbeda, " " sama
            huruf kedua (index -> disk):    "D" ada di index tapi tidak di disk, "M" berbeda, " " sama atau
                                            tidak ada di index
        Kembalikan list berisi teks "XY path", diurutkan menurut path, tanpa yang berisi dua spasi. Setelah
        itu semua path yang ada di disk tapi tidak di index, sebagai "?? path", juga diurutkan.
    Example / Contoh: status({"a.py": 1}, {"a.py": 2}, {"a.py": 3, "b.py": 4})   -> ["MM a.py", "?? b.py"]
    """
    pass


def ahead_behind(commits, mine, remote):
    """
    Exercise 5 / Soal 5: "Your branch is ahead by 2 commits."
    EN: Return a tuple: (number of commits in the history of mine that aren't in the history of remote, number
        of commits in the history of remote that aren't in the history of mine).
    ID: Kembalikan tuple: (jumlah commit di riwayat mine yang tidak ada di riwayat remote, jumlah commit di
        riwayat remote yang tidak ada di riwayat mine).
    Example / Contoh: ahead_behind({"a": (1, []), "b": (2, ["a"]), "c": (3, ["b"]), "d": (4, ["a"])}, "c",
        "d")
        -> (2, 1)
    """
    pass


def merge_bases(commits, one, two):
    """
    Exercise 6 / Soal 6: Where did we separate?
    EN: Before git merges, it looks for the last common commit. Take all commits that are in both histories,
        and leave out each one that is in the history of another of them. Return the sorted list of the rest.
        (Usually it is one. It is an empty list if the histories have nothing in common.)
    ID: Sebelum git melakukan merge, ia mencari commit bersama yang terakhir. Ambil semua commit yang ada di
        kedua riwayat, dan buang setiap commit yang ada di riwayat commit lain di antaranya. Kembalikan list
        urut berisi sisanya. (Biasanya satu. List-nya kosong kalau kedua riwayat tidak punya commit bersama.)
    Example / Contoh: merge_bases({"a": (1, []), "b": (2, ["a"]), "c": (3, ["b"]), "d": (4, ["b"])}, "c", "d")
        -> ["b"]
    """
    pass


def merge_files(base, ours, theirs):
    """
    Exercise 7 / Soal 7: Who changed what? (three-way merge)
    EN: Three dictionaries: path -> name of the content. base = the last common commit, ours and theirs = the
        two sides now. For every path: if both sides have the same (or both have deleted it), take that. If
        only one side has changed it compared with base (a new or deleted file is also a change), take the
        change. If both have changed it in different ways, it is a conflict. Return a tuple: (dictionary with
        the result without the conflicts, sorted list of the paths with a conflict). (The order of the paths
        in the dictionary: sorted.)
    ID: Tiga dictionary: path -> nama isinya. base = commit bersama yang terakhir, ours dan theirs = kedua
        sisi sekarang. Untuk setiap path: kalau kedua sisi punya yang sama (atau keduanya sudah menghapusnya),
        ambil itu. Kalau hanya satu sisi yang mengubahnya dibandingkan base (file baru atau terhapus juga
        termasuk perubahan), ambil perubahannya. Kalau keduanya mengubahnya dengan cara berbeda, itu konflik.
        Kembalikan tuple: (dictionary berisi hasilnya tanpa yang konflik, list urut berisi path yang konflik).
        (Urutan path di dictionary: terurut.)
    Example / Contoh: merge_files({"a": 1, "b": 1}, {"a": 2, "b": 1}, {"a": 3})   -> ({}, ["a"])
    """
    pass


def is_ignored(rules, path):
    """
    Exercise 8 / Soal 8: The file .gitignore.
    EN: rules is the list of the lines in .gitignore, path is a file like "app/data/x.log". These are the
        rules of git (a little shorter):
            - Skip empty lines and lines that begin with #.
            - A / at the end: the rule is only for folders. Remove it before you go on.
            - Is there still a / (at the beginning or in the middle)? Then the rule is for the whole path from
              the top: "/x.log" or "app/*.log". Otherwise it is for a name in any folder: "*.log".
            - * stands for any number of characters, but never for a /. (Use fnmatchcase for one name.)
            - A ! at the beginning: not ignored after all. If several rules fit, the last one counts.
            - Check the folders from the top first ("app", then "app/data"), and then the file. As soon as a
              folder is ignored, everything in it is ignored.
        Return True or False.
    ID: rules adalah list baris di .gitignore, path adalah file seperti "app/data/x.log". Ini aturan git
        (sedikit dipersingkat):
            - Lewati baris kosong dan baris yang diawali #.
            - Ada / di akhir: aturannya hanya untuk folder. Hapus itu sebelum melanjutkan.
            - Masih ada / (di awal atau di tengah)? Maka aturannya untuk seluruh path dari paling atas:
              "/x.log" atau "app/*.log". Kalau tidak, aturannya untuk nama di folder mana pun: "*.log".
            - * berarti karakter apa pun sebanyak apa pun, tapi tidak pernah untuk /. (Pakai fnmatchcase untuk
              satu nama.)
            - Ada ! di awal: ternyata tidak diabaikan. Kalau beberapa aturan cocok, yang terakhir berlaku.
            - Periksa foldernya dulu dari paling atas ("app", lalu "app/data"), baru file-nya. Begitu sebuah
              folder diabaikan, semua isinya diabaikan.
        Kembalikan True atau False.
    Example / Contoh: is_ignored(["*.log", "!keep.log"], "app/x.log")   -> True,   is_ignored(["*.log",
        "!keep.log"], "app/keep.log")
        -> False
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def tree_id(files):
    """
    Exercise 9 / Soal 9 (Challenge): One name for a whole folder.
    EN: files is a dictionary: path -> content (bytes), for example {"a.py": b"1", "app/b.py": b"2"}. A folder
        is also saved under a name. Its content is one entry after the other, without anything between them:
            for a file:    b"100644 ", its name, b"\\0", its blob_id as 20 bytes (bytes.fromhex)
            for a folder:  b"40000 ", its name, b"\\0", its own tree_id as 20 bytes
        The entries are sorted by name (as bytes, UTF-8), but a folder is sorted as if its name ended with
        "/". The name of the folder is calculated as in Exercise 1, with "tree " instead of "blob ". Return
        the name of the top folder.
    ID: files adalah dictionary: path -> isi (bytes), misalnya {"a.py": b"1", "app/b.py": b"2"}. Sebuah folder
        juga disimpan dengan sebuah nama. Isinya adalah entri demi entri, tanpa apa pun di antaranya:
            untuk file:    b"100644 ", namanya, b"\\0", blob_id-nya sebagai 20 byte (bytes.fromhex)
            untuk folder:  b"40000 ", namanya, b"\\0", tree_id-nya sendiri sebagai 20 byte
        Entrinya diurutkan menurut nama (sebagai byte, UTF-8), tapi folder diurutkan seolah-olah namanya
        diakhiri "/". Nama foldernya dihitung seperti di Soal 1, dengan "tree " sebagai ganti "blob ".
        Kembalikan nama folder paling atas.
    Example / Contoh: tree_id({})   -> "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
    """
    pass


def merge_lines(base, ours, theirs):
    """
    Exercise 10 / Soal 10 (Challenge): Make your own CONFLICT.
    EN: Now the inside of one file: three lists of lines. Lines of base that are still there in ours AND in
        theirs are fixed. Between two fixed lines (and before the first and after the last one) there are
        three pieces: of base, ours, and theirs. Merge each group of three as in Exercise 7. For a conflict,
        write these lines: "<<<<<<< ours", the piece of ours, "=======", the piece of theirs, ">>>>>>>
        theirs". Return the list of all lines. (To find out which lines are still there,
        difflib.SequenceMatcher(None, old, new, autojunk=False).get_matching_blocks() helps.)
    ID: Sekarang isi satu file: tiga list berisi baris. Baris di base yang masih ada di ours DAN di theirs
        disebut tetap. Di antara dua baris tetap (dan sebelum yang pertama dan setelah yang terakhir) ada tiga
        potongan: dari base, ours, dan theirs. Gabungkan setiap kelompok tiga ini seperti di Soal 7. Untuk
        konflik, tulis baris ini: "<<<<<<< ours", potongan dari ours, "=======", potongan dari theirs,
        ">>>>>>> theirs". Kembalikan list berisi semua barisnya. (Untuk mengetahui baris mana yang masih ada,
        difflib.SequenceMatcher(None, old, new, autojunk=False).get_matching_blocks() membantu.)
    Example / Contoh: merge_lines(["a", "b", "c"], ["a", "B", "c"], ["a", "b", "c", "d"])   -> ["a", "B", "c", "d"]
    """
    pass


# ---------------------------------------------------------------------------
# --look: your functions and git, on this repository / fungsimu dan git, di repository ini
# ---------------------------------------------------------------------------

def git(*words):
    folder = Path(__file__).resolve().parent
    done = subprocess.run(["git", *words], cwd=folder, capture_output=True)
    return done.stdout if done.returncode == 0 else b""


def show_look():
    here = Path(__file__).resolve()
    lines = git("log", "--format=%H %ct %P").decode().splitlines()
    if not lines:
        print("This folder is not in a git repository. / Folder ini tidak ada di repository git.")
        return
    print(f"{'':34}{'you / kamu':44}git")
    print(f"{'this file / file ini':34}{blob_id(here.read_bytes()):44}{git('hash-object', '--no-filters', here.name).decode().strip()}")
    names = git("ls-tree", "-r", "--name-only", "HEAD", ".").decode().split()
    if names:
        files = {name: git("show", f"HEAD:./{name}") for name in names}
        print(f"{'this folder / folder ini':34}{tree_id(files):44}{git('rev-parse', 'HEAD:./').decode().strip()}")
    commits = {}
    for line in lines:
        name, time, *parents = line.split()
        commits[name] = (int(time), parents)
    head = lines[0].split()[0]
    print(f"{'commits':34}{len(history(commits, head)):<44}{git('rev-list', '--count', 'HEAD').decode().strip()}")
    remote = git("rev-parse", "@{upstream}").decode().strip()
    if remote in commits:
        print(f"{'ahead, behind':34}{str(ahead_behind(commits, head, remote)):44}{git('rev-list', '--left-right', '--count', 'HEAD...@{upstream}').decode().split()}")
        print("git push would say / git push akan bilang:", push(commits, remote, head))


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


def _test_blob(t):
    for content, expected in ((b'hello\n', 'ce013625030ba8dba906f756967f9e9ca394464a'), (b'', 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'), (b'kopi \xe2\x98\x95 \xc3\xa9', '38023376f899d3e08aef36bb12274d4e387c8f44'), (b'a\r\nb\x00c', '49715e57008dc7bc112fe7697a970eec153b35dc'), (b'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx', '14c7dfdd4258dec5c0e9d2e919bd249bd674be1f')):
        t.case(f"blob_id({content})", blob_id, (content,), expected)


def _test_history(t):
    for commits, start, expected in (({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'b', ['b', 'a']), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'a', ['a']), ({'r': (1, []), 'x': (2, ['r']), 'y': (3, ['r']), 'm': (4, ['x', 'y']), 'n': (5, ['y', 'x']), 'p': (6, ['m']), 'q': (7, ['n'])}, 'q', ['q', 'n', 'y', 'x', 'r']), ({'b': (53, ['f']), 'i': (18, ['h']), 'f': (23, ['i']), 'g': (89, ['a']), 'h': (16, []), 'a': (42, ['f']), 'c': (57, ['b']), 'd': (78, ['a']), 'e': (29, ['h'])}, 'g', ['g', 'a', 'f', 'i', 'h']), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'i', ['i', 'g', 'l', 'b', 'd', 'j', 'k', 'a', 'e', 'c', 'f']), ({'c': (94, ['a', 'f']), 'f': (87, ['k']), 'j': (18, []), 'a': (89, ['b', 'f']), 'k': (82, ['i']), 'i': (50, ['j', 'g']), 'g': (39, ['j', 'd']), 'b': (66, ['j', 'h']), 'h': (62, ['g']), 'd': (6, []), 'e': (96, ['c', 'k'])}, 'e', ['e', 'c', 'a', 'f', 'k', 'b', 'h', 'i', 'g', 'j', 'd']), ({'b': (42, ['e']), 'e': (17, ['d']), 'n': (54, ['h', 'c']), 'c': (53, ['b', 'j']), 'f': (64, ['b', 'n']), 'd': (13, ['a']), 'i': (67, ['c']), 'l': (95, ['g']), 'm': (27, ['d']), 'a': (3, []), 'g': (75, ['n']), 'k': (88, ['g']), 'h': (43, ['j']), 'j': (24, ['d'])}, 'l', ['l', 'g', 'n', 'c', 'h', 'b', 'j', 'e', 'd', 'a'])):
        t.case(f"history({commits}, {start!r})", history, (commits, start), expected)
    long = {number: (number, [number - 1] if number else []) for number in range(20000)}
    t.case("20,000 commits", history, (long, 19998), list(range(19998, -1, -1)))
    ladder = {number: (number, [number - 1, number - 2] if number > 1 else []) for number in range(60)}
    t.case("many merges / banyak merge", history, (ladder, 59), list(range(59, -1, -1)))


def _test_push(t):
    for commits, remote, mine, expected in (({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'b', 'c', 'rejected'), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'a', 'c', 'fast-forward'), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'c', 'a', 'rejected'), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'b', 'b', 'up to date'), ({'r': (1, []), 'x': (2, ['r']), 'y': (3, ['r']), 'm': (4, ['x', 'y']), 'n': (5, ['y', 'x']), 'p': (6, ['m']), 'q': (7, ['n'])}, 'y', 'p', 'fast-forward'), ({'a': (1, []), 'b': (2, []), 'c': (3, ['a']), 'd': (4, ['b'])}, 'a', 'd', 'rejected'), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'a', 'i', 'fast-forward'), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'i', 'a', 'rejected')):
        t.case(f"push({commits}, {remote!r}, {mine!r})", push, (commits, remote, mine), expected)


def _test_status(t):
    for head, index, disk, expected in (({'a.py': 1}, {'a.py': 2}, {'a.py': 3, 'b.py': 4}, ['MM a.py', '?? b.py']), ({}, {}, {}, []), ({'a.py': 1}, {'a.py': 1}, {'a.py': 1}, []), ({'a.py': 1}, {}, {'a.py': 1}, ['D  a.py', '?? a.py']), ({'a.py': 1}, {'a.py': 1}, {}, [' D a.py']), ({}, {'n.py': 1}, {'n.py': 2}, ['AM n.py']), ({}, {'n.py': 1}, {}, ['AD n.py']), ({'a.py': 1, 'b.py': 1}, {'b.py': 1}, {'b.py': 1}, ['D  a.py']), ({'a.py': 1}, {'a.py': 2}, {'a.py': 1}, ['MM a.py']), ({'app/d.py': 2, 'z.txt': 1, 'a.py': 2, 'b.py': 2, 'B.md': 2, 'notes.txt': 2}, {'app/d.py': 2, 'a.py': 1, 'b.py': 2, 'app/c.py': 2, 'z.txt': 1}, {'notes.txt': 1, 'b.py': 2, 'B.md': 1, 'app/d.py': 2, 'z.txt': 1}, ['D  B.md', 'MD a.py', 'AD app/c.py', 'D  notes.txt', '?? B.md', '?? notes.txt']), ({'a.py': 2, 'z.txt': 2, 'B.md': 2, 'app/c.py': 1, 'notes.txt': 2}, {'app/c.py': 2, 'a.py': 2, 'app/d.py': 2, 'B.md': 2}, {'app/c.py': 2, 'app/d.py': 1, 'z.txt': 1}, [' D B.md', ' D a.py', 'M  app/c.py', 'AM app/d.py', 'D  notes.txt', 'D  z.txt', '?? z.txt']), ({'a.py': 2, 'app/d.py': 1, 'app/c.py': 1, 'z.txt': 1, 'notes.txt': 2}, {'app/d.py': 2, 'app/c.py': 1, 'b.py': 2, 'z.txt': 1, 'a.py': 1, 'B.md': 2}, {'app/d.py': 1, 'app/c.py': 1, 'notes.txt': 1, 'B.md': 2, 'a.py': 2}, ['A  B.md', 'MM a.py', 'MM app/d.py', 'AD b.py', 'D  notes.txt', ' D z.txt', '?? notes.txt']), ({'z.txt': 1, 'app/c.py': 1, 'app/d.py': 1, 'a.py': 1, 'notes.txt': 2}, {'app/d.py': 1, 'B.md': 1, 'z.txt': 2, 'b.py': 2, 'notes.txt': 1, 'a.py': 2}, {'app/d.py': 2, 'notes.txt': 1, 'b.py': 1, 'a.py': 1}, ['AD B.md', 'MM a.py', 'D  app/c.py', ' M app/d.py', 'AM b.py', 'M  notes.txt', 'MD z.txt']), ({'app/c.py': 2, 'notes.txt': 2, 'z.txt': 2, 'app/d.py': 2, 'a.py': 2, 'B.md': 2}, {'a.py': 1, 'app/d.py': 2, 'B.md': 2, 'z.txt': 2}, {'z.txt': 2, 'notes.txt': 2, 'b.py': 2}, [' D B.md', 'MD a.py', 'D  app/c.py', ' D app/d.py', 'D  notes.txt', '?? b.py', '?? notes.txt']), ({}, {}, {'m.py': 1, 'c.py': 1, 't.py': 1, 'a.py': 1, 'k.py': 1, 'app/z.py': 1, 'b.py': 1}, ['?? a.py', '?? app/z.py', '?? b.py', '?? c.py', '?? k.py', '?? m.py', '?? t.py'])):
        t.case(f"status({head}, {index}, {disk})", status, (head, index, disk), expected)


def _test_ahead(t):
    for commits, mine, remote, expected in (({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'b', 'c', (1, 1)), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['a'])}, 'c', 'd', (2, 1)), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'c', 'd', (1, 1)), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'c', 'b', (1, 0)), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'b', 'd', (0, 1)), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'd', 'd', (0, 0)), ({'r': (1, []), 'x': (2, ['r']), 'y': (3, ['r']), 'm': (4, ['x', 'y']), 'n': (5, ['y', 'x']), 'p': (6, ['m']), 'q': (7, ['n'])}, 'p', 'q', (2, 2)), ({'a': (1, []), 'b': (2, []), 'c': (3, ['a']), 'd': (4, ['b'])}, 'c', 'd', (2, 2)), ({'b': (53, ['f']), 'i': (18, ['h']), 'f': (23, ['i']), 'g': (89, ['a']), 'h': (16, []), 'a': (42, ['f']), 'c': (57, ['b']), 'd': (78, ['a']), 'e': (29, ['h'])}, 'g', 'd', (1, 1)), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'i', 'g', (1, 0)), ({'c': (94, ['a', 'f']), 'f': (87, ['k']), 'j': (18, []), 'a': (89, ['b', 'f']), 'k': (82, ['i']), 'i': (50, ['j', 'g']), 'g': (39, ['j', 'd']), 'b': (66, ['j', 'h']), 'h': (62, ['g']), 'd': (6, []), 'e': (96, ['c', 'k'])}, 'e', 'c', (1, 0)), ({'b': (42, ['e']), 'e': (17, ['d']), 'n': (54, ['h', 'c']), 'c': (53, ['b', 'j']), 'f': (64, ['b', 'n']), 'd': (13, ['a']), 'i': (67, ['c']), 'l': (95, ['g']), 'm': (27, ['d']), 'a': (3, []), 'g': (75, ['n']), 'k': (88, ['g']), 'h': (43, ['j']), 'j': (24, ['d'])}, 'l', 'k', (1, 1)), ({'b': (53, ['f']), 'i': (18, ['h']), 'f': (23, ['i']), 'g': (89, ['a']), 'h': (16, []), 'a': (42, ['f']), 'c': (57, ['b']), 'd': (78, ['a']), 'e': (29, ['h'])}, 'c', 'g', (2, 2)), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'h', 'i', (1, 5)), ({'c': (94, ['a', 'f']), 'f': (87, ['k']), 'j': (18, []), 'a': (89, ['b', 'f']), 'k': (82, ['i']), 'i': (50, ['j', 'g']), 'g': (39, ['j', 'd']), 'b': (66, ['j', 'h']), 'h': (62, ['g']), 'd': (6, []), 'e': (96, ['c', 'k'])}, 'a', 'e', (0, 2))):
        t.case(f"ahead_behind({commits}, {mine!r}, {remote!r})", ahead_behind, (commits, mine, remote), expected)


def _test_bases(t):
    for commits, one, two, expected in (({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['a'])}, 'b', 'c', ['a']), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['a'])}, 'c', 'd', ['a']), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'c', 'd', ['b']), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'c', 'b', ['b']), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'b', 'd', ['b']), ({'a': (1, []), 'b': (2, ['a']), 'c': (3, ['b']), 'd': (4, ['b'])}, 'd', 'd', ['d']), ({'r': (1, []), 'x': (2, ['r']), 'y': (3, ['r']), 'm': (4, ['x', 'y']), 'n': (5, ['y', 'x']), 'p': (6, ['m']), 'q': (7, ['n'])}, 'p', 'q', ['x', 'y']), ({'a': (1, []), 'b': (2, []), 'c': (3, ['a']), 'd': (4, ['b'])}, 'c', 'd', []), ({'b': (53, ['f']), 'i': (18, ['h']), 'f': (23, ['i']), 'g': (89, ['a']), 'h': (16, []), 'a': (42, ['f']), 'c': (57, ['b']), 'd': (78, ['a']), 'e': (29, ['h'])}, 'g', 'd', ['a']), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'i', 'g', ['g']), ({'c': (94, ['a', 'f']), 'f': (87, ['k']), 'j': (18, []), 'a': (89, ['b', 'f']), 'k': (82, ['i']), 'i': (50, ['j', 'g']), 'g': (39, ['j', 'd']), 'b': (66, ['j', 'h']), 'h': (62, ['g']), 'd': (6, []), 'e': (96, ['c', 'k'])}, 'e', 'c', ['c']), ({'b': (42, ['e']), 'e': (17, ['d']), 'n': (54, ['h', 'c']), 'c': (53, ['b', 'j']), 'f': (64, ['b', 'n']), 'd': (13, ['a']), 'i': (67, ['c']), 'l': (95, ['g']), 'm': (27, ['d']), 'a': (3, []), 'g': (75, ['n']), 'k': (88, ['g']), 'h': (43, ['j']), 'j': (24, ['d'])}, 'l', 'k', ['g']), ({'b': (53, ['f']), 'i': (18, ['h']), 'f': (23, ['i']), 'g': (89, ['a']), 'h': (16, []), 'a': (42, ['f']), 'c': (57, ['b']), 'd': (78, ['a']), 'e': (29, ['h'])}, 'c', 'g', ['f']), ({'c': (11, ['f']), 'l': (67, ['d', 'j']), 'd': (50, ['k']), 'h': (71, ['j']), 'e': (14, ['c']), 'b': (55, ['d']), 'k': (37, ['e', 'a']), 'a': (18, ['f', 'c']), 'i': (92, ['g']), 'g': (83, ['l', 'b']), 'f': (3, []), 'j': (40, ['k'])}, 'h', 'i', ['j']), ({'c': (94, ['a', 'f']), 'f': (87, ['k']), 'j': (18, []), 'a': (89, ['b', 'f']), 'k': (82, ['i']), 'i': (50, ['j', 'g']), 'g': (39, ['j', 'd']), 'b': (66, ['j', 'h']), 'h': (62, ['g']), 'd': (6, []), 'e': (96, ['c', 'k'])}, 'a', 'e', ['a'])):
        t.case(f"merge_bases({commits}, {one!r}, {two!r})", merge_bases, (commits, one, two), expected)


def _test_files(t):
    for base, ours, theirs, expected in (({'a': 1, 'b': 1}, {'a': 2, 'b': 1}, {'a': 3}, ({}, ['a'])), ({'a': 1}, {'a': 1}, {'a': 1}, ({'a': 1}, [])), ({}, {'n': 1}, {'m': 2}, ({'m': 2, 'n': 1}, [])), ({}, {'n': 1}, {'n': 2}, ({}, ['n'])), ({}, {'n': 1}, {'n': 1}, ({'n': 1}, [])), ({'a': 1}, {}, {'a': 2}, ({}, ['a'])), ({'a': 1}, {}, {}, ({}, [])), ({'a': 1}, {'a': 2}, {'a': 2}, ({'a': 2}, [])), ({'a': 1, 'b': 1, 'c': 1}, {'c': 2, 'b': 1, 'a': 1}, {'b': 3, 'a': 1, 'c': 1}, ({'a': 1, 'b': 3, 'c': 2}, [])), ({'c': 1, 'a': 2, 'f': 3, 'd': 3, 'e': 3, 'b': 2}, {'c': 3, 'b': 1, 'f': 2, 'd': 1, 'a': 2, 'e': 2}, {'f': 2, 'b': 2, 'e': 2, 'a': 1}, ({'a': 1, 'b': 1, 'e': 2, 'f': 2}, ['c', 'd'])), ({'d': 3, 'a': 3, 'b': 1, 'c': 3}, {'b': 1, 'f': 3, 'e': 3, 'a': 2, 'c': 2}, {'b': 1, 'a': 2, 'd': 3, 'e': 1}, ({'a': 2, 'b': 1, 'f': 3}, ['c', 'e'])), ({'d': 2, 'e': 3, 'a': 2}, {'d': 3, 'a': 1, 'f': 1, 'c': 2}, {'d': 3, 'a': 2, 'c': 2}, ({'a': 1, 'c': 2, 'd': 3, 'f': 1}, [])), ({'b': 1, 'e': 2, 'a': 3}, {'c': 2, 'd': 3, 'f': 3, 'e': 3}, {'d': 2, 'a': 2, 'f': 3}, ({'c': 2, 'f': 3}, ['a', 'd', 'e']))):
        t.case(f"merge_files({base}, {ours}, {theirs})", merge_files, (base, ours, theirs), expected)


def _test_ignored(t):
    for rules, path, expected in ((['*.log', '!keep.log'], 'app/x.log', True), (['*.log', '!keep.log'], 'app/keep.log', False), (['*.log', '!keep.log'], 'x.log', True), (['*.log', '!keep.log'], 'x.logs', False), (['!keep.log', '*.log'], 'keep.log', True), (['build/'], 'build/x.py', True), (['build/'], 'app/build/y.py', True), (['build/'], 'build', False), (['/build'], 'build/x.py', True), (['/build'], 'app/build/y.py', False), (['logs/', '!logs/keep.txt'], 'logs/keep.txt', True), (['logs/', '!logs/keep.txt'], 'app/logs/a/b.txt', True), (['# *.py', '', 'app/*.py'], 'app/a.py', True), (['# *.py', '', 'app/*.py'], 'app/sub/a.py', False), (['# *.py', '', 'app/*.py'], 'x/app/a.py', False), (['# *.py', '', 'app/*.py'], 'a.py', False), (['app/data'], 'app/data/x/y.csv', True), (['app/data'], 'b/app/data/x.csv', False), (['*', '!*.py'], 'a.py', False), (['*', '!*.py'], 'app/a.py', True), (['*', '!*.py'], 'a.txt', True), (['/*.txt'], 'a.txt', True), (['/*.txt'], 'app/a.txt', False), (['.vscode/', 'grade_?.py'], '.vscode/settings.json', True), (['.vscode/', 'grade_?.py'], 'p/grade_1.py', True), (['.vscode/', 'grade_?.py'], 'p/grade_10.py', False), (['App'], 'app/x.py', False), (['App'], 'App/x.py', True), (['a/b/'], 'a/b', False), (['a/b/'], 'x/a/b/c', False), (['a/b/'], 'a/b2/c', False), ([], 'a.py', False), (['#x.py'], '#x.py', False)):
        t.case(f"is_ignored({rules}, {path!r})", is_ignored, (rules, path), expected)


def _test_tree(t):
    for files, expected in (({}, '4b825dc642cb6eb9a060e54bf8d69288fbee4904'), ({'a.py': b'1'}, '7bdda3b4c7fab4dc1bdce3e42df3da6befaa52fb'), ({'b.py': b'2', 'a.py': b'1', 'B.py': b''}, 'a6b2a253c9d1718e381e6d9745901b398077854d'), ({'a.py': b'1', 'app/b.py': b'2'}, 'b30a2d4e1d6b35e524b97e7924708bcbe10b6b2c'), ({'app/x.py': b'1', 'app.py': b'2', 'app-1.py': b'3', 'app0': b'4'}, '5cbb92f48f16738f721e303e3662adf7d1770e55'), ({'x/y/z/deep.txt': b'd', 'x/y/a.txt': b'a', 'x/z.txt': b'z'}, '0e7cebb61db6389b184608422e5f9078c5def15b'), ({'kopi é.txt': b'\xe2\x98\x95', 'kopi/z': b'\x00'}, '4b87f107abaea78c955472db17e904f2ee837bb5')):
        t.case(f"tree_id({files})", tree_id, (files,), expected)


def _test_lines(t):
    for base, ours, theirs, expected in ((['a', 'b', 'c'], ['a', 'B', 'c'], ['a', 'b', 'c', 'd'], ['a', 'B', 'c', 'd']), (['a', 'b', 'c'], ['a', 'b', 'c'], ['a', 'b', 'c'], ['a', 'b', 'c']), ([], ['x', 'y'], [], ['x', 'y']), ([], ['x'], ['y'], ['<<<<<<< ours', 'x', '=======', 'y', '>>>>>>> theirs']), (['a', 'b', 'c', 'd', 'e', 'f', 'g'], ['a', 'X', 'c', 'd', 'e', 'f', 'g'], ['a', 'b', 'c', 'd', 'e', 'Y', 'g'], ['a', 'X', 'c', 'd', 'e', 'Y', 'g']), (['a', 'b', 'c', 'd', 'e'], ['a', 'b', 'X', 'd', 'e'], ['a', 'b', 'Y', 'd', 'e'], ['a', 'b', '<<<<<<< ours', 'X', '=======', 'Y', '>>>>>>> theirs', 'd', 'e']), (['a', 'b', 'c', 'd', 'e'], ['a', 'b', 'd', 'e'], ['a', 'b', 'Y', 'd', 'e'], ['a', 'b', '<<<<<<< ours', '=======', 'Y', '>>>>>>> theirs', 'd', 'e']), (['a', 'b', 'c', 'd', 'e'], ['a', 'b', 'd', 'e'], ['a', 'b', 'd', 'e'], ['a', 'b', 'd', 'e']), (['a', 'b', 'c', 'd', 'e'], ['a', 'b', 'X', 'd', 'e'], ['a', 'b', 'X', 'd', 'e'], ['a', 'b', 'X', 'd', 'e']), (['a', 'b', 'c', 'd'], ['a', 'B', 'c', 'd'], ['a', 'b', 'C', 'd'], ['a', '<<<<<<< ours', 'B', 'c', '=======', 'b', 'C', '>>>>>>> theirs', 'd']), (['a', 'b', 'c', 'd', 'e'], ['Z', 'a', 'b', 'c', 'd', 'e'], ['a', 'b', 'c', 'd', 'e', 'W'], ['Z', 'a', 'b', 'c', 'd', 'e', 'W']), (['a', 'b', 'c', 'd', 'e', 'f'], ['a', 'b', 'c', 'X', 'Y', 'e', 'f'], ['a', 'b', 'd', 'e', 'f'], ['a', 'b', '<<<<<<< ours', 'c', 'X', 'Y', '=======', 'd', '>>>>>>> theirs', 'e', 'f']), (['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'], ['b', 'c', 'd', 'e', 'f', 'g', 'h'], ['a', 'b', 'c', 'd', 'Q', 'Q', 'h'], ['b', 'c', 'd', 'Q', 'Q', 'h']), (['a', 'b', 'c'], [], ['a', 'b', 'c'], []), (['a', 'b', 'c'], [], ['a', 'b', 'c', 'd'], ['<<<<<<< ours', '=======', 'a', 'b', 'c', 'd', '>>>>>>> theirs']), (['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'], ['a', 'B', 'c', 'd', 'e', 'f', 'G', 'h', 'i', 'j'], ['a', 'b', 'c', 'D', 'e', 'f', 'g', 'h', 'i', 'J'], ['a', 'B', 'c', 'D', 'e', 'f', 'G', 'h', 'i', 'J']), (['import os', '', 'x = 1', 'print(x)'], ['import sys', '', 'x = 1', 'print(x)'], ['import os', '', 'x = 2', 'print(x)', 'print(os.name)'], ['import sys', '', 'x = 2', 'print(x)', 'print(os.name)'])):
        t.case(f"merge_lines({base}, {ours}, {theirs})", merge_lines, (base, ours, theirs), expected)


if __name__ == "__main__":
    if "--look" in sys.argv:
        show_look()
        raise SystemExit
    _check_all("Topic 88", [
        (blob_id, _test_blob, (), ("subprocess", "run")),
        (history, _test_history, (), ("subprocess", "run")),
        (push, _test_push, (), ()),
        (status, _test_status, (), ()),
        (ahead_behind, _test_ahead, (), ()),
        (merge_bases, _test_bases, (), ()),
        (merge_files, _test_files, (), ()),
        (is_ignored, _test_ignored, (), ("subprocess", "run")),
        (tree_id, _test_tree, (), ("subprocess", "run")),
        (merge_lines, _test_lines, (), ("subprocess", "run")),
    ])
