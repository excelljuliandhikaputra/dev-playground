"""
Topic 49 - Many Things at Once Exercises (UNSOLVED)
Topik 49 - Latihan Banyak Hal Sekaligus (BELUM DIKERJAKAN)
==========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python concurrency_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
       "hangs" means: something waited forever, and the checker gave up.
    3. When all exercises pass:  python concurrency_exercises_solved.py --race
       One after the other, threads, asyncio: who is faster? The answer depends on the work.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python concurrency_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
       "hangs" artinya: ada yang menunggu selamanya, dan checker menyerah.
    3. Kalau semua soal sudah benar:  python concurrency_exercises_solved.py --race
       Satu per satu, thread, asyncio: siapa yang lebih cepat? Jawabannya tergantung pekerjaannya.

Rules / Aturan:
    - Only use plain Python and Topic 01-49 material. / Hanya pakai Python biasa dan materi Topik 01-49.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as concurrency_exercises_solved.py.
Simpan jawabanmu sebagai concurrency_exercises_solved.py.
"""

import asyncio
import heapq
import queue
import sys
import threading
import time
from collections import deque


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def waiting_times(jobs):
    """
    Exercise 1 / Soal 1: One cook, many orders.
    EN: jobs is a list of tuples (name, arrives, needs) in the order in which they arrive. There is one
        processor. It finishes every job before it takes the next one, always the one that has waited longest.
        Return a dict: name -> how long the job waited before it started.
    ID: jobs adalah list berisi tuple (nama, tiba, butuh) sesuai urutan kedatangannya. Hanya ada satu
        prosesor. Ia menyelesaikan setiap pekerjaan sebelum mengambil yang berikutnya, selalu yang paling lama
        menunggu. Kembalikan dict: nama -> berapa lama pekerjaan itu menunggu sebelum dimulai.
    Example / Contoh: waiting_times([("a", 0, 5), ("b", 1, 2), ("c", 20, 1)])   -> {"a": 0, "b": 4, "c": 0}
    """
    pass


def round_robin(jobs, turn):
    """
    Exercise 2 / Soal 2: Everybody gets a turn.
    EN: This is how your PC runs 200 programs on a few processors. jobs is a list of tuples (name, needs); all
        are there from the start, in this order. Every job may run for `turn` seconds at most, then it goes to
        the back of the line, unless it is finished (then the next one starts at once). Return a list of
        tuples (name, time) in the order in which the jobs finish.
    ID: Seperti inilah PC-mu menjalankan 200 program di beberapa prosesor. jobs adalah list berisi tuple
        (nama, butuh); semuanya sudah ada sejak awal, dengan urutan ini. Setiap pekerjaan boleh berjalan
        paling lama `turn` detik, lalu kembali ke belakang antrean, kecuali sudah selesai (maka yang
        berikutnya langsung mulai). Kembalikan list berisi tuple (nama, waktu) sesuai urutan selesainya.
    Example / Contoh: round_robin([("a", 5), ("b", 2)], 2)   -> [("b", 4), ("a", 7)]
    """
    pass


