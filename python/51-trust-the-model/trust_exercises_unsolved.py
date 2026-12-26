"""
Topic 51 - Can You Trust This Model? Exercises (UNSOLVED)
Topik 51 - Latihan: Bisakah Model Ini Dipercaya? (BELUM DIKERJAKAN)
==================================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python trust_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. When all exercises pass:  python trust_exercises_solved.py --audit
       Your functions examine a model like the one from Topic 22 (this part needs scikit-learn).
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python trust_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Kalau semua soal sudah benar:  python trust_exercises_solved.py --audit
       Fungsimu memeriksa model seperti di Topik 22 (bagian ini butuh scikit-learn).

Words / Istilah:
    labels  = the truth, an array of 1 (it happened) and 0 (it didn't) / kenyataannya, array berisi 1
            (terjadi) dan 0 (tidak)
    chances = what the model said, an array of numbers from 0 to 1 / yang dikatakan model, array angka dari 0 sampai 1
    Nothing is rounded. / Tidak ada yang dibulatkan.

Rules / Aturan:
    - Only use NumPy, pandas, the standard library and Topic 01-51 material. No scikit-learn in your functions.
      Hanya pakai NumPy, pandas, library standar, dan materi Topik 01-51. Tanpa scikit-learn di fungsimu.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as trust_exercises_solved.py. / Simpan jawabanmu sebagai trust_exercises_solved.py.
"""

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install numpy pandas")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install numpy pandas")
    raise SystemExit

import itertools
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def rank_quality(labels, chances):
    """
    Exercise 1 / Soal 1: Does it put the right ones on top?
    EN: Take every pair of one row with label 1 and one row with label 0. In how many of these pairs did the 1
        get the higher chance? Return this share. A pair with equal chances counts as half. (Everybody calls
        this number AUC.) Both labels exist.
    ID: Ambil setiap pasangan yang terdiri dari satu baris berlabel 1 dan satu baris berlabel 0. Di berapa
        banyak pasangan si 1 mendapat peluang yang lebih tinggi? Kembalikan proporsinya. Pasangan dengan
        peluang yang sama dihitung setengah. (Angka ini disebut AUC.) Kedua label pasti ada.
    Example / Contoh: rank_quality(np.array([1, 0, 1, 0]), np.array([0.9, 0.3, 0.3, 0.1]))   -> 0.875
    """
    pass


def chance_error(labels, chances):
    """
    Exercise 2 / Soal 2: "90% sure" and wrong is expensive.
    EN: Return a tuple (error, skill):
            error   the average of (chance - label) squared. (This is called the Brier score.)
            skill   how much better than somebody who always says the share of ones: 1 - error / error of that person.
                    1 is perfect, 0 is useless, below 0 is worse than useless. Both labels exist.
    ID: Kembalikan tuple (error, skill). error adalah rata-rata dari (peluang - label) kuadrat (disebut Brier
        score). skill adalah seberapa jauh lebih baik daripada orang yang selalu menyebut proporsi angka satu:
        1 - error / error orang itu. 1 berarti sempurna, 0 tidak berguna, di bawah 0 lebih buruk daripada
        tidak berguna. Kedua label pasti ada.
    Example / Contoh: chance_error(np.array([1, 0]), np.array([0.8, 0.4]))   -> (0.1, 0.6)
    """
    pass


