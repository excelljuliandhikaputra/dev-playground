"""
Topic 63 - Inside the Computer Exercises (UNSOLVED)
Topik 63 - Latihan Isi Komputer (BELUM DIKERJAKAN)
==================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python system_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python system_exercises_solved.py --pages     which rule needs the fewest slow loads?
       (Exercises 4, 5)
                    python system_exercises_solved.py --noise     a text goes through a bad cable (Exercise 7)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python system_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python system_exercises_solved.py --pages     aturan mana yang paling jarang memuat
       ulang? (Soal 4, 5)
                     python system_exercises_solved.py --noise     sebuah teks melewati kabel yang jelek (Soal 7)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as system_exercises_solved.py. / Simpan jawabanmu sebagai system_exercises_solved.py.
"""

import random
import sys
from itertools import permutations


def protect(data):
    """Finished / Sudah jadi: 4 bits -> 7 bits. The places 1, 2 and 4 are check bits, the places 3, 5, 6 and 7
    are the data."""
    a, b, c, d = data
    return [a ^ b ^ d, a ^ c ^ d, a, b ^ c ^ d, b, c, d]


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def real_address(address, table, size):
    """
    Exercise 1 / Soal 1: Where is it really? (paging)
    EN: Every program believes that its memory begins at 0. In reality its memory is cut into pages of `size`
        bytes, and every page can be in any frame of the real memory. table: page number -> frame number. Page
        0 has the addresses 0 to size - 1, page 1 the next ones, and so on; frames work the same way. Return
        the real address, or None if the page isn't in the table (a page fault).
    ID: Setiap program mengira memorinya mulai dari 0. Sebenarnya memorinya dipotong menjadi page berisi
        `size` byte, dan setiap page bisa berada di frame mana pun di memori yang asli. table: nomor page ->
        nomor frame. Page 0 berisi alamat 0 sampai size - 1, page 1 yang berikutnya, dan seterusnya; frame
        juga begitu. Kembalikan alamat aslinya, atau None kalau page-nya tidak ada di table (page fault).
    Example / Contoh: real_address(105, {0: 7, 1: 2}, 100)   -> 205   (page 1, byte 5; page 1 is in frame 2)
    """
    pass


def read_file(blocks, following, first):
    """
    Exercise 2 / Soal 2: A file is scattered over the disk.
    EN: blocks is a list of texts, the content of every block of the disk. following[number] says which block
        comes after this one, -1 means that it was the last. first is the first block of the file. Return the
        whole text of the file. If the disk is damaged, return None: a number is not a block of this disk, or
        a block comes a second time (then the file would never end).
    ID: blocks adalah list berisi teks, yaitu isi setiap blok di disk. following[nomor] mengatakan blok mana
        yang datang setelah blok ini, -1 berarti itu yang terakhir. first adalah blok pertama file-nya.
        Kembalikan seluruh teks file itu. Kalau disk-nya rusak, kembalikan None: sebuah nomor bukan blok di
        disk ini, atau sebuah blok muncul untuk kedua kalinya (maka file-nya tidak akan pernah habis).
    Example / Contoh: read_file(["lo", "??", "Ha"], [-1, -1, 0], 2)   -> "Halo"
    """
    pass


