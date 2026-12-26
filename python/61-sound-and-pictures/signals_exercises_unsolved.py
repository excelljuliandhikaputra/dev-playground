"""
Topic 61 - Sound and Pictures Exercises (UNSOLVED)
Topik 61 - Latihan Suara dan Gambar (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python signals_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python signals_exercises_solved.py --sound       writes sounds that you can play
       (Exercises 1, 4, 5)
                    python signals_exercises_solved.py --picture     makes a photo smaller, in two ways
                    (Exercises 6, 7, 10)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python signals_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python signals_exercises_solved.py --sound       menulis suara yang bisa kamu putar (Soal
       1, 4, 5)
                     python signals_exercises_solved.py --picture     memperkecil sebuah foto dengan dua cara
                     (Soal 6, 7, 10)

The data / Datanya:
    EN: A signal is an array of numbers from about -1 to 1. rate is how many numbers belong to one second. A
        picture is a 2D array of gray values from 0 (black) to 255 (white).
    ID: Sinyal adalah array berisi angka dari kira-kira -1 sampai 1. rate adalah berapa angka untuk satu
        detik. Gambar adalah array 2D berisi nilai abu-abu dari 0 (hitam) sampai 255 (putih).

Rules / Aturan:
    - Only use NumPy and the standard library. scikit-learn and Matplotlib are only used by --picture.
      Hanya pakai NumPy dan library standar. scikit-learn dan Matplotlib hanya dipakai oleh --picture.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as signals_exercises_solved.py. / Simpan jawabanmu sebagai signals_exercises_solved.py.
"""

import math
import sys
import wave
from pathlib import Path

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

HERE = Path(__file__).parent
# The two tones of every phone key, in Hz / Dua nada dari setiap tombol telepon, dalam Hz
KEYS = {"1": (697, 1209), "2": (697, 1336), "3": (697, 1477), "4": (770, 1209), "5": (770, 1336), "6": (770, 1477), "7": (852, 1209), "8": (852, 1336), "9": (852, 1477), "*": (941, 1209), "0": (941, 1336), "#": (941, 1477)}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def tone(frequency, seconds, rate):
    """
    Exercise 1 / Soal 1: Make a sound.
    EN: Return the signal of a pure tone: number n is sin(2 * pi * frequency * n / rate), beginning with n =
        0. The signal has round(seconds * rate) numbers.
    ID: Kembalikan sinyal sebuah nada murni: angka nomor n adalah sin(2 * pi * frequency * n / rate), mulai
        dari n = 0. Sinyalnya punya round(seconds * rate) angka.
    Example / Contoh: tone(1, 1, 4)   -> array([0, 1, 0, -1])   (almost / hampir)
    """
    pass


def loudness(signal, size):
    """
    Exercise 2 / Soal 2: How loud is it?
    EN: Cut the signal into blocks of `size` numbers; what is left at the end is ignored. Return an array with
        the loudness of every block: the square root of the mean of the squared numbers.
    ID: Potong sinyalnya menjadi blok berisi `size` angka; sisa di akhir diabaikan. Kembalikan array berisi
        kerasnya setiap blok: akar dari rata-rata angka yang dikuadratkan.
    Example / Contoh: loudness(np.array([3, -3, 0, 0, 9]), 2)   -> array([3., 0.])
    """
    pass


