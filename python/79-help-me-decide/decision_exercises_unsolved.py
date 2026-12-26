"""
Topic 79 - Help Me Decide Exercises (UNSOLVED)
Topik 79 - Latihan Bantu Aku Memutuskan (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python decision_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python decision_exercises_solved.py --laptop
       Which laptop? Your Exercises 2 to 6 answer, and they don't all say the same.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python decision_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python decision_exercises_solved.py --laptop
       Laptop yang mana? Soal 2 sampai 6 buatanmu menjawab, dan jawabannya tidak semua sama.

The data in Exercises 1 to 4 and 9 / Data di Soal 1 sampai 4 dan 9:
    options = {"A": [8, 7000], "B": [16, 9000]}    option -> one number per criterion / pilihan -> satu angka
                                                   per kriteria
    kinds   = ["more", "less"]                     "more" is better (memory) or "less" is better (price)
    weights = [60, 40]                             how important each criterion is / seberapa penting setiap kriteria
    All numbers are larger than 0. / Semua angka lebih besar dari 0.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Round only the result. / Bulatkan hasilnya saja.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as decision_exercises_solved.py. / Simpan jawabanmu sebagai decision_exercises_solved.py.
"""

import math
import sys

# Saaty's random index: number of criteria -> value (for Exercise 6) / jumlah kriteria -> nilai (untuk Soal 6)
RANDOM_INDEX = {3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def not_beaten(options, kinds):
    """
    Exercise 1 / Soal 1: Throw out the hopeless ones. (Pareto)
    EN: Option X beats option Y if X is at least as good in every criterion and really better in at least one.
        Nobody needs Y then, no matter which weights they have. Return a sorted list of the options that
        aren't beaten by any other option.
    ID: Pilihan X mengalahkan pilihan Y kalau X minimal sama baiknya di setiap kriteria dan benar-benar lebih
        baik di minimal satu. Kalau begitu tidak ada yang butuh Y, tidak peduli bobotnya. Kembalikan list
        terurut berisi pilihan yang tidak dikalahkan oleh pilihan lain mana pun.
    Example / Contoh: not_beaten({"A": [8, 7000], "B": [16, 9000], "C": [8, 8000]}, ["more", "less"])   -> ["A", "B"]
    """
    pass


def saw(options, weights, kinds):
    """
    Exercise 2 / Soal 2: Add up the points. (SAW, simple additive weighting)
    EN: You can't add gigabytes and rupiah. So first turn every number into a part of the best one:
            "more": value / largest value of this criterion          "less": smallest value of this criterion / value
        Then multiply by the weight and add everything up. Divide each weight by the sum of all weights first.
        Return a dictionary: option -> score, rounded to 4 places, the best option first (equal scores: in
        alphabetical order).
    ID: Kamu tidak bisa menjumlahkan gigabyte dan rupiah. Jadi ubah dulu setiap angka menjadi bagian dari yang
        terbaik:
            "more": nilai / nilai terbesar di kriteria ini          "less": nilai terkecil di kriteria ini / nilai
        Lalu kalikan dengan bobotnya dan jumlahkan semuanya. Bagi dulu setiap bobot dengan jumlah semua bobot.
        Kembalikan dictionary: pilihan -> skor, dibulatkan 4 angka, pilihan terbaik dulu (skor sama: urutan
        alfabet).
    Example / Contoh: saw({"A": [8, 7000], "B": [16, 9000]}, [60, 40], ["more", "less"])   -> {"B": 0.9111, "A": 0.7}
    """
    pass


def wp(options, weights, kinds):
    """
    Exercise 3 / Soal 3: Multiply instead. (WP, weighted product)
    EN: Here you don't have to change the units. Divide each weight by the sum of all weights. The strength of
        an option is the product of value ** weight over all criteria; for "less", use value ** -weight. The
        score is the strength divided by the sum of all strengths. Return a dictionary like in Exercise 2.
    ID: Di sini kamu tidak perlu mengubah satuannya. Bagi setiap bobot dengan jumlah semua bobot. Kekuatan
        sebuah pilihan adalah hasil kali nilai ** bobot dari semua kriteria; untuk "less", pakai nilai **
        -bobot. Skornya adalah kekuatan itu dibagi jumlah semua kekuatan. Kembalikan dictionary seperti di
        Soal 2.
    Example / Contoh: wp({"A": [8, 7000], "B": [16, 9000]}, [60, 40], ["more", "less"])
        -> {"B": 0.5782, "A": 0.4218}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def topsis(options, weights, kinds):
    """
    Exercise 4 / Soal 4: Close to the dream, far from the nightmare. (TOPSIS)
    EN: 1. Divide each number by the root of the sum of all squares of its criterion, and multiply it by the
        weight (each weight divided by the sum of all weights).
        2. The dream option has the best of these numbers in every criterion, the nightmare the worst ("less":
           the smallest is the best).
        3. For each option, calculate the distance to the dream and to the nightmare: the root of the sum of
           the squared differences.
        4. The score is: distance to the nightmare / (distance to the nightmare + distance to the dream).
        Return a dictionary like in Exercise 2. (The options are never all equal.)
    ID: 1. Bagi setiap angka dengan akar dari jumlah semua kuadrat di kriterianya, dan kalikan dengan bobotnya
        (setiap bobot dibagi jumlah semua bobot).
        2. Pilihan impian punya yang terbaik dari angka-angka ini di setiap kriteria, mimpi buruk punya yang
           terburuk ("less": yang terkecil yang terbaik).
        3. Untuk setiap pilihan, hitung jaraknya ke impian dan ke mimpi buruk: akar dari jumlah kuadrat selisihnya.
        4. Skornya adalah: jarak ke mimpi buruk / (jarak ke mimpi buruk + jarak ke impian).
        Kembalikan dictionary seperti di Soal 2. (Pilihannya tidak pernah semuanya sama.)
    Example / Contoh: topsis({"A": [3, 40], "B": [4, 30]}, [60, 40], ["more", "more"])   -> {"B": 0.6, "A": 0.4}
    """
    pass


def ahp_weights(matrix):
    """
    Exercise 5 / Soal 5: Where do the weights come from? (AHP)
    EN: Nobody can say "price has 0.387". But everybody can compare two things: matrix[0][1] = 3 means that
        criterion 0 is 3 times as important as criterion 1, and matrix[1][0] is then 1/3. Divide each number
        by the sum of its column. The weight of a criterion is the average of its row. Return the list of the
        weights, rounded to 4 places.
    ID: Tidak ada yang bisa mengatakan "harga punya 0,387". Tapi semua orang bisa membandingkan dua hal:
        matrix[0][1] = 3 berarti kriteria 0 itu 3 kali lebih penting dari kriteria 1, dan matrix[1][0] berarti
        1/3. Bagi setiap angka dengan jumlah kolomnya. Bobot sebuah kriteria adalah rata-rata barisnya.
        Kembalikan list bobotnya, dibulatkan 4 angka.
    Example / Contoh: ahp_weights([[1, 3], [1 / 3, 1]])   -> [0.75, 0.25]
    """
    pass


def consistency(matrix):
    """
    Exercise 6 / Soal 6: You said A > B, B > C, and C > A! (consistency ratio)
    EN: People contradict themselves. Measure it:
            1. Calculate the weights like in Exercise 5, but don't round them.
            2. For each row: add up value * weight over the row, and divide the sum by the weight of this row.
               L is the average of these results.
            3. n is the number of criteria. The ratio is (L - n) / (n - 1) / RANDOM_INDEX[n].
        Return it rounded to 4 places. With 1 or 2 criteria nobody can contradict themselves: return 0. (0.1
        or less is fine. Above that, ask the person again.)
    ID: Orang bisa membantah dirinya sendiri. Ukur itu:
            1. Hitung bobotnya seperti di Soal 5, tapi jangan dibulatkan.
            2. Untuk setiap baris: jumlahkan nilai * bobot di sepanjang baris, dan bagi jumlahnya dengan bobot
               baris ini. L adalah rata-rata hasil-hasil ini.
            3. n adalah jumlah kriteria. Rasionya (L - n) / (n - 1) / RANDOM_INDEX[n].
        Kembalikan nilainya, dibulatkan 4 angka. Dengan 1 atau 2 kriteria tidak ada yang bisa membantah
        dirinya sendiri: kembalikan 0. (0,1 atau kurang itu baik. Di atas itu, tanya orangnya sekali lagi.)
    Example / Contoh: consistency([[1, 2, 4], [1 / 2, 1, 2], [1 / 4, 1 / 2, 1]])
        -> 0.0   (2 * 2 = 4: perfect / sempurna)
    """
    pass


def least_regret(profit):
    """
    Exercise 7 / Soal 7: "If only I had ..." (minimax regret)
    EN: You sell drinks at an event, and nobody knows the weather. profit is a dictionary: option -> list of
        profits, one for each kind of weather. Regret is what you lose because you didn't take the best option
        for this weather: the largest profit of all options in this weather minus your profit. For each
        option, look at its largest regret. Return the option for which this is smallest (if equal, the first
        one in alphabetical order).
    ID: Kamu menjual minuman di sebuah acara, dan tidak ada yang tahu cuacanya. profit adalah dictionary:
        pilihan -> list keuntungan, satu untuk setiap jenis cuaca. Penyesalan adalah yang hilang karena kamu
        tidak mengambil pilihan terbaik untuk cuaca ini: keuntungan terbesar dari semua pilihan di cuaca ini
        dikurangi keuntunganmu. Untuk setiap pilihan, lihat penyesalan terbesarnya. Kembalikan pilihan yang
        nilainya paling kecil (kalau sama, yang pertama menurut alfabet).
    Example / Contoh: least_regret({"ice tea": [90, 10], "coffee": [20, 60], "both": [60, 40]})   -> "both"
    """
    pass


def tree_value(tree):
    """
    Exercise 8 / Soal 8: Look into the future. (decision tree)
    EN: A tree is one of three things:
            a number: this is how much you get
            ("choose", {name: tree, ...}): you decide, so take the best one
            ("chance", [(probability, tree), ...]): luck decides, so take the average: the sum of probability * value
        Return the value of the tree. (A tree can contain trees that contain trees. No rounding.)
    ID: Sebuah pohon adalah salah satu dari tiga hal:
            sebuah angka: ini yang kamu dapatkan
            ("choose", {nama: pohon, ...}): kamu yang memutuskan, jadi ambil yang terbaik
            ("chance", [(peluang, pohon), ...]): kebetulan yang memutuskan, jadi ambil rata-ratanya: jumlah
            peluang * nilai
        Kembalikan nilai pohonnya. (Sebuah pohon bisa berisi pohon yang berisi pohon. Tanpa pembulatan.)
    Example / Contoh: tree_value(("choose", {"stay": 40, "go": ("chance", [(0.5, 100), (0.5, 0)])}))   -> 50.0
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def tipping_point(options, weights, kinds, which):
    """
    Exercise 9 / Soal 9 (Challenge): How sure is this decision? (sensitivity)
    EN: The weights are whole percent, and their sum is 100. Take the winner of SAW (Exercise 2). Now make the
        weight with the index `which` larger: 1 percent more, 2 percent more, and so on, up to 100. The other
        weights together always get the rest, and their relation to each other stays the same (30 and 10
        become 15 and 5). Return the first percentage of this weight for which another option wins, or None if
        the winner always stays. (If only a small change is enough, you shouldn't be too sure about the
        decision.)
    ID: Bobotnya adalah persen bulat, dan jumlahnya 100. Ambil pemenang SAW (Soal 2). Sekarang perbesar bobot
        dengan index `which`: 1 persen lebih banyak, 2 persen lebih banyak, dan seterusnya, sampai 100. Bobot
        lainnya bersama-sama selalu mendapat sisanya, dan perbandingan di antara mereka tetap sama (30 dan 10
        menjadi 15 dan 5). Kembalikan persentase pertama dari bobot ini yang membuat pilihan lain menang, atau
        None kalau pemenangnya selalu tetap. (Kalau perubahan kecil saja sudah cukup, kamu sebaiknya tidak
        terlalu yakin dengan keputusannya.)
    Example / Contoh: tipping_point({"A": [8, 7000], "B": [16, 9000]}, [60, 40], ["more", "less"], 1)   -> 70
    """
    pass


def best_package(projects, budget):
    """
    Exercise 10 / Soal 10 (Challenge): Not enough money for everything. (knapsack)
    EN: projects is a dictionary: name -> (cost, value). Costs and values are whole numbers larger than 0.
        Choose projects that cost at most `budget` together and have the largest possible value together.
        Return a tuple: this value, and the sorted list of the names. There can be 60 projects and a budget of
        2,000, so you can't try all groups. (There is always only one best solution.)
    ID: projects adalah dictionary: nama -> (biaya, nilai). Biaya dan nilai adalah bilangan bulat yang lebih
        besar dari 0. Pilih proyek-proyek yang biayanya bersama-sama paling banyak `budget` dan nilainya
        bersama-sama sebesar mungkin. Kembalikan tuple: nilai ini, dan list terurut berisi namanya. Bisa ada
        60 proyek dan budget 2.000, jadi kamu tidak bisa mencoba semua kelompok. (Selalu hanya ada satu solusi
        terbaik.)
    Example / Contoh: best_package({"roof": (5, 10), "door": (4, 7), "lamp": (4, 6)}, 8)   -> (13, ["door", "lamp"])
    """
    pass


# ---------------------------------------------------------------------------
# --laptop: three methods, one question / tiga metode, satu pertanyaan
# ---------------------------------------------------------------------------

def show_laptop():
    criteria, kinds = ["memory", "battery", "weight", "price"], ["more", "more", "less", "less"]
    options = {"Anoa": [8, 11, 1.2, 9.5], "Bekantan": [16, 6, 1.9, 8.5], "Cendrawasih": [32, 5, 2.4, 14.0], "Elang": [16, 9, 1.5, 12.5], "Komodo": [8, 5, 2.1, 6.0], "Merak": [8, 5, 2.2, 7.5]}
    print(f"{'':<13}" + "".join(f"{name:>9}" for name in criteria) + "   (GB, hours/jam, kg, million/juta)")
    for name, values in options.items():
        print(f"{name:<13}" + "".join(f"{value:>9}" for value in values))
    print("\nNot beaten / Tidak dikalahkan:", ", ".join(not_beaten(options, kinds)))
    matrix = [[1, 2, 3, 1 / 2], [1 / 2, 1, 2, 1 / 3], [1 / 3, 1 / 2, 1, 1 / 4], [2, 3, 4, 1]]
    weights = ahp_weights(matrix)
    print("Weights / Bobot:", dict(zip(criteria, weights)), "consistency / konsistensi:", consistency(matrix), "\n")
    results = [method(options, weights, kinds) for method in (saw, wp, topsis)]
    print(f"   {'SAW':<22}{'WP':<22}{'TOPSIS':<22}")
    for place, row in enumerate(zip(*(result.items() for result in results)), start=1):
        print(f"{place}. " + "".join(f"{name:<13}{score:<9}" for name, score in row))
    percent = [30, 20, 10, 40]
    for which, name in enumerate(criteria):
        change = tipping_point(options, percent, kinds, which)
        print(f"\nSAW with/dengan {percent}: more/lebih banyak {name}: " + (f"another winner from {change}% / pemenang lain mulai {change}%" if change else "the winner stays / pemenangnya tetap"), end="")
    print()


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


def _test_not_beaten(t):
    for options, kinds, expected in (({'A': [8, 7000], 'B': [16, 9000], 'C': [8, 8000]}, ['more', 'less'], ['A', 'B']), ({'b': [1, 2], 'a': [1, 2]}, ['more', 'more'], ['a', 'b']), ({'x': [5]}, ['less'], ['x']), ({'x': [5], 'y': [4], 'z': [4]}, ['less'], ['y', 'z']), ({'x': [5], 'y': [4], 'z': [4]}, ['more'], ['x']), ({'H': [3, 6, 1], 'G': [8, 3, 4], 'F': [3, 7, 2], 'E': [4, 9, 8], 'D': [9, 1, 4], 'C': [5, 4, 5], 'B': [7, 3, 4], 'A': [4, 2, 6]}, ['more', 'less', 'more'], ['A', 'C', 'D', 'E']), ({'K': [1, 5, 3], 'J': [5, 4, 5], 'I': [3, 3, 6], 'H': [4, 3, 4], 'G': [1, 3, 3], 'F': [6, 3, 2], 'E': [6, 4, 1], 'D': [1, 5, 5], 'C': [2, 5, 1], 'B': [6, 5, 5], 'A': [5, 4, 6]}, ['less', 'less', 'more'], ['D', 'G', 'I']), ({'p': [3, 3], 'q': [3, 4], 'r': [2, 5]}, ['more', 'more'], ['q', 'r'])):
        t.case(f"not_beaten({options}, {kinds})", not_beaten, (options, kinds), expected)


def _test_saw(t):
    for options, weights, kinds, expected in (({'A': [8, 7000], 'B': [16, 9000]}, [60, 40], ['more', 'less'], {'B': 0.9111, 'A': 0.7}), ({'A': [3, 40], 'B': [4, 30]}, [50, 50], ['more', 'more'], {'A': 0.875, 'B': 0.875}), ({'z': [5, 5], 'a': [5, 5], 'm': [4, 9]}, [1, 3], ['less', 'more'], {'m': 1.0, 'a': 0.6167, 'z': 0.6167}), ({'Budi': [841, 29, 212], 'Dewi': [49, 8, 23], 'Citra': [836, 20, 2], 'Gita': [61, 50, 133]}, [5, 3, 2], ['more', 'less', 'more'], {'Budi': 0.7828, 'Citra': 0.6189, 'Dewi': 0.3508, 'Gita': 0.2097}), ({'Fajar': [36, 643, 732, 802], 'Gita': [12, 107, 61, 39], 'Eko': [4, 190, 1, 8], 'Citra': [8, 65, 34, 5], 'Ani': [85, 1, 830, 485], 'Dewi': [49, 437, 254, 203]}, [10, 40, 30, 20], ['less', 'less', 'more', 'more'], {'Ani': 0.8257, 'Fajar': 0.4763, 'Dewi': 0.1515, 'Eko': 0.1045, 'Citra': 0.0697, 'Gita': 0.0688}), ({'Dewi': [588, 8], 'Eko': [254, 501], 'Fajar': [5, 65], 'Citra': [392, 8], 'Gita': [5, 60]}, [0.7, 0.3], ['more', 'less'], {'Dewi': 1.0, 'Citra': 0.7667, 'Eko': 0.3072, 'Gita': 0.046, 'Fajar': 0.0429}), ({'Eko': [68, 74, 758, 739, 4], 'Ani': [36, 231, 83, 14, 8], 'Budi': [9, 31, 80, 66, 41]}, [1, 1, 1, 1, 1], ['more', 'more', 'less', 'less', 'more'], {'Ani': 0.7377, 'Budi': 0.4957, 'Eko': 0.3085}), ({'only': [7, 3]}, [2, 1], ['more', 'less'], {'only': 1.0})):
        t.case(f"saw({options}, {weights}, {kinds})", saw, (options, weights, kinds), expected)


def _test_wp(t):
    for options, weights, kinds, expected in (({'A': [8, 7000], 'B': [16, 9000]}, [60, 40], ['more', 'less'], {'B': 0.5782, 'A': 0.4218}), ({'A': [3, 40], 'B': [4, 30]}, [60, 40], ['more', 'more'], {'B': 0.5144, 'A': 0.4856}), ({'z': [5, 5], 'a': [5, 5], 'm': [4, 9]}, [1, 3], ['less', 'more'], {'m': 0.451, 'a': 0.2745, 'z': 0.2745}), ({'Budi': [841, 29, 212], 'Dewi': [49, 8, 23], 'Citra': [836, 20, 2], 'Gita': [61, 50, 133]}, [5, 3, 2], ['more', 'less', 'more'], {'Budi': 0.5334, 'Citra': 0.2339, 'Dewi': 0.1215, 'Gita': 0.1111}), ({'Fajar': [36, 643, 732, 802], 'Gita': [12, 107, 61, 39], 'Eko': [4, 190, 1, 8], 'Citra': [8, 65, 34, 5], 'Ani': [85, 1, 830, 485], 'Dewi': [49, 437, 254, 203]}, [10, 40, 30, 20], ['less', 'less', 'more', 'more'], {'Ani': 0.8063, 'Fajar': 0.0704, 'Dewi': 0.0441, 'Gita': 0.0418, 'Citra': 0.0295, 'Eko': 0.0079}), ({'Dewi': [588, 8], 'Eko': [254, 501], 'Fajar': [5, 65], 'Citra': [392, 8], 'Gita': [5, 60]}, [0.7, 0.3], ['more', 'less'], {'Dewi': 0.5123, 'Citra': 0.3857, 'Eko': 0.0823, 'Gita': 0.0099, 'Fajar': 0.0097}), ({'Eko': [68, 74, 758, 739, 4], 'Ani': [36, 231, 83, 14, 8], 'Budi': [9, 31, 80, 66, 41]}, [1, 1, 1, 1, 1], ['more', 'more', 'less', 'less', 'more'], {'Ani': 0.572, 'Budi': 0.2971, 'Eko': 0.1309}), ({'only': [7, 3]}, [2, 1], ['more', 'less'], {'only': 1.0})):
        t.case(f"wp({options}, {weights}, {kinds})", wp, (options, weights, kinds), expected)


def _test_topsis(t):
    for options, weights, kinds, expected in (({'A': [8, 7000], 'B': [16, 9000]}, [60, 40], ['more', 'less'], {'B': 0.7927, 'A': 0.2073}), ({'A': [3, 40], 'B': [4, 30]}, [60, 40], ['more', 'more'], {'B': 0.6, 'A': 0.4}), ({'z': [5, 5], 'a': [5, 5], 'm': [4, 9]}, [1, 3], ['less', 'more'], {'m': 1.0, 'a': 0.0, 'z': 0.0}), ({'Budi': [841, 29, 212], 'Dewi': [49, 8, 23], 'Citra': [836, 20, 2], 'Gita': [61, 50, 133]}, [5, 3, 2], ['more', 'less', 'more'], {'Budi': 0.791, 'Citra': 0.6715, 'Dewi': 0.3592, 'Gita': 0.2104}), ({'Fajar': [36, 643, 732, 802], 'Gita': [12, 107, 61, 39], 'Eko': [4, 190, 1, 8], 'Citra': [8, 65, 34, 5], 'Ani': [85, 1, 830, 485], 'Dewi': [49, 437, 254, 203]}, [10, 40, 30, 20], ['less', 'less', 'more', 'more'], {'Ani': 0.7972, 'Citra': 0.5223, 'Gita': 0.5103, 'Eko': 0.4495, 'Fajar': 0.4474, 'Dewi': 0.3108}), ({'Dewi': [588, 8], 'Eko': [254, 501], 'Fajar': [5, 65], 'Citra': [392, 8], 'Gita': [5, 60]}, [0.7, 0.3], ['more', 'less'], {'Dewi': 1.0, 'Citra': 0.7172, 'Eko': 0.3527, 'Gita': 0.3233, 'Fajar': 0.3207}), ({'Eko': [68, 74, 758, 739, 4], 'Ani': [36, 231, 83, 14, 8], 'Budi': [9, 31, 80, 66, 41]}, [1, 1, 1, 1, 1], ['more', 'more', 'less', 'less', 'more'], {'Ani': 0.6416, 'Budi': 0.5795, 'Eko': 0.3136})):
        t.case(f"topsis({options}, {weights}, {kinds})", topsis, (options, weights, kinds), expected)


def _test_ahp(t):
    for matrix, expected in (([[1, 3], [0.3333333333333333, 1]], [0.75, 0.25]), ([[1, 2, 4], [0.5, 1, 2], [0.25, 0.5, 1]], [0.5714, 0.2857, 0.1429]), ([[1, 3, 5], [0.3333333333333333, 1, 2], [0.2, 0.5, 1]], [0.6479, 0.2299, 0.1222]), ([[1, 3, 0.25], [0.3333333333333333, 1, 2], [4.0, 0.5, 1]], [0.3104, 0.3, 0.3896]), ([[1]], [1.0]), ([[1, 2, 3, 0.5], [0.5, 1, 2, 0.3333333333333333], [0.3333333333333333, 0.5, 1, 0.25], [2.0, 3.0, 4.0, 1]], [0.2771, 0.1611, 0.096, 0.4658]), ([[1, 5, 0.3333333333333333, 7], [0.2, 1, 0.16666666666666666, 3], [3.0, 6.0, 1, 9], [0.14285714285714285, 0.3333333333333333, 0.1111111111111111, 1]], [0.2981, 0.0951, 0.562, 0.0447]), ([[1, 2, 3, 4, 5], [0.5, 1, 2, 3, 4], [0.3333333333333333, 0.5, 1, 2, 3], [0.25, 0.3333333333333333, 0.5, 1, 2], [0.2, 0.25, 0.3333333333333333, 0.5, 1]], [0.4162, 0.2618, 0.1611, 0.0986, 0.0624]), ([[1, 1, 1], [1.0, 1, 1], [1.0, 1.0, 1]], [0.3333, 0.3333, 0.3333])):
        t.case(f"ahp_weights({matrix})", ahp_weights, (matrix,), expected)


def _test_consistency(t):
    for matrix, expected in (([[1, 3], [0.3333333333333333, 1]], 0), ([[1, 2, 4], [0.5, 1, 2], [0.25, 0.5, 1]], 0.0), ([[1, 3, 5], [0.3333333333333333, 1, 2], [0.2, 0.5, 1]], 0.0032), ([[1, 3, 0.25], [0.3333333333333333, 1, 2], [4.0, 0.5, 1]], 1.0711), ([[1]], 0), ([[1, 2, 3, 0.5], [0.5, 1, 2, 0.3333333333333333], [0.3333333333333333, 0.5, 1, 0.25], [2.0, 3.0, 4.0, 1]], 0.0115), ([[1, 5, 0.3333333333333333, 7], [0.2, 1, 0.16666666666666666, 3], [3.0, 6.0, 1, 9], [0.14285714285714285, 0.3333333333333333, 0.1111111111111111, 1]], 0.0626), ([[1, 2, 3, 4, 5], [0.5, 1, 2, 3, 4], [0.3333333333333333, 0.5, 1, 2, 3], [0.25, 0.3333333333333333, 0.5, 1, 2], [0.2, 0.25, 0.3333333333333333, 0.5, 1]], 0.0153), ([[1, 1, 1], [1.0, 1, 1], [1.0, 1.0, 1]], 0.0)):
        t.case(f"consistency({matrix})", consistency, (matrix,), expected)


def _test_regret(t):
    for profit, expected in (({'ice tea': [90, 10], 'coffee': [20, 60], 'both': [60, 40]}, 'both'), ({'b': [5, 5], 'a': [5, 5]}, 'a'), ({'x': [100, 0, 0], 'y': [40, 45, 45], 'z': [0, 50, 60]}, 'x'), ({'safe': [10, 10, 10], 'wild': [-50, 80, 5], 'mix': [-5, 45, 8]}, 'mix'), ({'only': [-3]}, 'only'), ({'tea': [37, 34, 40, 22, 37], 'egg': [22, 14, 90, 58, 53], 'rice': [-7, 89, 7, 74, 67], 'soap': [29, 48, -9, 12, 54], 'oil': [44, 18, 38, -4, -4], 'jam': [71, 21, 58, 78, 67]}, 'tea'), ({'big': [50, -40], 'small': [20, 5], 'none': [0, 0]}, 'small')):
        t.case(f"least_regret({profit})", least_regret, (profit,), expected)


def _test_tree(t):
    for tree, expected in ((('choose', {'stay': 40, 'go': ('chance', [(0.5, 100), (0.5, 0)])}), 50.0), (7, 7), (('chance', [(0.25, 8), (0.75, -4)]), -1.0), (('choose', {'a': -5, 'b': -3}), -3), (('choose', {'test': ('chance', [(0.6, ('choose', {'build': ('chance', [(0.9, 500), (0.1, -200)]), 'stop': -20})), (0.4, ('choose', {'build': ('chance', [(0.2, 500), (0.8, -200)]), 'stop': -20}))]), 'build': ('chance', [(0.62, 480), (0.38, -180)]), 'no': 0}), 250.0), (('chance', [(1, ('chance', [(1, ('choose', {'x': 3}))]))]), 3), (('choose', {'only': ('choose', {'p': 2.5, 'q': ('chance', [(0.1, 30), (0.9, 0)])})}), 3.0)):
        t.case(f"tree_value({tree})", tree_value, (tree,), expected)


def _test_tipping(t):
    for options, weights, kinds, which, expected in (({'A': [8, 7000], 'B': [16, 9000]}, [60, 40], ['more', 'less'], 1, 70), ({'A': [8, 7000], 'B': [16, 9000]}, [60, 40], ['more', 'less'], 0, None), ({'A': [9, 1, 5], 'B': [5, 9, 6]}, [50, 30, 20], ['more', 'more', 'more'], 0, 58), ({'Budi': [30, 50, 6, 42], 'Dewi': [5, 580, 825, 2], 'Gita': [7, 3, 8, 837], 'Eko': [762, 798, 9, 17], 'Ani': [6, 310, 60, 75]}, [9, 40, 19, 32], ['more', 'more', 'less', 'less'], 3, 36), ({'Dewi': [6, 5], 'Budi': [72, 85], 'Citra': [3, 3]}, [22, 78], ['less', 'more'], 0, 51), ({'Eko': [4, 41], 'Citra': [708, 48], 'Budi': [49, 28]}, [25, 75], ['more', 'more'], 1, None), ({'Ani': [5, 10, 8, 133], 'Eko': [695, 53, 526, 69], 'Budi': [53, 74, 15, 513]}, [25, 32, 38, 5], ['more', 'more', 'less', 'more'], 0, 33), ({'Dewi': [54, 252, 837, 459], 'Citra': [58, 441, 2, 256], 'Eko': [7, 68, 685, 8]}, [19, 35, 9, 37], ['more', 'less', 'more', 'less'], 2, 74), ({'Eko': [255, 375, 569], 'Citra': [35, 8, 9], 'Budi': [4, 90, 58], 'Dewi': [48, 5, 341], 'Ani': [1, 1, 56]}, [35, 30, 35], ['less', 'more', 'more'], 2, None), ({'Anoa': [8, 11, 1.2, 9.5], 'Bekantan': [16, 6, 1.9, 8.5], 'Komodo': [8, 5, 2.1, 6.0]}, [30, 20, 10, 40], ['more', 'more', 'less', 'less'], 0, None), ({'Anoa': [8, 11, 1.2, 9.5], 'Bekantan': [16, 6, 1.9, 8.5], 'Komodo': [8, 5, 2.1, 6.0]}, [30, 20, 10, 40], ['more', 'more', 'less', 'less'], 1, 29), ({'Anoa': [8, 11, 1.2, 9.5], 'Bekantan': [16, 6, 1.9, 8.5], 'Komodo': [8, 5, 2.1, 6.0]}, [30, 20, 10, 40], ['more', 'more', 'less', 'less'], 2, 22), ({'Anoa': [8, 11, 1.2, 9.5], 'Bekantan': [16, 6, 1.9, 8.5], 'Komodo': [8, 5, 2.1, 6.0]}, [30, 20, 10, 40], ['more', 'more', 'less', 'less'], 3, 50), ({'Ani': [739, 430, 8], 'Eko': [74, 625, 6], 'Citra': [382, 78, 60], 'Gita': [64, 79, 21]}, [37, 15, 48], ['less', 'more', 'more'], 0, 38)):
        t.case(f"tipping_point({options}, {weights}, {kinds}, {which})", tipping_point, (options, weights, kinds, which), expected)


def _test_package(t):
    for projects, budget, expected in (({'roof': (5, 10), 'door': (4, 7), 'lamp': (4, 6)}, 8, (13, ['door', 'lamp'])), ({}, 10, (0, [])), ({'roof': (5, 10)}, 4, (0, [])), ({'roof': (5, 10)}, 5, (10, ['roof'])), ({'a': (1, 1), 'b': (1, 2), 'c': (2, 4)}, 3, (6, ['b', 'c'])), ({'P06': (10, 26), 'P01': (7, 18), 'P03': (11, 5), 'P02': (17, 9), 'P00': (1, 3), 'P07': (17, 16), 'P05': (6, 12), 'P04': (10, 9)}, 40, (72, ['P01', 'P05', 'P06', 'P07'])), ({'P03': (2, 55), 'P06': (12, 37), 'P09': (30, 27), 'P08': (18, 15), 'P00': (9, 2), 'P05': (25, 32), 'P11': (21, 39), 'P07': (18, 53), 'P13': (14, 42), 'P12': (10, 14), 'P10': (25, 53), 'P01': (26, 51), 'P02': (5, 57), 'P04': (14, 38)}, 90, (335, ['P02', 'P03', 'P04', 'P06', 'P07', 'P10', 'P13'])), ({'P25': (78, 188), 'P24': (25, 147), 'P43': (80, 175), 'P17': (118, 227), 'P45': (113, 15), 'P33': (11, 180), 'P00': (29, 31), 'P11': (110, 394), 'P32': (135, 210), 'P07': (87, 360), 'P44': (18, 19), 'P46': (88, 68), 'P28': (67, 385), 'P56': (97, 324), 'P01': (118, 322), 'P30': (51, 165), 'P12': (64, 179), 'P20': (54, 375), 'P34': (86, 66), 'P57': (123, 57), 'P35': (18, 359), 'P37': (42, 327), 'P55': (33, 69), 'P58': (129, 74), 'P54': (126, 159), 'P53': (91, 233), 'P05': (38, 244), 'P51': (144, 33), 'P19': (44, 7), 'P14': (123, 187), 'P04': (103, 297), 'P18': (118, 304), 'P39': (19, 56), 'P48': (34, 349), 'P49': (68, 231), 'P23': (143, 177), 'P27': (17, 25), 'P10': (135, 12), 'P06': (81, 231), 'P50': (139, 108), 'P42': (56, 337), 'P36': (64, 350), 'P08': (133, 258), 'P13': (148, 61), 'P21': (85, 326), 'P31': (14, 281), 'P59': (53, 364), 'P40': (103, 318), 'P03': (114, 95), 'P09': (11, 81), 'P26': (127, 161), 'P41': (47, 175), 'P29': (121, 365), 'P16': (23, 138), 'P52': (134, 223), 'P22': (144, 329), 'P38': (90, 266), 'P47': (147, 396), 'P15': (2, 344), 'P02': (52, 207)}, 2000, (8958, ['P01', 'P02', 'P04', 'P05', 'P06', 'P07', 'P09', 'P11', 'P12', 'P15', 'P16', 'P18', 'P20', 'P21', 'P24', 'P28', 'P29', 'P30', 'P31', 'P33', 'P35', 'P36', 'P37', 'P38', 'P40', 'P41', 'P42', 'P48', 'P49', 'P53', 'P56', 'P59']))):
        t.case(f"best_package({projects}, {budget})", best_package, (projects, budget), expected)


if __name__ == "__main__":
    if "--laptop" in sys.argv:
        show_laptop()
        raise SystemExit
    _check_all("Topic 79", [
        (not_beaten, _test_not_beaten, (), ()),
        (saw, _test_saw, (), ()),
        (wp, _test_wp, (), ()),
        (topsis, _test_topsis, (), ()),
        (ahp_weights, _test_ahp, (), ()),
        (consistency, _test_consistency, (), ()),
        (least_regret, _test_regret, (), ()),
        (tree_value, _test_tree, (), ()),
        (tipping_point, _test_tipping, (), ()),
        (best_package, _test_package, (), ()),
    ])
