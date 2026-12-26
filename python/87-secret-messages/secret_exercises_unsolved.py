"""
Topic 87 - Secret Messages Exercises (UNSOLVED)
Topik 87 - Latihan Pesan Rahasia (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python secret_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python secret_exercises_solved.py --crack
       The program encrypts a text with a random key that it doesn't tell you, and your functions find the key.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python secret_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python secret_exercises_solved.py --crack
       Programnya mengenkripsi sebuah teks dengan kunci acak yang tidak diberitahukan kepadamu, dan fungsi
       buatanmu menemukan kuncinya.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - These are exercises. For real secrets, always use a well-tested library, never your own code.
      Ini latihan. Untuk rahasia yang sebenarnya, selalu pakai library yang sudah teruji, jangan pernah kode
      buatan sendiri.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as secret_exercises_solved.py. / Simpan jawabanmu sebagai secret_exercises_solved.py.
"""

import base64
import hashlib
import hmac
import random
import sys

ABC = "abcdefghijklmnopqrstuvwxyz"
# How many of 1,000 letters are an a, a b, ...? (counted in the Indonesian texts of this course)
# Dari 1.000 huruf, berapa yang a, b, ...? (dihitung di teks bahasa Indonesia kursus ini)
COMMON = {'a': 191, 'b': 33, 'c': 8, 'd': 40, 'e': 77, 'f': 4, 'g': 38, 'h': 26, 'i': 77, 'j': 9, 'k': 43, 'l': 40, 'm': 44, 'n': 93, 'o': 17, 'p': 29, 'q': 1, 'r': 45, 's': 44, 't': 56, 'u': 54, 'v': 1, 'w': 3, 'x': 1, 'y': 25, 'z': 1}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def caesar(text, shift):
    """
    Exercise 1 / Soal 1: Julius Caesar's secret.
    EN: Move every letter `shift` places further in the alphabet; after z it goes on with a. Capital letters
        stay capital letters, and all other signs stay as they are. shift can be negative or larger than 26.
    ID: Geser setiap huruf `shift` tempat lebih jauh di alfabet; setelah z lanjut lagi dengan a. Huruf besar
        tetap huruf besar, dan semua tanda lain tetap seperti semula. shift bisa negatif atau lebih besar dari
        26.
    Example / Contoh: caesar("Zoo, abc!", 3)   -> "Crr, def!"
    """
    pass


def break_caesar(text, common):
    """
    Exercise 2 / Soal 2: 25 tries are enough.
    EN: text was encrypted with caesar and an unknown shift from 0 to 25. common is a dictionary: letter ->
        how frequent it is in the language. For every possible shift, undo it and add up common[letter] for
        all letters of the result (small letters; count a letter each time). The largest sum wins; if several
        are equal, the smallest shift. Return a tuple: (shift that was used for encrypting, readable text).
    ID: text dienkripsi dengan caesar dan shift yang tidak diketahui, dari 0 sampai 25. common adalah
        dictionary: huruf -> seberapa sering ia muncul di bahasa itu. Untuk setiap shift yang mungkin,
        batalkan, lalu jumlahkan common[huruf] untuk semua huruf dari hasilnya (huruf kecil; hitung setiap
        kali muncul). Jumlah terbesar menang; kalau beberapa sama, shift terkecil. Kembalikan tuple: (shift
        yang dipakai saat mengenkripsi, teks yang bisa dibaca).
    Example / Contoh: break_caesar("Pdndq qdvl", COMMON)   -> (3, "Makan nasi")
    """
    pass


