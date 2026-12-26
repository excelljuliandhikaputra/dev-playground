"""
Topic 26 - Text Classification Exercises (UNSOLVED)
Topik 26 - Latihan Klasifikasi Teks (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python text_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python text_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar

Rules / Aturan:
    - Only use Topic 01-26 material. / Hanya pakai materi Topik 01-26.
    - 1 = spam, 0 = normal.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as text_exercises_solved.py.
Simpan jawabanmu sebagai text_exercises_solved.py.
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

HERE = Path(__file__).parent
DATA_FILE = HERE / "messages.csv"       # 400 made-up messages / 400 pesan rekaan
messages = pd.read_csv(DATA_FILE)


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def tokenize(text):
    """
    Exercise 1 / Soal 1: From text to tokens.
    EN: Return the list of words: lower case, and every character that is not a letter or a digit
        works like a space.
    ID: Kembalikan list kata: huruf kecil semua, dan setiap karakter yang bukan huruf atau angka
        dianggap spasi.
    Examples / Contoh:
        tokenize("GRATIS!! Klik link-ini, ya")   -> ['gratis', 'klik', 'link', 'ini', 'ya']
        tokenize("...")                          -> []
    """
    pass


def word_counts(texts):
    """
    Exercise 2 / Soal 2: Count the words of many texts.
    EN: Return a dict: word -> how often it occurs in ALL texts together. Use tokenize().
    ID: Kembalikan dict: kata -> berapa kali kata itu muncul di SEMUA teks. Pakai tokenize().
    Example / Contoh:
        word_counts(["Klik ini", "klik, klik!"])   -> {'klik': 3, 'ini': 1}
    """
    pass


def build_vocabulary(texts, minimum):
    """
    Exercise 3 / Soal 3: Which words get a column?
    EN: Return the list of words that occur at least `minimum` times in all texts, sorted A-Z.
    ID: Kembalikan list kata yang muncul minimal `minimum` kali di semua teks, urut A-Z.
    Example / Contoh:
        build_vocabulary(["b a a", "c b a"], 2)   -> ['a', 'b']
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE PRACTICE
# ---------------------------------------------------------------------------

def to_matrix(texts, vocabulary):
    """
    Exercise 4 / Soal 4: Your own CountVectorizer.
    EN: Return a 2D array with one row per text and one column per word of the vocabulary: how often
        does the word occur in the text? Words outside the vocabulary are ignored.
    ID: Kembalikan array 2D dengan satu baris per teks dan satu kolom per kata di vocabulary: berapa
        kali kata itu muncul di teksnya? Kata di luar vocabulary diabaikan.
    Example / Contoh:
        to_matrix(["Klik klik!", "tugas baru"], ["klik", "tugas"])   -> array([[2, 0], [0, 1]])
    """
    pass


def cosine(a, b):
    """
    Exercise 5 / Soal 5: Do two rows point in the same direction?
    EN: a and b are 1D arrays. Return the cosine similarity (section 11), rounded to 2 decimals. If
        one of them contains only zeros, return 0.0.
    ID: a dan b adalah array 1D. Kembalikan cosine similarity-nya (bagian 11), dibulatkan 2 desimal.
        Kalau salah satunya hanya berisi nol, kembalikan 0.0.
    Examples / Contoh:
        cosine(np.array([1, 2]), np.array([2, 4]))   -> 1.0
        cosine(np.array([1, 0]), np.array([0, 3]))   -> 0.0
    """
    pass


def train_filter(texts, labels):
    """
    Exercise 6 / Soal 6: The spam filter.
    EN: labels is a Series with "spam" and "normal". Turn it into 1 (spam) and 0 (normal), and
        return a FITTED pipeline of TfidfVectorizer() and MultinomialNB().
    ID: labels adalah Series berisi "spam" dan "normal". Ubah menjadi 1 (spam) dan 0 (normal), lalu
        kembalikan pipeline TfidfVectorizer() dan MultinomialNB() yang SUDAH DILATIH.
    """
    pass


def mistakes(model, texts, real):
    """
    Exercise 7 / Soal 7: Read what went wrong.
    EN: real is a Series of 0 and 1. Return a DataFrame with the columns "text", "real" and "guess",
        with only the texts that the model gets wrong, in the original order.
    ID: real adalah Series berisi 0 dan 1. Kembalikan DataFrame dengan kolom "text", "real", dan
        "guess", hanya berisi teks yang salah ditebak model, dengan urutan asli.
    """
    pass


