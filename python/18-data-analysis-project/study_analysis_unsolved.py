"""
Topic 18 - Project: Study Habits Analysis (UNSOLVED)
Topik 18 - Proyek: Analisis Kebiasaan Belajar (BELUM DIKERJAKAN)
================================================================
EN - What is this?
    A complete data analysis, from a messy CSV file to a report with charts.
    It combines Topic 12-17. This file is a STARTER: the function names and
    docstrings are ready, the bodies are not. Read README.md first.
ID - Ini apa?
    Analisis data yang utuh, dari file CSV yang berantakan sampai laporan
    bergrafik. Proyek ini menggabungkan Topik 12-17. File ini KERANGKA: nama
    fungsi dan docstring sudah siap, isinya belum. Baca README.md dulu.

EN - How to use:
    1. Replace every `pass`, in the order of the build steps in README.md.
    2. Test your functions:    python study_analysis_unsolved.py --check
    3. Run the whole analysis: python study_analysis_unsolved.py
ID - Cara pakai:
    1. Ganti setiap `pass`, sesuai urutan pengerjaan di README.md.
    2. Uji fungsimu:                 python study_analysis_unsolved.py --check
    3. Jalankan seluruh analisisnya: python study_analysis_unsolved.py

Rules / Aturan:
    - Only use Topic 01-18 material. / Hanya pakai materi Topik 01-18.
    - Never change the DataFrame you receive: start with df.copy().
      Jangan ubah DataFrame yang kamu terima: mulai dengan df.copy().
    - Reuse your own functions. No hardcoding. Don't edit the checker.
      Pakai ulang fungsimu sendiri. Jangan hardcode. Jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as study_analysis_solved.py.
Simpan jawabanmu sebagai study_analysis_solved.py.
"""

try:
    import matplotlib
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install pandas matplotlib")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install pandas matplotlib")
    raise SystemExit

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

HERE = Path(__file__).parent
RAW_FILE = HERE / "study_survey_raw.csv"        # messy, made-up survey / survei rekaan yang berantakan
REPORT_FILE = HERE / "output_report.md"

# EN: Every spelling (after strip + lower) and the correct program name.
# ID: Setiap cara penulisan (setelah strip + lower) dan nama program yang benar.
PROGRAM_NAMES = {
    "informatics": "Informatics",
    "data science": "Data Science", "ds": "Data Science",
    "information systems": "Information Systems", "is": "Information Systems",
}

# EN: Column -> (lowest, highest) value that is possible in real life.
# ID: Kolom -> nilai (terendah, tertinggi) yang mungkin di dunia nyata.
LIMITS = {"study_hours": (0, 80), "sleep_hours": (2, 14), "attendance": (0, 100)}
HABITS = ["study_hours", "sleep_hours", "attendance", "assignments_done"]


def score_to_grade(score):
    """EN: Given: UNAIR letter grade. / ID: Sudah jadi: huruf mutu UNAIR."""
    for limit, letter in ((85, "A"), (80, "AB"), (75, "B"), (70, "BC"), (65, "C"), (50, "D")):
        if score >= limit:
            return letter
    return "E"


# ---------------------------------------------------------------------------
# PART 1 - Look at the data / Lihat datanya
# ---------------------------------------------------------------------------

def clean_column_names(df):
    """
    Check 1: Tidy column names.
    EN: Return a copy whose column names have no spaces around them, are lowercase,
        and use "_" instead of a space. The values stay the same.
        Tip: result.columns = [... for name in df.columns]
    ID: Kembalikan salinan yang nama kolomnya tanpa spasi di pinggir, huruf kecil
        semua, dan memakai "_" sebagai ganti spasi. Isinya tetap sama.
        Tips: result.columns = [... for name in df.columns]
    Example / Contoh:
        [" Study Hours", "City"]  ->  ["study_hours", "city"]
    """
    pass