def together(functions):
    """
    Exercise 3 / Soal 3: Don't wait one after the other.
    EN: functions is a list of functions without parameters. Each one waits for something slow and returns a
        result. Start every function in its own thread, wait until all are finished, and return the list of
        results, in the order of `functions`.
    ID: functions adalah list berisi fungsi tanpa parameter. Masing-masing menunggu sesuatu yang lambat, lalu
        mengembalikan hasil. Jalankan setiap fungsi di thread-nya sendiri, tunggu sampai semuanya selesai,
        lalu kembalikan list hasilnya, sesuai urutan `functions`.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

class Account:
    """
    Exercise 4 / Soal 4: Two hands in one wallet.
    EN: account = Account(balance), with account.balance. Many threads use the same account at the same time,
        and it must always be right.
        account.deposit(amount)    adds the amount
        account.withdraw(amount)   takes the amount out and returns True, or changes nothing and returns False
                                   if there is not enough
        For both: if amount is not larger than 0, raise a ValueError. Afterwards, the account must still work.
    ID: account = Account(balance), dengan account.balance. Banyak thread memakai rekening yang sama pada saat
        bersamaan, dan hasilnya harus selalu benar.
        account.deposit(amount)    menambahkan jumlahnya
        account.withdraw(amount)   mengambil jumlahnya dan mengembalikan True, atau tidak mengubah apa pun dan
                                   mengembalikan False kalau tidak cukup
        Untuk keduanya: kalau amount tidak lebih besar dari 0, raise ValueError. Setelah itu, rekeningnya
        harus tetap bisa dipakai.
    """
    pass


def work_in_line(items, work, workers):
    """
    Exercise 5 / Soal 5: Four workers, one line.
    EN: 1000 downloads don't need 1000 threads. Put all items into a queue.Queue and start `workers` threads.
        Every thread takes an item, calls work(item), and takes the next one, until the queue is empty. Return
        the results in the order of `items`. Without the finished ThreadPoolExecutor.
    ID: 1000 unduhan tidak butuh 1000 thread. Masukkan semua item ke queue.Queue dan jalankan `workers`
        thread. Setiap thread mengambil satu item, memanggil work(item), lalu mengambil yang berikutnya,
        sampai antreannya kosong. Kembalikan hasilnya sesuai urutan `items`. Tanpa ThreadPoolExecutor yang
        sudah jadi.
    """
    pass


async def fetch_all(names, fetch):
    """
    Exercise 6 / Soal 6: One thread is enough.
    EN: fetch is an async function: `await fetch(name)` waits for a slow answer and returns it. Ask for all names at the same time, and return the list of
        answers in the order of `names`.
    ID: fetch adalah fungsi async: `await fetch(name)` menunggu jawaban yang lambat lalu mengembalikannya. Minta semua nama pada saat bersamaan, dan
        kembalikan list jawabannya sesuai urutan `names`.
    """
    pass


async def fetch_politely(names, fetch, limit):
    """
    Exercise 7 / Soal 7: Not all at the same door.
    EN: Like Exercise 6, but never more than `limit` calls of fetch may be running at the same time (many servers block you otherwise). As soon as one is
        finished, the next one starts.
    ID: Seperti Soal 6, tapi tidak pernah lebih dari `limit` panggilan fetch yang berjalan pada saat bersamaan (kalau tidak, banyak server akan
        memblokirmu). Begitu satu selesai, yang berikutnya mulai.
    """
    pass


def deadlock(waits):
    """
    Exercise 8 / Soal 8: Everybody waits for everybody.
    EN: waits is a dict: thread -> the thread it waits for. Threads that wait for nobody are not in the keys.
        If some threads wait for each other in a circle, they wait forever. Return the circle as a list: begin
        with the alphabetically first name IN the circle and follow the waiting. There is at most one circle.
        Without one, return [].
    ID: waits adalah dict: thread -> thread yang ditunggunya. Thread yang tidak menunggu siapa pun tidak ada
        di key-nya. Kalau beberapa thread saling menunggu dalam lingkaran, mereka menunggu selamanya.
        Kembalikan lingkarannya sebagai list: mulai dari nama yang secara alfabet paling awal DI DALAM
        lingkaran, lalu ikuti siapa menunggu siapa. Paling banyak ada satu lingkaran. Kalau tidak ada,
        kembalikan [].
    Example / Contoh: deadlock({"x": "b", "b": "c", "c": "a", "a": "b"})   -> ["a", "b", "c"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

async def fastest(names, fetch, seconds):
    """
    Exercise 9 / Soal 9 (Challenge): Ask three, take one.
    EN: The same file is on several servers. Ask all of them at the same time and return the first answer. Some servers fail: then `await fetch(name)` raises
        a ConnectionError, and you go on waiting for the others. Return None if all have failed, or if there is no answer after `seconds`
        seconds. In every case, cancel the calls that are still running before you return.
    ID: File yang sama ada di beberapa server. Minta ke semuanya pada saat bersamaan dan kembalikan jawaban pertama. Ada server yang gagal: `await
        fetch(name)` lalu menghasilkan ConnectionError, dan kamu tetap menunggu yang lain. Kembalikan None kalau semuanya gagal, atau kalau belum
        ada jawaban setelah `seconds` detik. Apa pun hasilnya, batalkan panggilan yang masih berjalan sebelum return.
    """
    pass


def run_tasks(tasks):
    """
    Exercise 10 / Soal 10 (Challenge): Build your own asyncio.
    EN: tasks is a dict: name -> generator. A generator works until its next `yield seconds`, which means
        "wake me up in so many seconds". Nobody really sleeps: you have a clock that starts at 0 and jumps to
        the time of the next wake-up. In the beginning, all wake up at 0, in the order of the dict. If two
        wake up at the same time, the one that went to sleep earlier comes first. Return a list of tuples
        (time, name) in the order in which the tasks finish.
    ID: tasks adalah dict: nama -> generator. Sebuah generator bekerja sampai `yield seconds` berikutnya, yang
        berarti "bangunkan aku sekian detik lagi". Tidak ada yang benar-benar tidur: kamu punya jam yang mulai
        dari 0 dan melompat ke waktu bangun berikutnya. Di awal, semua bangun pada waktu 0, sesuai urutan
        dict. Kalau dua bangun pada waktu yang sama, yang lebih dulu tidur didahulukan. Kembalikan list berisi
        tuple (waktu, nama) sesuai urutan selesainya.
    """
    pass


# ---------------------------------------------------------------------------
# THE RACE (finished) / PERLOMBAAN (sudah jadi)
# EN/ID: python concurrency_exercises_solved.py --race
# ---------------------------------------------------------------------------

def race():
    def download(name):
        time.sleep(0.2)
        return name

    async def async_download(name):
        await asyncio.sleep(0.2)
        return name

    def calculate(name):
        return sum(number * number for number in range(1_500_000))

    def measure(text, function):
        start = time.perf_counter()
        function()
        print(f"  {text:<34}{time.perf_counter() - start:>6.2f} seconds")

    names = list(range(10))
    print("10 downloads: the program mostly WAITS / programnya kebanyakan MENUNGGU")
    measure("one after the other", lambda: [download(name) for name in names])
    measure("work_in_line, 4 workers", lambda: work_in_line(names, download, 4))
    measure("together, 10 threads", lambda: together([lambda name=name: download(name) for name in names]))
    measure("fetch_politely, limit 4", lambda: asyncio.run(fetch_politely(names, async_download, 4)))
    measure("fetch_all", lambda: asyncio.run(fetch_all(names, async_download)))
    print("\n10 calculations: the program WORKS / programnya BEKERJA")
    measure("one after the other", lambda: [calculate(name) for name in names])
    measure("together, 10 threads", lambda: together([lambda name=name: calculate(name) for name in names]))
    print("\nThreads help with waiting, not with calculating. The lesson explains why (section 9).")
    print("Thread membantu saat menunggu, bukan saat menghitung. Materi bagian 9 menjelaskan alasannya.")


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

import ctypes
import os
import random

_HUNG = []


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _limited(t, label, func, seconds=4):
    """Run func in a thread of its own, so that an answer that waits forever can't stop the checker."""
    t.current, box = label, {}

    def run():
        try:
            box["result"] = func()
        except Exception as error:
            box["error"] = error

    thread = threading.Thread(target=run, daemon=True)
    start = time.perf_counter()
    thread.start()
    thread.join(seconds)
    if thread.is_alive():
        _HUNG.append(label)
        # EN: stops an endless loop, so that it doesn't slow down the next exercises / ID: menghentikan loop
        #     tanpa akhir
        ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(thread.ident), ctypes.py_object(SystemExit))
        raise RuntimeError(f"it hangs: not finished after {seconds} seconds. Does something wait forever?")
    if "error" in box:
        raise box["error"]
    return box["result"], time.perf_counter() - start


