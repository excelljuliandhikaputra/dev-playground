"""
Topic 73 - Make a Game Exercises (UNSOLVED)
Topik 73 - Latihan Membuat Game (BELUM DIKERJAKAN)
===================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python game_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python game_exercises_solved.py --play
       A small platform game in a window. It is made of your Exercises 1 to 6 and 8.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python game_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python game_exercises_solved.py --play
       Game platform kecil di sebuah jendela. Game itu dibuat dari Soal 1 sampai 6 dan 8 buatanmu.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - On a screen, x grows to the right, and y grows DOWNWARDS. A box is a tuple (left, top, width, height).
      Di layar, x membesar ke kanan, dan y membesar KE BAWAH. Sebuah kotak adalah tuple (left, top, width, height).

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as game_exercises_solved.py. / Simpan jawabanmu sebagai game_exercises_solved.py.
"""

import math
import random
import sys
import time


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def updates(times, step, most):
    """
    Exercise 1 / Soal 1: The same speed on every computer (fixed time step).
    EN: A slow computer shows fewer pictures per second, but the player must not run slower on it. So the
        world always moves in small steps of `step` milliseconds, and before every picture you do as many
        steps as fit into the time that has passed. times is a list: how many milliseconds passed before each
        picture. Time that isn't enough for a whole step is saved for the next picture. If more than `most`
        steps would be needed for one picture (the laptop was asleep), do only `most` and forget the other
        whole steps. Return a list with the number of steps before each picture.
    ID: Komputer lambat menampilkan lebih sedikit gambar per detik, tapi pemainnya tidak boleh berlari lebih
        lambat di sana. Jadi dunianya selalu bergerak dalam langkah kecil `step` milidetik, dan sebelum setiap
        gambar kamu melakukan sebanyak mungkin langkah yang muat di waktu yang sudah lewat. times adalah list:
        berapa milidetik yang lewat sebelum setiap gambar. Waktu yang tidak cukup untuk satu langkah penuh
        disimpan untuk gambar berikutnya. Kalau satu gambar butuh lebih dari `most` langkah (laptopnya tadi
        tidur), lakukan hanya `most` dan lupakan langkah penuh lainnya. Kembalikan list berisi jumlah langkah
        sebelum setiap gambar.
    Example / Contoh: updates([16, 17, 40, 5, 500], 20, 3)   -> [0, 1, 2, 0, 3]
    """
    pass


def jump(height, seconds):
    """
    Exercise 2 / Soal 2: "The jump feels wrong."
    EN: Nobody finds good numbers for gravity by guessing. Better: decide how high the jump should be (in
        pixels) and after how many seconds the player should be at the top, and calculate the rest. Return a
        tuple (speed, gravity): the speed upwards at the start in pixels per second, and by how much this
        speed gets smaller every second. At the top, the speed is 0, so on the way up, the average speed is
        half of the speed at the start.
    ID: Tidak ada yang menemukan angka gravitasi yang bagus dengan menebak. Lebih baik: tentukan setinggi apa
        lompatannya (dalam piksel) dan setelah berapa detik pemainnya sampai di puncak, lalu hitung sisanya.
        Kembalikan tuple (speed, gravity): kecepatan ke atas saat mulai dalam piksel per detik, dan seberapa
        banyak kecepatan ini berkurang setiap detik. Di puncak, kecepatannya 0, jadi selama naik, kecepatan
        rata-ratanya setengah dari kecepatan awal.
    Example / Contoh: jump(100, 0.5)   -> (400.0, 800.0)
    """
    pass


