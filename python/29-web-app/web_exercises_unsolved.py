"""
Topic 29 - Web App & API Exercises (UNSOLVED)
Topik 29 - Latihan Web App & API (BELUM DIKERJAKAN)
===================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python web_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When Exercise 9 passes:  python web_exercises_solved.py --serve
       Then open http://localhost:8000 in your browser. Ctrl + C stops the server.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python web_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau Soal 9 sudah benar:  python web_exercises_solved.py --serve
       Lalu buka http://localhost:8000 di browser. Ctrl + C menghentikan server.

Rules / Aturan:
    - Only use Topic 01-29 material, without scikit-learn, NumPy or pandas.
      Hanya pakai materi Topik 01-29, tanpa scikit-learn, NumPy, atau pandas.
    - Never change the data you receive. / Jangan ubah data yang kamu terima.
    - Don't rename anything and don't edit the checker.
      Jangan ganti nama apa pun dan jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as web_exercises_solved.py.
Simpan jawabanmu sebagai web_exercises_solved.py.
"""

import html
import json
import math
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

# Given data / Data yang sudah ada
STUDENTS = [
    {"name": "Ani Wijaya", "program": "Informatics", "study_hours": 14},
    {"name": "Budi Santoso", "program": "Data Science", "study_hours": 6},
    {"name": "Citra <3 Lestari", "program": "Informatics", "study_hours": 9},
]
LIMITS = {"study_hours": (0, 80), "sleep_hours": (2, 14), "attendance": (0, 100), "assignments_done": (0, 10)}

# EN: A logistic regression, trained on the 400 made-up students of Topic 22, saved as numbers.
# ID: Logistic regression yang dilatih dengan 400 mahasiswa rekaan Topik 22, disimpan sebagai angka.
MODEL = {
    "mean": {"study_hours": 10.74, "sleep_hours": 6.65, "attendance": 81.91, "assignments_done": 7.39},
    "std": {"study_hours": 4.43, "sleep_hours": 0.98, "attendance": 11.5, "assignments_done": 1.68},
    "weight": {"study_hours": -2.04, "sleep_hours": -0.76, "attendance": -0.93, "assignments_done": -0.57},
    "intercept": -0.82,
}

# EN: Given: the body of the start page. The <script> is JavaScript, the language of the browser: it
#     sends the form as JSON to /api/risk and shows the answer. You don't have to understand it yet.
# ID: Sudah jadi: isi halaman depan. Bagian <script> adalah JavaScript, bahasa browser: ia mengirim
#     form sebagai JSON ke /api/risk lalu menampilkan jawabannya. Belum perlu kamu pahami.
FORM = """<form id="form">
<p><label>Study hours per week <input name="study_hours" value="10"></label></p>
<p><label>Sleep hours per night <input name="sleep_hours" value="7"></label></p>
<p><label>Attendance in % <input name="attendance" value="85"></label></p>
<p><label>Assignments done (0-10) <input name="assignments_done" value="7"></label></p>
<button>Calculate the risk</button>
</form>
<p id="answer"></p>
<p><a href="/students">All students</a></p>
<script>
document.getElementById("form").onsubmit = async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(event.target));
  const response = await fetch("/api/risk", {method: "POST", body: JSON.stringify(data)});
  const result = await response.json();
  document.getElementById("answer").textContent =
    result.errors ? result.errors.join(" ") : `Risk: ${result.risk} (${result.level})`;
};
</script>"""


def risk_level(risk):
    """EN: Given: the level of a risk (Topic 22). / ID: Sudah jadi: level dari sebuah risiko (Topik 22)."""
    return "high" if risk >= 0.6 else "medium" if risk >= 0.3 else "low"


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def split_url(url):
    """
    Exercise 1 / Soal 1: Cut a URL into parts.
    EN: Return a tuple (path, params). params is a dict: name -> value (text). If a name appears
        more than once, take the FIRST value.
    ID: Kembalikan tuple (path, params). params adalah dict: nama -> nilai (teks). Kalau sebuah
        nama muncul lebih dari sekali, ambil nilai PERTAMA.
    Examples / Contoh:
        split_url("/students?program=Data+Science&limit=5")
            -> ("/students", {"program": "Data Science", "limit": "5"})
        split_url("/")   -> ("/", {})
    """
    pass


