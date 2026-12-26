"""
Topic 65 - Computer Graphics Exercises (UNSOLVED)
Topik 65 - Latihan Grafika Komputer (BELUM DIKERJAKAN)
======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python graphics_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python graphics_exercises_solved.py --cube      a cube made of lines, in the terminal
       (Exercises 1, 5)
                    python graphics_exercises_solved.py --scene     a picture with shadows and mirrors, a few
                                                                    seconds (Exercises 7, 10)
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python graphics_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python graphics_exercises_solved.py --cube      kubus dari garis, di terminal (Soal 1, 5)
                     python graphics_exercises_solved.py --scene     gambar dengan bayangan dan cermin,
                                                                     beberapa detik (Soal 7, 10)

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as graphics_exercises_solved.py. / Simpan jawabanmu sebagai graphics_exercises_solved.py.
"""

import math
import random
import struct
import sys
import zlib
from fractions import Fraction


# Finished / Sudah jadi: arrows in space, tuples (x, y, z). / panah di ruang, tuple (x, y, z).
def plus(a, b):
    return a[0] + b[0], a[1] + b[1], a[2] + b[2]


def minus(a, b):
    return a[0] - b[0], a[1] - b[1], a[2] - b[2]


def times(number, a):
    return number * a[0], number * a[1], number * a[2]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def unit(a):
    """The same direction with the length 1. / Arah yang sama dengan panjang 1."""
    return times(1 / math.sqrt(dot(a, a)), a)


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def draw_line(start, end):
    """
    Exercise 1 / Soal 1: A line made of squares.
    EN: start and end are pixels, tuples (x, y) with whole numbers. Return a list with the pixels of the line
        between them, from start to end, both included. Go along the longer direction, exactly one pixel per
        step. The other coordinate is the whole number that is nearest to the real line (exactly in the
        middle: either one is fine).
    ID: start dan end adalah piksel, tuple (x, y) berisi bilangan bulat. Kembalikan list berisi piksel dari
        garis di antara keduanya, dari start sampai end, termasuk keduanya. Bergeraklah sepanjang arah yang
        lebih panjang, tepat satu piksel per langkah. Koordinat yang lain adalah bilangan bulat yang terdekat
        ke garis aslinya (tepat di tengah: yang mana pun boleh).
    Example / Contoh: draw_line((0, 0), (3, 1))   -> [(0, 0), (1, 0), (2, 1), (3, 1)]
    """
    pass


def curve_point(points, t):
    """
    Exercise 2 / Soal 2: How a font draws an S (Bezier curves).
    EN: points is a list of tuples (x, y), at least one. t goes from 0 (the first point) to 1 (the last one).
        To find the place on the curve: between every two neighbors, take the point that lies at the share t
        of the way. That gives one point less. Repeat until only one is left, and return it as a tuple.
    ID: points adalah list berisi tuple (x, y), minimal satu. t berjalan dari 0 (titik pertama) sampai 1
        (titik terakhir). Untuk menemukan tempat di kurvanya: di antara setiap dua tetangga, ambil titik yang
        berada di bagian t dari perjalanannya. Hasilnya berkurang satu titik. Ulangi sampai hanya tersisa
        satu, lalu kembalikan sebagai tuple.
    Example / Contoh: curve_point([(0, 0), (4, 8), (8, 0)], 0.5)
        -> (4.0, 4.0)   (first (2, 4) and (6, 4), then the middle)
    """
    pass