def spam_words(model, n):
    """
    Exercise 8 / Soal 8: What does the filter react to?
    EN: model is the pipeline of Exercise 6. Return a list with the n words that point most strongly
        to spam, strongest first (section 9).
    ID: model adalah pipeline dari Soal 6. Kembalikan list berisi n kata yang paling kuat mengarah ke
        spam, yang terkuat lebih dulu (bagian 9).
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def compare_vectorizers(vectorizers, texts, y, folds):
    """
    Exercise 9 / Soal 9 (Challenge): Which way of reading works best?
    EN: vectorizers is a dict: name -> untrained vectorizer. Combine each one with MultinomialNB() and
        return a DataFrame "name", "precision", "recall": the means of cross_val_score with
        cv=folds, 2 decimals. Sort by recall, highest first; on a tie by precision, highest first.
    ID: vectorizers adalah dict: nama -> vectorizer yang belum dilatih. Gabungkan masing-masing dengan
        MultinomialNB() lalu kembalikan DataFrame "name", "precision", "recall": rata-rata
        cross_val_score dengan cv=folds, 2 desimal. Urutkan dari recall tertinggi; kalau seri, dari
        precision tertinggi.
    """
    pass


def search(query, documents, n):
    """
    Exercise 10 / Soal 10 (Challenge): Your own search engine.
    EN: documents is a list of texts. Fit a TfidfVectorizer() on the documents and return the (at
        most) n documents that are most similar to the query, best first, as a list of tuples
        (document, similarity rounded to 2 decimals). Leave out documents with similarity 0.
    ID: documents adalah list teks. Latih TfidfVectorizer() dengan documents lalu kembalikan (maksimal)
        n dokumen yang paling mirip dengan query, yang terbaik lebih dulu, sebagai list tuple
        (dokumen, kemiripan dibulatkan 2 desimal). Buang dokumen dengan kemiripan 0.
    Example / Contoh:
        search("ujian python", ["jadwal ujian kalkulus", "ujian python minggu depan", "resep soto"], 5)
            -> [('ujian python minggu depan', 0.66), ('jadwal ujian kalkulus', 0.29)]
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


def _data():
    df = pd.read_csv(DATA_FILE)
    return df["text"], pd.Series([1 if label == "spam" else 0 for label in df["label"]]), df["label"]


def _filter(texts, y):
    return make_pipeline(TfidfVectorizer(), MultinomialNB()).fit(texts, y)


def _test_train(t):
    texts, y, labels = _data()
    for rows in (slice(None), slice(0, 150)):
        label = f"train_filter({len(texts[rows])} messages, labels)"
        model = t.call(label, train_filter, texts[rows], labels[rows])
        t.ok(label, hasattr(model, "named_steps"), f"expected a pipeline, got {type(model).__name__}")
        if t.problem is None:
            want = _filter(texts[rows], y[rows]).predict_proba(texts)
            got = model.predict_proba(texts)
            t.ok(label, got.shape == want.shape and np.allclose(got, want), "other probabilities than expected: 1 = spam, 0 = normal, default settings")


def _test_mistakes(t):
    texts, y, labels = _data()
    model = _filter(texts[:120], y[:120])
    for rows in (slice(120, 400), slice(300, 400)):
        wrong = [(text, real, int(guess)) for text, real, guess in zip(texts[rows], y[rows], model.predict(texts[rows])) if real != guess]
        t.case(f"mistakes(model, {len(texts[rows])} messages, real)", mistakes, (model, texts[rows], y[rows]),
               pd.DataFrame(wrong, columns=["text", "real", "guess"]))


def _test_words(t):
    texts, y, labels = _data()
    for rows, n in ((slice(None), 5), (slice(0, 200), 8)):
        model = _filter(texts[rows], y[rows])
        spam, normal = model[-1].feature_log_prob_[1], model[-1].feature_log_prob_[0]
        strength = {word: float(s - m) for word, s, m in zip(model[0].get_feature_names_out(), spam, normal)}
        label = f"spam_words(model, {n})"
        result = t.call(label, spam_words, model, n)
        t.ok(label, isinstance(result, list) and len(result) == n, f"expected a list with {n} words, got {result!r}")
        if t.problem is None:
            want = sorted(strength.values(), reverse=True)[:n]
            got = [strength.get(word) for word in result]
            t.ok(label, None not in got and np.allclose(got, want), f"expected {sorted(strength, key=strength.get, reverse=True)[:n]}, got {result}")


