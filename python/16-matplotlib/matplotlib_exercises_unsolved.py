"""
Topic 16 - Matplotlib Exercises (UNSOLVED)
Topik 16 - Latihan Matplotlib (BELUM DIKERJAKAN)
================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python matplotlib_exercises_unsolved.py
    3. Every function builds a chart and RETURNS the Figure (`return fig`).
       The checker looks inside the figure: bars, lines, titles, labels.
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a required tool is missing
    4. Want to SEE your chart? Write this at the very bottom of the file:
           line_chart([1, 2, 3], [60, 75, 80], "Quiz").savefig(HERE / "output_me.png")
       and click output_me.png in VS Code. Please do this for every exercise:
       a chart can pass the checker and still look ugly.

ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python matplotlib_exercises_unsolved.py
    3. Setiap fungsi membuat grafik lalu me-RETURN Figure-nya (`return fig`).
       Checker melihat isi figure itu: batang, garis, judul, label.
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi alat yang diwajibkan tidak dipakai
    4. Mau MELIHAT grafikmu? Tulis baris contoh di atas (langkah 4) di paling
       bawah file, lalu klik output_me.png di VS Code. Lakukan untuk setiap soal:
       grafik bisa lolos checker tapi tetap jelek dilihat.

Rules / Aturan:
    - Only use Topic 01-16 material. / Hanya pakai materi Topik 01-16.
    - Start every function with plt.subplots() and end with `return fig`.
      Mulai setiap fungsi dengan plt.subplots() dan akhiri dengan `return fig`.
    - NO HARDCODING: use the parameters. The checker uses other data too.
      JANGAN HARDCODE: pakai parameternya. Checker juga memakai data lain.
    - Never change the DataFrame you receive.
      Jangan ubah DataFrame yang kamu terima.
    - Don't rename functions or parameters, don't edit the checker.
      Jangan ganti nama fungsi atau parameter, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as matplotlib_exercises_solved.py.
Simpan jawabanmu sebagai matplotlib_exercises_solved.py.
"""

try:
    import matplotlib
except ModuleNotFoundError:
    print("Matplotlib is not installed. Run: python -m pip install matplotlib")
    print("Matplotlib belum terinstal. Jalankan: python -m pip install matplotlib")
    raise SystemExit

matplotlib.use("Agg")                       # draw to files, no window / gambar ke file, tanpa jendela
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path

HERE = Path(__file__).parent
DATA_FILE = HERE / "study_habits.csv"       # 120 made-up students / 120 mahasiswa rekaan
habits = pd.read_csv(DATA_FILE)


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def line_chart(weeks, scores, title):
    """
    Exercise 1 / Soal 1: A line chart.
    EN: Draw `scores` against `weeks` as ONE line with marker="o".
        Title: `title`. X label: "Week". Y label: "Score". Return the figure.
    ID: Gambar `scores` terhadap `weeks` sebagai SATU garis dengan marker="o".
        Judul: `title`. Label x: "Week". Label y: "Score". Kembalikan figure-nya.
    Example / Contoh:
        fig = line_chart([1, 2, 3], [60, 75, 80], "Quiz")
    """
    pass


def average_bars(names, averages):
    """
    Exercise 2 / Soal 2: A bar chart that starts at 0.
    EN: One vertical bar per name. Y label: "Average". The y axis goes from
        0 to 100 (set_ylim).
    ID: Satu batang tegak per nama. Label y: "Average". Sumbu y dari 0 sampai
        100 (set_ylim).
    Example / Contoh:
        fig = average_bars(["Ani", "Budi"], [88.75, 73.75])
    """
    pass