def cheapest_threshold(labels, chances, cost_missed, cost_alarm):
    """
    Exercise 3 / Soal 3: What does a mistake cost?
    EN: A student is flagged if chance >= threshold. A flagged 0 costs cost_alarm (a talk that wasn't needed),
        a 1 that wasn't flagged costs cost_missed (nobody helped). Try every different value in chances as
        threshold, and also 1.1 (flag nobody). Return a tuple (threshold, total cost) with the lowest cost. If
        several are equally cheap, take the highest threshold.
    ID: Seorang mahasiswa ditandai kalau chance >= threshold. Angka 0 yang ditandai berbiaya cost_alarm
        (obrolan yang tidak perlu), angka 1 yang tidak ditandai berbiaya cost_missed (tidak ada yang
        membantu). Coba setiap nilai yang berbeda di chances sebagai threshold, dan juga 1.1 (tidak menandai
        siapa pun). Kembalikan tuple (threshold, total biaya) dengan biaya terendah. Kalau ada beberapa yang
        sama murahnya, ambil threshold tertinggi.
    Example / Contoh: cheapest_threshold(np.array([1, 0, 1, 0]), np.array([0.9, 0.6, 0.4, 0.1]), 5, 1)   -> (0.4, 1)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def calibration_table(labels, chances, bins):
    """
    Exercise 4 / Soal 4: Does 70% mean 70%?
    EN: Of all students with "70%", about 70% should really fail. Cut 0 to 1 into `bins` parts of the same
        width. A chance on a border belongs to the upper part, but 1.0 belongs to the last one. Return a
        DataFrame with one row per part that isn't empty, from low to high:
            "said"       the average chance in this part
            "happened"   the share of ones in this part
            "count"      how many rows
        The index is 0, 1, 2, ...
    ID: Dari semua mahasiswa dengan "70%", kira-kira 70% seharusnya benar-benar gagal. Potong 0 sampai 1
        menjadi `bins` bagian yang sama lebar. Peluang tepat di batas masuk bagian atas, tapi 1.0 masuk bagian
        terakhir. Kembalikan DataFrame dengan satu baris per bagian yang tidak kosong, dari rendah ke tinggi:
        "said" (rata-rata peluang), "happened" (proporsi angka satu), "count" (jumlah baris). Index-nya 0, 1,
        2, ...
    """
    pass


def importance(score, table, labels, repeats, rng):
    """
    Exercise 5 / Soal 5: What does the model really look at?
    EN: score(table, labels) returns how good the finished model is on a table (higher is better). Destroy one
        column: shuffle its values, and leave all other columns as they are. How much worse is the model now?
        Do this `repeats` times per column with rng.permutation, and take the average:
            importance = score of the real table - average score of the shuffled tables
        Return a Series: the column names as index, the largest importance first.
    ID: score(table, labels) mengembalikan seberapa bagus model yang sudah jadi pada sebuah tabel (lebih
        tinggi lebih baik). Rusak satu kolom: acak nilainya, dan biarkan kolom lainnya. Seberapa jauh modelnya
        memburuk? Lakukan `repeats` kali per kolom dengan rng.permutation, dan ambil rata-ratanya. Kembalikan
        Series: nama kolom sebagai index, importance terbesar lebih dulu.
    """
    pass


def by_group(labels, flagged, groups):
    """
    Exercise 6 / Soal 6: Good for everybody?
    EN: One good number can hide that a model fails for one group. flagged is an array of True/False, groups
        an array of names. Return a DataFrame with one row per group (the names as index, sorted):
            "count"    how many rows
            "flagged"  the share of this group that is flagged
            "found"    of all ones in this group: which share is flagged? (recall)
            "alarm"    of all zeros in this group: which share is flagged?
        If a group has no ones (or no zeros), the value is NaN.
    ID: Satu angka yang bagus bisa menyembunyikan bahwa modelnya gagal untuk satu kelompok. flagged adalah
        array True/False, groups array berisi nama. Kembalikan DataFrame dengan satu baris per kelompok (nama
        sebagai index, terurut): "count" (jumlah baris), "flagged" (proporsi kelompok ini yang ditandai),
        "found" (dari semua angka satu di kelompok ini, berapa proporsi yang ditandai), "alarm" (dari semua
        angka nol di kelompok ini, berapa proporsi yang ditandai). Kalau sebuah kelompok tidak punya angka
        satu (atau nol), nilainya NaN.
    """
    pass


def moved(old, new, bins):
    """
    Exercise 7 / Soal 7: The world has changed.
    EN: The model learned from `old` values. Are the `new` ones still like them?
            1. Cut `old` into `bins` parts with about the same number of values: the inner borders are the
               quantiles 1/bins, 2/bins, ... (np.quantile). A value on a border belongs to the upper part.
            2. a = share of the old values in every part, b = share of the new ones. Shares below 0.001 become 0.001.
            3. Return the sum of (b - a) * log(b / a).   (This is called PSI.)
        0 means the same. Many teams say: from 0.1 on look closer, from 0.25 on don't trust the model anymore.
    ID: Model belajar dari nilai `old`. Apakah nilai `new` masih mirip?
            1. Potong `old` menjadi `bins` bagian dengan jumlah nilai yang kira-kira sama: batas dalamnya
               adalah kuantil 1/bins, 2/bins, ... (np.quantile). Nilai tepat di batas masuk bagian atas.
            2. a = proporsi nilai lama di setiap bagian, b = proporsi nilai baru. Proporsi di bawah 0.001
               menjadi 0.001.
            3. Kembalikan jumlah dari (b - a) * log(b / a).   (Disebut PSI.)
        0 berarti sama. Banyak tim memakai patokan: mulai 0.1 periksa lagi, mulai 0.25 jangan percaya modelnya lagi.
    """
    pass


def never_seen(history, new):
    """
    Exercise 8 / Soal 8: "I don't know" is an answer, too.
    EN: A model answers every question, also about things it has never seen. Return a list with one list per
        row of `new`: the names of the columns (in the order of `new`) where the value is strange:
            missing (NaN), or
            a number below the smallest or above the largest value of this column in `history`, or
            a text that isn't in this column of `history`
        Both tables have the same columns. An empty list means: nothing is strange.
    ID: Model menjawab setiap pertanyaan, juga tentang hal yang belum pernah dilihatnya. Kembalikan list
        berisi satu list per baris `new`: nama kolom (sesuai urutan `new`) yang nilainya aneh: kosong (NaN),
        atau angka di bawah nilai terkecil atau di atas nilai terbesar kolom itu di `history`, atau teks yang
        tidak ada di kolom itu di `history`. Kedua tabel punya kolom yang sama. List kosong berarti tidak ada
        yang aneh.
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def repair_chances(labels, chances, new_chances, bins):
    """
    Exercise 9 / Soal 9 (Challenge): Teach it to be honest.
    EN: A model that says 90% when 70% happen is still useful, if you translate its chances. Cut 0 to 1 into
        `bins` parts like in Exercise 4. For every value in new_chances, return the share of ones among the
        known rows (labels, chances) in the same part. If this part has no known rows, keep the chance as it
        is. Return an array.
    ID: Model yang menyebut 90% padahal yang terjadi 70% tetap berguna, kalau peluangnya kamu terjemahkan.
        Potong 0 sampai 1 menjadi `bins` bagian seperti di Soal 4. Untuk setiap nilai di new_chances,
        kembalikan proporsi angka satu di antara baris yang sudah diketahui (labels, chances) di bagian yang
        sama. Kalau bagian itu tidak punya baris yang diketahui, biarkan peluangnya. Kembalikan sebuah array.
    """
    pass


