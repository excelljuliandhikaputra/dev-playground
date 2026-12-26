"""
Checkpoint 8 - Networks, Threads & Languages (UNSOLVED)
Checkpoint 8 - Jaringan, Thread & Bahasa (BELUM DIKERJAKAN)
===========================================================
EN - This is an exam for yourself:
    - 90 minutes, 6 tasks, topics 48-50 mixed. The task doesn't say which topic it needs.
    - You may open the *_basics.py files. Don't open your old answers, and there is no HINTS.md.
    - Run:  python checkpoint_8_unsolved.py
      "it hangs" means: something waits forever. Fix this first.
      Afterwards, README.md tells you what to repeat for every task you missed.
ID - Ini ujian untuk dirimu sendiri:
    - 90 menit, 6 soal, campuran topik 48-50. Soalnya tidak menyebutkan topik mana yang dibutuhkan.
    - Boleh membuka file *_basics.py. Jangan membuka jawaban lama, dan tidak ada HINTS.md.
    - Jalankan:  python checkpoint_8_unsolved.py
      "it hangs" artinya: ada yang menunggu selamanya. Perbaiki ini dulu.
      Setelah itu, README.md memberi tahu apa yang perlu diulang untuk setiap soal yang gagal.

Rules / Aturan:
    - Never change the data you receive (only Task 4 does). No hardcoding. Don't edit the checker.
      Jangan ubah data yang kamu terima (kecuali di Soal 4). Jangan hardcode. Jangan ubah checker.
    - You need Python 3.11 or newer. / Kamu butuh Python 3.11 atau lebih baru.
Save your answers as checkpoint_8_solved.py. / Simpan jawabanmu sebagai checkpoint_8_solved.py.
"""

import asyncio
import hmac
import re
import threading


def smallest_network(addresses):
    """
    Task 1 / Soal 1
    EN: addresses is a list with at least one IP address. Return the smallest network that contains all of them, as
        text: the first address of the network, a slash, and the number of network bits (0 to 32). Don't use the
        module ipaddress.
    ID: addresses adalah list berisi minimal satu alamat IP. Kembalikan jaringan terkecil yang berisi
        semuanya, sebagai teks: alamat pertama jaringannya, garis miring, dan jumlah bit jaringannya (0 sampai
        32). Jangan memakai modul ipaddress.
    Example / Contoh: smallest_network(["192.168.1.5", "192.168.1.9"])   -> "192.168.1.0/28"
    """
    pass


class MessageReader:
    """
    Task 2 / Soal 2
    EN: A chat sends every message like this: 2 bytes with the length ("big": how many BYTES follow), then the message
        as UTF-8. The network cuts the bytes wherever it wants.
            reader = MessageReader()
            reader.feed(data)     data: the next bytes. Returns the list of messages (str) that are complete now
    ID: Sebuah chat mengirim setiap pesan seperti ini: 2 byte berisi panjangnya ("big": berapa BYTE yang
        mengikuti), lalu pesannya sebagai UTF-8. Jaringan memotong byte-nya di mana saja. feed(data) menerima
        byte berikutnya dan mengembalikan list pesan (str) yang sekarang sudah lengkap.
    Example / Contoh: feed(b"\\x00\\x02hi\\x00\\x03y")   -> ["hi"],   then / lalu feed(b"es")   -> ["yes"]
    """
    pass


async def fetch_stubborn(names, fetch, tries):
    """
    Task 3 / Soal 3
    EN: `await fetch(name)` returns an answer, or raises a ConnectionError. Ask for all names at the same time. If one
        fails, ask for this one again at once, but never more than `tries` times in total. The others don't wait for
        it. Return a dict: name -> answer, in the order of `names`, with None if all tries failed.
    ID: `await fetch(name)` mengembalikan jawaban, atau menghasilkan ConnectionError. Tanyakan semua nama sekaligus. Kalau
        satu gagal, tanyakan yang itu lagi saat itu juga, tapi tidak pernah lebih dari `tries` kali secara keseluruhan.
        Yang lain tidak menunggunya. Kembalikan dict: nama -> jawaban, sesuai urutan `names`, dengan None kalau semua
        percobaannya gagal.
    """
    pass


class Shelf:
    """Finished, for Task 4. / Sudah jadi, untuk Soal 4."""

    def __init__(self, count):
        self.count = count
        self.lock = threading.Lock()


