"""
Topic 12 - Intermediate Python Exercises (UNSOLVED)
Topik 12 - Latihan Python Tingkat Menengah (BELUM DIKERJAKAN)
==============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python intermediate_exercises_unsolved.py
    3. The checker at the bottom calls every function with several inputs.
       [TODO] = not started, [FAIL] = wrong answer, [PASS] = correct,
       [RULE] = right answer, but the required tool (a comprehension,
                key=, json.load()...) is missing

ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python intermediate_exercises_unsolved.py
    3. Checker di bagian bawah memanggil setiap fungsi dengan beberapa input.
       [TODO] = belum dikerjakan, [FAIL] = jawaban salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi alat yang diwajibkan (comprehension,
                key=, json.load()...) tidak dipakai

Files / File:
    EN: campus_tools.py and courses.json must be in the SAME folder as this
        file. Exercise 8 and the checker create files whose names start with
        output_ in this folder. They are temporary: they are rewritten on
        every run and you can delete them any time.
    ID: campus_tools.py dan courses.json harus ada di folder yang SAMA dengan
        file ini. Soal 8 dan checker membuat file yang namanya diawali
        output_ di folder ini. File itu sementara: ditulis ulang setiap kali
        dijalankan dan boleh dihapus kapan saja.

Rules / Aturan:
    - Only use Topic 01-12 material.
      Hanya pakai materi Topik 01-12.
    - Don't rename the functions or parameters, and keep the type hints in
      the def lines. The checker uses those exact names.
      Jangan ganti nama fungsi atau parameter, dan biarkan type hint di
      baris def. Checker memakai nama-nama itu persis.
    - Functions RETURN their results (no print inside them).
      Fungsi me-RETURN hasilnya (jangan print di dalamnya).
    - Never change a list or dict you receive; build a new one.
      Jangan pernah mengubah list atau dict yang diterima; buat yang baru.
    - NO HARDCODING: always work with the parameters.
      JANGAN HARDCODE: selalu olah parameternya.
    - Only edit the function bodies. Do not change the imports or the checker.
      Ubah hanya isi fungsi. Jangan ubah bagian import dan checker.

Self-check / Cek sendiri:
    The checker calls every function with several different inputs, so a
    hardcoded answer fails. You can also call your functions yourself at
    the very bottom of the file, e.g.
        print(passing_scores([90, 50, 70]))
    Checker memanggil setiap fungsi dengan beberapa input berbeda, jadi
    jawaban hardcode pasti gagal. Kamu juga bisa memanggil fungsimu sendiri
    di paling bawah file, misalnya print(passing_scores([90, 50, 70])).
"""

import json
import random
from datetime import date
from pathlib import Path

from campus_tools import score_to_grade       # your own module from this folder / modul sendiri dari folder ini

HERE = Path(__file__).parent                  # the folder this file is in / folder tempat file ini berada
courses_file = HERE / "courses.json"          # Excell's 5 courses / 5 mata kuliah Excell


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def passing_scores(scores: list[int], passing: int = 65) -> list[int]:
    """
    Exercise 1 / Soal 1: Keep the passing scores (list comprehension + if).
    EN: Return a NEW list with only the scores that are >= passing, in the
        same order. Write it as ONE list comprehension with `if` at the end.
    ID: Kembalikan list BARU yang hanya berisi nilai >= passing, dengan
        urutan yang sama. Tulis sebagai SATU list comprehension dengan `if`
        di akhir.
    Examples / Contoh:
        passing_scores([88, 72, 95, 45, 80, 61])      -> [88, 72, 95, 80]
        passing_scores([88, 72, 95, 45, 80, 61], 85)  -> [88, 95]
        passing_scores([])                            -> []
    """
    pass


def curve_scores(scores: list[int], bonus: int) -> list[int]:
    """
    Exercise 2 / Soal 2: Add a bonus, but never above 100 (x if c else y).
    EN: Return a NEW list where every score gets `bonus` points added.
        A result above 100 becomes 100. Use ONE list comprehension with a
        conditional expression at the FRONT:  [x if condition else y for ...]
    ID: Kembalikan list BARU di mana setiap nilai ditambah `bonus` poin.
        Hasil di atas 100 menjadi 100. Pakai SATU list comprehension dengan
        ekspresi kondisional di DEPAN:  [x if kondisi else y for ...]
    Examples / Contoh:
        curve_scores([88, 72, 97, 45], 5)  -> [93, 77, 100, 50]
        curve_scores([60, 99], 0)          -> [60, 99]
    """
    pass


