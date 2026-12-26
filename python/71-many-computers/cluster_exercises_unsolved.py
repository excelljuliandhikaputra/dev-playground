"""
Topic 71 - Many Computers, One Answer Exercises (UNSOLVED)
Topik 71 - Latihan Banyak Komputer, Satu Jawaban (BELUM DIKERJAKAN)
===================================================================
EN - How to use:
    1. Replace every `pass` with your own code. For a class, write all its methods in place of `pass`.
    2. Run:  python cluster_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python cluster_exercises_solved.py --cluster
       Five servers choose a leader, one of them crashes, and nothing gets lost (Exercises 4, 8, 9).
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri. Untuk class, tulis semua method-nya di tempat `pass`.
    2. Jalankan:  python cluster_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python cluster_exercises_solved.py --cluster
       Lima server memilih pemimpin, salah satunya mati, dan tidak ada yang hilang (Soal 4, 8, 9).

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as cluster_exercises_solved.py. / Simpan jawabanmu sebagai cluster_exercises_solved.py.
"""

import hashlib
import itertools
import random
import sys


def place(text):
    """Finished / Sudah jadi: a fixed place on the ring for every text, from 0 to 4294967295. / tempat tetap
    di lingkaran untuk setiap teks."""
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:4], "big")


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def number_events(events):
    """
    Exercise 1 / Soal 1: Two computers, two clocks, and both are wrong (Lamport clock).
    EN: The clocks of two computers never show exactly the same time, so count instead. events is a list of
        tuples (computer, kind, message), in the order in which they really happened. Every computer has its
        own number, at first 0. Before every event it goes up by 1, and the event gets this number:
            "work"       something happened here. message is None
            "send"       the computer sends this message, and its number travels with it
            "receive"    the computer gets this message. If the number in the message is larger than its own,
                         it takes that one first, and then adds 1
        Return a list with the numbers of all events.
    ID: Jam dua komputer tidak pernah menunjukkan waktu yang persis sama, jadi lebih baik menghitung. events
        adalah list berisi tuple (computer, kind, message), sesuai urutan terjadinya. Setiap komputer punya
        angkanya sendiri, awalnya 0. Sebelum setiap kejadian angkanya naik 1, dan kejadian itu mendapat angka
        ini:
            "work"       sesuatu terjadi di sini. message adalah None
            "send"       komputer ini mengirim pesan ini, dan angkanya ikut terkirim
            "receive"    komputer ini menerima pesan ini. Kalau angka di pesannya lebih besar dari angkanya
                         sendiri, ia mengambil angka itu dulu, lalu menambah 1
        Kembalikan list berisi angka semua kejadian.
    Example / Contoh: number_events([("A", "work", None), ("A", "send", "m1"), ("B", "receive", "m1")])   -> [1, 2, 3]
    """
    pass


def compare(a, b):
    """
    Exercise 2 / Soal 2: Did one of them know about the other? (vector clock)
    EN: Two versions of the same file. For each version, somebody counted how many changes of each computer
        are in it: a and b are dicts, computer -> number of changes. A computer that isn't in a dict has 0.
        Return
            "same"         both have exactly the same changes
            "before"       everything in a is also in b, but b has more: b is newer
            "after"        the other way round
            "conflict"     both have something that the other one doesn't have
    ID: Dua versi dari file yang sama. Untuk setiap versi, seseorang menghitung berapa perubahan dari setiap
        komputer yang ada di dalamnya: a dan b adalah dict, computer -> jumlah perubahan. Komputer yang tidak
        ada di dict punya 0. Kembalikan
            "same"         keduanya punya perubahan yang persis sama
            "before"       semua yang ada di a juga ada di b, tapi b punya lebih: b lebih baru
            "after"        kebalikannya
            "conflict"     keduanya punya sesuatu yang tidak dimiliki yang lain
    Example / Contoh: compare({"pc": 2}, {"pc": 2, "laptop": 1})   -> "before"
    """
    pass


