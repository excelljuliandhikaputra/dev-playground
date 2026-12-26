"""
Topic 32 - From Words to Attention Exercises (UNSOLVED)
Topik 32 - Latihan Dari Kata ke Attention (BELUM DIKERJAKAN)
============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python attention_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When Exercise 10 passes:  python attention_exercises_solved.py --reviews
       This trains YOUR model on reviews.csv (some seconds).
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python attention_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau Soal 10 sudah benar:  python attention_exercises_solved.py --reviews
       Perintah ini melatih model BUATANMU dengan reviews.csv (beberapa detik).

Rules / Aturan:
    - Only use NumPy and Topic 01-32 material. / Hanya pakai NumPy dan materi Topik 01-32.
    - Words of a text: text.lower().split(). / Kata-kata sebuah teks: text.lower().split().
    - Id 0 is always <pad>, id 1 is always <unk>. / Id 0 selalu <pad>, id 1 selalu <unk>.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as attention_exercises_solved.py.
Simpan jawabanmu sebagai attention_exercises_solved.py.
"""

from pathlib import Path

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def build_ids(texts, limit):
    """
    Exercise 1 / Soal 1: Every word gets a number.
    EN: Return a dict: word -> id. It starts with "<pad>": 0 and "<unk>": 1. Then come the words of all
        texts, the most frequent first (on a tie A-Z), with the ids 2, 3, 4, ... The dict has at most
        `limit` items, the two special ones included.
    ID: Kembalikan dict: kata -> id. Isinya dimulai dengan "<pad>": 0 dan "<unk>": 1. Setelah itu
        kata-kata dari semua teks, yang paling sering lebih dulu (kalau seri, urut A-Z), dengan id 2, 3,
        4, ... Dict berisi maksimal `limit` item, termasuk dua yang khusus.
    Example / Contoh:
        build_ids(["Soto enak", "bakso enak"], 4)   -> {'<pad>': 0, '<unk>': 1, 'enak': 2, 'bakso': 3}
    """
    pass


def encode(text, ids, length):
    """
    Exercise 2 / Soal 2: A text as a row of ids.
    EN: Return a LIST with exactly `length` ids. Words that are not in ids become 1. Too short: fill up
        with 0 at the end. Too long: cut off the end.
    ID: Kembalikan LIST berisi tepat `length` id. Kata yang tidak ada di ids menjadi 1. Terlalu pendek:
        isi dengan 0 di belakang. Terlalu panjang: potong belakangnya.
    Example / Contoh:
        encode("Soto pedas enak", {"<pad>": 0, "<unk>": 1, "soto": 2, "enak": 3}, 5)   -> [2, 1, 3, 0, 0]
    """
    pass