def cheaters(games):
    """
    Exercise 3 / Soal 3: Heads or tails over the phone. (commitment)
    EN: Before you guess, the other player sends a promise: the SHA-256 hash (hexadecimal) of "side:salt" as
        UTF-8, for example of "heads:k7Qz". After your guess, they tell you side and salt, and you can check
        that they haven't changed their mind. games is a list of tuples (player, promise, side, salt). Return
        the list of the players whose promise doesn't fit, in the given order, each only once.
    ID: Sebelum kamu menebak, pemain lain mengirim janji: hash SHA-256 (heksadesimal) dari "side:salt" sebagai
        UTF-8, misalnya dari "heads:k7Qz". Setelah kamu menebak, ia memberi tahu side dan salt, dan kamu bisa
        memeriksa bahwa ia tidak berubah pikiran. games adalah list berisi tuple (player, promise, side,
        salt). Kembalikan list berisi pemain yang janjinya tidak cocok, sesuai urutan yang diberikan,
        masing-masing hanya sekali.
    Example / Contoh: cheaters([("Ani", hashlib.sha256(b"heads:x1").hexdigest(), "tails", "x1")])   -> ["Ani"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def vigenere(text, key, direction):
    """
    Exercise 4 / Soal 4: Every letter gets another shift.
    EN: key is a word in small letters. The first letter of the text is moved by the first letter of the key
        (a = 0, b = 1, c = 2, ...), the second letter by the second one, and so on; after the last letter of
        the key it begins again. Only letters of the text use up a letter of the key. direction is 1 for
        encrypting and -1 for decrypting. Capital letters and other signs stay as in Exercise 1.
    ID: key adalah kata berhuruf kecil. Huruf pertama teks digeser sesuai huruf pertama key (a = 0, b = 1, c =
        2, ...), huruf kedua sesuai yang kedua, dan seterusnya; setelah huruf terakhir key, mulai lagi dari
        awal. Hanya huruf dari teks yang menghabiskan satu huruf key. direction bernilai 1 untuk mengenkripsi
        dan -1 untuk mendekripsi. Huruf besar dan tanda lain seperti di Soal 1.
    Example / Contoh: vigenere("Aa a, zz!", "abc", 1)   -> "Ab c, za!"
    """
    pass


def same_key_twice(first, second, known):
    """
    Exercise 5 / Soal 5: The perfect secret and the mistake that breaks it.
    EN: A key of random bytes, as long as the message, combined with ^ (XOR), can't be broken, if it is used
        ONLY ONCE. first and second are two encrypted messages (bytes), and both were made with the same key
        from its beginning. You know the readable text of the first one: known (bytes). Return the readable
        bytes of the second one, as far as you can find them.
    ID: Kunci dari byte acak, sepanjang pesannya, yang digabungkan dengan ^ (XOR), tidak bisa dibongkar, kalau
        dipakai HANYA SEKALI. first dan second adalah dua pesan terenkripsi (bytes), dan keduanya dibuat
        dengan kunci yang sama dari awalnya. Kamu tahu teks asli yang pertama: known (bytes). Kembalikan byte
        asli dari yang kedua, sejauh yang bisa kamu temukan.
    Example / Contoh: same_key_twice(bytes([9, 9]), bytes([8, 8, 8]), b"AB")   -> b"@C"
    """
    pass


def agree(prime, base, my_secret, their_number):
    """
    Exercise 6 / Soal 6: A common secret, although everybody is listening. (Diffie-Hellman)
    EN: Everybody knows prime and base. You send base to the power of my_secret, and only the rest after
        dividing by prime. The other one does the same with their own secret; that is their_number. Both can
        now calculate the same common secret: the number that they received to the power of their own secret,
        again only the rest after dividing by prime. Return a tuple: (number that you send, common secret).
        The numbers can have 600 digits.
    ID: Semua orang tahu prime dan base. Kamu mengirim base pangkat my_secret, dan hanya sisanya setelah
        dibagi prime. Yang lain melakukan hal yang sama dengan rahasianya sendiri; itulah their_number.
        Sekarang keduanya bisa menghitung rahasia bersama yang sama: angka yang diterima pangkat rahasianya
        sendiri, lagi-lagi hanya sisanya setelah dibagi prime. Kembalikan tuple: (angka yang kamu kirim,
        rahasia bersama). Angkanya bisa punya 600 digit.
    Example / Contoh: agree(23, 5, 6, 19)   -> (8, 2)
    """
    pass


def phone_code(secret, moment, digits):
    """
    Exercise 7 / Soal 7: The six digits in your authenticator app. (TOTP)
    EN: The app and the website share a secret, a text in base32. This is how both get the same code without
        talking to each other:
            1. Remove the spaces from secret, make capital letters, and decode it with base64.b32decode. Its
               length must be a multiple of 8: fill it up with "=".
            2. counter = moment // 30 (moment = seconds since 1970), as 8 bytes, the largest byte first.
            3. Calculate the HMAC of these 8 bytes with the decoded secret and "sha1": 20 bytes.
            4. The last byte % 16 is a place. Take the 4 bytes from this place on as a number (largest byte
               first), % 2 ** 31.
            5. The code is the last `digits` digits of this number, with zeros at the beginning if necessary.
        Return the code as a text.
    ID: Aplikasi dan situsnya berbagi sebuah rahasia, teks dalam base32. Beginilah cara keduanya mendapat kode
        yang sama tanpa saling berbicara:
            1. Hapus spasi dari secret, jadikan huruf besar, dan decode dengan base64.b32decode. Panjangnya
               harus kelipatan 8: isi dengan "=".
            2. counter = moment // 30 (moment = detik sejak 1970), sebagai 8 byte, byte terbesar dulu.
            3. Hitung HMAC dari 8 byte ini dengan rahasia yang sudah di-decode dan "sha1": 20 byte.
            4. Byte terakhir % 16 adalah sebuah tempat. Ambil 4 byte mulai dari tempat ini sebagai angka (byte
               terbesar dulu), % 2 ** 31.
            5. Kodenya adalah `digits` digit terakhir dari angka ini, dengan nol di depan kalau perlu.
        Kembalikan kodenya sebagai teks.
    Example / Contoh: phone_code("GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ", 59, 8)   -> "94287082"
    """
    pass


def next_lucky_number(numbers, size):
    """
    Exercise 8 / Soal 8: This "random" number can be guessed.
    EN: A lottery website makes its numbers like this: new = (old * a + c) % size. You know size (a prime
        number), but not a and c. numbers is the list of the last numbers, at least three, and the first two
        are different. Return the next one. (Tip: the difference of two numbers that follow each other is
        multiplied by a each time. pow(x, -1, size) gives the number that undoes a multiplication by x.)
    ID: Sebuah situs lotre membuat angkanya seperti ini: baru = (lama * a + c) % size. Kamu tahu size
        (bilangan prima), tapi tidak tahu a dan c. numbers adalah list berisi angka-angka terakhir, minimal
        tiga, dan dua yang pertama berbeda. Kembalikan angka berikutnya. (Petunjuk: selisih dua angka yang
        berurutan setiap kali dikalikan a. pow(x, -1, size) memberi angka yang membatalkan perkalian dengan
        x.)
    Example / Contoh: next_lucky_number([1, 5, 17], 101)   -> 53   (a = 3, c = 2)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def open_safe(parts, prime):
    """
    Exercise 9 / Soal 9 (Challenge): Three of five must come together. (secret sharing)
    EN: The secret is a number, hidden in a formula like secret + a * x + b * x ** 2, always with the rest
        after dividing by prime. Every person got one place x and the value of the formula there. With three
        parts the formula is clear (with two parts, everything is still possible). In general: n parts are
        enough for a formula with n numbers. parts is a list of exactly as many tuples (x, value) as
        necessary; all x are different and not 0. Return the secret, which is the value of the formula at x =
        0:
            the sum of value * product of (other x) / (other x - x) for all other parts,
        where "/ d" means: * pow(d, -1, prime), and at the end you take the rest after dividing by prime.
    ID: Rahasianya adalah sebuah angka, tersembunyi di rumus seperti secret + a * x + b * x ** 2, selalu
        dengan sisa setelah dibagi prime. Setiap orang mendapat satu tempat x dan nilai rumusnya di sana.
        Dengan tiga bagian, rumusnya jelas (dengan dua bagian, semuanya masih mungkin). Secara umum: n bagian
        cukup untuk rumus dengan n angka. parts adalah list berisi tepat sebanyak yang diperlukan tuple (x,
        value); semua x berbeda dan bukan 0. Kembalikan rahasianya, yaitu nilai rumus di x = 0:
            jumlah dari value * hasil kali (x lain) / (x lain - x) untuk semua bagian lain,
        di mana "/ d" berarti: * pow(d, -1, prime), dan di akhir kamu mengambil sisa setelah dibagi prime.
    Example / Contoh: open_safe([(1, 10), (2, 1)], 17)   -> 2   (the formula / rumusnya: 2 + 8 * x)
    """
    pass


