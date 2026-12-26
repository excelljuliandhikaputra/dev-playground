"""
Topic 40 - Project: Task App (UNSOLVED)
Topik 40 - Proyek: Aplikasi Tugas (BELUM DIKERJAKAN)
====================================================
EN: A real web app for your homework: a database remembers the tasks, your API answers the page.
        python task_app_unsolved.py --check     checks your functions
        python task_app_unsolved.py             starts the app: http://localhost:8000
ID: Aplikasi web sungguhan untuk tugas kuliahmu: database mengingat tugasnya, API-mu menjawab halamannya.
        python task_app_unsolved.py --check     memeriksa fungsi-fungsimu
        python task_app_unsolved.py             menjalankan aplikasinya: http://localhost:8000

Rules / Aturan:
    - Replace every `pass` with your own code. / Ganti setiap `pass` dengan kodemu sendiri.
    - Values go into SQL only through ? . Never with an f-string.
      Nilai masuk ke SQL hanya lewat ? . Jangan pernah dengan f-string.
    - Every change must be saved: `with conn:`. / Setiap perubahan harus disimpan: `with conn:`.
    - Don't rename anything and don't edit the checker.
      Jangan ganti nama apa pun dan jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as task_app_solved.py. / Simpan jawabanmu sebagai task_app_solved.py.
"""

import json
import sqlite3
import sys
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).parent
DATABASE = HERE / "tasks.db"            # your real tasks, not on GitHub / tugas aslimu, tidak ke GitHub
LONGEST = 80                            # characters of a course or title / karakter nama matkul atau judul


# ---------------------------------------------------------------------------
# GIVEN CODE / KODE YANG SUDAH ADA
# ---------------------------------------------------------------------------
def open_database(file):
    """EN: A connection that also checks REFERENCES. / ID: Koneksi yang juga memeriksa REFERENCES."""
    conn = sqlite3.connect(file)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def split_url(url):
    """EN: Topic 29: "/api/tasks?done=0" -> ("/api/tasks", {"done": "0"}). / ID: Dari Topik 29."""
    parts = urlsplit(url)
    return parts.path, {name: values[0] for name, values in parse_qs(parts.query).items()}


def read_json(body):
    """EN: Topic 29: a dict, or ValueError with a message. / ID: Topik 29: dict, atau ValueError dengan pesan."""
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        raise ValueError("Body must be JSON.")
    if not isinstance(data, dict):
        raise ValueError("Body must be a JSON object.")
    return data


# ---------------------------------------------------------------------------
# PART 1 - THE DATABASE / DATABASE-NYA
# ---------------------------------------------------------------------------

def create_tables(conn):
    """
    1. EN: Create two tables, but only if they don't exist yet (the app starts many times):
               courses   id INTEGER PRIMARY KEY | name: text, never empty (NULL), no name twice
               tasks     id INTEGER PRIMARY KEY | course_id: an existing course, never NULL
                         title: text, never NULL | due: text like 2026-12-31, never NULL
                         done: 0 or 1, nothing else, never NULL, and 0 if nothing is given
    ID: Buat dua tabel, tapi hanya kalau belum ada (aplikasinya dijalankan berkali-kali). Lihat daftar di
        atas: name tidak boleh NULL dan tidak boleh ganda; course_id harus menunjuk ke matkul yang ada;
        title dan due tidak boleh NULL; done hanya boleh 0 atau 1, dan 0 kalau tidak diisi.
    """
    pass


def course_id(conn, name):
    """
    2. EN: Return the id of the course with this name. If there is no such course yet, create it first.
    ID: Kembalikan id matkul dengan nama ini. Kalau matkulnya belum ada, buat dulu.
    """
    pass


def add_task(conn, task):
    """
    3. EN: task is a dict with the keys course, title, due and done. Save it and return the id of the new
           row. Use course_id.
    ID: task adalah dict dengan key course, title, due, dan done. Simpan lalu kembalikan id baris barunya.
        Pakai course_id.
    """
    pass


