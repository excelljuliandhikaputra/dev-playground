"""
Topic 53 - Messy Data Exercises (UNSOLVED)
Topik 53 - Latihan Data yang Berantakan (BELUM DIKERJAKAN)
==========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python messy_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python messy_exercises_solved.py --clean
       Your functions clean the export of a small canteen, from the raw file to a finished table.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python messy_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python messy_exercises_solved.py --clean
       Fungsimu membersihkan ekspor sebuah kantin kecil, dari file mentah sampai tabel jadi.

Rules / Aturan:
    - Only use pandas, NumPy, the standard library and Topic 01-53 material.
      Hanya pakai pandas, NumPy, library standar, dan materi Topik 01-53.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as messy_exercises_solved.py. / Simpan jawabanmu sebagai messy_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

import difflib
import re
import sys
import tempfile
from pathlib import Path

MONTHS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "mei": 5, "jun": 6, "jul": 7, "agu": 8, "sep": 9, "okt": 10, "nov": 11, "des": 12}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def to_number(text):
    """
    Exercise 1 / Soal 1: "Rp 1,5 juta" is a number, too.
    EN: Turn a price written by a person into a float. A dot separates thousands, a comma the decimals. "Rp"
        and spaces don't matter, neither do capital letters. "rb" and "ribu" mean * 1000, "jt" and "juta" mean
        * 1000000. A minus can stand in front. Everything else ("", "-", "gratis", NaN) gives None.
    ID: Ubah harga yang ditulis orang menjadi float. Titik memisahkan ribuan, koma memisahkan desimal. "Rp"
        dan spasi tidak berpengaruh, huruf besar juga tidak. "rb" dan "ribu" berarti * 1000, "jt" dan "juta"
        berarti * 1000000. Boleh ada minus di depan. Selain itu ("", "-", "gratis", NaN) menghasilkan None.
    Example / Contoh: "Rp 12.500" -> 12500.0   "1,5 juta" -> 1500000.0   "25rb" -> 25000.0   "-" -> None
    """
    pass


def fix_typos(values, known, closeness=0.75):
    """
    Exercise 2 / Soal 2: Surabya, SURABAYA, Surabaya.
    EN: values is a Series of texts, known a list with the right spellings. Return a Series with the same
        index: every text becomes the most similar one of `known`. Capital letters and spaces around the text
        don't matter. If nothing is similar enough (difflib, cutoff=closeness) or the value is missing, it
        becomes NaN.
    ID: values adalah Series berisi teks, known adalah list berisi ejaan yang benar. Kembalikan Series dengan
        index yang sama: setiap teks menjadi yang paling mirip di `known`. Huruf besar dan spasi di pinggir
        tidak berpengaruh. Kalau tidak ada yang cukup mirip (difflib, cutoff=closeness) atau nilainya kosong,
        hasilnya NaN.
    Example / Contoh: ["Surabya", " MALANG", "Paris"] with known ["Surabaya", "Malang"]
        -> ["Surabaya", "Malang", NaN]
    """
    pass


def to_long(table, key):
    """
    Exercise 3 / Soal 3: From wide to long.
    EN: Spreadsheets like to have one column per month. pandas likes one row per number. key is the name of
        the column that stays, all other columns are months. Return a table with the columns [key, "month",
        "sales"], without missing sales, sorted by key; the months of one key stay in the order of the
        columns. The index is 0, 1, 2, ...
    ID: Spreadsheet suka punya satu kolom per bulan. pandas suka satu baris per angka. key adalah nama kolom
        yang tetap, semua kolom lain adalah bulan. Kembalikan tabel dengan kolom [key, "month", "sales"],
        tanpa sales yang kosong, terurut berdasarkan key; bulan-bulan dari satu key tetap mengikuti urutan
        kolomnya. Index-nya 0, 1, 2, ...
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def read_dates(values):
    """
    Exercise 4 / Soal 4: Three ways to write one day.
    EN: values is a Series of texts. Return a Series of real dates (datetime64) with the same index. These
        three ways appear, always with the DAY before the month in the last two:
            "2026-08-17"      "17/8/2026"      "17 Agustus 2026" or "17 Agu 2026" (MONTHS has the first three letters)
        Spaces around the text and capital letters don't matter. Everything else, also days that don't exist
        (31/02/2026), becomes NaT.
    ID: values adalah Series berisi teks. Kembalikan Series berisi tanggal asli (datetime64) dengan index yang
        sama. Tiga cara penulisan di atas muncul, dan di dua yang terakhir HARI selalu sebelum bulan (MONTHS
        berisi tiga huruf pertama). Spasi di pinggir dan huruf besar tidak berpengaruh. Selain itu, termasuk
        hari yang tidak ada (31/02/2026), menjadi NaT.
    """
    pass