def map_reduce(parts, mapper, reducer):
    """
    Exercise 3 / Soal 3: 1000 computers count words (MapReduce).
    EN: A huge file is cut into parts, one for each computer. Write the frame that runs any such job:
            1. mapper(part) gives a list of tuples (key, value). Call it once for every part.
            2. Collect all values with the same key in one list, in the order of the parts.
            3. reducer(key, values) gives the result for this key.
        Return a dict key -> result, with the keys sorted.
    ID: Sebuah file raksasa dipotong menjadi beberapa bagian, satu untuk setiap komputer. Tulis kerangka yang
        menjalankan pekerjaan seperti ini:
            1. mapper(part) memberi list berisi tuple (key, value). Panggil sekali untuk setiap bagian.
            2. Kumpulkan semua value dengan key yang sama ke satu list, sesuai urutan bagiannya.
            3. reducer(key, values) memberi hasil untuk key ini.
        Kembalikan dict key -> hasil, dengan key terurut.
    Example / Contoh: map_reduce(["a b", "b"], lambda part: [(word, 1) for word in part.split()], lambda key,
        values: sum(values))
        -> {"a": 1, "b": 2}
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def owners(key, servers, copies):
    """
    Exercise 4 / Soal 4: Which server has my photo? (consistent hashing)
    EN: Think of a ring with the numbers from 0 to 4294967295, like a clock. Every server stands at place(name
        of the server), and every key at place(key). Go clockwise from the key, so to larger numbers; after
        the largest one comes 0 again. The first `copies` servers that you meet save this key. Return a list
        with their names, in the order in which you meet them. There are always at least `copies` servers, all
        at different places. This way, if a server is added or crashes, only the keys next to it have to move.
    ID: Bayangkan sebuah lingkaran dengan angka dari 0 sampai 4294967295, seperti jam. Setiap server berdiri
        di place(nama server), dan setiap key di place(key). Jalan searah jarum jam dari key, jadi ke angka
        yang lebih besar; setelah yang terbesar kembali ke 0. `copies` server pertama yang kamu temui
        menyimpan key ini. Kembalikan list berisi namanya, sesuai urutan kamu menemuinya. Selalu ada minimal
        `copies` server, semuanya di tempat yang berbeda. Dengan cara ini, kalau sebuah server ditambah atau
        mati, hanya key di sebelahnya yang harus pindah.
    """
    pass


def merge_carts(a, b):
    """
    Exercise 5 / Soal 5: Phone and laptop were both offline (last writer wins).
    EN: You changed your shopping cart on two devices without internet. Now both carts have to become one, and
        it must not matter which device begins. a and b are dicts: item -> (time, device, amount), the last
        change of this item on this device. An amount of 0 means "removed"; keep these entries, too, otherwise
        the item comes back later. For every item, the change with the larger time wins, and with the same
        time the one with the larger device name. Return the new dict with all items, sorted by item.
    ID: Kamu mengubah keranjang belanja di dua perangkat tanpa internet. Sekarang kedua keranjang harus
        menjadi satu, dan tidak boleh ada bedanya perangkat mana yang mulai. a dan b adalah dict: item ->
        (time, device, amount), perubahan terakhir item ini di perangkat ini. amount 0 berarti "dihapus";
        simpan juga entri ini, kalau tidak, item-nya akan muncul lagi. Untuk setiap item, perubahan dengan
        time terbesar menang, dan kalau time-nya sama, yang nama device-nya lebih besar. Kembalikan dict baru
        berisi semua item, terurut menurut item.
    Example / Contoh: merge_carts({"tea": (5, "pc", 2)}, {"tea": (7, "hp", 0), "egg": (1, "hp", 6)})
        -> {"egg": (1, "hp", 6), "tea": (7, "hp", 0)}
    """
    pass


def read_newest(answers, needed):
    """
    Exercise 6 / Soal 6: Ask three, believe the newest (quorum).
    EN: A value is saved on several servers, but some of them missed the last changes. answers is a dict:
        server -> (version, value), or None if this server didn't answer in time. If fewer than `needed`
        servers answered, nobody can be sure: return (None, []). Otherwise return a tuple (value, old): the
        value with the largest version, and a sorted list of the servers that answered with an older version,
        because they have to be repaired.
    ID: Sebuah nilai disimpan di beberapa server, tapi sebagian melewatkan perubahan terakhir. answers adalah
        dict: server -> (version, value), atau None kalau server ini tidak menjawab tepat waktu. Kalau yang
        menjawab kurang dari `needed` server, tidak ada yang bisa yakin: kembalikan (None, []). Kalau cukup,
        kembalikan tuple (value, old): nilai dengan version terbesar, dan list terurut berisi server yang
        menjawab dengan version lebih lama, karena harus diperbaiki.
    Example / Contoh: read_newest({"s1": (4, "new"), "s2": (3, "old"), "s3": None}, 2)   -> ("new", ["s2"])
    """
    pass


class Bank:
    """
    Exercise 7 / Soal 7: The answer got lost. Did I pay or not? (idempotency)
    EN: The app sends "pay", but no answer comes back. Was the question lost, or only the answer? The app can
        only ask again, with the same request number. Write these methods:
            Bank(money)                             money is a dict: name -> amount. Copy it, don't change it
            pay(request, giver, taker, amount)      move the amount and return "ok", or return "not enough
                                                    money" and move nothing. If this request number was
                                                    already here once, change nothing at all and return the
                                                    same answer as the first time, whatever the balance is now
            balance(name)                           the money of this person, 0 for an unknown name (an
                                                    unknown person can also get money)
    ID: Aplikasi mengirim "bayar", tapi tidak ada jawaban yang kembali. Apakah pertanyaannya yang hilang, atau
        hanya jawabannya? Aplikasi hanya bisa bertanya lagi, dengan nomor permintaan yang sama. Tulis method
        berikut:
            Bank(money)                             money adalah dict: name -> jumlah. Salin, jangan diubah
            pay(request, giver, taker, amount)      pindahkan jumlahnya dan kembalikan "ok", atau kembalikan
                                                    "not enough money" dan tidak memindahkan apa pun. Kalau
                                                    nomor permintaan ini sudah pernah datang, jangan ubah apa
                                                    pun dan kembalikan jawaban yang sama seperti pertama kali,
                                                    berapa pun saldonya sekarang
            balance(name)                           uang orang ini, 0 untuk nama yang tidak dikenal (orang
                                                    yang tidak dikenal juga bisa menerima uang)
    """
    pass


class Voter:
    """
    Exercise 8 / Soal 8: Who is the boss now? (leader election, Raft)
    EN: The leader crashed, and other servers want its place. A server that gets more than half of all votes
        is the new leader. Every election has a number, the term, which only goes up. Every server has a log,
        a list of tuples (term, text). Write these methods:
            Voter(log)                                      the log of this server. The largest term that it
                                                            knows is 0 at first
            vote(term, candidate, last_term, length)        may `candidate` be the leader in this term?
                                                            last_term is the term of the last entry in the log
                                                            of the candidate (0 if its log is empty), length
                                                            is how many entries it has. Return True or False:
                1. A term smaller than the largest one that you know: False. The question is old.
                2. A larger term: remember it as the largest one. In this new term, you haven't voted yet.
                3. You already voted for somebody else in this term: False.
                4. Your own log is newer: False. It is newer if the term of its last entry is larger, or if
                   these terms are the same and your log is longer.
                5. Otherwise, remember that you voted for this candidate, and return True. (If the same one
                   asks again, it is True again, because the first answer could have been lost.)
    ID: Pemimpinnya mati, dan server lain ingin menggantikannya. Server yang mendapat lebih dari setengah
        semua suara menjadi pemimpin baru. Setiap pemilihan punya nomor, yaitu term, yang hanya bisa naik.
        Setiap server punya log, yaitu list berisi tuple (term, text). Tulis method berikut:
            Voter(log)                                      log milik server ini. term terbesar yang
                                                            diketahuinya awalnya 0
            vote(term, candidate, last_term, length)        bolehkah `candidate` menjadi pemimpin di term ini?
                                                            last_term adalah term dari entri terakhir di log
                                                            milik kandidat (0 kalau log-nya kosong), length
                                                            adalah jumlah entrinya. Kembalikan True atau
                                                            False:
                1. term lebih kecil dari yang terbesar yang kamu tahu: False. Pertanyaannya sudah lama.
                2. term lebih besar: ingat sebagai yang terbesar. Di term baru ini, kamu belum memilih.
                3. Kamu sudah memilih yang lain di term ini: False.
                4. Log-mu sendiri lebih baru: False. Log-mu lebih baru kalau term entri terakhirnya lebih
                   besar, atau kalau term itu sama dan log-mu lebih panjang.
                5. Kalau tidak, ingat bahwa kamu memilih kandidat ini, lalu kembalikan True. (Kalau kandidat
                   yang sama bertanya lagi, jawabannya True lagi, karena jawaban pertama bisa saja hilang.)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def append(log, start, term, entries):
    """
    Exercise 9 / Soal 9 (Challenge): The same list on every server (log replication, Raft).
    EN: The leader sends new entries, and a server puts them into its log. log and entries are lists of tuples
        (term, text). The new entries belong directly after the first `start` entries of the log, and `term`
        is the term of the entry just before them (0 if start is 0). Return the new log, or None if they don't
        fit:
            1. If the log has fewer than `start` entries, or the entry just before has a different term: None.
               The leader will try again with an earlier start.
            2. Go through the new entries. If there is already an entry with the same term at this place, it
               is the same one: keep it. If there is one with a different term, throw it away with everything
               after it. If there is none, add the new one.
            3. If nothing was thrown away, everything after the new entries stays. (Messages can arrive late:
               an old message must not delete newer entries.)
    ID: Pemimpin mengirim entri baru, dan sebuah server memasukkannya ke log-nya. log dan entries adalah list
        berisi tuple (term, text). Entri barunya ada tepat setelah `start` entri pertama di log, dan `term`
        adalah term dari entri tepat sebelumnya (0 kalau start 0). Kembalikan log yang baru, atau None kalau
        tidak cocok:
            1. Kalau log-nya punya kurang dari `start` entri, atau entri tepat sebelumnya punya term yang
               berbeda: None. Pemimpin akan mencoba lagi dengan start yang lebih awal.
            2. Lewati entri-entri barunya. Kalau di tempat itu sudah ada entri dengan term yang sama, itu
               entri yang sama: simpan. Kalau ada yang term-nya berbeda, buang bersama semua yang setelahnya.
               Kalau tidak ada, tambahkan yang baru.
            3. Kalau tidak ada yang dibuang, semua yang ada setelah entri baru tetap tinggal. (Pesan bisa
               datang terlambat: pesan lama tidak boleh menghapus entri yang lebih baru.)
    Example / Contoh: append([(1, "a"), (1, "b"), (2, "c")], 1, 1, [(3, "x")])   -> [(1, "a"), (3, "x")]
    """
    pass


