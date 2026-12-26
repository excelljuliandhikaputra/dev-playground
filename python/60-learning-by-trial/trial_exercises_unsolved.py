"""
Topic 60 - Learning by Trial Exercises (UNSOLVED)
Topik 60 - Latihan Belajar dari Percobaan (BELUM DIKERJAKAN)
============================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python trial_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python trial_exercises_solved.py --watch     watch the robot get better (Exercises 1, 3, 4, 5, 6)
                    python trial_exercises_solved.py --nim       play against a program that taught itself
                                                                 (Exercise 9)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python trial_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python trial_exercises_solved.py --watch     lihat robotnya makin pintar (Soal 1, 3, 4, 5, 6)
                     python trial_exercises_solved.py --nim       main melawan program yang belajar sendiri (Soal 9)

The world of the robot / Dunia robotnya:
    WORLD = ["S.#G",
             "...."]
    EN: A list of texts of the same length. S = start, . = free, # = wall, G = goal, X = trap. A place is a
        tuple (row, column), S is at (0, 0). The actions are the letters in ACTIONS: U = up, D = down, L =
        left, R = right.
    ID: List berisi teks yang sama panjang. S = start, . = kosong, # = dinding, G = tujuan, X = jebakan.
        Tempat adalah tuple (baris, kolom), S ada di (0, 0). Aksinya adalah huruf di ACTIONS: U = atas, D =
        bawah, L = kiri, R = kanan.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - rng is a random.Random: rng.random() gives a number from 0 to 1, rng.choice(row) one item of the row.
      Use only rng for chance, never random directly. rng adalah random.Random: rng.random() memberi angka
      dari 0 sampai 1, rng.choice(row) satu item dari deretan. Untuk keacakan pakai hanya rng, jangan random
      langsung.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as trial_exercises_solved.py. / Simpan jawabanmu sebagai trial_exercises_solved.py.
"""

import random
import sys

ACTIONS = "UDLR"
MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def step(world, place, action):
    """
    Exercise 1 / Soal 1: One step in the world.
    EN: The robot does one action. If there is a wall or the end of the world in the way, it stays where it
        is. Return a tuple (new place, reward, done). Reaching the goal: reward 10 and done is True. Falling
        into a trap: reward -10 and done is True. Every other step, also against a wall: reward -1 and done is
        False.
    ID: Robot melakukan satu aksi. Kalau ada dinding atau ujung dunia di jalannya, ia tetap di tempat.
        Kembalikan tuple (tempat baru, reward, done). Mencapai tujuan: reward 10 dan done bernilai True. Jatuh
        ke jebakan: reward -10 dan done bernilai True. Setiap langkah lain, juga yang menabrak dinding: reward
        -1 dan done bernilai False.
    Example / Contoh: step(["S.#G", "...."], (0, 1), "D")   -> ((1, 1), -1, False)
    """
    pass


def total_reward(rewards, discount):
    """
    Exercise 2 / Soal 2: Sooner is better.
    EN: Return the sum of all rewards, but every one counts less than the one before: the first one fully, the
        second one times discount, the third one times discount ** 2, and so on. An empty list gives 0.
    ID: Kembalikan jumlah semua reward, tapi setiap reward dihitung lebih kecil dari yang sebelumnya: yang
        pertama penuh, yang kedua dikali discount, yang ketiga dikali discount ** 2, dan seterusnya. List
        kosong menghasilkan 0.
    Example / Contoh: total_reward([-1, -1, 10], 0.5)   -> 1.0
    """
    pass


