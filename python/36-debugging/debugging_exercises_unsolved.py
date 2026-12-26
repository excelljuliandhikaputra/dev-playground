"""
Topic 36 - Debugging Exercises (UNSOLVED)
Topik 36 - Latihan Debugging (BELUM DIKERJAKAN)
===============================================
EN - These functions are already written, but every one is BROKEN. Repair them.
    1. Read what the function should do, and the complaint of a user.
    2. Run:  python debugging_exercises_unsolved.py
       [FAIL] = still broken, [PASS] = repaired
    3. Find the cause BEFORE you change something: read the error, or put print(f"{x=}") in the function.
    4. Change as little as possible: one to three lines are enough for every exercise except the last one.
ID - Fungsi-fungsi ini sudah ditulis, tapi semuanya RUSAK. Perbaikilah.
    1. Baca apa yang harus dilakukan fungsinya, dan keluhan penggunanya.
    2. Jalankan:  python debugging_exercises_unsolved.py
       [FAIL] = masih rusak, [PASS] = sudah benar
    3. Temukan penyebabnya SEBELUM mengubah sesuatu: baca error-nya, atau taruh print(f"{x=}") di fungsinya.
    4. Ubah sesedikit mungkin: satu sampai tiga baris cukup untuk setiap soal, kecuali yang terakhir.

To try one function yourself / Untuk mencoba satu fungsi sendiri:
    python -i debugging_exercises_unsolved.py
    >>> total_price(["12000", "5000"])
    >>> exit()

Rules / Aturan:
    - Only use Topic 01-11 and 36 material. Exercises 9 and 10 also need Topic 12 (comprehension, lambda).
      Hanya pakai materi Topik 01-11 dan 36. Soal 9 dan 10 juga butuh Topik 12 (comprehension, lambda).
    - Don't rename anything and don't edit the checker. / Jangan ganti nama apa pun dan jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as debugging_exercises_solved.py.
Simpan jawabanmu sebagai debugging_exercises_solved.py.
"""


# ---------------------------------------------------------------------------
# LEVEL 1 - THE PROGRAM CRASHES / PROGRAMNYA CRASH
# ---------------------------------------------------------------------------

def total_price(prices):
    """
    Exercise 1 / Soal 1: The cash register.
    EN: prices is a list of texts from input(). Return the sum as an int. An empty list -> 0.
        Complaint: "It stops at the first price."
    ID: prices adalah list berisi teks dari input(). Kembalikan jumlahnya sebagai int. List kosong -> 0.
        Keluhan: "Programnya berhenti di harga pertama."
    Example / Contoh:
        total_price(["12000", "5000"])   -> 17000
    """
    total = 0
    for price in prices:
        total = total + price
    return total


def increases(marks):
    """
    Exercise 2 / Soal 2: Better than last time?
    EN: Count how often a mark is higher than the mark before it.
        Complaint: "It crashes with every list, even a list with one mark."
    ID: Hitung berapa kali sebuah nilai lebih tinggi dari nilai sebelumnya.
        Keluhan: "Selalu crash, bahkan untuk list berisi satu nilai."
    Example / Contoh:
        increases([70, 80, 75, 90])   -> 2
    """
    count = 0
    for i in range(len(marks)):
        if marks[i + 1] > marks[i]:
            count += 1
    return count


def phone_line(contacts, name):
    """
    Exercise 3 / Soal 3: The contact list.
    EN: contacts is a dict name -> phone number. Return "name: number", or "name: -" for an unknown name.
        Spaces around the name don't matter.
        Complaint: "It works for Ani, but not for Budi. And Budi is NOT in my list, that should be fine!"
    ID: contacts adalah dict nama -> nomor telepon. Kembalikan "nama: nomor", atau "nama: -" untuk nama yang tidak
        dikenal. Spasi di sekitar nama tidak berpengaruh.
        Keluhan: "Untuk Ani bisa, untuk Budi tidak. Budi memang TIDAK ada di daftarku, harusnya tidak apa-apa!"
    Examples / Contoh:
        phone_line({"Ani": "0812"}, " Ani ")   -> 'Ani: 0812'
        phone_line({"Ani": "0812"}, "Budi")    -> 'Budi: -'
    """
    name = name.strip()
    number = contacts[name]
    if number == "":
        number = "-"
    return f"{name}: {number}"