def find_differences(count, same):
    """
    Exercise 10 / Soal 10 (Challenge): Which of a million files are different? (Merkle tree)
    EN: Two servers should have the same files, with the numbers 0 to count - 1. Sending all of them would
        take hours. But you may ask: same(low, high) is True if the files from low to high - 1 are the same on
        both sides (the servers only compare one checksum). Return a sorted list with the numbers of all files
        that are different. Every question is a message over the internet, so ask as few as possible: with d
        different files, at most
            1 + 2 * d * (number of times that you can cut count in half, rounded up)
        If a whole range is the same, there is nothing to look for in it.
    ID: Dua server seharusnya punya file yang sama, dengan nomor 0 sampai count - 1. Mengirim semuanya butuh
        berjam-jam. Tapi kamu boleh bertanya: same(low, high) bernilai True kalau file dari low sampai high -
        1 sama di kedua sisi (servernya hanya membandingkan satu checksum). Kembalikan list terurut berisi
        nomor semua file yang berbeda. Setiap pertanyaan adalah pesan lewat internet, jadi tanyakan sesedikit
        mungkin: dengan d file yang berbeda, paling banyak
            1 + 2 * d * (berapa kali count bisa dibelah dua, dibulatkan ke atas)
        Kalau seluruh rentangnya sama, tidak ada yang perlu dicari di dalamnya.
    """
    pass