def smallest_change(chance_of, row, options, limit):
    """
    Exercise 10 / Soal 10 (Challenge): "And what can I do about it?"
    EN: chance_of(row) returns the chance for a dict like {"hours": 4, "sleep": 5}. options says what the
        student could change: column -> list of possible values, for example {"hours": [6, 8], "sleep": [7]}.
        Find the way to get a chance below `limit` with as FEW changed columns as possible. If there are
        several ways with the same number, take the one with the lowest chance (still equal: any of them).
        Return a dict with only the changes, {} if the chance is already below the limit, and None if it is
        impossible.
    ID: chance_of(row) mengembalikan peluang untuk dict seperti {"hours": 4, "sleep": 5}. options menyebut apa
        yang bisa diubah mahasiswa itu: kolom -> list nilai yang mungkin, misalnya {"hours": [6, 8], "sleep":
        [7]}. Cari cara mendapat peluang di bawah `limit` dengan mengubah SESEDIKIT mungkin kolom. Kalau ada
        beberapa cara dengan jumlah yang sama, ambil yang peluangnya terendah (masih sama: bebas). Kembalikan
        dict berisi perubahannya saja, {} kalau peluangnya sudah di bawah limit, dan None kalau mustahil.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def audit():
    """Examine a model on the data of Topic 22 with your functions. / Memeriksa model dengan data Topik 22
    memakai fungsimu."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import cross_val_predict
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    numbers = ["study_hours", "sleep_hours", "attendance", "assignments_done", "commute_minutes"]
    data = pd.read_csv(Path(__file__).resolve().parent.parent / "22-ml-project" / "students_history.csv").drop_duplicates()
    data = data.dropna(subset=[*numbers, "works_part_time", "final_score"]).reset_index(drop=True)
    data = data[data["study_hours"].between(0, 60) & data["attendance"].between(0, 100)].reset_index(drop=True)
    table, labels = data[numbers], (data["final_score"] < 65).astype(int).to_numpy()
    half = len(data) // 2
    print(f"{len(data)} students, {labels.mean():.0%} below 65 / {len(data)} mahasiswa, {labels.mean():.0%} di bawah 65\n")

    models = {"logistic regression": make_pipeline(StandardScaler(), LogisticRegression()), "random forest": RandomForestClassifier(200, random_state=1, n_jobs=1),
              "overfitted forest": RandomForestClassifier(3, max_features=None, random_state=1)}
    print(f"{'model':<22}{'AUC':>7}{'error':>8}{'skill':>8}{'cheapest threshold (missed = 5, alarm = 1)':>46}")
    for name, model in models.items():
        chances = cross_val_predict(model, table, labels, cv=5, method="predict_proba")[:, 1]
        error, skill = chance_error(labels, chances)
        threshold, cost = cheapest_threshold(labels, chances, 5, 1)
        print(f"{name:<22}{rank_quality(labels, chances):>7.3f}{error:>8.3f}{skill:>8.2f}{f'{threshold:.2f} (cost {cost})':>46}")
        repaired = repair_chances(labels[:half], chances[:half], chances[half:], 5)
        print(f"{'':<22}second half, before and after repair / separuh kedua, sebelum dan sesudah diperbaiki: "
              f"{chance_error(labels[half:], chances[half:])[0]:.3f} -> {chance_error(labels[half:], repaired)[0]:.3f}")

    model = models["logistic regression"]
    chances = cross_val_predict(model, table, labels, cv=5, method="predict_proba")[:, 1]
    print("\nDoes 70% mean 70%? (logistic regression)\n" + calibration_table(labels, chances, 5).round(2).to_string())
    print("\nFor everybody? / Untuk semua orang? (part-time job / kerja paruh waktu, threshold 0.5)\n" + by_group(labels, chances >= 0.5, data["works_part_time"].to_numpy()).round(2).to_string())
    model.fit(table[:half], labels[:half])
    score = lambda some, truth: rank_quality(truth, model.predict_proba(some)[:, 1])
    print("\nWhat does it look at? / Apa yang dilihatnya?\n" + importance(score, table[half:], labels[half:], 10, np.random.default_rng(1)).round(3).to_string())

    later = table.assign(study_hours=table["study_hours"] * 0.6, sleep_hours=table["sleep_hours"].sample(frac=1, random_state=1).to_numpy())
    print("\nNext year, everybody studies 40% less / Tahun depan, semua belajar 40% lebih sedikit:")
    for column in ("study_hours", "sleep_hours"):
        print(f"  {column:<13} moved {moved(table[column].to_numpy(), later[column].to_numpy(), 10):.2f}")

    student = {"study_hours": 6.0, "sleep_hours": 5.5, "attendance": 65.0, "assignments_done": 6, "commute_minutes": 40}
    chance_of = lambda row: model.predict_proba(pd.DataFrame([row])[numbers])[0, 1]
    options = {"study_hours": [8.0, 10.0], "sleep_hours": [7.0], "attendance": [80.0, 90.0], "assignments_done": [8, 9]}
    print(f"\nA student with a chance of {chance_of(student):.0%}. Smallest change to get below 30% / Perubahan terkecil supaya di bawah 30%:\n  {smallest_change(chance_of, student, options, 0.3)}")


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