def text_vector(embedding, row):
    """
    Exercise 3 / Soal 3: One vector for a whole text.
    EN: embedding has one row per id, row is an array of ids. Return the average of the word vectors,
        without the pads (id 0). Only pads -> an array of zeros.
    ID: embedding punya satu baris per id, row adalah array berisi id. Kembalikan rata-rata vektor
        katanya, tanpa pad (id 0). Hanya pad -> array berisi nol.
    Example / Contoh:
        text_vector(np.array([[9.0, 9], [0, 0], [1, 2], [3, 6]]), np.array([2, 3, 0]))   -> array([2., 4.])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def nearest_words(word, ids, embedding, n):
    """
    Exercise 4 / Soal 4: Which words mean something similar?
    EN: Return a list with the n words whose vectors have the highest cosine similarity (Topic 26) to the
        vector of `word`, best first. Leave out the word itself, <pad> and <unk>.
    ID: Kembalikan list berisi n kata yang vektornya punya cosine similarity (Topik 26) tertinggi dengan
        vektor `word`, yang terbaik lebih dulu. Jangan ikutkan kata itu sendiri, <pad>, dan <unk>.
    """
    pass


def rnn_states(X, Wx, Wh, b):
    """
    Exercise 5 / Soal 5: Read word by word.
    EN: X has one word vector per row. Start with a state of zeros and calculate the new state for every
        word (section 5). Return an array with ALL states, one per row (without the zeros at the start).
    ID: X berisi satu vektor kata per baris. Mulai dengan state berisi nol, lalu hitung state baru untuk
        setiap kata (bagian 5). Kembalikan array berisi SEMUA state, satu per baris (tanpa nol di awal).
    """
    pass


def continue_text(texts, start, length):
    """
    Exercise 6 / Soal 6: Your first language model.
    EN: Count in texts which word follows which. Then begin with the word `start` and always add the most
        frequent follower of the last word (on a tie the first one A-Z), until the result has `length`
        words or the last word has no follower. Return the text.
    ID: Hitung di texts kata apa mengikuti kata apa. Lalu mulai dengan kata `start` dan selalu tambahkan
        pengikut tersering dari kata terakhir (kalau seri, yang pertama menurut A-Z), sampai hasilnya
        berisi `length` kata atau kata terakhirnya tidak punya pengikut. Kembalikan teksnya.
    Example / Contoh:
        continue_text(["soto enak sekali", "soto enak dan murah", "bakso enak sekali"], "bakso", 5)
            -> 'bakso enak sekali'
    """
    pass


def attention(Q, K, V):
    """
    Exercise 7 / Soal 7: Attention.
    EN: Q has the shape (questions, d), K (keys, d), V (keys, columns). Follow the four steps of section
        7. Return a tuple (output, weights). It must also work for scores like 1000. No loops.
    ID: Q berbentuk (pertanyaan, d), K (key, d), V (key, kolom). Ikuti empat langkah di bagian 7.
        Kembalikan tuple (output, weights). Harus bisa juga untuk skor seperti 1000. Tanpa loop.
    """
    pass


def self_attention(X, Wq, Wk, Wv):
    """
    Exercise 8 / Soal 8: Self-attention without peeking.
    EN: X has one word vector per row. Make Q, K and V (section 8), calculate the scores as in Exercise 7,
        set all scores of LATER words to -infinity, then softmax. Return a tuple (output, weights).
        No loops.
    ID: X berisi satu vektor kata per baris. Buat Q, K, dan V (bagian 8), hitung skornya seperti di Soal
        7, ubah semua skor untuk kata yang datang SETELAHNYA menjadi -tak hingga, lalu softmax.
        Kembalikan tuple (output, weights). Tanpa loop.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def train_step(rows, y, model, rate):
    """
    Exercise 9 / Soal 9 (Challenge): Teach the embeddings.
    EN: rows is an array of ids (texts, length), y has 0 or 1 per text. model is a dict with "embedding",
        "w" and "b". Calculate v (text_vector), p, the blames and the slopes of section 4. Return a NEW
        dict with the same keys: old - rate * slope. A word that occurs twice in a text counts twice.
    ID: rows adalah array id (teks, panjang), y berisi 0 atau 1 per teks. model adalah dict berisi
        "embedding", "w", dan "b". Hitung v (text_vector), p, blame, dan kemiringan di bagian 4.
        Kembalikan dict BARU dengan key yang sama: lama - rate * kemiringan. Kata yang muncul dua kali di
        sebuah teks dihitung dua kali.
    """
    pass


def train_sentiment(texts, y, columns, rate, epochs, seed):
    """
    Exercise 10 / Soal 10 (Challenge): The whole sentiment model.
    EN: 1. ids = build_ids(texts, 1000), length = the number of words of the longest text, then encode all
           texts into one array.
        2. rng = np.random.default_rng(seed). First the embedding: rng.normal(0, 0.1, size=(number of ids,
           columns)), then w: rng.normal(0, 0.1, size=columns). b = 0.0.
        3. Do `epochs` train steps.
        Return a dict with the keys "ids", "length", "embedding", "w", "b", in this order.
    ID: 1. ids = build_ids(texts, 1000), length = jumlah kata di teks terpanjang, lalu encode semua teks
           menjadi satu array.
        2. rng = np.random.default_rng(seed). Pertama embedding, lalu w, dengan rng.normal seperti di atas.
           b = 0.0.
        3. Lakukan train step sebanyak `epochs`.
        Kembalikan dict dengan key "ids", "length", "embedding", "w", "b", urut seperti itu.
    """
    pass


# ---------------------------------------------------------------------------
# GIVEN: your model on canteen reviews / SUDAH JADI: modelmu pada ulasan kantin
# ---------------------------------------------------------------------------

def chance(model, text):
    """EN: The chance that a text is positive. / ID: Peluang sebuah teks bernada positif."""
    vector = text_vector(model["embedding"], np.array(encode(text, model["ids"], model["length"])))
    return 1 / (1 + np.exp(-(vector @ model["w"] + model["b"])))


def reviews_experiment():
    """EN: Train on 400 made-up reviews, test on 100. / ID: Latih dengan 400 ulasan rekaan, uji dengan 100."""
    reviews = pd.read_csv(HERE / "reviews.csv")
    train, test = reviews[:400], reviews[400:]
    model = train_sentiment(train["text"].tolist(), np.array(train["label"]), 8, 3, 200, 0)
    results = {"simple reviews": [], "with 'tidak' (not)": [], "with 'tapi' (but)": []}
    for text, label in zip(test["text"], test["label"]):
        kind = "with 'tapi' (but)" if " tapi " in text else "with 'tidak' (not)" if " tidak " in text else "simple reviews"
        results[kind].append((chance(model, text) >= 0.5) == (label == 1))
    for kind, right in results.items():
        print(f"{kind:<26}{np.mean(right):.2f}   ({len(right)} texts)")
    for text in ("sotonya mahal tapi enak", "sotonya enak tapi mahal"):
        print(f"{text:<26}{chance(model, text):.2f}")
    print("near 'enak':  ", nearest_words("enak", model["ids"], model["embedding"], 4))
    print("near 'hambar':", nearest_words("hambar", model["ids"], model["embedding"], 4))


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