def rebuild(disks):
    """
    Exercise 3 / Soal 3: One disk is dead, nothing is lost (RAID 5).
    EN: disks is a list of bytes objects, all of the same length. One of them was calculated from the others
        when everything was still fine: each of its bytes is the XOR (^) of the bytes at the same place on all
        other disks. Now exactly one disk is dead, and there is None in its place. Return the bytes that were
        on it.
    ID: disks adalah list berisi objek bytes, semuanya sama panjang. Salah satunya dihitung dari yang lain
        saat semuanya masih baik: setiap byte-nya adalah XOR (^) dari byte di tempat yang sama di semua disk
        lain. Sekarang tepat satu disk mati, dan di tempatnya ada None. Kembalikan bytes yang tadinya ada di
        sana.
    Example / Contoh: rebuild([b"\\x05", None, b"\\x06"])   -> b"\\x03"   (5 ^ 6 = 3)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def fifo_loads(pages, frames):
    """
    Exercise 4 / Soal 4: The memory is full, who has to go? (FIFO)
    EN: pages is the list of pages that a program uses, one after the other. The memory has room for `frames`
        pages (at least 1) and is empty at the beginning. If a page isn't in the memory, it must be loaded
        from the slow disk. If there is no room, the page that was LOADED first has to go, no matter how often
        it was used since. Return how often something was loaded.
    ID: pages adalah list page yang dipakai sebuah program, satu per satu. Memorinya punya tempat untuk
        `frames` page (minimal 1) dan kosong di awal. Kalau sebuah page tidak ada di memori, ia harus dimuat
        dari disk yang lambat. Kalau tidak ada tempat, page yang paling dulu DIMUAT harus pergi, sesering apa
        pun ia dipakai sejak itu. Kembalikan berapa kali sesuatu dimuat.
    Example / Contoh: fifo_loads([1, 2, 1, 3, 1], 2)   -> 4   (1, 2, 3 takes the place of 1, then 1 again)
    """
    pass


def fewest_loads(pages, frames):
    """
    Exercise 5 / Soal 5: The best rule that nobody can use (Belady).
    EN: Like Exercise 4, but if there is no room, remove the page that is needed again LATEST (a page that is
        never needed again is the best choice). No real computer can do this, because nobody knows the future.
        But it tells you how good the other rules are. Return how often something was loaded.
    ID: Seperti Soal 4, tapi kalau tidak ada tempat, buang page yang dibutuhkan lagi PALING LAMA dari sekarang
        (page yang tidak pernah dibutuhkan lagi adalah pilihan terbaik). Tidak ada komputer asli yang bisa
        melakukannya, karena tidak ada yang tahu masa depan. Tapi ini memberi tahu seberapa bagus aturan lain.
        Kembalikan berapa kali sesuatu dimuat.
    Example / Contoh: fewest_loads([1, 2, 1, 3, 1], 2)   -> 3   (3 takes the place of 2)
    """
    pass


def disk_route(start, waiting):
    """
    Exercise 6 / Soal 6: The arm of the disk is an elevator.
    EN: The arm of a hard disk is at the track `start`. waiting is a list with the tracks that programs want
        to read (a track can be in it more than once). The arm first moves up and serves everything on its
        way, also requests exactly at `start`. When nothing is left above, it turns around and serves the rest
        on its way down. Return a tuple: the list of tracks in the order in which they are served, and how
        many tracks the arm moved in total.
    ID: Lengan hard disk berada di track `start`. waiting adalah list track yang ingin dibaca program (sebuah
        track bisa muncul lebih dari satu kali). Lengannya bergerak naik dulu dan melayani semua yang
        dilewati, termasuk permintaan tepat di `start`. Kalau tidak ada lagi di atas, ia berbalik dan melayani
        sisanya sambil turun. Kembalikan tuple: list track sesuai urutan dilayani, dan berapa track total
        pergerakan lengannya.
    Example / Contoh: disk_route(50, [40, 90, 60])   -> ([60, 90, 40], 90)   (10 + 30 + 50)
    """
    pass


def repair(bits):
    """
    Exercise 7 / Soal 7: A message that repairs itself (Hamming).
    EN: protect() above turned 4 bits into 7 and sent them. bits is the list that arrived; at most one of the
        7 bits is wrong (0 instead of 1 or the other way round). Return the 4 original data bits. The trick:
        number the places from 1 to 7 and calculate the XOR of the numbers of all places with a 1. If the
        result is 0, everything is fine. Otherwise it is the number of the wrong place!
    ID: protect() di atas mengubah 4 bit menjadi 7 dan mengirimnya. bits adalah list yang sampai; paling
        banyak satu dari 7 bit itu salah (0 yang seharusnya 1 atau sebaliknya). Kembalikan 4 bit data aslinya.
        Triknya: beri nomor 1 sampai 7 pada tempatnya dan hitung XOR dari nomor semua tempat yang berisi 1.
        Kalau hasilnya 0, semuanya baik. Kalau tidak, itulah nomor tempat yang salah!
    Example / Contoh: protect([1, 0, 1, 1]) is [0, 1, 1, 0, 0, 1, 1].   repair([0, 1, 1, 0, 1, 1, 1])
        -> [1, 0, 1, 1]
    """
    pass


def safe_order(free, has, needs):
    """
    Exercise 8 / Soal 8: Can everybody finish? (banker's algorithm)
    EN: There are several kinds of things, for example printers and cameras. free is a list: how many of each
        kind are free now. has: program -> list, how many of each kind it is holding. needs: program -> list,
        how many MORE of each kind it needs until it can finish. A program that can finish gives back
        everything it has. Return a list with all programs in an order in which everybody can finish (any
        correct order is fine), or None if there is no such order.
    ID: Ada beberapa jenis barang, misalnya printer dan kamera. free adalah list: berapa banyak dari setiap
        jenis yang bebas sekarang. has: program -> list, berapa banyak dari setiap jenis yang sedang
        dipegangnya. needs: program -> list, berapa banyak LAGI dari setiap jenis yang dibutuhkannya sampai
        bisa selesai. Program yang bisa selesai mengembalikan semua yang dimilikinya. Kembalikan list berisi
        semua program dalam urutan di mana semuanya bisa selesai (urutan benar mana pun boleh), atau None
        kalau tidak ada urutan seperti itu.
    Example / Contoh: safe_order([1], {"a": [2], "b": [1]}, {"a": [2], "b": [1]})
        -> ["b", "a"]   (b gives 1 back, then 2 are free for a)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def memory_places(size, actions):
    """
    Exercise 9 / Soal 9 (Challenge): Give me 100 bytes (first fit).
    EN: The memory has the places 0 to size - 1, all free. actions is a list of tuples:
            ("new", name, length)   the program needs `length` (at least 1) free places next to each other.
                                    Take the lowest place where they fit. If they fit nowhere, it gets nothing
            ("free", name)          the program gives its places back (it always has some)
        Free places next to each other are one big hole, no matter who gave them back. Return a list with one
        entry for every "new" action: the first place that the program got, or None.
    ID: Memorinya punya tempat 0 sampai size - 1, semuanya bebas. actions adalah list berisi tuple:
            ("new", name, length)   program membutuhkan `length` (minimal 1) tempat bebas yang bersebelahan.
                                    Ambil tempat terendah yang muat. Kalau tidak muat di mana pun, ia tidak
                                    mendapat apa-apa
            ("free", name)          program mengembalikan tempatnya (ia pasti punya)
        Tempat bebas yang bersebelahan adalah satu lubang besar, siapa pun yang mengembalikannya. Kembalikan
        list dengan satu isi untuk setiap aksi "new": tempat pertama yang didapat program, atau None.
    Example / Contoh: memory_places(10, [("new", "a", 4), ("new", "b", 4), ("new", "c", 4), ("free", "a"),
        ("new", "d", 3)])
        -> [0, 4, None, 0]
    The size can be 10**12. / Ukurannya bisa 10**12.
    """
    pass


def recover(disk, journal):
    """
    Exercise 10 / Soal 10 (Challenge): The power went out (write-ahead log).
    EN: A database writes everything it does into a journal first, and changes the disk some time later. Then
        the power goes out. journal is a list of tuples, in the order in which they happened:
            ("write", job, key, old, new)   this job changed the value of key from old to new. old is None if
                                            the key didn't exist before
            ("done", job)                   this job is complete
        disk is a dict key -> value. Some changes from the journal are already in it, others not, you can't
        know which. Return a new dict in which every change of the complete jobs is there, and no change of
        the other jobs. As long as a job isn't complete, no other job writes the same keys.
    ID: Sebuah database menulis semua yang dilakukannya ke jurnal dulu, dan baru mengubah disk beberapa saat
        kemudian. Lalu listrik padam. journal adalah list berisi tuple, sesuai urutan kejadiannya:
            ("write", job, key, old, new)   job ini mengubah nilai key dari old menjadi new. old berisi None
                                            kalau key-nya belum ada sebelumnya
            ("done", job)                   job ini selesai
        disk adalah dict key -> nilai. Sebagian perubahan dari jurnal sudah ada di sana, sebagian belum, dan
        kamu tidak bisa tahu yang mana. Kembalikan dict baru yang berisi semua perubahan dari job yang
        selesai, dan tidak berisi perubahan dari job lain. Selama sebuah job belum selesai, tidak ada job lain
        yang menulis key yang sama.
    Example / Contoh: recover({"ani": 70, "budi": 5}, [("write", 1, "ani", 100, 70), ("write", 1, "budi", 5,
        35)])
        -> {"ani": 100, "budi": 5}
                      (the money left Ani, but never arrived: job 1 isn't done, so undo it / uangnya keluar
                      dari Ani, tapi tidak pernah sampai: job 1 belum selesai, jadi batalkan)
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def lru_loads(pages, frames):
    """Finished / Sudah jadi: remove the page that wasn't used for the longest time (Topic 58)."""
    memory, loads = [], 0
    for page in pages:
        loads += page not in memory
        memory = ([old for old in memory if old != page] + [page])[-frames:]
    return loads


def show_pages():
    rng = random.Random(3)
    pages, here = [], 0
    for _ in range(3000):
        if rng.random() < 0.03:
            here = rng.randrange(30)
        pages.append(rng.choice([0, 1]) if rng.random() < 0.2 else here + rng.randrange(5))
    print("a program that works in one place for a while / program yang bekerja di satu tempat untuk sementara")
    print(f"{'frames':>8}{'FIFO':>8}{'LRU':>8}{'best / terbaik':>18}")
    for frames in (2, 4, 6, 8, 12, 16):
        print(f"{frames:>8}{fifo_loads(pages, frames):>8}{lru_loads(pages, frames):>8}{fewest_loads(pages, frames):>18}")
    strange = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    print(f"\n{strange}\nFIFO with 3 frames / dengan 3 frame: {fifo_loads(strange, 3)} loads, 4 frames: {fifo_loads(strange, 4)} loads. More memory, more work! / Memori lebih besar, kerja lebih banyak!")


def show_noise():
    rng, text = random.Random(1), "Belajar coding setiap hari."
    print("sent / dikirim:             ", text)
    plain, fixed = [], []
    for byte in text.encode():
        bits = [byte >> place & 1 for place in range(7, -1, -1)]
        for data in (bits[:4], bits[4:]):
            arrived = protect(data)
            if rng.random() < 0.4:
                arrived[rng.randrange(7)] ^= 1
            plain += [arrived[place] for place in (2, 4, 5, 6)]
            fixed += repair(arrived)
    for label, bits in (("without repair / tanpa:     ", plain), ("with repair / dengan repair:", fixed)):
        print(label, bytes(int("".join(map(str, bits[place:place + 8])), 2) for place in range(0, len(bits), 8)).decode("latin-1").encode("ascii", "replace").decode())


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


def _test_read(t):
    for blocks, following, first in ((["lo", "??", "Ha"], [-1, -1, 0], 2), (["a"], [-1], 0), (["a", "b"], [1, 0], 0), (["a", "b"], [1, 1], 0), (["a", "b"], [5, -1], 0), (["a", "b"], [2, -1], 0), (["a", "b"], [-2, -1], 0), (["a", "b", "c"], [-2, -1, -1], 0), (["a", "b"], [-1, -1], 7), (["a", "a", "a"], [2, -1, 1], 0), (["a", ""], [1, -1], 0), (["x", "y"], [-1, -1], -1)):
        text, number, steps = "", first, 0
        while number in range(len(blocks)) and steps <= len(blocks):
            text, number, steps = text + blocks[number], following[number], steps + 1
        t.case(f"read_file({blocks}, {following}, {first})", read_file, (blocks, following, first), text if number == -1 else None)


def _test_rebuild(t):
    rng = random.Random(5)
    t.case("rebuild([b'\\x05', None, b'\\x06'])", rebuild, ([b"\x05", None, b"\x06"],), b"\x03")
    t.case("rebuild([None, b'same'])", rebuild, ([None, b"same"],), b"same")
    for count, length in ((2, 4), (3, 6), (5, 3), (4, 0)):
        disks = [bytes(rng.randrange(256) for _ in range(length)) for _ in range(count)]
        last = [0] * length
        for disk in disks:
            last = [a ^ b for a, b in zip(last, disk)]
        disks.append(bytes(last))
        for dead in range(count + 1):
            broken = disks[:dead] + [None] + disks[dead + 1:]
            t.case(f"rebuild({broken})", rebuild, (broken,), disks[dead])


def _page_lists():
    rng = random.Random(8)
    cases = [([1, 2, 1, 3, 1], 2), ([], 3), ([4, 4, 4], 1), ([1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5], 3), ([1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5], 4), ([1, 2, 3], 9)]
    return cases + [([rng.randrange(6) for _ in range(14)], frames) for frames in (1, 2, 3, 3, 4, 5)]


def _test_fifo(t):
    for pages, frames in _page_lists():
        loaded = []
        for page in pages:
            if page not in loaded[max(0, len(loaded) - frames):]:
                loaded.append(page)
        t.case(f"fifo_loads({pages}, {frames})", fifo_loads, (pages, frames), len(loaded))


def _test_fewest(t):
    for pages, frames in _page_lists():
        states = {frozenset(): 0}
        for page in pages:
            after = {}
            for memory, loads in states.items():
                if page in memory:
                    choices = [(memory, loads)]
                elif len(memory) < frames:
                    choices = [(memory | {page}, loads + 1)]
                else:
                    choices = [(memory - {old} | {page}, loads + 1) for old in memory]
                for state, total in choices:
                    after[state] = min(total, after.get(state, total))
            states = after
        t.case(f"fewest_loads({pages}, {frames})", fewest_loads, (pages, frames), min(states.values()))


def _test_route(t):
    rng = random.Random(6)
    cases = [(50, [40, 90, 60]), (50, []), (50, [50]), (10, [3, 5, 1]), (10, [30, 20]), (50, [50, 40, 50, 60, 60, 40]), (0, [0, 9])]
    for start, waiting in cases + [(rng.randrange(100), [rng.randrange(100) for _ in range(9)]) for _ in range(4)]:
        up, down = [track for track in waiting if track >= start], [track for track in waiting if track < start]
        up.sort()
        down.sort(key=lambda track: -track)
        moved = max(up, default=start) - start + (max(up, default=start) - min(down) if down else 0)
        t.case(f"disk_route({start}, {waiting})", disk_route, (start, waiting), (up + down, moved))


def _test_repair(t):
    for number in range(16):
        data = [number >> place & 1 for place in range(4)]
        for wrong in range(8):
            bits = protect(data)
            if wrong:
                bits[wrong - 1] = 1 - bits[wrong - 1]
            t.case(f"repair({bits})", repair, (bits,), data)


def _test_safe(t):
    rng = random.Random(9)
    cases = [([1], {"a": [2], "b": [1]}, {"a": [2], "b": [1]}), ([0], {"a": [1], "b": [1]}, {"a": [1], "b": [1]}), ([3, 3, 2], {"a": [0, 1, 0], "b": [2, 0, 0], "c": [3, 0, 2], "d": [2, 1, 1], "e": [0, 0, 2]}, {"a": [7, 4, 3], "b": [1, 2, 2], "c": [6, 0, 0], "d": [0, 1, 1], "e": [4, 3, 1]}), ([2], {}, {}), ([0], {"a": [3]}, {"a": [0]}), ([1, 0], {"a": [1, 1], "b": [1, 1]}, {"a": [1, 1], "b": [0, 1]}), ([5, 0], {"a": [0, 1]}, {"a": [2, 1]})]
    for _ in range(14):
        names = "pqrs"[:rng.randrange(2, 5)]
        cases.append(([rng.randrange(3), rng.randrange(3)], {name: [rng.randrange(3), rng.randrange(3)] for name in names}, {name: [rng.randrange(5), rng.randrange(5)] for name in names}))

    def works(order, free, has, needs):
        for name in order:
            if any(want > there for want, there in zip(needs[name], free)):
                return name
            free = [there + back for there, back in zip(free, has[name])]
        return None
    for free, has, needs in cases:
        label = f"safe_order({free}, {has}, {needs})"
        possible = any(works(order, free, has, needs) is None for order in permutations(has))
        got = t.call(label, safe_order, free, has, needs)
        if not possible:
            t.ok(label, got is None, f"there is no order in which everybody can finish, expected None, got {got!r}")
            continue
        t.ok(label, isinstance(got, list) and sorted(got) == sorted(has), f"there is an order, expected a list with every program once, got {got!r}")
        if t.problem:
            return
        stuck = works(got, free, has, needs)
        t.ok(label, stuck is None, f"got {got!r}, but there are not enough things for {stuck!r} when it is its turn")


def _test_memory(t):
    rng = random.Random(12)
    cases = [(10, [("new", "a", 4), ("new", "b", 4), ("new", "c", 4), ("free", "a"), ("new", "d", 3)]), (9, [("new", "a", 3), ("new", "b", 3), ("new", "c", 3), ("free", "a"), ("free", "b"), ("new", "d", 6)]), (9, [("new", "a", 3), ("new", "b", 3), ("new", "c", 3), ("free", "c"), ("free", "a"), ("free", "b"), ("new", "d", 9)]), (5, [("new", "a", 5), ("new", "b", 1)]), (5, [("new", "a", 6), ("new", "b", 5)]), (5, []), (12, [("new", "a", 4), ("new", "b", 2), ("new", "c", 2), ("new", "d", 2), ("free", "a"), ("free", "c"), ("new", "e", 2), ("new", "f", 2)]), (6, [("new", "a", 2), ("free", "a"), ("new", "a", 3), ("new", "b", 3)])]
    for _ in range(8):
        cells, actions, alive = [None] * 14, [], []
        for name in "abcdefghijkl":
            if alive and rng.random() < 0.45:
                actions.append(("free", alive.pop(rng.randrange(len(alive)))))
                cells = [None if cell == actions[-1][1] else cell for cell in cells]
            length = rng.randrange(1, 6)
            actions.append(("new", name, length))
            begin = next((place for place in range(15 - length) if cells[place:place + length] == [None] * length), None)
            if begin is not None:
                cells[begin:begin + length] = [name] * length
                alive.append(name)
        cases.append((14, actions))
    for size, actions in cases:
        cells, expected = [None] * size, []
        for action in actions:
            if action[0] == "free":
                cells = [None if cell == action[1] else cell for cell in cells]
                continue
            begin = next((place for place in range(size - action[2] + 1) if cells[place:place + action[2]] == [None] * action[2]), None)
            expected.append(begin)
            if begin is not None:
                cells[begin:begin + action[2]] = [action[1]] * action[2]
        t.case(f"memory_places({size}, {actions})", memory_places, (size, actions), expected)
    big = 10 ** 12
    t.case("memory_places(10**12, ...)", memory_places, (big, [("new", "a", big // 2), ("new", "b", big // 2), ("free", "a"), ("new", "c", big // 2 + 1), ("new", "d", 7)]), [0, big // 2, None, 0])


def _test_recover(t):
    cases = [({"ani": 70, "budi": 5}, [("write", 1, "ani", 100, 70), ("write", 1, "budi", 5, 35)], {"ani": 100, "budi": 5}), ({"ani": 100, "budi": 5}, [("write", 1, "ani", 100, 70), ("write", 1, "budi", 5, 35), ("done", 1)], {"ani": 70, "budi": 35}), ({}, [], {}), ({"x": 1}, [], {"x": 1}), ({"x": 3}, [("write", 1, "x", None, 2), ("write", 1, "x", 2, 3)], {}), ({}, [("write", 1, "x", None, 2)], {}), ({"x": 0}, [("write", 1, "x", 0, 9)], {"x": 0})]
    rng = random.Random(10)
    for _ in range(12):
        before = {key: rng.randrange(10) for key in "abcde" if rng.random() < 0.6}
        now, safe, journal, owner, history = dict(before), dict(before), [], {}, {key: [before.get(key)] for key in "abcde"}
        for _ in range(14):
            job = rng.randrange(1, 5)
            if job in owner.values() and rng.random() < 0.35:
                journal.append(("done", job))
                for key in [key for key in owner if owner[key] == job]:
                    safe[key] = now[key]
                    del owner[key]
                continue
            key = rng.choice("abcde")
            if owner.get(key, job) == job and ("done", job) not in journal:
                new = rng.randrange(10)
                journal.append(("write", job, key, now.get(key), new))
                now[key], owner[key] = new, job
                history[key].append(new)
        disk = {key: rng.choice(values) for key, values in history.items()}
        cases.append(({key: value for key, value in disk.items() if value is not None}, journal, safe))
    for disk, journal, expected in cases:
        label = f"recover({disk}, {journal})"
        got = t.call(label, recover, disk, journal)
        t.ok(label, got == expected, f"expected {expected}, got {got!r}")


if __name__ == "__main__":
    if "--pages" in sys.argv:
        show_pages()
        raise SystemExit
    if "--noise" in sys.argv:
        show_noise()
        raise SystemExit
    _check_all("Topic 63", [
        (real_address, _cases(real_address, "real_address", [((105, {0: 7, 1: 2}, 100), 205), ((0, {0: 7}, 100), 700), ((99, {0: 0}, 100), 99), ((100, {0: 0}, 100), None), ((4096, {1: 0}, 4096), 0), ((12, {3: 1, 0: 2}, 4), 4), ((5, {}, 10), None)]), (), ()),
        (read_file, _test_read, (), ()),
        (rebuild, _test_rebuild, (), ()),
        (fifo_loads, _test_fifo, (), ()),
        (fewest_loads, _test_fewest, (), ()),
        (disk_route, _test_route, (), ()),
        (repair, _test_repair, (), ("index",)),
        (safe_order, _test_safe, (), ("permutations",)),
        (memory_places, _test_memory, (), ()),
        (recover, _test_recover, (), ()),
    ])