# ---------------------------------------------------------------------------
# FINISHED PART / BAGIAN YANG SUDAH JADI
# ---------------------------------------------------------------------------

def show_cluster():
    names = [f"server-{number}" for number in range(1, 6)]
    logs, down = {name: [] for name in names}, set()
    voters = {}

    def elect(term, candidate):
        for name in names:
            old = voters.get(name)
            voters[name] = Voter(logs[name])
            if old:
                voters[name].term, voters[name].chosen = old.term, old.chosen
        last = logs[candidate][-1][0] if logs[candidate] else 0
        votes = [name for name in names if name not in down and voters[name].vote(term, candidate, last, len(logs[candidate]))]
        print(f"Term {term}: {candidate} gets {len(votes)} of 5 votes / mendapat {len(votes)} dari 5 suara ->", "leader / pemimpin" if len(votes) > 2 else "not elected / tidak terpilih")
        return len(votes) > 2

    def send(term, leader, text, missing=()):
        logs[leader] = logs[leader] + [(term, text)]
        saved = 0
        for name in names:
            if name in down or name in missing:
                continue
            for start in range(len(logs[leader]) - 1, -1, -1):
                new = append(logs[name], start, logs[leader][start - 1][0] if start else 0, logs[leader][start:])
                if new is not None:
                    logs[name] = new
                    break
            saved += 1
        print(f"   {text!r} is on {saved} servers / ada di {saved} server ->", "safe / aman" if saved > 2 else "not safe yet / belum aman")
    elect(1, "server-1")
    send(1, "server-1", "Ani pays 5")
    send(1, "server-1", "Budi pays 7", missing=("server-4", "server-5"))
    print("server-1 crashes / server-1 mati")
    down.add("server-1")
    elect(2, "server-5")
    elect(3, "server-2")
    send(3, "server-2", "Citra pays 9")
    print("server-1 is back / server-1 hidup lagi")
    down.clear()
    send(3, "server-2", "Dewi pays 1")
    print("All logs are the same / Semua log sama:", len({tuple(log) for log in logs.values()}) == 1, [text for _, text in logs["server-1"]])
    keys = [f"photo-{number}" for number in range(10000)]
    before, after = ({key: owners(key, group, 1)[0] for key in keys} for group in (names, names + ["server-6"]))
    ring = sum(before[key] != after[key] for key in keys)
    rest = sum(place(key) % 5 != place(key) % 6 for key in keys)
    print(f"A sixth server / Server keenam: {ring} of 10000 photos move on the ring, {rest} with place(key) % number of servers.")
    print(f"   {ring} dari 10000 foto pindah dengan lingkaran, {rest} dengan place(key) % jumlah server.")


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


