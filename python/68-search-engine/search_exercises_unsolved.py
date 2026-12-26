"""
Topic 68 - Your Own Search Engine Exercises (UNSOLVED)
Topik 68 - Latihan Mesin Pencari Buatanmu (BELUM DIKERJAKAN)
============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python search_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python search_exercises_solved.py --search matrix determinant     search all lessons of
       this course (Exercises 1, 6, 9, 10)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python search_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python search_exercises_solved.py --search matriks determinan     cari di semua materi
       kursus ini (Soal 1, 6, 9, 10)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as search_exercises_solved.py. / Simpan jawabanmu sebagai search_exercises_solved.py.
"""

import math
import random
import re
import sys
from pathlib import Path

# For Exercise 5: (beginning, the letter that it swallowed). / Untuk Soal 5: (awalan, huruf yang ditelannya).
BEGINNINGS = [("", ""), ("di", ""), ("ke", ""), ("se", ""), ("ber", ""), ("ter", ""), ("me", ""), ("mem", ""), ("mem", "p"), ("men", ""), ("men", "t"), ("meng", ""), ("meng", "k"), ("meny", "s"),
              ("pe", ""), ("pem", ""), ("pem", "p"), ("pen", ""), ("pen", "t"), ("peng", ""), ("peng", "k"), ("peny", "s")]
ENDINGS = ["", "kan", "an", "i"]
LAST_ENDINGS = ["", "lah", "kah", "pun", "ku", "mu", "nya"]


def tokens(text):
    """Finished / Sudah jadi: the words of a text, in small letters. / kata-kata sebuah teks, dalam huruf kecil."""
    return re.findall(r"[a-z0-9]+", text.lower())


def unpack(data):
    """Finished / Sudah jadi: the opposite of Exercise 7. / kebalikan dari Soal 7."""
    numbers, last, gap, place = [], 0, 0, 1
    for byte in data:
        gap += byte % 128 * place
        place *= 128
        if byte < 128:
            last += gap
            numbers.append(last)
            gap, place = 0, 1
    return numbers


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def build_index(texts):
    """
    Exercise 1 / Soal 1: Like the last pages of a book (inverted index).
    EN: texts is a dict: name -> text. Return a dict: word -> dict, and this inner dict says how often the
        word is in which text: name -> count. Use tokens(text) to get the words. A text without the word
        doesn't appear in the inner dict.
    ID: texts adalah dict: name -> teks. Kembalikan dict: kata -> dict, dan dict di dalamnya mengatakan
        seberapa sering kata itu ada di teks yang mana: name -> jumlah. Pakai tokens(text) untuk mendapat
        kata-katanya. Teks yang tidak mengandung kata itu tidak muncul di dict dalamnya.
    Example / Contoh: build_index({"a": "Rice, rice!", "b": "fried rice"})
        -> {"rice": {"a": 2, "b": 1}, "fried": {"b": 1}}
    """
    pass


def find_all(index, must, must_not):
    """
    Exercise 2 / Soal 2: rice AND chicken, but NOT spicy.
    EN: index is the result of Exercise 1. must and must_not are lists of words, must has at least one. Return
        a sorted list with the names of all texts that contain every word of must and none of must_not. A word
        can be missing in the index.
    ID: index adalah hasil dari Soal 1. must dan must_not adalah list berisi kata, must berisi minimal satu.
        Kembalikan list terurut berisi nama semua teks yang mengandung setiap kata di must dan tidak satu pun
        dari must_not. Sebuah kata bisa saja tidak ada di index.
    """
    pass