def grade_book(names: list[str], scores: list[int]) -> dict[str, str]:
    """
    Exercise 3 / Soal 3: Name -> letter grade (dict comprehension + zip).
    EN: names[0] got scores[0], names[1] got scores[1], and so on.
        Return a dict: name -> the UNAIR letter grade of that score.
        Use a dict comprehension, zip() to pair the two lists, and
        score_to_grade() from campus_tools (already imported at the top).
    ID: names[0] mendapat scores[0], names[1] mendapat scores[1], dan seterusnya.
        Kembalikan dict: nama -> huruf mutu UNAIR dari nilainya.
        Pakai dict comprehension, zip() untuk memasangkan kedua list, dan
        score_to_grade() dari campus_tools (sudah di-import di atas).
    Examples / Contoh:
        grade_book(["Ani", "Budi", "Citra"], [88, 72, 64])
            -> {"Ani": "A", "Budi": "BC", "Citra": "D"}
        grade_book([], [])  -> {}
    """
    pass


def grade_table(table: list[list[int]]) -> list[list[str]]:
    """
    Exercise 4 / Soal 4: A 2D table of grades (nested comprehension).
    EN: `table` is a 2D list: one row per student, one score per course.
        Return a NEW table with the same shape where every score is replaced
        by its letter grade (use score_to_grade). Use a nested list
        comprehension:  [[... for score in row] for row in table]
    ID: `table` adalah list 2D: satu baris per mahasiswa, satu nilai per mata
        kuliah. Kembalikan tabel BARU dengan bentuk yang sama, di mana setiap
        nilai diganti huruf mutunya (pakai score_to_grade). Pakai list
        comprehension bersarang:  [[... for score in row] for row in table]
    Examples / Contoh:
        grade_table([[88, 92, 85, 90], [72, 65, 80, 78]])
            -> [["A", "A", "A", "A"], ["BC", "C", "AB", "B"]]
        grade_table([[45], [52]])  -> [["E"], ["D"]]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def rank_students(students: list[dict]) -> list[str]:
    """
    Exercise 5 / Soal 5: A ranking with sorted(), key= and lambda.
    EN: Every student is a dict like {"name": "Ani Wijaya", "average": 88.75}.
        Return a list of the NAMES, best average first. Students with the
        same average are ordered by name, A-Z.
        Use sorted() with key=lambda ... and a TUPLE key.
        Tip: -student["average"] turns "high to low" into "low to high".
        Don't change the given list (sorted() makes a new one, .sort() doesn't).
    ID: Setiap mahasiswa berupa dict seperti {"name": "Ani Wijaya", "average": 88.75}.
        Kembalikan list berisi NAMA, rata-rata terbaik di depan. Mahasiswa
        dengan rata-rata yang sama diurutkan berdasarkan nama, A-Z.
        Pakai sorted() dengan key=lambda ... dan key berupa TUPLE.
        Tips: -student["average"] mengubah "besar ke kecil" jadi "kecil ke besar".
        Jangan ubah list yang diberikan (sorted() membuat list baru, .sort() tidak).
    Examples / Contoh:
        rank_students([
            {"name": "Eka Putri", "average": 77.5},
            {"name": "Ani Wijaya", "average": 88.75},
            {"name": "Budi Santoso", "average": 77.5},
        ])
            -> ["Ani Wijaya", "Budi Santoso", "Eka Putri"]
    """
    pass


def semester_status(scores: list[int]) -> str:
    """
    Exercise 6 / Soal 6: Check a whole list at once with any() and all().
    EN: Return ONE text for the list of scores, checked in this order:
            1. the list is empty                    -> "no scores"
            2. ANY score is below 0 or above 100    -> "invalid"      (use any())
            3. ALL scores are >= 65                 -> "all passed"   (use all())
            4. otherwise                            -> "<n> failed", where n is how
                                                       many scores are below 65
        Careful: all([]) is True. That's why the empty list comes first.
    ID: Kembalikan SATU teks untuk list nilai itu, dicek dengan urutan ini:
            1. list-nya kosong                      -> "no scores"
            2. ADA nilai di bawah 0 atau di atas 100 -> "invalid"     (pakai any())
            3. SEMUA nilai >= 65                    -> "all passed"   (pakai all())
            4. selain itu                           -> "<n> failed", n = jumlah
                                                       nilai yang di bawah 65
        Hati-hati: all([]) bernilai True. Karena itu list kosong dicek paling awal.
    Examples / Contoh:
        semester_status([88, 72, 95])       -> "all passed"
        semester_status([88, 45, 61, 70])   -> "2 failed"
        semester_status([88, 105])          -> "invalid"
        semester_status([])                 -> "no scores"
    """
    pass


def student_record(name: str, *scores, **info) -> dict:
    """
    Exercise 7 / Soal 7: Any number of scores and details (*args, **kwargs).
    EN: *scores collects all the extra positional values into a TUPLE.
        **info collects all the key=value arguments into a DICT.
        Return a NEW dict with:
            "name"     -> name
            "scores"   -> the scores as a LIST (turn the tuple into a list)
            "average"  -> their average rounded to 2 decimals (0.0 if there are none)
        plus every key and value from info.
    ID: *scores mengumpulkan semua nilai posisi tambahan ke dalam TUPLE.
        **info mengumpulkan semua argumen key=value ke dalam DICT.
        Kembalikan dict BARU berisi:
            "name"     -> name
            "scores"   -> nilai-nilainya sebagai LIST (ubah tuple menjadi list)
            "average"  -> rata-ratanya, dibulatkan 2 desimal (0.0 kalau tidak ada nilai)
        ditambah setiap key dan value dari info.
    Examples / Contoh:
        student_record("Excell", 88, 79, 91, faculty="Vocational Studies", semester=1)
            -> {"name": "Excell", "scores": [88, 79, 91], "average": 86.0,
                "faculty": "Vocational Studies", "semester": 1}
        student_record("Budi Santoso", 72, 65)
            -> {"name": "Budi Santoso", "scores": [72, 65], "average": 68.5}
        student_record("Citra Lestari")
            -> {"name": "Citra Lestari", "scores": [], "average": 0.0}
    """
    pass


def save_course_report(source_path: Path, output_path: Path) -> dict:
    """
    Exercise 8 / Soal 8: Read a JSON file, write a JSON report.
    EN: source_path is a JSON file like courses.json:
            {"student": "Excell", ..., "courses": [{"name": "Algorithms",
             "credits": 3, "score": 88}, ...]}
        1. Open it with `with open(source_path)` and read it with json.load().
        2. Build this report dict:
               "student"        -> the student's name
               "total_credits"  -> the sum of all credits
               "best_course"    -> the NAME of the course with the highest score
                                   (max() with key=; on a tie, the first one)
               "grades"         -> a dict: course name -> letter grade
                                   (use score_to_grade)
        3. Write the report to output_path with json.dump(report, file, indent=2).
        4. Return the report dict.
        You can assume there is at least one course. Only use the two path
        parameters; never type a file name inside the function.
    ID: source_path adalah file JSON seperti courses.json (lihat di atas).
        1. Buka dengan `with open(source_path)` lalu baca dengan json.load().
        2. Buat dict laporan ini:
               "student"        -> nama mahasiswanya
               "total_credits"  -> jumlah semua SKS (credits)
               "best_course"    -> NAMA mata kuliah dengan nilai tertinggi
                                   (max() dengan key=; kalau sama, yang pertama)
               "grades"         -> dict: nama mata kuliah -> huruf mutu
                                   (pakai score_to_grade)
        3. Tulis laporan itu ke output_path dengan json.dump(report, file, indent=2).
        4. Kembalikan dict laporannya.
        Anggap saja selalu ada minimal satu mata kuliah. Pakai hanya kedua
        parameter path; jangan menulis nama file di dalam fungsi.
    Examples / Contoh:
        save_course_report(courses_file, HERE / "output_report.json")
            -> {"student": "Excell", "total_credits": 13, "best_course": "English",
                "grades": {"Algorithms": "A", "Discrete Mathematics": "B",
                           "English": "A", "Pancasila": "AB", "Calculus": "D"}}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def make_groups(names: list[str], size: int, seed: int) -> list[list[str]]:
    """
    Exercise 9 / Soal 9 (Challenge): Random study groups you can repeat.
    EN: Split the names into random groups of `size` people. The LAST group
        may be smaller. Do it in exactly this order, so the result can be
        checked:
            1. random.seed(seed)
            2. make a COPY of names with names[:] (the given list must not change)
            3. random.shuffle(the copy)
            4. cut the copy into groups with ONE list comprehension and slicing:
               copy[0:size], then copy[size:2 * size], and so on.
               Tip: range(0, len(copy), size) gives 0, size, 2 * size, ...
        The same seed gives the same groups every time. That is exactly why
        machine-learning code sets a seed before shuffling data.
    ID: Bagi nama-nama itu menjadi kelompok acak berisi `size` orang.
        Kelompok TERAKHIR boleh lebih kecil. Kerjakan persis dengan urutan
        ini, supaya hasilnya bisa dicek:
            1. random.seed(seed)
            2. buat SALINAN names dengan names[:] (list aslinya tidak boleh berubah)
            3. random.shuffle(salinannya)
            4. potong salinannya menjadi kelompok dengan SATU list comprehension
               dan slicing: copy[0:size], lalu copy[size:2 * size], dan seterusnya.
               Tips: range(0, len(copy), size) memberi 0, size, 2 * size, ...
        Seed yang sama selalu memberi kelompok yang sama. Persis karena itulah
        kode machine learning memasang seed sebelum mengacak data.
    Examples / Contoh:
        make_groups(["Ani", "Budi", "Citra", "Dimas", "Eka"], 2, 1)
            -> [["Citra", "Dimas"], ["Eka", "Ani"], ["Budi"]]
        make_groups(["Ani", "Budi", "Citra", "Dimas", "Eka"], 2, 7)
            -> [["Eka", "Ani"], ["Dimas", "Budi"], ["Citra"]]
    """
    pass