def _test_waiting(t):
    rng = random.Random(1)
    plans = [[("a", 0, 5), ("b", 1, 2), ("c", 20, 1)], [], [("a", 3, 2)], [("a", 0, 2), ("b", 2, 2), ("c", 2, 1)]]
    for _ in range(5):
        plans.append([(f"job{number}", arrives, rng.randint(1, 6)) for number, arrives in enumerate(sorted(rng.randint(0, 25) for _ in range(7)))])
    for jobs in plans:
        busy, expected = set(), {}
        for name, arrives, needs in jobs:
            start = max([arrives, *(second + 1 for second in busy)])
            busy |= set(range(start, start + needs))
            expected[name] = start - arrives
        t.case(f"waiting_times({jobs})", waiting_times, (jobs,), expected)


def _test_robin(t):
    rng = random.Random(2)
    plans = [([("a", 5), ("b", 2)], 2), ([], 3), ([("a", 4), ("b", 4)], 4), ([("a", 6), ("b", 1), ("c", 3)], 1), ([("a", 9)], 2)]
    plans += [([(f"job{number}", rng.randint(1, 12)) for number in range(5)], rng.randint(1, 5)) for _ in range(5)]
    for jobs, turn in plans:
        left, clock, expected = [list(job) for job in jobs], 0, []
        while left:
            job = left.pop(0)
            for _ in range(turn):
                if job[1]:
                    job[1], clock = job[1] - 1, clock + 1
            if job[1]:
                left.append(job)
            else:
                expected.append((job[0], clock))
        t.case(f"round_robin({jobs}, {turn})", round_robin, (jobs, turn), expected)