def break_vigenere(text, longest, common):
    """
    Exercise 10 / Soal 10 (Challenge): 300 years unbroken, and you do it in a second.
    EN: text was encrypted with vigenere (direction 1) and an unknown key with at most `longest` letters. If
        you knew that the key has 4 letters, then the letters number 0, 4, 8, ... were all moved by the same
        shift, and so on: that is 4 times Exercise 2. So try every length, and compare how well the results
        fit the language (common as in Exercise 2). Be careful: if the key is "abc", then "abcabc" gives the
        same text, and longer keys always have it a little easier to fit. Return the shortest right key. The
        text has several hundred letters.
    ID: text dienkripsi dengan vigenere (direction 1) dan kunci yang tidak diketahui, paling banyak `longest`
        huruf. Kalau kamu tahu kuncinya punya 4 huruf, maka huruf nomor 0, 4, 8, ... semuanya digeser dengan
        shift yang sama, dan seterusnya: itu 4 kali Soal 2. Jadi coba setiap panjang, dan bandingkan seberapa
        cocok hasilnya dengan bahasanya (common seperti di Soal 2). Hati-hati: kalau kuncinya "abc", maka
        "abcabc" memberi teks yang sama, dan kunci yang lebih panjang selalu sedikit lebih mudah cocok.
        Kembalikan kunci benar yang terpendek. Teksnya punya beberapa ratus huruf.
    Example / Contoh: break_vigenere(vigenere(long_text, "kopi", 1), 8, COMMON)   -> "kopi"
    """
    pass