def deadline_report(tasks: dict[str, str], today: date) -> list[str]:
    """
    Exercise 10 / Soal 10 (Challenge): A deadline list with datetime.
    EN: tasks is a dict: task name -> due date as text "YYYY-MM-DD".
        today is a date object (the checker uses fixed dates, not date.today()).
        Return one line per task, sorted by due date (earliest first). Tasks
        with the same due date are sorted by name, A-Z. The lines look like:
            due date in the future:  "<task>: <n> days left (<dd/mm/yyyy>)"
            due date is today:       "<task>: due TODAY (<dd/mm/yyyy>)"
            due date has passed:     "<task>: OVERDUE by <n> days (<dd/mm/yyyy>)"
        n is always positive, and it is "1 day", not "1 days".
        Steps:
            1. Turn the text into a date: split("-"), int(), date(year, month, day).
            2. days left = (due - today).days   (negative when it has passed)
            3. Sort with sorted(..., key=lambda ...) and a tuple key (due date, name).
            4. Write the date as text with .strftime("%d/%m/%Y").
        Tip: unit = "day" if n == 1 else "days"
    ID: tasks adalah dict: nama tugas -> tanggal tenggat sebagai teks "YYYY-MM-DD".
        today adalah objek date (checker memakai tanggal tetap, bukan date.today()).
        Kembalikan satu baris per tugas, urut berdasarkan tanggal tenggat (paling
        awal di depan). Tugas dengan tanggal yang sama diurutkan berdasarkan
        nama, A-Z. Bentuk barisnya seperti di atas:
            tenggat masih nanti:     "<task>: <n> days left (<dd/mm/yyyy>)"
            tenggat hari ini:        "<task>: due TODAY (<dd/mm/yyyy>)"
            tenggat sudah lewat:     "<task>: OVERDUE by <n> days (<dd/mm/yyyy>)"
        n selalu positif, dan tulis "1 day", bukan "1 days".
        Langkah:
            1. Ubah teks menjadi date: split("-"), int(), date(year, month, day).
            2. sisa hari = (due - today).days   (negatif kalau sudah lewat)
            3. Urutkan dengan sorted(..., key=lambda ...) dan key tuple (tanggal, nama).
            4. Tulis tanggalnya sebagai teks dengan .strftime("%d/%m/%Y").
        Tips: unit = "day" if n == 1 else "days"
    Examples / Contoh:
        deadline_report({"Calculus homework": "2026-12-25",
                         "English quiz": "2026-12-16",
                         "Algorithms report": "2026-12-17",
                         "Pancasila essay": "2026-12-14"}, date(2026, 12, 16))
            -> ["Pancasila essay: OVERDUE by 2 days (14/12/2026)",
                "English quiz: due TODAY (16/12/2026)",
                "Algorithms report: 1 day left (17/12/2026)",
                "Calculus homework: 9 days left (25/12/2026)"]
    """
    pass