LABELS = np.array([1, 0, 1, 0, 0, 1, 0, 0, 1, 0])
CHANCES = np.array([0.95, 0.1, 0.6, 0.6, 0.35, 0.3, 0.05, 0.75, 0.8, 0.2])


def _data(seed, rows):
    rng = np.random.default_rng(seed)
    chances = rng.random(rows).round(2)
    labels = (rng.random(rows) < 0.2 + 0.6 * chances).astype(int)
    labels[:2] = 0, 1
    return labels, chances


def _test_rank(t):
    for labels, chances in ((np.array([1, 0, 1, 0]), np.array([0.9, 0.3, 0.3, 0.1])), (LABELS, CHANCES), (np.array([0, 1]), np.array([0.7, 0.2])), (np.array([1, 1, 0]), np.array([0.5, 0.5, 0.5])), _data(1, 60), _data(2, 91)):
        pairs = [1.0 if a > b else 0.5 if a == b else 0.0 for a, x in zip(chances.tolist(), labels) if x for b, y in zip(chances.tolist(), labels) if not y]
        t.case(f"rank_quality({_short(labels)}, {_short(chances)})", rank_quality, (labels, chances), sum(pairs) / len(pairs))


def _short(array):
    return str(array.tolist()) if len(array) <= 10 else f"<{len(array)} values>"