# ---------------------------------------------------------------------------
# --crack: find a key that nobody told you / temukan kunci yang tidak diberitahukan
# ---------------------------------------------------------------------------

LETTER = """Halo, ini surat rahasia dari kantin kampus. Mulai besok pagi semua mahasiswa yang datang sebelum jam tujuh mendapat kopi gratis, tetapi hanya kalau mereka
bisa menyebutkan kata sandinya. Jangan ceritakan kepada siapa pun, karena persediaan kopinya hanya cukup untuk dua puluh orang. Kalau ada yang bertanya, katakan saja bahwa
kamu datang pagi untuk belajar bersama teman. Kata sandi hari Senin adalah nama kucing penjaga perpustakaan, dan kata sandi hari Selasa adalah menu yang paling cepat habis.
Setelah membaca surat ini, simpan baik-baik atau lebih baik lagi makan suratnya, karena kertasnya dibuat dari beras. Selamat menikmati kopinya, dan jangan terlambat lagi."""


def show_crack():
    rng = random.SystemRandom()
    key = "".join(rng.choice(ABC) for _ in range(rng.randrange(3, 9)))
    secret = vigenere(LETTER, key, 1)
    print("Encrypted / terenkripsi:\n ", secret[:150].replace("\n", " "), "...")
    found = break_vigenere(secret, 10, COMMON)
    print("\nYour functions say / kata fungsi buatanmu: the key is / kuncinya", found)
    print("The real key / kunci sebenarnya          :", key)
    print("\nDecrypted / terdekripsi:\n ", vigenere(secret, found, -1)[:150].replace("\n", " "), "...")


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