def json_answer(data, status=200):
    """
    Exercise 2 / Soal 2: An answer for programs.
    EN: Return a response: the tuple (status, "application/json", data as JSON text).
    ID: Kembalikan sebuah response: tuple (status, "application/json", data sebagai teks JSON).
    Examples / Contoh:
        json_answer({"risk": 0.2})             -> (200, "application/json", '{"risk": 0.2}')
        json_answer({"errors": ["No."]}, 400)  -> (400, "application/json", '{"errors": ["No."]}')
    """
    pass


def html_page(title, body):
    """
    Exercise 3 / Soal 3: An answer for people.
    EN: Return a response with status 200 and the kind "text/html". The text consists of these 7
        lines, joined with "\\n". Escape the title. The body is HTML already: don't escape it.
    ID: Kembalikan response dengan status 200 dan jenis "text/html". Teksnya terdiri dari 7 baris
        ini, disambung dengan "\\n". Escape judulnya. Body sudah berupa HTML: jangan di-escape.
            <!DOCTYPE html>
            <html>
            <head><meta charset="utf-8"><title>TITLE</title></head>
            <body>
            <h1>TITLE</h1>
            BODY
            </body></html>
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def html_table(rows):
    """
    Exercise 4 / Soal 4: A list of dicts as a table.
    EN: rows is a list of dicts with the same keys. Return the text of an HTML table, one line per
        row, with the keys as the header. Escape EVERY key and value. Empty list -> "<p>No data.</p>".
    ID: rows adalah list dict dengan key yang sama. Kembalikan teks tabel HTML, satu baris teks per
        baris tabel, dengan key-nya sebagai judul. Escape SETIAP key dan nilai. List kosong ->
        "<p>No data.</p>".
    Example / Contoh:
        html_table([{"name": "Ani", "hours": 14}, {"name": "A & B", "hours": 6}])
            -> <table>
               <tr><th>name</th><th>hours</th></tr>
               <tr><td>Ani</td><td>14</td></tr>
               <tr><td>A &amp; B</td><td>6</td></tr>
               </table>
    """
    pass


def read_json(body):
    """
    Exercise 5 / Soal 5: Read what the client sent.
    EN: body is text. Return the dict that it contains. If it isn't valid JSON, raise ValueError with
        the message "Body must be JSON.". If it is JSON but not a dict (for example a list), raise
        ValueError with the message "Body must be a JSON object.".
    ID: body adalah teks. Kembalikan dict di dalamnya. Kalau bukan JSON yang sah, raise ValueError
        dengan pesan "Body must be JSON.". Kalau JSON tapi bukan dict (misalnya list), raise
        ValueError dengan pesan "Body must be a JSON object.".
    """
    pass


def check_student(data, limits):
    """
    Exercise 6 / Soal 6: Check everything, report everything.
    EN: limits is a dict: name -> (lowest, highest). Return a tuple (clean, errors). For every name in
        limits, in that order:
            name not in data                        error "<name> is missing."
            not a number ("abc", None, a list)      error "<name> must be a number."
            outside the limits (also nan)           error "<name> must be between <lowest> and <highest>."
            otherwise                               clean[name] = the value as a float
        Ignore names in data that are not in limits. Never crash.
    ID: limits adalah dict: nama -> (terendah, tertinggi). Kembalikan tuple (clean, errors). Untuk
        setiap nama di limits, sesuai urutannya: lihat tabel di atas. Abaikan nama di data yang tidak
        ada di limits. Jangan sampai crash.
    Examples / Contoh:
        check_student({"attendance": "85"}, {"attendance": (0, 100)})   -> ({"attendance": 85.0}, [])
        check_student({"attendance": 120}, {"attendance": (0, 100)})
            -> ({}, ["attendance must be between 0 and 100."])
    """
    pass


def risk(student, model):
    """
    Exercise 7 / Soal 7: Your model without scikit-learn.
    EN: model has the keys "mean", "std", "weight" (dicts: feature -> number) and "intercept". For
        every feature in "weight": z = (value - mean) / std. total = intercept + all z * weight.
        Return the sigmoid 1 / (1 + e^-total), rounded to 2 decimals.
    ID: model punya key "mean", "std", "weight" (dict: fitur -> angka) dan "intercept". Untuk setiap
        fitur di "weight": z = (nilai - mean) / std. total = intercept + semua z * weight.
        Kembalikan sigmoid 1 / (1 + e^-total), dibulatkan 2 desimal.
    Example / Contoh:
        risk({"study_hours": 6, "sleep_hours": 6, "attendance": 70, "assignments_done": 5}, MODEL)
            -> 0.97
    """
    pass


def find_route(routes, method, path):
    """
    Exercise 8 / Soal 8: Who answers this request?
    EN: routes is a dict: (method, path) -> function. Return a tuple (status, function):
            (200, the function)   if (method, path) is in routes
            (405, None)           if the path exists, but only with another method
            (404, None)           if nobody has this path
        Return the function itself, don't call it.
    ID: routes adalah dict: (method, path) -> fungsi. Kembalikan tuple (status, fungsi): 200 dan
        fungsinya kalau (method, path) ada; 405 dan None kalau path-nya ada, tapi hanya dengan method
        lain; 404 dan None kalau path itu tidak ada. Kembalikan fungsinya, jangan dipanggil.
    Example / Contoh:
        find_route({("GET", "/"): print}, "POST", "/")   -> (405, None)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def app(method, url, body):
    """
    Exercise 9 / Soal 9 (Challenge): The whole website.
    EN: Return the response (status, kind, text) for these requests. Use your functions from above.
            GET  /                      html_page("Student Risk", FORM)
            GET  /students              html_page("Students", table of STUDENTS). With ?program=...
                                        only the students of that program.
            GET  /api/students          the same list as JSON, also with ?program=...
            POST /api/risk              JSON {"risk": ..., "level": ...} for the student in the body
        Mistakes are always JSON {"errors": [...]}:
            400    the message of read_json, or the errors of check_student (use LIMITS)
            404    ["Not found."]          405    ["Method not allowed."]
        Tip: write one small function per page inside app (or above it), and put them into a dict
        for find_route.
    ID: Kembalikan response (status, jenis, teks) untuk request di atas. Pakai fungsi-fungsimu tadi.
        ?program=... hanya menampilkan mahasiswa program itu. Kesalahan selalu berupa JSON
        {"errors": [...]}: 400 untuk pesan dari read_json atau errors dari check_student (pakai
        LIMITS), 404 ["Not found."], 405 ["Method not allowed."].
        Tips: tulis satu fungsi kecil per halaman di dalam app (atau di atasnya), lalu masukkan ke
        dict untuk find_route.
    """
    pass