def _test_together(t):
    def slow(value, seconds):
        def job():
            seen.add(threading.get_ident())
            time.sleep(seconds)
            return value
        return job
    for waits in ([0.12, 0.02, 0.07], [0.1] * 12, [], [0.01]):
        seen, label = set(), f"together({len(waits)} functions that wait {waits[:4]} seconds)"
        got, seconds = _limited(t, label, lambda: together([slow(number * 10, wait) for number, wait in enumerate(waits)]))
        _show(t, label, [number * 10 for number in range(len(waits))], got)
        t.ok(label, len(seen) == len(waits), f"expected {len(waits)} different threads, got {len(seen)}")
        t.ok(label, seconds < max(waits, default=0) + 0.25, f"needs {seconds:.2f} seconds. The functions must wait at the same time")


class _Slow(int):
    """A number that is so slow that another thread always comes in between."""


def _slowly(name):
    def method(self, other):
        time.sleep(0.003)
        result = getattr(int, name)(self, int(other))
        return result if isinstance(result, bool) else _Slow(result)
    return method


for _name in ("__add__", "__radd__", "__sub__", "__rsub__", "__lt__", "__le__", "__gt__", "__ge__"):
    setattr(_Slow, _name, _slowly(_name))


def _test_account(t):
    account = Account(100)
    for label, func, expected in (("deposit(50)", lambda: account.deposit(50), None), ("withdraw(200)", lambda: account.withdraw(200), False), ("withdraw(150)", lambda: account.withdraw(150), True), ("withdraw(1)", lambda: account.withdraw(1), False)):
        got, _ = _limited(t, f"Account(100), then {label}", func)
        if expected is not None:
            _show(t, t.current, expected, got)
    _show(t, "the balance at the end", 0, account.balance)
    for name in ("deposit", "withdraw"):
        for amount in (0, -5):
            try:
                _limited(t, f"{name}({amount})", lambda: getattr(account, name)(amount))
                t.ok(t.current, False, "expected a ValueError")
            except ValueError:
                pass
    for amount in (6, 1):
        _limited(t, f"deposit({amount}) after the ValueErrors", lambda: account.deposit(amount))
    _show(t, "the balance after the ValueErrors, deposit(6) and deposit(1)", 7, account.balance)
    for start, plan, balance, successes in ((100, [("withdraw", 30)] * 8, 10, 3), (0, [("deposit", 5)] * 10, 50, 0), (60, [("withdraw", 10), ("deposit", 10)] * 5, 60, 5)):
        if t.problem:
            return
        shared, answers = Account(_Slow(start)), []

        def everybody():
            threads = [threading.Thread(target=lambda name=name, amount=amount: answers.append(getattr(shared, name)(amount)), daemon=True) for name, amount in plan]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
        label = f"Account({start}), and {len(plan)} threads at the same time: {plan[:2]}..."
        _limited(t, label, everybody)
        t.ok(label, answers.count(True) == successes, f"expected {successes} times True, got {answers.count(True)}. Between your check and your change, another thread came in")
        t.ok(label, int(shared.balance) == balance, f"expected the balance {balance}, got {int(shared.balance)}. Another thread changed it in between")