def _test_events(t):
    rng = random.Random(1)
    cases = [[("A", "work", None), ("A", "send", "m1"), ("B", "receive", "m1")], [], [("A", "send", "m"), ("B", "work", None), ("B", "work", None), ("B", "work", None), ("B", "receive", "m"), ("B", "send", "n"), ("A", "receive", "n"), ("C", "work", None)], [("A", "send", "m"), ("B", "receive", "m"), ("C", "receive", "m"), ("A", "work", None)]]
    for _ in range(6):
        events, open_messages = [], []
        for number in range(12):
            computer, kind = rng.choice("ABC"), rng.choice(["work", "send", "send", "receive"])
            if kind == "receive" and open_messages:
                events.append((computer, kind, open_messages.pop(rng.randrange(len(open_messages)))))
            elif kind == "send":
                open_messages.append(f"m{number}")
                events.append((computer, kind, f"m{number}"))
            else:
                events.append((computer, "work", None))
        cases.append(events)
    for events in cases:
        longest = []
        for number, (computer, kind, message) in enumerate(events):          # the longest chain of events that leads to this one
            before = [longest[other] for other in range(number) if events[other][0] == computer or kind == "receive" and events[other][1:] == ("send", message)]
            longest.append(max(before, default=0) + 1)
        t.case(f"number_events({events})", number_events, (events,), longest)