def ask(url, data=None):
    """
    Exercise 10 / Soal 10 (Challenge): A client for any JSON API.
    EN: Without data: send a GET request. With data (a dict): send it as JSON in a POST request.
        Return a tuple (status, the JSON answer as Python data). For a status like 400 or 404,
        urlopen raises HTTPError: return its code and its JSON answer, don't crash.
        The checker starts a small server on your own PC for this.
    ID: Tanpa data: kirim request GET. Dengan data (dict): kirim sebagai JSON dalam request POST.
        Kembalikan tuple (status, jawaban JSON sebagai data Python). Untuk status seperti 400 atau 404,
        urlopen memunculkan HTTPError: kembalikan kode dan jawaban JSON-nya, jangan crash.
        Checker menyalakan server kecil di PC-mu sendiri untuk ini.
    Example / Contoh (while your server is running / saat server-mu menyala):
        ask("http://localhost:8000/api/risk", {})   -> (400, {"errors": ["study_hours is missing.", ...]})
    """
    pass


# ---------------------------------------------------------------------------
# GIVEN: the server / SUDAH JADI: server-nya
# ---------------------------------------------------------------------------

class Handler(BaseHTTPRequestHandler):
    """EN: Translates between the network and app(). / ID: Menerjemahkan antara jaringan dan app()."""

    def answer(self):
        size = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(size).decode("utf-8", errors="replace")
        try:
            status, kind, text = app(self.command, self.path, body)
        except Exception as error:
            print(f"app() crashed: {type(error).__name__}: {error}")
            status, kind, text = 500, "text/plain", "The server made a mistake. Look at the terminal."
        data = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    do_GET = answer
    do_POST = answer