def _test_caesar(t):
    for text, shift, expected in (('Zoo, abc!', 3, 'Crr, def!'), ('abc xyz', -1, 'zab wxy'), ('Python 3.12', 13, 'Clguba 3.12'), ('', 5, ''), ('Aa Zz', 26, 'Aa Zz'), ('Aa Zz', 0, 'Aa Zz'), ('Kopi & Teh', -55, 'Hlmf & Qbe'), ('été Ünal', 1, 'éué Üobm'), ('ABC', 1000, 'MNO')):
        t.case(f"caesar({text!r}, {shift})", caesar, (text, shift), expected)


def _test_break(t):
    for text, expected in (('Pdndq qdvl', (3, 'Makan nasi')), ('Svjfb bzkr svikvdl uz jkrjzle ard uvcrgre drcrd.', (17, 'Besok kita bertemu di stasiun jam delapan malam.')), ('IZMFZM KTOZ AZVZ OZXTMF, GZQH HMH GTIZM', (25, 'JANGAN LUPA BAWA PAYUNG, HARI INI HUJAN')), ('Kucing itu tidur di atas buku matematika', (0, 'Kucing itu tidur di atas buku matematika')), ('123 !', (0, '123 !'))):
        t.case(f"break_caesar({text!r}, COMMON)", break_caesar, (text, COMMON), expected)
    other = dict.fromkeys(ABC, 0) | {"z": 5, "q": 1}
    t.case(f"break_caesar('Ab-b', {other})", break_caesar, ("Ab-b", other), (2, 'Yz-z'))


def _test_cheaters(t):
    for games, expected in (([('Ani', '0dc5c07c993bc8e3ca8192a00f9dc9964cb630573f4b959f1b136458ee38b45a', 'tails', 'x1')], ['Ani']), ([('Ani', '0dc5c07c993bc8e3ca8192a00f9dc9964cb630573f4b959f1b136458ee38b45a', 'heads', 'x1'), ('Budi', '1d650a936e133303f156a17ae4a8faa2f26b0b22a9072923ea3a8b8bb79f5931', 'tails', 'ü9')], []), ([('Budi', 'b1ba24656c317f5f267de4dfd1b441372652a37562d51161b26ff09073b11afa', 'heads', 'a'), ('Ani', 'b3c41058c8e0ecc17bb8e224e516f1e28c1013cd4855c8b8dc69bff35850bb2d', 'heads', 'c'), ('Cici', 'd823403313701e60ba5b51b67262a6d594d5192405ef76a45f1a74433719a0a1', 'heads', 'd'), ('Budi', '3bba83a88438e3ac2bc53e1d0591ec8ef9a5293ec25cc9bc5c82c0c8e4a960bf', 'heads', 'e')], ['Budi', 'Ani']), ([], []), ([('Dedi', 'ABB852CFAA957B160ADC265DF247A9BDB847439A56254945C4ACEDB396E2', 'heads', 'q')], ['Dedi'])):
        t.case(f"cheaters({games})", cheaters, (games,), expected)


def _test_vigenere(t):
    for text, key, direction, expected in (('Aa a, zz!', 'abc', 1, 'Ab c, za!'), ('attackatdawn', 'lemon', 1, 'lxfopvefrnhr'), ('lxfopvefrnhr', 'lemon', -1, 'attackatdawn'), ('Kopi, teh; SUSU 2x?', 'rahasia', 1, 'Bowi, lmh; JUZU 2p?'), ('Zzz zzz', 'b', 1, 'Aaa aaa'), ('', 'x', 1, ''), ('Bcd efg', 'zy', -1, 'Cee ggi')):
        t.case(f"vigenere({text!r}, {key!r}, {direction})", vigenere, (text, key, direction), expected)