def _test_line(t):
    lock = threading.Lock()
    for count, workers in ((9, 3), (5, 1), (2, 6), (0, 2), (12, 4)):
        now, most, calls = [0], [0], []

        def work(item):
            with lock:
                now[0] += 1
                most[0] = max(most[0], now[0])
                calls.append(item)
            time.sleep(0.03 if item % 2 else 0.05)
            with lock:
                now[0] -= 1
            return item * item
        items = list(range(count))
        label = f"work_in_line({items}, work, {workers})"
        got, seconds = _limited(t, label, lambda: work_in_line(items, work, workers))
        _show(t, label, [item * item for item in items], got)
        t.ok(label, sorted(calls) == items, f"work must be called once for every item, but it was called for {sorted(calls)}")
        t.ok(label, most[0] == min(count, workers), f"expected {min(count, workers)} calls at the same time, got {most[0]}")


def _fetcher(waits, broken=()):
    log = {"now": 0, "most": 0, "started": [], "finished": [], "cancelled": []}

    async def fetch(name):
        log["started"].append(name)
        log["now"] += 1
        log["most"] = max(log["most"], log["now"])
        try:
            await asyncio.sleep(waits[name])
        except asyncio.CancelledError:
            log["cancelled"].append(name)
            raise
        finally:
            log["now"] -= 1
        if name in broken:
            raise ConnectionError(name)
        log["finished"].append(name)
        return name.upper()
    return fetch, log


async def _later(coroutine, log):
    """Wait for the answer, give cancelled calls a moment to stop, and note them BEFORE asyncio.run cancels the rest."""
    result = await coroutine
    await asyncio.sleep(0.02)
    return result, sorted(log["cancelled"])


def _test_all(t):
    for waits in ({"a": 0.1, "b": 0.02, "c": 0.06}, {}, {f"page{number}": 0.05 for number in range(30)}):
        fetch, log = _fetcher(waits)
        label = f"fetch_all({str(list(waits))[:50]}, fetch)"
        got, _ = _limited(t, label, lambda: asyncio.run(fetch_all(list(waits), fetch)))
        _show(t, label, [name.upper() for name in waits], got)
        t.ok(label, log["most"] == len(waits), f"expected all {len(waits)} calls at the same time, got {log['most']}")


def _test_politely(t):
    for count, limit in ((8, 3), (3, 5), (4, 1), (0, 2)):
        waits = {f"page{number}": 0.02 + 0.02 * (number % 2) for number in range(count)}
        waits |= {"page0": 0.12} if count == 8 else {}
        fetch, log = _fetcher(waits)
        label = f"fetch_politely({count} names, fetch, {limit})"
        got, seconds = _limited(t, label, lambda: asyncio.run(fetch_politely(list(waits), fetch, limit)))
        _show(t, label, [name.upper() for name in waits], got)
        t.ok(label, log["most"] == min(count, limit), f"expected {min(count, limit)} calls at the same time, got {log['most']}")
        if count == 8:
            t.ok(label, log["finished"][-1] == "page0" or log["finished"].index("page0") > 4, "page0 is slow. While it is running, the others must go on, not wait for it")