def overlap(a, b):
    """
    Exercise 3 / Soal 3: Did the arrow hit?
    EN: a and b are boxes (left, top, width, height). Return True if they share some area, else False. If they
        only touch at an edge or a corner, this isn't a hit.
    ID: a dan b adalah kotak (left, top, width, height). Kembalikan True kalau keduanya berbagi sebagian area,
        kalau tidak False. Kalau hanya bersentuhan di sisi atau sudut, itu tidak kena.
    Example / Contoh: overlap((0, 0, 10, 10), (9, 5, 10, 10))   -> True
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def move(box, dx, dy, walls):
    """
    Exercise 4 / Soal 4: Never inside of a wall, never through it.
    EN: Move the box in two steps: first sideways by dx, then up or down by dy (positive = down). walls is a
        list of boxes. In each step, the box stops directly at the first wall that is in its way; a very fast
        box must not jump over a thin wall. Return a tuple: the new box, and a set with the sides of the box
        that were stopped by a wall: "left", "right", "top", "bottom". If the box reaches a wall exactly at
        the end of its way, it wasn't stopped. At the beginning, the box isn't inside of a wall, but it can
        touch one. All numbers are whole numbers.
    ID: Gerakkan kotaknya dalam dua langkah: pertama ke samping sejauh dx, lalu naik atau turun sejauh dy
        (positif = turun). walls adalah list berisi kotak. Di setiap langkah, kotaknya berhenti tepat di
        dinding pertama yang menghalangi jalannya; kotak yang sangat cepat tidak boleh meloncati dinding
        tipis. Kembalikan tuple: kotak yang baru, dan sebuah set berisi sisi kotak yang dihentikan dinding:
        "left", "right", "top", "bottom". Kalau kotaknya sampai di dinding tepat di akhir jalannya, ia tidak
        dihentikan. Di awal, kotaknya tidak ada di dalam dinding, tapi boleh menyentuhnya. Semua angkanya
        bulat.
    Example / Contoh: move((0, 0, 10, 10), 50, 5, [(30, 0, 5, 40)])   -> ((20, 5, 10, 10), {"right"})
    """
    pass


def camera(player, view, level):
    """
    Exercise 5 / Soal 5: The level is bigger than the window.
    EN: player is the place (x, y) of the player in the level, view the size (width, height) of the window,
        and level the size (width, height) of the whole level. Return a tuple (left, top): the place in the
        level that is shown in the upper left corner of the window. The player should be in the middle, but
        the window never shows anything outside of the level. If the level is smaller than the window in one
        direction, put the level in the middle there (then the number is negative).
    ID: player adalah tempat (x, y) pemain di level, view adalah ukuran (lebar, tinggi) jendelanya, dan level
        adalah ukuran (lebar, tinggi) seluruh level. Kembalikan tuple (left, top): tempat di level yang
        ditampilkan di sudut kiri atas jendela. Pemainnya harus ada di tengah, tapi jendelanya tidak pernah
        menampilkan apa pun di luar level. Kalau levelnya lebih kecil dari jendela di satu arah, letakkan
        levelnya di tengah di arah itu (jadi angkanya negatif).
    Example / Contoh: camera((500, 90), (400, 300), (2000, 600))   -> (300, 0)
    """
    pass


def read_walls(rows, size):
    """
    Exercise 6 / Soal 6: Draw the level with the keyboard (tile map).
    EN: rows is a list of texts of the same length. Every character is a square with `size` pixels, and "#" is
        a wall. 1000 small walls make the game slow, so join them: first, all "#" next to each other in a row
        become one box. Then boxes that are directly below each other and have the same left and the same
        width become one box. Return the list of boxes (left, top, width, height) in pixels, sorted by top,
        then by left.
    ID: rows adalah list berisi teks yang sama panjang. Setiap karakter adalah persegi berukuran `size`
        piksel, dan "#" adalah dinding. 1000 dinding kecil membuat game lambat, jadi gabungkan: pertama, semua
        "#" yang bersebelahan di satu baris menjadi satu kotak. Lalu kotak yang tepat di bawah satu sama lain
        dan punya left serta lebar yang sama menjadi satu kotak. Kembalikan list berisi kotak (left, top,
        width, height) dalam piksel, terurut menurut top, lalu menurut left.
    Example / Contoh: read_walls(["#..#", "#..#", "####"], 10)   -> [(0, 0, 10, 20), (30, 0, 10, 20), (0, 20, 40, 10)]
    """
    pass


def steps_to(rows, goals):
    """
    Exercise 7 / Soal 7: 500 enemies, and all of them find you (flow field).
    EN: Looking for a way for every single enemy takes too long. Calculate once how far every tile is away
        from the nearest player; then every enemy just walks to a neighbor with a smaller number. rows is a
        list of texts, "#" is a wall, and goals is a list of tuples (row, column), one for each player. One
        step goes up, down, left, or right. Return a list of lists in the shape of rows with the number of
        steps to the nearest goal, and None for walls and for tiles from where no goal can be reached.
    ID: Mencari jalan untuk setiap musuh satu per satu terlalu lama. Hitung sekali saja seberapa jauh setiap
        petak dari pemain terdekat; lalu setiap musuh cukup berjalan ke tetangga dengan angka lebih kecil.
        rows adalah list berisi teks, "#" adalah dinding, dan goals adalah list berisi tuple (baris, kolom),
        satu untuk setiap pemain. Satu langkah bergerak ke atas, bawah, kiri, atau kanan. Kembalikan list
        berisi list dengan bentuk seperti rows, berisi jumlah langkah ke tujuan terdekat, dan None untuk
        dinding serta petak yang tidak bisa mencapai tujuan mana pun.
    Example / Contoh: steps_to(["..#", ".#."], [(0, 0)])   -> [[0, 1, None], [1, None, None]]
    """
    pass


class Guard:
    """
    Exercise 8 / Soal 8: "Who is there? ... It must have been the wind." (state machine)
    EN: A guard is always in one of three states and starts with "walk". update(sees) is called once in every
        step of the game; sees is True if the guard can see the player in this step. It returns the state
        after this step:
            "walk"     after `notice` steps in a row in which it sees the player, it goes to "chase" (in the
                       last one of these steps already)
            "chase"    if it doesn't see the player any more, it goes to "search"
            "search"   if it sees the player again, it goes back to "chase" at once. After `patience` steps in
                       a row in the state "search", the next step without seeing the player is "walk" again,
                       and it has to notice the player from the beginning
    ID: Seorang penjaga selalu ada di salah satu dari tiga state dan mulai dengan "walk". update(sees)
        dipanggil sekali di setiap langkah game; sees bernilai True kalau penjaganya bisa melihat pemain di
        langkah ini. Method ini mengembalikan state setelah langkah ini:
            "walk"     setelah `notice` langkah berturut-turut melihat pemain, ia pindah ke "chase" (sudah di
                       langkah terakhir dari langkah-langkah itu)
            "chase"    kalau ia tidak lagi melihat pemain, ia pindah ke "search"
            "search"   kalau ia melihat pemain lagi, ia langsung kembali ke "chase". Setelah `patience`
                       langkah berturut-turut di state "search", langkah berikutnya tanpa melihat pemain
                       menjadi "walk" lagi, dan ia harus menyadari pemain dari awal
    Example / Contoh: guard = Guard(2, 3), then update with True, False, True, True, False, False, False, False
                      -> walk, walk, walk, chase, search, search, search, walk
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def settle(board):
    """
    Exercise 9 / Soal 9 (Challenge): Three of the same, and everything falls (match three).
    EN: board is a list of texts of the same length. Every letter is a candy, "." is empty, and at the
        beginning no candy hangs in the air. Repeat, until nothing changes any more:
            1. Find all groups of 3 or more of the same letter next to each other in a row or in a column. All
               candies in these groups disappear at the same time (one candy can be part of two groups).
            2. The other candies fall down until they lie on another candy or on the floor.
            3. In round 1, every candy that disappeared gives 1 point, in round 2 it gives 2 points, and so on.
        Return a tuple: the board at the end (a list of texts), and the points.
    ID: board adalah list berisi teks yang sama panjang. Setiap huruf adalah permen, "." itu kosong, dan di
        awal tidak ada permen yang melayang. Ulangi, sampai tidak ada lagi yang berubah:
            1. Cari semua kelompok berisi 3 atau lebih huruf yang sama yang bersebelahan di satu baris atau
               satu kolom. Semua permen di kelompok ini hilang bersamaan (satu permen bisa menjadi bagian dari
               dua kelompok).
            2. Permen lainnya jatuh sampai berada di atas permen lain atau di lantai.
            3. Di putaran 1, setiap permen yang hilang memberi 1 poin, di putaran 2 memberi 2 poin, dan seterusnya.
        Kembalikan tuple: papannya di akhir (list berisi teks), dan poinnya.
    Example / Contoh: settle(["b..", "aaa", "bbc"])   -> (["...", "b..", "bbc"], 3)
    """
    pass