# ---------------------------------------------------------------------------
# CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
# ---------------------------------------------------------------------------
import ast
import ctypes
import faulthandler
import inspect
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
        _SECONDS[0] = max(0.2, seconds / 10)      # the next exercises may use the same endless function
        ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(thread), ctypes.py_object(_Endless))
        if not finished.wait(3):
            print(f"[FAIL] {title}")
            print("         it can't be stopped. Is there an input() in it, or a loop with a bare `except:`? / tidak bisa dihentikan. Apakah ada input(), atau loop dengan `except:` kosong?", flush=True)
            os._exit(1)

    _last_help(seconds + 1)
    threading.Thread(target=wait, daemon=True).start()
    return finished


def _body(func):
    """The code of a function after its docstring."""
    try:
        return inspect.getsource(func).split('"""')[-1]
    except (OSError, TypeError):
        return ""


def _is_todo(methods):
    for method in methods:
        if _body(method).strip() != "pass":
            return False
    return True


_COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _tools(func):
    """
    The tools a function really uses, read from its code with the ast module,
    so comments and text inside strings never count. The result can contain
    e.g. "zip", "key=", "lambda", "json.load", ".days", "x if c else y",
    "comprehension" and "nested comprehension" (those two only when the
    function has no for/while loop and no .append()).
    """
    try:
        tree = ast.parse(textwrap.dedent(inspect.getsource(func)))
    except (OSError, TypeError, SyntaxError):
        return set()
    found = set()
    has_loop = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            found.add(node.id)
        elif isinstance(node, ast.Attribute):
            found.add("." + node.attr)
            if isinstance(node.value, ast.Name):
                found.add(node.value.id + "." + node.attr)
        elif isinstance(node, ast.keyword) and node.arg is not None:
            found.add(node.arg + "=")
        elif isinstance(node, ast.Lambda):
            found.add("lambda")
        elif isinstance(node, ast.IfExp):
            found.add("x if c else y")
        elif isinstance(node, (ast.For, ast.While)):
            has_loop = True
        if isinstance(node, _COMPREHENSIONS):
            found.add("comprehension")
            for inner in ast.walk(node):
                if inner is not node and isinstance(inner, _COMPREHENSIONS):
                    found.add("nested comprehension")
    if has_loop or ".append" in found:
        found.discard("comprehension")
        found.discard("nested comprehension")
    return found


