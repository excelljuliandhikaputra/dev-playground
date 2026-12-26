"""
Topic 66 - Program Design Exercises (UNSOLVED)
Topik 66 - Latihan Desain Program (BELUM DIKERJAKAN)
====================================================
EN - How to use:
    1. Replace every `pass` with your own code. For a class, write all its methods in place of `pass`.
    2. Run:  python design_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python design_exercises_solved.py --bot     a small task bot in the terminal (Exercises 4, 5, 6)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Untuk class, tulis semua method-nya di tempat `pass`.
    2. Jalankan:  python design_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python design_exercises_solved.py --bot     bot tugas kecil di terminal (Soal 4, 5, 6)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as design_exercises_solved.py. / Simpan jawabanmu sebagai design_exercises_solved.py.
"""

import inspect
import sys
from datetime import date, timedelta


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def lowest_price(price, offers):
    """
    Exercise 1 / Soal 1: Functions in a list (strategy).
    EN: offers is a list of functions. Each one takes a price and returns the price with this offer. Only one
        offer can be used. Return the lowest price, or the normal price if no offer is better. Tomorrow the
        shop will have new offers: your function must work without any change, so no `if` for a certain offer.
    ID: offers adalah list berisi fungsi. Masing-masing menerima harga dan mengembalikan harga dengan
        penawaran itu. Hanya satu penawaran yang boleh dipakai. Kembalikan harga terendah, atau harga normal
        kalau tidak ada penawaran yang lebih baik. Besok toko punya penawaran baru: fungsimu harus tetap jalan
        tanpa diubah, jadi jangan memakai `if` untuk penawaran tertentu.
    Example / Contoh: lowest_price(100, [lambda price: price - 5, lambda price: price * 0.9])   -> 90.0
    """
    pass


class Machine:
    """
    Exercise 2 / Soal 2: An order can't arrive before it was sent (state).
    EN: table says what is possible in every state, for example {"new": {"pay": "paid"}, "paid": {"send":
        "sent"}}: in the state "new", the action "pay" leads to "paid". Write these methods:
            Machine(table, start)    the attribute `state` is start, the attribute `history` is a list with
                                     all states so far, also the first
            do(action)               go to the next state and return it. If this action isn't possible now,
                                     raise a ValueError and change nothing. A state without an entry in the
                                     table has no actions
    ID: table mengatakan apa yang mungkin di setiap state, misalnya {"new": {"pay": "paid"}, "paid": {"send":
        "sent"}}: di state "new", aksi "pay" menuju ke "paid". Tulis method berikut:
            Machine(table, start)    atribut `state` berisi start, atribut `history` adalah list berisi semua
                                     state sejauh ini, termasuk yang pertama
            do(action)               pindah ke state berikutnya dan kembalikan. Kalau aksi ini tidak mungkin
                                     sekarang, raise ValueError dan jangan ubah apa pun. State yang tidak ada
                                     di table tidak punya aksi
    """
    pass


