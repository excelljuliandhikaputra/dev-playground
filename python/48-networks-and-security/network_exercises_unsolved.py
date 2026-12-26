"""
Topic 48 - Networks and Security Exercises (UNSOLVED)
Topik 48 - Latihan Jaringan dan Keamanan (BELUM DIKERJAKAN)
===========================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python network_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python network_exercises_solved.py --live
       A real server and a real client then talk to each other on your PC, with YOUR functions,
       and somebody tries to guess a password.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python network_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python network_exercises_solved.py --live
       Server dan client sungguhan lalu saling berbicara di PC-mu, memakai fungsi BUATANMU,
       dan ada yang mencoba menebak password.

Rules / Aturan:
    - Only use plain Python and Topic 01-48 material, not the module ipaddress.
      Hanya pakai Python biasa dan materi Topik 01-48, bukan modul ipaddress.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as network_exercises_solved.py.
Simpan jawabanmu sebagai network_exercises_solved.py.
"""

import hashlib
import hmac
import secrets
import socket
import sys
import threading
from collections import deque


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def ip_to_number(ip):
    """
    Exercise 1 / Soal 1: Four numbers are one.
    EN: An IP address is one number with 32 bits, written as 4 bytes with dots. The first byte is the most
        important one. Return the number.
    ID: Alamat IP adalah satu angka 32 bit, ditulis sebagai 4 byte dengan titik. Byte pertama adalah yang
        paling bernilai. Kembalikan angkanya.
    Example / Contoh: ip_to_number("0.0.1.2")   -> 258        ip_to_number("192.168.1.10")   -> 3232235786
    """
    pass


def same_network(ip_a, ip_b, bits):
    """
    Exercise 2 / Soal 2: Neighbor, or far away?
    EN: Two addresses are in the same network if their first `bits` bits (0 to 32) are equal. Return True or
        False. Your PC asks this question for every packet: send it directly, or give it to the router?
    ID: Dua alamat berada di jaringan yang sama kalau `bits` bit pertamanya (0 sampai 32) sama. Kembalikan
        True atau False. PC-mu menanyakan ini untuk setiap paket: kirim langsung, atau serahkan ke router?
    Example / Contoh: same_network("192.168.1.10", "192.168.1.200", 24)   -> True
                      same_network("192.168.1.10", "192.168.1.200", 25)   -> False
    """
    pass


