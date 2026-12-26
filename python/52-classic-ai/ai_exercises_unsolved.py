"""
Topic 52 - Classic AI Exercises (UNSOLVED)
Topik 52 - Latihan Kecerdasan Buatan Klasik (BELUM DIKERJAKAN)
==============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python ai_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:
       python ai_exercises_solved.py --play     play tic-tac-toe against YOUR function
       python ai_exercises_solved.py --robot    a robot learns the way through a building
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python ai_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:
       python ai_exercises_solved.py --play     main tic-tac-toe melawan fungsi BUATANMU
       python ai_exercises_solved.py --robot    robot belajar jalan melewati sebuah gedung

Words / Istilah:
    rng = a finished random generator, random.Random(1). Use it for everything random: rng.random(),
    rng.sample(...), rng.choice(...).
          Generator acak yang sudah jadi. Pakai untuk semua yang acak: rng.random(), rng.sample(...), rng.choice(...).

Rules / Aturan:
    - Only use the standard library and Topic 01-52 material. / Hanya pakai library standar dan materi Topik 01-52.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as ai_exercises_solved.py. / Simpan jawabanmu sebagai ai_exercises_solved.py.
"""

import heapq
import random
import sys

LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))


def winner(board):
    """
    FINISHED, use it in Exercise 7 / SUDAH JADI, pakai di Soal 7.
    A board is a text with 9 characters, row by row, "." is empty: "XO..X...O".
    Returns "X" or "O" (somebody has three in a row), "draw" (full), or None (the game goes on).
    """
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return board[a]
    return None if "." in board else "draw"


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def estimate(spot, goals):
    """
    Exercise 1 / Soal 1: A guess that is never too high.
    EN: You are at spot = (row, column) and can only step up, down, left, right. How many steps do you need at
        least to the NEAREST of the goals (a list of spots), if no wall is in the way? This is called the
        Manhattan distance.
    ID: Kamu berada di spot = (baris, kolom) dan hanya bisa melangkah ke atas, bawah, kiri, kanan. Minimal
        berapa langkah ke goal TERDEKAT (goals adalah list berisi posisi), kalau tidak ada tembok yang
        menghalangi? Ini disebut Manhattan distance.
    Example / Contoh: estimate((2, 1), [(0, 5), (4, 0)])   -> 3
    """
    pass


def degree(x, shape):
    """
    Exercise 2 / Soal 2: Not only true or false (fuzzy logic).
    EN: How true is "the room is warm" at x degrees? shape = (a, b, c, d) with a <= b <= c <= d:
            0 up to a, then it rises in a straight line to 1 at b, stays 1 until c, and falls in a straight
            line to 0 at d.
        a == b (it starts with 1) and c == d are allowed. From b to c, both included, the answer is always 1.
    ID: Seberapa benar kalimat "ruangannya hangat" pada x derajat? shape = (a, b, c, d) dengan a <= b <= c <=
        d: 0 sampai a, lalu naik lurus menjadi 1 di b, tetap 1 sampai c, dan turun lurus menjadi 0 di d. a ==
        b (langsung 1) dan c == d boleh. Dari b sampai c, termasuk keduanya, jawabannya selalu 1.
    Example / Contoh: degree(21, (18, 24, 27, 30))   -> 0.5
    """
    pass