# ---------------------------------------------------------------------------
# LEVEL 2 - NO ERROR, BUT A WRONG ANSWER / TIDAK ADA ERROR, TAPI JAWABANNYA SALAH
# ---------------------------------------------------------------------------

def count_passing(marks):
    """
    Exercise 4 / Soal 4: How many passed?
    EN: Count the marks of 60 or more.
        Complaint: "The answer is always 0 or 1, for a class of 40!"
    ID: Hitung nilai yang 60 atau lebih.
        Keluhan: "Jawabannya selalu 0 atau 1, padahal kelasnya 40 orang!"
    Example / Contoh:
        count_passing([80, 55, 60, 90])   -> 3
    """
    for mark in marks:
        count = 0
        if mark >= 60:
            count += 1
    return count


def warmest(temperatures):
    """
    Exercise 5 / Soal 5: The freezer.
    EN: Return the highest temperature. The list has at least one number.
        Complaint: "Fine in Surabaya, but my freezer shows 0 degrees all the time."
    ID: Kembalikan suhu tertinggi. List-nya berisi minimal satu angka.
        Keluhan: "Di Surabaya benar, tapi freezer-ku selalu menunjukkan 0 derajat."
    Example / Contoh:
        warmest([-12, -5, -20])   -> -5
    """
    highest = 0
    for temperature in temperatures:
        if temperature > highest:
            highest = temperature
    return highest


def all_filled(answers):
    """
    Exercise 6 / Soal 6: Is the form complete?
    EN: Return True if no answer is empty (only spaces also counts as empty), otherwise False. An empty list -> True.
        Complaint: "It says the form is complete, but question 2 is empty."
    ID: Kembalikan True kalau tidak ada jawaban yang kosong (hanya spasi juga dihitung kosong), selain itu False.
        List kosong -> True.
        Keluhan: "Katanya formulirnya lengkap, padahal pertanyaan 2 kosong."
    Example / Contoh:
        all_filled(["Ani", "", "Surabaya"])   -> False
    """
    for answer in answers:
        if answer.strip() == "":
            return False
        return True


def without_failing(marks):
    """
    Exercise 7 / Soal 7: Only the good news.
    EN: Return a NEW list without the marks below 60. The list you receive must stay the same.
        Complaint: "One bad mark is still there. And my original list is ruined!"
    ID: Kembalikan list BARU tanpa nilai di bawah 60. List yang kamu terima tidak boleh berubah.
        Keluhan: "Masih ada satu nilai jelek. Dan list asliku jadi rusak!"
    Example / Contoh:
        without_failing([80, 40, 50, 90])   -> [80, 90]
    """
    for mark in marks:
        if mark < 60:
            marks.remove(mark)
    return marks


def new_student(name, marks=[]):
    """
    Exercise 8 / Soal 8: The shared list.
    EN: Return {"name": name, "marks": a list}. Without marks, every student starts with an own empty list.
        (You may change the line with `def`, too.)
        Complaint: "I gave Ani a 90, and now Budi has it as well!"
    ID: Kembalikan {"name": name, "marks": sebuah list}. Tanpa marks, setiap mahasiswa mulai dengan list kosongnya
        sendiri. (Baris `def` juga boleh diubah.)
        Keluhan: "Aku memberi Ani nilai 90, dan sekarang Budi juga punya!"
    Example / Contoh:
        ani = new_student("Ani")
        ani["marks"].append(90)
        new_student("Budi")   -> {'name': 'Budi', 'marks': []}
    """
    return {"name": name, "marks": marks}


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def seat_map(rows, columns, taken):
    """
    Exercise 9 / Soal 9 (Challenge): The cinema.
    EN: Return a table (a list of lists) with "." for a free seat and "X" for a taken one. taken is a list of
        (row, column), both start at 1.
        Complaint: "I book one seat, and the whole column is full."
    ID: Kembalikan tabel (list berisi list) dengan "." untuk kursi kosong dan "X" untuk yang terisi. taken adalah
        list berisi (baris, kolom), keduanya dimulai dari 1.
        Keluhan: "Aku memesan satu kursi, dan satu kolom penuh semua."
    Example / Contoh:
        seat_map(2, 3, [(1, 2)])   -> [['.', 'X', '.'], ['.', '.', '.']]
    """
    seats = [["."] * columns] * rows
    for row, column in taken:
        seats[row][column - 1] = "X"
    return seats