def strongest_tones(signal, rate, count):
    """
    Exercise 3 / Soal 3: Which tones are in it?
    EN: np.fft.rfft(signal) says how much of every frequency is in the signal, and
        np.fft.rfftfreq(len(signal), 1 / rate) says which frequencies these are. The strength is np.abs of the
        result. Return the `count` strongest frequencies as a list, from low to high. Ignore the frequency 0:
        that is only the mean.
    ID: np.fft.rfft(signal) mengatakan seberapa banyak setiap frekuensi ada di sinyal, dan
        np.fft.rfftfreq(len(signal), 1 / rate) mengatakan frekuensi mana saja itu. Kekuatannya adalah np.abs
        dari hasilnya. Kembalikan `count` frekuensi terkuat sebagai list, dari rendah ke tinggi. Abaikan
        frekuensi 0: itu hanya rata-ratanya.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def remove_tones(signal, rate, low, high):
    """
    Exercise 4 / Soal 4: Take the humming away.
    EN: An old amplifier hums at 50 Hz. Return a new signal of the same length without all frequencies from
        low to high (both included): calculate the frequencies as in Exercise 3, set the unwanted ones to 0,
        and go back with np.fft.irfft. Give irfft the length of the signal, otherwise the last number is lost
        if the length is odd.
    ID: Sebuah amplifier tua berdengung di 50 Hz. Kembalikan sinyal baru yang sama panjang tanpa semua
        frekuensi dari low sampai high (keduanya termasuk): hitung frekuensinya seperti di Soal 3, ubah yang
        tidak diinginkan menjadi 0, lalu kembali dengan np.fft.irfft. Beri irfft panjang sinyalnya, kalau
        tidak, angka terakhir hilang kalau panjangnya ganjil.
    """
    pass


def read_dial(signal, rate, size):
    """
    Exercise 5 / Soal 5: Listen to a phone.
    EN: Every key of a phone plays two tones at once, see KEYS. In the signal, every key lasts exactly `size`
        numbers, then there are `size` numbers of silence, and so on. There is a little noise, and one of the
        two tones can be louder. Return the keys as a text. Tip: for every key block, measure how strong each
        of the 7 frequencies is, at the place in the spectrum that is nearest to it. Take the strongest of the
        four low ones and the strongest of the three high ones.
    ID: Setiap tombol telepon memainkan dua nada sekaligus, lihat KEYS. Di sinyalnya, setiap tombol
        berlangsung tepat `size` angka, lalu ada `size` angka hening, dan seterusnya. Ada sedikit noise, dan
        salah satu dari dua nadanya bisa lebih keras. Kembalikan tombolnya sebagai teks. Tips: untuk setiap
        blok tombol, ukur seberapa kuat masing-masing dari 7 frekuensi, di tempat yang paling dekat dengannya
        di spektrum. Ambil yang terkuat dari empat nada rendah dan yang terkuat dari tiga nada tinggi.
    """
    pass


def more_contrast(picture):
    """
    Exercise 6 / Soal 6: A photo in the fog.
    EN: Stretch the gray values, so that the darkest one becomes 0 and the brightest one 255, and all others
        lie between them in the same proportion. Round, and return an array of the type np.uint8. If all
        values are the same, return only zeros. Be careful: picture can also be np.uint8, and there 100 + 200
        is 44.
    ID: Rentangkan nilai abu-abunya, sehingga yang tergelap menjadi 0 dan yang tercerah 255, dan semua yang
        lain ada di antaranya dengan perbandingan yang sama. Bulatkan, lalu kembalikan array bertipe np.uint8.
        Kalau semua nilainya sama, kembalikan hanya nol. Hati-hati: picture juga bisa bertipe np.uint8, dan di
        sana 100 + 200 adalah 44.
    Example / Contoh: more_contrast(np.array([[100, 150], [125, 200]]))   -> array([[0, 128], [64, 255]])
    """
    pass


def shrink(picture, factor):
    """
    Exercise 7 / Soal 7: Make it smaller.
    EN: Replace every block of factor * factor pixels by its mean. Rows and columns at the bottom and at the
        right that don't fill a block are cut off. Return the smaller picture as an array of floats.
    ID: Ganti setiap blok berisi factor * factor piksel dengan rata-ratanya. Baris dan kolom di bawah dan di
        kanan yang tidak memenuhi satu blok dipotong. Kembalikan gambar yang lebih kecil sebagai array float.
    Example / Contoh: shrink(np.array([[1, 3, 9], [5, 7, 9]]), 2)   -> array([[4.]])
    """
    pass


def best_limit(picture):
    """
    Exercise 8 / Soal 8: Dark or bright? The computer finds the border (Otsu's method).
    EN: picture contains whole numbers from 0 to 255, at least two different ones. A limit divides the pixels
        into dark ones (value <= limit) and bright ones. Return the whole number that separates them best: the
        one with the highest value of (share of dark pixels) * (share of bright pixels) * (mean of the bright
        ones - mean of the dark ones) ** 2. If several are equally good, return the lowest one. Limits without
        any dark or any bright pixels don't count.
    ID: picture berisi bilangan bulat dari 0 sampai 255, minimal dua yang berbeda. Sebuah limit membagi
        pikselnya menjadi gelap (nilai <= limit) dan terang. Kembalikan bilangan bulat yang memisahkannya
        paling baik: yang punya nilai tertinggi untuk (bagian piksel gelap) * (bagian piksel terang) *
        (rata-rata yang terang - rata-rata yang gelap) ** 2. Kalau ada beberapa yang sama baiknya, kembalikan
        yang terendah. Limit tanpa satu pun piksel gelap atau terang tidak dihitung.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def find_things(mask):
    """
    Exercise 9 / Soal 9 (Challenge): How many coins are on the table?
    EN: mask is a 2D array of True and False. True pixels that touch each other (up, down, left, right, not
        diagonally) are one thing. Return a list of the sizes of all things in pixels, biggest first. One
        thing can have 50000 pixels, so a function that calls itself for every pixel would crash.
    ID: mask adalah array 2D berisi True dan False. Piksel True yang bersentuhan (atas, bawah, kiri, kanan,
        bukan diagonal) adalah satu benda. Kembalikan list berisi ukuran semua benda dalam piksel, yang
        terbesar dulu. Satu benda bisa punya 50000 piksel, jadi fungsi yang memanggil dirinya sendiri untuk
        setiap piksel akan crash.
    """
    pass


def squeeze(picture, limit):
    """
    Exercise 10 / Soal 10 (Challenge): How a JPEG saves space.
    EN: Height and width of the picture can be divided by 8. For every block of 8 * 8 pixels:
            1. subtract 128, so that the values lie around 0
            2. parts = C @ block @ C.T. This describes the block by 64 patterns, from smooth to fine
            3. set all parts to 0 whose np.abs is lower than limit: nobody will miss them
            4. go back: C.T @ parts @ C, and add 128
        C is a matrix with 8 rows and 8 columns: C[k, n] = cos(pi * (2 * n + 1) * k / 16) / 2, but the row k =
        0 is divided by sqrt(2). Return a tuple (new picture as floats, share of the parts that are not 0).
    ID: Tinggi dan lebar gambarnya bisa dibagi 8. Untuk setiap blok berisi 8 * 8 piksel:
            1. kurangi 128, supaya nilainya ada di sekitar 0
            2. parts = C @ blok @ C.T. Ini menggambarkan bloknya dengan 64 pola, dari halus sampai rinci
            3. ubah menjadi 0 semua parts yang np.abs-nya lebih kecil dari limit: tidak ada yang akan merindukannya
            4. kembali: C.T @ parts @ C, lalu tambahkan 128
        C adalah matriks dengan 8 baris dan 8 kolom: C[k, n] = cos(pi * (2 * n + 1) * k / 16) / 2, tapi baris
        k = 0 dibagi sqrt(2). Kembalikan tuple (gambar baru sebagai float, bagian dari parts yang bukan 0).
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def save_sound(name, signal, rate):
    with wave.open(str(HERE / name), "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(rate)
        file.writeframes((np.clip(signal, -1, 1) * 32767).astype("<i2").tobytes())
    print("written / ditulis:", name)


def sounds():
    rate = 8000
    melody = np.concatenate([tone(frequency, 0.35, rate) * np.linspace(1, 0, 2800) for frequency in (262, 294, 330, 349, 392, 392, 440, 440, 440, 440, 392)]) * 0.5
    noisy = melody + 0.4 * tone(50, len(melody) / rate, rate)
    save_sound("output_1_humming.wav", noisy, rate)
    save_sound("output_2_clean.wav", remove_tones(noisy, rate, 45, 55), rate)
    number = "0812345"
    blocks = [block for key in number for block in ((tone(KEYS[key][0], 0.1, rate) + tone(KEYS[key][1], 0.1, rate)) * 0.4, np.zeros(800))]
    dial = np.concatenate(blocks) + np.random.default_rng(1).normal(0, 0.05, len(blocks) * 800)
    save_sound("output_3_phone.wav", dial, rate)
    print("dialed / ditekan:", number, "  heard / terdengar:", read_dial(dial, rate, 800))


def pictures():
    import matplotlib.pyplot as plt
    from sklearn.datasets import load_sample_image

    photo = load_sample_image("china.jpg").mean(axis=2)[:424]
    fog = photo // 3 + 120
    shown = [("original / asli", photo), ("fog / kabut", fog), ("more_contrast(fog)", more_contrast(fog)), ("shrink 8: 1.6% of the numbers / angka", shrink(photo, 8))]
    for limit in (80, 250):
        small, share = squeeze(photo, limit)
        shown.append((f"squeeze, limit {limit}: {share:.1%} of the numbers / angka", small))
    figure, places = plt.subplots(2, 3, figsize=(15, 8))
    for place, (title, picture) in zip(places.ravel(), shown):
        place.imshow(picture, cmap="gray", vmin=0, vmax=255)
        place.set_title(title)
        place.axis("off")
    figure.tight_layout()
    figure.savefig(HERE / "output_pictures.png")
    print("written / ditulis: output_pictures.png")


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


def _picture(seed, rows, columns):
    return np.random.default_rng(seed).integers(0, 256, (rows, columns))


def _mix(rate, length, tones, mean=0.0):
    time = np.arange(length) / rate
    return mean + sum(strength * np.sin(2 * np.pi * frequency * time + shift) for frequency, strength, shift in tones)


def _test_loud(t):
    t.case("loudness(np.array([3, -3, 0, 0, 9]), 2)", loudness, (np.array([3, -3, 0, 0, 9]), 2), np.array([3.0, 0.0]))
    t.case("loudness(np.array([1.0, 2.0, 2.0, 4.0]), 1)", loudness, (np.array([1.0, 2.0, 2.0, 4.0]), 1), np.array([1.0, 2.0, 2.0, 4.0]))
    signal = np.random.default_rng(2).normal(0, 1, 103)
    for size in (10, 25, 103):
        blocks = [signal[begin:begin + size].tolist() for begin in range(0, 103 - size + 1, size)]
        t.case(f"loudness(103 random numbers, {size})", loudness, (signal, size), np.array([math.sqrt(sum(x * x for x in block) / size) for block in blocks]))


def _test_strong(t):
    for rate, length, tones, count, mean in ((100, 100, [(5, 1, 0), (20, 0.5, 1)], 2, 0), (100, 200, [(30, 1, 0), (7.5, 2, 0.3), (12, 0.2, 0)], 2, 5), (8000, 800, [(440, 1, 0), (1000, 0.9, 2), (250, 0.8, 1)], 3, -2), (50, 75, [(4, 1, 0.5)], 1, 1)):
        expected = sorted(frequency for frequency, *_ in sorted(tones, key=lambda tone: -tone[1])[:count])
        t.case(f"strongest_tones({length} numbers with the tones {[frequency for frequency, *_ in tones]}, {rate}, {count})", strongest_tones, (_mix(rate, length, tones, mean), rate, count), expected)


def _without(signal, rate, low, high):
    """Take the unwanted waves away one by one, without the fft."""
    length, result = len(signal), signal.astype(float)
    for number in range(length // 2 + 1):
        if low <= number * rate / length <= high:
            turn = np.exp(2j * np.pi * number * np.arange(length) / length)
            part = (signal * turn.conj()).sum() / length
            result = result - (part * turn).real * (1 if number == 0 or 2 * number == length else 2)
    return result


def _test_remove(t):
    for rate, length, tones, mean, low, high in ((1000, 500, [(100, 1, 0.3), (50, 2, 0)], 0, 40, 60), (1000, 1003, [(100, 1, 0), (250, 1, 1)], 0, 200, 300), (100, 101, [(10, 1, 0)], 0, 60, 70), (400, 400, [(9, 1, 1), (10, 1, 0), (11, 3, 2), (12, 1, 0)], 0, 10, 11), (200, 200, [(20, 1, 0)], 3, 0, 0), (100, 60, [(20, 1, 0), (50, 1, 1)], 1, 30, 50)):
        signal = _mix(rate, length, tones, mean)
        t.case(f"remove_tones({length} numbers with the tones {[frequency for frequency, *_ in tones]}{f' + {mean}' if mean else ''}, {rate}, {low}, {high})", remove_tones, (signal, rate, low, high), _without(signal, rate, low, high))


def _test_dial(t):
    rng = np.random.default_rng(3)
    for text, rate, size, loud in (("5", 8000, 800, (1, 1)), ("0812", 8000, 800, (1, 1)), ("123456789*0#", 8000, 800, (1, 0.3)), ("#0*9", 8000, 640, (0.3, 1)), ("77", 4000, 500, (1, 1)), ("", 8000, 800, (1, 1))):
        blocks = [np.zeros(0)]
        for key in text:
            low, high = KEYS[key]
            blocks += [_mix(rate, size, [(low, loud[0], rng.random()), (high, loud[1], rng.random())]), np.zeros(size)]
        signal = np.concatenate(blocks)
        for name, data in (("", signal + rng.normal(0, 0.05, len(signal))), (", without the silence at the end", signal[:-size] if text else signal)):
            t.case(f"read_dial(the keys {text!r}{name}, {rate}, {size})", read_dial, (data, rate, size), text)


def _test_contrast(t):
    for picture in (np.array([[100, 150], [125, 200]]), np.array([[100, 150], [125, 200]], dtype=np.uint8), np.array([[7, 7]]), np.array([[0.5, 1.5, 1.0]]), _picture(1, 5, 6) // 3 + 90, (_picture(2, 4, 4) // 2 + 100).astype(np.uint8)):
        label = f"more_contrast({_show(picture)}{', dtype=np.uint8' if picture.dtype == np.uint8 else ''})"
        numbers = picture.astype(float).ravel().tolist()
        low, high = min(numbers), max(numbers)
        # Halves may be rounded up or down. / Angka .5 boleh dibulatkan ke atas atau ke bawah.
        got = t.call(label, more_contrast, picture)
        t.ok(label, isinstance(got, np.ndarray) and got.dtype == np.uint8, f"expected an array of the type uint8, got {getattr(got, 'dtype', type(got).__name__)}")
        t.ok(label, np.shape(got) == picture.shape, f"expected the shape {picture.shape}, got {np.shape(got)}")
        if t.problem:
            return
        for number, value in zip(numbers, got.ravel().tolist()):
            exact = (number - low) / (high - low) * 255 if high > low else 0
            t.ok(label, abs(value - exact) <= 0.5 + 1e-9, f"{number:g} should become {exact:.1f}, rounded, but it is {value}")


def _test_shrink(t):
    for picture, factor in ((np.array([[1, 3, 9], [5, 7, 9]]), 2), (_picture(3, 6, 9), 3), (_picture(4, 7, 5), 2), (_picture(5, 3, 4), 1), (_picture(6, 9, 12), 4)):
        rows, columns = picture.shape[0] // factor, picture.shape[1] // factor
        expected = [[sum(int(picture[row * factor + down, column * factor + right]) for down in range(factor) for right in range(factor)) / factor ** 2 for column in range(columns)] for row in range(rows)]
        t.case(f"shrink({_show(picture)}, {factor})", shrink, (picture, factor), np.array(expected))


def _test_limit(t):
    rng = np.random.default_rng(5)
    pictures = [np.array([[10, 10, 200]]), np.array([[0, 1], [2, 3]]), np.array([[5, 5, 5, 5, 5, 6, 90, 91]]), np.array([[0, 255]]), np.array([[1, 2, 9]]), _picture(7, 6, 7), _picture(1, 4, 5), _picture(4, 4, 5), np.array([[0, 12, 12, 24], [24, 12, 12, 0]]), np.clip(np.concatenate([rng.normal(60, 15, 300), rng.normal(170, 25, 100)]).round(), 0, 255).astype(int).reshape(20, 20), np.array([[100, 100, 250, 20]], dtype=np.uint8)]
    for picture in pictures:
        numbers = picture.ravel().tolist()
        scores = {}
        for limit in range(256):
            dark, bright = [x for x in numbers if x <= limit], [x for x in numbers if x > limit]
            if dark and bright:
                scores[limit] = len(dark) * len(bright) * (sum(bright) / len(bright) - sum(dark) / len(dark)) ** 2
        t.case(f"best_limit({_show(picture)})", best_limit, (picture,), next(limit for limit, score in scores.items() if score >= max(scores.values()) * (1 - 1e-12)))


def _test_things(t):
    table = ["##..#", "#...#", "..#..", ".#.##"]
    rng = np.random.default_rng(8)
    for name, mask, expected in ((str(table), np.array([[sign == "#" for sign in line] for line in table]), [3, 2, 2, 1, 1]), ("only False", np.zeros((3, 4), dtype=bool), []), ("[[True]]", np.array([[True]]), [1]), ("one ring", np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]], dtype=bool), [8]), ("left and right border", np.array([[1, 0, 1], [1, 0, 1]], dtype=bool), [2, 2]), ("top and bottom border", np.array([[1, 1], [0, 0], [1, 0]], dtype=bool), [2, 1]), ("things with 1 to 9 pixels", np.array([[column <= row // 2 for column in range(10)] if row % 2 == 0 else [False] * 10 for row in range(17)]), [9, 8, 7, 6, 5, 4, 3, 2, 1]), ("250 x 200, all True", np.ones((250, 200), dtype=bool), [50000])):
        t.case(f"find_things({name})", find_things, (mask,), expected)
    for size in (6, 9):
        mask = rng.random((size, size)) < 0.55
        group = np.arange(size * size).reshape(size, size)
        for _ in range(size * size):
            for a, b in ((np.s_[1:, :], np.s_[:-1, :]), (np.s_[:, 1:], np.s_[:, :-1])):
                both = mask[a] & mask[b]
                low = np.minimum(group[a], group[b])
                group[a] = np.where(both, low, group[a])
                group[b] = np.where(both, np.minimum(low, group[b]), group[b])
        t.case(f"find_things(np.array({mask.astype(int).tolist()}, dtype=bool))", find_things, (mask,), sorted(np.unique(group[mask], return_counts=True)[1].tolist(), reverse=True))


def _test_squeeze(t):
    row = np.arange(8)
    smooth = np.add.outer(np.arange(16) * 5, np.arange(24) * 3) + 40
    for name, picture, limit in (("a gray 8 x 8 picture", np.full((8, 8), 200), 5), ("a smooth 16 x 24 picture", smooth, 4), ("a random 8 x 16 picture", _picture(9, 8, 16), 60), ("a random 16 x 8 picture", _picture(10, 16, 8), 0), ("the same as np.uint8", _picture(10, 16, 8).astype(np.uint8), 90)):
        expected, kept = np.zeros(picture.shape), 0
        for top in range(0, picture.shape[0], 8):
            for left in range(0, picture.shape[1], 8):
                block = picture[top:top + 8, left:left + 8].astype(float) - 128
                for k in range(8):
                    for j in range(8):
                        pattern = np.outer(np.cos(np.pi * (2 * row + 1) * k / 16), np.cos(np.pi * (2 * row + 1) * j / 16)) / 4 / math.sqrt(2) ** ((k == 0) + (j == 0))
                        part = (block * pattern).sum()
                        if abs(part) >= limit:
                            kept += abs(part) > 1e-9
                            expected[top:top + 8, left:left + 8] += part * pattern
        label = f"squeeze({name}, {limit})"
        got = t.call(label, squeeze, picture, limit)
        t.ok(label, isinstance(got, tuple) and len(got) == 2, f"expected a tuple (picture, share), got {type(got).__name__}")
        if t.problem:
            return
        problem = _difference(expected + 128, got[0], 1e-6)
        t.ok(label, not problem, f"the new picture: {problem}")
        t.ok(label, limit == 0 or abs(got[1] - kept / picture.size) < 1e-9, f"the share should be {kept / picture.size}, got {got[1]}")


if __name__ == "__main__":
    if "--sound" in sys.argv:
        sounds()
        raise SystemExit
    if "--picture" in sys.argv:
        pictures()
        raise SystemExit
    _check_all("Topic 61", [
        (tone, _cases(tone, "tone", [((1, 1, 4), np.array([0.0, 1.0, 0.0, -1.0])), ((2, 0.5, 8), np.array([0.0, 1.0, 0.0, -1.0])), ((440, 0.01, 1000), np.array([math.sin(2 * math.pi * 440 * n / 1000) for n in range(10)])), ((5, 0.29, 100), np.array([math.sin(math.pi * n / 10) for n in range(29)])), ((25, 0.103, 100), np.array([math.sin(math.pi * n / 2) for n in range(10)]))]), (), ()),
        (loudness, _test_loud, (), ()),
        (strongest_tones, _test_strong, (), ()),
        (remove_tones, _test_remove, (), ()),
        (read_dial, _test_dial, (), ()),
        (more_contrast, _test_contrast, (), ()),
        (shrink, _test_shrink, (), ()),
        (best_limit, _test_limit, (), ()),
        (find_things, _test_things, (), ()),
        (squeeze, _test_squeeze, (), ()),
    ])