def _test_deadlock(t):
    for waits, expected in (({"x": "b", "b": "c", "c": "a", "a": "b"}, ["a", "b", "c"]), ({}, []), ({"a": "b", "b": "c"}, []), ({"a": "a"}, ["a"]), ({"b": "a", "a": "b"}, ["a", "b"]),
                            ({"a": "b", "b": "z", "z": "m", "m": "z"}, ["m", "z"]), ({"a": "k", "c": "a", "q": "r", "r": "p", "p": "q"}, ["p", "q", "r"])):
        t.current = f"deadlock({waits})"
        got, _ = _limited(t, t.current, lambda: deadlock(dict(waits)))
        _show(t, t.current, expected, got)


def _test_fastest(t):
    cases = [({"a": 0.3, "b": 0.03, "c": 0.3}, (), 1, "B", ["a", "c"]), ({"a": 0.01, "b": 0.08, "c": 0.4}, ("a",), 1, "B", ["c"]), ({"a": 0.01, "b": 0.03}, ("a", "b"), 1, None, []),
             ({"a": 0.5, "b": 0.6}, (), 0.05, None, ["a", "b"]), ({"a": 0.01, "b": 0.6}, ("a",), 0.06, None, ["b"]), ({}, (), 1, None, []), ({"a": 0.02}, (), 1, "A", [])]
    for waits, broken, limit, expected, cancelled in cases:
        fetch, log = _fetcher(waits, broken)
        label = f"fastest({waits}, fetch, {limit})" + (f"   ({', '.join(broken)} fail)" if broken else "")
        (got, stopped), seconds = _limited(t, label, lambda: asyncio.run(_later(fastest(list(waits), fetch, limit), log)))
        _show(t, label, expected, got)
        t.ok(label, sorted(log["started"]) == sorted(waits), f"expected calls for {sorted(waits)}, got {sorted(log['started'])}")
        t.ok(label, seconds < 0.28, f"needs {seconds:.2f} seconds. Return as soon as the result is clear")
        t.ok(label, stopped == cancelled, f"expected that {cancelled} are cancelled, got {stopped}")


def _test_tasks(t):
    rng = random.Random(3)
    plans = [{"tea": [3], "rice": [1, 1], "egg": []}, {}, {"a": [2], "b": [1, 1], "c": [2]}, {"slow": [0, 0, 0], "fast": [0]}, {"z": [5], "a": [5]}]
    plans += [{name: [rng.randint(0, 3) for _ in range(rng.randint(0, 4))] for name in "dacb"} for _ in range(5)]
    for plan in plans:
        def task(name, naps, log):
            for nap in naps:
                log.append(name)
                yield nap
            log.append(name)
        steps, wakes, expected, order = [], [[0, name, list(naps)] for name, naps in plan.items()], [], []
        while wakes:
            soonest = min(wakes, key=lambda wake: wake[0])
            wakes.remove(soonest)
            order.append(soonest[1])
            if soonest[2]:
                wakes.append([soonest[0] + soonest[2][0], soonest[1], soonest[2][1:]])
            else:
                expected.append((soonest[0], soonest[1]))
        label = f"run_tasks: {plan}   (name: its naps)"
        got, _ = _limited(t, label, lambda: run_tasks({name: task(name, naps, steps) for name, naps in plan.items()}))
        _show(t, label, expected, got)
        _show(t, label + ": who worked when", order, steps)


if __name__ == "__main__":
    if "--race" in sys.argv:
        race()
        raise SystemExit
    _check_all("Topic 49", [
        (waiting_times, _test_waiting, (), ()),
        (round_robin, _test_robin, (), ()),
        (together, _test_together, (), ("ThreadPoolExecutor",)),
        (Account, _test_account, (), ()),
        (work_in_line, _test_line, (), ("ThreadPoolExecutor", "ThreadPool")),
        (fetch_all, _test_all, (), ()),
        (fetch_politely, _test_politely, (), ()),
        (deadlock, _test_deadlock, (), ()),
        (fastest, _test_fastest, (), ()),
        (run_tasks, _test_tasks, (), ()),
    ])
    if _HUNG:
        sys.stdout.flush()
        os._exit(1)      # EN: threads that wait forever would keep the program alive / ID: thread yang menunggu selamanya membuat program tidak berhenti