def find_tasks(conn, done=None, course=None):
    """
    4. EN: Return the tasks as a list of dicts, sorted by due date, then by id:
               {"id": 1, "course": "Calculus", "title": "Homework 3", "due": "2026-12-31", "done": False}
           done is a real True or False. If the parameter done is not None, only tasks with that value.
           If the parameter course is not None, only tasks of that course. Both can be given.
    ID: Kembalikan tugas-tugasnya sebagai list dict, diurutkan menurut tanggal, lalu id. Di dict, done berupa
        True atau False sungguhan. Kalau parameter done bukan None, hanya tugas dengan nilai itu. Kalau
        parameter course bukan None, hanya tugas matkul itu. Keduanya bisa diisi sekaligus.
    """
    pass


def get_task(conn, task_id):
    """
    5. EN: Return the task with this id as a dict (like in find_tasks), or None if it doesn't exist.
    ID: Kembalikan tugas dengan id ini sebagai dict (seperti di find_tasks), atau None kalau tidak ada.
    """
    pass


def change_task(conn, task_id, changes):
    """
    6. EN: changes is a dict with one or more of the keys course, title, due, done. Change only these.
           Return True if the task exists, otherwise False. Ignore all other keys: they must never
           become part of your SQL.
    ID: changes adalah dict berisi satu atau lebih key course, title, due, done. Ubah hanya yang itu.
        Kembalikan True kalau tugasnya ada, selain itu False. Abaikan semua key lain: key itu tidak
        boleh menjadi bagian dari SQL-mu.
    """
    pass


def delete_task(conn, task_id):
    """
    7. EN: Delete this one task. Return True if it existed, otherwise False.
    ID: Hapus satu tugas ini. Kembalikan True kalau tugasnya ada, selain itu False.
    """
    pass


def course_summary(conn, today):
    """
    8. EN: One dict per course, sorted by name, also for courses without tasks. today is text like
           "2026-12-25". late: not done, and due BEFORE today. next_due: the earliest date that is not done,
           or None.
    ID: Satu dict per matkul, diurutkan menurut nama, juga untuk matkul tanpa tugas. today berupa teks
        seperti "2026-12-25". late: belum selesai dan tanggalnya SEBELUM today. next_due: tanggal terdekat
        yang belum selesai, atau None.
    Example / Contoh:
        [{"course": "Calculus", "open": 2, "done": 5, "late": 1, "next_due": "2026-12-20"}, ...]
    """
    pass


# ---------------------------------------------------------------------------
# PART 2 - DATA FROM STRANGERS / DATA DARI ORANG ASING
# ---------------------------------------------------------------------------

def check_task(data, everything=True):
    """
    9. EN: Return a tuple (clean, errors). Look at course, title, due and done, in this order:
               course, title   not a text, or only spaces       "<name> must be a text."
                               longer than LONGEST              "<name> is too long."
                               otherwise: the text without spaces at both ends
               due             not a real date like 2026-12-31  "due must be a date like 2026-12-31."
               done            not True or False                "done must be true or false."
           everything=True (a new task): if course, title or due is missing: "<name> is missing."
               If done is missing, it is False.
           everything=False (a change): missing names are fine. But if clean and errors are both empty at
               the end: "Nothing to change."
           Ignore other names in data. clean only contains the names without errors.
    ID: Kembalikan tuple (clean, errors). Periksa course, title, due, done, sesuai urutan ini (lihat tabel).
        everything=True (tugas baru): kalau course, title, atau due tidak ada: "<name> is missing.". Kalau
        done tidak ada, nilainya False. everything=False (perubahan): nama yang tidak ada itu boleh. Tapi
        kalau di akhir clean dan errors sama-sama kosong: "Nothing to change.". Abaikan nama lain di data.
        clean hanya berisi nama yang tidak punya error.
    """
    pass