def split_orders(values):
    """
    Exercise 5 / Soal 5: Three pieces of information in one cell.
    EN: Every text looks like "2x Kopi Susu (250 ml)". The amount in front and the size at the end can be
        missing. Return a DataFrame with the same index and the columns
            "amount"   a whole number, 1 if nothing is written
            "item"     the name without spaces around it
            "ml"       the size as a number, NaN if nothing is written
    ID: Setiap teks bentuknya seperti "2x Kopi Susu (250 ml)". Jumlah di depan dan ukuran di belakang bisa
        tidak ada. Kembalikan DataFrame dengan index yang sama dan kolom: "amount" (bilangan bulat, 1 kalau
        tidak ditulis), "item" (nama tanpa spasi di pinggir), "ml" (ukurannya sebagai angka, NaN kalau tidak
        ditulis).
    Example / Contoh: "3 x Teh Tarik"   -> 3, "Teh Tarik", NaN
    """
    pass


def stack(parts, names):
    """
    Exercise 6 / Soal 6: Every branch has its own spreadsheet.
    EN: parts: name of the branch -> DataFrame. The same column has different names in different files. names:
        every spelling -> the right name, for example {"harga": "price", "Price": "price", "menu": "item"}.
        Return ONE table: first the column "source" with the name of the branch, then the right names in the
        order of their first appearance in names. Columns that aren't in names are dropped, columns that a
        branch doesn't have are NaN there. The index is 0, 1, 2, ...
    ID: parts: nama cabang -> DataFrame. Kolom yang sama punya nama berbeda di setiap file. names: setiap
        ejaan -> nama yang benar, misalnya {"harga": "price", "Price": "price", "menu": "item"}. Kembalikan
        SATU tabel: pertama kolom "source" berisi nama cabang, lalu nama-nama yang benar sesuai urutan
        kemunculan pertamanya di names. Kolom yang tidak ada di names dibuang, kolom yang tidak dimiliki
        sebuah cabang bernilai NaN di sana. Index-nya 0, 1, 2, ...
    """
    pass


def fill_by_group(table, column, group):
    """
    Exercise 7 / Soal 7: A better guess than the average of everybody.
    EN: Return a copy of the table where the missing numbers in `column` are filled with the MEDIAN of the
        same group (the column `group`). If a whole group has no numbers, or the group itself is missing, use
        the median of the whole column.
    ID: Kembalikan salinan tabel dengan angka yang kosong di `column` diisi MEDIAN dari kelompok yang sama
        (kolom `group`). Kalau satu kelompok tidak punya angka sama sekali, atau kelompoknya sendiri kosong,
        pakai median seluruh kolom.
    """
    pass


