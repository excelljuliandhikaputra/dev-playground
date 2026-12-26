"""
Topic 76 - Research for Your Thesis Exercises (UNSOLVED)
Topik 76 - Latihan Penelitian untuk Tugas Akhir (BELUM DIKERJAKAN)
===================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python research_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python research_exercises_solved.py --survey
       Your Exercises 2, 3, and 5 look at a survey with 150 answers. One question is broken. Can you see which one?
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python research_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python research_exercises_solved.py --survey
       Soal 2, 3, dan 5 buatanmu memeriksa survei dengan 150 jawaban. Satu pertanyaannya rusak. Bisakah kamu
       melihat yang mana?

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Decimal numbers may be off by a tiny bit. / Angka desimal boleh meleset sedikit sekali.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as research_exercises_solved.py. / Simpan jawabanmu sebagai research_exercises_solved.py.
"""

import math
import random
import statistics
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def how_many(people, margin):
    """
    Exercise 1 / Soal 1: How many students do I have to ask? (sample size)
    EN: You want to know how many percent of the students use an app. If you ask n randomly chosen people, the
        result is a bit wrong. margin is how much you accept, for example 0.05 for 5 percentage points up or
        down (in 95 of 100 surveys). For a very large group you need
            n0 = 1.96 ** 2 * 0.25 / margin ** 2
        people. If the whole group only has `people` members, you need fewer:
            n = n0 / (1 + (n0 - 1) / people)
        Return this number, rounded up. people is None if the group is very large: use n0 then, also rounded up.
    ID: Kamu ingin tahu berapa persen mahasiswa yang memakai sebuah aplikasi. Kalau kamu bertanya kepada n
        orang yang dipilih acak, hasilnya sedikit meleset. margin adalah seberapa banyak yang kamu terima,
        misalnya 0.05 untuk 5 poin persen ke atas atau ke bawah (di 95 dari 100 survei). Untuk kelompok yang
        sangat besar kamu butuh
            n0 = 1.96 ** 2 * 0.25 / margin ** 2
        orang. Kalau seluruh kelompoknya hanya punya `people` anggota, kamu butuh lebih sedikit:
            n = n0 / (1 + (n0 - 1) / people)
        Kembalikan angka ini, dibulatkan ke atas. people bernilai None kalau kelompoknya sangat besar: pakai
        n0 dalam kasus itu, juga dibulatkan ke atas.
    Example / Contoh: how_many(None, 0.05)   -> 385,   how_many(1000, 0.05)   -> 278
    """
    pass


def turn_around(rows, negative, highest):
    """
    Exercise 2 / Soal 2: "The app is confusing": 5 is bad here. (reversed questions)
    EN: In a survey, people answer from 1 (I don't agree) to `highest` (I fully agree). Most sentences are
        positive ("The app is easy"), some are negative ("The app is confusing"). rows has one list of answers
        per person, and negative is a list with the positions of the negative sentences. Return new rows in
        which these answers are turned around: 1 becomes the highest number, the highest number becomes 1, and
        so on. If somebody didn't answer (None), it stays None.
    ID: Dalam survei, orang menjawab dari 1 (tidak setuju) sampai `highest` (sangat setuju). Sebagian besar
        kalimatnya positif ("Aplikasinya mudah"), sebagian negatif ("Aplikasinya membingungkan"). rows berisi
        satu list jawaban per orang, dan negative adalah list berisi posisi kalimat yang negatif. Kembalikan
        rows baru dengan jawaban-jawaban ini dibalik: 1 menjadi angka tertinggi, angka tertinggi menjadi 1,
        dan seterusnya. Kalau seseorang tidak menjawab (None), tetap None.
    Example / Contoh: turn_around([[5, 1, 4], [3, 2, None]], [1], 5)   -> [[5, 5, 4], [3, 4, None]]
    """
    pass