def _test_error(t):
    t.case("chance_error([1, 0], [0.8, 0.4])", chance_error, (np.array([1, 0]), np.array([0.8, 0.4])), (0.1, 0.6))
    for labels, chances in ((LABELS, CHANCES), (LABELS, LABELS.astype(float)), (LABELS, np.full(10, 0.4)), (LABELS, 1 - CHANCES), _data(3, 80)):
        error = sum((c - y) ** 2 for c, y in zip(chances.tolist(), labels.tolist())) / len(labels)
        share = sum(labels.tolist()) / len(labels)
        t.case(f"chance_error({_short(labels)}, {_short(chances)})", chance_error, (labels, chances), (error, 1 - error / (share * (1 - share))))


def _test_threshold(t):
    example = np.array([1, 0, 1, 0]), np.array([0.9, 0.6, 0.4, 0.1])
    for (labels, chances), missed, alarm in ((example, 5, 1), (example, 1, 5), ((LABELS, CHANCES), 1, 1), ((LABELS, CHANCES), 10, 1), ((LABELS, CHANCES), 1, 100), ((np.array([0, 0, 1]), np.array([0.9, 0.8, 0.1])), 1, 1), ((np.array([1, 1]), np.array([0.5, 0.2])), 2, 3),
                                             ((np.array([1, 0, 0]), np.array([0.5, 0.5, 0.2])), 3, 2), ((np.array([1, 0]), np.array([0.5, 0.5])), 2, 2), ((np.array([1, 0, 1]), np.array([0.9, 0.5, 0.4])), 1, 1), (_data(4, 50), 4, 1)):
        costs = [(sum(missed for c, y in zip(chances, labels) if y and c < limit) + sum(alarm for c, y in zip(chances, labels) if not y and c >= limit), -limit) for limit in {1.1, *chances.tolist()}]
        t.case(f"cheapest_threshold({_short(labels)}, {_short(chances)}, {missed}, {alarm})", cheapest_threshold, (labels, chances, missed, alarm), (-min(costs)[1], min(costs)[0]))