def problems(table, rules):
    """
    Exercise 8 / Soal 8: Don't repair in silence, report.
    EN: rules: column -> dict, every key is optional:  "required": True    "low": number    "high": number
        "allowed": list Return a list of tuples (index of the row, column, reason), row by row, inside a row
        in the order of rules. The reasons are "missing" (only if required), "too low" (below low), "too high"
        (above high), "unknown" (not in allowed). A missing value never has another problem.
    ID: rules: kolom -> dict, setiap key boleh ada atau tidak:  "required": True    "low": angka    "high":
        angka    "allowed": list Kembalikan list berisi tuple (index baris, kolom, alasan), baris demi baris,
        di dalam satu baris sesuai urutan rules. Alasannya "missing" (hanya kalau required), "too low" (di
        bawah low), "too high" (di atas high), "unknown" (tidak ada di allowed). Nilai yang kosong tidak
        pernah punya masalah lain.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def one_per_person(table, key):
    """
    Exercise 9 / Soal 9 (Challenge): Three rows, one person.
    EN: "Budi Santoso", " budi  santoso" and "BUDI SANTOSO" in the column `key` are the same person: capital
        letters and the number of spaces don't matter. Return one row per person:
            1. Begin with the row that has the FEWEST missing values (equal: the upper one).
            2. Fill its gaps with the values of the person's other rows, again the row with fewer missing
               values first.
        The people stay in the order of their first row, the index is 0, 1, 2, ..., and the columns stay as they are.
    ID: "Budi Santoso", " budi  santoso", dan "BUDI SANTOSO" di kolom `key` adalah orang yang sama: huruf
        besar dan jumlah spasi tidak berpengaruh. Kembalikan satu baris per orang:
            1. Mulai dari baris dengan nilai kosong PALING SEDIKIT (kalau sama: yang lebih atas).
            2. Isi bagian kosongnya dengan nilai dari baris lain milik orang itu, lagi-lagi baris dengan nilai
               kosong lebih sedikit lebih dulu.
        Orang-orangnya tetap sesuai urutan baris pertama mereka, index-nya 0, 1, 2, ..., dan kolomnya tetap.
    """
    pass


def read_export(path):
    """
    Exercise 10 / Soal 10 (Challenge): A file straight from Excel.
    EN: Read an exported file and return a DataFrame. Everything stays text, empty cells are NaN.
            1. The encoding is "utf-8-sig", and if that raises a UnicodeDecodeError, "cp1252".
            2. The separator is the first one of ; (semicolon), \\t (tab), , (comma) that appears at least
               twice in some line. The first such line is the header. Everything above it is only a title.
            3. Spaces around the names of the columns are removed.
            4. Rows that are completely empty are dropped, and also rows whose first cell begins with "total"
               (capital letters don't matter).
        The index is 0, 1, 2, ... A cell in "quotes" can contain the separator.
    ID: Baca sebuah file hasil ekspor dan kembalikan DataFrame. Semuanya tetap teks, sel kosong menjadi NaN.
            1. Encoding-nya "utf-8-sig", dan kalau itu menghasilkan UnicodeDecodeError, "cp1252".
            2. Pemisahnya adalah yang pertama dari ; (titik koma), \\t (tab), , (koma) yang muncul minimal dua
               kali di sebuah baris. Baris pertama yang seperti itu adalah header. Semua di atasnya hanya
               judul.
            3. Spasi di pinggir nama kolom dibuang.
            4. Baris yang kosong seluruhnya dibuang, begitu juga baris yang sel pertamanya diawali "total"
               (huruf besar tidak berpengaruh).
        Index-nya 0, 1, 2, ... Sel di dalam "tanda kutip" boleh berisi pemisahnya.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

EXPORT = """Kantin Teknik - Laporan Pesanan
dicetak 20/12/2026

 Tanggal ; Pembeli;Kota;Pesanan;Harga
14/12/2026;Budi Santoso;Surabya;2x Kopi Susu (250 ml);Rp 24.000
14 Desember 2026;Ani Wijaya;SIDOARJO;Teh Tarik (300 ml);9rb
2026-12-15;Café Mawar;Surabaya;"10x Roti; isi cokelat";Rp 85.000
31/02/2026;Dimas;Malang;3 x Es Jeruk;Rp 21.000
;;;;
16 Des 2026;Eka Putri;Gresik;1x Kopi Susu (250 ml);gratis
17/12/2026;Fajar;Mars;2x Air Mineral (600 ml);Rp 1,2 juta
TOTAL;;;;Rp 1.339.000
"""


def clean():
    """From the raw file to a finished table with your functions. / Dari file mentah ke tabel jadi memakai
    fungsimu."""
    print("The file / Isi file:\n\n" + EXPORT)
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "export.csv"
        path.write_text(EXPORT, encoding="cp1252")
        raw = read_export(path)
    table = split_orders(raw["Pesanan"]).assign(day=read_dates(raw["Tanggal"]), buyer=raw["Pembeli"], city=fix_typos(raw["Kota"], ["Surabaya", "Sidoarjo", "Malang", "Gresik"]),
                                                price=raw["Harga"].map(to_number).astype(float))
    table = table[["day", "buyer", "city", "item", "ml", "amount", "price"]]
    print("Your table / Tabelmu:\n\n" + table.to_string())
    print("\nAsk somebody about these cells / Tanyakan sel-sel ini ke seseorang:")
    for row, column, reason in problems(table, {"day": {"required": True}, "city": {"required": True}, "price": {"required": True, "low": 500, "high": 500000}}):
        print(f"  row {row}, {column}: {reason}")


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


def _same_series(t, label, func, args, expected):
    """The index and all values must be right."""
    got = t.call(label, func, *args)
    t.ok(label, isinstance(got, pd.Series), f"expected a Series, got a {type(got).__name__}")
    if t.problem:
        return None
    t.ok(label, got.index.tolist() == args[0].index.tolist(), f"the index must stay {args[0].index.tolist()[:8]}, got {got.index.tolist()[:8]}")
    if t.problem:
        return None
    for index, old, new, wanted in zip(got.index, args[0], got, expected):
        missing = wanted is None
        t.ok(label, pd.isna(new) if missing else (not pd.isna(new) and new == wanted), f"{old!r} should become {'missing' if missing else repr(wanted)}, got {new!r}")
    return got


def _test_number(t):
    for text, expected in (("Rp 12.500", 12500.0), ("1,5 juta", 1500000.0), ("25rb", 25000.0), ("-", None), ("", None), ("gratis", None), (float("nan"), None), (None, None), ("Rp1.250,50", 1250.5), ("rp 7 ribu", 7000.0), ("2JT", 2000000.0), ("-3.000", -3000.0),
                           ("Rp 1.234.567,89", 1234567.89), ("8000", 8000.0), ("0", 0.0), ("12 orang", None), ("  45.000  ", 45000.0), ("0,75 jt", 750000.0), ("rb", None), ("Rp", None), ("1,5,3", None)):
        t.case(f"to_number({text!r})", to_number, (text,), expected)


def _test_typos(t):
    cities = ["Surabaya", "Malang", "Sidoarjo", "Gresik"]
    values = pd.Series(["Surabya", " MALANG", "Paris", None, "sidoardjo", "   Gresik   ", "surabaya", "Mlang", ""], index=[3, 5, 7, 9, 11, 13, 15, 17, 19])
    _same_series(t, f"fix_typos({values.tolist()}, {cities})", fix_typos, (values, cities), ["Surabaya", "Malang", None, None, "Sidoarjo", "Gresik", "Surabaya", "Malang", None])
    values = pd.Series(["kopi", "kopi susu", "Kopi Susuu", "teh"])
    _same_series(t, f"fix_typos({values.tolist()}, ['Kopi', 'Kopi Susu'], 0.9)", fix_typos, (values, ["Kopi", "Kopi Susu"], 0.9), ["Kopi", "Kopi Susu", "Kopi Susu", None])
    _same_series(t, "fix_typos(['Surabya'], ['Surabaya'], 0.99)   (nearly exact only)", fix_typos, (pd.Series(["Surabya"]), ["Surabaya"], 0.99), [None])


def _table(t, label, func, args, expected):
    got = t.call(label, func, *args)
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)
    if t.problem is None:
        t.ok(label, got.index.tolist() == expected.index.tolist(), f"the index must be {expected.index.tolist()[:8]}, got {got.index.tolist()[:8]}")
    return got