_RULE_TEXT = {
    "comprehension": "a comprehension (no for loop, no .append())",
    "nested comprehension": "a nested comprehension [[... for ...] for ...] (no for loop, no .append())",
    "x if c else y": "a conditional expression `x if condition else y`",
    "zip": "`zip()`",
    "score_to_grade": "`score_to_grade()`",
    "key=": "`key=`",
    "lambda": "`lambda`",
    "any": "`any()`",
    "all": "`all()`",
    "json.load": "`json.load()`",
    "json.dump": "`json.dump()`",
    "random.seed": "`random.seed()`",
    ".days": "`.days`",
    ".strftime": "`.strftime()`",
}


def _same(expected, got):
    if type(expected) == float or type(got) == float:
        if type(got) != int and type(got) != float:
            return False
        if type(expected) != int and type(expected) != float:
            return False
        return abs(expected - got) < 0.001
    if type(expected) == int and type(got) != int:
        return False
    return expected == got


def _label(func, args, kwargs):
    parts = []
    for arg in args:
        if isinstance(arg, Path):
            parts.append(repr(arg.name))
        else:
            parts.append(repr(arg))
    for key, value in kwargs.items():
        parts.append(f"{key}={value!r}")
    return f"{func.__name__}({', '.join(parts)})"


class _Tester:
    """Compares values right away and remembers the FIRST mismatch."""

    def __init__(self):
        self.problem = None

    def expect(self, label, expected, got):
        if self.problem is None and not _same(expected, got):
            self.problem = (label, repr(expected), repr(got))

    def call(self, expected, func, *args, **kwargs):
        """Calls func(*args, **kwargs) and compares the result with expected."""
        label = _label(func, args, kwargs)
        try:
            got = func(*args, **kwargs)
        except Exception as error:
            if self.problem is None:
                self.problem = (label, repr(expected), f"raised {type(error).__name__}: {error}{_line(error)}")
            return None
        self.expect(label, expected, got)
        return got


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