def network_facts(text):
    """
    Exercise 3 / Soal 3: The question in every network exam.
    EN: text is an address with its number of network bits (1 to 30), like "192.168.1.77/26". Return a dict
        with, in this order:
            "network"     the first address of the network, as text
            "broadcast"   the last address of the network, as text
            "hosts"       how many devices fit in (the first and the last address can't be used)
    ID: text adalah alamat dengan jumlah bit jaringannya (1 sampai 30), seperti "192.168.1.77/26". Kembalikan
        dict berisi, dengan urutan ini: "network" (alamat pertama jaringan, sebagai teks), "broadcast" (alamat
        terakhir jaringan, sebagai teks), dan "hosts" (berapa perangkat yang muat; alamat pertama dan terakhir
        tidak bisa dipakai).
    Example / Contoh: network_facts("192.168.1.77/26")
                      -> {"network": "192.168.1.64", "broadcast": "192.168.1.127", "hosts": 62}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def best_route(routes, ip):
    """
    Exercise 4 / Soal 4: What a router does all day.
    EN: routes is a list of tuples (network, where to send it), like ("10.0.0.0/8", "Surabaya"). Several
        networks can contain the address `ip`. Then the most exact one wins: the one with the most network
        bits. Return where to send it, or None if nothing fits.
    ID: routes adalah list berisi tuple (jaringan, tujuan kirim), seperti ("10.0.0.0/8", "Surabaya"). Beberapa
        jaringan bisa memuat alamat `ip`. Yang menang adalah yang paling spesifik: yang bit jaringannya paling
        banyak. Kembalikan tujuan kirimnya, atau None kalau tidak ada yang cocok.
    """
    pass


class LineReader:
    """
    Exercise 5 / Soal 5: The network cuts wherever it wants.
    EN: A connection delivers bytes, not messages. One message per line was sent, but it arrives in pieces:
        half a line, or three lines at once. reader = LineReader()
        reader.feed(data)   takes the next piece (bytes) and returns a list with all lines (str, UTF-8) that
                            are complete now, without the end of the line. What is not complete is kept for
                            the next call.
        A line ends with b"\\n". If there is a b"\\r" right before it, that belongs to the end, too. Careful:
        a cut can go through the
        middle of a letter like "é"!
    ID: Sebuah koneksi mengantar byte, bukan pesan. Satu pesan per baris dikirim, tapi tibanya
        terpotong-potong: setengah baris, atau tiga baris sekaligus.
        reader = LineReader()
        reader.feed(data)   menerima potongan berikutnya (bytes) dan mengembalikan list berisi semua baris
                            (str, UTF-8) yang sekarang sudah lengkap, tanpa akhir barisnya. Yang belum lengkap
                            disimpan untuk panggilan berikutnya.
        Sebuah baris diakhiri b"\\n". Kalau tepat sebelumnya ada b"\\r", itu juga bagian dari akhir baris.
        Hati-hati: potongannya bisa jatuh
        di tengah huruf seperti "é"!
    """
    pass


def parse_request(data):
    """
    Exercise 6 / Soal 6: Read what a browser really sends.
    EN: data is everything (bytes) that has arrived so far:
            POST /tasks HTTP/1.1\\r\\n         method, path, version
            Host: localhost\\r\\n              any number of headers, "name: value"
            Content-Length: 5\\r\\n
            \\r\\n                             an empty line
            hello                            the body, exactly Content-Length bytes
        Return a dict with "method", "path", "headers" (a dict; names in lower case, because upper and lower
        case don't matter there) and "body"
        (bytes). Without Content-Length, the body is empty. If the request is not complete yet, return None. A
        value may contain ": ".
    ID: data adalah semua byte yang sudah tiba sejauh ini, dengan bentuk seperti di atas: method, path, dan
        versi; header dalam jumlah bebas; satu baris kosong; lalu body sepanjang tepat Content-Length byte.
        Kembalikan dict berisi "method", "path", "headers" (dict; namanya dalam huruf kecil, karena di sana
        besar kecilnya huruf tidak penting) dan
        "body" (bytes). Tanpa Content-Length, body-nya kosong. Kalau request-nya belum lengkap, kembalikan
        None. Sebuah nilai boleh berisi ": ".
    """
    pass


def store_password(password, salt, rounds):
    """
    Exercise 7 / Soal 7: Never save a password.
    EN: Save only what you need to CHECK a password. Calculate hashlib.pbkdf2_hmac with "sha256", the password
        (as UTF-8 bytes), the salt (bytes) and
        rounds. Return one text with three parts:  rounds$salt$result   (salt and result as hex).
    ID: Simpan hanya yang kamu perlukan untuk MEMERIKSA password. Hitung hashlib.pbkdf2_hmac dengan "sha256",
        password-nya (sebagai byte UTF-8), salt
        (bytes), dan rounds. Kembalikan satu teks dengan tiga bagian:  rounds$salt$hasil   (salt dan hasil dalam hex).
    Example / Contoh: store_password("rahasia", b"ab", 1000)   -> "1000$6162$..."
    """
    pass


def check_password(password, stored):
    """
    Exercise 8 / Soal 8: Is it the right one?
    EN: stored is a text from Exercise 7. Return True if password is the right one, else False. Use the salt
        and the rounds from the text, and compare with hmac.compare_digest instead of ==.
    ID: stored adalah teks dari Soal 7. Kembalikan True kalau password-nya benar, selain itu False. Pakai salt
        dan rounds dari teks itu, dan bandingkan dengan hmac.compare_digest, bukan ==.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

class Tickets:
    """
    Exercise 9 / Soal 9 (Challenge): A ticket nobody can fake.
    EN: After the login, the client gets a ticket and shows it with every request. The server doesn't need to
        remember anything.
        tickets = Tickets(secret)         secret: bytes that only the server knows
        tickets.make(name, until)         a text  name.until.signature   (until is a whole number: seconds)
                                          signature = HMAC with SHA-256 of the bytes of "name.until", as hex
        tickets.read(ticket, now)         the name, if the signature is right and now is not later than until.
                                          Otherwise None, whatever nonsense the ticket is. Compare with
                                          hmac.compare_digest.
        A name may contain dots. The client can read the ticket, but not change it!
    ID: Setelah login, client mendapat tiket dan menunjukkannya di setiap request. Server tidak perlu
        mengingat apa pun.
        tickets = Tickets(secret)         secret: bytes yang hanya diketahui server
        tickets.make(name, until)         teks  name.until.signature   (until adalah bilangan bulat: detik)
                                          signature = HMAC dengan SHA-256 dari byte "name.until", dalam hex
        tickets.read(ticket, now)         namanya, kalau signature-nya benar dan now tidak melewati until.
                                          Selain itu None, seaneh apa pun isi tiketnya. Bandingkan dengan
                                          hmac.compare_digest.
        Nama boleh berisi titik. Client bisa membaca tiketnya, tapi tidak bisa mengubahnya!
    """
    pass


class Guard:
    """
    Exercise 10 / Soal 10 (Challenge): Not so fast.
    EN: Whoever may try passwords without a limit finds one some day.
        guard = Guard(limit, seconds)
        guard.allow(who, now)      True, if `who` has had fewer than `limit` allowed tries in the last
                                   `seconds` seconds, else False. A try exactly `seconds` ago no longer
                                   counts. Refused tries don't count. Everybody is counted alone.
        now never goes backwards.
    ID: Siapa pun yang boleh mencoba password tanpa batas akan menemukannya suatu hari.
        guard = Guard(limit, seconds)
        guard.allow(who, now)      True, kalau `who` mendapat kurang dari `limit` percobaan yang diizinkan
                                   dalam `seconds` detik terakhir, selain itu False. Percobaan yang tepat
                                   `seconds` detik lalu tidak dihitung lagi. Percobaan yang ditolak tidak
                                   dihitung. Setiap orang dihitung sendiri.
        now tidak pernah mundur.
    """
    pass


# ---------------------------------------------------------------------------
# LIVE (finished) / SUNGGUHAN (sudah jadi)
# EN/ID: python network_exercises_solved.py --live
# EN: The server only listens on 127.0.0.1: nobody outside your PC can reach it.
# ID: Server ini hanya mendengarkan di 127.0.0.1: tidak ada yang bisa menghubunginya dari luar PC-mu.
# ---------------------------------------------------------------------------

def serve(listener, users, tickets, guard):
    clock = 0
    connection, _ = listener.accept()
    with connection:
        reader = LineReader()
        while piece := connection.recv(1024):
            for line in reader.feed(piece):
                clock += 1
                command, _, rest = line.partition(" ")
                if command == "LOGIN":
                    name, _, password = rest.partition(" ")
                    if not guard.allow(name, clock):
                        answer = "ERROR too many tries, wait a moment"
                    elif name in users and check_password(password, users[name]):
                        answer = "TICKET " + tickets.make(name, clock + 100)
                    else:
                        answer = "ERROR wrong name or password"
                else:
                    name = tickets.read(rest, clock)
                    answer = f"HELLO {name}, only you can see this" if name else "ERROR this ticket is not valid"
                connection.sendall(answer.encode("utf-8") + b"\n")


def live():
    users = {name: store_password(password, secrets.token_bytes(16), 200_000) for name, password in (("ani", "kopi-susu-3"), ("budi", "nasi goreng é"))}
    print("In the server's list of users / Di daftar pengguna server:")
    print(f"  ani: {users['ani'][:60]}...\n")
    listener = socket.create_server(("127.0.0.1", 0))
    threading.Thread(target=serve, args=(listener, users, Tickets(secrets.token_bytes(32)), Guard(3, 60)), daemon=True).start()
    with listener, socket.create_connection(listener.getsockname(), timeout=10) as client:
        reader, waiting = LineReader(), []

        def ask(text):
            for byte in text.encode("utf-8") + b"\n":
                client.sendall(bytes([byte]))             # EN: the worst network of the world / ID: jaringan terburuk di dunia
            while not waiting:
                piece = client.recv(5)
                if not piece:
                    raise ConnectionError("the server has hung up / server menutup koneksi")
                waiting.extend(reader.feed(piece))
            answer = waiting.pop(0)
            print(f"  > {text[:44]:<46}< {answer[:60]}")
            return answer

        ticket = ask("LOGIN budi nasi goreng é").partition(" ")[2]
        ask("SHOW " + ticket)
        ask("SHOW ani" + ticket[4:])
        for guess in ("123456", "password", "ani123", "kopi-susu-3"):
            ask("LOGIN ani " + guess)
    print("\nThe last password was right, but the guard had already closed the door.")
    print("Password terakhir benar, tapi penjaganya sudah menutup pintu.")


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

import random


def _show(t, label, expected, got):
    problem = _difference(expected, got)
    t.ok(label, problem is None, problem)


def _dotted(number):
    return ".".join(str(number >> shift & 255) for shift in (24, 16, 8, 0))


def _test_number(t):
    rng = random.Random(1)
    for number in (258, 3232235786, 0, 2 ** 32 - 1, 2130706433, *(rng.getrandbits(32) for _ in range(5))):
        t.case(f"ip_to_number({_dotted(number)!r})", ip_to_number, (_dotted(number),), number)


def _test_same(t):
    rng = random.Random(2)
    cases = [("192.168.1.10", "192.168.1.200", 24), ("192.168.1.10", "192.168.1.200", 25), ("1.2.3.4", "200.2.3.4", 0), ("1.2.3.4", "1.2.3.4", 32), ("1.2.3.4", "1.2.3.5", 32), ("1.2.3.4", "1.2.3.5", 31), ("10.1.0.0", "10.2.0.0", 8)]
    for _ in range(12):
        number, bit = rng.getrandbits(32), rng.randrange(32)
        cases.append((_dotted(number), _dotted(number ^ 1 << bit), 32 - bit - rng.randint(0, 1)))
    for a, b, bits in cases:
        one, two = (f"{int.from_bytes(bytes(int(part) for part in ip.split('.')), 'big'):032b}" for ip in (a, b))
        t.case(f"same_network({a!r}, {b!r}, {bits})", same_network, (a, b, bits), one[:bits] == two[:bits])


def _test_facts(t):
    rng = random.Random(3)
    cases = ["192.168.1.77/26", "192.168.1.64/26", "192.168.1.127/26", "10.20.30.40/8", "172.16.99.1/20", "200.1.2.3/30", "129.0.0.1/1"] + [f"{_dotted(rng.getrandbits(32))}/{rng.randint(1, 30)}" for _ in range(6)]
    for text in cases:
        ip, bits = text.split("/")
        digits = "".join(f"{int(part):08b}" for part in ip.split("."))[:int(bits)]
        t.case(f"network_facts({text!r})", network_facts, (text,), {"network": _dotted(int(digits.ljust(32, "0"), 2)), "broadcast": _dotted(int(digits.ljust(32, "1"), 2)), "hosts": 2 ** (32 - int(bits)) - 2})


def _test_route(t):
    routes = [("10.0.0.0/8", "Surabaya"), ("10.1.0.0/16", "Malang"), ("10.1.2.0/24", "Kediri"), ("192.168.0.0/16", "home")]
    for table in (routes, routes[::-1], [*routes, ("0.0.0.0/0", "internet")], [("0.0.0.0/0", "internet"), *routes]):
        everywhere = "internet" if ("0.0.0.0/0", "internet") in table else None
        for ip, where in (("10.1.2.3", "Kediri"), ("10.1.3.3", "Malang"), ("10.9.9.9", "Surabaya"), ("192.168.7.7", "home"), ("8.8.8.8", everywhere)):
            t.case(f"best_route({table}, {ip!r})", best_route, (table, ip), where)
    t.case("best_route([], '1.2.3.4')", best_route, ([], "1.2.3.4"), None)


def _test_reader(t):
    rng = random.Random(4)
    message = "halo\ncafé é 😀\r\n\nsatu\rdua\nakhir".encode("utf-8")
    plans = [[b"halo\n"], [b"ha", b"lo\n"], [b"a\nb\nc\n"], [b"a\nb", b"c\n", b"", b"\n"], [b"a\r", b"\nb\n"], [message[i:i + 1] for i in range(len(message))]]
    for _ in range(6):
        cuts = sorted(rng.sample(range(1, len(message)), 4))
        plans.append([message[a:b] for a, b in zip([0, *cuts], [*cuts, len(message)])])
    for plan in plans:
        t.current = "LineReader()"
        reader, other, so_far, returned = LineReader(), LineReader(), b"", 0
        for number, piece in enumerate(plan):
            so_far += piece
            complete = [line[:-1] if line.endswith(b"\r") else line for line in so_far.split(b"\n")[:-1]]
            label = f"feed({piece})" + (f"   after {plan[:number]}" if number else "") if len(plan) < 9 else f"feed, byte {number + 1} of {message}"
            t.current = label
            _show(t, label, [line.decode("utf-8") for line in complete[returned:]], reader.feed(piece))
            if t.problem:
                return
            returned = len(complete)
        t.current = "a second LineReader must not know the first one"
        _show(t, t.current, ["x"], other.feed(b"x\n"))


def _test_request(t):
    post = b"POST /tasks HTTP/1.1\r\nHost: localhost\r\nContent-Length: 5\r\n\r\nhello"
    answer = {"method": "POST", "path": "/tasks", "headers": {"host": "localhost", "content-length": "5"}, "body": b"hello"}
    get = b"GET /?a=1 HTTP/1.1\r\nHost: 127.0.0.1:8000\r\nX-Note: time: 10:30\r\n\r\n"
    cases = [(post, answer), (get, {"method": "GET", "path": "/?a=1", "headers": {"host": "127.0.0.1:8000", "x-note": "time: 10:30"}, "body": b""}), (post + b"GET / HT", answer),
             (b"GET / HTTP/1.1\r\n\r\n", {"method": "GET", "path": "/", "headers": {}, "body": b""}),
             (b"PUT /x HTTP/1.1\r\nCONTENT-LENGTH: 10\r\nHost:a\r\n\r\na\r\n\r\nb\xff\x00zz", {"method": "PUT", "path": "/x", "headers": {"content-length": "10", "host": "a"}, "body": b"a\r\n\r\nb\xff\x00zz"[:10]}),
             (post[:-1], None), (post[:-5], None), (post[:30], None), (b"", None), (get[:-2], None)]
    for data, expected in cases:
        t.case(f"parse_request({data})", parse_request, (data,), expected)


def _stored(password, salt, rounds):
    return f"{rounds}${salt.hex()}${hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, rounds).hex()}"


_PASSWORDS = [("rahasia", b"ab", 1000), ("rahasia", b"cd", 1000), ("rahasia", b"ab", 1001), ("nasi goreng é", bytes(range(16)), 500), ("", b"\x00", 10), ("a$b$c", b"$", 20)]


def _test_store(t):
    for password, salt, rounds in _PASSWORDS:
        t.case(f"store_password({password!r}, {salt}, {rounds})", store_password, (password, salt, rounds), _stored(password, salt, rounds))


def _test_check(t):
    for password, salt, rounds in _PASSWORDS:
        stored = _stored(password, salt, rounds)
        for guess in (password, password + "x", password.upper() + "!", "salah"):
            t.case(f"check_password({guess!r}, {stored[:40] + '...'!r})", check_password, (guess, stored), guess == password)


def _test_tickets(t):
    secret = b"only the server knows this"
    tickets = Tickets(secret)
    for name, until in (("ani", 1000), ("budi.s", 5), ("é", 0)):
        text = f"{name}.{until}"
        ticket = f"{text}.{hmac.new(secret, text.encode('utf-8'), 'sha256').hexdigest()}"
        t.current = f"make({name!r}, {until})"
        _show(t, t.current, ticket, tickets.make(name, until))
        for now, expected in ((until - 1, name), (until, name), (until + 1, None)):
            t.current = f"read(ticket of {name!r} until {until}, now={now})"
            _show(t, t.current, expected, tickets.read(ticket, now))
        for bad, reason in ((ticket.replace(name, "admin", 1), "another name"), (ticket.replace(f".{until}.", ".9999."), "a later end"), (ticket[:-1] + ("0" if ticket[-1] != "0" else "1"), "the last character changed"), (ticket[:-1], "one character is missing"),
                            (f"{text}.", "no signature"), (text, "no signature"), ("", "empty"), ("....", "only dots"), ("nasi", "no dots"), (f"{text}.é", "é as signature"), (Tickets(b"other").make(name, until), "signed with another secret")):
            t.current = f"read({bad[:50]!r}, 0)   ({reason})"
            _show(t, t.current, None, tickets.read(bad, 0))


def _test_guard(t):
    rng = random.Random(5)
    plans = [(2, 10, [("ani", now) for now in (0, 1, 2, 9, 10, 11, 12, 20, 21)]), (1, 5, [("ani", 0), ("budi", 0), ("ani", 4), ("budi", 5), ("ani", 5)]), (3, 60, [("x", 7)] * 5)]
    for _ in range(5):
        now, plan = 0, []
        for _ in range(40):
            now += rng.choice((0, 1, 1, 2, 5))
            plan.append((rng.choice(("ani", "budi")), now))
        plans.append((rng.randint(1, 4), rng.randint(3, 12), plan))
    for limit, seconds, plan in plans:
        t.current = f"Guard({limit}, {seconds})"
        guard, allowed = Guard(limit, seconds), []
        for number, (who, now) in enumerate(plan):
            expected = sum(name == who and now - moment < seconds for name, moment in allowed) < limit
            t.current = f"Guard({limit}, {seconds}): allow({who!r}, {now}), allowed so far: {allowed[-6:]}"
            _show(t, t.current, expected, guard.allow(who, now))
            if t.problem:
                return
            if expected:
                allowed.append((who, now))


if __name__ == "__main__":
    if "--live" in sys.argv:
        live()
        raise SystemExit
    _check_all("Topic 48", [
        (ip_to_number, _test_number, (), ("ip_address", "IPv4Address", "inet_aton")),
        (same_network, _test_same, (), ()),
        (network_facts, _test_facts, (), ("ip_network", "IPv4Network", "ip_interface")),
        (best_route, _test_route, (), ()),
        (LineReader, _test_reader, (), ()),
        (parse_request, _test_request, (), ()),
        (store_password, _test_store, (), ()),
        (check_password, _test_check, ("compare_digest",), ()),
        (Tickets, _test_tickets, ("compare_digest",), ()),
        (Guard, _test_guard, (), ()),
    ])