def _test_twice(t):
    for first, second, known, expected in ((b'\t\t', b'\x08\x08\x08', b'AB', b'@C'), (b'\x01\tF\xe6\xc6\x87K\xdbi\xea\xe5F\x9b\x03$\xf5;@\xbcl\xeb\xa5\xb2\xcd\xc6\x19\xd0\x04\x9c', b'\x00\x01Z\xe8\xca\xc9\x1e\xcab\xff\xa6L\x87BF\xf3*[\xfdz\xae\xbf\xa9\xd3\xcaI\xc8\x02\xd4\xb7\xf0\x02\xa0', b'Kirim uang ke Budi besok pagi', b'Jangan percaya surat itu, ya!'), (b'\x00\x01Z\xe8\xca\xc9\x1e\xcab\xff\xa6L\x87BF\xf3*[\xfdz\xae\xbf\xa9\xd3\xcaI\xc8\x02\xd4\xb7\xf0\x02\xa0', b'\x01\tF\xe6\xc6\x87K\xdbi\xea\xe5F\x9b\x03$\xf5;@\xbcl\xeb\xa5\xb2\xcd\xc6\x19\xd0\x04\x9c', b'Jangan percaya surat itu, ya! \xe2\x98\x95', b'Kirim uang ke Budi besok pagi'), (b'\x01\tF\xe6\xc6\x87K\xdbi\xea\xe5F\x9b\x03$\xf5;@\xbcl\xeb\xa5\xb2\xcd\xc6\x19\xd0\x04\x9c', b'\x00\x01Z\xe8\xca\xc9\x1e\xcab\xff\xa6L\x87BF\xf3*[\xfdz\xae\xbf\xa9\xd3\xcaI\xc8\x02\xd4\xb7\xf0\x02\xa0', b'Kirim', b'Janga'), (b'', b'abc', b'', b'')):
        t.case(f"same_key_twice({first}, {second}, {known})", same_key_twice, (first, second, known), expected)


def _test_agree(t):
    for prime, base, mine, theirs, expected in ((23, 5, 6, 19, (8, 2)), (23, 5, 15, 8, (19, 2)), (101, 2, 1, 2, (2, 2)), (7919, 7, 1234, 4620, (7138, 6924)), (65537, 3, 999, 4939, (43481, 1356))):
        t.case(f"agree({prime}, {base}, {mine}, {theirs})", agree, (prime, base, mine, theirs), expected)
    prime = 2 ** 2203 - 1       # a prime number with 664 digits / bilangan prima dengan 664 digit
    ani, budi = 3 ** 1300, 7 ** 700
    got = t.call("664 digits / digit", agree, prime, 5, ani, pow(5, budi, prime))
    t.ok("664 digits / digit", got == (pow(5, ani, prime), pow(pow(5, ani, prime), budi, prime)), "Ani and Budi don't get the same secret / Ani dan Budi tidak mendapat rahasia yang sama")


def _test_phone(t):
    for secret, moment, digits, expected in (('GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ', 59, 8, '94287082'), ('GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ', 1111111109, 8, '07081804'), ('GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ', 1111111111, 8, '14050471'), ('GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ', 1234567890, 8, '89005924'), ('GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ', 2000000000, 8, '69279037'), ('GEZD GNBV GY3T QOJQ GEZD GNBV GY3T QOJQ', 20000000000, 8, '65353130'), ('jbsw y3dp ehpk 3pxp', 1790000000, 6, '001308'), ('jbsw y3dp ehpk 3pxp', 1800000029, 6, '309848'), ('MFRGGZDFMZTQ', 1790000600, 6, '070365'), ('MFRGGZDFMZTQ', 1800000029, 6, '457740'), ('mzxw6ytboi', 1790000120, 6, '061565'), ('mzxw6ytboi', 1800000029, 6, '839849')):
        t.case(f"phone_code({secret!r}, {moment}, {digits})", phone_code, (secret, moment, digits), expected)


def _test_lucky(t):
    for numbers, size, expected in (([1, 5, 17], 101, 53), ([7, 1, 6], 11, 0), ([4, 6, 6], 13, 6), ([123456, 1664389627, 93495698, 1267708156, 993889356], 2147483647, 1248441841), ([99, 1663893, 47762240], 2147483647, 1728567349), ([50, 58, 50, 58, 50, 58], 101, 50)):
        t.case(f"next_lucky_number({numbers}, {size})", next_lucky_number, (numbers, size), expected)


