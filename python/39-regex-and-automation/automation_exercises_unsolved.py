"""
Topic 39 - Regex & Automation Exercises (UNSOLVED)
Topik 39 - Latihan Regex & Otomasi (BELUM DIKERJAKAN)
=====================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python automation_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. After Exercise 10 this file is a real tool (see README.md):
       python automation_exercises_solved.py --tidy "C:\\some\\folder"
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python automation_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah Soal 10, file ini menjadi alat sungguhan (lihat README.md):
       python automation_exercises_solved.py --tidy "C:\\sebuah\\folder"

Rules / Aturan:
    - Only use Topic 01-12 and 39 material. / Hanya pakai materi Topik 01-12 dan 39.
    - Write every pattern as r"...". / Tulis setiap pola sebagai r"...".
    - The checker only touches files in its own temporary folder.
      Checker hanya menyentuh file di folder sementaranya sendiri.
    - Don't rename anything and don't edit the checker.
      Jangan ganti nama apa pun dan jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as automation_exercises_solved.py.
Simpan jawabanmu sebagai automation_exercises_solved.py.
"""

import argparse
import re
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def is_student_number(text):
    """
    Exercise 1 / Soal 1: Check what someone typed.
    EN: Return True if the whole text is exactly 9 digits, otherwise False.
    ID: Kembalikan True kalau seluruh teksnya tepat 9 angka, selain itu False.
    Examples / Contoh:
        is_student_number("434241001")     -> True
        is_student_number("434241001 ")    -> False
        is_student_number("43424100A")     -> False
    """
    pass


def find_dates(text):
    """
    Exercise 2 / Soal 2: All dates in a message.
    EN: Return a list with every date that looks like 2026-12-25. A longer number like 2026-12-255
        is not a date.
    ID: Kembalikan list berisi setiap tanggal yang bentuknya seperti 2026-12-25. Angka yang lebih
        panjang seperti 2026-12-255 bukan tanggal.
    Example / Contoh:
        find_dates("Quiz 2026-12-28, report 2027-01-04.")   -> ["2026-12-28", "2027-01-04"]
    """
    pass