def _test_compare(t):
    rng = random.Random(2)
    cases = [({"pc": 2}, {"pc": 2, "laptop": 1}), ({"pc": 2, "laptop": 1}, {"pc": 2}), ({}, {}), ({"pc": 0}, {}), ({}, {"pc": 0, "hp": 0}), ({"pc": 3}, {"laptop": 1}), ({"pc": 3, "hp": 1}, {"pc": 2, "hp": 2}), ({"pc": 1}, {"pc": 1}), ({}, {"pc": 1})]
    cases += [({name: rng.randrange(3) for name in rng.sample(["pc", "hp", "tab"], rng.randrange(1, 4))}, {name: rng.randrange(3) for name in rng.sample(["pc", "hp", "tab"], rng.randrange(1, 4))}) for _ in range(14)]
    for a, b in cases:
        u, v = ({(name, number) for name, count in side.items() for number in range(count)} for side in (a, b))
        t.case(f"compare({a}, {b})", compare, (a, b), "same" if u == v else "before" if u < v else "after" if u > v else "conflict")


def _test_reduce(t):
    def count_words(part):
        return [(word, 1) for word in part.split()]

    def sales(part):
        return [(town, price) for town, price in part]

    parts = ["to be or not", "to be", "", "that is to say"]
    t.case(f"map_reduce({parts}, words, sum)", map_reduce, (parts, count_words, lambda key, values: sum(values)), {"be": 2, "is": 1, "not": 1, "or": 1, "say": 1, "that": 1, "to": 3})
    parts = [[("Solo", 5), ("Batu", 9)], [("Batu", 2), ("Solo", 1), ("Batu", 7)], [("Agam", 4)]]
    t.case(f"map_reduce({parts}, sales, lists)", map_reduce, (parts, sales, lambda key, values: list(values)), {"Agam": [4], "Batu": [9, 2, 7], "Solo": [5, 1]})
    t.case(f"map_reduce({parts}, sales, key and largest)", map_reduce, (parts, sales, lambda key, values: f"{key}: {max(values)}"), {"Agam": "Agam: 4", "Batu": "Batu: 9", "Solo": "Solo: 5"})
    t.case("map_reduce([], words, sum)", map_reduce, ([], count_words, lambda key, values: sum(values)), {})
    calls = []
    t.current = "mapper and reducer that count how often they are called"
    map_reduce([1, 2, 3], lambda part: calls.append(part) or [("x", part), ("y", part)], lambda key, values: calls.append(key))
    t.ok(t.current, calls == [1, 2, 3, "x", "y"], f"expected one call for every part and then one for every key: [1, 2, 3, 'x', 'y'], got {calls}")


def _test_owners(t):
    servers = [f"server-{number}" for number in range(1, 7)]
    for number in range(16):
        key, copies, group = f"photo-{number}", number % 3 + 1, servers[:3 + number % 4]
        ring = sorted([(place(name), name) for name in group] * 1 + [(place(name) + 2 ** 32, name) for name in group])
        expected = [name for where, name in ring if where >= place(key)][:copies]
        t.case(f"owners({key!r}, {group[::-1]}, {copies})   (key at {place(key)}, servers at {[(place(name), name) for name in group]})", owners, (key, group[::-1], copies), expected)


def _test_carts(t):
    rng = random.Random(3)
    cases = [({"tea": (5, "pc", 2)}, {"tea": (7, "hp", 0), "egg": (1, "hp", 6)}), ({}, {}), ({"tea": (5, "pc", 2)}, {}), ({"tea": (5, "pc", 1)}, {"tea": (5, "hp", 9)}), ({"tea": (5, "a", 9)}, {"tea": (5, "b", 1)}), ({"z": (1, "pc", 1), "b": (10, "pc", 0)}, {"a": (2, "hp", 3), "b": (9, "hp", 4)})]
    cases += [({item: (rng.randrange(4), "pc", rng.randrange(5)) for item in rng.sample("abcd", 3)}, {item: (rng.randrange(4), "hp", rng.randrange(5)) for item in rng.sample("abcd", 3)}) for _ in range(8)]
    for a, b in cases:
        expected = {}
        for item in sorted({*a, *b}):
            expected[item] = b[item] if item not in a or item in b and (b[item][0] > a[item][0] or b[item][0] == a[item][0] and b[item][1] > a[item][1]) else a[item]
        t.case(f"merge_carts({a}, {b})", merge_carts, (a, b), expected)
        t.case(f"merge_carts({b}, {a})", merge_carts, (b, a), expected)