def _test_safe(t):
    for parts, prime, expected in (([(1, 10), (2, 1)], 17, 2), ([(5, 42)], 101, 42), ([(2, 329), (4, 176), (5, 1188)], 1613, 1234), ([(6, 775), (1, 1494), (3, 965)], 1613, 1234), ([(1, 1), (2, 7), (3, 5)], 13, 0), ([(3, 282204476390066146302), (1, 272981104350611370514), (7, 328321336605940025038), (12, 437848879682090486388)], 170141183460469231731687303715884105727, 271828182845904523536)):
        t.case(f"open_safe({parts}, {prime})", open_safe, (parts, prime), expected)


def _test_break_vigenere(t):
    for key, longest, text in (('kopi', 8, 'Roaw, sbx aefpb bowicwp lkfx skbiqx ypuzih. Uezpq lshwu dpos gtueo birohqckp gkbv lkhpvq gtjozju tob bexjp wsclkdpb uceq qfpbsg, imdoeq rocgk yptki bmbszi lwhi wscgopjbuoc skhp akbsqxmp. Rkbvix qtzshpskb zmzosi cwpxk djv, uogmxo embgtlsopv uceqxmp pkbni mizcz icbey sck djtev dzkbv. Skzpc krp gkbv jofiixmp, skhpskb hito qirkp skaj lkhpvq dpos icbey qmvoyib ptzcobi dsbix. Ypbk gpvnw wibw Hmxwc inoair bpuk yjksbv xobyiqo embdjadozikb, six ypbk gpvnw wibw Hmvohi krptkv bmxi nixu eivwco mseid vpjsg. Hmdsair atulori cigid wcq, cwbxkb qisy-qisy pbki amlww jkwz tkux ukypv cigidbni, uogmxo zmbhpaxmp lspjid rpzs ptzkg. Hmvobid atvsybidw zwzwcgk, rpv tocokb imbzpuloi tkux.'), ('z', 5, 'Gzkn, hmh rtqzs qzgzrhz czqh jzmshm jzlotr. Ltkzh adrnj ozfh rdltz lzgzrhrvz xzmf czszmf rdadktl izl stitg ldmczozs jnoh fqzshr, sdszoh gzmxz jzkzt ldqdjz ahrz ldmxdatsjzm jzsz rzmchmxz. Izmfzm bdqhszjzm jdozcz rhzoz otm, jzqdmz odqrdchzzm jnohmxz gzmxz btjto tmstj ctz otktg nqzmf. Jzkzt zcz xzmf ad'), ('rahasia', 10, 'Yaso, avi juyal zayazis laii rafbie khmhcs. Dusaa jejor psoi jetus uayazikea paug vitrnn swjecut jsu tljbh emnuawal sogi nrsbij, tltsxi yauys sacab mwzeba iiki mvnfetctbau ksba jaudavyr. Jhnyin teyilikrn rehidr spahi pln, rajmnr plrkmdzahn cwpznfa zinpa juccp lnauc lur pblmp oiaug. Cilru hds gaeg iejbaeyh, ksbabau ssra saows sadu kalinx phga cnkur bwtaaay bwzsrmh twuae. Khts aaedp hszi Jeuif idrlhh fimr kbcavg geujsoa geypmatrkhaf, lae khts aaedp hszi Jesaki auasaz ueeu fafo prlpny kegaa hsjij. Sltwtay mlmticr sbrsb iei, ziexae bhic-jazk htsc lvbph tiib lhga uabau smzaknfa, cirvnh kwztrsuys lisuht virz blrsa. Svlhmsb mvnpkeitz kvpavyr, dhn binxau twzlrmial taxi.'), ('ab', 9, 'Hblp, ioi tusau rbhbsja easi laotjn lanpvs. Numaj bfspk qahi tenub mbhbsjsxa zaog eauaog tecemun jbm uukui mfneaqau kppj gsauit, tftbpj hbnza lamav mfrfkb bjsb mfnzecuukbn laua taodjnza. Kaogbn desiualao kfpbdb sjaqa quo, kbrfnb pfrteeibao kppjnza iaoyb cvkvp vnuul dva qumui osaog. Lamav aea zaog cestbnza, laualao sbjb bbhxa lanu eauaog qahi vnuul bflbjbr cessbmb tfmbn. Laua taodj hbrj Sfnjn bdblbh oana ludiog qeojbgb pfrquttbkbao, dbn laua taodj hbrj Sflbsb aeamai mfnv ybnh pbljnh cfpbt iacit. Sftflbh nenbbcb svrbt jnj, sjmqao bbil-bbil auav lfbjh cajk mahi nalao svrbtoyb, kbrfnb kfruatnza ei'), ('python', 6, 'Wyev, wax qnyog gyahgvp btyw xplmpb xpkibg. Zjjtp prhmd wotx qxtin byahgvhut foav btaoav qxisyjk cha gjhno arcbtwog zmip ueprbz, hriyip vncwt royps flfrzy upgn bcgfsojrdhb xprt zoasggfo. Wplzhb ptpbaoxpl dldnsy lpocp nnu, yngcgh drgqxkwnpl dvdvcwt ooany vbyhe sgaix sst wiyjf hyoav. Itsoh pbt foav zxyhncwt, rogpitu gnyy uhvjp itti qprtuu cpeb bbgji ulznyyk isehyfh hrbyg. Rogp qturv wykp Grcgg hrnaya uozp injwav nxuxnvy ilfcjqmhynpl, whb xprt zoasg ahfv Hcehgn pbtsou bcgb mnce ihzvce vldni ftiwf. Hcmlznw kxtpnry lbfni ggp, gvbntu pnxi-uhwx prtb zrqga iovz jtnw zpitu ghgymumn, zyklbn zckaofcwt kwojym koex zxyof. Hcehani kxuwxbymp ybeggfo, qpl chbtpl mlfypkuhh ypeb.'), ('kelapamuda', 10, 'Rewo, xnu mxrkx cawaecd dkvt kpnfcq kkqauh. Mgfdi lidoz pmal soqfa batuvical ypns xdtkrr stbqfxm tex tjjgb pexhlppt wisi qvltxs, fywazm sacym edlky xegewu eice xecyqvxtuey kptm mdnnmyyp. Jmhjax gprxtmedn uiaasa ecdpk tfn, zadyqa zicstduudn usaicym bdnie nuzub oqteo oup pgfxh yvlnv. Kmfdu khl ypns vhrdeyyp, kmndkkr daya nukwk olmj dmndnq tlgx uznxk liwayad vhrcexa ieyuq. Kkxl spnpc kabm Deciz ugaves npmm excsrr ptnvuja zicpjsfunakr, oac kmnd skroi wadc Veveda pdmfdh wiyu naza savmyg rebuw hkfts. Hefyoar qpmqaou vubee ici, ecppkr maxk-nulk kxlu aenck bkmv lpgu gdkkr dugafhba, uececa wyutkwyyp duvxad hlrx bqlds. Ciwabaf ghnsoxaii wisixcl, dpn vuqgkr eeglmgead plgx.')):
        t.case(f"a text encrypted with {key!r}, longest = {longest}", break_vigenere, (text, longest, COMMON), key)


if __name__ == "__main__":
    if "--crack" in sys.argv:
        show_crack()
        raise SystemExit
    _check_all("Topic 87", [
        (caesar, _test_caesar, (), ()),
        (break_caesar, _test_break, (), ()),
        (cheaters, _test_cheaters, (), ()),
        (vigenere, _test_vigenere, (), ()),
        (same_key_twice, _test_twice, (), ()),
        (agree, _test_agree, (), ()),
        (phone_code, _test_phone, (), ()),
        (next_lucky_number, _test_lucky, (), ()),
        (open_safe, _test_safe, (), ()),
        (break_vigenere, _test_break_vigenere, (), ()),
    ])