def overview(df):
    """
    Check 2: First facts about a table.
    EN: Return a dict with these keys, in this order (all values are int):
            "rows", "columns", "duplicates" (rows that are an exact copy of an
            earlier row), "missing" (ALL missing values in the whole table)
        New tool: df.duplicated() gives True for every repeated row.
    ID: Kembalikan dict dengan key ini, sesuai urutan (semua nilainya int):
            "rows", "columns", "duplicates" (baris yang persis sama dengan baris
            sebelumnya), "missing" (SEMUA nilai hilang di seluruh tabel)
        Alat baru: df.duplicated() memberi True untuk setiap baris yang berulang.
    Example / Contoh:
        overview(raw)  -> {'rows': 100, 'columns': 7, 'duplicates': 4, 'missing': 13}
    """
    pass


# ---------------------------------------------------------------------------
# PART 2 - Clean the data / Bersihkan datanya
# ---------------------------------------------------------------------------

def remove_duplicates(df):
    """
    Check 3: Keep only the first copy of every row.
    EN: Return a new table without repeated rows, with a fresh index 0, 1, 2, ...
        New tools: df.drop_duplicates() and .reset_index(drop=True)
        (drop=True throws the old index away instead of making it a column).
    ID: Kembalikan tabel baru tanpa baris yang berulang, dengan index baru 0, 1, 2, ...
        Alat baru: df.drop_duplicates() dan .reset_index(drop=True)
        (drop=True membuang index lama, bukan menjadikannya kolom).
    """
    pass


def clean_programs(df):
    """
    Check 4: One spelling per program.
    EN: Return a copy in which "program" is the correct name from PROGRAM_NAMES:
        strip the spaces, make it lowercase, then look it up in the dict.
        Tip: .map() with a lambda (Topic 15).
    ID: Kembalikan salinan yang kolom "program"-nya berisi nama yang benar dari
        PROGRAM_NAMES: buang spasi di pinggir, jadikan huruf kecil, lalu cari di
        dict. Tips: .map() dengan lambda (Topik 15).
    Example / Contoh:
        " INFORMATICS", "DS"  ->  "Informatics", "Data Science"
    """
    pass


def remove_impossible(df, limits):
    """
    Check 5: Impossible values become missing values.
    EN: `limits` is a dict: column -> (lowest, highest). Return a copy in which every
        value below lowest or above highest in that column is np.nan. The limits
        themselves are fine. Values that are already missing stay missing.
        Tip: loop over limits.items(), then np.where on the whole column.
    ID: `limits` adalah dict: kolom -> (terendah, tertinggi). Kembalikan salinan yang
        setiap nilai di bawah terendah atau di atas tertinggi pada kolom itu menjadi
        np.nan. Nilai yang tepat di batas tetap boleh. Yang sudah hilang tetap hilang.
        Tips: loop limits.items(), lalu np.where pada seluruh kolom.
    Example / Contoh:
        attendance 180 with the limits (0, 100)  ->  nan
    """
    pass


def fill_with_median(df, columns):
    """
    Check 6: Fill the holes.
    EN: Return a copy in which every missing value in `columns` is the MEDIAN of its
        own column. (Why not the mean? See Topic 17, part 1.)
    ID: Kembalikan salinan yang setiap nilai hilang di `columns` diganti MEDIAN
        kolomnya sendiri. (Kenapa bukan mean? Lihat Topik 17, bagian 1.)
    """
    pass


def clean_data(raw):
    """
    Check 7: The whole cleaning, in the right order.
    EN: raw is the table straight from read_csv. Reuse Check 1, 3, 4, 5 (with LIMITS)
        and 6 (with the columns of LIMITS). Think about the ORDER: what goes wrong if
        you fill the holes before you remove the impossible values?
        Tip: list(LIMITS) gives the keys as a list.
    ID: raw adalah tabel langsung dari read_csv. Pakai ulang Check 1, 3, 4, 5 (dengan
        LIMITS), dan 6 (dengan kolom-kolom LIMITS). Pikirkan URUTANNYA: apa yang salah
        kalau lubangnya diisi sebelum nilai mustahil dibuang?
        Tips: list(LIMITS) memberi key-nya sebagai list.
    """
    pass