def _parts(labels, chances, bins):
    parts = {}
    for label, chance in zip(labels.tolist(), chances.tolist()):
        parts.setdefault(min(int(chance * bins), bins - 1), []).append((chance, label))
    return dict(sorted(parts.items()))


def _mean(values):
    values = list(values)
    return sum(values) / len(values)


def _test_calibration(t):
    for (labels, chances), bins in (((LABELS, CHANCES), 2), ((LABELS, CHANCES), 4), ((np.array([1, 0, 1, 1]), np.array([1.0, 0.5, 0.0, 0.25])), 4), ((np.array([0, 1]), np.array([0.9, 1.0])), 10), (_data(5, 200), 8)):
        parts = _parts(labels, chances, bins).values()
        expected = pd.DataFrame({"said": [_mean(c for c, _ in part) for part in parts], "happened": [_mean(y for _, y in part) for part in parts], "count": [len(part) for part in parts]})
        label = f"calibration_table({_short(labels)}, {_short(chances)}, {bins})"
        got = t.call(label, calibration_table, labels, chances, bins)
        t.ok(label, _difference(expected, got) is None, _difference(expected, got))
        if t.problem is None:
            t.ok(label, got.index.tolist() == list(range(len(expected))), f"the index must be 0, 1, 2, ..., got {got.index.tolist()[:6]}")


def _test_importance(t):
    rng = np.random.default_rng(6)
    table = pd.DataFrame({"noise": rng.normal(size=300), "small": rng.normal(size=300), "big": rng.normal(size=300), "text": rng.choice(["a", "b"], 300)}, index=range(1000, 1300))
    labels = (3 * table["big"] + table["small"] > 0).astype(int).to_numpy()
    seen = []

    def score(some, truth):
        seen.append(some)
        return float(((3 * some["big"].to_numpy() + some["small"].to_numpy() > 0).astype(int) == truth).mean())
    before = table.copy()
    label = "importance(score, table, labels, 20, rng), a model that uses 3 * big + small"
    got = t.call(label, importance, score, table, labels, 20, np.random.default_rng(1))
    t.ok(label, isinstance(got, pd.Series) and len(got) == 4, f"expected a Series with 4 values, got {type(got).__name__}")
    if t.problem:
        return
    t.ok(label, table.equals(before), "you changed the table that you received. Shuffle in a copy")
    t.ok(label, got.index.tolist()[:2] == ["big", "small"], f"big must be first and small second, got the order {got.index.tolist()}")
    values = got.to_dict()
    t.ok(label, values.get("noise") == 0 and values.get("text") == 0, f"noise and text aren't used by the model, so they must be exactly 0, got {values}. Only one column may be shuffled at a time")
    if t.problem is None:
        real = {"big": 0.463, "small": 0.129}      # averages of 20000 shuffles
        for column, about in real.items():
            t.ok(label, abs(values[column] - about) < 0.03, f"{column}: expected about {about}, got {values[column]:.3f}")
    t.ok(label, len(seen) == 81, f"expected 1 + 4 * 20 = 81 calls of score, got {len(seen)}")
    for column in ("big", "text"):
        changed = [some for some in seen if some[column].tolist() != before[column].tolist()]
        t.ok(label, len(changed) == 20 and all(sorted(some[column]) == sorted(before[column]) for some in changed), f"{column} must be shuffled in exactly 20 tables, with all values still there")
        t.ok(label, len({tuple(some[column]) for some in changed}) == 20, "every repeat needs a new shuffle")
    small = pd.DataFrame({"unused": range(50), "used": range(50)})
    label = "importance(score, table, labels, 3, rng), a model that only uses the column used"
    got = t.call(label, importance, lambda some, truth: float((some["used"].to_numpy() == truth).mean()), small, np.arange(50), 3, np.random.default_rng(2))
    t.ok(label, isinstance(got, pd.Series) and got.index.tolist() == ["used", "unused"] and got["unused"] == 0 and 0.85 < got["used"] <= 1, f"expected used about 0.98 and unused 0, got {got.to_dict() if isinstance(got, pd.Series) else got}")