def is_date(value):
    """
    10. EN: True if value is a text with a real date, written like 2026-12-31. Otherwise False, whatever
            value is. (check_task can use it.)
    ID: True kalau value adalah teks berisi tanggal yang benar-benar ada, ditulis seperti 2026-12-31. Selain
        itu False, apa pun isi value. (check_task bisa memakainya.)
    Examples / Contoh:
        is_date("2026-12-31")   -> True         is_date("2026-02-30")   -> False
        is_date("20261231")     -> False        is_date(None)           -> False
    """
    pass


# ---------------------------------------------------------------------------
# PART 3 - THE API / API-NYA
# ---------------------------------------------------------------------------

def split_path(path):
    """
    11. EN: Cut the number off the end of a path. Return a tuple (path without number, number as an int).
            If the last part is not a number, return (path, None).
    ID: Potong angka di akhir path. Kembalikan tuple (path tanpa angka, angkanya sebagai int). Kalau bagian
        terakhirnya bukan angka, kembalikan (path, None).
    Examples / Contoh:
        split_path("/api/tasks/3")     -> ("/api/tasks", 3)
        split_path("/api/tasks")       -> ("/api/tasks", None)
        split_path("/api/tasks/new")   -> ("/api/tasks/new", None)
    """
    pass


def app(conn, method, url, body, today):
    """
    12. EN: The whole API. Return a tuple (status, data). data is normal Python data: the server turns it
            into JSON.
                GET     /api/tasks        200, find_tasks. ?done=0 or ?done=1, ?course=... are filters
                POST    /api/tasks        201, the new task (like get_task)
                PATCH   /api/tasks/3      200, the changed task
                DELETE  /api/tasks/3      204, None
                GET     /api/courses      200, course_summary
            Mistakes are always {"errors": [...]}:
                400   the message of read_json, the errors of check_task, or for another value of ?done=
                      ["done must be 0 or 1."]
                404   ["Not found."]             a path that doesn't exist, or a task that doesn't exist
                405   ["Method not allowed."]    the path exists, but not with this method
    ID: Seluruh API-nya. Kembalikan tuple (status, data). data adalah data Python biasa: server mengubahnya
        menjadi JSON. Lihat tabel di atas. Kesalahan selalu {"errors": [...]}: 400 untuk pesan read_json,
        errors dari check_task, atau nilai ?done= yang lain; 404 untuk path atau tugas yang tidak ada; 405
        kalau path-nya ada, tapi tidak dengan method ini.
    """
    pass