def clean_phone(text):
    """
    Exercise 3 / Soal 3: One way to write a phone number.
    EN: Remove everything that is not a digit. If the number then STARTS with 62, write 0 instead.
    ID: Hapus semua yang bukan angka. Kalau nomornya kemudian DIAWALI 62, ganti dengan 0.
    Examples / Contoh:
        clean_phone("+62 812-3456-7890")   -> "081234567890"
        clean_phone("(0812) 3462 7890")    -> "081234627890"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def parse_log_line(line):
    """
    Exercise 4 / Soal 4: Cut a line into parts.
    EN: A server writes lines like in the example. Return a dict with the four parts, or None if the
        line looks different. The level is always written in capital letters.
    ID: Sebuah server menulis baris seperti di contoh. Kembalikan dict berisi keempat bagiannya, atau
        None kalau bentuk barisnya berbeda. Level selalu ditulis dengan huruf besar.
    Example / Contoh:
        parse_log_line("2026-12-25 08:15:02 ERROR login: wrong password")
        -> {"date": "2026-12-25", "time": "08:15:02", "level": "ERROR",
            "message": "login: wrong password"}
        parse_log_line("---- restart ----")   -> None
    """
    pass


def count_levels(log):
    """
    Exercise 5 / Soal 5: What happened last night?
    EN: log is a text with many lines. Count how often each level appears. Skip lines that
        parse_log_line can't read. (Use your parse_log_line.)
    ID: log adalah teks dengan banyak baris. Hitung berapa kali setiap level muncul. Lewati baris yang
        tidak bisa dibaca parse_log_line. (Pakai parse_log_line buatanmu.)
    Example / Contoh:
        three lines: INFO, ERROR, INFO   -> {"INFO": 2, "ERROR": 1}
    """
    pass


def hide_emails(text):
    """
    Exercise 6 / Soal 6: Protect e-mail addresses.
    EN: In every e-mail address, keep the first letter and everything from the @ on. Replace the rest of
        the name with ***. A name consists of letters, digits, _ . + and -.
    ID: Di setiap alamat e-mail, simpan huruf pertama dan semua mulai dari @. Ganti sisa namanya dengan
        ***. Nama terdiri dari huruf, angka, _ . + dan -.
    Example / Contoh:
        hide_emails("Ask ani.wijaya@mail.com or b@campus.ac.id.")
        -> "Ask a***@mail.com or b***@campus.ac.id."
    """
    pass


def new_name(filename):
    """
    Exercise 7 / Soal 7: Readable names for photos.
    EN: WhatsApp on a computer saves photos under long names, with (1), (2) ... if there are several in
        the same second. Return a short name as in the examples, or None for every other file.
    ID: WhatsApp di komputer menyimpan foto dengan nama panjang, dengan (1), (2) ... kalau ada beberapa
        di detik yang sama. Kembalikan nama pendek seperti di contoh, atau None untuk file lain.
    Examples / Contoh:
        new_name("WhatsApp Image 2026-12-25 at 08.15.02.jpeg")       -> "2026-12-25_08-15-02.jpeg"
        new_name("WhatsApp Image 2026-12-25 at 08.15.02 (1).jpeg")   -> "2026-12-25_08-15-02.jpeg"
        new_name("holiday.jpeg")                                     -> None
    """
    pass


def files_by_type(folder):
    """
    Exercise 8 / Soal 8: What is in this folder?
    EN: Look at all files in the folder AND in its subfolders. Return a dict: ending in small letters ->
        how many files. Folders don't count. Files without an ending count as "".
    ID: Lihat semua file di folder DAN subfolder-nya. Kembalikan dict: akhiran dalam huruf kecil ->
        berapa file. Folder tidak dihitung. File tanpa akhiran dihitung sebagai "".
    Example / Contoh:
        a.pdf, b.PDF, old/c.txt, README   -> {".pdf": 2, ".txt": 1, "": 1}      (any order / urutan bebas)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def rename_plan(folder):
    """
    Exercise 9 / Soal 9 (Challenge): Plan without accidents.
    EN: For every WhatsApp photo in the folder (sorted by name), make a tuple (old name, new name) with
        your new_name. If the new name already exists in the folder or in your plan, add _2, _3 ...
        before the ending. Don't rename anything, only return the list.
    ID: Untuk setiap foto WhatsApp di folder (diurutkan menurut nama), buat tuple (nama lama, nama baru)
        dengan new_name buatanmu. Kalau nama barunya sudah ada di folder atau di rencanamu, tambahkan
        _2, _3 ... sebelum akhirannya. Jangan mengganti nama apa pun, cukup kembalikan list-nya.
    Example / Contoh:
        [("WhatsApp Image 2026-12-25 at 08.15.02 (1).jpeg", "2026-12-25_08-15-02.jpeg"),
         ("WhatsApp Image 2026-12-25 at 08.15.02.jpeg", "2026-12-25_08-15-02_2.jpeg")]
    """
    pass