def _test_compare(t):
    texts, y, labels = _data()
    for vectorizers, folds in (({"tfidf": TfidfVectorizer(), "count": CountVectorizer(), "pairs": TfidfVectorizer(ngram_range=(1, 2))}, 4),
                               ({"only pairs": CountVectorizer(ngram_range=(2, 2)), "words": CountVectorizer()}, 3),
                               ({"in 3 texts": CountVectorizer(min_df=3), "in 2 texts": CountVectorizer(min_df=2)}, 4)):
        label = f"compare_vectorizers({list(vectorizers)}, texts, y, {folds})"
        rows = []
        for name, vectorizer in vectorizers.items():
            scores = [float(cross_val_score(make_pipeline(vectorizer, MultinomialNB()), texts, y, cv=folds, scoring=measure).mean())
                      for measure in ("precision", "recall")]
            rows.append([name] + scores)
        rows.sort(key=lambda row: (-round(row[2], 2), -round(row[1], 2)))
        t.case(label, compare_vectorizers, (vectorizers, texts, y, folds), pd.DataFrame(rows, columns=["name", "precision", "recall"]), 0.0051)


if __name__ == "__main__":
    _docs = ["jadwal ujian kalkulus", "ujian python minggu depan", "resep soto", "belajar python dari nol sampai bisa membuat proyek"]
    _check_all("Topic 26 - Text Classification Exercises", [
        (tokenize, _cases(tokenize, "tokenize", [
            (("GRATIS!! Klik link-ini, ya",), ["gratis", "klik", "link", "ini", "ya"]), (("...",), []), (("",), []),
            (("Jam 7:30\tdi kelas",), ["jam", "7", "30", "di", "kelas"])]), (), ()),
        (word_counts, _cases(word_counts, "word_counts", [
            ((["Klik ini", "klik, klik!"],), {"klik": 3, "ini": 1}), (([],), {}), ((["a b", "B? c", "c c"],), {"a": 1, "b": 2, "c": 3})]),
         ("tokenize",), ()),
        (build_vocabulary, _cases(build_vocabulary, "build_vocabulary", [
            ((["b a a", "c b a"], 2), ["a", "b"]), ((["b a a", "c b a"], 1), ["a", "b", "c"]), ((["b a a", "c b a"], 4), []),
            ((["Zebra zebra", "Ayam, ayam"], 2), ["ayam", "zebra"])]), (), ()),
        (to_matrix, _cases(to_matrix, "to_matrix", [
            ((["Klik klik!", "tugas baru"], ["klik", "tugas"]), np.array([[2, 0], [0, 1]])),
            ((["a b c", "c c", ""], ["c", "a", "x"]), np.array([[1, 1, 0], [2, 0, 0], [0, 0, 0]]))]), (), ("CountVectorizer",)),
        (cosine, _cases(cosine, "cosine", [
            ((np.array([1, 2]), np.array([2, 4])), 1.0), ((np.array([1, 2, 3]), np.array([1, 0, 1])), 0.76), ((np.array([1, 0]), np.array([0, 3])), 0.0), ((np.array([0, 0]), np.array([1, 3])), 0.0),
            ((np.array([1, 1, 0]), np.array([1, 0, 1])), 0.5), ((np.array([3.0, 4]), np.array([4.0, 3])), 0.96)]), (), ("cosine_similarity",)),
        (train_filter, _test_train, (), ()),
        (mistakes, _test_mistakes, (), ()),
        (spam_words, _test_words, (), ()),
        (compare_vectorizers, _test_compare, ("cross_val_score",), ()),
        (search, _cases(search, "search", [
            (("ujian python", _docs[:3], 5), [('ujian python minggu depan', 0.66), ('jadwal ujian kalkulus', 0.29)]),
            (("belajar python", _docs, 1), [('belajar python dari nol sampai bisa membuat proyek', 0.46)]),
            (("sepak bola", _docs, 3), [])]), ("cosine_similarity",), ()),
    ])