# ---------------------------------------------------------------------------
# GIVEN: the server / SUDAH JADI: server-nya
# ---------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    """EN: Gives index.html to the browser, and everything below /api/ to app().
    ID: Memberi index.html ke browser, dan semua di bawah /api/ ke app()."""

    def send(self, status, kind, text):
        data = text.encode("utf-8")
        self.send_response(status)
        if status != 204:                               # 204 = "no content": nothing may follow
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        if status != 204:
            self.wfile.write(data)

    def answer(self):
        size = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(size).decode("utf-8", errors="replace")
        if self.command == "GET" and self.path == "/":
            self.send(200, "text/html", (HERE / "index.html").read_text(encoding="utf-8"))
            return
        # EN: Other websites in your browser can send a plain POST to localhost, but no JSON. So we insist on JSON.
        # ID: Website lain di browser-mu bisa mengirim POST biasa ke localhost, tapi bukan JSON. Jadi kita
        #     wajibkan JSON.
        if self.command == "POST" and self.headers.get("Content-Type") != "application/json":
            self.send(415, "application/json", '{"errors": ["Send JSON."]}')
            return
        try:
            status, data = app(self.server.conn, self.command, self.path, body, date.today().isoformat())
        except Exception as error:
            print(f"app() crashed: {type(error).__name__}: {error}")
            status, data = 500, {"errors": ["The server made a mistake. Look at the terminal."]}
        self.send(status, "application/json", json.dumps(data))

    do_GET = do_POST = do_PATCH = do_DELETE = answer


def serve(port=8000):
    """EN: Runs the app until Ctrl + C. / ID: Menjalankan aplikasinya sampai Ctrl + C."""
    server = HTTPServer(("127.0.0.1", port), Handler)   # 127.0.0.1: only your own PC / hanya PC-mu sendiri
    server.conn = open_database(DATABASE)
    create_tables(server.conn)
    print(f"Open http://localhost:{port} in your browser. Ctrl + C stops the app.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        server.conn.close()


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


def _base(tasks=(), courses=()):
    """A small database in memory, without the rules of Exercise 1."""
    conn = open_database(":memory:")
    conn.execute("CREATE TABLE courses (id INTEGER PRIMARY KEY, name TEXT UNIQUE)")
    conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, course_id INTEGER, title TEXT, due TEXT, done INTEGER)")
    names = list(dict.fromkeys([*courses, *(task[0] for task in tasks)]))
    conn.executemany("INSERT INTO courses (name) VALUES (?)", [(name,) for name in names])
    for course, title, due, done in tasks:
        conn.execute("INSERT INTO tasks (course_id, title, due, done) VALUES (?, ?, ?, ?)", (names.index(course) + 1, title, due, done))
    conn.commit()
    return conn


def _rows(conn):
    return conn.execute("SELECT tasks.id, courses.name, title, due, done FROM tasks JOIN courses ON courses.id = course_id ORDER BY tasks.id").fetchall()


_TASKS = [("Calculus", "Homework 3", "2026-12-20", 0), ("English", "Essay", "2027-01-05", 0), ("Calculus", "Homework 2", "2026-12-10", 1),
          ("Calculus", "Quiz", "2026-12-28", 0), ("Algorithms", "Report", "2026-12-20", 1)]
_D = lambda i, course, title, due, done: {"id": i, "course": course, "title": title, "due": due, "done": bool(done)}
_ALL = [_D(i, *task) for i, task in enumerate(_TASKS, start=1)]
_SORTED = [_ALL[2], _ALL[0], _ALL[4], _ALL[3], _ALL[1]]


def _saved(t, label, conn):
    t.ok(label, not conn.in_transaction, "the change is not saved: use `with conn:`")


def _test_create(t):
    conn = open_database(":memory:")
    t.current = "create_tables(conn)"
    create_tables(conn)
    t.current = "create_tables(conn), a second time"
    create_tables(conn)
    good = [("a course", "INSERT INTO courses (id, name) VALUES (1, 'Calculus')"),
            ("a task without done", "INSERT INTO tasks (course_id, title, due) VALUES (1, 'Quiz', '2026-12-28')"),
            ("a task with done = 1", "INSERT INTO tasks (course_id, title, due, done) VALUES (1, 'Quiz', '2026-12-28', 1)")]
    bad = [("the same course twice", "INSERT INTO courses (name) VALUES ('Calculus')"), ("a course without a name", "INSERT INTO courses (name) VALUES (NULL)"),
           ("a task for course 99", "INSERT INTO tasks (course_id, title, due) VALUES (99, 'Quiz', '2026-12-28')"),
           ("a task without a course", "INSERT INTO tasks (title, due) VALUES ('Quiz', '2026-12-28')"),
           ("a task without a title", "INSERT INTO tasks (course_id, due) VALUES (1, '2026-12-28')"),
           ("a task without a due date", "INSERT INTO tasks (course_id, title) VALUES (1, 'Quiz')"),
           ("done = 2", "INSERT INTO tasks (course_id, title, due, done) VALUES (1, 'Quiz', '2026-12-28', 2)"),
           ("done = NULL", "INSERT INTO tasks (course_id, title, due, done) VALUES (1, 'Quiz', '2026-12-28', NULL)")]
    for label, sql in good:
        t.current = f"your tables get {label}"
        conn.execute(sql)
    for label, sql in bad:
        try:
            conn.execute(sql)
        except sqlite3.IntegrityError:
            continue
        t.fail(f"your tables get {label}", "they should refuse it")
    done = conn.execute("SELECT done FROM tasks ORDER BY id LIMIT 1").fetchone()[0]
    t.ok("a task without done", done == 0, f"done should be 0, got {done!r}")


def _test_course_id(t):
    conn = _base(courses=["Calculus", "English"])
    for name, expected in (("English", 2), ("Calculus", 1), ("Data Science", 3), ("Data Science", 3), ("Robert'); DROP TABLE tasks;--", 4), ("English", 2)):
        label = f"course_id(conn, {name!r})"
        t.current = label
        got = course_id(conn, name)
        t.ok(label, got == expected and type(got) is int, f"expected {expected}, got {got!r}")
        _saved(t, label, conn)
    count = conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
    t.ok("the table courses afterwards", count == 4, f"expected 4 courses, got {count}")


def _test_add(t):
    conn = _base(_TASKS)
    new = [{"course": "English", "title": "Quiz", "due": "2027-01-10", "done": False}, {"course": "Pancasila", "title": "It's a \"test\"; --", "due": "2027-01-11", "done": True}]
    for number, task in enumerate(new, start=6):
        label = f"add_task(conn, {task})"
        got = _direct(t, label, add_task, conn, task)
        t.ok(label, got == number, f"expected the new id {number}, got {got!r}" + ("" if got is not None else " (did you forget `return`?)"))
        _saved(t, label, conn)
        rows = _rows(conn)
        want = (number, task["course"], task["title"], task["due"], int(task["done"]))
        t.ok(label, rows[-1] == want, f"expected the row {want}, got {rows[-1]}")


def _direct(t, label, func, *args):
    """Like t.call, for arguments that can't be copied (a connection)."""
    t.current = label
    return func(*args)