# EN: The checker has its own code with loops, so it doesn't show you the answer.
# ID: Checker punya kode sendiri yang memakai loop, jadi tidak membocorkan jawabannya.
def _random(seed, *shape):
    return np.random.default_rng(seed).normal(size=shape).round(2)


def _slow_attention(Q, K, V, peek=True):
    rows, weights = [], []
    for i, question in enumerate(Q):
        scores = [sum(a * b for a, b in zip(question, key)) / math.sqrt(len(key)) for key in K]
        allowed = [j for j in range(len(K)) if peek or j <= i]
        top = max(scores[j] for j in allowed)
        powers = [math.exp(scores[j] - top) if j in allowed else 0.0 for j in range(len(K))]
        weights.append([power / sum(powers) for power in powers])
        rows.append([sum(weights[-1][j] * V[j][c] for j in range(len(K))) for c in range(len(V[0]))])
    return np.array(rows), np.array(weights)


def _slow_loss(rows, y, model):
    total = 0
    for row, real in zip(rows, y):
        words = [word for word in row if word != 0]
        v = [sum(model["embedding"][word][c] for word in words) / max(1, len(words)) for c in range(len(model["w"]))]
        p = 1 / (1 + math.exp(-(sum(a * b for a, b in zip(v, model["w"])) + float(model["b"]))))
        total -= math.log(p if real == 1 else 1 - p)
    return total / len(y)


def _slow_step(rows, y, model, rate, h=1e-5):
    new = {}
    for name in model:
        part = np.array(model[name], dtype=float)
        slopes = np.zeros(part.shape)
        for place in np.ndindex(part.shape):
            pair = []
            for change in (h, -h):
                moved = part.copy()
                moved[place] += change
                pair.append(_slow_loss(rows, y, {**model, name: moved}))
            slopes[place] = (pair[0] - pair[1]) / (2 * h)
        new[name] = part - rate * slopes
    new["b"] = float(new["b"])
    return new


def _test_nearest(t):
    words = ["soto", "enak", "bakso", "lezat", "hambar", "kopi"]
    ids = {"<pad>": 0, "<unk>": 1, **{word: number for number, word in enumerate(words, start=2)}}
    table = np.array([[0.1, 0.9], [0.1, 0.8], [0.9, 0.1], [0.1, 0.9], [3.0, 0.0], [0.0, 0.5], [0.1, -0.9], [0.5, 0.45]])
    for word, n, expected in (("enak", 2, ["lezat", "kopi"]), ("soto", 3, ["bakso", "kopi", "enak"]), ("hambar", 9, ["bakso", "soto", "kopi", "enak", "lezat"])):
        t.case(f"nearest_words({word!r}, ids, embedding, {n})", nearest_words, (word, ids, table, n), expected)


def _test_rnn(t):
    for n, inputs, size, seed in ((3, 2, 2, 1), (5, 4, 3, 2), (1, 3, 2, 3)):
        X, Wx, Wh, b = _random(seed, n, inputs), _random(seed + 10, inputs, size), _random(seed + 20, size, size), _random(seed + 30, size)
        h, states = [0.0] * size, []
        for x in X:
            h = [math.tanh(sum(x[i] * Wx[i, j] for i in range(inputs)) + sum(h[i] * Wh[i, j] for i in range(size)) + b[j]) for j in range(size)]
            states.append(h)
        t.case(f"rnn_states({n} words, state of {size} numbers)", rnn_states, (X, Wx, Wh, b), np.array(states))


def _test_attention(t):
    for questions, keys, d, columns, seed in ((1, 3, 2, 1, 1), (4, 5, 3, 2, 2)):
        Q, K, V = _random(seed, questions, d), _random(seed + 10, keys, d), _random(seed + 20, keys, columns)
        t.case(f"attention({questions} question(s), {keys} keys, d = {d})", attention, (Q, K, V), _slow_attention(Q, K, V))
    Q, K, V = np.array([[5000.0, 0], [0, 0]]), np.array([[1.0, 0], [0, 1]]), np.array([[5.0], [7]])
    t.case("attention([[5000, 0], [0, 0]], ...)", attention, (Q, K, V), (np.array([[5.0], [6]]), np.array([[1.0, 0], [0.5, 0.5]])))