def _test_group(t):
    groups = np.array(["b", "a", "b", "a", "a", "b", "b", "a", "a", "c"])
    rng = np.random.default_rng(7)
    for labels, flagged, names in ((LABELS, CHANCES >= 0.5, groups), (np.array([1, 1, 0]), np.array([True, False, True]), np.array(["x", "x", "y"])), (rng.integers(0, 2, 60), rng.random(60) < 0.4, rng.choice(["Law", "Math", "Data", "Art", "Bio"], 60))):
        rows = {}
        for name in sorted(set(names.tolist())):
            mine = [(y, f) for y, f, g in zip(labels.tolist(), flagged.tolist(), names.tolist()) if g == name]
            share = lambda some: sum(some) / len(some) if some else math.nan
            rows[name] = [len(mine), share([f for y, f in mine]), share([f for y, f in mine if y]), share([f for y, f in mine if not y])]
        label = f"by_group({_short(labels)}, {_short(flagged)}, {_short(names)})"
        expected = pd.DataFrame.from_dict(rows, orient="index", columns=["count", "flagged", "found", "alarm"])
        got = t.call(label, by_group, labels, flagged, names)
        t.ok(label, isinstance(got, pd.DataFrame) and got.index.tolist() == expected.index.tolist(), f"expected a DataFrame with the index {expected.index.tolist()}, got {got.index.tolist() if isinstance(got, pd.DataFrame) else type(got).__name__}")
        if t.problem is None:
            t.ok(label, _difference(expected, got) is None, _difference(expected, got))


def _test_moved(t):
    rng = np.random.default_rng(8)
    old = rng.normal(10, 3, 400)
    for name, a, b, bins in (("old = new = 1 to 8", np.arange(1.0, 9), np.arange(1.0, 9), 4), ("old = 1 to 8, new = 5 to 12", np.arange(1.0, 9), np.arange(5.0, 13), 4), ("old = 0 1 2 3 4, new = 2 2 3 (2 is a border)", np.arange(5.0), np.array([2.0, 2, 3]), 2), ("400 values, new ones a bit larger", old, old[:150] + 1, 10), ("400 values, new ones half as large", old, old[100:] / 2, 5)):
        borders, shares = np.quantile(a, [i / bins for i in range(1, bins)]).tolist(), []
        for values in (a.tolist(), b.tolist()):
            parts = [sum(value >= border for border in borders) for value in values]
            shares.append([max(parts.count(i) / len(values), 0.001) for i in range(bins)])
        t.case(f"moved(old, new, {bins}), {name}", moved, (a, b, bins), sum((y - x) * math.log(y / x) for x, y in zip(*shares)))


def _test_seen(t):
    history = pd.DataFrame({"hours": [2.0, 9.5, None, 4.0], "program": ["Math", "Data", "Math", None], "late": [0, 3, 1, 2]}, index=[7, 8, 9, 10])
    new = pd.DataFrame({"hours": [2.0, 9.5, 9.6, None, 1.9, 5.0], "program": ["Math", "Law", "Data", "Math", None, "data"], "late": [3, 0, 4, -1, 1, 2]}, index=[3, 3, 5, 6, 7, 8])
    t.case("never_seen(history, new)", never_seen, (history, new), [[], ["program"], ["hours", "late"], ["hours", "late"], ["hours", "program"], ["program"]])
    t.case("never_seen(history, new) with the columns in another order", never_seen, (history, new[["program", "late", "hours"]].iloc[3:5]), [["late", "hours"], ["program", "hours"]])
    t.case("never_seen(history, history without missing values)", never_seen, (history, history.dropna()), [[], []])