class Box:
    """
    Exercise 3 / Soal 3: A box in a box in a box (composite).
    EN: Everything in this shop has the method weight(). A box can contain things and other boxes, as deep as
        you like. Whoever asks for the weight doesn't need to know what is inside. Write these methods:
            Box(own)       an empty box that weighs `own` itself
            add(thing)     put a thing or another box into it, and return the box itself, so that
                           box.add(a).add(b) works
            weight()       the weight of the box with everything in it, right now (something can be added to
                           an inner box later)
            count()        how many things are in it in total. Boxes don't count, only what is in them. A
                           thing doesn't have the method count, only a Box has it: isinstance(thing, Box)
    ID: Semua di toko ini punya method weight(). Sebuah kotak bisa berisi barang dan kotak lain, sedalam apa
        pun. Yang menanyakan beratnya tidak perlu tahu apa isinya. Tulis method berikut:
            Box(own)       kotak kosong yang beratnya sendiri `own`
            add(thing)     masukkan barang atau kotak lain, lalu kembalikan kotak itu sendiri, supaya
                           box.add(a).add(b) bisa dipakai
            weight()       berat kotak dengan semua isinya, saat ini juga (kotak di dalamnya bisa ditambah lagi nanti)
            count()        berapa barang di dalamnya secara total. Kotak tidak dihitung, hanya isinya. Barang
                           tidak punya method count, hanya Box yang punya: isinstance(thing, Box)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

class Bell:
    """
    Exercise 4 / Soal 4: Tell everybody who wants to know (observer).
    EN: The part of a program that saves a grade shouldn't have to know about e-mails and charts. It only
        rings a bell. Write these methods:
            Bell()               nobody listens yet
            listen(func)         from now on, func is called at every ring. The same function a second time
                                 changes nothing
            leave(func)          func isn't called anymore. If it didn't listen, nothing happens
            ring(message)        call all functions with the message, in the order in which they came. One of
                                 them can crash with an Exception: the others must still be called. Return the
                                 list of functions that crashed
        A function may call leave or listen while the bell is ringing. This counts from the next ring on.
    ID: Bagian program yang menyimpan nilai tidak perlu tahu tentang e-mail dan grafik. Ia hanya membunyikan
        bel. Tulis method berikut:
            Bell()               belum ada yang mendengarkan
            listen(func)         mulai sekarang, func dipanggil setiap kali bel berbunyi. Fungsi yang sama
                                 untuk kedua kalinya tidak mengubah apa-apa
            leave(func)          func tidak dipanggil lagi. Kalau ia memang tidak mendengarkan, tidak terjadi apa-apa
            ring(message)        panggil semua fungsi dengan pesannya, sesuai urutan datangnya. Salah satunya
                                 bisa crash dengan Exception: yang lain harus tetap dipanggil. Kembalikan list
                                 berisi fungsi yang crash
        Sebuah fungsi boleh memanggil leave atau listen saat bel sedang berbunyi. Itu berlaku mulai bunyi berikutnya.
    """
    pass


class Commands:
    """
    Exercise 5 / Soal 5: Add a command without touching the program (registry).
    EN: Write these methods:
            Commands()               no commands yet
            command(name)            a decorator:  @bot.command("add")  above a function saves it under this
                                     name. The function itself stays usable as before. If the name is already
                                     taken, raise a ValueError
            names()                  all names, sorted
            run(line)                line is a text like "add milk eggs": the first word is the name, the
                                     others are the arguments, all of them texts. Call the function and return
                                     its result. Capital letters in the name don't matter ("ADD milk"), but
                                     the arguments stay as they are. For an unknown name or an empty line,
                                     raise a ValueError
    ID: Tulis method berikut:
            Commands()               belum ada perintah
            command(name)            sebuah decorator:  @bot.command("add")  di atas sebuah fungsi
                                     menyimpannya dengan nama ini. Fungsinya sendiri tetap bisa dipakai
                                     seperti biasa. Kalau namanya sudah dipakai, raise ValueError
            names()                  semua nama, terurut
            run(line)                line adalah teks seperti "add milk eggs": kata pertama adalah namanya,
                                     yang lain adalah argumennya, semuanya teks. Panggil fungsinya dan
                                     kembalikan hasilnya. Huruf besar di nama tidak berpengaruh ("ADD milk"),
                                     tapi argumennya tetap apa adanya. Untuk nama yang tidak dikenal atau
                                     baris kosong, raise ValueError
    All names given to command() are lowercase. / Semua nama yang diberikan ke command() memakai huruf kecil.
    """
    pass


class History:
    """
    Exercise 6 / Soal 6: Ctrl+Z (command).
    EN: Every step comes with its opposite. Write these methods:
            History()              nothing has happened yet
            do(action, reverse)    both are functions without arguments. Call action() and remember the step
            undo()                 call the reverse of the last step that isn't undone yet, and return True.
                                   Return False if there is none
            redo()                 call the action of the step that was undone last, and return True. Return
                                   False if there is none
        After a new do(), nothing can be redone anymore, exactly like in every editor. If action() crashes,
        the step isn't remembered, and nothing else changes.
    ID: Setiap langkah datang bersama kebalikannya. Tulis method berikut:
            History()              belum terjadi apa-apa
            do(action, reverse)    keduanya fungsi tanpa argumen. Panggil action() dan ingat langkahnya
            undo()                 panggil reverse dari langkah terakhir yang belum dibatalkan, lalu
                                   kembalikan True. Kembalikan False kalau tidak ada
            redo()                 panggil action dari langkah yang terakhir dibatalkan, lalu kembalikan True.
                                   Kembalikan False kalau tidak ada
        Setelah do() yang baru, tidak ada lagi yang bisa di-redo, persis seperti di setiap editor. Kalau
        action() crash, langkahnya tidak diingat, dan tidak ada yang lain yang berubah.
    """
    pass


def remind(tasks, today, send):
    """
    Exercise 7 / Soal 7: Test it without sending a single mail (dependency injection).
    EN: tasks is a list of dicts with the keys "name", "email", "due" (a date) and "done" (True or False). For
        every task that isn't done and is due exactly tomorrow, call send(email, text) with the text "NAME is
        due tomorrow". Today's date and the function that sends come from outside, so the checker can use its
        own. send can raise an OSError when the network is broken: then go on with the next task. Return a
        tuple of two lists: the names of the tasks where it worked, and the names where it failed.
    ID: tasks adalah list berisi dict dengan key "name", "email", "due" (sebuah date), dan "done" (True atau
        False). Untuk setiap tugas yang belum selesai dan deadline-nya tepat besok, panggil send(email, text)
        dengan teks "NAME is due tomorrow". Tanggal hari ini dan fungsi pengirimnya datang dari luar, jadi
        checker bisa memakai miliknya sendiri. send bisa me-raise OSError saat jaringannya rusak: lanjutkan
        dengan tugas berikutnya. Kembalikan tuple berisi dua list: nama tugas yang berhasil, dan nama yang
        gagal.
    """
    pass


class Cached:
    """
    Exercise 8 / Soal 8: Don't ask the weather service every second (proxy).
    EN: load(key) is a slow function, for example one that asks a server. clock() returns the time in seconds.
        Write these methods:
            Cached(load, seconds, clock)
            get(key)      return what load(key) returned. Ask load again only if the saved answer is `seconds`
                          old or older. If load crashes with an Exception and there is an old answer, return
                          the old one (better than nothing; the next get tries again). If there is none, let
                          the exception through
            forget(key)   throw the saved answer away. If there is none, nothing happens
        None can also be an answer. The time comes only from clock(), never from the module time.
    ID: load(key) adalah fungsi yang lambat, misalnya yang bertanya ke server. clock() mengembalikan waktu
        dalam detik. Tulis method berikut:
            Cached(load, seconds, clock)
            get(key)      kembalikan apa yang dikembalikan load(key). Tanya load lagi hanya kalau jawaban yang
                          tersimpan sudah berumur `seconds` atau lebih. Kalau load crash dengan Exception dan
                          ada jawaban lama, kembalikan yang lama (lebih baik daripada tidak ada; get
                          berikutnya mencoba lagi). Kalau tidak ada, biarkan exception-nya lewat
            forget(key)   buang jawaban yang tersimpan. Kalau tidak ada, tidak terjadi apa-apa
        None juga bisa menjadi jawaban. Waktunya hanya dari clock(), tidak pernah dari modul time.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def chain(layers, last):
    """
    Exercise 9 / Soal 9 (Challenge): One layer around the other (middleware).
    EN: Every web framework works like this. last(request) gives the answer. Each layer is a function
        layer(request, following): it can look at the request, change it, answer on its own, or call
        following(request) to get the answer of the next layer, and change this answer too. Return ONE
        function with the argument request. It calls the first layer; `following` of the first layer calls the
        second one, and so on; `following` of the last layer calls last. Without layers it does the same as
        last. The returned function is called many times.
    ID: Setiap web framework bekerja seperti ini. last(request) memberi jawabannya. Setiap layer adalah fungsi
        layer(request, following): ia bisa melihat request-nya, mengubahnya, menjawab sendiri, atau memanggil
        following(request) untuk mendapat jawaban layer berikutnya, dan mengubah jawaban itu juga. Kembalikan
        SATU fungsi dengan argumen request. Fungsi itu memanggil layer pertama; `following` dari layer pertama
        memanggil yang kedua, dan seterusnya; `following` dari layer terakhir memanggil last. Tanpa layer, ia
        melakukan hal yang sama dengan last. Fungsi yang dikembalikan dipanggil berkali-kali.
    Example / Contoh: with  def loud(request, following): return following(request) + "!"   chain([loud,
        loud], str.upper)("hi")
        -> "HI!!"
    """
    pass