def is_inside(point, corners):
    """
    Exercise 3 / Soal 3: Did the mouse click on the shape?
    EN: corners is a list of tuples (x, y), the corners of a shape, one after the other (the last one is
        connected with the first). The shape can have dents. Return True if the point is inside, otherwise
        False. The trick: walk from the point to the right, forever, and count how many edges you cross. An
        odd number means inside. The point is never exactly on an edge.
    ID: corners adalah list berisi tuple (x, y), yaitu sudut-sudut sebuah bentuk secara berurutan (yang
        terakhir terhubung dengan yang pertama). Bentuknya boleh punya lekukan. Kembalikan True kalau titiknya
        di dalam, kalau tidak, False. Triknya: berjalan dari titik itu ke kanan, terus-menerus, dan hitung
        berapa sisi yang kamu lewati. Jumlah ganjil berarti di dalam. Titiknya tidak pernah tepat di sebuah
        sisi.
    Example / Contoh: is_inside((1, 1), [(0, 0), (4, 0), (0, 4)])   -> True        is_inside((3, 3), [(0, 0),
        (4, 0), (0, 4)])
        -> False
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def corner_weights(point, a, b, c):
    """
    Exercise 4 / Soal 4: A bit of every corner (barycentric coordinates).
    EN: All four are tuples (x, y); a, b and c are the corners of a triangle. Return three numbers (wa, wb,
        wc) with the sum 1, so that wa * a + wb * b + wc * c is exactly the point. Graphics cards do this for
        every pixel to mix the colors of the corners. If one of the numbers is negative, the point is outside.
        The three corners are never on one line.
    ID: Keempatnya adalah tuple (x, y); a, b, dan c adalah sudut segitiga. Kembalikan tiga angka (wa, wb, wc)
        yang jumlahnya 1, sehingga wa * a + wb * b + wc * c tepat sama dengan titiknya. Kartu grafis melakukan
        ini untuk setiap piksel untuk mencampur warna sudut-sudutnya. Kalau salah satu angkanya negatif,
        titiknya di luar. Ketiga sudutnya tidak pernah berada di satu garis.
    Example / Contoh: corner_weights((1, 1), (0, 0), (4, 0), (0, 4))   -> (0.5, 0.25, 0.25)
    The area helps / Luas membantu:   area(p, q, r) = (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] -
                                      p[1])      wa = area(point, b, c) / area(a, b, c)
    """
    pass


def combine(steps):
    """
    Exercise 5 / Soal 5: Many movements, one matrix.
    EN: steps is a list of movements that happen one after the other:
            ("move", dx, dy)      ->  [[1, 0, dx], [0, 1, dy], [0, 0, 1]]
            ("scale", sx, sy)     ->  [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]
            ("turn", degrees)     ->  [[cos, -sin, 0], [sin, cos, 0], [0, 0, 1]]
        Return ONE matrix (list of 3 lists) that does everything at once. A point (x, y) is used as the column
        (x, y, 1). So the matrix of the first movement is on the right in the product, the later ones come to
        the left of it. An empty list gives the matrix that changes nothing.
    ID: steps adalah list berisi gerakan yang terjadi satu per satu:
            ("move", dx, dy)      ->  [[1, 0, dx], [0, 1, dy], [0, 0, 1]]
            ("scale", sx, sy)     ->  [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]
            ("turn", degrees)     ->  [[cos, -sin, 0], [sin, cos, 0], [0, 0, 1]]
        Kembalikan SATU matriks (list berisi 3 list) yang melakukan semuanya sekaligus. Titik (x, y) dipakai
        sebagai kolom (x, y, 1). Jadi matriks gerakan pertama ada di kanan dalam perkaliannya, yang berikutnya
        datang di sebelah kirinya. List kosong menghasilkan matriks yang tidak mengubah apa-apa.
    Example / Contoh: combine([("move", 5, 0), ("scale", 2, 2)])   -> [[2, 0, 10], [0, 2, 0], [0, 0, 1]]
    """
    pass


def cut_line(start, end, width, height):
    """
    Exercise 6 / Soal 6: Only what fits on the screen (clipping).
    EN: The screen goes from (0, 0) to (width, height). start and end are tuples (x, y), they can be far
        outside. Return the part of the line that is on the screen as a tuple of two points, in the same
        direction, or None if nothing of it is visible. How: every point of the line is start + t * (end -
        start), with t from 0 to 1. Each of the four borders makes this range shorter: x >= 0, x <= width, y
        >= 0, y <= height. (A line that only touches the screen in one single point doesn't occur.)
    ID: Layarnya dari (0, 0) sampai (width, height). start dan end adalah tuple (x, y), dan bisa jauh di luar.
        Kembalikan bagian garis yang ada di layar sebagai tuple berisi dua titik, dengan arah yang sama, atau
        None kalau tidak ada yang terlihat. Caranya: setiap titik di garis adalah start + t * (end - start),
        dengan t dari 0 sampai 1. Masing-masing dari empat batas memperpendek rentang ini: x >= 0, x <= width,
        y >= 0, y <= height. (Garis yang hanya menyentuh layar di satu titik tidak akan muncul.)
    Example / Contoh: cut_line((-5, 5), (5, 5), 10, 10)   -> ((0.0, 5.0), (5.0, 5.0))
    """
    pass


def hit_ball(origin, direction, center, radius):
    """
    Exercise 7 / Soal 7: Does the ray hit the ball?
    EN: A ray starts at `origin` and flies in `direction` (length 1). Its places are origin + t * direction.
        Return the smallest t above 0.0001 where it hits the surface of the ball, or None if it doesn't. (The
        0.0001 is there because a ray that starts on the ball shouldn't hit the same place again. If the ray
        starts inside the ball, it hits it from the inside.) All points are tuples (x, y, z).
    ID: Sebuah sinar mulai di `origin` dan terbang ke arah `direction` (panjangnya 1). Tempatnya adalah origin
        + t * direction. Kembalikan t terkecil di atas 0.0001 di mana sinar itu mengenai permukaan bola, atau
        None kalau tidak kena. (0.0001 ada karena sinar yang mulai di bola tidak boleh mengenai tempat yang
        sama lagi. Kalau sinarnya mulai di dalam bola, ia mengenai dari dalam.) Semua titik adalah tuple (x,
        y, z).
    Example / Contoh: hit_ball((0, 0, 0), (0, 0, 1), (0, 0, 5), 2)   -> 3.0
    The equation / Persamaannya:   t * t + 2 * b * t + c = 0   with / dengan   away = minus(origin, center),
                                   b = dot(away, direction),   c = dot(away, away) - radius ** 2
    """
    pass


def to_screen(point, width, height, angle):
    """
    Exercise 8 / Soal 8: Far things are small (perspective).
    EN: The camera is at (0, 0, 0) and looks along z; x goes to the right, y goes up. point is a tuple (x, y,
        z). The picture has width x height pixels, (0, 0) is at the TOP left, and the camera looks at the
        middle of the picture. angle says in degrees how much the camera sees from the left edge to the right
        edge. Return the place in the picture as a tuple of two floats (it can be outside), or None if the
        point isn't in front of the camera (z <= 0).
    ID: Kameranya di (0, 0, 0) dan melihat sepanjang z; x ke kanan, y ke atas. point adalah tuple (x, y, z).
        Gambarnya berukuran width x height piksel, (0, 0) ada di KIRI ATAS, dan kameranya melihat ke tengah
        gambar. angle mengatakan dalam derajat seberapa lebar pandangan kamera dari tepi kiri sampai tepi
        kanan. Kembalikan tempatnya di gambar sebagai tuple berisi dua float (boleh di luar), atau None kalau
        titiknya tidak di depan kamera (z <= 0).
    Example / Contoh: to_screen((1, 1, 2), 200, 100, 90)
        -> (150.0, 0.0)   (at z = 2, a camera with 90 degrees sees x from -2 to 2)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def paint(triangles, width, height):
    """
    Exercise 9 / Soal 9 (Challenge): What is in front? (z-buffer)
    EN: triangles is a list of tuples (a, b, c, sign). a, b and c are corners (x, y, z): x and y are places in
        the picture, z is how far away this corner is. Return the picture as a list of `height` strings with
        `width` characters. For the pixel in column x and row y, look at its middle (x + 0.5, y + 0.5): of all
        triangles that cover it, the nearest one (smallest z at this place) gives its sign. No triangle: ".".
        Use Exercise 4 to find z in the middle of a triangle. The triangles can cut through each other, so
        sorting them is not enough. No middle is ever exactly on an edge, and never two triangles are equally
        near.
    ID: triangles adalah list berisi tuple (a, b, c, sign). a, b, dan c adalah sudut (x, y, z): x dan y adalah
        tempat di gambar, z adalah seberapa jauh sudut ini. Kembalikan gambarnya sebagai list berisi `height`
        string dengan `width` karakter. Untuk piksel di kolom x dan baris y, lihat tengahnya (x + 0.5, y +
        0.5): dari semua segitiga yang menutupinya, yang terdekat (z terkecil di tempat ini) memberi tandanya.
        Tidak ada segitiga: ".". Pakai Soal 4 untuk menemukan z di tengah sebuah segitiga. Segitiganya bisa
        saling menembus, jadi mengurutkannya saja tidak cukup. Tidak ada titik tengah yang tepat di sebuah
        sisi, dan tidak pernah ada dua segitiga yang sama dekatnya.
    """
    pass