def _test_repair(t):
    for (labels, chances), new, bins in (((LABELS, CHANCES), np.array([0.05, 0.5, 0.99, 1.0, 0.33]), 2), ((np.array([1, 0, 1, 1]), np.array([0.9, 0.95, 1.0, 0.1])), np.array([0.92, 0.5, 0.19, 0.2, 1.0]), 5), ((LABELS, CHANCES), np.array([0, 1]), 3), (_data(9, 300), _data(10, 40)[1], 7)):
        parts = _parts(labels, chances, bins)
        expected = [_mean(y for _, y in parts[part]) if (part := min(int(c * bins), bins - 1)) in parts else c for c in new.tolist()]
        label = f"repair_chances({_short(labels)}, {_short(chances)}, {_short(new)}, {bins})"
        got = t.call(label, repair_chances, labels, chances, new, bins)
        t.ok(label, isinstance(got, np.ndarray), f"expected an array, got {type(got).__name__}")
        t.ok(label, _difference(expected, np.asarray(got).tolist()) is None, _difference(expected, np.asarray(got).tolist()))


def _test_change(t):
    def chance_of(row):
        return max(0.0, 0.9 - 0.05 * row["hours"] - 0.04 * row["sleep"] - 0.1 * row["tasks"] + (0.3 if row["hours"] > 9 and row["sleep"] < 6 else 0) - (0.2 if row["hours"] >= 7 and row["sleep"] >= 8 else 0))
    row = {"hours": 4, "sleep": 5, "tasks": 1}
    for options, limit in (({"hours": [6, 8], "sleep": [7, 8]}, 0.35), ({"hours": [6, 8], "sleep": [7, 8]}, 0.25), ({"hours": [6, 10], "sleep": [7]}, 0.3), ({"hours": [5], "sleep": [6], "tasks": [2]}, 0.25), ({"hours": [5], "sleep": [6]}, 0.2), ({"tasks": [2, 3, 4], "hours": [8]}, 0.25), ({"tasks": [3], "hours": [7], "sleep": [8]}, 0.03), ({"hours": [6]}, 0.5), ({}, 0.2), ({"tasks": [3, 5, 4]}, 0.45), ({"hours": [6]}, 0.4)):
        label = f"smallest_change(chance_of, {row}, {options}, {limit})   (chance now: {chance_of(row):.2f})"
        found = {}
        for values in itertools.product(*[[None, *some] for some in options.values()]):
            change = {column: value for column, value in zip(options, values) if value is not None}
            chance = chance_of({**row, **change})
            if chance < limit:
                found.setdefault(len(change), []).append((chance, change))
        got = t.call(label, smallest_change, chance_of, row, options, limit)
        if not found:
            t.ok(label, got is None, f"it is impossible, so expected None, got {got!r}")
            continue
        chance, change = min(found[min(found)], key=lambda way: way[0])
        t.ok(label, isinstance(got, dict) and len(got) == len(change) and got.keys() <= options.keys() and abs(chance_of({**row, **got}) - chance) < 1e-9, f"expected {change} (chance {chance:.2f}), got {got!r}")


if __name__ == "__main__":
    if "--audit" in sys.argv:
        audit()
        raise SystemExit
    _check_all("Topic 51", [
        (rank_quality, _test_rank, (), ()),
        (chance_error, _test_error, (), ()),
        (cheapest_threshold, _test_threshold, (), ()),
        (calibration_table, _test_calibration, (), ()),
        (importance, _test_importance, ("permutation",), ()),
        (by_group, _test_group, (), ()),
        (moved, _test_moved, (), ()),
        (never_seen, _test_seen, (), ()),
        (repair_chances, _test_repair, (), ()),
        (smallest_change, _test_change, (), ()),
    ])