class Workshop:
    """
    Exercise 10 / Soal 10 (Challenge): Who needs what? (dependency injection container)
    EN: pytest and many big frameworks work like this. Write these methods:
            Workshop()              nothing is known yet
            add(name, build)        build is a function that makes the thing `name`. The names of its
                                    parameters are the names of other things that it needs. Nothing is built
                                    yet, and the needed things can be added later
            get(name)               return the thing. Build it first if necessary, together with everything it
                                    needs. Everything is built only once: the next get returns the same
                                    object. If a name is unknown, or if things need each other in a circle,
                                    raise a ValueError
        inspect.signature(build).parameters gives the names of the parameters. / memberi nama-nama parameternya.
    ID: pytest dan banyak framework besar bekerja seperti ini. Tulis method berikut:
            Workshop()              belum ada yang dikenal
            add(name, build)        build adalah fungsi yang membuat benda `name`. Nama parameternya adalah
                                    nama benda lain yang dibutuhkannya. Belum ada yang dibuat, dan benda yang
                                    dibutuhkan boleh ditambahkan nanti
            get(name)               kembalikan bendanya. Buat dulu kalau perlu, bersama semua yang
                                    dibutuhkannya. Semuanya dibuat hanya sekali: get berikutnya mengembalikan
                                    objek yang sama. Kalau sebuah nama tidak dikenal, atau benda-bendanya
                                    saling membutuhkan dalam lingkaran, raise ValueError
    Example / Contoh: workshop.add("greeting", lambda name: "Hi " + name)   workshop.add("name", lambda:
        "Ani")   workshop.get("greeting")
        -> "Hi Ani"
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def run_bot():
    bot, history, bell, tasks = Commands(), History(), Bell(), []
    bell.listen(lambda message: print(f"  [{message}, {len(tasks)} tasks / tugas]"))

    @bot.command("add")
    def add(*words):
        text = " ".join(words)
        history.do(lambda: tasks.append(text), tasks.pop)
        bell.ring("added / ditambah")

    @bot.command("list")
    def show():
        for number, text in enumerate(tasks, start=1):
            print(f"  {number}. {text}")

    @bot.command("undo")
    def undo():
        bell.ring("undone / dibatalkan" if history.undo() else "nothing to undo / tidak ada yang bisa dibatalkan")

    @bot.command("redo")
    def redo():
        bell.ring("done again / diulang" if history.redo() else "nothing to redo / tidak ada yang bisa diulang")

    print(f"Commands / Perintah: {', '.join(bot.names())}, quit.  Example / Contoh: add read chapter 3")
    while True:
        try:
            line = input("> ")
        except EOFError:
            return
        if line.strip().lower() == "quit":
            return
        try:
            bot.run(line)
        except (ValueError, TypeError) as error:
            print(f"  {error}")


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


def _raises(t, label, func, *args):
    t.current = label
    try:
        got = func(*args)
    except ValueError:
        return
    t.fail(label, f"expected a ValueError, got {got!r}")


def _test_price(t):
    offers = {"price - 5": lambda price: price - 5, "price * 0.9": lambda price: price * 0.9, "price + 1": lambda price: price + 1, "price // 2 if price > 200 else price": lambda price: price // 2 if price > 200 else price, "max(price - 30, 25)": lambda price: max(price - 30, 25)}
    for price, names in ((100, ["price - 5", "price * 0.9"]), (30, ["price - 5", "price * 0.9"]), (100, []), (10, ["price + 1"]), (300, list(offers)), (20, ["max(price - 30, 25)"]), (80, list(offers)[::-1])):
        t.case(f"lowest_price({price}, functions: {names})", lowest_price, (price, [offers[name] for name in names]), min([price, *(offers[name](price) for name in names)]))


def _test_machine(t):
    table = {"new": {"pay": "paid", "cancel": "cancelled"}, "paid": {"send": "sent", "cancel": "refunded"}, "sent": {"arrive": "done", "wait": "sent"}}
    for actions, states in ((["pay", "send", "arrive"], ["paid", "sent", "done"]), (["cancel"], ["cancelled"]), (["pay", "cancel"], ["paid", "refunded"]), (["pay", "send", "wait", "arrive"], ["paid", "sent", "sent", "done"])):
        order = Machine(table, "new")
        t.ok('Machine(table, "new")', getattr(order, "state", None) == "new" and getattr(order, "history", None) == ["new"], f"expected the state 'new' and the history ['new'], got {getattr(order, 'state', None)!r} and {getattr(order, 'history', None)!r}")
        for number, action in enumerate(actions):
            label = f"a new Machine, then do: {actions[:number + 1]}"
            _raises(t, f"a new Machine, then do: {actions[:number] + ['fly']}", order.do, "fly")
            t.ok(label, order.state == (["new"] + states)[number] and order.history == ["new"] + states[:number], "an impossible action changed something")
            t.current = label
            got = order.do(action)
            t.ok(label, got == order.state == states[number], f"expected {states[number]!r}, got {got!r}, and the attribute state is {order.state!r}")
            t.ok(label, order.history == ["new"] + states[:number + 1], f"the history should be {['new'] + states[:number + 1]}, got {order.history}")
        _raises(t, f"a new Machine, then do: {actions + ['send']}", order.do, "send" if order.state != "paid" else "arrive")


class _Thing:
    def __init__(self, grams):
        self.grams = grams

    def weight(self):
        return self.grams


def _test_box(t):
    empty, inner, middle, outer = Box(3), Box(10), Box(20), Box(100)
    t.ok("Box(3).weight() and Box(3).count()", (empty.weight(), empty.count()) == (3, 0), f"expected 3 and 0, got {empty.weight()} and {empty.count()}")
    book = _Thing(500)
    t.ok("box.add(thing)", inner.add(book) is inner, "add should return the box itself")
    if t.problem:
        return
    middle.add(inner).add(_Thing(7)).add(empty)
    outer.add(middle).add(_Thing(1)).add(book)
    for step, boxes in (("three boxes in each other", ((inner, 510, 1), (middle, 540, 2), (outer, 1141, 4))), ("after something was added to the innermost box", ((inner, 512, 2), (middle, 542, 3), (outer, 1143, 5)))):
        if step.startswith("after"):
            inner.add(_Thing(2))
        for box, weight, count in boxes:
            t.current = step
            t.ok(step, box.weight() == weight, f"the weight should be {weight}, got {box.weight()}")
            t.ok(step, box.count() == count, f"there should be {count} things, got {box.count()}")


def _test_bell(t):
    bell, heard = Bell(), []

    def first(message):
        heard.append(("first", message))

    def second(message):
        heard.append(("second", message))

    def broken(message):
        heard.append(("broken", message))
        raise KeyError(message)

    def once(message):
        heard.append(("once", message))
        bell.leave(once)
        bell.listen(late)

    def late(message):
        heard.append(("late", message))

    def ring(label, message, names, crashed):
        heard.clear()
        t.current = label
        got = bell.ring(message)
        t.ok(label, [name for name, _ in heard] == names and all(text == message for _, text in heard), f"these functions should hear {message!r}: {names}, but it was {heard}")
        t.ok(label, got == crashed, f"expected the list of crashed functions {[func.__name__ for func in crashed]}, got {got!r}")
    ring("ring without listeners", "a", [], [])
    bell.listen(first)
    bell.listen(broken)
    bell.listen(second)
    ring("listen(first), listen(broken), listen(second), ring", "b", ["first", "broken", "second"], [broken])
    bell.listen(first)
    ring("listen(first) a second time, ring", "c", ["first", "broken", "second"], [broken])
    bell.leave(broken)
    t.current = "leave with a function that doesn't listen"
    bell.leave(late)
    ring("leave(broken), ring", "d", ["first", "second"], [])
    bell.leave(first)
    bell.leave(second)
    for func in (once, first, second):
        bell.listen(func)
    ring("a function leaves and adds another one while the bell is ringing", "e", ["once", "first", "second"], [])
    ring("the next ring after that", "f", ["first", "second", "late"], [])
    t.ok("a second Bell()", Bell().ring("x") == [] and len(heard) == 3, "two bells share their listeners")


def _test_commands(t):
    bot, other = Commands(), Commands()

    @bot.command("add")
    def add(*words):
        return "+".join(words)

    @bot.command("time")
    def time():
        return "now"
    t.ok('@bot.command("add")', callable(add) and add("a", "b") == "a+b", "the function should stay usable as before. Does your decorator return it?")
    t.ok("names()", bot.names() == ["add", "time"], f"expected ['add', 'time'], got {bot.names()!r}")
    bot.command("a")(lambda one, two="2": one + two)
    t.ok("names()", bot.names() == ["a", "add", "time"], f"expected ['a', 'add', 'time'], got {bot.names()!r}")
    for line, expected in (("add milk eggs", "milk+eggs"), ("ADD Milk  Eggs ", "Milk+Eggs"), ("time", "now"), ("a x", "x2"), ("a x Y", "xY"), ("add", "")):
        t.current = f"run({line!r})"
        got = bot.run(line)
        t.ok(f"run({line!r})", got == expected, f"expected {expected!r}, got {got!r}")
    for line in ("sing", "", "   ", "milk add"):
        _raises(t, f"run({line!r})", bot.run, line)
    _raises(t, 'command("add") when it already exists', lambda: bot.command("add")(len))
    t.ok("after the second command(\"add\")", bot.run("add x") == "x", "the old command was replaced")
    t.ok("a second Commands()", other.names() == [], f"two objects share their commands: {other.names()}")

    @bot.command("crash")
    def crash():
        raise KeyError("inside")
    try:
        bot.run("crash")
        t.fail('run("crash")', "the error of the function should come through")
    except KeyError:
        pass


def _test_history(t):
    history, text = History(), []

    def write(letter):
        return lambda: text.append(letter), text.pop

    def check(label, expected, got=None, want=None):
        t.ok(label, text == list(expected), f"the text should be {expected!r}, but it is {''.join(text)!r}")
        t.ok(label, got is want, f"expected {want}, got {got!r}")
    check("undo() at the beginning", "", history.undo(), False)
    check("redo() at the beginning", "", history.redo(), False)
    past = ""
    for step, expected, want in (("a", "a", None), ("b", "ab", None), ("undo", "a", True), ("undo", "", True), ("undo", "", False), ("redo", "a", True), ("redo", "ab", True), ("redo", "ab", False), ("undo", "a", True), ("c", "ac", None), ("redo", "ac", False), ("undo", "a", True), ("undo", "", True), ("redo", "a", True), ("d", "ad", None), ("undo", "a", True), ("redo", "ad", True)):
        past += f" {step}"
        t.current = f"these steps:{past}"
        got = {"undo": history.undo, "redo": history.redo}.get(step, lambda: history.do(*write(step)) and None)()
        check(t.current, expected, got if step in ("undo", "redo") else None, want)
    history.undo()

    def crash():
        raise KeyError("crash")
    t.current = "do(an action that crashes)"
    try:
        history.do(crash, lambda: text.append("WRONG"))
        t.fail(t.current, "the exception of the action should come through")
    except KeyError:
        pass
    check("redo() after an action that crashed", "ad", history.redo(), True)
    check("undo() after an action that crashed", "a", history.undo(), True)
    t.current = "a second History()"
    t.ok(t.current, History().undo() is False and History().redo() is False, "a new History already knows steps: two objects share their lists")


def _test_remind(t):
    def task(name, days, done=False, email=None):
        return {"name": name, "email": email or f"{name}@example.com", "due": date(2027, 2, 28) + timedelta(days=days), "done": done}
    tasks = [task("math", 1), task("web", 0), task("essay", 1, True), task("sql", 2), task("art", 1), task("lab", -1), task("bio", 1)]
    for broken, chosen in (((), tasks), (("math@example.com",), tasks), (("art@example.com", "bio@example.com"), tasks), ((), []), ((), tasks[1:3])):
        mails = []

        def send(email, text):
            if email in broken:
                raise TimeoutError("no network")
            mails.append((email, text))
        label = f"remind(tasks {[one['name'] for one in chosen]}, date(2027, 2, 28), send) with a broken network for {list(broken)}"
        got = t.call(label, remind, chosen, date(2027, 2, 28), send)
        due = [one for one in chosen if one["name"] in ("math", "art", "bio")]
        good = [one["name"] for one in due if one["email"] not in broken]
        t.ok(label, mails == [(f"{name}@example.com", f"{name} is due tomorrow") for name in good], f"these mails should be sent: {good}, but it was {mails}")
        t.ok(label, got == (good, [one["name"] for one in due if one["name"] not in good]), f"expected {(good, [one['name'] for one in due if one['name'] not in good])}, got {got!r}")

    def bug(email, text):
        raise TypeError("a bug, not the network")
    t.current = "remind with a send function that has a bug (TypeError)"
    try:
        remind(tasks, date(2027, 2, 28), bug)
        t.fail(t.current, "only catch OSError: a TypeError is a bug that somebody must see")
    except TypeError:
        pass


def _test_cached(t):
    now, asked, answers = [100], [], {"a": 1, "b": None, "c": 3}

    def load(key):
        asked.append(key)
        if key not in answers:
            raise ConnectionError(key)
        return answers[key]
    cache = Cached(load, 10, lambda: now[0])

    def check(label, key, expected, loads):
        t.current = label
        asked.clear()
        got = cache.get(key)
        t.ok(label, got == expected, f"expected {expected!r}, got {got!r}")
        t.ok(label, len(asked) == loads, f"load should be called {loads} times here, but it was called {len(asked)} times")
    check("the first get('a')", "a", 1, 1)
    check("get('a') again", "a", 1, 0)
    check("the first get('b'), the answer is None", "b", None, 1)
    check("get('b') again, the answer is None", "b", None, 0)
    answers["a"] = 2
    now[0] = 109.9
    check("get('a') after 9.9 of 10 seconds", "a", 1, 0)
    now[0] = 110
    check("get('a') after exactly 10 seconds", "a", 2, 1)
    now[0] = 119
    check("get('a') 9 seconds after the second load", "a", 2, 0)
    answers["a"] = 5
    t.current = "forget('a')"
    cache.forget("a")
    cache.forget("nobody")
    check("get('a') after forget('a')", "a", 5, 1)
    del answers["a"]
    now[0] = 200
    check("get('a') is too old, but load crashes", "a", 5, 1)
    check("get('a') again, load still crashes", "a", 5, 1)
    answers["a"] = 6
    check("get('a') when load works again", "a", 6, 1)
    t.current = "get('x'): load crashes, and there is no old answer"
    try:
        got = cache.get("x")
        t.fail(t.current, f"the exception should come through, got {got!r}")
    except ConnectionError:
        pass
    answers["x"] = 8
    check("get('x') after a crash", "x", 8, 1)
    t.current = "a second Cached(...): get('x')"
    got = Cached(lambda key: "other", 10, lambda: now[0]).get("x")
    t.ok(t.current, got == "other", f"expected 'other', got {got!r}: two objects share their answers")


def _test_chain(t):
    log = []

    def note(name):
        def layer(request, following):
            log.append(f"{name} in")
            answer = following(request)
            log.append(f"{name} out")
            return answer
        return layer

    def guard(request, following):
        return following(request) if request != "bad" else "403"

    def twice(request, following):
        return following(request) + following(request)

    def louder(request, following):
        return following(request.upper()) + "!"

    def last(request):
        log.append("last")
        return f"<{request}>"
    for label, layers, request, expected, order in (
            ("chain([], last)('hi')", [], "hi", "<hi>", ["last"]),
            ("chain([A, B, C], last)('hi')", [note("A"), note("B"), note("C")], "hi", "<hi>", ["A in", "B in", "C in", "last", "C out", "B out", "A out"]),
            ("chain([A, guard, B], last)('bad'): guard answers on its own", [note("A"), guard, note("B")], "bad", "403", ["A in", "A out"]),
            ("chain([A, guard, B], last)('ok')", [note("A"), guard, note("B")], "ok", "<ok>", ["A in", "B in", "last", "B out", "A out"]),
            ("chain([louder, A], last)('hi'): the layer changes the request and the answer", [louder, note("A")], "hi", "<HI>!", ["A in", "last", "A out"]),
            ("chain([twice, A], last)('hi'): a layer calls following two times", [twice, note("A")], "hi", "<hi><hi>", ["A in", "last", "A out"] * 2)):
        t.current = label
        func = chain(layers, last)
        t.ok(label, callable(func), f"expected a function, got {func!r}")
        t.ok(label, not log, "chain itself must not call anything yet")
        if t.problem:
            return
        for time in ("", " a second time"):
            log.clear()
            got = func(request)
            t.ok(label + time, got == expected, f"expected {expected!r}, got {got!r}")
            t.ok(label + time, log == order, f"the calls should be {order}, but they were {log}")
        log.clear()


def _test_workshop(t):
    workshop, built = Workshop(), []

    def make(name):
        built.append(name)
        return [name]

    def add(name, build):
        t.current = f"add({name!r}, ...)"
        workshop.add(name, build)
    add("app", lambda database, mail: (make("app"), database, mail))
    add("mail", lambda settings: (make("mail"), settings))
    add("database", lambda settings: (make("database"), settings))
    add("settings", lambda: make("settings"))
    add("nothing", lambda: built.append("nothing"))
    t.ok("four times add", not built, f"add must not build anything yet, but it built {built}")
    t.current = "get('app')"
    app = workshop.get("app")
    t.ok("get('app')", isinstance(app, tuple) and app[0] == ["app"] and app[1][0] == ["database"] and app[2][0] == ["mail"], f"app should get the database first and then the mail, got {app!r}")
    if t.problem:
        return
    t.ok("get('app')", sorted(built) == ["app", "database", "mail", "settings"], f"everything should be built once, but it was {built}")
    t.ok("get('app')", app[1][1] is app[2][1] is workshop.get("settings"), "the database and the mail should share the same settings object")
    t.ok("get('app') again", workshop.get("app") is app and len(built) == 4, "the second get should return the same object")
    t.ok("get('nothing') twice, build returns None", workshop.get("nothing") is workshop.get("nothing") is None and built.count("nothing") == 1, "it was built a second time")
    _raises(t, "get('car'), a name that nobody added", workshop.get, "car")
    add("wheel", lambda rubber: rubber)
    _raises(t, "get('wheel'), it needs 'rubber', which nobody added", workshop.get, "wheel")
    add("rubber", lambda: "rubber!")
    t.current = "get('wheel') after add('rubber', ...)"
    t.ok(t.current, workshop.get("wheel") == "rubber!", "now it should work")
    add("hen", lambda egg: egg)
    add("egg", lambda nest: nest)
    add("nest", lambda hen: hen)
    add("self", lambda self: self)
    for name in ("hen", "nest", "hen", "self"):
        _raises(t, f"get({name!r}): hen needs egg, egg needs nest, nest needs hen; self needs self", workshop.get, name)
    _raises(t, "a second, empty Workshop(): get('settings')", Workshop().get, "settings")


if __name__ == "__main__":
    if "--bot" in sys.argv:
        run_bot()
        raise SystemExit
    _check_all("Topic 66", [
        (lowest_price, _test_price, (), ()),
        (Machine, _test_machine, (), ()),
        (Box, _test_box, (), ()),
        (Bell, _test_bell, (), ()),
        (Commands, _test_commands, (), ()),
        (History, _test_history, (), ()),
        (remind, _test_remind, (), ()),
        (Cached, _test_cached, (), ("time",)),
        (chain, _test_chain, (), ()),
        (Workshop, _test_workshop, (), ()),
    ])