def compare_students(weeks, scores_by_name):
    """
    Exercise 3 / Soal 3: Several lines and a legend.
    EN: scores_by_name is a dict: name -> list of scores (one per week).
        Draw one line per student, in the order of the dict, with the name as
        its label. Show the legend. (A loop is fine here.)
    ID: scores_by_name adalah dict: nama -> list nilai (satu per minggu).
        Gambar satu garis per mahasiswa, sesuai urutan dict, dengan namanya
        sebagai label. Tampilkan legendanya. (Di sini boleh memakai loop.)
    Example / Contoh:
        fig = compare_students([1, 2, 3], {"Ani": [70, 80, 85], "Budi": [60, 65, 72]})
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def score_histogram(scores, edges):
    """
    Exercise 4 / Soal 4: A histogram with the average marked.
    EN: Draw a histogram of `scores` with bins=edges. Then draw ONE vertical
        line at the average (ax.axvline) with the label "Average: 72.5"
        (1 decimal), and show the legend.
    ID: Gambar histogram `scores` dengan bins=edges. Lalu gambar SATU garis
        tegak di posisi rata-rata (ax.axvline) dengan label "Average: 72.5"
        (1 angka desimal), dan tampilkan legendanya.
    Example / Contoh:
        fig = score_histogram([60, 70, 75, 85], [50, 60, 70, 80, 90])
        -> bar heights / tinggi batang: 0, 1, 2, 1    label: "Average: 72.5"
    """
    pass


def relation_chart(df, x_column, y_column):
    """
    Exercise 5 / Soal 5: A scatter plot of two columns.
    EN: One dot per row of df. The axis labels are the column names, but with
        spaces instead of underscores: "study_hours" -> "study hours".
        Title: "<x label> vs <y label>".
    ID: Satu titik per baris df. Label sumbunya adalah nama kolom, tapi garis
        bawahnya diganti spasi: "study_hours" -> "study hours".
        Judul: "<label x> vs <label y>".
    Example / Contoh:
        fig = relation_chart(habits, "study_hours", "final_score")
        -> title / judul: "study hours vs final score"
    """
    pass


def ranking_chart(averages_by_name):
    """
    Exercise 6 / Soal 6: A ranking with horizontal bars.
    EN: averages_by_name is a dict: name -> average. Draw horizontal bars
        (ax.barh) with the BEST student at the TOP. barh draws the first bar at
        the BOTTOM, so sort from low to high. Don't change the dict.
    ID: averages_by_name adalah dict: nama -> rata-rata. Gambar batang mendatar
        (ax.barh) dengan mahasiswa TERBAIK di PALING ATAS. barh menggambar batang
        pertama di BAWAH, jadi urutkan dari rendah ke tinggi. Jangan ubah dict-nya.
    Example / Contoh:
        fig = ranking_chart({"Ani": 88, "Budi": 73, "Citra": 82})
        -> from bottom to top / dari bawah ke atas: Budi, Citra, Ani
    """
    pass


def pass_fail_bars(names, scores, passing=65):
    """
    Exercise 7 / Soal 7: Colors that mean something.
    EN: One vertical bar per name. Bars with score >= passing are "tab:green",
        the others "tab:red". Draw a horizontal line at `passing` (ax.axhline).
    ID: Satu batang tegak per nama. Batang dengan nilai >= passing berwarna
        "tab:green", sisanya "tab:red". Gambar garis mendatar di `passing`
        (ax.axhline).
    Example / Contoh:
        fig = pass_fail_bars(["Ani", "Budi", "Citra"], [88, 64, 65])
        -> green, red, green
    """
    pass


def group_boxes(df, group_column, value_column):
    """
    Exercise 8 / Soal 8: One box per group.
    EN: Draw one box for every different value in group_column, in A-Z order.
        Each box shows the value_column of that group. The names of the groups
        stand under the boxes (tick_labels). Y label: value_column.
    ID: Gambar satu kotak untuk setiap nilai berbeda di group_column, urut A-Z.
        Setiap kotak menampilkan value_column kelompok itu. Nama kelompoknya
        ada di bawah kotak (tick_labels). Label y: value_column.
    Example / Contoh:
        fig = group_boxes(habits, "program", "final_score")
        -> 3 boxes / 3 kotak: Data Science, Informatics, Information Systems
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def habits_dashboard(df, title):
    """
    Exercise 9 / Soal 9 (Challenge): Four charts in one figure.
    EN: Make a 2 x 2 grid (figsize up to you):
            top left      histogram of "final_score", 10 bins
            top right     scatter: "study_hours" (x) and "final_score" (y)
            bottom left   scatter: "attendance" (x) and "final_score" (y)
            bottom right  bars: average "final_score" per "program" (A-Z)
        Give each chart its own title (your choice, not empty). `title` is the
        title of the whole figure (fig.suptitle). End with fig.tight_layout().
    ID: Buat kisi 2 x 2 (figsize bebas):
            kiri atas     histogram "final_score", 10 bin
            kanan atas    scatter: "study_hours" (x) dan "final_score" (y)
            kiri bawah    scatter: "attendance" (x) dan "final_score" (y)
            kanan bawah   batang: rata-rata "final_score" per "program" (A-Z)
        Beri setiap grafik judul sendiri (bebas, tidak boleh kosong). `title`
        adalah judul seluruh figure (fig.suptitle). Akhiri dengan
        fig.tight_layout().
    Example / Contoh:
        fig = habits_dashboard(habits, "Study habits")
    """
    pass