def best_drop(board, piece):
    """
    Exercise 10 / Soal 10 (Challenge): A program that plays falling blocks.
    EN: board is a list of texts of the same length ("#" is full, "." is empty), and piece is a list of texts,
        too, for example ["##.", ".##"]. You may turn the piece by 0, 90, 180, or 270 degrees and choose where
        it falls. Then it falls straight down from above the board, until it would hit something, and stays
        there. It has to be completely on the board at the end. Then all full rows disappear, and everything
        above them moves down. The badness of a board is the sum of the heights of all columns (from the floor
        to the highest "#") + 5 for every hole (an empty tile with a "#" somewhere above it). Return the board
        with the smallest badness that is possible (a list of texts of the same size), or None if the piece
        doesn't fit anywhere. If several boards are equally good, any of them is right.
    ID: board adalah list berisi teks yang sama panjang ("#" itu penuh, "." itu kosong), dan piece juga list
        berisi teks, misalnya ["##.", ".##"]. Kamu boleh memutar piece-nya 0, 90, 180, atau 270 derajat dan
        memilih di mana ia jatuh. Lalu ia jatuh lurus dari atas papan, sampai akan menabrak sesuatu, dan
        berhenti di sana. Di akhir ia harus sepenuhnya ada di papan. Lalu semua baris yang penuh hilang, dan
        semua di atasnya turun. Nilai buruk sebuah papan adalah jumlah tinggi semua kolom (dari lantai ke "#"
        tertinggi) + 5 untuk setiap lubang (petak kosong dengan "#" di suatu tempat di atasnya). Kembalikan
        papan dengan nilai buruk terkecil yang mungkin (list berisi teks dengan ukuran yang sama), atau None
        kalau piece-nya tidak muat di mana pun. Kalau beberapa papan sama baiknya, semuanya benar.
    Example / Contoh: best_drop(["....", "#..#", "##.#"], ["##", ".#"])   -> ["....", "....", "...."]
    """
    pass