def _test_long(t):
    wide = pd.DataFrame({"shop": ["Mawar", "Anggrek", "Kenanga"], "jan": [5.0, np.nan, 7.0], "feb": [6.0, 2.0, np.nan], "mar": [np.nan, 3.0, 8.0]}, index=[4, 5, 6])
    expected = pd.DataFrame({"shop": ["Anggrek", "Anggrek", "Kenanga", "Kenanga", "Mawar", "Mawar"], "month": ["feb", "mar", "jan", "mar", "jan", "feb"], "sales": [2.0, 3.0, 7.0, 8.0, 5.0, 6.0]})
    _table(t, "to_long(3 shops, columns shop jan feb mar, 'shop')", to_long, (wide, "shop"), expected)
    rng = np.random.default_rng(1)
    months = ["okt", "jan", "sep", "apr", "mei"]
    wide = pd.DataFrame(rng.integers(1, 99, (12, 5)).astype(float), columns=months)
    wide.insert(2, "city", [f"city {i:02}" for i in rng.permutation(12)])
    rows = sorted(((row["city"], place, month, row[month]) for _, row in wide.iterrows() for place, month in enumerate(months)), key=lambda one: one[:2])
    _table(t, "to_long(12 cities, columns okt jan city sep apr mei, 'city')", to_long, (wide, "city"), pd.DataFrame({"city": [r[0] for r in rows], "month": [r[2] for r in rows], "sales": [r[3] for r in rows]}))