def choose(q, place, chance, rng):
    """
    Exercise 3 / Soal 3: Try something new, or do what works?
    EN: q is the experience of the robot: a dict (place, action) -> how good this action is here. What isn't
        in q counts as 0. With the probability `chance`, return a completely random action. Otherwise return
        the best known action for this place (the first one in ACTIONS, if several are equally good).
    ID: q adalah pengalaman robot: dict (tempat, aksi) -> seberapa bagus aksi ini di sini. Yang tidak ada di q
        dihitung 0. Dengan peluang `chance`, kembalikan aksi yang benar-benar acak. Kalau tidak, kembalikan
        aksi terbaik yang diketahui untuk tempat ini (yang pertama di ACTIONS, kalau ada beberapa yang sama
        bagusnya).
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def new_value(q, place, action, reward, new_place, done, rate, discount):
    """
    Exercise 4 / Soal 4: Learn from one step (Q-learning).
    EN: The robot did `action` at `place`, got `reward`, and is now at `new_place`. Return the new value for
        (place, action), without changing q:
            old value + rate * (reward + discount * the best value at new_place - old value)
        If done is True, the game is over: then nothing comes after the reward. What isn't in q counts as 0.
    ID: Robot melakukan `action` di `place`, mendapat `reward`, dan sekarang ada di `new_place`. Kembalikan
        nilai baru untuk (place, action), tanpa mengubah q:
            nilai lama + rate * (reward + discount * nilai terbaik di new_place - nilai lama)
        Kalau done bernilai True, permainannya selesai: setelah reward itu tidak ada apa-apa lagi. Yang tidak
        ada di q dihitung 0.
    """
    pass


def train(world, games, rate, discount, chance, rng):
    """
    Exercise 5 / Soal 5: Practice makes perfect.
    EN: Begin with an empty q and play this many games. Every game begins at S and ends when a step is done,
        or after 200 steps. In every step: choose an action, do the step, and write the new value into q.
        Return q. Use your functions from Exercises 1, 3 and 4.
    ID: Mulai dengan q kosong dan mainkan sebanyak ini permainan. Setiap permainan mulai di S dan berakhir
        ketika sebuah langkah bernilai done, atau setelah 200 langkah. Di setiap langkah: pilih aksi, lakukan
        langkahnya, lalu tulis nilai barunya ke q. Kembalikan q. Pakai fungsimu dari Soal 1, 3, dan 4.
    """
    pass


def best_way(world, q):
    """
    Exercise 6 / Soal 6: Show me what you have learned.
    EN: Begin at S and always do the best known action (chance 0). Return the list of all places on the way, S
        and G included. If the robot falls into a trap, or comes to a place where it has already been (then it
        would walk in circles forever), return None.
    ID: Mulai di S dan selalu lakukan aksi terbaik yang diketahui (chance 0). Kembalikan list berisi semua
        tempat di jalannya, termasuk S dan G. Kalau robot jatuh ke jebakan, atau sampai di tempat yang sudah
        pernah dilewatinya (berarti ia akan berputar-putar selamanya), kembalikan None.
    """
    pass


def plan(world, discount):
    """
    Exercise 7 / Soal 7: If you know the rules, you can just think (value iteration).
    EN: Return a dict place -> value for S and all free places: how much discounted reward the robot gets from
        here, if it always does the best. Begin with 0 everywhere. Then calculate for every place: the best of
        the four actions, where an action is worth reward + discount * the value of the new place (or only the
        reward, if done). Repeat until no value changes by more than 1e-9.
    ID: Kembalikan dict tempat -> nilai untuk S dan semua tempat kosong: berapa reward (dengan discount) yang
        didapat robot dari sini, kalau ia selalu melakukan yang terbaik. Mulai dengan 0 di mana-mana. Lalu
        hitung untuk setiap tempat: yang terbaik dari empat aksi, dengan nilai aksi = reward + discount *
        nilai tempat barunya (atau hanya reward, kalau done). Ulangi sampai tidak ada nilai yang berubah lebih
        dari 1e-9.
    """
    pass


def plan_on_ice(world, discount, slip):
    """
    Exercise 8 / Soal 8: On slippery ground.
    EN: The same as Exercise 7, but the ground is icy: with the probability slip, the robot goes sideways
        instead. Half of that to each side: if it wants to go U or D, it slips to L or R, and if it wants to
        go L or R, it slips to U or D. The value of an action is now the average over the three possible
        results, each weighted with its probability.
    ID: Sama seperti Soal 7, tapi tanahnya licin: dengan peluang slip, robot malah bergerak ke samping.
        Masing-masing setengahnya ke setiap sisi: kalau ingin ke U atau D, ia tergelincir ke L atau R, dan
        kalau ingin ke L atau R, ia tergelincir ke U atau D. Nilai sebuah aksi sekarang adalah rata-rata dari
        tiga hasil yang mungkin, masing-masing dengan bobot peluangnya.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def learn_nim(stones, takes, games, rng):
    """
    Exercise 9 / Soal 9 (Challenge): A program that teaches itself.
    EN: Two players take stones from a pile, in turns. takes lists how many you may take at once, 1 is always
        allowed. Who takes the last stone wins. Let the program play `games` games against itself, and return
        a dict pile -> how many to take, for every pile from 1 to stones. From every pile that can be won, the
        move must be a winning one. How: q[pile, take] is good for the player who moves. If the last stone is
        gone, the move is worth 1. Otherwise the other player is next, and what is good for them is bad for
        you: the move is worth MINUS the best value of the pile that is left. Begin each game with a random
        pile, and play completely random moves: you also learn from bad moves.
    ID: Dua pemain bergantian mengambil batu dari satu tumpukan. takes berisi berapa batu yang boleh diambil
        sekaligus, 1 selalu boleh. Yang mengambil batu terakhir menang. Biarkan programnya bermain `games`
        permainan melawan dirinya sendiri, lalu kembalikan dict tumpukan -> berapa yang diambil, untuk setiap
        tumpukan dari 1 sampai stones. Dari setiap tumpukan yang bisa dimenangkan, langkahnya harus langkah
        yang menang.
        Caranya: q[tumpukan, ambil] bagus untuk pemain yang sedang jalan. Kalau batu terakhir habis, langkah
        itu bernilai 1. Kalau tidak, giliran pemain lain, dan yang bagus untuknya buruk untukmu: langkah itu
        bernilai MINUS nilai terbaik dari tumpukan yang tersisa. Mulai setiap permainan dengan tumpukan acak,
        dan mainkan langkah yang benar-benar acak: dari langkah buruk pun kamu belajar.
    """
    pass