# ---------------------------------------------------------------------------
# --play: a game made of your functions / game yang dibuat dari fungsimu
# ---------------------------------------------------------------------------

LEVEL = [
    "................................................",
    "................................................",
    "..............o.................................",
    ".............###..........o.....................",
    "........o................###..........oo........",
    ".......###...........................####.......",
    "...................##...........##..............",
    "....o......G......###......G..####......G.....E.",
    "########################..######################",
    "########################..######################"]
TILE, VIEW = 40, (640, 400)


def play():
    import tkinter

    size = len(LEVEL[0]) * TILE, len(LEVEL) * TILE
    places = {letter: [(c * TILE, r * TILE) for r, row in enumerate(LEVEL) for c, tile in enumerate(row) if tile == letter] for letter in "oGE"}
    walls = read_walls(LEVEL, TILE) + [(-10, -400, 10, 1000), (size[0], -400, 10, 1000)]
    speed, gravity = jump(140, 0.42)
    player, fall, ground, coins, keys, over = (60, 200, 26, 34), 0, False, [(x + 12, y + 12, 16, 16) for x, y in places["o"]], set(), ""
    door = (*places["E"][0], TILE, TILE)
    guards = [{"box": (x, y + 4, 28, 36), "way": -1, "mind": Guard(15, 150), "state": "walk"} for x, y in places["G"]]

    def step():
        nonlocal player, fall, ground, over
        if ground and keys & {"Up", "space", "w"}:
            fall = -speed
        fall += gravity / 100
        player, sides = move(player, 3 * bool(keys & {"Right", "d"}) - 3 * bool(keys & {"Left", "a"}), round(fall / 100) or 1, walls)
        ground = "bottom" in sides
        if sides & {"top", "bottom"}:
            fall = 0
        for coin in coins[:]:
            if overlap(player, coin):
                coins.remove(coin)
        for guard in guards:
            box = guard["box"]
            between = (min(box[0], player[0]), box[1] + 8, abs(box[0] - player[0]), 4)
            sees = abs(box[0] - player[0]) < 260 and abs(box[1] - player[1]) < 40 and (player[0] - box[0]) * guard["way"] > 0 and not any(overlap(between, wall) for wall in walls)
            guard["state"] = guard["mind"].update(sees)
            if guard["state"] != "search":
                new, sides = move(box, guard["way"] * (2 if guard["state"] == "chase" else 1), 0, walls)
                feet = (new[0] + (new[2] if guard["way"] > 0 else -4), new[1] + new[3], 4, 4)
                if sides or not any(overlap(feet, wall) for wall in walls):
                    guard["way"] = -guard["way"]
                else:
                    guard["box"] = new
            if overlap(player, guard["box"]):
                player, fall = (60, 200, 26, 34), 0
        if player[1] > size[1]:
            player, fall = (60, 200, 26, 34), 0
        if overlap(player, door) and not coins:
            over = "You made it! / Kamu berhasil!"

    def draw():
        left, top = camera((player[0] + 13, player[1] + 17), VIEW, size)

        def shape(kind, box, color):
            if overlap(box, (left, top, *VIEW)):
                kind(box[0] - left, box[1] - top, box[0] + box[2] - left, box[1] + box[3] - top, fill=color, width=0)
        canvas.delete("all")
        for wall in walls:
            shape(canvas.create_rectangle, wall, "#3d5a45")
        shape(canvas.create_rectangle, door, "#8a5a2b" if coins else "#f2c14e")
        for coin in coins:
            shape(canvas.create_oval, coin, "#f2c14e")
        for guard in guards:
            shape(canvas.create_rectangle, guard["box"], "#c0392b")
            canvas.create_text(guard["box"][0] + 14 - left, guard["box"][1] - 12 - top, text={"walk": "", "chase": "!", "search": "?"}[guard["state"]], font=("Arial", 16, "bold"))
        shape(canvas.create_rectangle, player, "#1f4e8c")
        canvas.create_text(12, 12, anchor="nw", text=over or f"Coins left / Koin tersisa: {len(coins)}", font=("Arial", 14))

    def picture(before, rest):
        now = time.perf_counter()
        passed = rest + int((now - before) * 1000)
        count = updates([passed], 10, 10)[0]
        for _ in range(count):
            if not over:
                step()
        draw()
        window.after(10, picture, before + int((now - before) * 1000) / 1000, passed % 10)
    window = tkinter.Tk()
    window.title("Arrow keys and space / Tombol panah dan spasi")
    canvas = tkinter.Canvas(window, width=VIEW[0], height=VIEW[1], background="#dcebf5", highlightthickness=0)
    canvas.pack()
    window.bind("<KeyPress>", lambda event: keys.add(event.keysym))
    window.bind("<KeyRelease>", lambda event: keys.discard(event.keysym))
    picture(time.perf_counter(), 0)
    window.mainloop()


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