# ---------------------------------------------------------------------------
# PART 3 - Analyse / Analisis
# ---------------------------------------------------------------------------

def add_result_columns(df):
    """
    Check 8: Three new columns.
    EN: Return a copy with these columns added at the end:
            "grade"        letter of final_score (use score_to_grade)
            "status"       "PASS" if final_score >= 65, otherwise "FAIL"
            "study_group"  "low" (< 8 hours), "medium" (8 up to 14), "high" (>= 14)
    ID: Kembalikan salinan dengan kolom-kolom ini di bagian akhir:
            "grade"        huruf mutu final_score (pakai score_to_grade)
            "status"       "PASS" kalau final_score >= 65, selain itu "FAIL"
            "study_group"  "low" (< 8 jam), "medium" (8 sampai sebelum 14),
                           "high" (>= 14)
    """
    pass


def group_report(df, column):
    """
    Check 9: Results per group.
    EN: df already has the columns of Check 8. Group by `column` and return a table with
            <column>, "students" (count), "average" (mean final_score, 1 decimal),
            "pass_rate" (percentage with status PASS, 1 decimal)
        sorted by average, highest first.
        Tip: make a True/False column first; its mean * 100 is a percentage.
    ID: df sudah punya kolom dari Check 8. Kelompokkan menurut `column` lalu kembalikan
        tabel dengan kolom di atas: jumlah mahasiswa, rata-rata final_score (1 desimal),
        dan persentase yang berstatus PASS (1 desimal). Urut dari average tertinggi.
        Tips: buat kolom True/False dulu; mean-nya * 100 adalah persentase.
    Example / Contoh:
        group_report(data, "study_group")
            ->   study_group  students  average  pass_rate
               0        high        19     79.9       94.7
               2      medium        55     68.0       65.5
               1         low        22     59.2       27.3
    """
    pass


def rank_habits(df, habits, target):
    """
    Check 10: Which habit is related most to the target?
    EN: Return a list of tuples (habit, r): r is the correlation with `target`, rounded
        to 2 decimals. Strongest first (the sign doesn't matter for the order).
    ID: Kembalikan list berisi tuple (habit, r): r adalah korelasi dengan `target`,
        dibulatkan 2 desimal. Yang terkuat lebih dulu (tanda tidak memengaruhi urutan).
    Example / Contoh:
        rank_habits(data, HABITS, "final_score")
            -> [('study_hours', 0.77), ('attendance', 0.5), ('assignments_done', 0.39), ('sleep_hours',
                0.05)]
    """
    pass


# ---------------------------------------------------------------------------
# PART 4 - Charts and report / Grafik dan laporan
# ---------------------------------------------------------------------------

def save_charts(df, folder):
    """
    Check 11: Three charts as files.
    EN: Save three pictures in `folder` (a Path) and return the list of file names:
            "output_scores.png"    histogram of final_score
            "output_groups.png"    bars: average per study_group, in the order
                                   low, medium, high
            "output_habits.png"    scatter: study_hours (x) and final_score (y)
        Give each chart a title and axis labels. Close every figure.
        A group can be absent in a small table: only draw the groups that exist.
    ID: Simpan tiga gambar di `folder` (sebuah Path) lalu kembalikan list nama file:
        histogram final_score, batang rata-rata per study_group (urut low, medium,
        high), dan scatter study_hours (x) dengan final_score (y).
        Beri setiap grafik judul dan label sumbu. Tutup setiap figure.
        Di tabel kecil, sebuah kelompok bisa tidak ada: gambar yang ada saja.
    """
    pass