def ranking(text):
    """
    Exercise 10 / Soal 10 (Challenge): Three bugs in one function.
    EN: text has one line per student: "name:mark". Empty lines and spaces around the name and the mark don't matter.
        Return a list of (name, mark as int), the highest mark first. On a tie: alphabetical order.
        Complaint: "It crashes with my file. And in the file that works, Ani with 100 points is last!"
    ID: text berisi satu baris per mahasiswa: "nama:nilai". Baris kosong dan spasi di sekitar nama dan nilai tidak
        berpengaruh. Kembalikan list berisi (nama, nilai sebagai int), nilai tertinggi lebih dulu. Kalau seri:
        urutan abjad.
        Keluhan: "Dengan file-ku programnya crash. Dan di file yang bisa, Ani dengan 100 poin ada di urutan terakhir!"
    Example / Contoh:
        ranking("Budi: 90\\nAni:100\\n\\nCitra:90\\n")   -> [('Ani', 100), ('Budi', 90), ('Citra', 90)]
    """
    students = []
    for line in text.split("\n"):
        name, mark = line.split(":")
        students.append((name, mark))
    students.sort(key=lambda student: student[1], reverse=True)
    return students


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


def _test_new(t):
    label = 'ani = new_student("Ani"), ani["marks"].append(90), then new_student("Budi")'
    first = t.call(label, new_student, "Ani")
    t.ok(label, isinstance(first, dict) and isinstance(first.get("marks"), list), f"new_student('Ani') should have a list as marks, got {first!r}")
    if t.problem is None:
        first["marks"].append(90)
        t.case(label, new_student, ("Budi",), {"name": "Budi", "marks": []})
        t.case("new_student('Citra', [70, 80])", new_student, ("Citra", [70, 80]), {"name": "Citra", "marks": [70, 80]})


if __name__ == "__main__":
    _check_all("Topic 36 - Debugging Exercises", [
        (total_price, _cases(total_price, "total_price", [((["12000", "5000"],), 17000), (([" 700 "],), 700), (([],), 0)]), (), ()),
        (increases, _cases(increases, "increases", [(([70, 80, 75, 90],), 2), (([70],), 0), (([],), 0), (([50, 50, 60, 61],), 2), (([9, 5, 1],), 0), (([1, 2],), 1)]), (), ()),
        (phone_line, _cases(phone_line, "phone_line", [(({"Ani": "0812"}, " Ani "), "Ani: 0812"), (({"Ani": "0812"}, "Budi"), "Budi: -"), (({}, "Ani"), "Ani: -"), (({"Ani": "1", "Budi": "2"}, "Budi"), "Budi: 2")]), (), ()),
        (count_passing, _cases(count_passing, "count_passing", [(([80, 55, 60, 90],), 3), (([10, 20],), 0), (([],), 0), (([90, 90, 59],), 2)]), (), ()),
        (warmest, _cases(warmest, "warmest", [(([-12, -5, -20],), -5), (([30, 33, 31],), 33), (([-1],), -1), (([0, -3],), 0), (([-9, -8, -7],), -7)]), (), ()),
        (all_filled, _cases(all_filled, "all_filled", [((["Ani", "", "Surabaya"],), False), ((["Ani", "Surabaya"],), True), (([],), True), ((["a", "b", "  "],), False), (([""],), False)]), (), ()),
        (without_failing, _cases(without_failing, "without_failing", [(([80, 40, 50, 90],), [80, 90]), (([10, 20, 30],), []), (([60, 59],), [60]), (([],), []), (([90, 70],), [90, 70])]), (), ()),
        (new_student, _test_new, (), ()),
        (seat_map, _cases(seat_map, "seat_map", [((2, 3, [(1, 2)]), [[".", "X", "."], [".", ".", "."]]), ((3, 2, [(3, 1), (1, 2)]), [[".", "X"], [".", "."], ["X", "."]]), ((2, 2, []), [[".", "."], [".", "."]])]), (), ()),
        (ranking, _cases(ranking, "ranking", [(("Budi: 90\nAni:100\n\nCitra:90\n",), [("Ani", 100), ("Budi", 90), ("Citra", 90)]), ((" Zaki :70\nAdi:70",), [("Adi", 70), ("Zaki", 70)]), (("  \nDewi:65\n   ",), [("Dewi", 65)]), (("\n",), []), (("A:9\nB:10\nC:8",), [("B", 10), ("A", 9), ("C", 8)])]), (), ()),
    ])