def _test_updates(t):
    rng = random.Random(1)
    for times, step, most, expected in (([16, 17, 40, 5, 500], 20, 3, [0, 1, 2, 0, 3]), ([], 10, 5, []), ([10, 10, 10], 10, 5, [1, 1, 1]), ([7] * 10, 20, 5, [0, 0, 1, 0, 0, 1, 0, 0, 1, 0]), ([1000, 5, 5, 9, 1], 10, 1, [1, 0, 1, 0, 1]), ([95, 5], 10, 9, [9, 1]), ([107, 3], 10, 5, [5, 1]), ([19, 0, 1], 20, 2, [0, 0, 1])):
        t.case(f"updates({times}, {step}, {most})", updates, (times, step, most), expected)
    times = [rng.randrange(5, 40) for _ in range(500)]
    got = t.call("500 pictures", updates, times, 16, 100)
    t.ok("500 pictures", isinstance(got, list) and len(got) == 500 and all(0 <= sum(times[:end]) - 16 * sum(got[:end]) < 16 for end in range(1, 501)), "after every picture, less than one step of 16 ms should be left over")


def _test_jump(t):
    for height, seconds, expected in ((100, 0.5, (400.0, 800.0)), (130, 0.4, (650.0, 1625.0)), (50, 1, (100.0, 100.0)), (9, 0.3, (60.0, 200.0)), (320, 2, (320.0, 160.0))):
        t.case(f"jump({height}, {seconds})", jump, (height, seconds), expected)


def _test_overlap(t):
    for a, b, expected in (((0, 0, 10, 10), (9, 5, 10, 10), True), ((0, 0, 10, 10), (10, 0, 10, 10), False), ((0, 0, 10, 10), (0, 10, 10, 10), False), ((0, 0, 10, 10), (10, 10, 5, 5), False), ((0, 0, 100, 100), (40, 40, 5, 5), True), ((0, 40, 100, 5), (40, 0, 5, 100), True),
                           ((3, 3, 4, 4), (3, 3, 4, 4), True), ((0, 0, 10, 10), (5, 20, 10, 10), False), ((0, 0, 10, 10), (20, 5, 10, 10), False), ((-5, -5, 6, 6), (0, 0, 9, 9), True), ((0, 0, 10, 10), (9, 9, 1, 1), True), ((0, 0, 10, 10), (-3, 2, 3, 3), False), ((0, 0, 10, 10), (2, -3, 3, 3), False)):
        t.case(f"overlap({a}, {b})", overlap, (a, b), expected)
        t.case(f"overlap({b}, {a})", overlap, (b, a), expected)