def conclude(facts, rules):
    """
    Exercise 3 / Soal 3: An expert system (forward chaining).
    EN: facts is a set of texts. rules is a list of (conditions, conclusion): if ALL conditions are known, the
        conclusion is a new fact. A new fact can make another rule possible, also one that stands earlier in
        the list. Repeat until nothing new appears. Return a set with all facts.
    ID: facts adalah set berisi teks. rules adalah list berisi (conditions, conclusion): kalau SEMUA syaratnya
        diketahui, kesimpulannya menjadi fakta baru. Fakta baru bisa membuat aturan lain berlaku, juga yang
        letaknya lebih awal di list. Ulangi sampai tidak ada yang baru. Kembalikan set berisi semua fakta.
    Example / Contoh:
        conclude({"no light", "cable ok"}, [(["no power"], "check the socket"), (["no light", "cable ok"], "no
        power")])
        -> {"no light", "cable ok", "no power", "check the socket"}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def diagnose(answers, rules):
    """
    Exercise 4 / Soal 4: How sure is the expert? (certainty factors)
    EN: What is wrong with the laptop? answers: symptom -> how sure the user is, from -1 (surely not) to 1
        (surely). rules: a list of (symptom, problem, weight), the weight
        of the expert is also from -1 to 1. Every rule whose symptom was answered gives the evidence  answer *
        weight  for its problem. Combine the evidence
        for the same problem one after the other, in the order of the rules:
            both >= 0:   old + new * (1 - old)
            both < 0:    old + new * (1 + old)
            otherwise:   (old + new) / (1 - the smaller one of |old| and |new|)
        Return a dict problem -> certainty, the surest first. Problems without any evidence are left out.
    ID: Apa yang rusak di laptop ini? answers: gejala -> seberapa yakin pengguna, dari -1 (pasti tidak) sampai
        1 (pasti). rules: list berisi (gejala, masalah, bobot), bobot dari
        pakar juga antara -1 dan 1. Setiap aturan yang gejalanya dijawab memberi bukti  jawaban * bobot  untuk
        masalahnya. Gabungkan bukti untuk masalah yang
        sama satu per satu, sesuai urutan aturan, dengan rumus di atas. Kembalikan dict masalah -> kepastian,
        yang paling yakin lebih dulu. Masalah tanpa
        bukti tidak dimasukkan.
    Example / Contoh: diagnose({"hot": 1, "loud": 0.5}, [("hot", "fan", 0.6), ("loud", "fan", 0.8), ("slow",
        "disk", 0.7)])
        -> {"fan": 0.76}
    """
    pass


def fuzzy_decide(rules, values):
    """
    Exercise 5 / Soal 5: How fast should the fan turn? (Sugeno)
    EN: values: name -> number, for example {"temperature": 27, "humidity": 60}. rules is a list of (shapes,
        output), shapes: name -> shape from Exercise 2.
            1. How true is a rule? The SMALLEST degree of its shapes ("and").
            2. Return the average of all outputs, weighted with how true their rules are: sum of truth *
               output, divided by the sum of truth.
        If no rule is true at all, return None.
    ID: values: nama -> angka, misalnya {"temperature": 27, "humidity": 60}. rules adalah list berisi (shapes,
        output), shapes: nama -> shape dari Soal 2.
            1. Seberapa benar sebuah aturan? Derajat TERKECIL dari semua shape-nya ("dan").
            2. Kembalikan rata-rata semua output, dengan kebenaran aturannya sebagai bobot: jumlah dari
               kebenaran * output, dibagi jumlah kebenaran.
        Kalau tidak ada aturan yang benar sedikit pun, kembalikan None.
    Example / Contoh: fuzzy_decide([({"t": (18, 24, 27, 30)}, 40), ({"t": (24, 30, 50, 50)}, 100)], {"t":
        28.5})
        -> 76.0
    """
    pass


def a_star(start, goal, roads, guess):
    """
    Exercise 6 / Soal 6: Dijkstra with a compass (A*).
    EN: roads(place) returns a list of (neighbor, cost). guess(place) returns how far it still is to the goal
        at least (never too high). Always continue with the place with
        the smallest  cost so far + guess(place). Return a tuple (cost, path), the path is a list from start
                      to goal. If there is no way, return (None, []).
        The answer must be the cheapest way, and you may only look at as few places as necessary: call roads
        once per place, and stop at the goal.
    ID: roads(place) mengembalikan list berisi (tetangga, biaya). guess(place) mengembalikan jarak minimal ke
        goal (tidak pernah terlalu tinggi). Selalu lanjutkan dari tempat
        dengan  biaya sejauh ini + guess(place)  terkecil. Kembalikan tuple (biaya, jalur), jalurnya list dari
                start sampai goal. Kalau tidak ada jalan, kembalikan
        (None, []). Jawabannya harus jalan termurah, dan kamu hanya boleh melihat tempat seperlunya: panggil
        roads satu kali per tempat, dan berhenti di goal.
    """
    pass


def best_move(board, player):
    """
    Exercise 7 / Soal 7: A player that never loses (minimax).
    EN: player ("X" or "O") has to move. Think the whole game through to the end: X wants the highest value, O
        the lowest, and both play perfectly. Return a tuple (value, position):
            value      1 if X will win, -1 if O will win, 0 for a draw
            position   0 to 8, a move that reaches this value (if there are several: any of them), None if the
                       game is already over
        Use winner(board) from above and call best_move for the other player.
    ID: player ("X" atau "O") mendapat giliran. Pikirkan permainannya sampai selesai: X ingin nilai tertinggi,
        O terendah, dan keduanya bermain sempurna. Kembalikan tuple (nilai, posisi): nilai 1 kalau X akan
        menang, -1 kalau O akan menang, 0 kalau seri. posisi 0 sampai 8, langkah yang mencapai nilai itu
        (kalau ada beberapa: bebas), None kalau permainannya sudah selesai. Pakai winner(board) di atas dan
        panggil best_move untuk pemain lainnya.
    Example / Contoh: best_move("XX.OO....", "X")   -> (1, 2)
    """
    pass


def alpha_beta(tree, highest, look, low=float("-inf"), high=float("inf")):
    """
    Exercise 8 / Soal 8: Don't think about bad moves (alpha-beta pruning).
    EN: A tree is a list of smaller trees, or a leaf (a text). look(leaf) returns the value of a leaf, but it
        is slow, so look as rarely as possible. highest is True if the player who moves now wants the highest
        value, on the next level it is the other way around. Go through every list from left to right:
            low    the player who wants the highest value already has this for sure
            high   the player who wants the lowest value already has this for sure
        As soon as low >= high, the rest of this list doesn't matter: the other player will never let it
        happen. Return the value of the tree.
    ID: Tree adalah list berisi tree yang lebih kecil, atau sebuah daun (teks). look(leaf) mengembalikan nilai
        sebuah daun, tapi lambat, jadi lihat sejarang mungkin. highest bernilai True kalau pemain yang
        mendapat giliran ingin nilai tertinggi, di tingkat berikutnya sebaliknya. Telusuri setiap list dari
        kiri ke kanan. low: nilai yang sudah pasti didapat pemain yang ingin nilai tertinggi. high: nilai yang
        sudah pasti didapat pemain yang ingin nilai terendah. Begitu low >= high, sisa list ini tidak penting:
        pemain lawan tidak akan pernah membiarkannya terjadi. Kembalikan nilai tree-nya.
    Example / Contoh: with the values a = 3, b = 5, c = 2:  alpha_beta([["a", "b"], ["c", "d"]], True, look)
        -> 3   (without looking at d / tanpa melihat d)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def evolve(group, score, cross, change, rounds, rng):
    """
    Exercise 9 / Soal 9 (Challenge): Survival of the fittest (genetic algorithm).
    EN: group is a list of solutions, score(one) says how good one is (higher is better). In every round,
        build a new group of the same size:
            1. The two best stay as they are.
            2. Fill up with children. For each child choose two parents, each of them is the best of 3 random
               ones: rng.sample(group, 3). The child is change(cross(parent, other)).
        After all rounds, return the best solution of the group.
    ID: group adalah list berisi solusi, score(one) menyebut seberapa bagus sebuah solusi (lebih tinggi lebih
        baik). Di setiap ronde, buat group baru yang sama besar:
            1. Dua yang terbaik tetap ada tanpa diubah.
            2. Sisanya diisi anak. Untuk setiap anak pilih dua orang tua, masing-masing yang terbaik dari 3
               solusi acak: rng.sample(group, 3). Anaknya adalah change(cross(parent, other)).
        Setelah semua ronde, kembalikan solusi terbaik dari group.
    """
    pass