def usable(forms):
    """
    Exercise 3 / Soal 3: Clicked through in 12 seconds (cleaning a survey).
    EN: forms is a list of tuples (person, seconds, answers), in the order in which they arrived. Only the
        first form of every person counts; ignore all later ones, even if the first one is bad. You can't use
        a form if
            - an answer is missing (None),
            - the person needed less than 2 seconds per question on average,
            - all answers are the same number.
        Return the list of the people whose form you can use, in the same order.
    ID: forms adalah list berisi tuple (person, seconds, answers), sesuai urutan masuknya. Hanya formulir
        pertama setiap orang yang dihitung; abaikan semua yang berikutnya, walaupun yang pertama buruk.
        Formulir tidak bisa dipakai kalau
            - ada jawaban yang kosong (None),
            - orangnya butuh kurang dari 2 detik per pertanyaan secara rata-rata,
            - semua jawabannya angka yang sama.
        Kembalikan list berisi orang yang formulirnya bisa dipakai, dengan urutan yang sama.
    Example / Contoh: usable([("Ani", 60, [4, 2, 5]), ("Budi", 5, [1, 2, 3]), ("Citra", 50, [3, 3, 3]),
        ("Ani", 70, [1, 2, 1])])
        -> ["Ani"]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def share_out(groups, total):
    """
    Exercise 4 / Soal 4: Not only my friends (stratified sample).
    EN: groups is a dictionary: name of a study program -> number of students. You want to ask `total`
        students, and every program should have its fair share: total * size / (all students). But you can't
        ask 7.4 people. So first round every share down. Then some places are left: give one place each to the
        programs with the largest part after the decimal point (if it is the same: the program that comes
        first in the dictionary). Return a dictionary with the names in the same order. The numbers add up to
        exactly `total`.
    ID: groups adalah dictionary: nama program studi -> jumlah mahasiswa. Kamu ingin bertanya kepada `total`
        mahasiswa, dan setiap prodi harus mendapat bagian yang adil: total * ukuran / (semua mahasiswa). Tapi
        kamu tidak bisa bertanya kepada 7,4 orang. Jadi pertama, bulatkan setiap bagian ke bawah. Lalu tersisa
        beberapa tempat: beri masing-masing satu tempat ke prodi dengan angka di belakang koma yang terbesar
        (kalau sama: prodi yang lebih dulu di dictionary). Kembalikan dictionary dengan nama dalam urutan yang
        sama. Jumlahnya tepat `total`.
    Example / Contoh: share_out({"IT": 50, "Math": 30, "Physics": 20}, 7)
        -> {"IT": 4, "Math": 2, "Physics": 1}   (3.5, 2.1, and 1.4)
    """
    pass


def cronbach_alpha(rows):
    """
    Exercise 5 / Soal 5: Do these questions measure the same thing? (reliability)
    EN: rows has one list of answers per person, all with the same k questions (k is at least 2, and there are
        at least 2 people). If all questions ask about the same thing, people who agree with one also agree
        with the others. Then the sums of the people are far apart. Calculate
            alpha = k / (k - 1) * (1 - (variance of question 1 + variance of question 2 + ...) / (variance of
            the sums of the people))
        Use statistics.variance. If all people have the same sum, return None.
    ID: rows berisi satu list jawaban per orang, semuanya dengan k pertanyaan yang sama (k minimal 2, dan
        minimal ada 2 orang). Kalau semua pertanyaannya menanyakan hal yang sama, orang yang setuju dengan
        satu juga setuju dengan yang lain. Maka jumlah nilai orang-orangnya berjauhan. Hitung
            alpha = k / (k - 1) * (1 - (varians pertanyaan 1 + varians pertanyaan 2 + ...) / (varians dari
            jumlah nilai orang-orang))
        Pakai statistics.variance. Kalau semua orang punya jumlah yang sama, kembalikan None.
    Example / Contoh: cronbach_alpha([[1, 2], [3, 3], [5, 4]])
        -> 0.888...   (variances 4 and 1, sums 3, 6, 9 with variance 9)
    """
    pass


def kappa(first, second):
    """
    Exercise 6 / Soal 6: We agree in 80 percent. Is that a lot? (Cohen's kappa)
    EN: Two people gave a label ("positive", "negative", ...) to the same texts. first and second are their
        labels. Sometimes they agree only by luck. So calculate
            agree = the share of the texts with the same label
            luck  = for every label: (share of this label in first) * (share of this label in second), all added up
            kappa = (agree - luck) / (1 - luck)
        1 means perfect, 0 means only luck. If luck is 1, both used one single label for everything: return 1.0.
    ID: Dua orang memberi label ("positive", "negative", ...) pada teks-teks yang sama. first dan second
        adalah label mereka. Kadang mereka setuju hanya karena kebetulan. Jadi hitung
            agree = bagian teks yang labelnya sama
            luck  = untuk setiap label: (bagian label ini di first) * (bagian label ini di second), semuanya
                  dijumlahkan
            kappa = (agree - luck) / (1 - luck)
        1 berarti sempurna, 0 berarti hanya kebetulan. Kalau luck bernilai 1, keduanya memakai satu label saja
        untuk semuanya: kembalikan 1.0.
    Example / Contoh: kappa(["yes", "yes", "no", "no"], ["yes", "no", "no", "no"])   -> 0.5   (agree 0.75, luck 0.5)
    """
    pass


def still_true(chances, limit):
    """
    Exercise 7 / Soal 7: Ask 20 questions, and one is "significant" by luck (Holm's method).
    EN: You did several tests, and each gave a p-value: how likely such a result is if there is no effect at
        all. For one test, you believe in the effect if p is at most `limit` (often 0.05). With many tests,
        one of them gets there just by luck. So be stricter: sort the m p-values from the smallest to the
        largest. Compare the smallest with limit / m, the next one with limit / (m - 1), then limit / (m - 2),
        and so on. As soon as one is larger than its limit, stop: this one and all that come after it don't
        count. Return a list with True (believe it) or False, in the original order.
    ID: Kamu melakukan beberapa uji, dan masing-masing memberi p-value: seberapa mungkin hasil seperti itu
        kalau sebenarnya tidak ada efek sama sekali. Untuk satu uji, kamu percaya pada efeknya kalau p paling
        besar `limit` (sering 0.05). Dengan banyak uji, salah satunya sampai di sana hanya karena kebetulan.
        Jadi lebih ketatlah: urutkan m p-value dari yang terkecil ke yang terbesar. Bandingkan yang terkecil
        dengan limit / m, yang berikutnya dengan limit / (m - 1), lalu limit / (m - 2), dan seterusnya. Begitu
        ada yang lebih besar dari batasnya, berhenti: yang ini dan semua setelahnya tidak dihitung. Kembalikan
        list berisi True (percaya) atau False, dalam urutan aslinya.
    Example / Contoh: still_true([0.03, 0.001, 0.04], 0.05)
        -> [False, True, False]   (0.001 <= 0.0167, but 0.03 > 0.025)
    """
    pass


def reference(paper):
    """
    Exercise 8 / Soal 8: Never write a bibliography by hand again (APA style).
    EN: paper is a dictionary with authors (a list of names), year, title, journal, volume, issue, pages, and
        doi. Return the text for the bibliography:
            Authors. (year). Title. Journal, volume(issue), pages. https://doi.org/doi
            - Every author: last name, comma, then the first letter of every other name with a dot: "Siti Nur
              Aini" becomes "Aini, S. N.". Many Indonesians have only one name: "Suharto" stays "Suharto".
            - Between the authors there is ", ", and before the last one ", & ".
            - The author part ends with exactly one dot: "Aini, S. N. (2021)", but "Suharto. (2021)".
            - If the title ends with "?" or "!", there is no dot after it.
            - If issue is None, leave out the brackets. If doi is None, the text ends with the dot after the pages.
    ID: paper adalah dictionary dengan authors (list berisi nama), year, title, journal, volume, issue, pages,
        dan doi. Kembalikan teks untuk daftar pustaka:
            Penulis. (tahun). Judul. Jurnal, volume(issue), halaman. https://doi.org/doi
            - Setiap penulis: nama belakang, koma, lalu huruf pertama setiap nama lainnya dengan titik: "Siti
              Nur Aini" menjadi "Aini, S. N.". Banyak orang Indonesia hanya punya satu nama: "Suharto" tetap
              "Suharto".
            - Di antara penulis ada ", ", dan sebelum yang terakhir ", & ".
            - Bagian penulis berakhir dengan tepat satu titik: "Aini, S. N. (2021)", tapi "Suharto. (2021)".
            - Kalau judulnya berakhir dengan "?" atau "!", tidak ada titik setelahnya.
            - Kalau issue bernilai None, hilangkan kurungnya. Kalau doi bernilai None, teksnya berakhir dengan
              titik setelah halaman.
    Example / Contoh: reference({"authors": ["Siti Nur Aini", "Suharto"], "year": 2021, "title": "Who reads
    manuals?", "journal": "Journal of Tests", "volume": 4, "issue": 2, "pages": "11-19", "doi":
    "10.1000/xyz"})
                      -> "Aini, S. N., & Suharto. (2021). Who reads manuals? Journal of Tests, 4(2), 11-19.
                      https://doi.org/10.1000/xyz"
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def fair_orders(things):
    """
    Exercise 9 / Soal 9 (Challenge): The last one always wins (balanced Latin square).
    EN: Every person tests all your designs, one after another. But people get tired, or they learn, and the
        design after a terrible one looks great. So the order has to be different for different people. things
        is a list of at least 2 names, all different. Return a list of orders (each is a list with all names),
        so that
            - at every position, each thing occurs equally often,
            - each thing comes directly after each other thing equally often.
        For an even number of things, return as many orders as there are things. For an odd number, return
        twice as many. Any solution that follows these rules is right. (Trying all possibilities takes far too
        long. The hint shows a pattern.)
    ID: Setiap orang mencoba semua desainmu, satu demi satu. Tapi orang menjadi lelah, atau belajar, dan
        desain setelah yang buruk sekali terlihat hebat. Jadi urutannya harus berbeda untuk orang yang
        berbeda. things adalah list berisi minimal 2 nama, semuanya berbeda. Kembalikan list berisi urutan
        (masing-masing list berisi semua nama), sehingga
            - di setiap posisi, setiap hal muncul sama seringnya,
            - setiap hal datang langsung setelah setiap hal lain sama seringnya.
        Untuk jumlah genap, kembalikan sebanyak jumlah halnya. Untuk jumlah ganjil, kembalikan dua kali
        lipatnya. Semua solusi yang memenuhi aturan ini benar. (Mencoba semua kemungkinan terlalu lama.
        Petunjuknya menunjukkan sebuah pola.)
    Example / Contoh: fair_orders(["A", "B", "C", "D"])
        -> for example [["A", "B", "D", "C"], ["B", "C", "A", "D"], ["C", "D", "B", "A"], ["D", "A", "C",
           "B"]]
    """
    pass


def snowball(cites, start, fits):
    """
    Exercise 10 / Soal 10 (Challenge): From 2 papers to all of them (snowballing).
    EN: You know a few good papers about your topic (start). To find the others, look at the papers that they
        cite, and at the papers that cite them. cites is a dictionary: paper -> list of the papers it cites.
        (A paper that is only cited may not be a key.) fits(paper) tells you if a paper is about your topic.
        This means reading, so never ask twice about the same paper, and don't ask about the start papers:
        they fit. Return a list of rounds. The first round is start, sorted. The next round has all new papers
        that fit and that are directly connected to a paper of the round before, in either direction, sorted.
        Stop when a round would be empty. Papers that don't fit are not followed. There can be 100,000 papers.
    ID: Kamu tahu beberapa paper yang bagus tentang topikmu (start). Untuk menemukan yang lain, lihat paper
        yang mereka kutip, dan paper yang mengutip mereka. cites adalah dictionary: paper -> list berisi paper
        yang dikutipnya. (Paper yang hanya dikutip mungkin tidak menjadi key.) fits(paper) memberi tahu apakah
        sebuah paper membahas topikmu. Ini berarti membaca, jadi jangan pernah bertanya dua kali tentang paper
        yang sama, dan jangan bertanya tentang paper start: mereka pasti cocok. Kembalikan list berisi
        putaran. Putaran pertama adalah start, terurut. Putaran berikutnya berisi semua paper baru yang cocok
        dan terhubung langsung dengan sebuah paper dari putaran sebelumnya, di kedua arah, terurut. Berhenti
        kalau sebuah putaran akan kosong. Paper yang tidak cocok tidak diikuti. Bisa ada 100.000 paper.
    Example / Contoh: snowball({"b": ["a", "x"], "c": ["b"], "d": ["x"]}, ["a"], fits) with fits(paper) =
        (paper != "x")
        -> [["a"], ["b"], ["c"]]
    """
    pass


# ---------------------------------------------------------------------------
# --survey: one question is broken / satu pertanyaan rusak
# ---------------------------------------------------------------------------

QUESTIONS = ["The app is easy to use", "I find everything quickly", "The app is confusing", "I would use it again", "It was raining this week", "I like the app"]


def show_survey():
    rng = random.Random(8)
    forms = []
    for number in range(150):
        opinion = rng.gauss(3.4, 0.9)
        answers = [min(5, max(1, round(rng.gauss(opinion, 0.7)))) for _ in QUESTIONS]
        answers[2], answers[4] = 6 - answers[2], rng.randint(1, 5)
        if number % 15 == 0:
            answers = [3] * len(QUESTIONS)
        forms.append((f"P{number}", rng.randrange(6, 90), answers))
    good = set(usable(forms))
    rows = [answers for person, seconds, answers in forms if person in good]
    print(f"{len(forms)} forms, {len(rows)} can be used / {len(forms)} formulir, {len(rows)} bisa dipakai")
    print(f"alpha before turning around \"{QUESTIONS[2]}\" / sebelum dibalik: {cronbach_alpha(rows):.2f}")
    rows = turn_around(rows, [2], 5)
    print(f"alpha after it / setelah dibalik:  {cronbach_alpha(rows):.2f}\n")
    print("alpha without this question / alpha tanpa pertanyaan ini:")
    for place, question in enumerate(QUESTIONS):
        print(f"   {cronbach_alpha([row[:place] + row[place + 1:] for row in rows]):.2f}   {question}")
    print("\nWhich question doesn't belong here? / Pertanyaan mana yang tidak cocok di sini?")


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


def _test_many(t):
    for people, margin, expected in ((None, 0.05, 385), (1000, 0.05, 278), (None, 0.1, 97), (50, 0.05, 45), (1, 0.05, 1), (300, 0.03, 235), (20000, 0.01, 6489), (None, 0.02, 2401), (100000, 0.05, 383)):
        t.case(f"how_many({people}, {margin})", how_many, (people, margin), expected)


def _test_turn(t):
    for rows, negative, highest, expected in (([[5, 1, 4], [3, 2, None]], [1], 5, [[5, 5, 4], [3, 4, None]]), ([], [0], 5, []), ([[1, 2, 3, 4]], [], 4, [[1, 2, 3, 4]]), ([[1, 2, 3, 7], [None, 4, 6, 1]], [0, 2, 3], 7, [[7, 2, 5, 1], [None, 4, 2, 7]]), ([[1, 1], [4, 4]], [0], 4, [[4, 1], [1, 4]])):
        t.case(f"turn_around({rows}, {negative}, {highest})", turn_around, (rows, negative, highest), expected)


def _test_usable(t):
    for forms, expected in (([("Ani", 60, [4, 2, 5]), ("Budi", 5, [1, 2, 3]), ("Citra", 50, [3, 3, 3]), ("Ani", 70, [1, 2, 1])], ["Ani"]), ([], []), ([("Budi", 5, [1, 2, 3]), ("Budi", 50, [1, 2, 3])], []), ([("Dewi", 6, [1, 2, 3]), ("Eka", 5.9, [1, 2, 3]), ("Fajar", 8, [1, None, 3])], ["Dewi"]), ([("Z", 90, [1, 1, 1, 2]), ("A", 90, [5, 5, 4, 5]), ("Z", 1, [1, 1, 1, 1])], ["Z", "A"]),
                            ([("G", 90, [None, None]), ("G", 90, [1, 2]), ("H", 90, [2, 2]), ("H", 90, [2, 1]), ("I", 4, [2, 1])], ["I"])):
        t.case(f"usable({forms})", usable, (forms,), expected)


def _test_share(t):
    for groups, total, expected in (({"IT": 50, "Math": 30, "Physics": 20}, 7, [4, 2, 1]), ({"A": 1, "B": 1, "C": 1}, 2, [1, 1, 0]), ({"A": 10, "B": 20}, 30, [10, 20]), ({"big": 997, "a": 1, "b": 1, "c": 1}, 10, [10, 0, 0, 0]), ({"x": 15, "y": 25, "z": 60}, 10, [2, 2, 6]), ({"x": 61, "y": 24, "z": 15}, 10, [6, 2, 2]), ({"only": 40}, 7, [7]), ({"p": 335, "q": 335, "r": 330}, 100, [34, 33, 33]), ({"p": 0, "q": 3}, 2, [0, 2]), ({"a": 7, "b": 7, "c": 7, "d": 79}, 50, [4, 4, 3, 39])):
        t.case(f"share_out({groups}, {total})", share_out, (groups, total), dict(zip(groups, expected)))


def _test_alpha(t):
    for rows, expected in (([[1, 2], [3, 3], [5, 4]], 0.888888889), ([[1, 5], [2, 4], [5, 1]], None), ([[4, 5, 4, 4], [2, 2, 3, 1], [5, 5, 5, 4], [3, 3, 2, 3], [1, 2, 1, 2]], 0.954784437), ([[1, 5], [5, 1], [3, 4], [2, 2]], -5.894736842), ([[2, 2, 2], [4, 4, 4]], 1.0), ([[5, 1, 3], [4, 2, 5], [1, 1, 2], [3, 5, 4], [2, 2, 1], [5, 4, 4]], 0.692857143)):
        t.case(f"cronbach_alpha({rows})", cronbach_alpha, (rows,), expected)


def _test_kappa(t):
    for first, second, expected in ((['yes', 'yes', 'no', 'no'], ['yes', 'no', 'no', 'no'], 0.5), (['a', 'a', 'a'], ['a', 'a', 'a'], 1.0), (['a', 'b'], ['b', 'a'], -1.0), (['a', 'a', 'b', 'b', 'c'], ['a', 'a', 'b', 'b', 'c'], 1.0), (['a', 'a', 'b', 'b', 'c', 'c', 'a', 'b'], ['a', 'b', 'b', 'b', 'c', 'a', 'a', 'b'], 0.609756098), (['a', 'a', 'a', 'a'], ['a', 'a', 'a', 'b'], 0.0), (['x', 'x', 'y', 'y', 'z'], ['x', 'y', 'y', 'w', 'w'], 0.210526316)):
        t.case(f"kappa({first}, {second})", kappa, (first, second), expected)


def _test_true(t):
    for chances, limit, text in (([0.03, 0.001, 0.04], 0.05, "010"), ([], 0.05, ""), ([0.04], 0.05, "1"), ([0.06], 0.05, "0"), ([0.05], 0.05, "1"), ([0.02, 0.02], 0.05, "11"), ([0.04, 0.01], 0.05, "11"), ([0.01, 0.02, 0.03, 0.04], 0.05, "1000"), ([0.04, 0.012, 0.024, 0.016], 0.05, "1111"), ([0.9, 0.002, 0.011, 0.3, 0.012], 0.05, "01101"), ([0.03, 0.03, 0.001], 0.05, "001"), ([0.004, 0.006, 0.2], 0.01, "000"), ([0.003, 0.004, 0.2], 0.01, "110")):
        t.case(f"still_true({chances}, {limit})", still_true, (chances, limit), [one == "1" for one in text])


def _test_reference(t):
    def paper(authors, year, title, journal, volume, issue, pages, doi):
        return {"authors": authors, "year": year, "title": title, "journal": journal, "volume": volume, "issue": issue, "pages": pages, "doi": doi}

    for one, expected in ((paper(["Siti Nur Aini", "Suharto"], 2021, "Who reads manuals?", "Journal of Tests", 4, 2, "11-19", "10.1000/xyz"), "Aini, S. N., & Suharto. (2021). Who reads manuals? Journal of Tests, 4(2), 11-19. https://doi.org/10.1000/xyz"),
                          (paper(["Budi Santoso"], 2019, "Small models", "Data Letters", 12, None, "1-8", None), "Santoso, B. (2019). Small models. Data Letters, 12, 1-8."),
                          (paper(["Suharto"], 2020, "Stop!", "Risk", 1, 1, "5", None), "Suharto. (2020). Stop! Risk, 1(1), 5."),
                          (paper(["Ani Lestari", "Sukarno", "Citra Dewi Ayu Putri"], 2024, "Forests, trees, and leaves", "Learning", 30, 11, "100-121", "10.1000/182"), "Lestari, A., Sukarno, & Putri, C. D. A. (2024). Forests, trees, and leaves. Learning, 30(11), 100-121. https://doi.org/10.1000/182"),
                          (paper(["Sukarno", "Suharto", "Ani Lestari", "Eka Putra"], 2001, "Why? A survey", "Questions", 7, None, "e12", "10.1000/7"), "Sukarno, Suharto, Lestari, A., & Putra, E. (2001). Why? A survey. Questions, 7, e12. https://doi.org/10.1000/7")):
        t.case(f"reference({one})", reference, (one,), expected)


def _test_orders(t):
    for n in (4, 2, 3, 6, 5, 8, 9, 7, 12):
        things = [chr(65 + number) for number in range(n)][::-1 if n == 6 else 1]
        label = f"fair_orders({things})"
        orders = t.call(label, fair_orders, things)
        good = isinstance(orders, list) and all(isinstance(order, (list, tuple)) and sorted(order) == sorted(things) for order in orders)
        t.ok(label, good, f"expected a list of orders, each with all names once, got {str(orders)[:200]}")
        if t.problem:
            return
        count = n * (1 + n % 2)
        t.ok(label, len(orders) == count, f"expected {count} orders, got {len(orders)}")
        if t.problem:
            return
        for place in range(n):
            names = [order[place] for order in orders]
            for thing in things:
                t.ok(label, names.count(thing) == count // n, f"{thing} is at position {place} in {names.count(thing)} orders, but it should be {count // n}")
        pairs = [pair for order in orders for pair in zip(order, order[1:])]
        for one in things:
            for other in things:
                if one != other:
                    t.ok(label, pairs.count((one, other)) == count // n, f"{other} comes directly after {one} in {pairs.count((one, other))} orders, but it should be {count // n}")


def _test_snowball(t):
    rng = random.Random(2)
    chain = {f"p{n:06}": [f"p{n - 1:06}"] for n in range(1, 300)}
    star = {f"q{n:06}": ["survey"] for n in range(100000)}
    web = {n: [rng.randrange(n) for _ in range(3)] for n in range(1, 400)}
    for text, cites, start, bad in (("", {"b": ["a", "x"], "c": ["b"], "d": ["x"]}, ["a"], {"x"}), ("", {"a": ["b"]}, ["c"], set()), ("", {}, ["z", "y"], set()), ("", {"a": ["b", "c"], "b": ["c"], "c": []}, ["b"], set()), ("", {"a": ["b"], "b": ["c"], "c": ["d"], "e": ["c"]}, ["e", "a"], {"d"}), ("", {"a": ["x", "x"], "b": ["x"], "c": ["a", "b"]}, ["a"], {"x"}),
                                    ("a chain of 300 papers", chain, ["p000150"], set()), ("100000 papers that cite one survey", star, ["q000007"], {f"q{n:06}" for n in range(0, 100000, 3)}), ("400 papers, start [0]", web, [0], set(range(5, 400, 4)))):
        asked = []

        def fits(paper):
            asked.append(paper)
            return paper not in bad

        label = text or f"snowball({cites}, {start}, fits), only {sorted(bad)} don't fit"
        got = t.call(label, snowball, cites, start, fits)
        near = {}
        for paper, others in cites.items():
            for other in others:
                near.setdefault(paper, set()).add(other)
                near.setdefault(other, set()).add(paper)
        far, line = {paper: 0 for paper in start}, list(start)
        for paper in line:
            for other in near.get(paper, ()):
                if other not in far and other not in bad:
                    far[other] = far[paper] + 1
                    line.append(other)
        right = [sorted(paper for paper in far if far[paper] == number) for number in range(max(far.values()) + 1)]
        t.ok(label, got == right, f"expected {str(right)[:200]}, got {str(got)[:200]}")
        t.ok(label, len(asked) == len(set(asked)), "you asked fits() about the same paper more than once")
        t.ok(label, not set(asked) & set(start), "you asked fits() about a start paper")


if __name__ == "__main__":
    if "--survey" in sys.argv:
        show_survey()
        raise SystemExit
    _check_all("Topic 76", [
        (how_many, _test_many, (), ()),
        (turn_around, _test_turn, (), ()),
        (usable, _test_usable, (), ()),
        (share_out, _test_share, (), ()),
        (cronbach_alpha, _test_alpha, (), ()),
        (kappa, _test_kappa, (), ()),
        (still_true, _test_true, (), ()),
        (reference, _test_reference, (), ()),
        (fair_orders, _test_orders, (), ()),
        (snowball, _test_snowball, (), ()),
    ])