def _run(number, title, methods, test, rules=()):
    if _is_todo(methods):
        print(f"[TODO] Exercise {number:>2}: {title}")
        return 0
    tester, finished = _Tester(), _watch(f"Exercise {number:>2}: {title}")
    crash = None
    try:
        test(tester)
    except _Endless as error:
        crash = _TOO_LONG + _line(error)
    except Exception as error:
        crash = f"{type(error).__name__}: {error}{_line(error)}"
    finally:
        finished.set()
        faulthandler.cancel_dump_traceback_later()
    if tester.problem is not None:
        label, expected, got = tester.problem
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         check:    {label}")
        print(f"         expected: {expected}")
        print(f"         got:      {got}")
        if str(got) == "None" and str(expected) != "None":
            print("         Did you forget `return`? / Lupa `return`?")
        elif _packing(expected, got):
            print(f"         {_packing(expected, got)}")
        return 0
    if crash is not None:
        print(f"[FAIL] Exercise {number:>2}: {title}")
        print(f"         crashed:  {crash}")
        return 0
    for func, tool in rules:
        if tool not in _tools(func):
            print(f"[RULE] Exercise {number:>2}: {title} - correct, but {func.__name__} must use {_RULE_TEXT[tool]}")
            return 0
    print(f"[PASS] Exercise {number:>2}: {title}")
    return 1


def _write_json(path, data):
    with open(path, "w") as file:
        json.dump(data, file)


def _read_json(path):
    try:
        with open(path) as file:
            return json.load(file)
    except FileNotFoundError:
        return "(file not found)"
    except json.JSONDecodeError:
        return "(not valid JSON)"


def _uses_indent_2(path):
    try:
        with open(path) as file:
            text = file.read()
        return text.strip() == json.dumps(json.loads(text), indent=2)
    except (FileNotFoundError, json.JSONDecodeError):
        return False


def _test_passing_scores(t):
    t.call([88, 72, 95, 80], passing_scores, [88, 72, 95, 45, 80, 61])
    t.call([88, 95], passing_scores, [88, 72, 95, 45, 80, 61], 85)
    t.call([65, 66], passing_scores, [64, 65, 66])
    t.call([100, 0, 65], passing_scores, [100, 0, 65], 0)
    t.call([], passing_scores, [10, 20], 50)
    t.call([], passing_scores, [])


def _test_curve_scores(t):
    t.call([93, 77, 100, 50], curve_scores, [88, 72, 97, 45], 5)
    t.call([60, 99], curve_scores, [60, 99], 0)
    t.call([100, 100, 100], curve_scores, [95, 96, 100], 5)
    t.call([60, 100], curve_scores, [50, 90], 10)
    t.call([], curve_scores, [], 7)
    given = [80, 98]
    t.call([83, 100], curve_scores, given, 3)
    t.expect("the given list after curve_scores([80, 98], 3) (must not change)", [80, 98], given)


def _test_grade_book(t):
    t.call({"Ani": "A", "Budi": "BC", "Citra": "D"}, grade_book,
           ["Ani", "Budi", "Citra"], [88, 72, 64])
    t.call({"Dimas Pratama": "E", "Eka Putri": "AB"}, grade_book,
           ["Dimas Pratama", "Eka Putri"], [45, 80])
    t.call({"Excell": "A"}, grade_book, ["Excell"], [85])
    t.call({"Fajar": "B", "Gita": "C", "Hana": "D"}, grade_book,
           ["Fajar", "Gita", "Hana"], [75, 69, 50])
    t.call({}, grade_book, [], [])


def _test_grade_table(t):
    given = [[88, 92, 85, 90], [72, 65, 80, 78]]
    t.call([["A", "A", "A", "A"], ["BC", "C", "AB", "B"]], grade_table, given)
    t.expect("the given table after grade_table() (must not change)",
             [[88, 92, 85, 90], [72, 65, 80, 78]], given)
    t.call([["A", "D", "A", "A"]], grade_table, [[95, 58, 90, 88]])
    t.call([["E"], ["D"]], grade_table, [[45], [52]])
    t.call([[], ["BC", "AB"]], grade_table, [[], [70, 84]])
    t.call([], grade_table, [])