def serve(port=8000):
    """EN: Runs your website until Ctrl + C. / ID: Menjalankan website-mu sampai Ctrl + C."""
    print(f"Open http://localhost:{port} in your browser. Ctrl + C stops the server.")
    try:
        HTTPServer(("127.0.0.1", port), Handler).serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")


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


def _test_page(t):
    for title, body in (("Menu", "<p>Hi</p>"), ("A & B <x>", "<ul>\n<li>1</li>\n</ul>")):
        safe = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        t.case(f"html_page({title!r}, {body!r})", html_page, (title, body), (200, "text/html", (
            f'<!DOCTYPE html>\n<html>\n<head><meta charset="utf-8"><title>{safe}</title></head>\n<body>\n<h1>{safe}</h1>\n{body}\n</body></html>')))


def _test_read(t):
    t.case("read_json('{\"a\": 1}')", read_json, ('{"a": 1}',), {"a": 1})
    t.case("read_json('{}')", read_json, ("{}",), {})
    for body, message in (("", "Body must be JSON."), ("{a: 1}", "Body must be JSON."), ("[1, 2]", "Body must be a JSON object."),
                          ("5", "Body must be a JSON object."), ("null", "Body must be a JSON object.")):
        label = f"read_json({body!r})"
        t.current = label
        try:
            result = read_json(body)
        except ValueError as error:
            t.ok(label, str(error) == message, f"expected the message {message!r}, got {str(error)!r}")
        else:
            t.fail(label, f"expected a ValueError, but your function returned {result!r}")


def _test_route(t):
    def home():
        raise RuntimeError("don't call the function, only return it")

    def save():
        raise RuntimeError("don't call the function, only return it")

    routes = {("GET", "/"): home, ("POST", "/save"): save, ("GET", "/save"): home}
    for method, path, status, func in (("GET", "/", 200, home), ("POST", "/save", 200, save), ("GET", "/save", 200, home),
                                       ("POST", "/", 405, None), ("DELETE", "/save", 405, None), ("GET", "/x", 404, None), ("GET", "", 404, None)):
        label = f"find_route(routes, {method!r}, {path!r})"
        result = t.call(label, find_route, routes, method, path)
        t.ok(label, isinstance(result, tuple) and len(result) == 2, "return two values: status, function")
        t.ok(label, t.problem is not None or result[0] == status, f"expected status {status}, got {result!r}")
        t.ok(label, t.problem is not None or result[1] is func, "expected " + ("None" if func is None else "the function of this route") + " as second value")