def move(shelves, source, target, amount):
    """
    Task 4 / Soal 4
    EN: shelves is a dict: name -> Shelf. Move `amount` things from the shelf `source` to the shelf `target`
        and return True. If there are not enough, change nothing and return False. If both are the same shelf,
        change nothing, and only return if there are enough.
        Many threads call move at the same time. Nobody may ever see a wrong total, so hold the locks of BOTH shelves
        from the check to the last change. And they may never wait for each other in a circle.
    ID: shelves adalah dict: nama -> Shelf. Pindahkan `amount` barang dari rak `source` ke rak `target` dan
        kembalikan True. Kalau tidak cukup, jangan ubah apa pun dan kembalikan False. Kalau keduanya rak yang
        sama, jangan ubah apa pun, dan hanya kembalikan apakah barangnya cukup.
        Banyak thread memanggil move bersamaan. Tidak boleh ada yang melihat total yang salah, jadi pegang
        lock KEDUA rak
        dari pemeriksaan sampai perubahan terakhir. Dan mereka tidak boleh saling menunggu dalam lingkaran.
    """
    pass


def read_signed(keys, text):
    """
    Task 5 / Soal 5
    EN: A server signs its messages, and it changes its key every month. text looks like "k2.hello.9f3a...":
            the name of the key (without a dot), the message (it may contain dots), the signature
        The signature is the HMAC (sha256, hex) of everything before the last dot, as UTF-8, with the key keys[name].
        keys is a dict: name -> bytes. Return the message, or None if anything is wrong. The text comes from outside,
        so it can contain anything, but it may never crash your function.
    ID: Sebuah server menandatangani pesannya, dan ia mengganti kuncinya setiap bulan. text terlihat seperti
        "k2.hello.9f3a...": nama kuncinya (tanpa titik), pesannya (boleh berisi titik), tanda tangannya. Tanda
        tangannya adalah HMAC (sha256, hex) dari semua yang ada sebelum titik terakhir, sebagai UTF-8, dengan
        kunci keys[nama]. keys adalah dict: nama -> bytes. Kembalikan pesannya, atau None kalau ada yang
        salah. Teksnya datang dari luar, jadi isinya bisa apa saja, tapi tidak boleh membuat fungsimu crash.
    """
    pass