def _test_rank_students(t):
    given = [
        {"name": "Eka Putri", "average": 77.5},
        {"name": "Ani Wijaya", "average": 88.75},
        {"name": "Budi Santoso", "average": 77.5},
    ]
    t.call(["Ani Wijaya", "Budi Santoso", "Eka Putri"], rank_students, given)
    t.expect("the order of the given list after rank_students() (must not change)",
             ["Eka Putri", "Ani Wijaya", "Budi Santoso"], [student["name"] for student in given])
    t.call(["Excell", "Citra Lestari", "Fajar", "Dimas Pratama", "Gita"], rank_students, [
        {"name": "Gita", "average": 56.75},
        {"name": "Fajar", "average": 82.75},
        {"name": "Excell", "average": 86.5},
        {"name": "Dimas Pratama", "average": 56.75},
        {"name": "Citra Lestari", "average": 82.75},
    ])
    t.call(["Hana"], rank_students, [{"name": "Hana", "average": 70.0}])
    t.call([], rank_students, [])


def _test_semester_status(t):
    t.call("all passed", semester_status, [88, 72, 95])
    t.call("2 failed", semester_status, [88, 45, 61, 70])
    t.call("invalid", semester_status, [88, 105])
    t.call("invalid", semester_status, [-5, 90])
    t.call("no scores", semester_status, [])
    t.call("all passed", semester_status, [65])
    t.call("1 failed", semester_status, [64])
    t.call("3 failed", semester_status, [10, 20, 30])
    t.call("1 failed", semester_status, [100, 0])
    t.call("1 failed", semester_status, [65, 64])
    t.call("invalid", semester_status, [101, 90])


def _test_student_record(t):
    t.call({"name": "Excell", "scores": [88, 79, 91], "average": 86.0,
            "faculty": "Vocational Studies", "semester": 1},
           student_record, "Excell", 88, 79, 91, faculty="Vocational Studies", semester=1)
    t.call({"name": "Budi Santoso", "scores": [72, 65], "average": 68.5},
           student_record, "Budi Santoso", 72, 65)
    t.call({"name": "Citra Lestari", "scores": [], "average": 0.0},
           student_record, "Citra Lestari")
    t.call({"name": "Dimas Pratama", "scores": [45, 52, 60], "average": 52.33, "city": "Malang"},
           student_record, "Dimas Pratama", 45, 52, 60, city="Malang")
    t.call({"name": "Eka Putri", "scores": [], "average": 0.0, "city": "Sidoarjo", "semester": 3},
           student_record, "Eka Putri", city="Sidoarjo", semester=3)


def _test_course_report(t):
    report_out = HERE / "output_report.json"
    check_ani = HERE / "output_check_ani.json"
    check_budi = HERE / "output_check_budi.json"
    _write_json(check_ani, {"student": "Ani Wijaya", "campus": "UNAIR", "semester": 2, "courses": [
        {"name": "Algorithms", "credits": 3, "score": 92},
        {"name": "English", "credits": 2, "score": 92},
        {"name": "Pancasila", "credits": 2, "score": 70}]})
    _write_json(check_budi, {"student": "Budi Santoso", "campus": "UNAIR", "semester": 1, "courses": [
        {"name": "Calculus", "credits": 3, "score": 45},
        {"name": "Discrete Mathematics", "credits": 3, "score": 66}]})
    cases = [
        (courses_file, {"student": "Excell", "total_credits": 13, "best_course": "English",
                        "grades": {"Algorithms": "A", "Discrete Mathematics": "B", "English": "A",
                                   "Pancasila": "AB", "Calculus": "D"}}),
        (check_ani, {"student": "Ani Wijaya", "total_credits": 7, "best_course": "Algorithms",
                     "grades": {"Algorithms": "A", "English": "A", "Pancasila": "BC"}}),
        (check_budi, {"student": "Budi Santoso", "total_credits": 6, "best_course": "Discrete Mathematics",
                      "grades": {"Calculus": "E", "Discrete Mathematics": "C"}}),
    ]
    try:
        for source, expected in cases:
            report_out.unlink(missing_ok=True)
            t.call(expected, save_course_report, source, report_out)
            t.expect(f"content of output_report.json after reading {source.name}",
                     expected, _read_json(report_out))
            t.expect("output_report.json is written with indent=2", True, _uses_indent_2(report_out))
    finally:
        check_ani.unlink(missing_ok=True)
        check_budi.unlink(missing_ok=True)