def learn(step, actions, start, rounds, rng):
    """
    Exercise 10 / Soal 10 (Challenge): Learning from rewards (Q-learning).
    EN: Nobody tells the robot the way, it only gets rewards. step(place, action) returns (new place, reward,
        finished). Return a dict: (place, action) -> how good this action is there. Everything that isn't in
        the dict yet counts as 0. Play `rounds` games, every game begins at `start` and ends when finished is
        True, or after 100 steps:
            1. Choose an action: with the chance 0.2 a random one (rng), otherwise the best one for this place
               (several equally good ones: a random one of them).
            2. target = reward + 0.9 * the best value of the new place   (only the reward, if finished)
            3. Move the old value halfway to the target: value += 0.5 * (target - value)
    ID: Tidak ada yang memberi tahu robot jalannya, ia hanya mendapat hadiah. step(place, action)
        mengembalikan (tempat baru, hadiah, finished). Kembalikan dict: (tempat, aksi) -> seberapa bagus aksi
        itu di sana. Semua yang belum ada di dict dihitung 0. Mainkan `rounds` permainan, setiap permainan
        dimulai di `start` dan berakhir saat finished bernilai True, atau setelah 100 langkah:
            1. Pilih aksi: dengan peluang 0.2 aksi acak (rng), selain itu yang terbaik untuk tempat ini (kalau
               ada beberapa yang sama bagus: acak di antara mereka).
            2. target = hadiah + 0.9 * nilai terbaik di tempat baru   (hanya hadiahnya, kalau finished)
            3. Geser nilai lama setengah jalan ke target: value += 0.5 * (target - value)
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

BUILDING = ["S..#....",
            ".#.#.##.",
            ".#...#..",
            ".####.#.",
            "......#G"]
ARROWS = {"up": (-1, 0, "^"), "down": (1, 0, "v"), "left": (0, -1, "<"), "right": (0, 1, ">")}


def walk(place, action):
    """The world of the robot: walls and borders stop it, every step costs 1, the goal gives 50."""
    row, column = place[0] + ARROWS[action][0], place[1] + ARROWS[action][1]
    if not (0 <= row < len(BUILDING) and 0 <= column < len(BUILDING[0])) or BUILDING[row][column] == "#":
        row, column = place
    return (row, column), 50 if BUILDING[row][column] == "G" else -1, BUILDING[row][column] == "G"


def robot():
    for rounds in (1, 10, 100, 1000):
        values = learn(walk, list(ARROWS), (0, 0), rounds, random.Random(3))
        picture, place = [list(row) for row in BUILDING], (0, 0)
        for steps in range(1, 41):
            action = max(ARROWS, key=lambda one: values.get((place, one), 0))
            picture[place[0]][place[1]] = ARROWS[action][2]
            place, _, finished = walk(place, action)
            if finished:
                break
        print(f"\nafter {rounds} games / setelah {rounds} permainan: {f'{steps} steps to the goal' if finished else 'still lost / masih tersesat'}")
        print("\n".join("".join(row) for row in picture))


def play():
    board, player = ".........", "X"
    print("You are X. Type 0 to 8. / Kamu X. Ketik 0 sampai 8.\n\n0 1 2\n3 4 5\n6 7 8")
    while winner(board) is None:
        if player == "X":
            text = input("\nYour move / Langkahmu: ").strip()
            if text not in list("012345678") or board[int(text)] != ".":
                print("Choose a free number from 0 to 8. / Pilih angka yang masih kosong, 0 sampai 8.")
                continue
            position = int(text)
        else:
            position = best_move(board, "O")[1]
        board = board[:position] + player + board[position + 1:]
        player = "O" if player == "X" else "X"
        if player == "X" or winner(board):
            print("\n" + "\n".join(" ".join(board[i:i + 3]) for i in (0, 3, 6)))
    print("\nResult / Hasil:", winner(board))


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

from functools import lru_cache


def _test_estimate(t):
    rng = random.Random(1)
    t.case("estimate((2, 1), [(0, 5), (4, 0)])", estimate, ((2, 1), [(0, 5), (4, 0)]), 3)
    for _ in range(6):
        spot, goals = (rng.randrange(9), rng.randrange(9)), [(rng.randrange(9), rng.randrange(9)) for _ in range(rng.randint(1, 4))]
        expected = min(sum(abs(a - b) for a, b in zip(spot, goal)) for goal in goals)
        t.case(f"estimate({spot}, {goals})", estimate, (spot, goals), expected)


def _true(x, shape):
    a, b, c, d = shape
    return 1 if b <= x <= c else 0 if x <= a or x >= d else (x - a) / (b - a) if x < b else (d - x) / (d - c)


def _test_degree(t):
    for x, shape in ((21, (18, 24, 27, 30)), (18, (18, 24, 27, 30)), (24, (18, 24, 27, 30)), (27, (18, 24, 27, 30)), (29.25, (18, 24, 27, 30)), (30, (18, 24, 27, 30)), (5, (18, 24, 27, 30)), (40, (18, 24, 27, 30)), (0, (0, 0, 10, 20)), (-1, (0, 0, 10, 20)),
                     (12, (0, 0, 10, 20)), (50, (30, 40, 50, 50)), (51, (30, 40, 50, 50)), (33, (30, 40, 50, 50)), (5, (0, 5, 5, 10)), (7, (0, 5, 5, 10))):
        t.case(f"degree({x}, {shape})", degree, (x, shape), _true(x, shape))


def _test_conclude(t):
    laptop = [(["no power"], "check the socket"), (["no light", "cable ok"], "no power"), (["check the socket", "socket ok"], "battery is dead"), (["beeps"], "memory is loose")]
    for facts, expected in (({"no light", "cable ok"}, {"no power", "check the socket"}), ({"no light", "cable ok", "socket ok"}, {"no power", "check the socket", "battery is dead"}), ({"no light"}, set()), ({"beeps", "socket ok"}, {"memory is loose"}), (set(), set())):
        t.case(f"conclude({sorted(facts)}, the laptop rules)", conclude, (facts, laptop), facts | expected)
    chain = [([f"fact {i}"], f"fact {i + 1}") for i in range(60)][::-1]
    t.case("conclude({'fact 0'}, 60 rules, each needs the one behind it)", conclude, ({"fact 0"}, chain), {f"fact {i}" for i in range(61)})
    t.case("conclude({'a'}, two rules that need each other's conclusion)", conclude, ({"a"}, [(["b"], "c"), (["c"], "b"), ([], "always")]), {"a", "always"})


def _test_diagnose(t):
    rules = [("hot", "fan", 0.6), ("loud", "fan", 0.8), ("slow", "disk", 0.7), ("hot", "dust", 0.9), ("loud", "disk", -0.4), ("slow", "dust", -0.5), ("clicks", "disk", 0.9), ("clicks", "fan", -0.2)]
    for answers, expected in (({"hot": 1, "loud": 0.5}, {"dust": 0.9, "fan": 0.76, "disk": -0.2}), ({"slow": 1, "loud": 1}, {"fan": 0.8, "disk": 0.5, "dust": -0.5}), ({"loud": -1, "clicks": -0.5}, {"disk": -1 / 12, "fan": -0.7777777777777778}),
                              ({"loud": 1, "slow": -0.5, "clicks": -0.2}, {"fan": 0.8 + 0.04 * 0.2, "dust": 0.25, "disk": 0.65 * 0.6 * 0.82 - 1}), ({"slow": 0}, {"disk": 0, "dust": 0}), ({}, {})):
        label = f"diagnose({answers}, 8 rules)"
        got = t.call(label, diagnose, answers, rules)
        t.ok(label, isinstance(got, dict) and set(got) == set(expected), f"expected the problems {sorted(expected)}, got {got!r}")
        if t.problem:
            return
        for problem, value in expected.items():
            t.ok(label, _is_number(got[problem]) and abs(got[problem] - value) < 1e-6, f"{problem}: expected {value:.4f}, got {got[problem]!r}")
        if t.problem is None:
            t.ok(label, list(got.values()) == sorted(got.values(), reverse=True), f"the surest problem must be first, got {got}")
    t.case('diagnose({"hot": 1, "loud": 0.5}, 3 rules)', diagnose, ({"hot": 1, "loud": 0.5}, rules[:3]), {"fan": 0.76})


def _test_decide(t):
    warm, hot, humid, dry = (18, 24, 27, 30), (24, 30, 50, 50), (50, 70, 100, 100), (0, 0, 40, 60)
    t.case("fuzzy_decide(warm -> 40, hot -> 100, at 28.5 degrees)", fuzzy_decide, ([({"t": warm}, 40), ({"t": hot}, 100)], {"t": 28.5}), 76.0)
    rules = [({"t": warm, "h": dry}, 20), ({"t": warm, "h": humid}, 50), ({"t": hot, "h": dry}, 70), ({"t": hot, "h": humid}, 100)]
    for temperature, humidity in ((28, 55), (25, 20), (29, 52), (40, 90), (21, 58), (10, 50), (28.5, 65)):
        truths = [min(_true({"t": temperature, "h": humidity}[name], shape) for name, shape in shapes.items()) for shapes, _ in rules]
        expected = sum(truth * output for truth, (_, output) in zip(truths, rules)) / sum(truths) if sum(truths) else None
        t.case(f"fuzzy_decide(4 rules, {temperature} degrees and {humidity}% humidity)", fuzzy_decide, (rules, {"t": temperature, "h": humidity}), expected)


def _test_star(t):
    towns = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 6)], "C": [("D", 3)], "D": [], "E": [("A", 1)]}
    left = {"A": 5, "B": 5, "C": 3, "D": 0, "E": 6}
    for start, goal, expected in (("A", "D", (6, ["A", "B", "C", "D"])), ("E", "D", (7, ["E", "A", "B", "C", "D"])), ("D", "D", (0, ["D"])), ("D", "A", (None, []))):
        t.case(f"a_star({start!r}, {goal!r}, the roads of 5 towns, guess)", a_star, (start, goal, towns.__getitem__, left.get if goal == "D" else lambda place: 0), expected)
    rng = random.Random(5)
    for number in range(1, 6):
        size = 30
        fields = [[1 if number == 1 else rng.choice([1, 1, 2, 5, None]) for _ in range(size)] for _ in range(size)]
        start, goal = (15, 3), (15, 24) if number == 1 else (rng.randrange(size), 28)
        fields[start[0]][start[1]] = fields[goal[0]][goal[1]] = 1
        looked = []

        def around(place, fields=fields):
            for row, column in ((place[0] - 1, place[1]), (place[0] + 1, place[1]), (place[0], place[1] - 1), (place[0], place[1] + 1)):
                if 0 <= row < size and 0 <= column < size and fields[row][column]:
                    yield (row, column), fields[row][column]

        def roads(place, around=around, looked=looked):
            looked.append(place)
            return list(around(place))

        def guess(place, goal=goal):
            return abs(place[0] - goal[0]) + abs(place[1] - goal[1])
        costs, waiting = {}, [(0, start)]
        while waiting:
            cost, place = heapq.heappop(waiting)
            if place not in costs:
                costs[place] = cost
                for neighbor, step in around(place):
                    heapq.heappush(waiting, (cost + step, neighbor))
        label = f"a_star({start}, {goal}, roads, guess) on map {number} with 900 fields" + (", all of them free" if number == 1 else "")
        got = t.call(label, a_star, start, goal, roads, guess)
        t.ok(label, isinstance(got, tuple) and len(got) == 2, f"expected a tuple (cost, path), got {got!r}")
        if t.problem:
            return
        if goal not in costs:
            t.ok(label, got == (None, []), f"there is no way, so expected (None, []), got {str(got)[:80]}")
            continue
        t.ok(label, got[0] == costs[goal], f"the cheapest way costs {costs[goal]}, got {got[0]}")
        path = got[1]
        t.ok(label, isinstance(path, list) and path[:1] == [start] and path[-1:] == [goal], f"the path must be a list from {start} to {goal}, got {str(path)[:80]}")
        if t.problem is None:
            t.ok(label, all(b in dict(around(a)) for a, b in zip(path, path[1:])) and sum(fields[r][c] for r, c in path[1:]) == got[0], "the path isn't possible, or it doesn't cost what you say")
            t.ok(label, len(looked) == len(set(looked)), "you called roads more than once for the same place")
            closer = sum(cost + guess(place) <= costs[goal] for place, cost in costs.items())
            t.ok(label, len(looked) <= closer, f"you looked at {len(looked)} places, but {closer} are enough. Do you sort by cost + guess, and stop at the goal?")


@lru_cache(None)
def _value(board, player):
    result = winner(board)
    if result:
        return {"X": 1, "O": -1, "draw": 0}[result]
    values = [_value(board[:i] + player + board[i + 1:], "XO"[player == "X"]) for i in range(9) if board[i] == "."]
    return max(values) if player == "X" else min(values)


def _test_move(t):
    rng = random.Random(7)
    boards = [("XX.OO....", "X"), ("XX.OO....", "O"), ("XOX.O..X.", "O"), ("XXXOO....", "O"), ("XOXXOOOXX", "X"), ("X...O....", "X"), ("....X..O.", "X"), ("OX.......", "X"), ("XO.......", "X")]
    while len(boards) < 40:
        board, player = ".........", "X"
        for _ in range(rng.randint(3, 7)):
            if winner(board) is None:
                i = rng.choice([i for i in range(9) if board[i] == "."])
                board, player = board[:i] + player + board[i + 1:], "XO"[player == "X"]
        boards.append((board, player))
    for board, player in boards:
        label = f"best_move({board!r}, {player!r})"
        got = t.call(label, best_move, board, player)
        t.ok(label, isinstance(got, tuple) and len(got) == 2, f"expected a tuple (value, position), got {got!r}")
        if t.problem:
            return
        value = _value(board, player)
        t.ok(label, got[0] == value and _is_number(got[0]), f"the value must be {value}, got {got[0]!r}")
        if winner(board):
            t.ok(label, got[1] is None, f"the game is over, so the position must be None, got {got[1]!r}")
        else:
            good = [i for i in range(9) if board[i] == "." and _value(board[:i] + player + board[i + 1:], "XO"[player == "X"]) == value]
            t.ok(label, got[1] in good, f"good positions are {good}, got {got[1]!r}")
        if t.problem:
            return


def _cut(tree, highest, look, low, high):
    if isinstance(tree, str):
        return look(tree)
    best = -math.inf if highest else math.inf
    for branch in tree:
        value = _cut(branch, not highest, look, low, high)
        best = max(best, value) if highest else min(best, value)
        low, high = (max(low, best), high) if highest else (low, min(high, best))
        if low >= high:
            break
    return best


def _test_alpha(t):
    rng = random.Random(9)

    def grow(depth, width):
        return f"leaf {next(numbers)}" if depth == 0 else [grow(depth - 1, width) for _ in range(rng.randint(1, width))]
    trees = [([["a", "b"], ["c", "d"]], True), ("a", True), ([["a", "b"], ["c", "d"]], False), ([["a", ["b", "c"]], "d"], True)]
    for number in range(12):
        numbers = iter(range(10 ** 6))
        trees.append((grow(3 + number % 3, 4), number % 2 == 0))
    for number, (tree, highest) in enumerate(trees):
        values = {"a": 3, "b": 5, "c": 2, "d": 9} if number < 4 else {f"leaf {i}": value for i, value in enumerate(rng.sample(range(-5000, 5000), 1500))}
        mine, yours = [], []
        expected = _cut(tree, highest, lambda leaf: mine.append(leaf) or values[leaf], -math.inf, math.inf)
        text = str(tree) if number < 4 else f"a tree with {str(tree).count('leaf')} leaves"
        label = f"alpha_beta({text}, {highest}, look)" + ("   with a = 3, b = 5, c = 2, d = 9" if number < 4 else "")
        got = t.call(label, alpha_beta, tree, highest, lambda leaf: yours.append(leaf) or values[leaf])
        t.ok(label, got == expected and _is_number(got), f"expected {expected}, got {got!r}")
        t.ok(label, len(yours) <= len(mine), f"the value is right, but you looked at {len(yours)} leaves, {len(mine)} are enough. Stop as soon as low >= high")
        if t.problem:
            return


class _Counting(random.Random):
    """Remembers how many solutions were compared."""

    def sample(self, population, k, **more):
        _sizes.add(k)
        return super().sample(population, k, **more)


_sizes = set()


def _test_evolve(t):
    rng = random.Random(11)
    calls = {"cross": 0, "change": 0}

    def cross(one, two):
        calls["cross"] += 1
        return tuple(rng.choice(pair) for pair in zip(one, two))

    def change(one):
        calls["change"] += 1
        return tuple(bit ^ (rng.random() < 0.02) for bit in one)
    results = []
    for number in range(8):
        calls["cross"] = calls["change"] = 0
        group = [tuple(int(rng.random() < 0.3) for _ in range(40)) for _ in range(30)]
        label = "evolve(30 solutions with 40 bits, sum, cross, change, 25, rng)"
        got = t.call(label, evolve, group, sum, cross, change, 25, _Counting(number))
        t.ok(label, isinstance(got, tuple) and len(got) == 40, f"expected one solution (a tuple with 40 bits), got {str(got)[:60]}")
        t.ok(label, calls["change"] == calls["cross"] == 25 * 28, f"25 rounds with 28 children each make 700 calls of cross and of change, got {calls['cross']} and {calls['change']}")
        if t.problem:
            return
        results.append(sum(got))
    t.ok(label, _sizes <= {3}, f"each parent is the best of 3 random solutions, but you took {sorted(_sizes)}")
    t.ok(label, sum(results) / 8 > 37, f"on average, the best one should have more than 37 of 40 ones, got {sum(results) / 8:.1f}. Do the best parents win?")
    group = [(5, 4), (8, 0), (2, 0), (1, 9), (0, 0)]
    for rounds in (0, 1, 6):
        t.case(f"evolve({group}, sum, cross, a change that destroys everything, {rounds}, rng)", evolve, (group, sum, lambda one, two: one, lambda one: (0, 0), rounds, random.Random(1)), (1, 9))


def _test_learn(t):
    def corridor(place, action):
        new = max(0, place + (1 if action == "right" else -1))
        return new, 10 if new == 4 else 0, new == 4
    label = 'learn(a corridor with 5 places and 10 points at the end, ["left", "right"], 0, 400, rng)'
    got = t.call(label, learn, corridor, ["left", "right"], 0, 400, random.Random(1))
    t.ok(label, isinstance(got, dict) and all((place, action) in got for place in range(4) for action in ("left", "right")), f"expected a dict with keys like (0, 'right') for the places 0 to 3, got {str(got)[:90]}")
    if t.problem:
        return
    for (place, action), value in {(3, "right"): 10, (2, "right"): 9, (1, "right"): 8.1, (0, "right"): 7.29, (0, "left"): 6.561, (3, "left"): 8.1}.items():
        t.ok(label, abs(got[place, action] - value) < 0.1, f"the value of {(place, action)} should come close to {value}, got {got[place, action]:.3f}")
    t.ok(label, not any(value for (place, _), value in got.items() if place == 4), "nobody moves on from the goal, so place 4 must not get a value")
    for rounds, value in ((1, 2.5), (2, 3.75), (40, 5.0)):
        t.case(f"learn(a game with one step that gives 5 points and is finished, ['go'], 0, {rounds}, rng)", learn, (lambda place, action: (0, 5, True), ["go"], 0, rounds, random.Random(1)), {(0, "go"): value}, 1e-4)
    games = []

    def trap(place, action):
        if place == 0:
            games.append(0)
        games[-1] += 1
        return 1, -1, False
    label = "learn(a world without an end, ['go', 'wait'], 0, 3, rng)"
    t.call(label, learn, trap, ["go", "wait"], 0, 3, random.Random(2))
    t.ok(label, games == [100, 100, 100], f"3 games must stop after 100 steps each, got the steps {games[:6]}")
    first = []
    for seed in range(300):
        seen = []
        learn(lambda place, action, seen=seen: seen.append(action) or (0, 1 if action == "a" else 0, len(seen) % 20 == 0), ["a", "b", "c", "d"], 0, 1, random.Random(seed))
        first += seen[-10:]
        if len(seen) != 20:
            break
    share = first.count("a") / len(first)
    label = "learn: how often is the best of 4 actions chosen after a while?"
    t.ok(label, 0.8 < share < 0.9, f"about 85% (80% on purpose and 5% by chance), got {share:.0%}")
    label = "learn(walk, the building of the robot, 1500 games)"
    values, place, steps = t.call(label, learn, walk, list(ARROWS), (0, 0), 1500, random.Random(4)), (0, 0), 0
    while place != (4, 7) and steps < 60:
        place, steps = walk(place, max(ARROWS, key=lambda action: values.get((place, action), 0)))[0], steps + 1
    t.ok(label, steps == 15, f"the best way needs 15 steps, your robot needs {steps if steps < 60 else 'more than 60'}")


if __name__ == "__main__":
    if "--play" in sys.argv:
        play()
        raise SystemExit
    if "--robot" in sys.argv:
        robot()
        raise SystemExit
    _check_all("Topic 52", [
        (estimate, _test_estimate, (), ()),
        (degree, _test_degree, (), ()),
        (conclude, _test_conclude, (), ()),
        (diagnose, _test_diagnose, (), ()),
        (fuzzy_decide, _test_decide, ("degree",), ()),
        (a_star, _test_star, ("guess",), ()),
        (best_move, _test_move, ("best_move",), ()),
        (alpha_beta, _test_alpha, (), ()),
        (evolve, _test_evolve, (), ()),
        (learn, _test_learn, (), ()),
    ])