def _test_find(t):
    conn = _base(_TASKS)
    for args, expected in (((), _SORTED), ((False,), [_ALL[0], _ALL[3], _ALL[1]]), ((0,), [_ALL[0], _ALL[3], _ALL[1]]), ((True,), [_ALL[2], _ALL[4]]),
                           ((None, "Calculus"), [_ALL[2], _ALL[0], _ALL[3]]), ((1, "Calculus"), [_ALL[2]]), ((None, "Nobody"), []), ((None, "' OR 1=1 --"), [])):
        label = f"find_tasks({', '.join(['conn', *map(repr, args)])})"
        problem = _difference(expected, _direct(t, label, find_tasks, conn, *args))
        t.ok(label, problem is None, problem)


def _test_get(t):
    conn = _base(_TASKS)
    for number in (1, 5, 3):
        label = f"get_task(conn, {number})"
        problem = _difference(_ALL[number - 1], _direct(t, label, get_task, conn, number))
        t.ok(label, problem is None, problem)
    for number in (0, 6):
        got = _direct(t, f"get_task(conn, {number})", get_task, conn, number)
        t.ok(f"get_task(conn, {number})", got is None, f"expected None, got {got!r}")


def _test_change(t):
    for number, changes, expected in ((1, {"done": True}, (1, "Calculus", "Homework 3", "2026-12-20", 1)), (3, {"done": False}, (3, "Calculus", "Homework 2", "2026-12-10", 0)),
                                      (2, {"title": "Long essay", "due": "2027-01-06"}, (2, "English", "Long essay", "2027-01-06", 0)),
                                      (4, {"course": "English"}, (4, "English", "Quiz", "2026-12-28", 0)), (4, {"course": "New course", "title": "x"}, (4, "New course", "x", "2026-12-28", 0)),
                                      (5, {"title": "ok", "done = 0, title": "hacked", "id": 77}, (5, "Algorithms", "ok", "2026-12-20", 1)), (9, {"done": True}, None)):
        conn = _base(_TASKS)
        before = {row[0]: row for row in _rows(conn)}
        label = f"change_task(conn, {number}, {changes})"
        got = _direct(t, label, change_task, conn, number, changes)
        t.ok(label, got is (expected is not None), f"expected {expected is not None}, got {got!r}")
        _saved(t, label, conn)
        if expected is not None:
            before[number] = expected
        after = {row[0]: row for row in _rows(conn)}
        wrong = [key for key in before if after.get(key) != before[key]]
        t.ok(label, not wrong and len(after) == len(before), f"row {wrong[0] if wrong else '?'}: expected {before[wrong[0]] if wrong else 5}, got {after.get(wrong[0]) if wrong else len(after)}")


