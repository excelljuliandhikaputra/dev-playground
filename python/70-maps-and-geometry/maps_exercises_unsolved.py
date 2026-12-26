"""
Topic 70 - Maps and Geometry Exercises (UNSOLVED)
Topik 70 - Latihan Peta dan Geometri (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python maps_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python maps_exercises_solved.py --map
       It draws a small town with your functions (Exercises 5, 6, 8, 10) into output_map.html.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python maps_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python maps_exercises_solved.py --map
       Ini menggambar kota kecil dengan fungsimu (Soal 5, 6, 8, 10) ke output_map.html.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.
    - Decimal numbers may be off by a tiny bit. / Angka desimal boleh meleset sedikit sekali.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as maps_exercises_solved.py. / Simpan jawabanmu sebagai maps_exercises_solved.py.
"""

import itertools
import math
import random
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def distance(a, b):
    """
    Exercise 1 / Soal 1: How far is it on a round world? (haversine)
    EN: a and b are places on the Earth, tuples (latitude, longitude) in degrees. Return the shortest way over
        the ground in km. The Earth is a ball with a radius of 6371 km:
            h = sin(half the difference of the latitudes) ** 2 + cos(latitude of a) * cos(latitude of b) *
            sin(half the difference of the longitudes) ** 2
            distance = 2 * 6371 * asin(square root of h)
        math.sin and math.cos want radians, not degrees.
    ID: a dan b adalah tempat di Bumi, yaitu tuple (latitude, longitude) dalam derajat. Kembalikan jarak
        terpendek di permukaan dalam km. Bumi adalah bola dengan jari-jari 6371 km:
            h = sin(setengah selisih latitude) ** 2 + cos(latitude a) * cos(latitude b) * sin(setengah selisih
            longitude) ** 2
            jarak = 2 * 6371 * asin(akar dari h)
        math.sin dan math.cos butuh radian, bukan derajat.
    Example / Contoh: distance((-7.2575, 112.7521), (-6.2088, 106.8456))   -> about 662   (Surabaya - Jakarta)
    """
    pass


def area(corners):
    """
    Exercise 2 / Soal 2: How big is this field? (shoelace formula)
    EN: corners is a list of (x, y) in meters, one after the other around a field, with or against the clock.
        Return its area in square meters, never negative. For every side from (x1, y1) to (x2, y2), add x1 *
        y2 - x2 * y1. The last corner is connected with the first one. The area is half of the sum, without
        the sign.
    ID: corners adalah list berisi (x, y) dalam meter, berurutan mengelilingi sebuah lahan, searah atau
        berlawanan jarum jam. Kembalikan luasnya dalam meter persegi, tidak pernah negatif. Untuk setiap sisi
        dari (x1, y1) ke (x2, y2), tambahkan x1 * y2 - x2 * y1. Sudut terakhir terhubung dengan yang pertama.
        Luasnya adalah setengah dari jumlahnya, tanpa tandanya.
    Example / Contoh: area([(0, 0), (4, 0), (4, 3)])   -> 6.0
    """
    pass