def _test_self(t):
    for n, inputs, d, columns, seed, size in ((3, 2, 2, 2, 1, 1), (5, 4, 3, 2, 4, 1), (4, 3, 2, 2, 6, 60)):
        X, Wq, Wk, Wv = _random(seed, n, inputs) * size, _random(seed + 10, inputs, d), _random(seed + 20, inputs, d), _random(seed + 30, inputs, columns)
        t.case(f"self_attention({n} words, d = {d}{', big numbers' if size > 1 else ''})", self_attention, (X, Wq, Wk, Wv), _slow_attention(X @ Wq, X @ Wk, X @ Wv, peek=False))


def _test_step(t):
    for rows, y, columns, rate, seed in (([[2, 3, 0], [4, 2, 2]], [1, 0], 2, 0.5, 1), ([[1, 5, 3, 0], [0, 0, 0, 0], [2, 0, 0, 0]], [0, 1, 1], 3, 2.0, 2)):
        rows, y = np.array(rows), np.array(y)
        model = {"embedding": _random(seed, 6, columns), "w": _random(seed + 10, columns), "b": 0.3}
        t.case(f"train_step({rows.tolist()}, {y.tolist()}, model, {rate})", train_step, (rows, y, model, rate), _slow_step(rows, y, model, rate), 1e-7)


def _test_train(t):
    texts, y = ["soto enak", "bakso hambar sekali", "Kopi enak enak", "teh hambar"], np.array([1, 0, 1, 0])
    ids = {"<pad>": 0, "<unk>": 1, "enak": 2, "hambar": 3, "bakso": 4, "kopi": 5, "sekali": 6, "soto": 7, "teh": 8}
    rows = np.array([[7, 2, 0], [4, 3, 6], [5, 2, 2], [8, 3, 0]])
    for epochs in (0, 2):
        rng = np.random.default_rng(5)
        model = {"embedding": rng.normal(0, 0.1, size=(9, 3)), "w": rng.normal(0, 0.1, size=3), "b": 0.0}
        for epoch in range(epochs):
            model = _slow_step(rows, y, model, 1.5)
        t.case(f"train_sentiment(4 texts, y, 3, 1.5, {epochs}, 5)", train_sentiment, (texts, y, 3, 1.5, epochs, 5), {"ids": ids, "length": 3, **model}, 1e-7)


if __name__ == "__main__":
    if "--reviews" in sys.argv:
        reviews_experiment()
        raise SystemExit
    _loops = ("for", "while")
    _ids = {"<pad>": 0, "<unk>": 1, "soto": 2, "enak": 3}
    _menu = ["soto enak sekali", "soto enak dan murah", "bakso enak sekali", "Kopi pahit dan panas", "es teh dan es jeruk dan es"]
    _check_all("Topic 32 - From Words to Attention Exercises", [
        (build_ids, _cases(build_ids, "build_ids", [
            ((["Soto enak", "bakso enak"], 4), {"<pad>": 0, "<unk>": 1, "enak": 2, "bakso": 3}),
            ((["b a c", "C b", "c d"], 100), {"<pad>": 0, "<unk>": 1, "c": 2, "b": 3, "a": 4, "d": 5}),
            (([], 10), {"<pad>": 0, "<unk>": 1})]), (), ()),
        (encode, _cases(encode, "encode", [
            (("Soto pedas enak", _ids, 5), [2, 1, 3, 0, 0]), (("enak enak soto", _ids, 2), [3, 3]), (("", _ids, 3), [0, 0, 0]), (("soto enak", _ids, 2), [2, 3])]), (), ()),
        (text_vector, _cases(text_vector, "text_vector", [
            ((np.array([[9.0, 9], [0, 0], [1, 2], [3, 6]]), np.array([2, 3, 0])), np.array([2.0, 4])),
            ((np.array([[9.0, 9, 9], [1, 0, 5]]), np.array([0, 0])), np.array([0.0, 0, 0])),
            ((np.array([[7.0], [2], [5]]), np.array([1, 2, 2])), np.array([4.0]))]), (), _loops),
        (nearest_words, _test_nearest, (), ()),
        (rnn_states, _test_rnn, (), ()),
        (continue_text, _cases(continue_text, "continue_text", [
            ((_menu, "bakso", 5), "bakso enak sekali"), ((_menu, "soto", 2), "soto enak"), ((_menu, "sekali", 4), "sekali"),
            ((_menu, "kopi", 6), "kopi pahit dan es jeruk dan"), ((_menu, "naga", 3), "naga"), ((_menu, "bakso", 1), "bakso")]), (), ()),
        (attention, _test_attention, (), _loops),
        (self_attention, _test_self, (), _loops),
        (train_step, _test_step, ("text_vector",), ()),
        (train_sentiment, _test_train, ("build_ids", "encode", "train_step"), ()),
    ])