def _test_dates(t):
    texts = {"2026-08-17": "2026-08-17", "17/8/2026": "2026-08-17", "17 Agustus 2026": "2026-08-17", " 17 agu 2026 ": "2026-08-17", "03/04/2026": "2026-04-03", "31/02/2026": None, "kemarin": None, "5 MEI 2025": "2025-05-05", "1 Desember 2024": "2024-12-01", "12 Foo 2026": None,
             "29/02/2024": "2024-02-29", "2026-12-06": "2026-12-06", "25/12/2026": "2026-12-25", "9 Okt 2026": "2026-10-09", "": None}
    values = pd.Series([*texts, None], index=range(10, 26))
    got = _same_series(t, "read_dates(16 texts)", read_dates, (values,), [None if day is None else pd.Timestamp(day) for day in [*texts.values(), None]])
    if t.problem is None:
        t.ok("read_dates(16 texts)", pd.api.types.is_datetime64_any_dtype(got), f"the Series must contain real dates (datetime64), got {got.dtype}")
        _same_series(t, "read_dates(['20/12/2026'])", read_dates, (pd.Series(["20/12/2026"], index=["x"]),), [pd.Timestamp("2026-12-20")])
        _same_series(t, "read_dates(['03/04/2026', '  2026-08-17 '])   (the 3rd of April!)", read_dates, (pd.Series(["03/04/2026", "  2026-08-17 "]),), [pd.Timestamp("2026-04-03"), pd.Timestamp("2026-08-17")])