def tidy(folder, really=False):
    """
    Exercise 10 / Soal 10 (Challenge): Tidy your Downloads folder.
    EN: Every file directly in the folder belongs in a subfolder named after its ending: a.PDF -> pdf/a.PDF,
        and "other" for files without an ending. Skip folders, files whose name starts with a dot, and
        files that already exist in the subfolder. Return a list of tuples (name, new place), sorted by
        name. Only if really is True: make the subfolders and move the files.
    ID: Setiap file yang langsung ada di folder dipindah ke subfolder dengan nama akhirannya: a.PDF ->
        pdf/a.PDF, dan "other" untuk file tanpa akhiran. Lewati folder, file yang namanya diawali titik,
        dan file yang sudah ada di subfolder itu. Kembalikan list berisi tuple (nama, tempat baru),
        diurutkan menurut nama. Hanya kalau really bernilai True: buat subfolder-nya dan pindahkan file.
    Example / Contoh:
        tidy(folder)   -> [("a.PDF", "pdf/a.PDF"), ("todo", "other/todo")]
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
import tempfile


def _folder_of(files, base):
    """Creates the files in a fresh folder. The content of each file is its own path."""
    folder = Path(tempfile.mkdtemp(dir=base))
    for name in files:
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not name.endswith("/"):
            path.write_text(name, encoding="utf-8")
        else:
            path.mkdir()
    return folder


def _contents(folder):
    return {path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8") for path in sorted(folder.rglob("*")) if path.is_file()}


def _by_key(counts):
    return dict(sorted(counts.items())) if isinstance(counts, dict) else counts


def _test_by_type(t):
    with tempfile.TemporaryDirectory() as base:
        for files in (["a.pdf", "b.PDF", "old/c.txt", "README"], [], ["x.tar.gz", "deep/er/est/y.gz", "empty.d/"], ["one.jpg"]):
            folder = _folder_of(files, base)
            label = f"files_by_type(folder with {files})"
            result = t.call(label, files_by_type, folder)
            expected = {}
            for name in files:
                if not name.endswith("/"):
                    expected[Path(name).suffix.lower()] = expected.get(Path(name).suffix.lower(), 0) + 1
            problem = _difference(_by_key(expected), _by_key(result))
            t.ok(label, problem is None, problem)


def _photo(rest):
    return f"WhatsApp Image {rest}"


def _test_plan(t):
    cases = [
        (["holiday.jpeg", _photo("2026-12-25 at 08.15.02.jpeg")], [(1, "2026-12-25_08-15-02.jpeg")]),
        ([_photo("2026-12-25 at 08.15.02 (1).jpeg"), _photo("2026-12-25 at 08.15.02 (2).jpeg"), _photo("2026-12-25 at 08.15.02.jpeg")],
         [(0, "2026-12-25_08-15-02.jpeg"), (1, "2026-12-25_08-15-02_2.jpeg"), (2, "2026-12-25_08-15-02_3.jpeg")]),
        (["2026-12-25_08-15-02.jpeg", "2026-12-25_08-15-02_2.jpeg", _photo("2026-12-25 at 08.15.02.jpeg"), _photo("2026-12-26 at 09.00.00.png")],
         [(2, "2026-12-25_08-15-02_3.jpeg"), (3, "2026-12-26_09-00-00.png")]),
        ([], []), (["notes.txt"], []),
    ]
    with tempfile.TemporaryDirectory() as base:
        for files, expected in cases:
            folder = _folder_of(files, base)
            before = _contents(folder)
            label = f"rename_plan(folder with {files})"
            t.case(label, rename_plan, (folder,), [(files[position], name) for position, name in expected])
            t.ok(label, _contents(folder) == before, "your function changed the folder. Only return the plan.")


def _test_tidy(t):
    files = [".hidden", "a.PDF", "b.pdf", "c.jpg", "notes.old.txt", "pdf/b.pdf", "todo", "trip/d.jpg", ".config.json"]
    plan = [("a.PDF", "pdf/a.PDF"), ("c.jpg", "jpg/c.jpg"), ("notes.old.txt", "txt/notes.old.txt"), ("todo", "other/todo")]
    moved = {**{name: name for name in files}, **{new: old for old, new in plan}}
    for old, _ in plan:
        del moved[old]
    with tempfile.TemporaryDirectory() as base:
        folder = _folder_of(files, base)
        before = _contents(folder)
        folders = sorted(path.name for path in folder.iterdir())
        t.case(f"tidy(folder with {files})", tidy, (folder,), plan)
        t.ok("tidy(folder), without really", _contents(folder) == before and sorted(path.name for path in folder.iterdir()) == folders,
             "without really=True nothing may be moved or created")
        t.case("tidy(folder, True)", tidy, (folder, True), plan)
        t.ok("the folder after tidy(folder, True)", _contents(folder) == dict(sorted(moved.items())),
             f"expected {sorted(moved)}, got {sorted(_contents(folder))}")
        t.case("tidy(folder, True), a second time", tidy, (folder, True), [])
        t.case("tidy(empty folder)", tidy, (_folder_of([], base),), [])


def _tool(folder, really):
    """python automation_exercises_solved.py --tidy FOLDER [--really]"""
    tester = _Tester()
    try:
        _test_tidy(tester)
    except Exception as error:
        tester.fail("tidy", f"crashed: {error}")
    if tester.problem is not None or _is_todo(tidy):
        print("Exercise 10 is not correct yet, so no real folder is touched.")
        print("Soal 10 belum benar, jadi tidak ada folder sungguhan yang disentuh.")
        return
    if not folder.is_dir():
        print(f"Not a folder / Bukan folder: {folder}")
        return
    plan = tidy(folder, really)
    for old, new in plan:
        print(f"  {old}  ->  {new}")
    print(f"{len(plan)} files " + ("moved / file dipindahkan" if really else "in the plan, nothing moved yet. Add --really to move them.\n"
          "file di rencana, belum ada yang dipindahkan. Tambahkan --really untuk memindahkannya."))


if __name__ == "__main__":
    _parser = argparse.ArgumentParser(description="Topic 39: checks your answers, or tidies a folder with your own code.")
    _parser.add_argument("--tidy", type=Path, metavar="FOLDER", help="show where every file would go")
    _parser.add_argument("--really", action="store_true", help="together with --tidy: move the files")
    _args, _ = _parser.parse_known_args()
    if _args.tidy is not None:
        _tool(_args.tidy, _args.really)
        sys.exit()
    _parts = lambda date, time, level, message: {"date": date, "time": time, "level": level, "message": message}
    _log = ("2026-12-25 08:15:02 INFO server started\n2026-12-25 08:15:09 ERROR login: wrong password\n---- restart ----\n\n"
            "2026-12-25 08:16:00 INFO bye\n2026-12-25 08:17:00 WARNING disk 91% full\n2026-12-25 INFO no time\n")
    _check_all("Topic 39 - Regex & Automation Exercises", [
        (is_student_number, _cases(is_student_number, "is_student_number", [
            (("434241001",), True), (("434241001 ",), False), (("43424100A",), False), (("43424100",), False), (("4342410012",), False),
            (("",), False), (("434241001\n",), False), (("NIM 434241001",), False)]), ("re",), ()),
        (find_dates, _cases(find_dates, "find_dates", [
            (("Quiz 2026-12-28, report 2027-01-04.",), ["2026-12-28", "2027-01-04"]), (("no date",), []), (("2026-12-255 or 12026-12-25",), []),
            (("2026-1-5 and 26-12-25",), []), (("(2026-12-25)",), ["2026-12-25"])]), ("re",), ()),
        (clean_phone, _cases(clean_phone, "clean_phone", [
            (("+62 812-3456-7890",), "081234567890"), (("(0812) 3462 7890",), "081234627890"), (("6281234567890",), "081234567890"),
            (("0362 41 6262",), "0362416262"), (("0812.3456.7890 (home)",), "081234567890"), (("",), "")]), ("re",), ()),
        (parse_log_line, _cases(parse_log_line, "parse_log_line", [
            (("2026-12-25 08:15:02 ERROR login: wrong password",), _parts("2026-12-25", "08:15:02", "ERROR", "login: wrong password")),
            (("2026-12-25 08:15:02 INFO OK",), _parts("2026-12-25", "08:15:02", "INFO", "OK")), (("---- restart ----",), None), (("",), None),
            (("2026-12-25 08:15:02 error small letters",), None), (("2026-12-25 INFO no time",), None), (("2026-12-25 08:15:02 INFO",), None),
            (("> 2026-12-25 08:15:02 INFO copied",), None)]), ("re",), ()),
        (count_levels, _cases(count_levels, "count_levels", [
            ((_log,), {"INFO": 2, "ERROR": 1, "WARNING": 1}), (("",), {}), (("nothing\nuseful",), {}),
            (("2026-12-25 08:15:02 DEBUG INFO is only a word here",), {"DEBUG": 1})]), ("parse_log_line",), ()),
        (hide_emails, _cases(hide_emails, "hide_emails", [
            (("Ask ani.wijaya@mail.com or b@campus.ac.id.",), "Ask a***@mail.com or b***@campus.ac.id."), (("no address",), "no address"),
            (("<x_1+news@mail.com>",), "<x***@mail.com>"), (("budi-s@mail.com,citra99@mail.com",), "b***@mail.com,c***@mail.com"), (("",), "")]), ("re",), ()),
        (new_name, _cases(new_name, "new_name", [
            ((_photo("2026-12-25 at 08.15.02.jpeg"),), "2026-12-25_08-15-02.jpeg"), ((_photo("2026-12-25 at 08.15.02 (1).jpeg"),), "2026-12-25_08-15-02.jpeg"),
            ((_photo("2027-01-04 at 23.59.00 (12).png"),), "2027-01-04_23-59-00.png"), (("holiday.jpeg",), None), (("2026-12-25_08-15-02.jpeg",), None),
            ((_photo("2026-12-25 at 08x15x02.jpeg"),), None), (("My " + _photo("2026-12-25 at 08.15.02.jpeg"),), None),
            ((_photo("2026-12-25 at 08.15.02.jpeg.part"),), None)]), ("re",), ()),
        (files_by_type, _test_by_type, (), ()),
        (rename_plan, _test_plan, ("new_name",), (".rename",)),
        (tidy, _test_tidy, (), ()),
    ])