def sky(direction):
    """Finished / Sudah jadi: the color of the sky in this direction. / warna langit ke arah ini."""
    share = (direction[1] + 1) / 2
    return plus(times(1 - share, (1, 1, 1)), times(share, (0.4, 0.6, 1)))


def trace(origin, direction, balls, light, bounces):
    """
    Exercise 10 / Soal 10 (Challenge): Follow the light (ray tracing).
    EN: Return the color that you see from `origin` in `direction` (length 1), a tuple (red, green, blue) with
        numbers from 0 to 1. balls is a list of tuples (center, radius, color, mirror), light is the place of
        a lamp.
            1. Find the ball that is hit first (Exercise 7). None? Return sky(direction).
            2. place = where the ray hits. normal = unit(place - center), the direction straight out of the ball.
            3. to_light = unit(light - place). The brightness is 0.1 + 0.9 * dot(normal, to_light). It is only
               0.1 if this dot product is negative, or if a ball is between the place and the lamp (a ray from
               the place in the direction to_light hits a ball before it reaches the lamp).
            4. own = brightness * color. If mirror is 0 or bounces is 0, return it.
            5. Otherwise follow the mirrored ray: it begins at place, in the direction  direction - 2 *
               dot(direction, normal) * normal, with bounces - 1. Return (1 - mirror) * own + mirror * (the
               color it sees).
    ID: Kembalikan warna yang kamu lihat dari `origin` ke arah `direction` (panjangnya 1), tuple (merah,
        hijau, biru) berisi angka 0 sampai 1. balls adalah list berisi tuple (center, radius, color, mirror),
        light adalah tempat sebuah lampu.
            1. Cari bola yang pertama kena (Soal 7). Tidak ada? Kembalikan sky(direction).
            2. place = tempat sinarnya kena. normal = unit(place - center), arah lurus keluar dari bola.
            3. to_light = unit(light - place). Terangnya 0.1 + 0.9 * dot(normal, to_light). Hanya 0.1 kalau
               hasil dot ini negatif, atau kalau ada bola di antara tempat itu dan lampunya (sinar dari place
               ke arah to_light mengenai sebuah bola sebelum sampai ke lampu).
            4. own = terang * color. Kalau mirror 0 atau bounces 0, kembalikan itu.
            5. Kalau tidak, ikuti sinar pantulannya: mulai di place, ke arah  direction - 2 * dot(direction,
               normal) * normal, dengan bounces - 1. Kembalikan (1 - mirror) * own + mirror * (warna yang
               dilihatnya).
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def save_png(name, rows):
    """rows: list of rows, each a list of colors (red, green, blue) from 0 to 1."""
    def part(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    data = b"".join(b"\0" + bytes(round(255 * min(1, max(0, value)) ** 0.6) for color in row for value in color) for row in rows)
    with open(name, "wb") as file:
        file.write(b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", len(rows[0]), len(rows), 8, 2, 0, 0, 0)) + part(b"IDAT", zlib.compress(data)) + part(b"IEND", b""))


def show_cube():
    screen = [[" "] * 76 for _ in range(28)]
    turn = combine([("turn", 35)])
    corners = {}
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1):
                a, b, _ = (sum(row[k] * (x, z, 1)[k] for k in range(3)) for row in turn)
                corners[x, y, z] = to_screen((a, y - 1.6, b + 6), 76, 0, 45)
    for one in corners:
        for other in corners:
            if one < other and sum(p != q for p, q in zip(one, other)) == 1:
                (a, b), (c, d) = corners[one], corners[other]
                for x, y in draw_line((round(a), round(b / 2)), (round(c), round(d / 2))):
                    if 0 <= x < 76 and 0 <= y < 28:
                        screen[y][x] = "#"
    print("\n".join("".join(row).rstrip() for row in screen[3:]))


def show_scene():
    balls = [((0, -1000, 0), 1000, (0.55, 0.65, 0.5), 0.1), ((0, 1, 6), 1, (0.9, 0.25, 0.2), 0.25), ((-2.2, 0.8, 6.8), 0.8, (0.95, 0.95, 0.95), 0.8), ((2.1, 0.7, 5.6), 0.7, (0.2, 0.4, 0.9), 0.15), ((0.9, 0.3, 4.4), 0.3, (0.95, 0.8, 0.2), 0), ((-0.9, 0.35, 4.6), 0.35, (0.3, 0.75, 0.45), 0.3)]
    width, height, eye, rows = 400, 240, (0, 1.4, 0), []
    zoom = width / 2 / math.tan(math.radians(30))
    for y in range(height):
        rows.append([trace(eye, unit((x + 0.5 - width / 2, height / 2 - y - 0.5, zoom)), balls, (-5, 8, 1), 3) for x in range(width)])
    save_png("output_scene.png", rows)
    print("Written / Ditulis: output_scene.png")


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


def _test_line(t):
    rng = random.Random(1)
    cases = [((0, 0), (3, 1)), ((2, 2), (2, 2)), ((0, 0), (4, 4)), ((5, 1), (0, 1)), ((3, 9), (3, 2)), ((0, 0), (2, 7)), ((0, 0), (-7, 3)), ((4, -1), (-1, -9)), ((0, 0), (1, 2))]
    for start, end in cases + [((rng.randrange(-20, 20), rng.randrange(-20, 20)), (rng.randrange(-20, 20), rng.randrange(-20, 20))) for _ in range(12)]:
        label = f"draw_line({start}, {end})"
        got = t.call(label, draw_line, start, end)
        long = 0 if abs(end[0] - start[0]) >= abs(end[1] - start[1]) else 1
        steps, sign = abs(end[long] - start[long]), 1 if end[long] > start[long] else -1
        t.ok(label, isinstance(got, list) and len(got) == steps + 1, f"expected a list with {steps + 1} pixels, got {got!r}")
        if t.problem:
            return
        for step, pixel in enumerate(got):
            t.ok(label, isinstance(pixel, tuple) and len(pixel) == 2 and all(isinstance(value, int) for value in pixel), f"every pixel should be a tuple with two whole numbers, got {pixel!r}")
            if t.problem:
                return
            real = Fraction(start[1 - long]) + Fraction((end[1 - long] - start[1 - long]) * step, max(1, steps))
            t.ok(label, pixel[long] == start[long] + sign * step, f"pixel number {step} should have the {'xy'[long]} {start[long] + sign * step}, got {pixel}")
            t.ok(label, abs(pixel[1 - long] - real) <= Fraction(1, 2), f"at {'xy'[long]} = {pixel[long]} the real line is at {'yx'[long]} = {float(real):.3f}, but got {pixel}")


def _test_curve(t):
    rng = random.Random(2)
    cases = [([(0, 0), (4, 8), (8, 0)], 0.5), ([(3, 5)], 0.7), ([(0, 0), (10, 20)], 0.25), ([(0, 0), (0, 9), (9, 9), (9, 0)], 0), ([(0, 0), (0, 9), (9, 9), (9, 0)], 1), ([(0, 0), (0, 9), (9, 9), (9, 0)], 0.3)]
    for points, share in cases + [([(rng.randrange(20), rng.randrange(20)) for _ in range(count)], 0.35) for count in (4, 5, 6)]:
        n = len(points) - 1
        parts = [math.comb(n, k) * share ** k * (1 - share) ** (n - k) for k in range(n + 1)]
        t.case(f"curve_point({points}, {share})", curve_point, (points, share), tuple(sum(part * point[axis] for part, point in zip(parts, points)) for axis in (0, 1)))


def _test_inside(t):
    rng = random.Random(3)
    shapes = [[(0, 0), (4, 0), (0, 4)], [(0, 0), (8, 0), (8, 8), (4, 2), (0, 8)], [(1, 1), (1, 7), (7, 7), (7, 5), (3, 5), (3, 3), (7, 3), (7, 1)], [(4, 0), (8, 4), (4, 8), (0, 4)]]
    for corners in shapes + [shape[::-1] for shape in shapes[1:3]]:
        for point in [(1.2, 1.5), (3.3, 3.1), (4.1, 4)] + [(rng.randrange(9) + 0.37, rng.randrange(9) + 0.41) for _ in range(14)] + [(-3, 4), (9.5, 4)]:
            around = 0
            for a, b in zip(corners, corners[1:] + corners[:1]):
                turn = math.atan2(b[1] - point[1], b[0] - point[0]) - math.atan2(a[1] - point[1], a[0] - point[0])
                around += (turn + math.pi) % (2 * math.pi) - math.pi
            t.case(f"is_inside({point}, {corners})", is_inside, (point, corners), abs(around) > 3)


def _test_weights(t):
    rng = random.Random(4)
    cases = [((1, 1), (0, 0), (4, 0), (0, 4)), ((0, 0), (0, 0), (4, 0), (0, 4)), ((5, 5), (0, 0), (4, 0), (0, 4)), ((1, 1), (0, 0), (0, 4), (4, 0))]
    while len(cases) < 12:
        a, b, c, p = ((rng.randrange(-9, 9), rng.randrange(-9, 9)) for _ in range(4))
        if (b[0] - a[0]) * (c[1] - a[1]) != (c[0] - a[0]) * (b[1] - a[1]):
            cases.append((p, a, b, c))
    for p, a, b, c in cases:
        label = f"corner_weights({p}, {a}, {b}, {c})"
        got = t.call(label, corner_weights, p, a, b, c)
        t.ok(label, isinstance(got, (tuple, list)) and len(got) == 3, f"expected three numbers, got {got!r}")
        if t.problem:
            return
        place = tuple(got[0] * a[axis] + got[1] * b[axis] + got[2] * c[axis] for axis in (0, 1))
        t.ok(label, abs(sum(got) - 1) < 1e-6, f"the sum should be 1, but {got} has the sum {sum(got)}")
        t.ok(label, math.dist(place, p) < 1e-6, f"with the weights {got} you get the point {place}, not {p}")


def _test_combine(t):
    rng = random.Random(5)
    cases = [[("move", 5, 0), ("scale", 2, 2)], [("scale", 2, 2), ("move", 5, 0)], [], [("turn", 90)], [("move", -3, -4), ("turn", 90), ("move", 3, 4)], [("scale", 2, 3)], [("turn", 30), ("scale", 1, 2)]]
    kinds = (lambda: ("move", rng.randrange(-5, 6), rng.randrange(-5, 6)), lambda: ("scale", rng.randrange(1, 4), rng.randrange(1, 4)), lambda: ("turn", rng.randrange(-180, 180)))
    for steps in cases + [[rng.choice(kinds)() for _ in range(count)] for count in (3, 4, 5)]:
        places = []
        for number in (0, 1, 1j):
            for step in steps:
                if step[0] == "move":
                    number += complex(step[1], step[2])
                elif step[0] == "scale":
                    number = complex(number.real * step[1], number.imag * step[2])
                else:
                    number *= math.e ** (1j * math.radians(step[1]))
            places.append(number)
        zero, x, y = places[0], places[1] - places[0], places[2] - places[0]
        t.case(f"combine({steps})", combine, (steps,), [[x.real, y.real, zero.real], [x.imag, y.imag, zero.imag], [0, 0, 1]])


def _test_cut(t):
    rng = random.Random(6)
    cases = [((-5, 5), (5, 5), 10, 10), ((1, 1), (9, 3), 10, 10), ((-5, 5), (15, 5), 10, 10), ((5, 15), (5, -5), 10, 10), ((-5, 20), (20, 20), 10, 10), ((-9, 5), (5, 25), 10, 10), ((12, 3), (12, 9), 10, 10), ((-4, 2), (-1, 7), 10, 10), ((3, -6), (3, 40), 10, 20), ((2, 12), (5, 30), 10, 10), ((-6, -4), (30, 20), 20, 10), ((0, -5), (0, 5), 10, 10), ((-3, 10), (4, 10), 10, 10)]
    while len(cases) < 40:
        cases.append(((rng.randrange(-15, 25), rng.randrange(-15, 25)), (rng.randrange(-15, 25), rng.randrange(-15, 25)), 11, 7))
    for start, end, width, height in cases:
        (a, b), (c, d) = start, end
        shares = [Fraction(0), Fraction(1)] + [Fraction(edge - low, high - low) for low, high, edge in ((a, c, 0), (a, c, width), (b, d, 0), (b, d, height)) if low != high]
        good = sorted({share for share in shares if 0 <= share <= 1 and 0 <= a + share * (c - a) <= width and 0 <= b + share * (d - b) <= height})
        if len(good) == 1:
            continue
        expected = tuple((float(a + share * (c - a)), float(b + share * (d - b))) for share in (good[0], good[-1])) if good else None
        label = f"cut_line({start}, {end}, {width}, {height})"
        if expected is None:
            got = t.call(label, cut_line, start, end, width, height)
            t.ok(label, got is None, f"nothing of the line is on the screen, expected None, got {got!r}")
        else:
            t.case(label, cut_line, (start, end, width, height), expected)


def _first_hit(origin, direction, center, radius):
    """With the nearest point of the ray to the center, no equation."""
    way = minus(center, origin)
    middle = dot(way, direction)
    miss = dot(way, way) - middle ** 2
    if miss > radius ** 2:
        return None
    half = (radius ** 2 - miss) ** 0.5
    return middle - half if middle - half > 0.0001 else middle + half if middle + half > 0.0001 else None


def _test_hit(t):
    rng = random.Random(7)
    cases = [((0, 0, 0), (0, 0, 1), (0, 0, 5), 2), ((0, 0, 0), (0, 0, 1), (0, 0, -5), 2), ((0, 0, 0), (0, 0, 1), (3, 0, 5), 2), ((0, 0, 0), (0, 0, 1), (0, 0, 1), 4), ((0, 0, 2), (0, 0, 1), (0, 0, 4), 2), ((0, 0, 2), (0, 0, -1), (0, 0, 4), 2), ((1, 2, 3), (1, 0, 0), (7, 2.5, 3.5), 1)]
    for _ in range(12):
        cases.append((tuple(rng.randrange(-4, 5) for _ in range(3)), unit((rng.random() - 0.5, rng.random() - 0.5, rng.random() + 0.1)), (rng.randrange(-3, 4), rng.randrange(-3, 4), rng.randrange(2, 9)), rng.randrange(2, 5)))
    for case in cases:
        label = f"hit_ball{case}"
        got, expected = t.call(label, hit_ball, *case), _first_hit(*case)
        if expected is None:
            t.ok(label, got is None, f"the ray doesn't hit the ball, expected None, got {got!r}")
        else:
            t.ok(label, isinstance(got, (int, float)) and abs(got - expected) < 1e-6, f"expected {expected}, got {got!r}")


def _test_screen(t):
    rng = random.Random(8)
    cases = [((1, 1, 2), 200, 100, 90), ((0, 0, 7), 320, 200, 60), ((1, 1, 0), 200, 100, 90), ((1, 1, -2), 200, 100, 90), ((-3, -1, 3), 200, 100, 90), ((0.1, 0.2, 0.5), 200, 100, 90)]
    cases += [((rng.randrange(-5, 6), rng.randrange(-5, 6), rng.randrange(1, 9)), 300, 200, rng.randrange(20, 140)) for _ in range(6)]
    for point, width, height, angle in cases:
        label = f"to_screen({point}, {width}, {height}, {angle})"
        if point[2] <= 0:
            got = t.call(label, to_screen, point, width, height, angle)
            t.ok(label, got is None, f"the point isn't in front of the camera, expected None, got {got!r}")
            continue
        half = point[2] * math.sin(angle * math.pi / 360) / math.cos(angle * math.pi / 360)
        t.case(label, to_screen, (point, width, height, angle), ((point[0] / half + 1) * width / 2, height / 2 - point[1] / half * width / 2))


def _test_paint(t):
    rng = random.Random(9)
    cases = [([((0, 0, 5), (9, 0, 5), (0, 9, 5), "a")], 8, 6), ([], 4, 2), ([((0, 0, 5), (9, 0, 5), (0, 9.2, 5), "a"), ((0, 0, 3), (5, 0, 3), (0, 5.1, 3), "b")], 9, 7), ([((0, 0, 3), (5, 0, 3), (0, 5.1, 3), "b"), ((0, 0, 5), (9, 0, 5), (0, 9.2, 5), "a")], 9, 7), ([((0, 0, 1), (12, 0, 9), (0, 12.1, 1), "a"), ((0, 0, 7), (12, 0, 2), (0, 12.1, 7), "b")], 10, 8), ([((2, 1, 4), (3, 9.1, 4), (9, 3, 4), "x"), ((9, 3, 2), (3, 9.1, 9), (8, 8, 3), "y")], 10, 9)]
    for _ in range(5):
        cases.append(([tuple((rng.randrange(12) + rng.random(), rng.randrange(9) + rng.random(), rng.randrange(1, 20) + rng.random()) for _ in range(3)) + (sign,) for sign in "abcd"], 12, 9))
    for triangles, width, height in cases:
        picture = []
        for y in range(height):
            row = ""
            for x in range(width):
                seen = [(1e9, ".")]
                for a, b, c, sign in triangles:
                    ux, uy, uz, vx, vy, vz = b[0] - a[0], b[1] - a[1], b[2] - a[2], c[0] - a[0], c[1] - a[1], c[2] - a[2]
                    px, py, whole = x + 0.5 - a[0], y + 0.5 - a[1], ux * vy - vx * uy
                    p, q = (px * vy - vx * py) / whole, (ux * py - px * uy) / whole
                    if p >= 0 and q >= 0 and p + q <= 1:
                        seen.append((a[2] + p * uz + q * vz, sign))
                row += min(seen)[1]
            picture.append(row)
        t.case(f"paint({triangles}, {width}, {height})", paint, (triangles, width, height), picture)


def _test_trace(t):
    def follow(origin, direction, balls, light, bounces):
        near = min(((_first_hit(origin, direction, ball[0], ball[1]) or 1e9, k) for k, ball in enumerate(balls)), default=(1e9, 0))
        if near[0] == 1e9:
            return sky(direction)
        center, radius, color, mirror = balls[near[1]]
        place = tuple(o + near[0] * d for o, d in zip(origin, direction))
        normal = tuple((p - c) / radius for p, c in zip(place, center))
        side = dot(normal, minus(place, origin))
        far = math.dist(light, place)
        lamp = tuple((l - p) / far for l, p in zip(light, place))
        power = max(0, sum(n * l for n, l in zip(normal, lamp)))
        if any((_first_hit(place, lamp, ball[0], ball[1]) or 1e9) < far for ball in balls):
            power = 0
        own = [(0.1 + 0.9 * power) * value for value in color]
        if mirror and bounces:
            other = follow(place, unit(tuple(p - o - 2 * side * n for p, o, n in zip(place, origin, normal))), balls, light, bounces - 1)
            own = [(1 - mirror) * a + mirror * b for a, b in zip(own, other)]
        return tuple(own)
    red, blue, floor = ((0, 0, 5), 1, (1, 0.2, 0.1), 0), ((1.5, 2, 4), 0.8, (0.1, 0.2, 1), 0), ((0, -101, 5), 100, (0.5, 0.6, 0.5), 0)
    glass = ((0, 0, 5), 1, (0.9, 0.9, 0.9), 0.7)
    second = ((2.4, 0, 5), 1, (0.9, 0.8, 0.2), 0.5)
    ahead, rng = (0, 0, 1), random.Random(10)
    for words, balls, light, bounces, directions in (
            ("no ball", [], (0, 5, 0), 2, [ahead, (0, 1, 0), (0, -1, 0)]),
            ("one ball, no mirror", [red], (0, 5, 0), 2, [ahead, unit((0.1, 0.1, 1)), unit((0, -0.15, 1)), (1, 0, 0)]),
            ("the lamp is behind the ball", [red], (0, 0, 20), 2, [ahead]),
            ("the second ball makes a shadow", [red, blue], (3, 4, 3), 0, [ahead, unit((0.05, 0.1, 1)), unit((0.1, 0.12, 1))]),
            ("the lamp is between two balls", [red, ((0, 6, 0), 1, (1, 1, 1), 0)], (0, 2, 3), 0, [ahead, unit((0, 0.1, 1))]),
            ("the far ball comes first in the list", [((0, 0, 9), 3, (0, 1, 0), 0), red], (0, 5, 0), 1, [ahead, unit((0.25, 0, 1))]),
            ("a mirror", [glass, floor], (0, 5, 0), 1, [ahead, unit((0, -0.12, 1)), unit((0.1, -0.1, 1))]),
            ("a mirror, but no bounces left", [glass, floor], (0, 5, 0), 0, [unit((0, -0.12, 1))]),
            ("two mirrors, one in front and one behind", [((0, 0, 5), 1, (1, 0, 0), 0.5), ((0, 0, -5), 1, (0, 0, 1), 0.8)], (3, 1, 0), 3, [ahead, (0, 0, -1)]),
            ("two mirrors", [glass, second, floor], (0, 5, 0), 4, [unit((0.17, 0, 1)), unit((0.19, -0.02, 1)), unit((0.3, 0, 1))]),
            ("many balls", [((rng.uniform(-3, 3), rng.uniform(-1, 2), rng.uniform(4, 9)), rng.uniform(0.4, 1), (rng.random(), rng.random(), rng.random()), rng.choice((0, 0.4, 0.8))) for _ in range(7)] + [floor], (-4, 6, 0), 3, [unit((rng.uniform(-0.5, 0.5), rng.uniform(-0.3, 0.3), 1)) for _ in range(60)])):
        for direction in directions:
            t.case(f"trace((0, 0, 0), {tuple(round(value, 3) for value in direction)}, balls, {light}, {bounces}) [{words}: balls = {balls if len(balls) < 4 else '8 balls'}]", trace, ((0, 0, 0), direction, balls, light, bounces), follow((0, 0, 0), direction, balls, light, bounces))


if __name__ == "__main__":
    if "--cube" in sys.argv:
        show_cube()
        raise SystemExit
    if "--scene" in sys.argv:
        show_scene()
        raise SystemExit
    _check_all("Topic 65", [
        (draw_line, _test_line, (), ()),
        (curve_point, _test_curve, (), ()),
        (is_inside, _test_inside, (), ()),
        (corner_weights, _test_weights, (), ()),
        (combine, _test_combine, (), ()),
        (cut_line, _test_cut, (), ()),
        (hit_ball, _test_hit, (), ()),
        (to_screen, _test_screen, (), ()),
        (paint, _test_paint, ("corner_weights",), ()),
        (trace, _test_trace, ("hit_ball",), ()),
    ])