def _test_move(t):
    floor, thin = (0, 50, 200, 10), (30, 0, 1, 40)
    for box, dx, dy, walls, expected in (
            ((0, 0, 10, 10), 50, 5, [(30, 0, 5, 40)], ((20, 5, 10, 10), {"right"})), ((0, 0, 10, 10), 7, -3, [], ((7, -3, 10, 10), set())), ((0, 40, 10, 10), 5, 1, [floor], ((5, 40, 10, 10), {"bottom"})),
            ((0, 40, 10, 10), 5, 0, [floor], ((5, 40, 10, 10), set())), ((0, 30, 10, 10), 0, 10, [floor], ((0, 40, 10, 10), set())), ((60, 5, 10, 10), -500, 0, [(5, 0, 5, 40), thin], ((31, 5, 10, 10), {"left"})), ((60, 5, 10, 10), -500, 0, [thin, (5, 0, 5, 40)], ((31, 5, 10, 10), {"left"})),
            ((50, 90, 10, 10), 0, -80, [floor], ((50, 60, 10, 10), {"top"})), ((0, 0, 10, 10), 100, 100, [floor, thin], ((20, 40, 10, 10), {"right", "bottom"})), ((10, 0, 10, 10), 20, 60, [floor, (30, 30, 10, 20)], ((30, 20, 10, 10), {"bottom"})),
            ((0, 40, 10, 10), 40, 0, [floor, (20, 50, 50, 5), (20, 30, 50, 10)], ((40, 40, 10, 10), set())), ((20, 0, 10, 10), 0, 90, [thin, (19, 0, 1, 99)], ((20, 90, 10, 10), set())), ((0, 0, 10, 10), 5, 5, [(200, 0, 5, 5)], ((5, 5, 10, 10), set())),
            ((20, 5, 10, 10), 3, 0, [thin], ((20, 5, 10, 10), {"right"})), ((31, 5, 10, 10), -3, 0, [thin], ((31, 5, 10, 10), {"left"})), ((5, 60, 10, 10), 0, -2, [floor], ((5, 60, 10, 10), {"top"})), ((20, 0, 10, 10), 0, 90, [(30, 30, 10, 10), (10, 30, 10, 10)], ((20, 90, 10, 10), set())), ((20, 90, 10, 10), 0, -90, [(30, 30, 10, 10), (10, 30, 10, 10)], ((20, 0, 10, 10), set()))):
        t.case(f"move({box}, {dx}, {dy}, {walls})", move, (box, dx, dy, walls), expected)
    rng = random.Random(2)

    def free(box, walls):
        return not any(max(box[i], wall[i]) < min(box[i] + box[i + 2], wall[i] + wall[i + 2]) for wall in walls for i in (0,) if max(box[1], wall[1]) < min(box[1] + box[3], wall[1] + wall[3]))
    for _ in range(60):
        walls = [(rng.randrange(60), rng.randrange(60), rng.randrange(1, 25), rng.randrange(1, 25)) for _ in range(5)]
        box = next(box for box in iter(lambda: (rng.randrange(-20, 80), rng.randrange(-20, 80), rng.randrange(3, 12), rng.randrange(3, 12)), None) if free(box, walls))
        dx, dy = rng.randrange(-70, 71), rng.randrange(-70, 71)
        place, sides = list(box), set()
        for axis, way, names in ((0, dx, ("left", "right")), (1, dy, ("top", "bottom"))):      # one pixel after the other
            for _ in range(abs(way)):
                place[axis] += 1 if way > 0 else -1
                if not free(place, walls):
                    place[axis] -= 1 if way > 0 else -1
                    sides.add(names[way > 0])
                    break
        t.case(f"move({box}, {dx}, {dy}, {walls})", move, (box, dx, dy, walls), (tuple(place), sides))


def _test_camera(t):
    for player, view, level, expected in (((500, 90), (400, 300), (2000, 600), (300, 0)), ((10, 590), (400, 300), (2000, 600), (0, 300)), ((1990, 300), (400, 300), (2000, 600), (1600, 150)), ((50, 50), (400, 300), (100, 600), (-150, 0)), ((50, 50), (400, 300), (1000, 200), (0, -50)),
                                          ((200, 150), (400, 300), (400, 300), (0, 0)), ((101, 77), (55, 33), (400, 300), (73.5, 60.5)), ((390, 40), (100, 100), (399, 90), (299, -5))):
        t.case(f"camera({player}, {view}, {level})", camera, (player, view, level), expected)


def _test_walls(t):
    for rows, size, expected in ((["#..#", "#..#", "####"], 10, [(0, 0, 10, 20), (30, 0, 10, 20), (0, 20, 40, 10)]), (["...", "..."], 5, []), ([], 5, []), (["###", "###", "###"], 4, [(0, 0, 12, 12)]), (["##.", ".##"], 1, [(0, 0, 2, 1), (1, 1, 2, 1)]), (["#.##", "#...", "...#"], 1, [(0, 0, 1, 2), (2, 0, 2, 1), (3, 2, 1, 1)]), (["##", ".#", "##"], 2, [(0, 0, 4, 2), (2, 2, 2, 2), (0, 4, 4, 2)]),
                                 (["#.#", "...", "#.#"], 3, [(0, 0, 3, 3), (6, 0, 3, 3), (0, 6, 3, 3), (6, 6, 3, 3)]), (["#oG", "###", "#E."], 7, [(0, 0, 7, 7), (0, 7, 21, 7), (0, 14, 7, 7)]), ([".##.#", ".##.#", ".####", "..#.#"], 1, [(1, 0, 2, 2), (4, 0, 1, 2), (1, 2, 4, 1), (2, 3, 1, 1), (4, 3, 1, 1)])):
        t.case(f"read_walls({rows}, {size})", read_walls, (rows, size), expected)
    level = ["#" * 48 if row > 7 else LEVEL[row] for row in range(10)]
    t.case("read_walls(the level of the game with a full floor, 40)", read_walls, (level, 40), [(520, 120, 120, 40), (1000, 160, 120, 40), (280, 200, 120, 40), (1480, 200, 160, 40), (760, 240, 80, 40), (1280, 240, 80, 40), (720, 280, 120, 40), (1200, 280, 160, 40), (0, 320, 1920, 80)])


