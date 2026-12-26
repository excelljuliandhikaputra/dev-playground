"""
Topic 84 - Indonesian for Computers Exercises (UNSOLVED)
Topik 84 - Latihan Bahasa Indonesia untuk Komputer (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python indonesian_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python indonesian_exercises_solved.py --read "Anak2 dirumah Dr. Budi membacakan 25 buku.
       Harganya 1,5 juta!" Your functions take the text apart. Use any text you like, but keep the quotes.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python indonesian_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python indonesian_exercises_solved.py --read "Anak2 dirumah Dr. Budi membacakan 25 buku.
       Harganya 1,5 juta!" Fungsi buatanmu membongkar teksnya. Pakai teks apa pun yang kamu mau, tapi tanda
       kutipnya jangan dihapus.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as indonesian_exercises_solved.py. / Simpan jawabanmu sebagai indonesian_exercises_solved.py.
"""

import re
import sys

ONES = ["nol", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan"]

# Exercise 9: prefix -> what the beginning of the root can be instead ("" = nothing, just take the prefix away)
# Soal 9: awalan -> apa yang bisa menjadi awal kata dasarnya ("" = tidak ada, awalannya cukup dibuang)
PREFIXES = {"di": [""], "ke": [""], "se": [""], "ter": [""], "be": [""], "ber": [""], "bel": [""], "per": [""], "pel": [""],
            "me": [""], "mem": ["", "p"], "men": ["", "t"], "meny": ["s"], "meng": ["", "k"], "menge": [""],
            "pe": [""], "pem": ["", "p"], "pen": ["", "t"], "peny": ["s"], "peng": ["", "k"], "penge": [""]}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def write_out_twos(text):
    """
    Exercise 1 / Soal 1: Anak2 jaman now.
    EN: In chats, people write "anak2" for "anak-anak". Replace every word of this kind: at least three
        letters, then a 2, then maybe more letters ("jalan2nya" becomes "jalan-jalannya"). The second half is
        written in small letters. Everything else stays, also "H2O" and "tahun2026".
    ID: Di chat, orang menulis "anak2" untuk "anak-anak". Ganti setiap kata seperti ini: minimal tiga huruf,
        lalu angka 2, lalu mungkin huruf lagi ("jalan2nya" menjadi "jalan-jalannya"). Bagian keduanya ditulis
        dengan huruf kecil. Yang lain tetap, juga "H2O" dan "tahun2026".
    Example / Contoh: write_out_twos("Anak2 suka jalan2.")   -> "Anak-anak suka jalan-jalan."
    """
    pass


def split_di(text, places):
    """
    Exercise 2 / Soal 2: "dirumah" is wrong, "dimakan" is right.
    EN: Before a place, di and ke are words of their own. places is a set of such words in small letters. If a
        word in the text consists of di or ke and one of the places, put a space between them. Capital letters
        stay as they are, and everything else stays too.
    ID: Sebelum tempat, di dan ke adalah kata sendiri. places adalah set berisi kata-kata seperti itu dengan
        huruf kecil. Kalau sebuah kata di teks terdiri dari di atau ke dan salah satu tempat itu, beri spasi
        di antaranya. Huruf besar tetap seperti semula, dan yang lain juga tetap.
    Example / Contoh: split_di("Dirumah, nasi dimakan.", {"rumah", "pasar"})   -> "Di rumah, nasi dimakan."
    """
    pass


def read_money(text):
    """
    Exercise 3 / Soal 3: "25rb" is 25,000.
    EN: Turn a price into a whole number. It can begin with "Rp" (also "rp", "Rp.", with or without a space).
        In the number, a dot separates thousands, and a comma comes before decimals. Afterwards there can be a
        unit, with or without a space: rb, ribu, or k = 1,000; jt or juta = 1,000,000; miliar = 1,000,000,000
        (also in capital letters). Return None if the text isn't a price.
    ID: Ubah sebuah harga menjadi bilangan bulat. Bisa diawali "Rp" (juga "rp", "Rp.", dengan atau tanpa
        spasi). Di dalam angkanya, titik memisahkan ribuan, dan koma ada sebelum desimal. Setelahnya bisa ada
        satuan, dengan atau tanpa spasi: rb, ribu, atau k = 1.000; jt atau juta = 1.000.000; miliar =
        1.000.000.000 (juga dengan huruf besar). Kembalikan None kalau teksnya bukan harga.
    Example / Contoh: read_money("Rp 1.250.000")   -> 1250000,   read_money("1,5 juta")   -> 1500000
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def sentences(text, short):
    """
    Exercise 4 / Soal 4: Dr. Budi lives in Jl. Mawar No. 5.
    EN: Cut a text into sentences. The words are separated by spaces or new lines. A sentence ends after a
        word whose last sign is . or ! or ?, except if the word is in the set short (like "Dr."). Return the
        list of sentences, with one space between the words. If something is left at the end, it is a sentence
        too.
    ID: Potong sebuah teks menjadi kalimat. Kata-katanya dipisahkan oleh spasi atau baris baru. Sebuah kalimat
        berakhir setelah kata yang tanda terakhirnya . atau ! atau ?, kecuali kalau kata itu ada di set short
        (seperti "Dr."). Kembalikan list berisi kalimat, dengan satu spasi di antara kata-katanya. Kalau ada
        sisa di akhir, itu juga sebuah kalimat.
    Example / Contoh: sentences("Dr. Budi datang. Siapa   dia?", {"Dr."})   -> ["Dr. Budi datang.", "Siapa dia?"]
    """
    pass


def syllables(word):
    """
    Exercise 5 / Soal 5: ma-kan, bu-nga, pin-tu.
    EN: Cut a word in small letters into syllables. Rules: ng, ny, sy, and kh count as one consonant. Every
        vowel (a, e, i, o, u) makes one syllable. Look at the consonants between two vowels: if there is one,
        it belongs to the next syllable; if there are more, the first one stays, and the others belong to the
        next syllable. Consonants at the beginning and at the end of the word belong to the first and the last
        syllable. (Real dictionaries have more rules, for example for "pulau".)
    ID: Potong sebuah kata berhuruf kecil menjadi suku kata. Aturannya: ng, ny, sy, dan kh dihitung sebagai
        satu konsonan. Setiap vokal (a, e, i, o, u) membuat satu suku kata. Lihat konsonan di antara dua
        vokal: kalau ada satu, ia milik suku kata berikutnya; kalau lebih, yang pertama tetap, dan yang lain
        milik suku kata berikutnya. Konsonan di awal dan di akhir kata milik suku kata pertama dan terakhir.
        (Kamus yang sebenarnya punya lebih banyak aturan, misalnya untuk "pulau".)
    Example / Contoh: syllables("langkah")   -> ["lang", "kah"],   syllables("saat")   -> ["sa", "at"]
    """
    pass


def number_in_words(number):
    """
    Exercise 6 / Soal 6: For the receipt: "seratus dua puluh ribu rupiah".
    EN: Write a whole number from 0 to 999,999,999,999 in Indonesian words. Remember: sepuluh (10), sebelas
        (11), dua belas (12), dua puluh satu (21), seratus (100), seribu (1,000). But it is satu juta, satu
        miliar, and also dua puluh satu ribu (21,000).
    ID: Tulis bilangan bulat dari 0 sampai 999.999.999.999 dengan kata-kata. Ingat: sepuluh (10), sebelas
        (11), dua belas (12), dua puluh satu (21), seratus (100), seribu (1.000). Tapi satu juta, satu miliar,
        dan juga dua puluh satu ribu (21.000).
    Example / Contoh: number_in_words(1945)   -> "seribu sembilan ratus empat puluh lima"
    """
    pass


def words_to_number(text):
    """
    Exercise 7 / Soal 7: And back again.
    EN: text is a number in Indonesian words, as in Exercise 6, in small letters. Return the number.
    ID: text adalah bilangan dalam kata-kata, seperti di Soal 6, dengan huruf kecil. Kembalikan bilangannya.
    Example / Contoh: words_to_number("dua juta lima ratus ribu sebelas")   -> 2500011
    """
    pass


def me_form(root):
    """
    Exercise 8 / Soal 8: tulis -> menulis, but baca -> membaca.
    EN: Put the prefix me- in front of a root in small letters. Check the rules in this order:
            1. Only one vowel in the word: menge- (cat -> mengecat).
            2. p, t, s, or k followed by a vowel: this letter disappears, and the prefix is mem-, men-, meny-,
               or meng- (pukul -> memukul, tulis -> menulis, sapu -> menyapu, kirim -> mengirim).
            3. b, f, v, or p: mem-.   d, c, j, z, t, or s: men-.   A vowel, g, h, or k: meng-.   (baca ->
               membaca, transfer -> mentransfer, ambil -> mengambil)
            4. All others: me- (lihat -> melihat).
        (There are a few exceptions, like mengkaji and mempunyai, and some words also need an ending, like
        meyakini. Ignore this.)
    ID: Pasang awalan me- di depan kata dasar berhuruf kecil. Periksa aturannya dengan urutan ini:
            1. Hanya satu vokal di kata itu: menge- (cat -> mengecat).
            2. p, t, s, atau k yang diikuti vokal: huruf ini hilang, dan awalannya mem-, men-, meny-, atau
               meng- (pukul -> memukul, tulis -> menulis, sapu -> menyapu, kirim -> mengirim).
            3. b, f, v, atau p: mem-.   d, c, j, z, t, atau s: men-.   Vokal, g, h, atau k: meng-.   (baca ->
               membaca, transfer -> mentransfer, ambil -> mengambil)
            4. Yang lain: me- (lihat -> melihat).
        (Ada beberapa pengecualian, seperti mengkaji dan mempunyai, dan beberapa kata juga butuh akhiran,
        seperti meyakini. Abaikan.)
    Example / Contoh: me_form("tulis")   -> "menulis"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def find_root(word, dictionary):
    """
    Exercise 9 / Soal 9 (Challenge): membacakannyalah -> baca. (stemming)
    EN: dictionary is a set of roots. Find the root of a word in small letters like this:
            - From the end, you may take away one of lah, kah, pun; then one of ku, mu, nya; then one of kan,
              an, i. Each of these three steps can be left out, but the order stays.
            - After that, you may take away up to two prefixes, one after the other. For a prefix from the
              dictionary PREFIXES (top of this file), try all beginnings that are listed there: "menulis"
              without "men" gives "ulis" and "tulis".
            - All words that you can reach in this way are candidates, also the word itself. Return the
              longest candidate that is in the dictionary; if several are equally long, the first one in
              alphabetical order. If there is none, return the word itself.
    ID: dictionary adalah set berisi kata dasar. Temukan kata dasar dari sebuah kata berhuruf kecil seperti ini:
            - Dari akhir, kamu boleh membuang salah satu dari lah, kah, pun; lalu salah satu dari ku, mu, nya;
              lalu salah satu dari kan, an, i. Setiap langkah dari ketiganya boleh dilewati, tapi urutannya
              tetap.
            - Setelah itu, kamu boleh membuang paling banyak dua awalan, satu per satu. Untuk awalan dari
              dictionary PREFIXES (bagian atas file ini), coba semua awal kata yang tertulis di sana:
              "menulis" tanpa "men" memberi "ulis" dan "tulis".
            - Semua kata yang bisa kamu capai dengan cara ini adalah kandidat, juga kata itu sendiri.
              Kembalikan kandidat terpanjang yang ada di dictionary; kalau beberapa sama panjang, yang pertama
              menurut alfabet. Kalau tidak ada, kembalikan kata itu sendiri.
    Example / Contoh: find_root("memakannya", {"makan", "akan"})   -> "makan",   find_root("penulis",
        {"tulis"})
        -> "tulis"
    """
    pass


def which_language(text, samples):
    """
    Exercise 10 / Soal 10 (Challenge): Is this Indonesian, Javanese, or English?
    EN: samples is a dictionary: language -> a text in this language. Prepare every text like this: small
        letters, every group of signs that aren't a to z becomes one space, and there is exactly one space at
        the beginning and at the end. Then cut it into all pieces of three signs that follow each other ("
        ma", "mak", "aka", ...). For every language, calculate which part of the pieces of `text` (count
        repeated ones each time) also appears in its sample. Return a tuple: the language with the largest
        part (if equal, the first one in alphabetical order), and this part rounded to 2 places. If text has
        no letters, return (None, 0).
    ID: samples adalah dictionary: bahasa -> teks dalam bahasa itu. Siapkan setiap teks seperti ini: huruf
        kecil, setiap kelompok tanda yang bukan a sampai z menjadi satu spasi, dan ada tepat satu spasi di
        awal dan di akhir. Lalu potong menjadi semua potongan berisi tiga tanda yang berurutan (" ma", "mak",
        "aka", ...). Untuk setiap bahasa, hitung bagian mana dari potongan-potongan `text` (yang berulang
        dihitung setiap kali) yang juga muncul di contohnya. Kembalikan tuple: bahasa dengan bagian terbesar
        (kalau sama, yang pertama menurut alfabet), dan bagian itu dibulatkan 2 angka. Kalau text tidak punya
        huruf, kembalikan (None, 0).
    Example / Contoh: which_language("Makan!", {"id": "saya makan nasi", "en": "I make rice"})   -> ("id", 1.0)
    """
    pass


# ---------------------------------------------------------------------------
# --read "TEXT"
# ---------------------------------------------------------------------------

SAMPLES = {
    "Indonesia": "Saya sedang membaca buku di rumah. Apakah kamu sudah makan? Kami pergi ke pasar untuk membeli sayur dan ikan. Anak-anak bermain di halaman sekolah karena hari ini tidak hujan.",
    "Jawa": "Aku lagi maca buku ing omah. Apa kowe wis mangan? Aku arep lunga menyang pasar tuku jangan lan iwak. Bocah-bocah padha dolanan ing latar sekolah amarga dina iki ora udan.",
    "English": "I am reading a book at home. Have you eaten yet? We are going to the market to buy vegetables and fish. The children are playing in the school yard because it is not raining today."}
SMALL_DICTIONARY = set("baca tulis makan main ajar kirim ambil rumah sekolah pasar buku harga anak jalan lihat dengar pakai beli jual kerja bantu baik adil sapu pukul hitung cari tahu datang pergi suka".split())


def show_text(text):
    print("Language / bahasa:", which_language(text, SAMPLES))
    text = split_di(write_out_twos(text), {"rumah", "sekolah", "pasar", "kampus", "sana", "sini", "mana", "atas", "bawah", "dalam", "luar", "depan"})
    for sentence in sentences(text, {"Dr.", "Jl.", "No.", "Bpk.", "Ibu.", "dll."}):
        print("\n ", sentence)
        for word in re.findall(r"[a-z]+", sentence.lower()):
            root = find_root(word, SMALL_DICTIONARY)
            if root != word:
                print(f"    {word} <- {root}   ({'-'.join(syllables(word))})")
        for number in re.findall(r"(?<![\d.,])\d{1,12}\b(?![.,]\d)", sentence):
            print(f"    {number} = {number_in_words(int(number))}")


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


def _test_twos(t):
    for text, expected in (('Anak2 suka jalan2.', 'Anak-anak suka jalan-jalan.'), ('jalan2nya seru', 'jalan-jalannya seru'), ('H2O di tahun2026', 'H2O di tahun2026'), ('', ''), ('ke2 orang itu', 'ke2 orang itu'), ('buku2, teman2!', 'buku-buku, teman-teman!'), ('2 anak, 12 buku', '2 anak, 12 buku'), ('BUKU2', 'BUKU-buku'), ('a1b2 abc22', 'a1b2 abc22'), ('ibu2', 'ibu-ibu')):
        t.case(f"write_out_twos({text!r})", write_out_twos, (text,), expected)


def _test_di(t):
    for text, places, expected in (('Dirumah, nasi dimakan.', {'pasar', 'sana', 'rumah'}, 'Di rumah, nasi dimakan.'), ('dia kepasar dan disana', {'pasar', 'sana', 'rumah'}, 'dia ke pasar dan di sana'), ('di rumah', {'pasar', 'sana', 'rumah'}, 'di rumah'), ('dirumahnya', {'pasar', 'sana', 'rumah'}, 'dirumahnya'), ('KEPASAR dipasarkan', {'pasar', 'sana', 'rumah'}, 'KE PASAR dipasarkan'), ('abadirumah', {'pasar', 'sana', 'rumah'}, 'abadirumah'), ('dimana?', set(), 'dimana?'), ('', {'pasar', 'sana', 'rumah'}, '')):
        t.case(f"split_di({text!r}, {sorted(places)})", split_di, (text, places), expected)


def _test_money(t):
    for text, expected in (('Rp 1.250.000', 1250000), ('1,5 juta', 1500000), ('25rb', 25000), ('25 ribu', 25000), ('15K', 15000), ('Rp25.000', 25000), ('rp. 7jt', 7000000), ('2,25 Miliar', 2250000000), ('500', 500), (' 10 rb ', 10000), ('murah', None), ('', None), ('25 rbu', None), ('Rp', None), ('0,3 juta', 300000), ('1.234,5 ribu', 1234500), ('harga 25rb', None), ('4,35 juta', 4350000), ('1,005 ribu', 1005), ('0,0029 miliar', 2900000), ('25rb ya', None)):
        t.case(f"read_money({text!r})", read_money, (text,), expected)


def _test_sentences(t):
    for text, short, expected in (('Dr. Budi datang. Siapa   dia?', {'Dr.'}, ['Dr. Budi datang.', 'Siapa dia?']), ('Rumahnya di Jl. Mawar No. 5. Harganya 3.500 rupiah!\nMurah', {'Jl.', 'No.'}, ['Rumahnya di Jl. Mawar No. 5.', 'Harganya 3.500 rupiah!', 'Murah']), ('', set(), []), ('Halo', set(), ['Halo']), ('Benarkah?! Ya... Oke.', set(), ['Benarkah?!', 'Ya...', 'Oke.']), ('Ini Dr.', {'Dr.'}, ['Ini Dr.']), ('a. b. c.', {'b.'}, ['a.', 'b. c.'])):
        t.case(f"sentences({text!r}, {sorted(short)})", sentences, (text, short), expected)


def _test_syllables(t):
    for word, expected in (('langkah', ['lang', 'kah']), ('saat', ['sa', 'at']), ('makan', ['ma', 'kan']), ('bunga', ['bu', 'nga']), ('pintu', ['pin', 'tu']), ('menyanyi', ['me', 'nya', 'nyi']), ('ia', ['i', 'a']), ('sangat', ['sa', 'ngat']), ('bentrok', ['ben', 'trok']), ('instrumen', ['in', 'stru', 'men']), ('ultra', ['ul', 'tra']), ('masyarakat', ['ma', 'sya', 'ra', 'kat']), ('akhir', ['a', 'khir']), ('sekolah', ['se', 'ko', 'lah']), ('cat', ['cat']), ('tanggungjawab', ['tang', 'gung', 'ja', 'wab']), ('ikan', ['i', 'kan']), ('anggur', ['ang', 'gur']), ('keadilan', ['ke', 'a', 'di', 'lan'])):
        t.case(f"syllables({word!r})", syllables, (word,), expected)


def _test_in_words(t):
    for number, expected in ((1945, 'seribu sembilan ratus empat puluh lima'), (0, 'nol'), (1, 'satu'), (9, 'sembilan'), (10, 'sepuluh'), (11, 'sebelas'), (12, 'dua belas'), (19, 'sembilan belas'), (20, 'dua puluh'), (21, 'dua puluh satu'), (99, 'sembilan puluh sembilan'), (100, 'seratus'), (101, 'seratus satu'), (110, 'seratus sepuluh'), (111, 'seratus sebelas'), (199, 'seratus sembilan puluh sembilan'), (200, 'dua ratus'), (999, 'sembilan ratus sembilan puluh sembilan'), (1000, 'seribu'), (1001, 'seribu satu'), (1100, 'seribu seratus'), (2000, 'dua ribu'), (11000, 'sebelas ribu'), (21000, 'dua puluh satu ribu'), (100000, 'seratus ribu'), (101000, 'seratus satu ribu'), (111111, 'seratus sebelas ribu seratus sebelas'), (1000000, 'satu juta'), (1001000, 'satu juta seribu'), (2500011, 'dua juta lima ratus ribu sebelas'), (17081945, 'tujuh belas juta delapan puluh satu ribu sembilan ratus empat puluh lima'), (1000000000, 'satu miliar'), (999999999999, 'sembilan ratus sembilan puluh sembilan miliar sembilan ratus sembilan puluh sembilan juta sembilan ratus sembilan puluh sembilan ribu sembilan ratus sembilan puluh sembilan'), (5010340, 'lima juta sepuluh ribu tiga ratus empat puluh'), (68738338196, 'enam puluh delapan miliar tujuh ratus tiga puluh delapan juta tiga ratus tiga puluh delapan ribu seratus sembilan puluh enam'), (894546294, 'delapan ratus sembilan puluh empat juta lima ratus empat puluh enam ribu dua ratus sembilan puluh empat'), (7722764, 'tujuh juta tujuh ratus dua puluh dua ribu tujuh ratus enam puluh empat'), (76682986092, 'tujuh puluh enam miliar enam ratus delapan puluh dua juta sembilan ratus delapan puluh enam ribu sembilan puluh dua'), (653481856, 'enam ratus lima puluh tiga juta empat ratus delapan puluh satu ribu delapan ratus lima puluh enam')):
        t.case(f"number_in_words({number})", number_in_words, (number,), expected)


def _test_to_number(t):
    for number, text in ((2500011, 'dua juta lima ratus ribu sebelas'), (0, 'nol'), (7, 'tujuh'), (10, 'sepuluh'), (11, 'sebelas'), (15, 'lima belas'), (20, 'dua puluh'), (85, 'delapan puluh lima'), (100, 'seratus'), (111, 'seratus sebelas'), (340, 'tiga ratus empat puluh'), (1000, 'seribu'), (1001, 'seribu satu'), (1912, 'seribu sembilan ratus dua belas'), (10000, 'sepuluh ribu'), (21000, 'dua puluh satu ribu'), (100000, 'seratus ribu'), (211000, 'dua ratus sebelas ribu'), (1000000, 'satu juta'), (1001001, 'satu juta seribu satu'), (12000012, 'dua belas juta dua belas'), (1000000000, 'satu miliar'), (999999999999, 'sembilan ratus sembilan puluh sembilan miliar sembilan ratus sembilan puluh sembilan juta sembilan ratus sembilan puluh sembilan ribu sembilan ratus sembilan puluh sembilan'), (9141942, 'sembilan juta seratus empat puluh satu ribu sembilan ratus empat puluh dua'), (564385400, 'lima ratus enam puluh empat juta tiga ratus delapan puluh lima ribu empat ratus'), (980964524976, 'sembilan ratus delapan puluh miliar sembilan ratus enam puluh empat juta lima ratus dua puluh empat ribu sembilan ratus tujuh puluh enam'), (2590043738, 'dua miliar lima ratus sembilan puluh juta empat puluh tiga ribu tujuh ratus tiga puluh delapan'), (7942334, 'tujuh juta sembilan ratus empat puluh dua ribu tiga ratus tiga puluh empat')):
        t.case(f"words_to_number({text!r})", words_to_number, (text,), number)


def _test_me(t):
    for root, expected in (('tulis', 'menulis'), ('baca', 'membaca'), ('pukul', 'memukul'), ('sapu', 'menyapu'), ('kirim', 'mengirim'), ('ambil', 'mengambil'), ('lihat', 'melihat'), ('cat', 'mengecat'), ('transfer', 'mentransfer'), ('produksi', 'memproduksi'), ('khayal', 'mengkhayal'), ('syukur', 'mensyukur'), ('cari', 'mencari'), ('jual', 'menjual'), ('dengar', 'mendengar'), ('foto', 'memfoto'), ('vonis', 'memvonis'), ('ziarah', 'menziarah'), ('gali', 'menggali'), ('hitung', 'menghitung'), ('nyanyi', 'menyanyi'), ('masak', 'memasak'), ('rusak', 'merusak'), ('warna', 'mewarna'), ('yakin', 'meyakin'), ('undang', 'mengundang'), ('ikat', 'mengikat'), ('ejek', 'mengejek'), ('olah', 'mengolah'), ('bom', 'mengebom'), ('tes', 'mengetes'), ('kritik', 'mengkritik'), ('pakai', 'memakai'), ('sponsor', 'mensponsor')):
        t.case(f"me_form({root!r})", me_form, (root,), expected)


def _test_root(t):
    for word, dictionary, expected in (('memakannya', {'akan', 'makan'}, 'makan'), ('penulis', {'tulis'}, 'tulis'), ('membacakannyalah', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'baca'), ('menulis', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'tulis'), ('memperbaiki', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'baik'), ('keadilan', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'adil'), ('pelajaran', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'ajar'), ('belajar', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'ajar'), ('mengambil', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'ambil'), ('pengiriman', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'kirim'), ('menyapu', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'sapu'), ('beruang', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'beruang'), ('berruang', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'ruang'), ('dipukul', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'pukul'), ('makan', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'makan'), ('makanan', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'makan'), ('bukumukah', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'buku'), ('keberadaan', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'ada'), ('pemukul', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'pukul'), ('terbaik', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'baik'), ('xyz', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'xyz'), ('permainan', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'main'), ('sebaiknya', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'baik'), ('dimakanlah', {'baca', 'ada', 'adil', 'buku', 'makan', 'ruang', 'main', 'ajar', 'pukul', 'uang', 'beruang', 'kirim', 'akan', 'ambil', 'baik', 'sapu', 'tulis'}, 'makan'), ('beruang', {'uang', 'ruang'}, 'ruang'), ('beruang', {'uang'}, 'uang'), ('mengecat', {'cat'}, 'cat'), ('menari', {'tari', 'nari'}, 'nari'), ('i', {'i'}, 'i'), ('bukulah', {'bukul'}, 'bukulah'), ('diperbacakan', {'baca', 'perbaca'}, 'perbaca'), ('diperkenalkan', {'kenal'}, 'kenal'), ('nyaku', {'nya'}, 'nya'), ('apapun', {'apa'}, 'apa'), ('dimemperbaca', {'baca'}, 'dimemperbaca'), ('bukulahku', {'buku'}, 'bukulahku'), ('makankanlah', {'makan'}, 'makan')):
        t.case(f"find_root({word!r}, {sorted(dictionary)})", find_root, (word, dictionary), expected)


def _test_language(t):
    for text, samples, expected in (('Makan!', {'id': 'saya makan nasi', 'en': 'I make rice'}, ('id', 1.0)), ('aku mangan', {'id': 'saya makan nasi dan ikan', 'en': 'I make rice and fish', 'jv': 'aku mangan sega lan iwak'}, ('jv', 1.0)), ('123 ...', {'id': 'saya makan nasi dan ikan', 'en': 'I make rice and fish', 'jv': 'aku mangan sega lan iwak'}, (None, 0)), ('and and and dan', {'id': 'saya makan nasi dan ikan', 'en': 'I make rice and fish', 'jv': 'aku mangan sega lan iwak'}, ('en', 0.6)), ('zzz', {'id': 'saya makan nasi dan ikan', 'en': 'I make rice and fish', 'jv': 'aku mangan sega lan iwak'}, ('en', 0.0)), ('A', {'b': 'a', 'a': 'a b'}, ('a', 1.0)), ('Rice  &  FISH, nasi', {'id': 'saya makan nasi dan ikan', 'en': 'I make rice and fish', 'jv': 'aku mangan sega lan iwak'}, ('en', 0.57)), ('ikan-ikan lan dan', {'id': 'saya makan nasi dan ikan', 'en': 'I make rice and fish', 'jv': 'aku mangan sega lan iwak'}, ('id', 0.76)), ('a', {'x': 'b'}, ('x', 0.0))):
        t.case(f"which_language({text!r}, {samples})", which_language, (text, samples), expected)
    for text, language in (("Kami sudah membeli ikan untuk makan malam", "Indonesia"), ("Bapak lagi mangan iwak ing omah", "Jawa"), ("They are buying fish because we have not eaten", "English")):
        got = t.call(text, which_language, text, SAMPLES)
        t.ok(text, isinstance(got, tuple) and got[0] == language, f"expected {language}, got {got!r}")


if __name__ == "__main__":
    if "--read" in sys.argv:
        show_text(sys.argv[sys.argv.index("--read") + 1])
        raise SystemExit
    _check_all("Topic 84", [
        (write_out_twos, _test_twos, (), ()),
        (split_di, _test_di, (), ()),
        (read_money, _test_money, (), ()),
        (sentences, _test_sentences, (), ()),
        (syllables, _test_syllables, (), ()),
        (number_in_words, _test_in_words, (), ()),
        (words_to_number, _test_to_number, (), ()),
        (me_form, _test_me, (), ()),
        (find_root, _test_root, (), ()),
        (which_language, _test_language, (), ()),
    ])