def tile(lat, lon, zoom):
    """
    Exercise 3 / Soal 3: Which picture does the map app load? (map tiles)
    EN: Online maps are cut into square pictures. At zoom 0, the whole world is one picture; with every zoom
        step, each picture is cut into 2 x 2. Return the tuple (column, row) of the picture that shows this
        place:
            column = (lon + 180) / 360 * 2 ** zoom
            row = (1 - asinh(tan(lat)) / pi) / 2 * 2 ** zoom
        Both are rounded down (int), and lat has to be in radians for tan. A place at the very edge (like lon
        180) belongs to the last picture, not to one that doesn't exist: the largest number is 2 ** zoom - 1,
        the smallest 0.
    ID: Peta online dipotong menjadi gambar-gambar persegi. Di zoom 0, seluruh dunia adalah satu gambar; di
        setiap langkah zoom, setiap gambar dipotong menjadi 2 x 2. Kembalikan tuple (kolom, baris) dari gambar
        yang menampilkan tempat ini:
            kolom = (lon + 180) / 360 * 2 ** zoom
            baris = (1 - asinh(tan(lat)) / pi) / 2 * 2 ** zoom
        Keduanya dibulatkan ke bawah (int), dan lat harus dalam radian untuk tan. Tempat di tepi paling ujung
        (misalnya lon 180) masuk ke gambar terakhir, bukan ke gambar yang tidak ada: angka terbesarnya 2 **
        zoom - 1, terkecilnya 0.
    Example / Contoh: tile(-7.2575, 112.7521, 10)   -> (832, 532)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def geohash(lat, lon, length):
    """
    Exercise 4 / Soal 4: A place as a short word (geohash).
    EN: Cut the world in half again and again. Begin with longitude from -180 to 180 and latitude from -90 to
        90. Take turns, longitude first: is the value in the upper half (at least the middle)? Then write down
        a 1 and keep the upper half, else a 0 and keep the lower half. 5 of these bits together are a number
        from 0 to 31, the first bit is worth 16, and the number is a letter of ALPHABET. Return the text with
        `length` letters. Places close to each other mostly begin with the same letters, so a database can
        find them with a normal index.
    ID: Belah dunia menjadi dua berulang kali. Mulai dengan longitude dari -180 sampai 180 dan latitude dari
        -90 sampai 90. Bergantian, longitude dulu: apakah nilainya ada di setengah atas (minimal sama dengan
        tengahnya)? Maka tulis 1 dan simpan setengah atas, kalau tidak, 0 dan simpan setengah bawah. 5 bit
        seperti ini menjadi angka dari 0 sampai 31, bit pertama bernilai 16, dan angkanya adalah sebuah huruf
        di ALPHABET. Kembalikan teks dengan `length` huruf. Tempat yang berdekatan biasanya diawali huruf yang
        sama, jadi database bisa menemukannya dengan index biasa.
    Example / Contoh: geohash(57.64911, 10.40744, 6)   -> "u4pruy"
    """
    pass


ALPHABET = "0123456789bcdefghjkmnpqrstuvwxyz"


def nearest_spot(point, roads):
    """
    Exercise 5 / Soal 5: The blue dot has to be on a road (map matching).
    EN: point is (x, y) in meters. roads is a dict: name -> list of points (x, y); the road goes straight from
        each one to the next. Return a tuple (name, spot, meters): the spot (x, y) on any road that is the
        closest to point, the name of this road, and how far away it is. The closest spot on a piece from a to
        b: how far along the piece is it, as a share from 0 to 1? That is
            ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / (length of the piece squared)
        A share below 0 means a, above 1 means b. There is never a tie between two roads, and no piece has the
        length 0.
    ID: point adalah (x, y) dalam meter. roads adalah dict: name -> list berisi titik (x, y); jalannya lurus
        dari satu titik ke titik berikutnya. Kembalikan tuple (name, spot, meters): titik (x, y) di jalan mana
        pun yang terdekat dengan point, nama jalannya, dan seberapa jauh. Titik terdekat pada satu potongan
        dari a ke b: seberapa jauh di sepanjang potongan itu, sebagai bagian dari 0 sampai 1? Yaitu
            ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / (panjang potongan kuadrat)
        Bagian di bawah 0 berarti a, di atas 1 berarti b. Tidak pernah ada seri antara dua jalan, dan tidak
        ada potongan dengan panjang 0.
    Example / Contoh: nearest_spot((3, 4), {"A": [(0, 0), (10, 0)]})   -> ("A", (3.0, 0.0), 4.0)
    """
    pass


def fence(points):
    """
    Exercise 6 / Soal 6: The shortest fence around all trees (convex hull).
    EN: points is a list of (x, y) with whole numbers; the same point can come twice. Return the corners of
        the smallest shape without dents that has all points inside or on its edge: begin with the smallest
        point (smallest x, then smallest y) and go counterclockwise. A point in the middle of a straight side
        isn't a corner. If all points are the same, return only this one; if all are on one line, return only
        the two ends. There can be 100000 points. The way to do it: sort them and go from left to right. For
        every new point: as long as the last two corners and the new point don't turn left, throw the last
        corner away. This gives the lower half. Then go back from right to left for the upper half.
    ID: points adalah list berisi (x, y) dengan bilangan bulat; titik yang sama bisa muncul dua kali.
        Kembalikan sudut-sudut bentuk terkecil tanpa lekukan yang memuat semua titik di dalam atau di sisinya:
        mulai dari titik terkecil (x terkecil, lalu y terkecil) dan jalan berlawanan arah jarum jam. Titik di
        tengah sisi yang lurus bukan sudut. Kalau semua titiknya sama, kembalikan hanya yang satu itu; kalau
        semuanya di satu garis, kembalikan hanya kedua ujungnya. Bisa ada 100000 titik. Caranya: urutkan, lalu
        jalan dari kiri ke kanan. Untuk setiap titik baru: selama dua sudut terakhir dan titik baru itu tidak
        belok ke kiri, buang sudut terakhir. Ini memberi setengah bagian bawah. Lalu kembali dari kanan ke
        kiri untuk setengah bagian atas.
    Example / Contoh: fence([(0, 0), (4, 0), (2, 1), (4, 4), (0, 4)])   -> [(0, 0), (4, 0), (4, 4), (0, 4)]
    """
    pass


def count_near(places, shops, radius):
    """
    Exercise 7 / Soal 7: How many shops are around the corner? (grid)
    EN: places and shops are lists of (x, y) with whole numbers in meters. Return a list: for every place, how
        many shops are at most `radius` meters away (in a straight line). There can be 30000 places and 30000
        shops, so don't compare all of them. Put every shop into a square of a grid with sides as long as the
        radius, and save the squares in a dict. Then for every place, only its own square and the 8 around it
        matter.
    ID: places dan shops adalah list berisi (x, y) dengan bilangan bulat dalam meter. Kembalikan sebuah list:
        untuk setiap tempat, berapa toko yang jaraknya paling banyak `radius` meter (garis lurus). Bisa ada
        30000 tempat dan 30000 toko, jadi jangan membandingkan semuanya. Masukkan setiap toko ke sebuah kotak
        dari grid yang panjang sisinya sama dengan radius, dan simpan kotak-kotaknya di dict. Lalu untuk
        setiap tempat, hanya kotaknya sendiri dan 8 di sekelilingnya yang penting.
    Example / Contoh: count_near([(0, 0), (90, 0)], [(3, 4), (0, 6), (80, 0)], 5)   -> [1, 0]
    """
    pass


def simplify(track, limit):
    """
    Exercise 8 / Soal 8: 5000 GPS points, but 50 would be enough (Douglas-Peucker).
    EN: track is a list of at least 2 points (x, y) from a run with the phone. Return a shorter list that
        still looks the same:
            1. Think of the straight piece from the first to the last point. Which point between them is the
               farthest away from this piece? (The distance to the closest spot of the piece, like in Exercise
               5. If the first and the last point are the same, it is the distance to this point.) Take the
               first one if there are several.
            2. If it is more than `limit` away, it is important: do the same for the part from the first point
               to it, and for the part from it to the last point, and put both results together (this point
               only once).
            3. Otherwise, only the first and the last point stay.
    ID: track adalah list berisi minimal 2 titik (x, y) dari lari dengan ponsel. Kembalikan list yang lebih
        pendek tapi masih terlihat sama:
            1. Bayangkan potongan lurus dari titik pertama ke titik terakhir. Titik mana di antaranya yang
               paling jauh dari potongan ini? (Jarak ke titik terdekat di potongan itu, seperti di Soal 5.
               Kalau titik pertama dan terakhir sama, yang dihitung jarak ke titik itu.) Ambil yang pertama
               kalau ada beberapa.
            2. Kalau jaraknya lebih dari `limit`, titik itu penting: lakukan hal yang sama untuk bagian dari
               titik pertama sampai titik itu, dan untuk bagian dari titik itu sampai titik terakhir, lalu
               gabungkan kedua hasilnya (titik ini hanya sekali).
            3. Kalau tidak, hanya titik pertama dan terakhir yang tinggal.
    Example / Contoh: simplify([(0, 0), (1, 0.1), (2, 0), (3, 5), (4, 0)], 1)   -> [(0, 0), (2, 0), (3, 5), (4, 0)]
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def closest_two(points):
    """
    Exercise 9 / Soal 9 (Challenge): Which two ships are too close? (closest pair)
    EN: points is a list of at least 2 different points (x, y). Return the smallest distance between two of
        them. There can be 20000, so comparing all pairs takes too long. Idea: sort them by x and go from left
        to right. Remember the smallest distance so far. A new point only has to be compared with the points
        before it whose x is closer than this distance, and of those only with the ones whose y is close
        enough, too. Or cut the sorted list in half, solve both halves, and then look only at a small strip in
        the middle. In the test, many points have the same x, so looking only at x is too slow.
    ID: points adalah list berisi minimal 2 titik (x, y) yang berbeda. Kembalikan jarak terkecil antara dua di
        antaranya. Bisa ada 20000, jadi membandingkan semua pasangan terlalu lama. Ide: urutkan menurut x dan
        jalan dari kiri ke kanan. Ingat jarak terkecil sejauh ini. Titik baru hanya perlu dibandingkan dengan
        titik-titik sebelumnya yang x-nya lebih dekat dari jarak ini, dan dari situ hanya dengan yang y-nya
        juga cukup dekat. Atau belah list yang sudah terurut menjadi dua, selesaikan kedua bagian, lalu lihat
        hanya sebuah lajur sempit di tengah. Di tesnya, banyak titik punya x yang sama, jadi melihat x saja
        terlalu lambat.
    Example / Contoh: closest_two([(0, 0), (10, 10), (3, 4), (13, 14.5)])   -> 5.0
    """
    pass