def _test_newest(t):
    for answers, needed, expected in (({"s1": (4, "new"), "s2": (3, "old"), "s3": None}, 2, ("new", ["s2"])), ({"s1": None, "s2": None, "s3": (9, "x")}, 2, (None, [])), ({"s3": (1, "a"), "s2": (2, "b"), "s1": (1, "a")}, 3, ("b", ["s1", "s3"])), ({"s1": (5, "a"), "s2": (5, "a")}, 2, ("a", [])), ({"s1": (0, "a"), "s2": None}, 1, ("a", [])), ({}, 1, (None, [])), ({"s1": (10, "z"), "s2": (9, "zz"), "s3": (2, "zzz")}, 2, ("z", ["s2", "s3"])), ({"s1": (1, ""), "s2": (0, "b"), "s3": None}, 2, ("", ["s2"])), ({"s1": (3, 5), "s2": None, "s3": (3, 5), "s4": (2, 8), "s5": None}, 3, (5, ["s4"])), ({"s1": (3, 5), "s2": None, "s3": (3, 5), "s4": (2, 8), "s5": None}, 4, (None, []))):
        t.case(f"read_newest({answers}, {needed})", read_newest, (answers, needed), expected)


def _test_bank(t):
    rng = random.Random(4)
    for people in (["ani", "budi"], ["ani", "budi", "citra", "dewi"]):
        start = {"ani": 50, "budi": 20}
        money, answers, past = dict(start), {}, []
        bank = Bank(start)
        for number in range(24):
            request = rng.choice(list(answers)) if answers and rng.random() < 0.4 else f"r{number}"
            giver, taker = rng.sample(people, 2)
            amount = rng.choice([5, 10, 20, 30, 50])
            old = [data for data in past if data[0] == request]
            data = old[0] if old else (request, giver, taker, amount)
            past.append(data)
            label = f"Bank({start}), then pay{', pay'.join(map(str, past))}"
            t.current = label
            got = bank.pay(*data)
            if request not in answers:
                answers[request] = "ok" if money.get(giver, 0) >= amount else "not enough money"
                if answers[request] == "ok":
                    money[giver] = money.get(giver, 0) - amount
                    money[taker] = money.get(taker, 0) + amount
            t.ok(label, got == answers[request], f"the last one should return {answers[request]!r}{' again' if old else ''}, got {got!r}")
            for name in people + ["nobody"]:
                t.ok(label, bank.balance(name) == money.get(name, 0), f"balance({name!r}) should be {money.get(name, 0)}, got {bank.balance(name)!r}")
            if t.problem:
                return
        t.current = "Bank({'ani': 50}), then pay('r1', 'ani', 'eka', 50)"
        t.ok(t.current, Bank({"ani": 50}).pay("r1", "ani", "eka", 50) == "ok", "exactly 50 are enough to pay 50")
        t.ok("Bank(money)", start == {"ani": 50, "budi": 20}, f"copy the dict; it was changed to {start}")


def _test_voter(t):
    rng = random.Random(5)
    logs = [[], [(1, "a")], [(1, "a"), (1, "b"), (3, "c")], [(2, "a"), (2, "b")]]
    fixed = [(logs[2], [(1, "B", 3, 3), (1, "C", 3, 3), (1, "B", 3, 3), (2, "C", 3, 3), (1, "B", 9, 9)]), (logs[2], [(4, "B", 3, 2), (4, "C", 4, 1), (3, "D", 9, 9), (5, "D", 2, 9), (4, "C", 4, 1), (5, "B", 3, 4)]), (logs[0], [(1, "B", 0, 0), (1, "C", 5, 5), (0, "B", 5, 5)])]
    for log, asked in fixed + [(rng.choice(logs), [(rng.randrange(1, 6), rng.choice("BCD"), rng.randrange(4), rng.randrange(5)) for _ in range(9)]) for _ in range(10)]:
        voter, largest, votes = Voter(log[:]), 0, {}
        for number, (term, candidate, last_term, length) in enumerate(asked):
            label = f"Voter({log}), then vote{', vote'.join(map(str, asked[:number + 1]))}"
            t.current = label
            own = log[-1][0] if log else 0
            expected = term >= largest and votes.get(term, candidate) == candidate and (last_term > own or last_term == own and length >= len(log))
            largest = max(largest, term)
            if expected:
                votes[term] = candidate
            got = voter.vote(term, candidate, last_term, length)
            t.ok(label, got is expected, f"the last answer should be {expected}, got {got!r}")