def save_program_charts(df, folder):
    """
    Exercise 10 / Soal 10 (Challenge): One picture file per program.
    EN: For every program (A-Z): draw a histogram of its "final_score" (bins=10)
        with the program name as the title, and save it in `folder` (a Path) as
            output_<program>.png      in lowercase, spaces become underscores
        Close every figure with plt.close(fig) after saving. Return the list of
        file NAMES. This is the only exercise that does not return a figure.
    ID: Untuk setiap program (A-Z): gambar histogram "final_score"-nya (bins=10)
        dengan nama program sebagai judul, lalu simpan di `folder` (sebuah Path)
        sebagai output_<program>.png (huruf kecil, spasi menjadi garis bawah).
        Tutup setiap figure dengan plt.close(fig) setelah disimpan. Kembalikan
        list berisi NAMA file. Hanya soal ini yang tidak mengembalikan figure.
    Example / Contoh:
        save_program_charts(habits, HERE)
        -> ['output_data_science.png', 'output_informatics.png', 'output_information_systems.png']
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


_SECONDS = [15]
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
            words.add(item.attr)
        elif isinstance(item, ast.For):
            words.add("for")
        elif isinstance(item, ast.While):
            words.add("while")
    return words


def _plain(value):
    return value.item() if isinstance(value, np.generic) else value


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
    expected, got = _plain(expected), _plain(got)
    if isinstance(expected, pd.DataFrame):
        if not isinstance(got, pd.DataFrame):
            return f"expected a DataFrame, got a {type(got).__name__}"
        if got.columns.tolist() != expected.columns.tolist():
            return f"columns: expected {expected.columns.tolist()}, got {got.columns.tolist()}"
        if len(got) != len(expected):
            return f"number of rows: expected {len(expected)}, got {len(got)}"
        for column in expected.columns:
            problem = _difference(expected[column].tolist(), got[column].tolist(), tol)
            if problem:
                return f"column {column!r}, {problem}"
        return None
    if isinstance(expected, pd.Series):
        if not isinstance(got, pd.Series):
            return f"expected a Series, got a {type(got).__name__}"
        if got.index.tolist() != expected.index.tolist():
            return f"index: expected {expected.index.tolist()[:8]}, got {got.index.tolist()[:8]}"
        return _difference(expected.tolist(), got.tolist(), tol)
    if isinstance(expected, np.ndarray):
        if not isinstance(got, np.ndarray):
            return f"expected a NumPy array, got a {type(got).__name__}"
        if got.shape != expected.shape:
            return f"shape: expected {expected.shape}, got {got.shape}"
        return _difference(expected.ravel().tolist(), got.ravel().tolist(), tol)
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
            digits = 1 if tol > 0.05 else 2 if tol > 0.005 else 3 if tol > 0.001 else None
            if digits is None or math.isclose(got, round(got, digits), rel_tol=1e-12, abs_tol=1e-12):
                return None
            return f"expected {round(expected, digits)!r}, got {got!r} (rounded to {digits} decimals?)"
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
        data = (pd.DataFrame, pd.Series, np.ndarray, list, dict)
        before = [copy.deepcopy(arg) if isinstance(arg, data) else None for arg in args]
        result = func(*args)
        for old, arg in zip(before, args):
            if isinstance(arg, (pd.DataFrame, pd.Series, np.ndarray)) and _difference(old, arg):
                self.fail(label, "your function CHANGED the data it received. Work on a copy: .copy()")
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


def _show(value):
    """How an input looks in the line "check:"."""
    if isinstance(value, pd.DataFrame):
        return f"<table with {len(value)} rows: {', '.join(map(str, value.columns[:6]))}{', ...' * (value.shape[1] > 6)}>"
    if isinstance(value, (pd.Series, np.ndarray)):
        kind = "np.array" if isinstance(value, np.ndarray) else "pd.Series"
        return f"{kind}({value.tolist()})" if value.size <= 12 else f"<{kind} with the shape {value.shape}>"
    if callable(value) and hasattr(value, "__name__"):
        return value.__name__
    return textwrap.shorten(repr(value), 60)


def _cases(func, name, inputs, tol=1e-6):
    """inputs: list of (args, expected)."""
    def test(t):
        for args, expected in inputs:
            shown = ", ".join(_show(a) for a in args)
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


def _small():
    return pd.DataFrame({"program": ["Physics", "Biology", "Physics", "Biology", "Art Design"],
                         "study_hours": [5, 9, 12, 3, 7], "attendance": [80, 90, 100, 60, 75],
                         "final_score": [60, 75, 88, 50, 71]})


def _figure(t, label, func, *args):
    """Call the function and return its figure, or None after reporting a problem."""
    plt.close("all")
    fig = t.call(label, func, *args)
    good = isinstance(fig, matplotlib.figure.Figure)
    t.ok(label, good, f"expected a Figure (`return fig`), got {type(fig).__name__}")
    if good:
        fig.canvas.draw()
        t.ok(label, len(fig.axes) > 0, "the figure has no chart")
    return fig if good and fig.axes else None


def _same(t, label, what, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, f"{what}: {problem}")


def _heights(ax):
    return [float(bar.get_height()) for bar in ax.patches]


def _ticks(axis):
    return [text.get_text() for text in axis.get_ticklabels()]


def _dots(ax):
    if not ax.collections:
        return []
    return np.asarray(ax.collections[0].get_offsets(), dtype=float).tolist()


def _legend(ax):
    legend = ax.get_legend()
    return [text.get_text() for text in legend.get_texts()] if legend else None


def _test_line_chart(t):
    for weeks, scores, title in (([1, 2, 3], [60, 75, 80], "Quiz"), ([4, 5, 6, 7], [90, 70, 85, 88], "Calculus")):
        label = f"line_chart({weeks}, {scores}, {title!r})"
        fig = _figure(t, label, line_chart, weeks, scores, title)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "number of lines", 1, len(ax.lines))
        if len(ax.lines) != 1:
            return
        _same(t, label, "x values", weeks, [int(x) for x in ax.lines[0].get_xdata()])
        _same(t, label, "y values", scores, [int(y) for y in ax.lines[0].get_ydata()])
        _same(t, label, "marker", "o", ax.lines[0].get_marker())
        _same(t, label, "title", title, ax.get_title())
        _same(t, label, "x label", "Week", ax.get_xlabel())
        _same(t, label, "y label", "Score", ax.get_ylabel())


def _test_average_bars(t):
    for names, values in ((["Ani", "Budi"], [88.75, 73.75]), (["Eka", "Dimas", "Citra"], [77.5, 56.75, 82.75])):
        label = f"average_bars({names}, {values})"
        fig = _figure(t, label, average_bars, names, values)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "bar heights", values, _heights(ax))
        _same(t, label, "names", names, _ticks(ax.xaxis))
        _same(t, label, "y label", "Average", ax.get_ylabel())
        _same(t, label, "y limits", [0.0, 100.0], [float(value) for value in ax.get_ylim()])


def _test_compare_students(t):
    for data in ({"Ani": [70, 80, 85], "Budi": [60, 65, 72]}, {"Eka": [1, 2, 3], "Dimas": [3, 2, 1], "Citra": [5, 5, 5]}):
        label = f"compare_students([1, 2, 3], {data})"
        fig = _figure(t, label, compare_students, [1, 2, 3], data)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "y values", list(data.values()), [[int(y) for y in line.get_ydata()] for line in ax.lines])
        t.ok(label, _legend(ax) is not None, "there is no legend")
        _same(t, label, "legend", list(data), _legend(ax))


def _test_score_histogram(t):
    cases = [([60, 70, 75, 85], [50, 60, 70, 80, 90], [0.0, 1.0, 2.0, 1.0], 72.5, "Average: 72.5"),
             ([10, 12, 19, 21, 39], [10, 20, 30, 40], [3.0, 1.0, 1.0], 20.2, "Average: 20.2")]
    for scores, edges, heights, average, text in cases:
        label = f"score_histogram({scores}, {edges})"
        fig = _figure(t, label, score_histogram, scores, edges)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "bar heights", heights, _heights(ax))
        _same(t, label, "number of lines", 1, len(ax.lines))
        if len(ax.lines) == 1:
            _same(t, label, "position of the line", average, float(ax.lines[0].get_xdata()[0]))
        _same(t, label, "legend", [text], _legend(ax))


def _test_relation_chart(t):
    cases = [("study_hours", "final_score", "study hours", "final score"),
             ("attendance", "study_hours", "attendance", "study hours")]
    for x, y, x_label, y_label in cases:
        label = f"relation_chart(small_table, {x!r}, {y!r})"
        fig = _figure(t, label, relation_chart, _small(), x, y)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "dots", _small()[[x, y]].astype(float).to_numpy().tolist(), _dots(ax))
        _same(t, label, "x label", x_label, ax.get_xlabel())
        _same(t, label, "y label", y_label, ax.get_ylabel())
        _same(t, label, "title", f"{x_label} vs {y_label}", ax.get_title())


def _test_ranking_chart(t):
    cases = [({"Ani": 88, "Budi": 73, "Citra": 82}, ["Budi", "Citra", "Ani"], [73.0, 82.0, 88.0]),
             ({"Eka": 60, "Dimas": 95, "Fajar": 70, "Gita": 50}, ["Gita", "Eka", "Fajar", "Dimas"],
              [50.0, 60.0, 70.0, 95.0])]
    for data, names, widths in cases:
        label = f"ranking_chart({data})"
        fig = _figure(t, label, ranking_chart, data)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "bar lengths from bottom to top", widths, [float(bar.get_width()) for bar in ax.patches])
        _same(t, label, "names from bottom to top", names, _ticks(ax.yaxis))


def _test_pass_fail_bars(t):
    cases = [((["Ani", "Budi", "Citra"], [88, 64, 65]), ["tab:green", "tab:red", "tab:green"], 65),
             ((["Eka", "Dimas"], [79, 80], 80), ["tab:red", "tab:green"], 80)]
    for args, colors, passing in cases:
        label = f"pass_fail_bars{args}"
        fig = _figure(t, label, pass_fail_bars, *args)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "bar heights", [float(value) for value in args[1]], _heights(ax))
        want = [matplotlib.colors.to_hex(color) for color in colors]
        _same(t, label, "bar colors", want, [matplotlib.colors.to_hex(bar.get_facecolor()) for bar in ax.patches])
        _same(t, label, "number of lines", 1, len(ax.lines))
        if len(ax.lines) == 1:
            _same(t, label, "height of the line", passing, ax.lines[0].get_ydata()[0])


def _test_group_boxes(t):
    cases = [(_small(), "program", "final_score", ["Art Design", "Biology", "Physics"], [71.0, 62.5, 74.0]),
             (_small(), "program", "study_hours", ["Art Design", "Biology", "Physics"], [7.0, 6.0, 8.5])]
    for df, group, value, names, medians in cases:
        label = f"group_boxes(small_table, {group!r}, {value!r})"
        plt.close("all")
        fig = _figure(t, label, group_boxes, df, group, value)
        if fig is None:
            return
        ax = fig.axes[0]
        _same(t, label, "names under the boxes", names, _ticks(ax.xaxis))
        middle = [float(line.get_ydata()[0]) for line in ax.lines
                  if len(line.get_ydata()) == 2 and line.get_color() == matplotlib.rcParams["boxplot.medianprops.color"]]
        _same(t, label, "medians", medians, middle)
        _same(t, label, "y label", value, ax.get_ylabel())


def _test_habits_dashboard(t):
    for df, name, title in ((_small(), "small_table", "Demo"), (pd.read_csv(DATA_FILE), "habits", "Study habits")):
        label = f"habits_dashboard({name}, {title!r})"
        fig = _figure(t, label, habits_dashboard, df, title)
        if fig is None:
            return
        _same(t, label, "number of charts", 4, len(fig.axes))
        if len(fig.axes) != 4:
            return
        first, second, third, fourth = fig.axes
        _same(t, label, "top left, number of bars", 10, len(first.patches))
        _same(t, label, "top left, total of the bars", float(len(df)), sum(_heights(first)))
        for ax, column, place in ((second, "study_hours", "top right"), (third, "attendance", "bottom left")):
            _same(t, label, f"{place}, dots", df[[column, "final_score"]].astype(float).to_numpy().tolist(), _dots(ax))
        want = [float(df.loc[df["program"] == program, "final_score"].mean()) for program in sorted(set(df["program"]))]
        _same(t, label, "bottom right, bar heights", want, _heights(fourth))
        t.ok(label, all(ax.get_title() for ax in fig.axes), "every chart needs its own title")
        _same(t, label, "figure title", title, fig.get_suptitle())


def _saved(func, *args):
    """Calls func and remembers what every figure shows at the moment it is saved."""
    charts, original = {}, matplotlib.figure.Figure.savefig

    def savefig(fig, path, *more, **options):
        original(fig, path, *more, **options)
        ax = fig.axes[0]
        charts[Path(path).name] = {
            "title": ax.get_title(), "x label": ax.get_xlabel(), "y label": ax.get_ylabel(),
            "bars": [round(float(bar.get_height()), 4) for bar in ax.patches], "names": [text.get_text() for text in ax.get_xticklabels()],
            "points": [[float(value) for value in point] for group in ax.collections for point in group.get_offsets()]}

    matplotlib.figure.Figure.savefig = savefig
    try:
        return func(*args), charts
    finally:
        matplotlib.figure.Figure.savefig = original


def _test_save_program_charts(t):
    import tempfile
    cases = [("small_table", _small(), ["output_art_design.png", "output_biology.png", "output_physics.png"]),
             ("habits", pd.read_csv(DATA_FILE),
              ["output_data_science.png", "output_informatics.png", "output_information_systems.png"])]
    for name, df, files in cases:
        with tempfile.TemporaryDirectory() as folder:
            plt.close("all")
            label = f"save_program_charts({name}, folder)"
            t.case(label, save_program_charts, (df, Path(folder)), files)
            plt.close("all")
            charts = _saved(save_program_charts, df, Path(folder))[1]
            saved = sorted(path.name for path in Path(folder).iterdir())
            _same(t, label, "files in the folder", files, saved)
            for file, program in zip(files, sorted(df["program"].unique())):
                chart = charts.get(file, {"title": "", "bars": []})
                _same(t, label, f"title of {file}", program, chart["title"])
                _same(t, label, f"number of bins in {file}", 10, len(chart["bars"]))
                _same(t, label, f"students in {file}", int((df["program"] == program).sum()), int(sum(chart["bars"])))
            _same(t, label, "figures still open (use plt.close)", 0, len(plt.get_fignums()))


if __name__ == "__main__":
    _check_all("Topic 16 - Matplotlib Exercises", [
        (line_chart, _test_line_chart, (), ()),
        (average_bars, _test_average_bars, (), ()),
        (compare_students, _test_compare_students, (), ()),
        (score_histogram, _test_score_histogram, ("hist", "axvline"), ()),
        (relation_chart, _test_relation_chart, (), ()),
        (ranking_chart, _test_ranking_chart, (), ()),
        (pass_fail_bars, _test_pass_fail_bars, (), ()),
        (group_boxes, _test_group_boxes, ("boxplot",), ()),
        (habits_dashboard, _test_habits_dashboard, (), ()),
        (save_program_charts, _test_save_program_charts, (), ()),
    ])
    plt.close("all")