def _test_delete(t):
    conn = _base(_TASKS)
    for number, expected, left in ((2, True, [1, 3, 4, 5]), (2, False, [1, 3, 4, 5]), (99, False, [1, 3, 4, 5]), (5, True, [1, 3, 4])):
        label = f"delete_task(conn, {number})"
        got = _direct(t, label, delete_task, conn, number)
        t.ok(label, got is expected, f"expected {expected}, got {got!r}")
        _saved(t, label, conn)
        ids = [row[0] for row in _rows(conn)]
        t.ok(label, ids == left, f"the tasks {left} should be left, got {ids}")


def _test_summary(t):
    line = lambda course, still_open, done, late, next_due: {"course": course, "open": still_open, "done": done, "late": late, "next_due": next_due}
    conn = _base(_TASKS, ["Pancasila"])
    for today, late in (("2026-12-25", 1), ("2026-12-20", 0), ("2027-01-01", 2)):
        label = f"course_summary(conn, {today!r})"
        expected = [line("Algorithms", 0, 1, 0, None), line("Calculus", 2, 1, late, "2026-12-20"), line("English", 1, 0, 0, "2027-01-05"), line("Pancasila", 0, 0, 0, None)]
        problem = _difference(expected, _direct(t, label, course_summary, conn, today))
        t.ok(label, problem is None, problem)
    problem = _difference([], _direct(t, "course_summary(empty database)", course_summary, _base(), "2026-12-25"))
    t.ok("course_summary(empty database)", problem is None, problem)


def _test_app(t):
    conn = _base(_TASKS[:3])
    calculus = {"course": "Calculus", "open": 1, "done": 1, "late": 1, "next_due": "2026-12-20"}
    english = {"course": "English", "open": 1, "done": 0, "late": 0, "next_due": "2027-01-05"}
    quiz = {"course": " English ", "title": "Quiz", "due": "2027-01-10"}
    lost, wrong = {"errors": ["Not found."]}, {"errors": ["Method not allowed."]}
    steps = [
        ("GET", "/api/tasks", "", 200, [_ALL[2], _ALL[0], _ALL[1]]), ("GET", "/api/tasks?done=0", "", 200, [_ALL[0], _ALL[1]]), ("GET", "/api/tasks?done=1", "", 200, [_ALL[2]]),
        ("GET", "/api/tasks?done=0&course=English", "", 200, [_ALL[1]]), ("GET", "/api/tasks?done=yes", "", 400, {"errors": ["done must be 0 or 1."]}),
        ("GET", "/api/courses", "", 200, [calculus, english]),
        ("POST", "/api/tasks", json.dumps(quiz), 201, _D(4, "English", "Quiz", "2027-01-10", 0)),
        ("POST", "/api/tasks", '{"title": ""}', 400, {"errors": ["course is missing.", "title must be a text.", "due is missing."]}),
        ("POST", "/api/tasks", "hello", 400, {"errors": ["Body must be JSON."]}), ("POST", "/api/tasks", "[1]", 400, {"errors": ["Body must be a JSON object."]}),
        ("PATCH", "/api/tasks/1", '{"done": true}', 200, _D(1, "Calculus", "Homework 3", "2026-12-20", 1)), ("PATCH", "/api/tasks/1", "{}", 400, {"errors": ["Nothing to change."]}),
        ("PATCH", "/api/tasks/1", '{"done": 1}', 400, {"errors": ["done must be true or false."]}), ("PATCH", "/api/tasks/9", '{"done": true}', 404, lost),
        ("DELETE", "/api/tasks/3", "", 204, None), ("DELETE", "/api/tasks/3", "", 404, lost),
        ("GET", "/api/tasks", "", 200, [_D(1, "Calculus", "Homework 3", "2026-12-20", 1), _ALL[1], _D(4, "English", "Quiz", "2027-01-10", 0)]),
        ("GET", "/api/courses", "", 200, [{"course": "Calculus", "open": 0, "done": 1, "late": 0, "next_due": None}, {**english, "open": 2}]),
        ("GET", "/api/nothing", "", 404, lost), ("GET", "/api/courses/1", "", 404, lost), ("GET", "/api/tasks/new", "", 404, lost),
        ("DELETE", "/api/tasks", "", 405, wrong), ("POST", "/api/courses", "{}", 405, wrong), ("POST", "/api/tasks/1", "{}", 405, wrong),
    ]
    for method, url, body, status, data in steps:
        label = f"app(conn, {method!r}, {url!r}, {body!r}, '2026-12-25')"
        got = _direct(t, label, app, conn, method, url, body, "2026-12-25")
        t.ok(label, isinstance(got, tuple) and len(got) == 2, f"expected a tuple (status, data), got {got!r}")
        if t.problem is not None:
            return
        t.ok(label, got[0] == status, f"expected the status {status}, got {got[0]!r}")
        problem = _difference(data, got[1]) if data is not None else None if got[1] is None else f"expected None as data, got {got[1]!r}"
        t.ok(label, problem is None, f"data: {problem}")