def _test_split(t):
    orders = {"2x Kopi Susu (250 ml)": (2, "Kopi Susu", 250.0), "3 x Teh Tarik": (3, "Teh Tarik", math.nan), "Air Mineral (600ml)": (1, "Air Mineral", 600.0), "Roti": (1, "Roti", math.nan), "1x Mix Max (100 ml)": (1, "Mix Max", 100.0), "7 Up (330 ml)": (1, "7 Up", 330.0),
              "4x Nasi Goreng (pedas)": (4, "Nasi Goreng (pedas)", math.nan)}
    for text, result in {" 12x  Es Jeruk (300 ml) ": (12, "Es Jeruk", 300.0), "Kerupuk ": (1, "Kerupuk", math.nan)}.items():
        _table(t, f"split_orders([{text!r}])", split_orders, (pd.Series([text], index=[9]),), pd.DataFrame([result], columns=["amount", "item", "ml"], index=[9]))
    values = pd.Series(list(orders), index=range(5, 5 + len(orders)))
    expected = pd.DataFrame(list(orders.values()), columns=["amount", "item", "ml"], index=values.index)
    label = f"split_orders({values.tolist()})"
    got = _table(t, label, split_orders, (values,), expected)
    if t.problem is None:
        t.ok(label, pd.api.types.is_integer_dtype(got["amount"]), f"amount must contain whole numbers, got {got['amount'].dtype}")
        t.ok(label, pd.api.types.is_float_dtype(got["ml"]), f"ml must contain numbers, got {got['ml'].dtype}")


def _test_stack(t):
    parts = {"north": pd.DataFrame({"menu": ["Kopi", "Teh"], "harga": [12000, 5000], "note": ["x", "y"]}, index=[8, 9]), "south": pd.DataFrame({"Price": [7000], "item": ["Roti"], "stock": [4]}), "west": pd.DataFrame({"menu": ["Susu"], "stok": [2]})}
    names = {"harga": "price", "Price": "price", "menu": "item", "stok": "stock", "item": "item", "stock": "stock"}
    expected = pd.DataFrame({"source": ["north", "north", "south", "west"], "price": [12000, 5000, 7000, math.nan], "item": ["Kopi", "Teh", "Roti", "Susu"], "stock": [math.nan, math.nan, 4, 2]})
    _table(t, "stack(3 branches, names)", stack, (parts, names), expected)
    _table(t, "stack(1 branch, {'menu': 'item'})", stack, ({"west": parts["west"]}, {"menu": "item"}), pd.DataFrame({"source": ["west"], "item": ["Susu"]}))


def _test_fill(t):
    table = pd.DataFrame({"city": ["A", "B", "A", "A", "B", "C", None, "A", "B"], "rent": [500.0, 900, np.nan, 700, np.nan, np.nan, np.nan, 3000, 1000], "id": range(9)}, index=range(20, 29))
    before = table.copy()
    label = "fill_by_group(9 rooms, 'rent', 'city')"
    _table(t, label, fill_by_group, (table, "rent", "city"), table.assign(rent=[500.0, 900, 700, 700, 950, 900, 900, 3000, 1000]))
    t.ok(label, table.equals(before), "you changed the table that you received. Work on a copy: .copy()")
    small = pd.DataFrame({"kind": ["x", "y", "y"], "size": [np.nan, 4.0, 8.0]})
    _table(t, "fill_by_group(3 rows, 'size', 'kind')", fill_by_group, (small, "size", "kind"), small.assign(size=[6.0, 4.0, 8.0]))


def _test_problems(t):
    table = pd.DataFrame({"city": ["Malang", "Mars", None, "Gresik"], "price": [500.0, 100, np.nan, 99999], "age": [np.nan, 17, 18, 99]}, index=[2, 4, 6, 8])
    rules = {"price": {"required": True, "low": 500, "high": 50000}, "city": {"allowed": ["Malang", "Gresik"], "required": True}, "age": {"low": 18, "high": 99}}
    t.case("problems(4 rows, rules for price, city and age)", problems, (table, rules), [(4, "price", "too low"), (4, "city", "unknown"), (4, "age", "too low"), (6, "price", "missing"), (6, "city", "missing"), (8, "price", "too high")])
    t.case("problems(4 rows, {'age': {'high': 18}, 'city': {}})", problems, (table, {"age": {"high": 18}, "city": {}}), [(8, "age", "too high")])
    t.case("problems(4 rows, {'city': {'allowed': ['Mars'], 'required': False}})", problems, (table, {"city": {"allowed": ["Mars"], "required": False}}), [(2, "city", "unknown"), (8, "city", "unknown")])