def _test_app(t):
    good = {"study_hours": "3", "sleep_hours": 5, "attendance": 60, "assignments_done": 4}
    cases = [("GET", "/", "", 200, "text/html"), ("GET", "/students", "", 200, "text/html"), ("GET", "/students?program=Data+Science", "", 200, "text/html"),
             ("GET", "/students?program=Law", "", 200, "text/html")]
    titles = ["Student Risk", "Students", "Students", "Students"]
    wanted = [FORM, "Citra &lt;3 Lestari", "Budi Santoso", "<p>No data.</p>"]
    unwanted = ["No data", "<3", "Ani Wijaya", "Budi"]
    for (method, url, body, status, kind), title, text, bad in zip(cases, titles, wanted, unwanted):
        label = f"app({method!r}, {url!r}, {body!r})"
        result = t.call(label, app, method, url, body)
        t.ok(label, isinstance(result, tuple) and len(result) == 3, f"expected (status, kind, text), got {result!r}")
        if t.problem is None:
            t.ok(label, result[:2] == (status, kind), f"expected {(status, kind)}, got {result[:2]}")
            t.ok(label, text in result[2] and result[2].startswith("<!DOCTYPE html>"), f"the page doesn't contain {textwrap.shorten(text, 50)!r}")
            t.ok(label, f"<h1>{title}</h1>" in result[2], f"the title should be {title!r}")
            t.ok(label, bad not in result[2], f"the page should not contain {bad!r}")
    informatics = [row for row in STUDENTS if row["program"] == "Informatics"]
    for method, url, body, status, data in (
            ("GET", "/api/students", "", 200, STUDENTS), ("GET", "/api/students?program=Informatics", "", 200, informatics),
            ("GET", "/api/students?program=Law", "", 200, []),
            ("POST", "/api/risk", json.dumps(good), 200, {'risk': 1.0, 'level': 'high'}),
            ("POST", "/api/risk", json.dumps({**good, "study_hours": 20, "attendance": 95}), 200, {'risk': 0.02, 'level': 'low'}),
            ("POST", "/api/risk", "hello", 400, {"errors": ["Body must be JSON."]}),
            ("POST", "/api/risk", "[]", 400, {"errors": ["Body must be a JSON object."]}),
            ("POST", "/api/risk", json.dumps({**good, "attendance": 101, "sleep_hours": "x"}), 400,
             {"errors": ["sleep_hours must be a number.", "attendance must be between 0 and 100."]}),
            ("GET", "/api/risk", "", 405, {"errors": ["Method not allowed."]}), ("POST", "/", "", 405, {"errors": ["Method not allowed."]}),
            ("GET", "/admin", "", 404, {"errors": ["Not found."]})):
        label = f"app({method!r}, {url!r}, {textwrap.shorten(body, 60)!r})"
        result = t.call(label, app, method, url, body)
        t.ok(label, isinstance(result, tuple) and len(result) == 3, f"expected (status, kind, text), got {result!r}")
        if t.problem is None:
            t.ok(label, result[:2] == (status, "application/json"), f"expected {(status, 'application/json')}, got {result[:2]}")
        if t.problem is None:
            problem = _difference(data, json.loads(result[2]))
            t.ok(label, problem is None, f"JSON: {problem}")