def calculate(text):
    """
    Task 6 / Soal 6
    EN: Calculate a text with whole numbers, + - * ^ and brackets. Spaces don't matter. ^ is "to the power of"
        and comes first, then *, then + and -. + - * go from left to right, but ^ goes from RIGHT to LEFT:
        2^3^2 is 2^(3^2) = 512. A - only stands between two values. If the text isn't a correct calculation,
        raise a ValueError. No eval!
    ID: Hitung sebuah teks berisi bilangan bulat, + - * ^ dan kurung. Spasi tidak berpengaruh. ^ adalah
        pangkat dan dihitung lebih dulu, lalu *, lalu + dan -. + - * berjalan dari kiri ke kanan, tapi ^ dari
        KANAN ke KIRI: 2^3^2 adalah 2^(3^2) = 512. Tanda - hanya ada di antara dua nilai. Kalau teksnya bukan
        perhitungan yang benar, raise ValueError. Tanpa eval!
    Example / Contoh: calculate("10 - 2 * (1 + 1) ^ 2")   -> 2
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

import ctypes
import ipaddress
import random
import time

_HUNG = []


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


def _test_network(t):
    t.case('smallest_network(["192.168.1.5", "192.168.1.9"])', smallest_network, (["192.168.1.5", "192.168.1.9"],), "192.168.1.0/28")
    rng = random.Random(1)
    lists = [["10.1.2.3"], ["10.1.2.3", "10.1.2.3"], ["10.0.0.1", "192.168.0.1"], ["10.0.4.7", "10.0.7.1", "10.0.5.200"], ["10.0.0.0", "10.0.0.1"], ["10.0.0.127", "10.0.0.128"], ["255.255.255.255", "128.0.0.0"]]
    for bits in (5, 9, 13, 17, 22, 26, 30):
        start = rng.randrange(2 ** 32) >> (32 - bits) << (32 - bits)
        lists.append([str(ipaddress.ip_address(start + rng.randrange(2 ** (32 - bits)))) for _ in range(rng.randint(2, 4))])
    for addresses in lists:
        for bits in range(32, -1, -1):
            network = ipaddress.ip_network(f"{addresses[0]}/{bits}", strict=False)
            if all(ipaddress.ip_address(address) in network for address in addresses):
                break
        t.case(f"smallest_network({addresses})", smallest_network, (addresses,), str(network))


def _test_reader(t):
    def pack(message):
        data = message.encode("utf-8")
        return len(data).to_bytes(2, "big") + data
    rng, long = random.Random(2), "kopi " * 60
    for messages, sizes in ((["hi", "yes"], [5, 2, 9]), (["one"], [99]), (["", "a", ""], [99]), (["selamat pagi ☕", "é"], [1]), ([long, "x"], [100]), ([long, "ok ☕☕", "", "2"], None), (["a", "b", "c"], [2, 1, 3, 1, 9])):
        data, reader, other = b"".join(pack(message) for message in messages), MessageReader(), MessageReader()
        other.feed(b"\x00")
        got, sent, turn = [], 0, 0
        while sent < len(data):
            size = sizes[min(turn, len(sizes) - 1)] if sizes else rng.randint(1, 40)
            piece, sent, turn = data[sent:sent + size], sent + size, turn + 1
            t.current = f"messages {[message[:14] for message in messages]}, after {min(sent, len(data))} of {len(data)} bytes"
            answer = reader.feed(piece)
            t.ok(t.current, isinstance(answer, list), f"feed must return a list, got {answer!r}")
            got += answer or []
            complete, used = [], 0
            for message in messages:
                used += len(pack(message))
                if used <= sent:
                    complete.append(message)
            t.ok(t.current, got == complete, f"expected {[text[:20] for text in complete]} so far, got {[str(text)[:20] for text in got]}")


def _test_stubborn(t):
    for fails, tries in (({"a": 0, "b": 2, "c": 9}, 3), ({"z": 1, "a": 0}, 1), ({"a": 3}, 4), ({"a": 4, "b": 0, "c": 1, "d": 0}, 4), ({}, 3)):
        label = f"fetch fails this often first: {fails}, tries = {tries}"
        t.current, calls, starts = label, dict.fromkeys(fails, 0), []

        async def fetch(name):
            calls[name] += 1
            starts.append((name, calls[name]))
            await asyncio.sleep(0.01)
            if calls[name] <= fails[name]:
                raise ConnectionError(name)
            return name.upper()
        got, _ = _limited(t, label, lambda: asyncio.run(fetch_stubborn(list(fails), fetch, tries)))
        expected = {name: name.upper() if count < tries else None for name, count in fails.items()}
        t.ok(label, got == expected and list(got) == list(expected), f"expected {expected}, got {got!r}")
        right = {name: min(count + 1, tries) for name, count in fails.items()}
        t.ok(label, calls == right, f"expected so many calls: {right}, got {calls}")
        t.ok(label, sorted(starts[:len(fails)]) == [(name, 1) for name in sorted(fails)], f"all names must be asked at the same time, but the calls were {starts}")


class _WatchedLock:
    """A lock that knows who holds it, and takes a short break after it was taken."""

    def __init__(self):
        self.lock, self.owner = threading.Lock(), None

    def acquire(self, blocking=True, timeout=-1):
        taken = self.lock.acquire(blocking, timeout)
        if taken:
            self.owner = threading.get_ident()
            time.sleep(0.01)
        return taken

    def release(self):
        self.owner = None
        self.lock.release()

    def locked(self):
        return self.lock.locked()

    def __enter__(self):
        return self.acquire()

    def __exit__(self, *error):
        self.release()


class _WatchedShelf(Shelf):
    """Notes every look and every change without the right locks."""

    def __init__(self, count, partners, mistakes):
        self.value, self.lock, self.partners, self.mistakes = count, _WatchedLock(), partners, mistakes

    @property
    def count(self):
        if self.lock.owner != threading.get_ident():
            self.mistakes.append("you looked at a count without holding its lock")
        return self.value

    @count.setter
    def count(self, value):
        if sum(shelf.lock.owner == threading.get_ident() for shelf in self.partners) < 2:
            self.mistakes.append("you changed a count without holding both locks")
        self.value = value


def _test_move(t):
    def world(counts):
        partners, mistakes = [], []
        partners += [_WatchedShelf(count, partners, mistakes) for count in counts.values()]
        return dict(zip(counts, partners)), mistakes
    start = {"a": 5, "b": 1, "c": 0}
    for jobs, after in (([("a", "b", 3, True)], {"a": 2, "b": 4, "c": 0}), ([("b", "a", 1, True)], {"a": 6, "b": 0, "c": 0}), ([("a", "c", 6, False)], start), ([("a", "a", 5, True)], start), ([("a", "a", 6, False)], start), ([("c", "a", 0, True)], start),
                        ([("a", "b", 2, True), ("b", "a", 1, True)] * 2, {"a": 3, "b": 3, "c": 0}), ([("a", "b", 1, True), ("b", "c", 1, True), ("c", "a", 0, True)], {"a": 4, "b": 1, "c": 1}), ([("a", "c", 1, None)] * 8, {"a": 0, "b": 1, "c": 5})):
        shelves, mistakes = world(start)
        label, results = f"shelves {start}, move at the same time: {[job[:3] for job in jobs]}", [None] * len(jobs)
        t.current = label

        def run(place, source, target, amount):
            results[place] = move(shelves, source, target, amount)
        threads = [threading.Thread(target=run, args=(place, *job[:3]), daemon=True) for place, job in enumerate(jobs)]
        for thread in threads:
            thread.start()
        end = time.perf_counter() + 2
        for thread in threads:
            thread.join(max(0, end - time.perf_counter()))
        if any(thread.is_alive() for thread in threads):
            t.ok(label, False, "it hangs: the threads wait for each other, or a thread waits for itself")
            return
        t.ok(label, not mistakes, mistakes[0] if mistakes else "")
        counts = {name: shelf.value for name, shelf in shelves.items()}
        t.ok(label, counts == after, f"expected {after} afterwards, got {counts}")
        expected = [job[3] for job in jobs]
        if None in expected:
            expected, results = [True] * 5 + [False] * 3, sorted(results, key=str, reverse=True)
        t.ok(label, results == expected, f"expected the results {expected}, got {results}")
        t.ok(label, not any(shelf.lock.locked() for shelf in shelves.values()), "a lock was never given back")


def _test_signed(t):
    keys = {"k1": b"old secret", "k2": b"new secret", "": b"no name"}

    def sign(name, message, key=None):
        return f"{name}.{message}." + hmac.new(key or keys[name], f"{name}.{message}".encode("utf-8"), "sha256").hexdigest()
    good = sign("k2", "hello")
    for text, expected in ((good, "hello"), (sign("k1", "hello"), "hello"), (sign("k2", "price: 3.50. ok?"), "price: 3.50. ok?"), (sign("k1", "☕"), "☕"), (sign("k2", ""), ""), (sign("", "x"), "x"), (good.replace("hello", "hellO"), None), (good.replace("k2", "k1"), None), (good[:-1], None), (good[:-1] + "é", None),
                           (good + "0", None), (sign("k3", "hello", b"new secret"), None), ("k2.hello.", None), ("k2.hello", None), ("k2." + hmac.new(keys["k2"], b"k2", "sha256").hexdigest(), None), ("k2", None), ("", None), ("..", None), ("hello." + good, None)):
        t.case(f"read_signed(keys, {text[:40]!r}{'...' if len(text) > 40 else ''})   ({len(text)} characters)", read_signed, (keys, text), expected)


def _test_calculate(t):
    rng = random.Random(3)

    def write(depth):
        if depth == 0:
            return str(rng.randint(0, 12))
        kind = rng.random()
        if kind < 0.25:
            return f"({write(depth - 1)})"
        if kind < 0.4:
            return f"{rng.randint(0, 5)}^{rng.randint(0, 3)}" + rng.choice(["", " ^ 2"])
        return write(depth - 1) + rng.choice(["+", " - ", "*", " * ", "-"]) + write(depth - 1)
    texts = ["10 - 2 * (1 + 1) ^ 2", "2^3^2", "10 - 3 - 2", "7", "  12  ", "((3))", "2*3^2", "(2*3)^2", "20-2*3-4", "2+3*4-5*2+1", "2^(1+2)*2", "(1+2)^2^2"] + [write(4) for _ in range(25)]
    for text in texts:
        value = eval(re.sub(r"\b0+(?=\d)", "", text.strip()).replace("^", "**"))
        t.case(f"calculate({text!r})", calculate, (text,), value)
    for text in ("2 +", "2 3", "(2", "2)", "", "   ", "a", "2 & 3", "* 2", "()", "2 ^", "- 2", "2 * - 3", "2.5", "(2 3)", "2 + end", "1 (2)"):
        t.current = f"calculate({text!r})"
        try:
            got = calculate(text)
        except ValueError:
            continue
        t.ok(t.current, False, f"expected a ValueError, got {got!r}")


if __name__ == "__main__":
    _check_all("Checkpoint 8", [
        (smallest_network, _test_network, (), ("ipaddress", "ip_network", "ip_address")),
        (MessageReader, _test_reader, (), ()),
        (fetch_stubborn, _test_stubborn, (), ()),
        (move, _test_move, (), ()),
        (read_signed, _test_signed, ("compare_digest",), ()),
        (calculate, _test_calculate, (), ("eval", "exec")),
    ])
