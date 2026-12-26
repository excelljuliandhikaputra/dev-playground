"""
Topic 33 - Final Project: Sentiment Reader (UNSOLVED)
Topik 33 - Proyek Akhir: Pembaca Sentimen (BELUM DIKERJAKAN)
============================================================
EN - What is this?
    A program that reads reviews in everyday Indonesian ("loginnya gak lancarrr!!!") and says whether
    they are positive, neutral or negative. Read README.md and run sentiment_basics.py first.
ID - Ini apa?
    Program yang membaca ulasan dalam bahasa Indonesia sehari-hari ("loginnya gak lancarrr!!!") lalu
    menentukan apakah nadanya positif, netral, atau negatif. Baca README.md dan jalankan
    sentiment_basics.py dulu.

EN - How to use:
    1. Replace every `pass`, in the order of the build steps in README.md.
    2. Test your functions:   python sentiment_reader_unsolved.py --check
    3. Start the program:     python sentiment_reader_unsolved.py
ID - Cara pakai:
    1. Ganti setiap `pass`, sesuai urutan pengerjaan di README.md.
    2. Uji fungsimu:          python sentiment_reader_unsolved.py --check
    3. Jalankan programnya:   python sentiment_reader_unsolved.py

Rules / Aturan:
    - Only use Topic 01-33 material. / Hanya pakai materi Topik 01-33.
    - "clean" always means: a text after clean_text(). / "clean" selalu berarti: teks setelah clean_text().
    - Reuse your own functions. No hardcoding. Don't edit the checker.
      Pakai ulang fungsimu sendiri. Jangan hardcode. Jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as sentiment_reader_solved.py.
Simpan jawabanmu sebagai sentiment_reader_solved.py.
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
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline

HERE = Path(__file__).parent
REVIEW_FILE = HERE / "app_reviews.csv"      # made-up reviews of a campus app that doesn't exist
MINIMUM_SURE = 0.5
NEGATIONS = ["tidak", "bukan", "belum", "jangan"]
SLANG = {"gak": "tidak", "ga": "tidak", "nggak": "tidak", "gk": "tidak", "bgt": "banget", "tp": "tapi",
         "makasih": "terima kasih", "min": "admin"}


# ---------------------------------------------------------------------------
# PART 1 - CLEAN THE TEXTS / BERSIHKAN TEKSNYA
# ---------------------------------------------------------------------------

def shorten(word):
    """
    1. EN: Three or more equal letters in a row become one letter. Two stay two.
       ID: Tiga huruf sama atau lebih yang berurutan menjadi satu huruf. Dua tetap dua.
    Examples / Contoh:
        shorten("baguuusss")   -> 'bagus'
        shorten("maaf")        -> 'maaf'
    """
    pass


def clean_text(text):
    """
    2. EN: Lower case, every character that isn't a letter or a digit becomes a space, split into words,
           shorten() every word, translate it with SLANG if it is in there, and join with one space.
       ID: Huruf kecil, setiap karakter yang bukan huruf atau angka menjadi spasi, pecah menjadi kata,
           shorten() setiap kata, terjemahkan dengan SLANG kalau ada di sana, lalu gabungkan dengan satu
           spasi.
    Example / Contoh:
        clean_text("Loginnya GAK lancarrr!!!")   -> 'loginnya tidak lancar'
    """
    pass


def mark_negation(clean):
    """
    3. EN: Glue every word of NEGATIONS to the next word with "_". A word that is already glued to the word
           before it is finished. A negation at the end stays alone.
       ID: Tempelkan setiap kata dari NEGATIONS ke kata berikutnya dengan "_". Kata yang sudah ditempelkan ke
           kata sebelumnya sudah selesai. Negasi di akhir tetap sendiri.
    Examples / Contoh:
        mark_negation("loginnya tidak lancar sekali")   -> 'loginnya tidak_lancar sekali'
        mark_negation("jadwalnya belum")                -> 'jadwalnya belum'
    """
    pass


def label_of(stars):
    """
    4. EN: 1 or 2 stars -> "negative", 3 -> "neutral", 4 or 5 -> "positive".
       ID: 1 atau 2 bintang -> "negative", 3 -> "neutral", 4 atau 5 -> "positive".
    """
    pass


def load_reviews(path):
    """
    5. EN: Read the CSV (columns date, stars, text). Remove the rows without a text, without stars, or with
           stars outside 1-5. Add the columns "clean" (clean_text) and "label" (label_of). Then keep only the
           first of all rows with the same clean text. Return the columns date, text, clean, label with a new
           index 0, 1, 2, ...
       ID: Baca CSV-nya (kolom date, stars, text). Buang baris tanpa teks, tanpa bintang, atau dengan bintang
           di luar 1-5. Tambahkan kolom "clean" (clean_text) dan "label" (label_of). Lalu simpan hanya yang
           pertama dari semua baris dengan teks clean yang sama. Kembalikan kolom date, text, clean, label
           dengan index baru 0, 1, 2, ...
    """
    pass


# ---------------------------------------------------------------------------
# PART 2 - COMPARE MODELS / BANDINGKAN MODEL
# ---------------------------------------------------------------------------

def make_models():
    """
    6. EN: Return a dict: name -> untrained model, in this order:
               "always the same"    a DummyClassifier that always answers the most frequent class
               "words"              TfidfVectorizer + LogisticRegression
               "words and pairs"    the same, but the vectorizer also counts pairs of words
               "marked negation"    the same as "words", but with mark_negation as preprocessor
           Every LogisticRegression gets class_weight="balanced" and max_iter=1000.
       ID: Kembalikan dict: nama -> model yang belum dilatih, dengan urutan di atas: DummyClassifier yang
           selalu menjawab kelas tersering; TfidfVectorizer + LogisticRegression; sama, tapi vectorizer juga
           menghitung pasangan kata; sama seperti "words", tapi dengan mark_negation sebagai preprocessor.
           Setiap LogisticRegression memakai class_weight="balanced" dan max_iter=1000.
    """
    pass


def compare_models(models, texts, labels):
    """
    7. EN: Give every model a score: the average macro F1 of a cross-validation with 5 parts (cv=5,
           scoring="f1_macro"), rounded to 3 decimals. Return a DataFrame with the columns "model" and
           "score", best first, index 0, 1, 2, ...
       ID: Beri setiap model skor: rata-rata macro F1 dari cross-validation dengan 5 bagian (cv=5,
           scoring="f1_macro"), dibulatkan 3 desimal. Kembalikan DataFrame dengan kolom "model" dan "score",
           yang terbaik lebih dulu, index 0, 1, 2, ...
    """
    pass


# ---------------------------------------------------------------------------
# PART 3 - READ THE MISTAKES / BACA KESALAHANNYA
# ---------------------------------------------------------------------------

def kind_of(clean):
    """
    8. EN: What kind of review is it? "but" if one of the words is "tapi", otherwise "negation" if one of the
           words is in NEGATIONS, otherwise "simple".
       ID: Jenis ulasan apa ini? "but" kalau salah satu katanya "tapi", kalau tidak "negation" kalau salah satu
           katanya ada di NEGATIONS, selain itu "simple".
    """
    pass


def report_by_kind(texts, labels, guesses):
    """
    9. EN: Three lists of the same length: clean texts, real labels, guesses of a model. Return a DataFrame with
           the columns "kind", "reviews" (how many) and "accuracy" (2 decimals), the lowest accuracy first,
           index 0, 1, 2, ... Only the kinds that occur.
       ID: Tiga list yang sama panjang: teks clean, label asli, tebakan sebuah model. Kembalikan DataFrame
           dengan kolom "kind", "reviews" (jumlahnya), dan "accuracy" (2 desimal), akurasi terendah lebih
           dulu, index 0, 1, 2, ... Hanya jenis yang muncul.
    """
    pass


def worst_mistakes(model, texts, labels, n):
    """
    10. EN: The mistakes where the trained model was most sure. Return a DataFrame with the columns "text",
            "label", "guess" and "chance" (the highest chance of predict_proba, 2 decimals) with at most n
            WRONG guesses, the highest chance first, index 0, 1, 2, ...
        ID: Kesalahan yang modelnya paling yakin. Kembalikan DataFrame dengan kolom "text", "label", "guess",
            dan "chance" (peluang tertinggi dari predict_proba, 2 desimal) berisi maksimal n tebakan yang
            SALAH, peluang tertinggi lebih dulu, index 0, 1, 2, ...
    """
    pass


def strong_words(model, label, n):
    """
    11. EN: model is a trained pipeline (vectorizer + LogisticRegression) with three classes. Return a list of
            the n words with the highest weights for this label, strongest first.
        ID: model adalah pipeline terlatih (vectorizer + LogisticRegression) dengan tiga kelas. Kembalikan list
            berisi n kata dengan bobot tertinggi untuk label ini, yang terkuat lebih dulu.
    """
    pass


# ---------------------------------------------------------------------------
# PART 4 - USE IT / PAKAI MODELNYA
# ---------------------------------------------------------------------------

def read_review(model, text, minimum):
    """
    12. EN: Clean one new review and return a tuple (label, chance) with the highest chance, 2 decimals. If the
            chance is below `minimum`, the label is "unsure". If nothing is left after the cleaning (for example
            "!!!"), return ("unsure", 0.0).
        ID: Bersihkan satu ulasan baru dan kembalikan tuple (label, peluang) dengan peluang tertinggi, 2 desimal.
            Kalau peluangnya di bawah `minimum`, labelnya "unsure". Kalau tidak ada yang tersisa setelah
            dibersihkan (misalnya "!!!"), kembalikan ("unsure", 0.0).
    """
    pass


def month_report(df):
    """
    13. EN: df has the columns "date" (text like "2026-08-17") and "label". Return a DataFrame with the columns
            "month" ("2026-08"), "reviews" (how many) and "negative" (percent of negative reviews, 1 decimal),
            sorted by month, index 0, 1, 2, ...
        ID: df punya kolom "date" (teks seperti "2026-08-17") dan "label". Kembalikan DataFrame dengan kolom
            "month" ("2026-08"), "reviews" (jumlahnya), dan "negative" (persen ulasan negatif, 1 desimal), urut
            menurut bulan, index 0, 1, 2, ...
    """
    pass


# ---------------------------------------------------------------------------
# PART 5 - THE PROGRAM / PROGRAMNYA
# ---------------------------------------------------------------------------

def main():
    """
    EN: Load the reviews and split them once: 25% test, random_state=0, stratify by label. Then a menu that
        repeats until 0:
            1. Compare models     compare_models() on the training part
            2. Final test         train ONE model of your choice on the training part. Print, for the test
                                  part, report_by_kind() and three worst_mistakes(), and 6 strong_words()
                                  for every label
            3. Read a review      ask a text, print the answer of read_review() with MINIMUM_SURE
            4. Months             month_report() of all reviews
            0. Exit
        Menu 3 needs the model of menu 2. No model yet or an empty text -> a friendly message, no crash.
    ID: Muat ulasannya dan bagi sekali: 25% test, random_state=0, stratify menurut label. Lalu menu yang
        berulang sampai 0: bandingkan model, tes akhir, baca satu ulasan, laporan bulanan, keluar (detailnya di
        atas). Menu 3 butuh model dari menu 2. Belum ada model atau teks kosong -> pesan yang ramah, tanpa
        crash.
    """
    # EN: Delete these two lines when you start. / ID: Hapus dua baris ini saat mulai.
    print("main() is not implemented yet. Test your functions first:")
    print(f"python {Path(__file__).name} --check")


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


import re
import tempfile


# EN: The checker has its own code, so it doesn't show you the answer.
# ID: Checker punya kode sendiri, jadi tidak membocorkan jawabannya.
def _clean(text):
    text = re.sub(r"(\w)\1\1+", r"\1", re.sub(r"[\W_]", " ", text.lower()))
    return " ".join(SLANG.get(word, word) for word in text.split())


def _marked(clean):
    return re.sub(rf"\b({'|'.join(NEGATIONS)}) (\S+)", r"\1_\2", clean)


def _logistic(**settings):
    return make_pipeline(TfidfVectorizer(**settings), LogisticRegression(class_weight="balanced", max_iter=1000))


def _small_data(n, seed):
    rng = np.random.default_rng(seed)
    words = {"positive": ["bagus", "cepat", "tidak lambat", "lancar"], "neutral": ["biasa", "lumayan", "standar", "cukup"],
             "negative": ["lambat", "error", "tidak bagus", "tidak cepat"]}
    texts, labels = [], []
    for number in range(n):
        label = ["positive", "negative", "positive", "neutral", "negative"][number % 5]
        real = label if rng.random() > 0.12 else "neutral"
        texts.append(" ".join(rng.choice(["login", "menu", "jadwal", "dan", "tapi", "saja"], 2).tolist() + rng.choice(words[real], 2).tolist()))
        labels.append(label)
    return texts, labels


def _test_load(t):
    content = ("date,stars,text\n2026-01-01,5,Bagusss!\n2026-01-02,1,\n2026-01-03,,ada teks\n2026-01-04,0,nol\n2026-01-05,6,enam\n"
               "2026-01-06,1,bagus\n2026-01-07,3,\"gak bagus, tp cepat\"\n2026-01-08,2,TIDAK bagus tapi cepat\n2026-01-09,1,lambat bgt\n2026-01-10,4,Mantap\n")
    expected = pd.DataFrame({"date": ["2026-01-01", "2026-01-07", "2026-01-09", "2026-01-10"], "text": ["Bagusss!", "gak bagus, tp cepat", "lambat bgt", "Mantap"],
                             "clean": ["bagus", "tidak bagus tapi cepat", "lambat banget", "mantap"], "label": ["positive", "neutral", "negative", "positive"]})
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "small.csv"
        path.write_text(content, encoding="utf-8")
        t.case("load_reviews(a small file with 10 rows)", load_reviews, (path,), expected)
        got = load_reviews(path)
        t.ok("load_reviews(a small file with 10 rows)", got.index.tolist() == [0, 1, 2, 3], f"index: expected [0, 1, 2, 3], got {got.index.tolist()}")
        path.write_text("date,stars,text\n2026-02-02,3,Lumayannn\n", encoding="utf-8")
        t.case("load_reviews(a file with 1 row)", load_reviews, (path,), pd.DataFrame({"date": ["2026-02-02"], "text": ["Lumayannn"], "clean": ["lumayan"], "label": ["neutral"]}))


def _test_models(t):
    texts, labels = _small_data(60, 1)
    label = "make_models()"
    models = t.call(label, make_models)
    names = ["always the same", "words", "words and pairs", "marked negation"]
    t.ok(label, isinstance(models, dict) and list(models) == names, f"expected a dict with the keys {names}, got {list(models) if isinstance(models, dict) else models!r}")
    if not isinstance(models, dict) or list(models) != names:
        return
    good = [DummyClassifier(strategy="most_frequent"), _logistic(), _logistic(ngram_range=(1, 2)), _logistic(preprocessor=_marked)]
    for name, mine in zip(names, good):
        t.current = f"make_models()[{name!r}] after training"
        trained, mine = models[name].fit(texts, labels), mine.fit(texts, labels)
        problem = _difference(mine.predict_proba(texts), trained.predict_proba(texts), 1e-3)
        t.ok(t.current, problem is None, f"it doesn't behave as described ({problem})")


def _test_compare(t):
    models = {"lazy": DummyClassifier(strategy="most_frequent"), "single": _logistic(), "pairs": _logistic(ngram_range=(1, 2))}
    for n, seed, names in ((100, 2, ["lazy", "single", "pairs"]), (70, 7, ["pairs", "lazy"])):
        texts, labels = _small_data(n, seed)
        rows = [(name, round(sum(cross_val_score(models[name], texts, labels, cv=5, scoring="f1_macro")) / 5, 3)) for name in names]
        rows.sort(key=lambda row: -row[1])
        label = f"compare_models({len(names)} models, {n} texts, labels)"
        chosen = {name: models[name] for name in names}
        t.case(label, compare_models, (chosen, texts, labels), pd.DataFrame(rows, columns=["model", "score"]))
        got = compare_models(chosen, texts, labels)
        t.ok(label, got.index.tolist() == list(range(len(names))), "use a new index: 0, 1, 2, ...")


def _test_worst(t):
    texts, labels = _small_data(120, 3)
    model = _logistic().fit(texts[:80], labels[:80])
    chances = model.predict_proba(texts[80:]).tolist()
    rows, seen = [], set()
    for text, label, row in zip(texts[80:], labels[80:], chances):
        guess = model.classes_[row.index(max(row))]
        if guess != label and text not in seen:
            rows.append((text, label, str(guess), max(row)))
        seen.add(text)
    keep = [i for i, text in enumerate(texts[80:]) if text not in texts[80:][:i]]
    rows.sort(key=lambda row: -row[3])
    test_texts, test_labels = [texts[80 + i] for i in keep], [labels[80 + i] for i in keep]
    for n in (3, 1, 99):
        expected = pd.DataFrame([(*row[:3], round(row[3], 2)) for row in rows[:n]], columns=["text", "label", "guess", "chance"])
        t.case(f"worst_mistakes(model, texts, labels, {n})", worst_mistakes, (model, test_texts, test_labels, n), expected)
        got = worst_mistakes(model, test_texts, test_labels, n)
        t.ok(f"worst_mistakes(model, texts, labels, {n})", got.index.tolist() == list(range(len(got))), "use a new index: 0, 1, 2, ...")


def _test_strong(t):
    texts, labels = _small_data(100, 4)
    model = _logistic().fit(texts, labels)
    names = list(model[0].get_feature_names_out())
    for label, n in (("positive", 3), ("negative", 4), ("neutral", 2)):
        weights = model[-1].coef_[["negative", "neutral", "positive"].index(label)].tolist()
        expected = [str(name) for _, name in sorted(zip(weights, names), reverse=True)[:n]]
        t.case(f"strong_words(model, {label!r}, {n})", strong_words, (model, label, n), expected)


def _test_read(t):
    model = _logistic(preprocessor=_marked).fit(*_small_data(100, 5))
    for text, minimum in (("Loginnya BAGUSSS, cepat!", 0.5), ("gak bagus bgt", 0.5), ("lumayan... standar", 0.5), ("menu error tp cepat", 0.99), ("menu error tp cepat", 0.0)):
        row = model.predict_proba([_clean(text)])[0].tolist()
        label = str(model.classes_[row.index(max(row))]) if max(row) >= minimum else "unsure"
        t.case(f"read_review(model, {text!r}, {minimum})", read_review, (model, text, minimum), (label, round(max(row), 2)))
    for text in ("!!!", ""):
        t.case(f"read_review(model, {text!r}, 0.0)", read_review, (model, text, 0.0), ("unsure", 0.0))


if __name__ == "__main__":
    if "--check" not in sys.argv:
        main()
        raise SystemExit
    _dates = pd.DataFrame({"date": ["2026-09-01", "2026-08-17", "2026-08-30", "2025-12-31", "2026-08-01"], "text": list("abcde"),
                           "label": ["negative", "negative", "positive", "neutral", "neutral"]}, index=[4, 2, 9, 1, 7])
    _kinds = (["login lancar", "tidak lancar", "bagus tapi berat", "belum bisa", "bukan tapi", "cepat", "jangan update"],
              ["positive", "negative", "neutral", "negative", "neutral", "positive", "negative"],
              ["positive", "positive", "neutral", "negative", "negative", "positive", "negative"])
    _check_all("Topic 33 - Sentiment Reader", [
        (shorten, _cases(shorten, "shorten", [
            (("baguuusss",), "bagus"), (("maaf",), "maaf"), (("maaaf",), "maf"), (("",), ""), (("aaa",), "a"), (("saaat",), "sat"), (("hmmmm",), "hm"), (("aabbbcc",), "aabcc")]), (), ()),
        (clean_text, _cases(clean_text, "clean_text", [
            (("Loginnya GAK lancarrr!!!",), "loginnya tidak lancar"), (("  Makasihhh,min.",), "terima kasih admin"), (("menu-nilai   ga bisa",), "menu nilai tidak bisa"),
            (("GAKKK bgt",), "tidak banget"), (("!!! 👍",), ""), (("minta 2 fitur",), "minta 2 fitur")]), ("shorten",), ()),
        (mark_negation, _cases(mark_negation, "mark_negation", [
            (("loginnya tidak lancar sekali",), "loginnya tidak_lancar sekali"), (("jadwalnya belum",), "jadwalnya belum"), (("",), ""),
            (("tidak bagus dan bukan cepat",), "tidak_bagus dan bukan_cepat"), (("belum tidak jangan lambat",), "belum_tidak jangan_lambat"), (("sebelum itu",), "sebelum itu")]), (), ()),
        (label_of, _cases(label_of, "label_of", [((1,), "negative"), ((2,), "negative"), ((3,), "neutral"), ((4,), "positive"), ((5.0,), "positive")]), (), ()),
        (load_reviews, _test_load, ("clean_text", "label_of"), ()),
        (make_models, _test_models, ("mark_negation",), ()),
        (compare_models, _test_compare, ("cross_val_score",), ()),
        (kind_of, _cases(kind_of, "kind_of", [
            (("login lancar",), "simple"), (("tidak lancar",), "negation"), (("tidak bagus tapi cepat",), "but"), (("sebelumnya bagus",), "simple"), (("tapioka",), "simple"), (("",), "simple"), (("jangan",), "negation")]), (), ()),
        (report_by_kind, _cases(report_by_kind, "report_by_kind", [
            (_kinds, pd.DataFrame({"kind": ["but", "negation", "simple"], "reviews": [2, 3, 2], "accuracy": [0.5, 0.67, 1.0]})),
            ((["cepat", "tidak bagus"], ["positive", "negative"], ["negative", "negative"]), pd.DataFrame({"kind": ["simple", "negation"], "reviews": [1, 1], "accuracy": [0.0, 1.0]}))]), ("kind_of",), ()),
        (worst_mistakes, _test_worst, ("predict_proba",), ()),
        (strong_words, _test_strong, (), ()),
        (read_review, _test_read, ("clean_text",), ()),
        (month_report, _cases(month_report, "month_report", [
            ((_dates,), pd.DataFrame({"month": ["2025-12", "2026-08", "2026-09"], "reviews": [1, 3, 1], "negative": [0.0, 33.3, 100.0]})),
            ((_dates[:2],), pd.DataFrame({"month": ["2026-08", "2026-09"], "reviews": [1, 1], "negative": [100.0, 100.0]}))]), (), ()),
    ])