def write_report(df, habits, path):
    """
    Check 12: The report as a Markdown file.
    EN: df has the columns of Check 8. Write exactly these lines to `path`
        (encoding="utf-8") and return the text. The numbers below are examples:
            # Study Habits Report
            <empty line>
            - Students: 96
            - Average score: 68.4          (1 decimal)
            - Pass rate: 62.5%             (1 decimal)
            - Best study group: high       (first row of group_report)
            - Strongest habit: study_hours (r = 0.79)
        Every line ends with \\n, also the last one.
    ID: df punya kolom dari Check 8. Tulis persis baris-baris di atas ke `path`
        (encoding="utf-8") lalu kembalikan teksnya. Angka di atas hanya contoh.
        "Best study group" = baris pertama group_report, "Strongest habit" = item
        pertama rank_habits. Setiap baris diakhiri \\n, termasuk baris terakhir.
    """
    pass


# ---------------------------------------------------------------------------
# PART 5 - The program (not checked) / Programnya (tidak dicek)
# ---------------------------------------------------------------------------
def main():
    """
    EN: Write this last. Load RAW_FILE, print overview() before and after cleaning,
        print group_report() for "program" and "study_group", print rank_habits(), save
        the charts in HERE and the report in REPORT_FILE. Then write 3 conclusions of
        your OWN as print() lines: what did you learn from this data?
    ID: Tulis ini paling akhir. Muat RAW_FILE, cetak overview() sebelum dan sesudah
        dibersihkan, cetak group_report() untuk "program" dan "study_group", cetak
        rank_habits(), simpan grafik di HERE dan laporan di REPORT_FILE. Lalu tulis 3
        kesimpulan buatanmu SENDIRI sebagai baris print(): apa yang kamu pelajari dari
        data ini?
    """
    # EN: Delete these two lines when you start. / ID: Hapus dua baris ini saat mulai.
    print("main() is not implemented yet. Test your functions first:")
    print(f"python {Path(__file__).name} --check")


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


def _raw():
    return pd.read_csv(RAW_FILE)


def _tiny():
    """A small messy table with other values."""
    return pd.DataFrame({
        "Student ID ": [1, 2, 3, 2, 4, 5], " Program": ["ds", " IS ", "Informatics", " IS ", "DATA science", "is"],
        "Study Hours": [14.0, 7.9, 95.0, 7.9, np.nan, 8.0], "Sleep Hours": [7.0, 1.0, 14.0, 1.0, 2.0, 8.0],
        "Attendance": [100.0, 101.0, 0.0, 101.0, 80.0, np.nan], "Assignments Done": [9, 3, 5, 3, 7, 6],
        "Final Score": [91.0, 49.5, 65.0, 49.5, 64.9, 75.0]})


def _tidy():
    table = _tiny()
    table.columns = ["student_id", "program", "study_hours", "sleep_hours", "attendance", "assignments_done", "final_score"]
    return table


def _ready():
    """A clean table with the columns of Check 8."""
    return pd.DataFrame({
        "student_id": [1, 2, 3, 4, 5], "program": ["Informatics", "Data Science", "Informatics", "Data Science", "Informatics"],
        "study_hours": [15.0, 3.0, 9.0, 20.0, 5.0], "sleep_hours": [5.0, 8.0, 7.0, 4.0, 8.5],
        "attendance": [90.0, 60.0, 85.0, 70.0, 75.0], "assignments_done": [5, 7, 6, 5, 8],
        "final_score": [70.0, 81.0, 74.0, 60.0, 92.5], "grade": ["BC", "AB", "BC", "D", "A"],
        "status": ["PASS", "PASS", "PASS", "FAIL", "PASS"], "study_group": ["high", "low", "medium", "high", "low"]})