def _test_steps(t):
    x = None
    for rows, goals, expected in ((["..#", ".#."], [(0, 0)], [[0, 1, x], [1, x, x]]), (["....."], [(0, 0), (0, 4)], [[0, 1, 2, 1, 0]]), (["...", ".#.", "..."], [(2, 1)], [[3, 4, 3], [2, x, 2], [1, 0, 1]]), (["."], [(0, 0)], [[0]]), (["..", ".."], [], [[x, x], [x, x]]), (["#.#", ".#.", "#.#"], [(1, 2)], [[x, x, x], [x, x, 0], [x, x, x]])):
        t.case(f"steps_to({rows}, {goals})", steps_to, (rows, goals), expected)
    rng = random.Random(3)
    rows = ["".join(rng.choice("...#") for _ in range(250)) for _ in range(250)]
    goals = [(r, c) for r in (20, 200) for c in (30, 31, 180) if rows[r][c] == "."]
    label = "a level with 250 x 250 tiles"
    got = t.call(label, steps_to, rows, goals)
    good = isinstance(got, list) and [len(row) for row in got] == [250] * 250
    t.ok(label, good, "expected 250 lists with 250 numbers")
    if t.problem:
        return
    for r in range(250):
        for c in range(250):
            near = [got[y][x] for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)) if 0 <= y < 250 and 0 <= x < 250 and got[y][x] is not None]
            right = None if rows[r][c] == "#" else 0 if (r, c) in goals else min(near) + 1 if near else None
            t.ok(label, got[r][c] == right, f"tile ({r}, {c}) has {got[r][c]}, but its neighbors have {near}, so it should be {right}")


def _test_guard(t):
    for notice, patience, seen, expected in ((2, 3, "10110000", "wwwcsssw"), (1, 1, "1010011", "cscswcc"), (3, 2, "1101110010111", "wwwwwcsscsccc"), (2, 2, "1100011", "wcsswwc"), (2, 2, "110000100", "wcsswwwww"), (4, 5, "111011110000010000001111", "wwwwwwwcssssscssssswwwwc"[:24]), (2, 4, "0000", "wwww")):
        names = {"w": "walk", "c": "chase", "s": "search"}
        t.current = f"guard = Guard({notice}, {patience}), then update with {', '.join(str(one == '1') for one in seen)}"
        guard, other = Guard(notice, patience), Guard(notice, patience)
        got = []
        for one in seen:
            got.append(guard.update(one == "1"))
            other.update(False)
        t.ok(t.current, got == [names[one] for one in expected], f"expected {', '.join(names[one] for one in expected)}, got {', '.join(map(str, got))}")
        t.ok(t.current, other.update(False) == "walk", "two guards must not share their state")


def _test_settle(t):
    for board, expected in ((["b..", "aaa", "bbc"], (["...", "b..", "bbc"], 3)), (["ab", "ba"], (["ab", "ba"], 0)), (["...", "..."], (["...", "..."], 0)), (["aaaa"], (["...."], 4)), (["a", "b", "b", "b", "c"], ([".", ".", ".", "a", "c"], 3)), (["a..", "a..", "aaa"], (["...", "...", "..."], 5)), (["bb..", "aab.", "aaab"], (["....", "bb..", "aabb"], 3)), (["cbc", "aaa", "aaa"], (["...", "...", "cbc"], 6)), (["b.c.", "bacb", "baab"], (["..c.", ".acb", ".aab"], 3)), (["bbbb", "cbac", "baac", "aaab", "aabb", "acba"], (["....", "....", "...c", "...c", "c..b", "bcba"], 19)), (["bcbbba", "aaabaa", "acaccc", "acbbca"], (["......", "......", "..aba.", "b.bbc."], 23)), (["babbaa", "bcbbbc", "acacaa", "abcabc", "ccabca", "cccbba", "bcabac"], ([".....a", ".....c", "....aa", "b...ac", "b...ba", "acbbca", "bbacbc"], 32)), (["cbac", "abbc", "ccbb", "cbca", "caba", "acbc", "acaa"], ([".bac", ".bbc", ".cbb", ".bca", ".aba", ".cbc", "ccaa"], 9)), (["ccaaca", "bbaacb", "cbcbaa", "bacaaa", "aacabb", "cbabcb"], (["......", "cc....", "bb....", "cb...a", "ba.a.b", "cb.b.b"], 48)), (["acca", "baba", "aacb", "ccac", "caab", "acab", "cccc"], (["....", "....", "a...", "b...", "a...", "ccba", "acca"], 33)), (["ccaaa", "bacbc", "bbbba", "cabac", "cacaa"], ([".....", "....c", "c..ba", "b.cac", "c.baa"], 22)), (["acabcc", "accaba", "bcacbc", "bbbbab", "abbacc", "cabacb"], (["......", "a.....", "a....c", "b...ca", "a...bc", "cbcacb"], 51))):
        t.case(f"settle({board})", settle, (board,), expected)