def _test_make_groups(t):
    five = ["Ani", "Budi", "Citra", "Dimas", "Eka"]
    t.call([["Citra", "Dimas"], ["Eka", "Ani"], ["Budi"]], make_groups, five, 2, 1)
    t.expect("the given list after make_groups() (must not change)",
             ["Ani", "Budi", "Citra", "Dimas", "Eka"], five)
    t.call([["Eka", "Ani"], ["Dimas", "Budi"], ["Citra"]], make_groups, five, 2, 7)
    t.call([["Citra", "Dimas"], ["Eka", "Ani"], ["Budi"]], make_groups, five, 2, 1)
    t.call([["Eka", "Budi", "Dimas"], ["Excell", "Citra", "Ani"]], make_groups,
           ["Ani", "Budi", "Citra", "Dimas", "Eka", "Excell"], 3, 2026)
    t.call([["Maya", "Indra", "Gita"], ["Fajar", "Lina", "Hana"], ["Joko"]], make_groups,
           ["Fajar", "Gita", "Hana", "Indra", "Joko", "Lina", "Maya"], 3, 5)
    t.call([["Budi", "Ani"]], make_groups, ["Ani", "Budi"], 5, 3)
    t.call([], make_groups, [], 2, 1)


def _test_deadline_report(t):
    week = {"Calculus homework": "2026-12-25", "English quiz": "2026-12-16",
            "Algorithms report": "2026-12-17", "Pancasila essay": "2026-12-14"}
    t.call(["Pancasila essay: OVERDUE by 2 days (14/12/2026)",
            "English quiz: due TODAY (16/12/2026)",
            "Algorithms report: 1 day left (17/12/2026)",
            "Calculus homework: 9 days left (25/12/2026)"],
           deadline_report, week, date(2026, 12, 16))
    t.call(["Pancasila essay: OVERDUE by 6 days (14/12/2026)",
            "English quiz: OVERDUE by 4 days (16/12/2026)",
            "Algorithms report: OVERDUE by 3 days (17/12/2026)",
            "Calculus homework: 5 days left (25/12/2026)"],
           deadline_report, week, date(2026, 12, 20))
    t.call(["Algorithms project: 1 day left (30/12/2026)",
            "Discrete Mathematics quiz: 2 days left (31/12/2026)",
            "English presentation: 6 days left (04/01/2027)",
            "Pancasila essay: 6 days left (04/01/2027)"],
           deadline_report, {"Pancasila essay": "2027-01-04", "Discrete Mathematics quiz": "2026-12-31",
                             "English presentation": "2027-01-04", "Algorithms project": "2026-12-30"},
           date(2026, 12, 29))
    t.call(["Calculus quiz: OVERDUE by 1 day (30/11/2026)"],
           deadline_report, {"Calculus quiz": "2026-11-30"}, date(2026, 12, 1))
    t.call([], deadline_report, {}, date(2026, 12, 16))


if __name__ == "__main__":
    checks = [
        (1, "passing_scores", [passing_scores], _test_passing_scores,
         [(passing_scores, "comprehension")]),
        (2, "curve_scores", [curve_scores], _test_curve_scores,
         [(curve_scores, "comprehension"), (curve_scores, "x if c else y")]),
        (3, "grade_book", [grade_book], _test_grade_book,
         [(grade_book, "comprehension"), (grade_book, "zip"), (grade_book, "score_to_grade")]),
        (4, "grade_table", [grade_table], _test_grade_table,
         [(grade_table, "nested comprehension"), (grade_table, "score_to_grade")]),
        (5, "rank_students", [rank_students], _test_rank_students,
         [(rank_students, "key="), (rank_students, "lambda")]),
        (6, "semester_status", [semester_status], _test_semester_status,
         [(semester_status, "any"), (semester_status, "all")]),
        (7, "student_record", [student_record], _test_student_record, []),
        (8, "save_course_report", [save_course_report], _test_course_report,
         [(save_course_report, "json.load"), (save_course_report, "json.dump"),
          (save_course_report, "key=")]),
        (9, "make_groups (challenge)", [make_groups], _test_make_groups,
         [(make_groups, "random.seed"), (make_groups, "comprehension")]),
        (10, "deadline_report (challenge)", [deadline_report], _test_deadline_report,
         [(deadline_report, ".days"), (deadline_report, ".strftime"), (deadline_report, "key=")]),
    ]

    print("=" * 45)
    print("  Topic 12 - Intermediate Python Exercises")
    print("=" * 45)
    score = 0
    for number, title, methods, test, rules in checks:
        score += _run(number, title, methods, test, rules)
    print("=" * 45)
    print(f"  Score: {score} / {len(checks)}")
    if score == len(checks):
        print("  All exercises passed. Push it to GitHub!")
    print("=" * 45)