def try_moves(pile, takes, games, rng):
    """
    Exercise 10 / Soal 10 (Challenge): Think by playing (Monte Carlo).
    EN: The game of Exercise 9, but without any experience. For every allowed move from this pile: make the
        move, then let BOTH players play random moves (each allowed one equally likely) until the end. Do this
        `games` times per move. Return a dict take -> the share of games that you won, from 0 to 1. Programs
        that play Go begin with this idea.
    ID: Permainan dari Soal 9, tapi tanpa pengalaman apa pun. Untuk setiap langkah yang boleh dari tumpukan
        ini: lakukan langkahnya, lalu biarkan KEDUA pemain memainkan langkah acak (setiap langkah yang boleh
        sama mungkinnya) sampai selesai. Lakukan ini `games` kali per langkah. Kembalikan dict ambil -> bagian
        permainan yang kamu menangkan, dari 0 sampai 1. Program yang bermain Go berawal dari ide ini.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

BIG_WORLD = ["S....#....", ".##.X#.##.", ".#...#..#.", ".#.#...X#.", "...#.#...G"]


def watch():
    for games in (0, 10, 50, 300, 3000):
        q = train(BIG_WORLD, games, 0.5, 0.95, 0.2, random.Random(1))
        way = best_way(BIG_WORLD, q)
        print(f"\nafter {games} games / setelah {games} permainan: " + (f"{len(way) - 1} steps / langkah" if way else "doesn't find the goal / belum menemukan tujuan"))
        for row, line in enumerate(BIG_WORLD):
            signs = []
            for column, sign in enumerate(line):
                known = [q.get(((row, column), action), 0) for action in ACTIONS]
                arrow = " " if not any(known) else "^v<>"[known.index(max(known))]
                signs.append(sign if sign in "#GX" else f"[{arrow}]" if way and (row, column) in way else arrow)
            print("   " + "".join(f"{sign:^3}" for sign in signs))


def nim():
    takes = (1, 2, 3)
    brain, pile = learn_nim(21, takes, 5000, random.Random()), 21
    print("Take 1, 2 or 3 stones. Who takes the last one wins. / Ambil 1, 2, atau 3 batu. Yang mengambil terakhir menang.")
    while True:
        text = input(f"{'o' * pile} ({pile})  you / kamu (empty = stop / kosong = berhenti): ").strip()
        if not text:
            return
        if text not in ("1", "2", "3") or int(text) > pile:
            continue
        pile -= int(text)
        if pile == 0:
            print("You win! / Kamu menang!")
            return
        print(f"{'o' * pile} ({pile})  program: {brain[pile]}")
        pile -= brain[pile]
        if pile == 0:
            print("The program wins. / Programnya menang.")
            return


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


_WORLDS = [["S.#G", "...."], ["S..", ".X.", "..G"], ["G..S"], ["S.X", "..G"], ["....", ".#X.", "S#.G"]]


def _start(world):
    return next((row, line.index("S")) for row, line in enumerate(world) if "S" in line)


def _move(world, place, action):
    down, right = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}[action]
    row, column = place[0] + down, place[1] + right
    if row < 0 or column < 0 or row >= len(world) or column >= len(world[0]) or world[row][column] == "#":
        row, column = place
    sign = world[row][column]
    return (row, column), 10 if sign == "G" else -10 if sign == "X" else -1, sign == "G" or sign == "X"


def _exact(world, discount, slip=0):
    """The values after many rounds, every round calculated from the one before."""
    free = [(row, column) for row, line in enumerate(world) for column, sign in enumerate(line) if sign == "S" or sign == "."]
    values = dict.fromkeys(free, 0.0)
    for _ in range(600):
        old = values
        values = {}
        for place in free:
            worth = {}
            for action in "UDLR":
                after, reward, done = _move(world, place, action)
                worth[action] = reward + (0 if done else discount * old[after])
            values[place] = max(worth[action] * (1 - slip) + (worth[a] + worth[b]) * slip / 2 for action, a, b in (("U", "L", "R"), ("D", "L", "R"), ("L", "U", "D"), ("R", "U", "D")))
    return values


def _test_step(t):
    for world in _WORLDS:
        for row, line in enumerate(world):
            for column, sign in enumerate(line):
                for action in "UDLR" if sign in "S." else "":
                    t.case(f"step({world}, {(row, column)}, {action!r})", step, (world, (row, column), action), _move(world, (row, column), action))


def _test_choose(t):
    here, there = (0, 0), (2, 1)
    for q, place, expected in (({}, here, "U"), ({(here, "L"): 3, (here, "R"): 4}, here, "R"), ({(here, "L"): 3, (there, "R"): 4}, here, "L"), ({(here, "U"): -1, (here, "D"): -2}, here, "L"), ({(here, "U"): -1, (here, "D"): -2, (here, "L"): -3, (here, "R"): -0.5}, here, "R"), ({(here, "D"): 5, (here, "R"): 5}, here, "D")):
        for number in range(5):
            t.case(f"choose({q}, {place}, 0, rng)", choose, (q, place, 0, random.Random(number)), expected)
    for chance in (1, 0.4):
        rng = random.Random(3)
        good = {(here, "D"): 5}
        label = f"8000 times choose({good}, (0, 0), {chance}, rng)"
        t.current = label
        got = [choose(good, here, chance, rng) for _ in range(8000)]
        for action in "UDLR":
            share, expected = got.count(action) / 8000, chance / 4 + (1 - chance) * (action == "D")
            t.ok(label, abs(share - expected) < 0.025, f"{action} should come in about {expected:.0%} of all cases, but it came in {share:.0%}")


def _test_value(t):
    a, b = (0, 0), (0, 1)
    q = {(a, "R"): 2, (b, "U"): 4, (b, "L"): 8, (a, "D"): 50}
    for args, expected in (((a, "R", -1, b, False, 0.5, 0.5), 2.5), ((a, "R", 10, b, True, 0.5, 0.5), 6.0), ((a, "L", -1, a, False, 0.1, 0.9), 4.4), ((b, "R", -1, (0, 2), False, 0.5, 0.9), -0.5), ((a, "R", -1, b, False, 1, 1), 7), ((a, "R", -1, b, False, 0, 0.9), 2)):
        t.case(f"new_value({q}, {', '.join(map(repr, args))})", new_value, (q, *args), expected)
    bad = {(b, action): -3 for action in "UDLR"}
    t.case(f"new_value({bad}, (0, 0), 'R', -1, (0, 1), False, 1, 0.5)", new_value, (bad, a, "R", -1, b, False, 1, 0.5), -2.5)
    t.case("new_value({((0, 1), 'U'): -3}, (0, 0), 'R', -1, (0, 1), False, 1, 0.5)", new_value, ({(b, "U"): -3}, a, "R", -1, b, False, 1, 0.5), -1)


def _test_train(t):
    t.case(f"train({_WORLDS[0]}, 0, 0.5, 0.9, 0.2, rng)", train, (_WORLDS[0], 0, 0.5, 0.9, 0.2, random.Random(1)), {})
    for number, world in enumerate(_WORLDS):
        label = f"train({world}, 1500, 0.5, 0.9, 0.3, rng)"
        q = t.call(label, train, world, 1500, 0.5, 0.9, 0.3, random.Random(number))
        t.ok(label, isinstance(q, dict) and q and all(isinstance(key, tuple) and len(key) == 2 and key[1] in ACTIONS for key in q), f"expected a dict (place, action) -> value, got {str(q)[:80]}")
        if t.problem:
            return
        place, seen, exact = _start(world), [], _exact(world, 0.9)
        best = max(q.get((place, action), 0) for action in "UDLR")
        t.ok(label, abs(best - exact[place]) < 0.05, f"after so many games, the best action at the start should be worth about {exact[place]:.2f}, but it is {best:.2f}")
        t.ok(label, not any(world[row][column] in "GX#" for (row, column), _ in q), "q contains an action at a wall, a goal or a trap, but there is nothing to do any more")
    label = "train(a world without a way to the goal, 3 games)"
    closed = ["S#G"]
    q = t.call(label, train, closed, 3, 0.5, 0.9, 0.2, random.Random(1))
    t.ok(label, set(q) <= {((0, 0), action) for action in "UDLR"} and len(q) == 4, f"the robot can only stand at (0, 0), but q is {q}")


def _test_way(t):
    down = {((0, 0), "D"): 1, ((1, 0), "R"): 1, ((1, 1), "R"): 1, ((1, 2), "R"): 1, ((1, 3), "U"): 1}
    t.case(f"best_way({_WORLDS[0]}, {down})", best_way, (_WORLDS[0], down), [(0, 0), (1, 0), (1, 1), (1, 2), (1, 3), (0, 3)])
    for world, q in ((_WORLDS[0], {}), (_WORLDS[0], {((0, 0), "R"): 1, ((0, 1), "L"): 1}), (_WORLDS[1], {((0, 0), "R"): 1, ((0, 1), "D"): 1}), (_WORLDS[0], {((0, 0), "D"): 1, ((1, 0), "R"): 1, ((1, 1), "U"): 1, ((0, 1), "L"): 1})):
        t.case(f"best_way({world}, {q})", best_way, (world, q), None)
    t.case("best_way(['G..S'], {((0, 3), 'L'): 1, ((0, 2), 'L'): 1, ((0, 1), 'L'): 1})", best_way, (["G..S"], {((0, 3), "L"): 1, ((0, 2), "L"): 1, ((0, 1), "L"): 1}), [(0, 3), (0, 2), (0, 1), (0, 0)])


def _test_plan(t):
    for world in _WORLDS + [["S#G"], BIG_WORLD]:
        for discount in (0.9, 0.5):
            t.case(f"plan({world}, {discount})", plan, (world, discount), _exact(world, discount))


def _test_ice(t):
    for world, discount, slip in ((_WORLDS[0], 0.9, 0), (_WORLDS[1], 0.9, 0.2), (_WORLDS[3], 0.9, 0.5), (_WORLDS[4], 0.8, 0.3), (["S#G"], 0.5, 0.4), (_WORLDS[2], 0.9, 1)):
        t.case(f"plan_on_ice({world}, {discount}, {slip})", plan_on_ice, (world, discount, slip), _exact(world, discount, slip))


def _winning(stones, takes):
    good = {}
    for pile in range(1, stones + 1):
        good[pile] = {take for take in takes if take == pile or take < pile and not good[pile - take]}
    return good


def _test_nim(t):
    for number, (stones, takes) in enumerate(((10, (1, 2, 3)), (12, (1, 3, 4)), (9, (1, 2)), (14, (1, 4)))):
        label = f"learn_nim({stones}, {takes}, 4000, rng)"
        got = t.call(label, learn_nim, stones, takes, 4000, random.Random(number))
        t.ok(label, isinstance(got, dict) and sorted(got) == list(range(1, stones + 1)), f"expected a dict with the piles 1 to {stones}, got {str(got)[:100]}")
        if t.problem:
            return
        for pile, good in _winning(stones, takes).items():
            t.ok(label, got[pile] in takes and got[pile] <= pile, f"with {pile} stones, you can't take {got[pile]}")
            t.ok(label, not good or got[pile] in good, f"with {pile} stones, take {' or '.join(map(str, sorted(good)))} to win, but your program takes {got[pile]}")


def _test_tries(t):
    def wins(pile, takes):
        """How likely the player who has just moved wins, if everything else is random."""
        if pile == 0:
            return 1
        allowed = [take for take in takes if take <= pile]
        return 1 - sum(wins(pile - take, takes) for take in allowed) / len(allowed)
    for number, (pile, takes) in enumerate(((1, (1, 2, 3)), (4, (1, 2, 3)), (5, (1, 2, 3)), (6, (1, 3, 4)), (7, (1, 2)))):
        label = f"try_moves({pile}, {takes}, 5000, rng)"
        got = t.call(label, try_moves, pile, takes, 5000, random.Random(number))
        expected = {take: wins(pile - take, takes) for take in takes if take <= pile}
        t.ok(label, isinstance(got, dict) and set(got) == set(expected), f"expected a dict with the moves {list(expected)}, got {str(got)[:100]}")
        if t.problem:
            return
        for take, share in expected.items():
            t.ok(label, abs(got[take] - share) < 0.04, f"if you take {take}, you should win about {share:.0%} of the games, but got {got[take]:.0%}")


if __name__ == "__main__":
    if "--watch" in sys.argv:
        watch()
        raise SystemExit
    if "--nim" in sys.argv:
        nim()
        raise SystemExit
    _check_all("Topic 60", [
        (step, _test_step, (), ()),
        (total_reward, _cases(total_reward, "total_reward", [(([-1, -1, 10], 0.5), 1.0), (([], 0.9), 0), (([5], 0.1), 5), (([1, 2, 3], 1), 6), (([1, 2, 3], 0), 1), (([-1, -1, -1, 10], 0.9), 4.58)]), (), ()),
        (choose, _test_choose, (), ()),
        (new_value, _test_value, (), ()),
        (train, _test_train, (), ()),
        (best_way, _test_way, (), ()),
        (plan, _test_plan, (), ()),
        (plan_on_ice, _test_ice, (), ()),
        (learn_nim, _test_nim, (), ()),
        (try_moves, _test_tries, (), ()),
    ])