def quality_at(result, good, k):
    """
    Exercise 3 / Soal 3: How good is a search engine? (precision and recall)
    EN: result is the list that the search engine shows, the best first. good is a set with all names that
        really fit. Look only at the first k results. Return a tuple of two numbers:
            precision   which share of the k places is good (always divide by k, also if there are fewer results)
            recall      which share of all good names was found
        k is at least 1, and good isn't empty.
    ID: result adalah list yang ditampilkan mesin pencari, yang terbaik dulu. good adalah set berisi semua
        nama yang benar-benar cocok. Lihat hanya k hasil pertama. Kembalikan tuple berisi dua angka:
            precision   berapa bagian dari k tempat itu yang bagus (selalu bagi dengan k, juga kalau hasilnya
                        lebih sedikit)
            recall      berapa bagian dari semua nama yang bagus yang ditemukan
        k minimal 1, dan good tidak kosong.
    Example / Contoh: quality_at(["a", "x", "b", "c"], {"a", "b", "c", "d"}, 2)   -> (0.5, 0.25)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def find_phrase(places, words):
    """
    Exercise 4 / Soal 4: "machine learning" in quotation marks (phrase search).
    EN: places is a dict: word -> name -> sorted list of the positions where the word is in this text (0 is
        the first word). words is a list with at least one word. Return a sorted list of tuples (name,
        position): all places where these words stand directly after each other in this order. position is the
        place of the first word. A word can be missing in places.
    ID: places adalah dict: kata -> name -> list terurut berisi posisi kata itu di teks tersebut (0 adalah
        kata pertama). words adalah list berisi minimal satu kata. Kembalikan list terurut berisi tuple (name,
        posisi): semua tempat di mana kata-kata ini berdiri langsung berurutan dalam urutan ini. posisi adalah
        tempat kata pertamanya. Sebuah kata bisa saja tidak ada di places.
    Example / Contoh: find_phrase({"fried": {"a": [0, 4]}, "rice": {"a": [1, 9]}}, ["fried", "rice"])   -> [("a", 0)]
    """
    pass


def root_of(word, roots):
    """
    Exercise 5 / Soal 5: menulis, tulisan, tertulis are all tulis (stemming).
    EN: roots is a set of Indonesian root words. An Indonesian word can be built like this:   beginning + root
        + ending + last ending   with the lists BEGINNINGS, ENDINGS and LAST_ENDINGS above. ("mem", "p")
        means: "mem" swallowed the p, so memukul = mem + (p)ukul. Return the root that the word is built from.
        If several are possible, take the longest one, and of equally long ones the first in the alphabet. If
        none is possible, return the word itself.
    ID: roots adalah set berisi kata dasar bahasa Indonesia. Sebuah kata bisa dibentuk seperti ini:   awalan +
        kata dasar + akhiran + akhiran terakhir   dengan list BEGINNINGS, ENDINGS, dan LAST_ENDINGS di atas.
        ("mem", "p") berarti: "mem" menelan huruf p, jadi memukul = mem + (p)ukul. Kembalikan kata dasar
        pembentuk kata itu. Kalau ada beberapa kemungkinan, ambil yang terpanjang, dan dari yang sama panjang,
        yang pertama menurut alfabet. Kalau tidak ada yang mungkin, kembalikan katanya sendiri.
    Example / Contoh: root_of("mengirimkannya", {"kirim", "tulis"})   -> "kirim"
    """
    pass


def bm25(index, lengths, words):
    """
    Exercise 6 / Soal 6: Which text fits best? (BM25)
    EN: index is the result of Exercise 1, lengths says how many words every text has (name -> number), words
        is the search. Return a dict: name -> score, for all texts that contain at least one of the words. The
        score is the sum over all words (a word that isn't in the index gives nothing, a word that is there
        two times in the search counts two times):
            rare * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * length / average))
            rare = math.log(1 + (N - n + 0.5) / (n + 0.5))
        f: how often the word is in this text.   length: the length of this text.   average: the average
                                                 length of all texts.   N: how many texts there are.   n: in
                                                 how many texts the word is.
    ID: index adalah hasil dari Soal 1, lengths mengatakan berapa kata di setiap teks (name -> jumlah), words
        adalah pencariannya. Kembalikan dict: name -> skor, untuk semua teks yang mengandung minimal satu dari
        kata-katanya. Skornya adalah jumlah dari semua kata (kata yang tidak ada di index tidak memberi
        apa-apa, kata yang muncul dua kali di pencarian dihitung dua kali), dengan rumus di atas.
        f: seberapa sering kata itu ada di teks ini.   length: panjang teks ini.   average: rata-rata panjang
                                                       semua teks.   N: berapa banyak teks yang ada.   n: di
                                                       berapa teks kata itu ada.
    """
    pass


def pack(numbers):
    """
    Exercise 7 / Soal 7: An index that fits on the disk (gaps and 7 bits).
    EN: numbers is a sorted list of different whole numbers >= 0 (the numbers of the texts that contain a
        word). Return them as bytes:
            1. Save only the gaps: the first number, then always the difference to the number before.
            2. Write every gap in pieces of 7 bits, the lowest piece first (gap % 128, then gap // 128 and so
               on). All pieces except the last one of a gap get + 128, that means "there is more".
        unpack above is the opposite and helps you to test.
    ID: numbers adalah list terurut berisi bilangan bulat berbeda >= 0 (nomor teks yang mengandung sebuah
        kata). Kembalikan sebagai bytes:
            1. Simpan hanya selisihnya: angka pertama, lalu selalu selisih dengan angka sebelumnya.
            2. Tulis setiap selisih dalam potongan 7 bit, potongan terendah dulu (gap % 128, lalu gap // 128,
               dan seterusnya). Semua potongan kecuali yang terakhir dari sebuah selisih mendapat + 128,
               artinya "masih ada lagi".
        unpack di atas adalah kebalikannya dan membantumu menguji.
    Example / Contoh: pack([5, 8, 400])   -> bytes([5, 3, 136, 3])   (gaps 5, 3, 392, and 392 = 8 + 3 * 128)
    """
    pass


def ndcg(result, points, k):
    """
    Exercise 8 / Soal 8: The best one should be on top (nDCG).
    EN: People gave points to the texts: points is a dict name -> 0 to 3. A name that isn't in it has 0
        points. The value of a list is the sum over its first k places:   points / math.log2(place + 1)
        where the first place is 1. Return the value of result, divided by the value of the best possible list
        (all texts in points, most points first). If the best possible value is 0, return 0.
    ID: Orang-orang memberi poin ke teks-teksnya: points adalah dict name -> 0 sampai 3. Nama yang tidak ada
        di sana punya 0 poin. Nilai sebuah list adalah jumlah dari k tempat pertamanya:   poin /
        math.log2(tempat + 1)   dengan tempat pertama adalah 1. Kembalikan nilai result, dibagi nilai list
        terbaik yang mungkin (semua teks di points, poin terbanyak dulu). Kalau nilai terbaiknya 0, kembalikan
        0.
    Example / Contoh: ndcg(["b", "a"], {"a": 3, "b": 0}, 2)
        -> 0.63093   (the only good one is on place 2: 1 / log2(3))
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def did_you_mean(word, counts):
    """
    Exercise 9 / Soal 9 (Challenge): Did you mean...?
    EN: counts is a dict: word -> how often it was seen. If the word is in it, return it. Otherwise look for
        all words in counts that become this word by ONE typing mistake: a letter is missing, there is one
        letter too many, one letter is wrong, or two neighbors are swapped. Return the most frequent of them,
        equal ones: the first in the alphabet. If there is none, return the word itself. All words consist of
        the letters a to z. counts can have 60000 words and there are many questions: comparing with every
        word takes too long. Better make all possible corrections of the word and look them up.
    ID: counts adalah dict: kata -> seberapa sering terlihat. Kalau katanya ada di sana, kembalikan. Kalau
        tidak, cari semua kata di counts yang menjadi kata ini karena SATU salah ketik: satu huruf hilang,
        satu huruf kelebihan, satu huruf salah, atau dua tetangga tertukar. Kembalikan yang paling sering,
        kalau sama: yang pertama menurut alfabet. Kalau tidak ada, kembalikan katanya sendiri. Semua kata
        terdiri dari huruf a sampai z. counts bisa berisi 60000 kata dan ada banyak pertanyaan: membandingkan
        dengan setiap kata terlalu lama. Lebih baik buat semua kemungkinan perbaikan dari katanya dan cari di
        dict.
    Example / Contoh: did_you_mean("amtriks", {"matriks": 5, "metrik": 9})   -> "matriks"
    """
    pass