def _test_duplicates(t):
    result = t.call("remove_duplicates(small table)", remove_duplicates, _tidy())
    problem = _difference(pd.DataFrame({'student_id': [1, 2, 3, 4, 5], 'program': ['ds', ' IS ',
                     'Informatics', 'DATA science', 'is'], 'study_hours': [14.0, 7.9, 95.0, np.nan,
                     8.0], 'sleep_hours': [7.0, 1.0, 14.0, 2.0, 8.0], 'attendance': [100.0, 101.0, 0.0,
                     80.0, np.nan], 'assignments_done': [9, 3, 5, 7, 6], 'final_score': [91.0, 49.5,
                     65.0, 64.9, 75.0]}), result)
    t.ok("remove_duplicates(small table)", problem is None, problem)
    t.ok("remove_duplicates(small table)", result.index.tolist() == [0, 1, 2, 3, 4], "the index must be 0, 1, 2, ...")
    t.ok("remove_duplicates(raw data)", len(remove_duplicates(_raw())) == 96,
         "wrong number of rows")


def _test_clean_data(t):
    t.case("clean_data(small table)", clean_data, (_tiny(),), pd.DataFrame({'student_id': [1, 2, 3, 4, 5], 'program': ['Data Science',
                     'Information Systems', 'Informatics', 'Data Science', 'Information Systems'],
                     'study_hours': [14.0, 7.9, 8.0, 8.0, 8.0], 'sleep_hours': [7.0, 7.5, 14.0, 2.0,
                     8.0], 'attendance': [100.0, 80.0, 0.0, 80.0, 80.0], 'assignments_done': [9, 3, 5,
                     7, 6], 'final_score': [91.0, 49.5, 65.0, 64.9, 75.0]}))
    result = t.call("clean_data(raw data)", clean_data, _raw())
    problem = _difference({'rows': 96, 'columns': 7, 'duplicates': 0, 'missing': 0},
                          {"rows": len(result), "columns": len(result.columns),
                           "duplicates": int(result.duplicated().sum()), "missing": int(result.isna().sum().sum())})
    t.ok("overview of clean_data(raw data)", problem is None, problem)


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


def _test_save_charts(t):
    import tempfile
    names = ["output_scores.png", "output_groups.png", "output_habits.png"]
    for label, table in (("save_charts(small table, folder)", _ready()),
                         ("save_charts(table without 'medium', folder)", _ready().iloc[[0, 1, 3, 4]])):
        with tempfile.TemporaryDirectory() as folder:
            plt.close("all")
            t.case(label, save_charts, (table, Path(folder)), names)
            plt.close("all")
            charts = _saved(save_charts, table, Path(folder))[1]
            saved = sorted(path.name for path in Path(folder).iterdir())
            t.ok(label, saved == sorted(names), f"files in the folder: {saved}")
            t.ok(label, not plt.get_fignums(), "a figure is still open: use plt.close(fig)")
            for name in names:
                for part in ("title", "x label", "y label"):
                    t.ok(label, bool(charts.get(name, {}).get(part)), f"{name} has no {part}")
        if t.problem is None:
            groups = [group for group in ("low", "medium", "high") if group in table["study_group"].tolist()]
            means = [float(table["final_score"][table["study_group"] == group].mean()) for group in groups]
            t.ok(label, sum(charts[names[0]]["bars"]) == len(table), "output_scores.png doesn't show every student")
            t.ok(label, charts[names[1]]["names"] == groups and np.allclose(charts[names[1]]["bars"], means, atol=0.051),
                 f"output_groups.png: expected the bars {dict(zip(groups, means))}")
            t.ok(label, sorted(charts[names[2]]["points"]) == sorted(table[["study_hours", "final_score"]].values.tolist()),
                 "output_habits.png: other points than study_hours (x) and final_score (y)")


def _test_write_report(t):
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "output_check.md"
        for label, table, habits, expected in (
                ("write_report(small table, HABITS, path)", _ready(), HABITS, '# Study Habits Report\n\n- Students: 5\n- Average score: 75.5\n- Pass rate: 80.0%\n- Best study group: low\n- Strongest habit: assignments_done (r = 0.95)\n'),
                ("write_report(4 students, ['attendance'], path)", _ready().iloc[:4], ["attendance"],
                 '# Study Habits Report\n\n- Students: 4\n- Average score: 71.2\n- Pass rate: 75.0%\n- Best study group: low\n- Strongest habit: attendance (r = -0.22)\n')):
            t.case(label, write_report, (table, habits, path), expected)
            t.ok(label, path.exists(), "no file was written to `path`")
            if path.exists():
                t.ok(label, path.read_text(encoding="utf-8") == expected, "the file is not the same as the returned text")