def _test_ask(t):
    import threading

    class Echo(BaseHTTPRequestHandler):
        """Answers with what it received."""

        def reply(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8")
            status = {"/broken": 500, "/missing": 404, "/made": 201}.get(self.path, 200)
            data = json.dumps({"method": self.command, "path": self.path, "body": body}).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        do_GET = reply
        do_POST = reply

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Echo)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for path, data, status in (("/hello", None, 200), ("/save", {"name": "Ani", "score": 88.5}, 200), ("/save", {}, 200),
                                   ("/missing", None, 404), ("/broken", {"a": [1, None]}, 500), ("/made", {"a": "é"}, 201)):
            label = f"ask('http://...{path}'" + (")" if data is None else f", {data!r})")
            result = t.call(label, ask, f"http://127.0.0.1:{server.server_port}{path}", data)
            t.ok(label, isinstance(result, tuple) and len(result) == 2, f"expected (status, data), got {result!r}")
            if t.problem is None:
                t.ok(label, result[0] == status, f"expected status {status}, got {result[0]!r}")
                t.ok(label, isinstance(result[1], dict), f"turn the JSON answer into Python data, got a {type(result[1]).__name__}")
            if t.problem is None:
                method = "GET" if data is None else "POST"
                t.ok(label, result[1].get("method") == method, f"expected a {method} request, the server got {result[1].get('method')}")
                t.ok(label, result[1].get("path") == path, f"wrong answer: {result[1]!r}")
            if t.problem is None and data is not None:
                try:
                    sent = json.loads(result[1]["body"])
                except ValueError:
                    sent = result[1]["body"]
                t.ok(label, sent == data, f"the server expected the JSON of {data!r}, but got {result[1]['body']!r}")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    if "--serve" in sys.argv:
        serve()
        raise SystemExit
    _all = {"study_hours": "7.5", "sleep_hours": 6, "attendance": "100", "assignments_done": 0, "name": "Ani"}
    _model = {"mean": {"x": 10, "y": 0}, "std": {"x": 4, "y": 2}, "weight": {"x": -2, "y": 0.5}, "intercept": -0.5}
    _check_all("Topic 29 - Web App Exercises", [
        (split_url, _cases(split_url, "split_url", [
            (("/students?program=Data+Science&limit=5",), ("/students", {"program": "Data Science", "limit": "5"})), (("/",), ("/", {})),
            (("/a/b?x=1&x=2&y=%26",), ("/a/b", {"x": "1", "y": "&"})), (("/menu?",), ("/menu", {}))]), (), ()),
        (json_answer, _cases(json_answer, "json_answer", [
            (({"risk": 0.2},), (200, "application/json", '{"risk": 0.2}')),
            (({"errors": ["No."]}, 400), (400, "application/json", '{"errors": ["No."]}')),
            (([1, None, True], 201), (201, "application/json", "[1, null, true]"))]), (), ()),
        (html_page, _test_page, ("escape",), ()),
        (html_table, _cases(html_table, "html_table", [
            (([{"name": "Ani", "hours": 14}, {"name": "A & B", "hours": 6}],), '<table>\n<tr><th>name</th><th>hours</th></tr>\n<tr><td>Ani</td><td>14</td></tr>\n<tr><td>A &amp; B</td><td>6</td></tr>\n</table>'),
            (([],), "<p>No data.</p>"),
            (([{"<b>": "<script>x()</script>", "ok": None}],), '<table>\n<tr><th>&lt;b&gt;</th><th>ok</th></tr>\n<tr><td>&lt;script&gt;x()&lt;/script&gt;</td><td>None</td></tr>\n</table>')]), ("escape",), ()),
        (read_json, _test_read, (), ()),
        (check_student, _cases(check_student, "check_student", [
            (({"attendance": "85"}, {"attendance": (0, 100)}), ({"attendance": 85.0}, [])),
            (({"attendance": 120}, {"attendance": (0, 100)}), ({}, ["attendance must be between 0 and 100."])),
            ((_all, LIMITS), ({"study_hours": 7.5, "sleep_hours": 6.0, "attendance": 100.0, "assignments_done": 0.0}, [])),
            (({}, LIMITS), ({}, [f"{name} is missing." for name in LIMITS])),
            (({"study_hours": "abc", "sleep_hours": None, "attendance": [90], "assignments_done": 10.5}, LIMITS),
             ({}, ["study_hours must be a number.", "sleep_hours must be a number.", "attendance must be a number.",
                   "assignments_done must be between 0 and 10."])),
            (({"a": "nan", "b": -1, "c": 3}, {"a": (0, 5), "b": (0, 5), "c": (3, 3)}),
             ({"c": 3.0}, ["a must be between 0 and 5.", "b must be between 0 and 5."]))]), (), ()),
        (risk, _cases(risk, "risk", [
            (({"study_hours": 6, "sleep_hours": 6, "attendance": 70, "assignments_done": 5}, MODEL), 0.97),
            (({"x": 6, "y": 0}, _model), 0.82),
            (({"x": 11, "y": 5, "z": 9}, _model), 0.56)]), (), ()),
        (find_route, _test_route, (), ()),
        (app, _test_app, (), ()),
        (ask, _test_ask, ("urlopen",), ()),
    ])