def _test_person(t):
    people = pd.DataFrame({"phone": [None, "0812", None, "0899", None, "0813"], "name": ["Ani Wijaya", " budi  santoso", "BUDI SANTOSO", "Citra", "ani wijaya ", "Budi Santoso"], "city": ["Malang", None, "Gresik", None, "Surabaya", None], "age": [np.nan, np.nan, 21, 20, 19, 22]}, index=[3, 3, 5, 6, 7, 8])
    expected = pd.DataFrame({"phone": [None, "0813", "0899"], "name": ["ani wijaya ", "BUDI SANTOSO", "Citra"], "city": ["Surabaya", "Gresik", None], "age": [19.0, 21, 20]})
    _table(t, "one_per_person(6 rows of 3 people, 'name')", one_per_person, (people, "name"), expected)
    twins = pd.DataFrame({"name": ["Zed", "Amy", "zed", "AMY"], "a": [1.0, 5, 2, 6], "b": [3.0, 7, 4, 8]})
    _table(t, "one_per_person(4 rows without missing values, 'name')", one_per_person, (twins, "name"), twins.iloc[:2])
    many = pd.DataFrame({"name": [f"person {i % 5}" for i in range(60)], "number": range(60)})
    _table(t, "one_per_person(60 rows of 5 people, nothing is missing, 'name')", one_per_person, (many, "name"), many.iloc[:5])


def _test_export(t):
    files = {"semicolons, cp1252, a title, quotes and a total": (EXPORT, "cp1252"),
             "tabs, utf-8, without a title": ("nama\tkota \tumur\nAni, S.Kom, M.T.\tMalang\t21\n\t\t\nTOTAL 2\t\t1\nBudi\t\t22\n", "utf-8"),
             "commas, utf-8-sig, two titles": ("Data 2026\n\nitem,price,note\nKopi,12000,007\nJumlah,,\n,500,x\ntotal harga,12000,\n", "utf-8-sig"),
             "semicolons, utf-8, decimals with a comma": ("Laporan, Desember, 2026, final\nkota;suhu;angin\nMalang;24,5;1,2\nBatu é;21,0;3,1\n", "utf-8")}
    results = [([" Tanggal ", " Pembeli", "Kota", "Pesanan", "Harga"], [line.replace('"10x Roti; isi cokelat"', "10x Roti# isi cokelat").split(";") for line in EXPORT.split("\n")[4:8] + EXPORT.split("\n")[9:11]]),
               (["nama", "kota", "umur"], [["Ani, S.Kom, M.T.", "Malang", "21"], ["Budi", "", "22"]]), (["item", "price", "note"], [["Kopi", "12000", "007"], ["Jumlah", "", ""], ["", "500", "x"]]), (["kota", "suhu", "angin"], [["Malang", "24,5", "1,2"], ["Batu é", "21,0", "3,1"]])]
    with tempfile.TemporaryDirectory() as folder:
        for (name, (text, encoding)), (columns, rows) in zip(files.items(), results):
            path = Path(folder) / "export.csv"
            path.write_text(text, encoding=encoding)
            expected = pd.DataFrame([[cell.replace("#", ";") or None for cell in row] for row in rows], columns=[column.strip() for column in columns])
            _table(t, f"read_export(a file with {name})", read_export, (path,), expected)


if __name__ == "__main__":
    if "--clean" in sys.argv:
        clean()
        raise SystemExit
    _check_all("Topic 53", [
        (to_number, _test_number, (), ()),
        (fix_typos, _test_typos, ("difflib",), ()),
        (to_long, _test_long, (), ("for", "while")),
        (read_dates, _test_dates, (), ()),
        (split_orders, _test_split, (), ("for", "while")),
        (stack, _test_stack, (), ()),
        (fill_by_group, _test_fill, (), ("for", "while")),
        (problems, _test_problems, (), ()),
        (one_per_person, _test_person, (), ()),
        (read_export, _test_export, (), ()),
    ])