if __name__ == "__main__":
    if "--check" not in sys.argv:
        main()
        raise SystemExit
    _other = pd.DataFrame({" A b C": [1, 1, None], "City ": ["x", "x", None]})
    _check_all("Topic 18 - Study Habits Analysis", [
        (clean_column_names, _cases(clean_column_names, "clean_column_names", [
            ((_tiny(),), _tidy()), ((_other,), pd.DataFrame({'a_b_c': [1.0, 1.0, np.nan], 'city': ['x', 'x', np.nan]}))]), (), ()),
        (overview, _cases(overview, "overview", [
            ((_tidy(),), {'rows': 6, 'columns': 7, 'duplicates': 1, 'missing': 2}), ((_other,), {'rows': 3, 'columns': 2, 'duplicates': 1, 'missing': 2}),
            ((_raw(),), {'rows': 100, 'columns': 7, 'duplicates': 4, 'missing': 13})]), (), ("for", "while")),
        (remove_duplicates, _test_duplicates, (), ("for", "while")),
        (clean_programs, _cases(clean_programs, "clean_programs", [
            ((_tidy(),), pd.DataFrame({'student_id': [1, 2, 3, 2, 4, 5], 'program': ['Data Science',
                     'Information Systems', 'Informatics', 'Information Systems', 'Data Science',
                     'Information Systems'], 'study_hours': [14.0, 7.9, 95.0, 7.9, np.nan, 8.0],
                     'sleep_hours': [7.0, 1.0, 14.0, 1.0, 2.0, 8.0], 'attendance': [100.0, 101.0, 0.0,
                     101.0, 80.0, np.nan], 'assignments_done': [9, 3, 5, 3, 7, 6], 'final_score': [91.0,
                     49.5, 65.0, 49.5, 64.9, 75.0]})),
            ((pd.DataFrame({"program": ["IS", "Data Science ", "informatics"]}),),
             pd.DataFrame({"program": ["Information Systems", "Data Science", "Informatics"]}))]), (), ()),
        (remove_impossible, _cases(remove_impossible, "remove_impossible", [
            ((_tidy(), LIMITS), pd.DataFrame({'student_id': [1, 2, 3, 2, 4, 5], 'program': ['ds', ' IS ',
                     'Informatics', ' IS ', 'DATA science', 'is'], 'study_hours': [14.0, 7.9, np.nan,
                     7.9, np.nan, 8.0], 'sleep_hours': [7.0, np.nan, 14.0, np.nan, 2.0, 8.0],
                     'attendance': [100.0, np.nan, 0.0, np.nan, 80.0, np.nan], 'assignments_done': [9,
                     3, 5, 3, 7, 6], 'final_score': [91.0, 49.5, 65.0, 49.5, 64.9, 75.0]})),
            ((_tidy(), {"final_score": (50, 90)}), pd.DataFrame({'student_id': [1, 2, 3, 2, 4, 5], 'program': ['ds', ' IS ',
                     'Informatics', ' IS ', 'DATA science', 'is'], 'study_hours': [14.0, 7.9, 95.0, 7.9,
                     np.nan, 8.0], 'sleep_hours': [7.0, 1.0, 14.0, 1.0, 2.0, 8.0], 'attendance': [100.0,
                     101.0, 0.0, 101.0, 80.0, np.nan], 'assignments_done': [9, 3, 5, 3, 7, 6],
                     'final_score': [np.nan, np.nan, 65.0, np.nan, 64.9, 75.0]}))]), (), ()),
        (fill_with_median, _cases(fill_with_median, "fill_with_median", [
            ((_tidy(), ["study_hours", "attendance"]), pd.DataFrame({'student_id': [1, 2, 3, 2, 4, 5], 'program': ['ds', ' IS ',
                     'Informatics', ' IS ', 'DATA science', 'is'], 'study_hours': [14.0, 7.9, 95.0, 7.9,
                     8.0, 8.0], 'sleep_hours': [7.0, 1.0, 14.0, 1.0, 2.0, 8.0], 'attendance': [100.0,
                     101.0, 0.0, 101.0, 80.0, 100.0], 'assignments_done': [9, 3, 5, 3, 7, 6],
                     'final_score': [91.0, 49.5, 65.0, 49.5, 64.9, 75.0]})),
            ((_tidy(), ["attendance"]), pd.DataFrame({'student_id': [1, 2, 3, 2, 4, 5], 'program': ['ds', ' IS ',
                     'Informatics', ' IS ', 'DATA science', 'is'], 'study_hours': [14.0, 7.9, 95.0, 7.9,
                     np.nan, 8.0], 'sleep_hours': [7.0, 1.0, 14.0, 1.0, 2.0, 8.0], 'attendance': [100.0,
                     101.0, 0.0, 101.0, 80.0, 100.0], 'assignments_done': [9, 3, 5, 3, 7, 6],
                     'final_score': [91.0, 49.5, 65.0, 49.5, 64.9, 75.0]}))]), (), ()),
        (clean_data, _test_clean_data, ("remove_duplicates", "remove_impossible", "fill_with_median"), ()),
        (add_result_columns, _cases(add_result_columns, "add_result_columns", [
            ((_ready()[["student_id", "study_hours", "final_score"]],),
             pd.DataFrame({'student_id': [1, 2, 3, 4, 5], 'study_hours': [15.0, 3.0, 9.0, 20.0, 5.0],
              'final_score': [70.0, 81.0, 74.0, 60.0, 92.5], 'grade': ['BC', 'AB', 'BC', 'D', 'A'],
              'status': ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS'], 'study_group': ['high', 'low',
              'medium', 'high', 'low']})),
            ((pd.DataFrame({"study_hours": [7.9, 8, 13.9, 14], "final_score": [64.9, 65, 85, 49]}),),
             pd.DataFrame({'study_hours': [7.9, 8.0, 13.9, 14.0], 'final_score': [64.9, 65.0, 85.0,
              49.0], 'grade': ['D', 'C', 'A', 'E'], 'status': ['FAIL', 'PASS', 'PASS', 'FAIL'],
              'study_group': ['low', 'medium', 'medium', 'high']}))]), (), ()),
        (group_report, _cases(group_report, "group_report", [
            ((_ready(), "program"), pd.DataFrame({'program': ['Informatics', 'Data Science'], 'students': [3, 2],
                     'average': [78.8, 70.5], 'pass_rate': [100.0, 50.0]})),
            ((_ready(), "study_group"), pd.DataFrame({'study_group': ['low', 'medium', 'high'], 'students': [2, 1, 2],
                     'average': [86.8, 74.0, 65.0], 'pass_rate': [100.0, 100.0, 50.0]})),
            ((_ready().iloc[[0, 1, 3]].assign(program="Math"), "program"), pd.DataFrame({'program': ['Math'], 'students': [3], 'average': [70.3],
                     'pass_rate': [66.7]}))]), ("groupby",), ()),
        (rank_habits, _cases(rank_habits, "rank_habits", [
            ((_ready(), HABITS, "final_score"), [('assignments_done', 0.95), ('sleep_hours', 0.94), ('study_hours', -0.89),
                     ('attendance', -0.18)]),
            ((_ready(), ["sleep_hours", "attendance"], "study_hours"),
             [('sleep_hours', -0.98), ('attendance', 0.35)])]), (), ()),
        (save_charts, _test_save_charts, ("hist", "bar", "scatter"), ()),
        (write_report, _test_write_report, ("open",), ()),
    ])