def _test_append(t):
    rng = random.Random(6)
    log = [(1, "a"), (1, "b"), (2, "c")]
    cases = [(log, 1, 1, [(3, "x")]), (log, 3, 2, [(3, "x"), (3, "y")]), (log, 4, 2, [(3, "x")]), (log, 3, 1, [(3, "x")]), (log, 0, 0, [(1, "a")]), (log, 1, 1, [(1, "b")]), (log, 0, 0, []), (log, 2, 1, [(2, "c"), (2, "d")]), (log, 0, 0, [(4, "z")]), ([], 0, 0, [(1, "a"), (1, "b")]), ([], 1, 1, [(1, "b")]), (log, 1, 1, [(1, "b"), (3, "x")]), (log, 3, 2, [])]
    for _ in range(12):
        terms = sorted(rng.choices(range(1, 4), k=5))
        leader = [(term, f"{term}-{number}") for number, term in enumerate(terms)]
        cut, start = rng.randrange(6), rng.randrange(5)
        mine = leader[:cut] + ([(rng.randrange(1, 4), "other")] if rng.random() < 0.5 else [])
        cases.append((mine, start, leader[start - 1][0] if start else 0, leader[start:start + rng.randrange(1, 4)]))
    for log, start, term, entries in cases:
        label = f"append({log}, {start}, {term}, {entries})"
        if start > len(log) or start > 0 and log[start - 1][0] != term:
            got = t.call(label, append, log, start, term, entries)
            t.ok(label, got is None, f"the entries don't fit, expected None, got {got!r}")
            continue
        old = log[start:start + len(entries)]
        clash = any(a[0] != b[0] for a, b in zip(old, entries))
        first = next((number for number, (a, b) in enumerate(zip(old, entries)) if a[0] != b[0]), len(old))
        expected = log[:start + first] + entries[first:] if clash or len(old) < len(entries) else log
        t.case(label, append, (log, start, term, entries), expected)


def _test_differences(t):
    rng = random.Random(7)
    cases = [(8, [3]), (8, []), (1, [0]), (1, []), (0, []), (5, [0, 4]), (4, [0, 1, 2, 3]), (1000, [999]), (1000, [0, 500, 501]), (10 ** 6, sorted(rng.sample(range(10 ** 6), 20))), (10 ** 6 + 1, [10 ** 6]), (777, sorted(rng.sample(range(777), 5)))]
    for count, different in cases:
        asked = []

        def same(low, high):
            asked.append((low, high))
            if not 0 <= low < high <= count:
                raise ValueError(f"same({low}, {high}) isn't a range of the files 0 to {count - 1}")
            return not any(low <= number < high for number in different)
        label = f"find_differences({count}, same) with the different files {different}"
        t.current = label
        got = find_differences(count, same)
        t.ok(label, got == different, f"expected {different}, got {got!r}")
        cuts = 0
        while 2 ** cuts < count:
            cuts += 1
        t.ok(label, len(asked) <= 1 + 2 * len(different) * cuts, f"at most {1 + 2 * len(different) * cuts} questions are allowed, but you asked {len(asked)}")


if __name__ == "__main__":
    if "--cluster" in sys.argv:
        show_cluster()
        raise SystemExit
    _check_all("Topic 71", [
        (number_events, _test_events, (), ()),
        (compare, _test_compare, (), ()),
        (map_reduce, _test_reduce, (), ()),
        (owners, _test_owners, (), ()),
        (merge_carts, _test_carts, (), ()),
        (read_newest, _test_newest, (), ()),
        (Bank, _test_bank, (), ()),
        (Voter, _test_voter, (), ()),
        (append, _test_append, (), ()),
        (find_differences, _test_differences, (), ()),
    ])