def best_part(words, query, size):
    """
    Exercise 10 / Soal 10 (Challenge): The two lines under a search result (snippet).
    EN: words is a long text as a list of words, query is a set of words. Look at all parts of the text with
        `size` words directly after each other, and return the start of the part that contains the most
        DIFFERENT words of the query. Equal ones: the first part. If the text has fewer words than size,
        return 0. A test has 200000 words and a size of 3000: don't count every part again from the beginning.
        When the part moves one step, one word comes in and one goes out.
    ID: words adalah teks panjang sebagai list berisi kata, query adalah set berisi kata. Lihat semua bagian
        teks yang berisi `size` kata berurutan, dan kembalikan awal dari bagian yang mengandung kata query
        BERBEDA paling banyak. Kalau sama: bagian pertama. Kalau teksnya punya lebih sedikit kata daripada
        size, kembalikan 0. Salah satu tes punya 200000 kata dan size 3000: jangan menghitung setiap bagian
        dari awal lagi. Saat bagiannya bergeser satu langkah, satu kata masuk dan satu keluar.
    Example / Contoh: best_part(["a", "x", "a", "a", "b", "x"], {"a", "b"}, 2)   -> 3
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def search_course(typed):
    texts = {}
    for path in sorted(Path(__file__).resolve().parent.parent.glob("*/*")):
        if path.name == "README.md" or path.name.endswith("_basics.py"):
            texts[f"{path.parent.name}/{path.name}"] = path.read_text(encoding="utf-8")
    index = build_index(texts)
    counts = {word: sum(names.values()) for word, names in index.items()}
    words = [did_you_mean(word, counts) for word in tokens(typed)]
    print(f"{len(texts)} files, {len(index)} words. Searching for / Mencari: {' '.join(words)}")
    scores = bm25(index, {name: len(tokens(text)) for name, text in texts.items()}, words)
    for name in sorted(scores, key=lambda name: (-scores[name], name))[:5]:
        text = tokens(texts[name])
        start = best_part(text, set(words), 16)
        shown = " ".join(word.upper() if word in words else word for word in text[start:start + 16])
        print(f"\n{scores[name]:6.2f}  {name}\n        ... {shown} ...")
    if not scores:
        print("Nothing found / Tidak ada yang ditemukan")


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


def _test_index(t):
    rng = random.Random(1)
    cases = [{"a": "Rice, rice!", "b": "fried rice"}, {}, {"a": "", "b": "..."}, {"x": "One two ONE two2 two"}]
    cases += [{name: " ".join(rng.choices(["nasi", "ayam", "Soto", "bakso", "teh"], k=rng.randrange(1, 8))) for name in "pqrs"} for _ in range(3)]
    for texts in cases:
        words = {word for text in texts.values() for word in re.split("[^a-z0-9]+", text.lower()) if word}
        expected = {word: {name: re.split("[^a-z0-9]+", text.lower()).count(word) for name, text in texts.items() if word in re.split("[^a-z0-9]+", text.lower())} for word in words}
        got = t.call(f"build_index({texts})", build_index, texts)
        t.ok(f"build_index({texts})", got == expected, f"expected {expected}, got {got!r}")


def _test_all(t):
    menu = {"a": "rice chicken spicy", "b": "rice chicken", "c": "rice tofu", "d": "noodle chicken", "e": "rice rice chicken egg"}
    index = {word: {name: text.split().count(word) for name, text in menu.items() if word in text.split()} for word in " ".join(menu.values()).split()}
    for must, must_not in ((["rice", "chicken"], ["spicy"]), (["rice"], []), (["rice", "chicken"], []), (["chicken"], ["rice", "egg"]), (["pizza"], []), (["rice", "pizza"], []), (["rice"], ["pizza"]), (["tofu"], ["tofu"]), (["egg", "chicken", "rice"], ["tofu", "spicy"]), (["rice", "tofu", "egg"], [])):
        expected = [name for name, text in menu.items() if all(word in text.split() for word in must) and not any(word in text.split() for word in must_not)]
        t.case(f"find_all(index of {menu}, {must}, {must_not})", find_all, (index, must, must_not), expected)


def _test_quality(t):
    for result, good, k, expected in ((["a", "x", "b", "c"], {"a", "b", "c", "d"}, 2, (1 / 2, 1 / 4)), (["a", "x", "b", "c"], {"a", "b", "c", "d"}, 4, (3 / 4, 3 / 4)), (["a"], {"a"}, 5, (1 / 5, 1.0)), ([], {"a", "b"}, 3, (0.0, 0.0)), (["x", "y", "a"], {"a"}, 2, (0.0, 0.0)), (["a", "b", "x"], {"a", "b"}, 1, (1.0, 1 / 2)), (["a", "b", "x"], {"a", "b"}, 3, (2 / 3, 1.0))):
        t.case(f"quality_at({result}, {sorted(good)} as a set, {k})", quality_at, (result, good, k), expected)


def _test_phrase(t):
    rng = random.Random(2)
    menus = [{"a": "fried rice and fried egg", "b": "rice fried", "c": "very fried rice fried rice"}] + [{name: " ".join(rng.choices("xyz", k=12)) for name in "cab"} for _ in range(4)]
    for texts in menus:
        places = {}
        for name, text in texts.items():
            for place, word in enumerate(text.split()):
                places.setdefault(word, {}).setdefault(name, []).append(place)
        for words in (["fried", "rice"], ["rice"], ["fried", "pizza"], ["fried", "rice", "fried"], ["x", "y"], ["x", "x"], ["y", "z", "x"], ["pizza", "x"]):
            expected = sorted((name, start) for name, text in texts.items() for start in range(len(text.split()) - len(words) + 1) if text.split()[start:start + len(words)] == words)
            t.case(f"find_phrase(places of {texts}, {words})", find_phrase, (places, words), expected)


def _test_root(t):
    roots = {"tulis", "kirim", "sapu", "pukul", "mukul", "baca", "ajar", "lari", "lar", "makan", "mak", "beri", "ber", "buku", "kan", "main", "minum", "coba", "sama", "pakai", "temu", "atur", "didik", "arang", "karang", "yapu"}
    checks = ["mengirimkannya", "menulis", "tulisan", "tertulis", "tulisannyalah", "memukul", "menyapu", "membaca", "bacaan", "pelajar", "belajar", "berlari", "makanan", "dimakan", "bukuku", "buku", "pizza", "bermain", "permainan", "mainkanlah", "minumannya", "pengiriman", "penulis", "penyapu", "pemukul", "cobalah", "bersama", "samakah", "dipakainya", "ditemukan", "pertemuan", "aturan", "pengatur", "didik", "dididik", "pendidikan", "kekirimi", "diberikan", "kan", "nya", "beri", "apu", "ulis", "mengarang", "arangnya"]
    for word in checks:
        possible = []
        for root in roots:
            for beginning, letter in BEGINNINGS:
                if root.startswith(letter):
                    for ending in ENDINGS:
                        for last in LAST_ENDINGS:
                            if beginning + root[len(letter):] + ending + last == word:
                                possible.append(root)
        longest = max(map(len, possible), default=0)
        t.case(f"root_of({word!r}, {sorted(roots)} as a set)", root_of, (word, roots), min([root for root in possible if len(root) == longest], default=word))
    t.case("root_of('menulis', an empty set)", root_of, ("menulis", set()), "menulis")


def _test_bm25(t):
    rng = random.Random(3)
    menus = [{"a": "rice rice chicken", "b": "rice", "c": "noodle soup with a lot of chicken and more chicken"}, {"a": "x"}]
    menus += [{name: " ".join(rng.choices(["nasi", "ayam", "soto", "bakso", "teh", "es"], weights=[9, 5, 3, 2, 2, 1], k=rng.randrange(3, 30))) for name in "abcdefgh"} for _ in range(3)]
    for texts in menus:
        lists = {name: text.split() for name, text in texts.items()}
        index = {word: {name: words.count(word) for name, words in lists.items() if word in words} for word in " ".join(texts.values()).split()}
        lengths = {name: len(words) for name, words in lists.items()}
        average = sum(map(len, lists.values())) / len(lists)
        for query in (["rice"], ["chicken", "soup"], ["pizza"], [], ["nasi", "es"], ["soto", "soto", "teh"], ["x"]):
            expected = {}
            for name, words in lists.items():
                if set(words) & set(query):
                    total = 0
                    for word in query:
                        n, f = sum(word in other for other in lists.values()), words.count(word)
                        total += math.log((len(lists) + 1) / (n + 0.5)) * f * 2.2 / (f + 0.3 + 0.9 * len(words) / average)
                    expected[name] = total
            label = f"bm25(index of {texts}, lengths, {query})"
            got = t.call(label, bm25, index, lengths, query)
            t.ok(label, isinstance(got, dict) and set(got) == set(expected), f"these texts should have a score: {sorted(expected)}, got {got!r}")
            if t.problem:
                return
            for name in expected:
                t.ok(label, abs(got[name] - expected[name]) < 1e-9, f"the score of {name!r} should be {expected[name]}, got {got[name]}")


def _test_pack(t):
    rng = random.Random(4)
    for numbers in ([5, 8, 400], [], [0], [127], [128], [0, 128, 256], [16383, 32767], [16384], [1, 2, 3, 10**9], sorted(rng.sample(range(10**6), 40)), sorted(rng.sample(range(500), 60))):
        expected = b""
        for before, number in zip([0] + numbers, numbers):
            bits = bin(number - before)[2:]
            bits = "0" * (-len(bits) % 7) + bits
            parts = [int(bits[i:i + 7], 2) for i in range(0, len(bits), 7)][::-1]
            expected += bytes([part + 128 for part in parts[:-1]] + parts[-1:])
        got = t.call(f"pack({numbers})", pack, numbers)
        t.ok(f"pack({numbers})", isinstance(got, bytes), f"expected bytes, got {got!r}")
        t.ok(f"pack({numbers})", got == expected, f"expected bytes({list(expected)}), got bytes({list(got) if isinstance(got, bytes) else got!r})")


def _test_ndcg(t):
    log3 = math.log(3) / math.log(2)
    for result, points, k, expected in (
            (["b", "a"], {"a": 3, "b": 0}, 2, 1 / log3), (["a", "b"], {"a": 3, "b": 0}, 2, 1.0), (["b", "a"], {"a": 3, "b": 1}, 2, (1 + 3 / log3) / (3 + 1 / log3)),
            (["b", "a"], {"a": 3, "b": 1}, 1, 1 / 3), (["x", "y"], {"a": 2}, 2, 0.0), (["a"], {"a": 0}, 3, 0), ([], {"a": 1}, 3, 0.0), (["a", "b", "c"], {"c": 3}, 2, 0.0),
            (["a"], {"a": 2, "b": 2, "c": 2}, 3, 1 / (1 + 1 / log3 + 1 / 2)), (["x", "a", "y", "b"], {"b": 1, "a": 2, "c": 3}, 4, (2 / log3 + math.log(2) / math.log(5)) / (3 + 2 / log3 + 1 / 2)), (["a"], {}, 2, 0)):
        t.case(f"ndcg({result}, {points}, {k})", ndcg, (result, points, k), expected)


def _one_mistake(a, b):
    if len(a) == len(b):
        wrong = [i for i in range(len(a)) if a[i] != b[i]]
        return len(wrong) == 1 or len(wrong) == 2 and wrong[1] == wrong[0] + 1 and a[wrong[0]] == b[wrong[1]] and a[wrong[1]] == b[wrong[0]]
    short, long = sorted((a, b), key=len)
    return len(long) == len(short) + 1 and any(long[:i] + long[i + 1:] == short for i in range(len(long)))


def _test_mean(t):
    counts = {"matriks": 5, "metrik": 9, "matrik": 4, "vektor": 7, "faktor": 7, "nilai": 3, "a": 1, "rata": 6, "data": 6, "kata": 2, "mata": 8}
    for word in ("amtriks", "matriks", "kata", "matrik", "vektro", "vaktor", "nila", "nilaii", "xnilai", "nlai", "pata", "zata", "aata", "b", "", "pizza", "metriks", "nialai", "liani", "tada", "ata", "matrikss", "vketro"):
        possible = [other for other in counts if _one_mistake(word, other)]
        expected = word if word in counts or not possible else sorted(possible, key=lambda other: (-counts[other], other))[0]
        t.case(f"did_you_mean({word!r}, {counts})", did_you_mean, (word, counts), expected)
    rng = random.Random(5)
    many = {"".join(rng.choices("abcdefghijklmnopqrstuvwxyz", k=8)): number for number in range(60000)}
    chosen = rng.sample(sorted(many), 300)
    t.current = "300 questions with 60000 words"
    for word in chosen:
        got = did_you_mean(word[:3] + word[4:], many)
        t.ok(t.current, _one_mistake(word[:3] + word[4:], got) and many[got] >= many[word], f"did_you_mean({word[:3] + word[4:]!r}) should find {word!r}, got {got!r}")


def _test_part(t):
    rng = random.Random(6)
    cases = [(["a", "x", "a", "a", "b", "x"], {"a", "b"}, 2), (["a", "b"], {"b"}, 5), ([], {"a"}, 3), (["x", "y"], {"a"}, 1), (["x", "a"], {"a"}, 1), (["x", "b", "a"], {"a", "b"}, 3), (["a", "a", "b"], {"a", "b"}, 2), (["b", "x", "x", "a"], {"a", "b"}, 3)]
    cases += [(rng.choices("abcxyz", weights=[1, 1, 1, 4, 4, 4], k=25), {"a", "b", "c"}, rng.randrange(2, 9)) for _ in range(12)]
    for words, query, size in cases:
        values = [len(set(words[start:start + size]) & query) for start in range(len(words) - size + 1)]
        t.case(f"best_part({words}, {sorted(query)} as a set, {size})", best_part, (words, query, size), values.index(max(values)) if values else 0)
    words = rng.choices([f"w{number}" for number in range(5000)], k=200000)
    words[150000:150040] = [f"q{number}" for number in range(40)]
    t.current = "200000 words, size 3000"
    got = best_part(words, {f"q{number}" for number in range(40)}, 3000)
    t.ok(t.current, got == 150040 - 3000, f"expected {150040 - 3000}, got {got!r}")


if __name__ == "__main__":
    if "--search" in sys.argv:
        search_course(" ".join(sys.argv[sys.argv.index("--search") + 1:]))
        raise SystemExit
    _check_all("Topic 68", [
        (build_index, _test_index, (), ()),
        (find_all, _test_all, (), ()),
        (quality_at, _test_quality, (), ()),
        (find_phrase, _test_phrase, (), ()),
        (root_of, _test_root, (), ()),
        (bm25, _test_bm25, (), ()),
        (pack, _test_pack, (), ()),
        (ndcg, _test_ndcg, (), ()),
        (did_you_mean, _test_mean, (), ()),
        (best_part, _test_part, (), ()),
    ])