def run_checker():
    good = {"course": "Calculus", "title": "Quiz", "due": "2026-12-28", "done": True}
    _check_all("Topic 40 - Project: Task App", [
        (create_tables, _test_create, (), ()), (course_id, _test_course_id, (), ()), (add_task, _test_add, ("course_id",), ()), (find_tasks, _test_find, (), ()),
        (get_task, _test_get, (), ()), (change_task, _test_change, (), ()), (delete_task, _test_delete, (), ()), (course_summary, _test_summary, (), ()),
        (check_task, _cases(check_task, "check_task", [
            ((good,), (good, [])), (({"title": "  Quiz ", "course": "Calculus", "due": "2026-12-28", "extra": 1},), ({**good, "done": False}, [])),
            (({},), ({"done": False}, ["course is missing.", "title is missing.", "due is missing."])), (({}, False), ({}, ["Nothing to change."])),
            (({"other": 1}, False), ({}, ["Nothing to change."])), (({"done": False}, False), ({"done": False}, [])), (({"title": " x "}, False), ({"title": "x"}, [])),
            (({"course": None, "title": 5, "due": "tomorrow", "done": "true"}, False),
             ({}, ["course must be a text.", "title must be a text.", "due must be a date like 2026-12-31.", "done must be true or false."])),
            (({"course": "   ", "title": "a" * 80, "due": "2026-12-28"},), ({"title": "a" * 80, "due": "2026-12-28", "done": False}, ["course must be a text."])),
            (({"title": "a" * 81, "done": 0}, False), ({}, ["title is too long.", "done must be true or false."])), (({"title": "a" * 80 + " "}, False), ({"title": "a" * 80}, []))]), (), ()),
        (is_date, _cases(is_date, "is_date", [
            (("2026-12-31",), True), (("2028-02-29",), True), (("2026-02-29",), False), (("2026-02-30",), False), (("20261231",), False), (("2026-W53-4",), False), (("2026-1-5",), False),
            (("",), False), ((None,), False), ((20261231,), False), (("31-12-2026",), False), (("2026-12-31T10:00",), False)]), (), ()),
        (split_path, _cases(split_path, "split_path", [
            (("/api/tasks/3",), ("/api/tasks", 3)), (("/api/tasks",), ("/api/tasks", None)), (("/api/tasks/new",), ("/api/tasks/new", None)), (("/api/tasks/120",), ("/api/tasks", 120)),
            (("/",), ("/", None)), (("/api/tasks/",), ("/api/tasks/", None)), (("/api/tasks/-3",), ("/api/tasks/-3", None))]), (), ()),
        (app, _test_app, (), ()),
    ])


if __name__ == "__main__":
    if "--check" in sys.argv:
        run_checker()
    else:
        serve()