def _test_drop(t):
    for board, piece, right in ((["....", "#..#", "##.#"], ["##", ".#"], [["....", "....", "...."]]), (["....", "....", "...."], ["####"], [["....", "....", "...."]]), (["###.", "###.", "###.", "###."], ["####"], [["....", "....", "....", "...."]]), (["#..", "#..", "##."], ["##", "##"], [["...", "...", "##."]]), (["...", "##.", "##."], ["##", "##"], [None]), ([".#.", ".#."], ["##", "##"], [None]), (["#####", "#...#", "#...#"], ["###"], [None]), (["......", "......", ".#..#.", "##.##."], ["##.", ".##"], [[".#....", "##....", "##..#.", "##.##."], ["......", "...#..", ".####.", "#####."], ["....#.", "...##.", ".#.##.", "##.##."]]), (["....", "....", "....", "##.#", "###.", "###.", "#.##"], ["###", "..#"], [["....", "....", "....", "###.", "###.", "###.", "#.##"]]), (["......", "......", "......", "......", "......", "..#...", "..#..."], ["##.", ".##"], [["......", "......", "......", "......", ".#....", "###...", "#.#..."], ["......", "......", "......", "..#...", ".##...", ".##...", "..#..."], ["......", "......", "......", "......", "....#.", "..###.", "..##.."], ["......", "......", "......", "......", ".....#", "..#.##", "..#.#."], ["......", "......", "......", "......", "......", "..###.", "..#.##"]]), (["....", "....", "....", "....", "....", "#...", "###."], ["###", ".#."], [["....", "....", "....", "....", "....", "...#", "#.##"], ["....", "....", "....", "....", "....", "..#.", "###."]]), ([".....", ".....", ".....", ".....", "..#..", ".#...", ".##.."], ["###", ".#."], [[".....", ".....", ".#...", ".##..", ".##..", ".#...", ".##.."]]), (["......", "......", "......", "...#..", "#.##..", "#.####", "#.####"], ["###", ".#."], [["......", "..#...", "..##..", "..##..", "#.##..", "#.####", "#.####"]]), ([".....", ".....", ".....", ".#...", ".#.#.", ".#...", ".#.#."], ["##", "##"], [[".....", ".....", "..##.", ".###.", ".#.#.", ".#...", ".#.#."], [".....", ".....", "...##", ".#.##", ".#.#.", ".#...", ".#.#."]]), ([".....", ".....", ".....", "...#.", "...#.", "##.#.", "####."], ["##", ".#"], [[".....", ".....", ".....", ".#.#.", "##.#.", "##.#.", "####."], [".....", ".....", ".....", "#..#.", "##.#.", "##.#.", "####."], [".....", ".....", ".....", "...#.", ".###.", "####.", "####."]]), ([".....", ".....", ".....", ".....", "..#..", "..#.#", "###.#"], ["##", "##"], [[".....", ".....", ".....", ".....", "###..", "###.#", "###.#"]]), (["....", "....", "....", "....", "#...", "#...", "###."], ["###", "..#"], [["....", "....", "....", "....", "....", "....", "#..."]]), (["....", "....", "...#", "...#", ".#.#", ".#.#"], ["###", "..#"], [["....", "....", "...#", "##.#", "##.#", "##.#"]])):
        label = f"best_drop({board}, {piece})"
        got = t.call(label, best_drop, board, piece)
        t.ok(label, got in right, f"expected {right[0]}{' (or an equally good board)' if len(right) > 1 else ''}, got {got}")


if __name__ == "__main__":
    if "--play" in sys.argv:
        play()
        raise SystemExit
    _check_all("Topic 73", [
        (updates, _test_updates, (), ()),
        (jump, _test_jump, (), ()),
        (overlap, _test_overlap, (), ()),
        (move, _test_move, (), ()),
        (camera, _test_camera, (), ()),
        (read_walls, _test_walls, (), ()),
        (steps_to, _test_steps, (), ()),
        (Guard, _test_guard, (), ()),
        (settle, _test_settle, (), ()),
        (best_drop, _test_drop, (), ()),
    ])