def best_tower(houses):
    """
    Exercise 10 / Soal 10 (Challenge): Where should the tower be? (smallest enclosing circle)
    EN: houses is a list of points (x, y), at least one. Find the place from which the way to the farthest
        house is as short as possible. Return a tuple (x, y, radius) with the place and the way to the
        farthest house. There are up to 300 houses. The secret: the best circle has two houses exactly
        opposite to each other on its edge, or three houses on its edge. Comparing all groups of three takes
        too long, but only the corners of the fence (Exercise 6) can be on the edge. There is also a famous
        short way (Welzl): mix the houses, add one after the other, and only if the new one is outside, build
        a new circle with it on the edge.
    ID: houses adalah list berisi titik (x, y), minimal satu. Cari tempat yang jarak ke rumah terjauhnya
        sependek mungkin. Kembalikan tuple (x, y, radius) berisi tempat itu dan jarak ke rumah terjauhnya. Ada
        sampai 300 rumah. Rahasianya: lingkaran terbaik punya dua rumah tepat berseberangan di tepinya, atau
        tiga rumah di tepinya. Membandingkan semua kelompok tiga terlalu lama, tapi hanya sudut-sudut pagar
        (Soal 6) yang bisa ada di tepinya. Ada juga cara singkat yang terkenal (Welzl): acak rumahnya,
        tambahkan satu per satu, dan hanya kalau yang baru ada di luar, buat lingkaran baru dengan rumah itu
        di tepinya.
    Example / Contoh: best_tower([(0, 0), (6, 0), (3, 1)])   -> (3.0, 0.0, 3.0)
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def draw_map():
    rng = random.Random(4)
    houses = [(rng.gauss(400, 130), rng.gauss(300, 80)) for _ in range(60)]
    houses = [(round(x), round(y)) for x, y in houses]
    track = [(60 + step * 1.4, 300 + 120 * math.sin(step / 60) + rng.uniform(-4, 4)) for step in range(480)]
    short = simplify(track, 8)
    x, y, radius = best_tower(houses)
    name, spot, meters = nearest_spot((x, y), {"track": short})

    def line(points, color, more=""):
        return f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in points)}" fill="none" stroke="{color}" {more}/>'
    corners = fence(houses)
    shapes = [line(corners + corners[:1], "#0a7", 'stroke-width="2"'), line(track, "#bbb"), line(short, "#d33", 'stroke-width="2"')]
    shapes += [f'<circle cx="{u}" cy="{v}" r="3" fill="#036"/>' for u, v in houses]
    shapes += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius:.1f}" fill="none" stroke="#e90" stroke-dasharray="6"/>', f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#e90"/>', line([(x, y), spot], "#e90")]
    text = (f"Blue: houses. Green: the fence. Orange: the tower, {radius:.0f} m to the farthest house, {meters:.0f} m to the road. Red: {len(short)} of {len(track)} GPS points.<br>"
            f"Biru: rumah. Hijau: pagarnya. Oranye: menara, {radius:.0f} m ke rumah terjauh, {meters:.0f} m ke jalan. Merah: {len(short)} dari {len(track)} titik GPS.")
    path = Path(__file__).with_name("output_map.html")
    path.write_text(f'<!DOCTYPE html><meta charset="utf-8"><title>Map</title><body style="font-family:sans-serif"><svg viewBox="0 0 800 600" width="800" style="border:1px solid #ccc">{"".join(shapes)}</svg><p>{text}</p>', encoding="utf-8")
    print("Open this file in your browser / Buka file ini di browser:", path)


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


def _test_distance(t):
    towns = {"Surabaya": (-7.2575, 112.7521), "Jakarta": (-6.2088, 106.8456), "Tokyo": (35.68, 139.77), "Lima": (-12.05, -77.04), "north pole": (90, 0), "Fiji": (-17.7, 178.0), "Samoa": (-13.8, -171.8)}
    for (one, a), (two, b) in itertools.combinations_with_replacement(towns.items(), 2):
        u, v = ((math.cos(math.radians(lat)) * math.cos(math.radians(lon)), math.cos(math.radians(lat)) * math.sin(math.radians(lon)), math.sin(math.radians(lat))) for lat, lon in (a, b))
        cross = math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        t.case(f"distance({a}, {b})   ({one} - {two})", distance, (a, b), 6371 * math.atan2(cross, sum(x * y for x, y in zip(u, v))), 1e-4)


def _test_area(t):
    for corners, expected in (([(0, 0), (4, 0), (4, 3)], 6), ([(4, 3), (4, 0), (0, 0)], 6), ([(10, 10), (30, 10), (30, 15), (10, 15)], 100), ([(0, 0), (6, 0), (6, 6), (3, 2), (0, 6)], 24), ([(-5, -5), (5, -5), (5, 5), (-5, 5)], 100), ([(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (0, 2)], 3), ([(1, 1), (3, 1.5), (2, 4)], 2.75)):
        t.case(f"area({corners})", area, (corners,), expected)


def _test_tile(t):
    for (lat, lon, zoom), expected in (((-7.2575, 112.7521, 10), (832, 532)), ((0, 0, 0), (0, 0)), ((0, 0, 1), (1, 1)), ((10, -10, 1), (0, 0)), ((-6.1754, 106.8272, 17), (104430, 67788)), ((51.5074, -0.1278, 12), (2046, 1362)), ((85.0, 180, 3), (7, 0)), ((-85.06, -180, 4), (0, 15)), ((85.06, 179.99, 5), (31, 0)), ((40.7128, -74.006, 8), (75, 96)), ((89.9, 0, 4), (8, 0)), ((-89.9, 0, 4), (8, 15))):
        t.case(f"tile({lat}, {lon}, {zoom})", tile, (lat, lon, zoom), expected)


def _test_geohash(t):
    rng = random.Random(1)
    for (lat, lon, length), expected in (((57.64911, 10.40744, 6), "u4pruy"), ((57.64911, 10.40744, 11), "u4pruydqqvj"), ((42.605, -5.603, 5), "ezs42"), ((0, 0, 3), "s00"), ((-90, -180, 2), "00"), ((90, 180, 2), "zz")):
        t.case(f"geohash({lat}, {lon}, {length})", geohash, (lat, lon, length), expected)
    for _ in range(8):
        lat, lon, length = round(rng.uniform(-90, 90), 3), round(rng.uniform(-180, 180), 3), rng.randrange(1, 9)
        bits = length * 5
        columns, rows = 2 ** ((bits + 1) // 2), 2 ** (bits // 2)
        one, two = f"{int((lon + 180) / 360 * columns):0{(bits + 1) // 2}b}", f"{int((lat + 90) / 180 * rows):0{bits // 2}b}"
        mixed = "".join(a + b for a, b in itertools.zip_longest(one, two, fillvalue=""))
        t.case(f"geohash({lat}, {lon}, {length})", geohash, (lat, lon, length), "".join(ALPHABET[int(mixed[start:start + 5], 2)] for start in range(0, bits, 5)))


def _away(point, a, b):
    """The distance from a point to the piece from a to b: with the angles at its ends."""
    if a == b or (point[0] - a[0]) * (b[0] - a[0]) + (point[1] - a[1]) * (b[1] - a[1]) <= 0:
        return math.dist(point, a)
    if (point[0] - b[0]) * (a[0] - b[0]) + (point[1] - b[1]) * (a[1] - b[1]) <= 0:
        return math.dist(point, b)
    return abs((b[0] - a[0]) * (a[1] - point[1]) - (a[0] - point[0]) * (b[1] - a[1])) / math.dist(a, b)


def _test_spot(t):
    rng = random.Random(2)
    roads = {"North Street": [(0, 100), (50, 120), (100, 100)], "Main Street": [(0, 0), (100, 0)], "Hill Road": [(20, 30), (20, 90)]}
    t.case('nearest_spot((3, 4), {"A": [(0, 0), (10, 0)]})', nearest_spot, ((3, 4), {"A": [(0, 0), (10, 0)]}), ("A", (3, 0), 4))
    for point, spot in (((30, 5), ("Main Street", (30, 0), 5)), ((-30, -40), ("Main Street", (0, 0), 50)), ((103, -4), ("Main Street", (100, 0), 5)), ((26, 60), ("Hill Road", (20, 60), 6)), ((20, 25), ("Hill Road", (20, 30), 5)), ((50, 130), ("North Street", (50, 120), 10)), ((20, 50), ("Hill Road", (20, 50), 0))):
        t.case(f"nearest_spot({point}, {roads})", nearest_spot, (point, roads), spot)
    for _ in range(8):
        town = {name: [(rng.randrange(100), 100 * place + rng.randrange(60)) for _ in range(4)] for place, name in enumerate(("a", "b", "c"))}
        point = (rng.uniform(-20, 120), rng.uniform(-20, 320))
        label = f"nearest_spot({point}, {town})"
        got = t.call(label, nearest_spot, point, town)
        meters, name = min((_away(point, a, b), name) for name, line in town.items() for a, b in zip(line, line[1:]) if a != b)
        good = isinstance(got, tuple) and len(got) == 3
        t.ok(label, good, f"expected a tuple (name, spot, meters), got {got!r}")
        if t.problem:
            return
        t.ok(label, got[0] == name and abs(got[2] - meters) < 1e-6, f"expected the road {name!r}, {meters} meters away, got {got!r}")
        t.ok(label, abs(math.dist(point, got[1]) - meters) < 1e-6 and min(_away(got[1], a, b) for a, b in zip(town[name], town[name][1:])) < 1e-6, f"the spot {got[1]} isn't on the road {name!r} or not {meters} meters away")


def _test_fence(t):
    rng = random.Random(3)
    cases = [[(0, 0), (4, 0), (2, 1), (4, 4), (0, 4)], [(5, 5)], [(5, 5), (5, 5)], [(3, 3), (1, 1), (2, 2)], [(0, 2), (0, 5), (0, 1)], [(0, 0), (2, 0), (4, 0), (4, 2), (4, 4), (2, 4), (0, 4), (0, 2)], [(0, 0), (1, 0), (0, 1), (0, 0)]]
    cases += [[(rng.randrange(8), rng.randrange(8)) for _ in range(count)] for count in (4, 6, 10, 15, 30)]
    for points in cases:
        single = sorted(set(points))
        corners = [p for p in single if not any(_between(p, a, b, c) for a, b, c in itertools.combinations_with_replacement([q for q in single if q != p], 3))]
        middle = (sum(x for x, _ in corners) / len(corners), sum(y for _, y in corners) / len(corners))
        corners.sort(key=lambda p: math.atan2(p[1] - middle[1], p[0] - middle[0]))
        start = corners.index(min(corners))
        t.case(f"fence({points})", fence, (points,), corners[start:] + corners[:start])
    t.current = "100000 points in a circle"
    points = [(x, y) for x, y in ((rng.randrange(-1000, 1001), rng.randrange(-1000, 1001)) for _ in range(130000)) if x * x + y * y < 10 ** 6]
    got = fence(points + [(-1000, 0), (0, -1000), (1000, 0), (0, 1000)])
    t.ok(t.current, got[0] == (-1000, 0) and {(0, -1000), (1000, 0), (0, 1000)} <= set(got) and all(_turn(a, b, c) > 0 for a, b, c in zip(got, got[1:] + got[:1], got[2:] + got[:2])) and all(_turn(a, b, p) >= 0 for a, b in zip(got, got[1:] + got[:1]) for p in points[:300]), "the result is wrong")


def _turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _between(p, a, b, c):
    """True if p is inside of the triangle a, b, c or on its edge (also if the triangle is flat)."""
    turns = [_turn(a, b, p), _turn(b, c, p), _turn(c, a, p)]
    if _turn(a, b, c) == 0:
        return turns == [0, 0, 0] and min(a, b, c) <= p <= max(a, b, c) and a != c
    return min(turns) >= 0 or max(turns) <= 0


def _test_near(t):
    rng = random.Random(4)
    cases = [([(0, 0), (90, 0)], [(3, 4), (0, 6), (80, 0)], 5), ([], [(1, 1)], 3), ([(1, 1)], [], 3), ([(-1, -1), (0, 0)], [(1, 1), (-3, -1), (0, 0), (0, 0)], 2), ([(10, 0)], [(5, 0), (15, 0), (10, 5), (10, -5), (4, 0), (16, 0)], 5)]
    cases += [([(rng.randrange(-20, 20), rng.randrange(-20, 20)) for _ in range(6)], [(rng.randrange(-20, 20), rng.randrange(-20, 20)) for _ in range(12)], rng.choice([3, 7, 10])) for _ in range(6)]
    for places, shops, radius in cases:
        t.case(f"count_near({places}, {shops}, {radius})", count_near, (places, shops, radius), [len([shop for shop in shops if (place[0] - shop[0]) ** 2 + (place[1] - shop[1]) ** 2 <= radius ** 2]) for place in places])
    t.current = "30000 places and 30000 shops"
    places = [(x * 100, y * 100) for x in range(200) for y in range(150)]
    t.ok(t.current, count_near(places, places, 100) == [5 - (x in (0, 199)) - (y in (0, 149)) for x in range(200) for y in range(150)], "the result is wrong")


def _test_simplify(t):
    rng = random.Random(5)
    cases = [([(0, 0), (1, 0.1), (2, 0), (3, 5), (4, 0)], 1), ([(0, 0), (5, 5)], 1), ([(0, 0), (1, 1), (2, 0)], 1), ([(0, 0), (1, 1.5), (2, 0)], 1), ([(0, 0), (9, 0), (9, 9), (0, 9), (0, 0)], 2), ([(0, 0), (-5, 0), (3, 0)], 2), ([(0, 0), (8, 1), (3, 0)], 2), ([(0, 0), (1, 0), (2, 0), (3, 0)], 0), ([(0, 0), (2, 3), (4, 3), (6, 0)], 1), ([(1, 1), (1, 1), (1, 1)], 0)]
    cases += [([(step, rng.randrange(10)) for step in range(12)], rng.choice([1, 2, 4])) for _ in range(6)]
    for track, limit in cases:
        keep, parts = {0, len(track) - 1}, [(0, len(track) - 1)]
        while parts:
            low, high = parts.pop()
            away, place = max(((_away(track[number], track[low], track[high]), -number) for number in range(low + 1, high)), default=(0, 0))
            if away > limit + 1e-9:
                keep.add(-place)
                parts += [(low, -place), (-place, high)]
        t.case(f"simplify({track}, {limit})", simplify, (track, limit), [track[number] for number in sorted(keep)])


def _test_closest(t):
    rng = random.Random(6)
    cases = [[(0, 0), (10, 10), (3, 4), (13, 14.5)], [(1, 1), (4, 5)], [(5, 0), (5, 9), (5, 2)], [(0, 0), (9, 0), (4, 0)], [(-1, -1), (-1, 3), (6, 6), (7, 8)]]
    cases += [rng.sample(list(itertools.product(range(40), range(40))), count) for count in (6, 9, 14, 20, 35)]
    for points in cases:
        t.case(f"closest_two({points})", closest_two, (points,), math.sqrt(min((a - c) ** 2 + (b - d) ** 2 for number, (a, b) in enumerate(points) for c, d in points[:number])))
    for _ in range(6):
        points = [(rng.uniform(0, 4), rng.uniform(0, 900)) for _ in range(250)]
        t.current = f"250 points in a small strip, beginning with {points[:3]}"
        got, expected = closest_two(points), min(math.dist(a, b) for a, b in itertools.combinations(points, 2))
        t.ok(t.current, isinstance(got, float) and abs(got - expected) < 1e-9, f"expected {expected}, got {got!r}")
    for title, points in (("20000 points, all with the same x", [(7, y * 3) for y in range(20000)]), ("20000 points in 5 columns", [(x * 1000, y * 3 + x) for x in range(5) for y in range(4000)])):
        t.current = title
        rng.shuffle(points)
        got = closest_two(points + [(3500, 2), (3500, 2.5)])
        t.ok(title, isinstance(got, float) and abs(got - 0.5) < 1e-9, f"expected 0.5, got {got!r}")


def _test_tower(t):
    rng = random.Random(7)
    cases = [[(0, 0), (6, 0), (3, 1)], [(4, 5)], [(4, 5), (4, 5)], [(0, 0), (0, 8)], [(0, 0), (4, 0), (2, 0), (10, 0)], [(0, 0), (10, 0), (5, 8)], [(1, 1), (1, 7), (7, 1), (7, 7)]]
    cases += [[(rng.randrange(50), rng.randrange(50)) for _ in range(count)] for count in (4, 5, 6, 8, 9)]
    for houses in cases:
        label = f"best_tower({houses})"
        got = t.call(label, best_tower, houses)
        good = isinstance(got, tuple) and len(got) == 3 and all(isinstance(value, (int, float)) for value in got)
        t.ok(label, good, f"expected a tuple (x, y, radius), got {got!r}")
        if t.problem:
            return
        x, y, step = sum(x for x, _ in houses) / len(houses), sum(y for _, y in houses) / len(houses), 32.0
        far = max(math.dist((x, y), house) for house in houses)
        while step > 1e-7:                                   # walk to the best place in smaller and smaller steps
            way = min(((max(math.dist((x + a * step, y + b * step), house) for house in houses), x + a * step, y + b * step) for a, b in _WAYS))
            if way[0] < far:
                far, x, y = way
            else:
                step /= 2
        t.ok(label, abs(max(math.dist(got[:2], house) for house in houses) - got[2]) < 1e-6, f"from {got[:2]}, the farthest house is {max(math.dist(got[:2], house) for house in houses)} away, not {got[2]}")
        t.ok(label, got[2] < far + 1e-5, f"there is a better place, near ({x:.3f}, {y:.3f}) with {far:.4f}; got {got}")
    t.current = "300 houses"
    houses = [(rng.randrange(-400, 401), rng.randrange(-400, 401)) for _ in range(298)] + [(600, 0), (-600, 0)]
    got = best_tower(houses)
    t.ok(t.current, abs(got[2] - 600) < 1e-6 and math.hypot(got[0], got[1]) < 1e-3, f"expected about (0, 0, 600), got {got!r}")


_WAYS = [(math.cos(number * math.pi / 12), math.sin(number * math.pi / 12)) for number in range(24)]


if __name__ == "__main__":
    if "--map" in sys.argv:
        draw_map()
        raise SystemExit
    _check_all("Topic 70", [
        (distance, _test_distance, (), ()),
        (area, _test_area, (), ()),
        (tile, _test_tile, (), ()),
        (geohash, _test_geohash, (), ()),
        (nearest_spot, _test_spot, (), ()),
        (fence, _test_fence, (), ()),
        (count_near, _test_near, (), ()),
        (simplify, _test_simplify, (), ()),
        (closest_two, _test_closest, (), ()),
        (best_tower, _test_tower, (), ()),
    ])
