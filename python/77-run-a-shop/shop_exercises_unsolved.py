"""
Topic 77 - Run a Shop Exercises (UNSOLVED)
Topik 77 - Latihan Menjalankan Toko (BELUM DIKERJAKAN)
=======================================================
EN - How to use:
    1. Replace every `pass` with your own code.
    2. Run:  python shop_exercises_unsolved.py
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct,
       [RULE] = right answer, but a rule was broken
    3. Afterwards:  python shop_exercises_solved.py --day
       One day in a small shop: your Exercises 2, 3, 4, and 5 work at the cash desk and in the books.
ID - Cara pakai:
    1. Ganti setiap `pass` dengan kodemu sendiri.
    2. Jalankan:  python shop_exercises_unsolved.py
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar,
       [RULE] = jawaban benar, tapi ada aturan yang dilanggar
    3. Setelah itu:  python shop_exercises_solved.py --day
       Satu hari di toko kecil: Soal 2, 3, 4, dan 5 buatanmu bekerja di kasir dan di pembukuan.

Rules / Aturan:
    - Only use the standard library. / Hanya pakai library standar.
    - All amounts of money are whole numbers (rupiah). Your results have to be whole numbers, too: no float.
      Semua jumlah uang adalah bilangan bulat (rupiah). Hasilmu juga harus bilangan bulat: tanpa float.
    - "Round" means here: .5 and more goes up. / "Bulatkan" di sini berarti: ,5 ke atas naik.
    - Never change the data you receive, don't rename anything, don't edit the checker.
      Jangan ubah data yang kamu terima, jangan ganti nama apa pun, jangan ubah checker.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as shop_exercises_solved.py. / Simpan jawabanmu sebagai shop_exercises_solved.py.
"""

import itertools
import math
import random
import re
import sys


# ---------------------------------------------------------------------------
# LEVEL 1 - WARM UP
# ---------------------------------------------------------------------------

def barcode_ok(code):
    """
    Exercise 1 / Soal 1: Beep! (check digit)
    EN: The barcode on a product has 13 digits. The last one is only there to find mistakes: multiply the
        digits by 1, 3, 1, 3, 1, 3, ... from left to right (the last digit by 1, too) and add everything up.
        If the sum can be divided by 10, the code is right. Return True or False. A text that doesn't have
        exactly 13 digits is wrong.
    ID: Barcode di sebuah produk punya 13 angka. Yang terakhir hanya ada untuk menemukan kesalahan: kalikan
        angka-angkanya dengan 1, 3, 1, 3, 1, 3, ... dari kiri ke kanan (angka terakhir juga dengan 1) dan
        jumlahkan semuanya. Kalau jumlahnya habis dibagi 10, kodenya benar. Kembalikan True atau False. Teks
        yang tidak berisi tepat 13 angka salah.
    Example / Contoh: barcode_ok("4006381333931")   -> True
    """
    pass


def with_tax(prices, percent):
    """
    Exercise 2 / Soal 2: Where did the one rupiah go? (rounding)
    EN: prices is the list of the prices on a receipt, without tax. The tax is `percent` percent (a whole
        number) of the sum. Return a tuple of whole numbers: the sum, the tax, and both together. Round the
        tax once at the end, not for every price. Careful: Python's round(2.5) is 2.
    ID: prices adalah list harga di sebuah struk, tanpa pajak. Pajaknya `percent` persen (bilangan bulat) dari
        jumlahnya. Kembalikan tuple berisi bilangan bulat: jumlahnya, pajaknya, dan keduanya digabung.
        Bulatkan pajaknya satu kali di akhir, bukan untuk setiap harga. Hati-hati: round(2.5) di Python adalah
        2.
    Example / Contoh: with_tax([1000, 250], 10)   -> (1250, 125, 1375),   with_tax([25], 10)   -> (25, 3, 28)
    """
    pass


def cart_total(cart, prices, offers):
    """
    Exercise 3 / Soal 3: Buy 2, get 1 free.
    EN: cart is a dictionary: product -> how many. prices is a dictionary: product -> price for one. offers is
        a dictionary: product -> (buy, free): for every `buy` pieces that you pay, you get `free` more pieces
        for nothing, if they are in your cart. Most products have no offer. Return the total price.
    ID: cart adalah dictionary: produk -> berapa banyak. prices adalah dictionary: produk -> harga satuan.
        offers adalah dictionary: produk -> (buy, free): untuk setiap `buy` buah yang kamu bayar, kamu
        mendapat `free` buah lagi gratis, kalau ada di keranjangmu. Sebagian besar produk tidak punya promo.
        Kembalikan harga totalnya.
    Example / Contoh: cart_total({"soap": 7, "tea": 1}, {"soap": 100, "tea": 30}, {"soap": (2, 1)})
        -> 530   (pay 5 of 7)
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 2 - CORE SKILLS
# ---------------------------------------------------------------------------

def balances(entries):
    """
    Exercise 4 / Soal 4: Money never just disappears (double-entry bookkeeping).
    EN: For 500 years, every amount has been written down twice: where it goes to, and where it comes from.
        entries is a list of tuples (to, from, amount), for example ("cash", "sales", 5000). For each account,
        add the amount if it is on the "to" side and subtract it if it is on the "from" side. Return a
        dictionary with the accounts in alphabetical order. Leave out accounts with 0. (All numbers together
        are always 0. This is how you find mistakes.)
    ID: Sejak 500 tahun yang lalu, setiap jumlah ditulis dua kali: ke mana perginya, dan dari mana asalnya.
        entries adalah list berisi tuple (to, from, amount), misalnya ("cash", "sales", 5000). Untuk setiap
        akun, tambahkan jumlahnya kalau ada di sisi "to" dan kurangi kalau ada di sisi "from". Kembalikan
        dictionary dengan akun dalam urutan alfabet. Hilangkan akun yang nilainya 0. (Semua angka bersama-sama
        selalu 0. Begitulah kesalahan ditemukan.)
    Example / Contoh: balances([("cash", "sales", 5000), ("goods", "cash", 3000)])
        -> {"cash": 2000, "goods": 3000, "sales": -5000}
    """
    pass


def stock_cost(moves):
    """
    Exercise 5 / Soal 5: Which bag of rice did I sell? (first in, first out)
    EN: You buy the same product several times, and the price changes. moves is a list in the order of time:
        ("in", count, price) means that you bought `count` pieces for `price` each, ("out", count) means that
        you sold `count` pieces. You always sell the oldest pieces first. Return a tuple: what the sold pieces
        cost you when you bought them, and what the pieces in your stock cost you. If you sell more than you
        have, raise a ValueError.
    ID: Kamu membeli produk yang sama beberapa kali, dan harganya berubah. moves adalah list sesuai urutan
        waktu: ("in", count, price) berarti kamu membeli `count` buah dengan harga `price` per buah, ("out",
        count) berarti kamu menjual `count` buah. Kamu selalu menjual yang paling lama dulu. Kembalikan tuple:
        berapa biaya barang yang terjual saat kamu membelinya, dan berapa biaya barang yang masih ada di
        stokmu. Kalau kamu menjual lebih banyak dari yang ada, munculkan ValueError.
    Example / Contoh: stock_cost([("in", 10, 100), ("in", 10, 120), ("out", 12)])   -> (1240, 960)
    """
    pass


def order_size(year, order_cost, keep_cost):
    """
    Exercise 6 / Soal 6: Order every day, or once a year? (economic order quantity)
    EN: You sell `year` pieces per year. Every order costs `order_cost` (the truck), no matter how large it
        is. Keeping one piece in your stock for a year costs `keep_cost`. If you always order n pieces, one
        year costs
            year / n * order_cost + n / 2 * keep_cost
        This is smallest near n = root of (2 * year * order_cost / keep_cost). But you can only order whole
        pieces: compare the whole number below it with the one above it. Return the better n (at least 1; if
        both cost the same, the smaller one).
    ID: Kamu menjual `year` buah per tahun. Setiap pemesanan menghabiskan `order_cost` (truknya), tidak peduli
        seberapa besar. Menyimpan satu buah di stok selama setahun menghabiskan `keep_cost`. Kalau kamu selalu
        memesan n buah, setahun menghabiskan
            year / n * order_cost + n / 2 * keep_cost
        Nilai ini terkecil di dekat n = akar dari (2 * year * order_cost / keep_cost). Tapi kamu hanya bisa
        memesan bilangan bulat: bandingkan bilangan bulat di bawahnya dengan yang di atasnya. Kembalikan n
        yang lebih baik (minimal 1; kalau keduanya sama, yang lebih kecil).
    Example / Contoh: order_size(1000, 50, 4)   -> 158
    """
    pass


def installments(amount, rate, payment):
    """
    Exercise 7 / Soal 7: "Only 200,000 per month" (paying back a loan).
    EN: You borrow `amount`. Every month, first the interest is added: `rate` percent (it can be a decimal
        number like 1.5) of what you still owe, rounded to whole rupiah. Then you pay `payment`, or everything
        that is left if this is less. Return a tuple: in how many months you are finished, and how much
        interest you paid altogether. If you would never finish, because the payment isn't larger than the
        interest of the first month, return None.
    ID: Kamu meminjam `amount`. Setiap bulan, pertama bunganya ditambahkan: `rate` persen (bisa angka desimal
        seperti 1.5) dari sisa utangmu, dibulatkan ke rupiah bulat. Lalu kamu membayar `payment`, atau semua
        yang tersisa kalau itu lebih sedikit. Kembalikan tuple: dalam berapa bulan kamu selesai, dan berapa
        bunga yang kamu bayar seluruhnya. Kalau kamu tidak akan pernah selesai, karena pembayarannya tidak
        lebih besar dari bunga bulan pertama, kembalikan None.
    Example / Contoh: installments(1000, 10, 600)   -> (2, 150)   (1100 - 600 = 500, then 550)
    """
    pass


def match_payments(invoices, transfers):
    """
    Exercise 8 / Soal 8: Who has paid? (reconciliation)
    EN: invoices is a dictionary: invoice number -> amount, for example {"INV-0012": 50000}. transfers is a
        list of tuples (text, amount) from the bank. In the text, people write the number of the invoice, but
        not always nicely: "inv 12", "Payment INV-0012 thanks", "INV0012". So look for inv (capital letters
        don't matter), then maybe one space or "-", then a number (zeros at its beginning don't matter). A
        transfer pays an invoice if the number exists; if the text has several numbers, only the first one
        counts. One invoice can be paid in several parts. Return a tuple: a dictionary with invoice number ->
        what is still open (negative if somebody paid too much), only for invoices where it isn't 0, in the
        order of invoices; and the list of the transfers that don't belong to any invoice.
    ID: invoices adalah dictionary: nomor invoice -> jumlah, misalnya {"INV-0012": 50000}. transfers adalah
        list berisi tuple (text, amount) dari bank. Di teksnya, orang menulis nomor invoice, tapi tidak selalu
        rapi: "inv 12", "Payment INV-0012 thanks", "INV0012". Jadi cari inv (huruf besar tidak berpengaruh),
        lalu mungkin satu spasi atau "-", lalu sebuah angka (nol di depannya tidak berpengaruh). Sebuah
        transfer membayar invoice kalau nomornya ada; kalau teksnya punya beberapa nomor, hanya yang pertama
        yang dihitung. Satu invoice bisa dibayar dalam beberapa bagian. Kembalikan tuple: dictionary dengan
        nomor invoice -> yang masih terbuka (negatif kalau seseorang membayar terlalu banyak), hanya untuk
        invoice yang nilainya bukan 0, sesuai urutan invoices; dan list berisi transfer yang tidak cocok
        dengan invoice mana pun.
    Example / Contoh: match_payments({"INV-0012": 50, "INV-0007": 80}, [("inv 12", 50), ("inv-7 part 1", 30),
        ("hello", 5)])
        -> ({"INV-0007": 50}, [("hello", 5)])
    """
    pass


# ---------------------------------------------------------------------------
# LEVEL 3 - CHALLENGE
# ---------------------------------------------------------------------------

def which_bills(bills, amount):
    """
    Exercise 9 / Soal 9 (Challenge): One transfer, no text, many bills.
    EN: A customer sent `amount`, but didn't say what for. bills is a dictionary: name -> amount of the open
        bill. Find bills that make exactly this sum together, and as few of them as possible. Return their
        names as a sorted list, or None if it is impossible. If several solutions are equally short, any of
        them is right. For amount 0, return an empty list. There can be 120 bills, but all sums are below
        100,000.
    ID: Seorang pelanggan mengirim `amount`, tapi tidak mengatakan untuk apa. bills adalah dictionary: nama ->
        jumlah tagihan yang terbuka. Cari tagihan-tagihan yang jumlahnya tepat sebesar ini, dan sesedikit
        mungkin. Kembalikan namanya sebagai list terurut, atau None kalau tidak mungkin. Kalau beberapa solusi
        sama pendeknya, semuanya benar. Untuk amount 0, kembalikan list kosong. Bisa ada 120 tagihan, tapi
        semua jumlahnya di bawah 100.000.
    Example / Contoh: which_bills({"A": 50, "B": 30, "C": 20, "D": 80}, 100)   -> ["C", "D"]
    """
    pass


def cheapest_suppliers(needs, offers, shipping):
    """
    Exercise 10 / Soal 10 (Challenge): The cheap shop with the expensive truck.
    EN: needs is a dictionary: product -> how many you need. offers is a dictionary: supplier -> {product:
        price for one}. Not every supplier has everything. shipping is a dictionary: supplier -> what the
        delivery costs, once, if you order anything there. You can buy different products from different
        suppliers. Return a tuple: the smallest possible total cost, and the sorted list of the suppliers for
        it. If nobody has a product that you need, return None. There are at most 12 suppliers. (There is
        always only one best solution.)
    ID: needs adalah dictionary: produk -> berapa banyak yang kamu butuhkan. offers adalah dictionary: pemasok
        -> {produk: harga satuan}. Tidak semua pemasok punya semuanya. shipping adalah dictionary: pemasok ->
        biaya pengiriman, satu kali, kalau kamu memesan apa pun di sana. Kamu boleh membeli produk yang
        berbeda dari pemasok yang berbeda. Kembalikan tuple: biaya total terkecil yang mungkin, dan list
        terurut berisi pemasok untuk itu. Kalau tidak ada yang punya produk yang kamu butuhkan, kembalikan
        None. Paling banyak ada 12 pemasok. (Selalu hanya ada satu solusi terbaik.)
    Example / Contoh: cheapest_suppliers({"rice": 10}, {"A": {"rice": 5}, "B": {"rice": 4}}, {"A": 0, "B":
        30})
        -> (50, ["A"])
    """
    pass


# ---------------------------------------------------------------------------
# --day: one day in a small shop / satu hari di toko kecil
# ---------------------------------------------------------------------------

def show_day():
    prices, offers, percent = {"rice": 14000, "tea": 6000, "soap": 4500}, {"soap": (2, 1)}, 10
    moves = {"rice": [("in", 20, 11000), ("in", 20, 12000)], "tea": [("in", 30, 4000)], "soap": [("in", 40, 2500)]}
    entries = [("cash", "owner", 1000000)]
    entries += [("goods", "cash", sum(count * price for _, count, price in bought)) for bought in moves.values()]
    for number, cart in enumerate(({"rice": 2, "soap": 3}, {"tea": 5}, {"rice": 21, "tea": 2, "soap": 7}), start=1):
        net, tax, total = with_tax([cart_total(cart, prices, offers)], percent)
        entries += [("cash", "sales", net), ("cash", "tax office", tax)]
        for product, count in cart.items():
            moves[product].append(("out", count))
        print(f"Customer / Pelanggan {number}: {cart}\n   {net:>9,} + {percent}% = {total:>9,}")
    cost = sum(stock_cost(moves[product])[0] for product in moves)
    entries.append(("cost of sales", "goods", cost))
    print("\nIn the evening / Di malam hari:")
    books = balances(entries)
    for account, amount in books.items():
        print(f"   {account:<14}{amount:>10,}")
    print(f"   {'all / semua':<14}{sum(books.values()):>10,}   (must be 0 / harus 0)")
    print(f"\nProfit / Keuntungan: {-books['sales'] - books['cost of sales']:,}")
    print(f"Stock / Stok: {sum(stock_cost(moves[product])[1] for product in moves):,} (the same as goods? / sama dengan goods?)")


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


def _test_barcode(t):
    for code, expected in (("4006381333931", True), ("4006381333932", False), ("4006381339331", False), ("0000000000000", True), ("400638133393", False), ("40063813339310", False), ("400638133393a", False), ("", False), ("9780306406157", True), ("9780306406517", False), ("4006381 33931", False), ("8991002101234", True), ("8991002101243", False), ("0000000000017", True)):
        t.case(f"barcode_ok({code!r})", barcode_ok, (code,), expected)


def _whole(t, label, got):
    values = got if isinstance(got, tuple) else (got,)
    t.ok(label, not any(isinstance(value, float) for value in values), f"money has to be a whole number (int), got {got!r}")


def _test_tax(t):
    for prices, percent, expected in (([1000, 250], 10, (1250, 125, 1375)), ([25], 10, (25, 3, 28)), ([], 11, (0, 0, 0)), ([45], 10, (45, 5, 50)), ([14, 14, 14], 10, (42, 4, 46)), ([99999], 11, (99999, 11000, 110999)), ([50], 1, (50, 1, 51)), ([49], 1, (49, 0, 49)), ([700], 0, (700, 0, 700))):
        t.case(f"with_tax({prices}, {percent})", with_tax, (prices, percent), expected)
        _whole(t, f"with_tax({prices}, {percent})", t.call(f"with_tax({prices}, {percent})", with_tax, prices, percent))


def _test_cart(t):
    prices = {"soap": 100, "tea": 30, "rice": 7}
    for cart, offers, expected in (({"soap": 7, "tea": 1}, {"soap": (2, 1)}, 530), ({}, {"tea": (1, 1)}, 0), ({"tea": 4}, {}, 120), ({"tea": 5}, {"tea": (1, 1)}, 90), ({"rice": 10}, {"rice": (3, 2), "soap": (1, 1)}, 42), ({"rice": 9}, {"rice": (3, 2)}, 42), ({"rice": 8}, {"rice": (3, 2)}, 42), ({"rice": 7}, {"rice": (3, 2)}, 35), ({"soap": 2, "rice": 1}, {"soap": (2, 1)}, 207), ({"soap": 0}, {}, 0)):
        t.case(f"cart_total({cart}, {prices}, {offers})", cart_total, (cart, prices, offers), expected)


def _test_balances(t):
    for entries, expected in (([("cash", "sales", 5000), ("goods", "cash", 3000)], {"cash": 2000, "goods": 3000, "sales": -5000}), ([], {}), ([("a", "b", 5), ("b", "a", 5)], {}), ([("z", "y", 1), ("x", "y", 2), ("a", "z", 1)], {"a": 1, "x": 2, "y": -3}), ([("cash", "cash", 9), ("cash", "loan", 1)], {"cash": 1, "loan": -1})):
        t.case(f"balances({entries})", balances, (entries,), expected)


def _test_stock(t):
    for moves, expected in (([("in", 10, 100), ("in", 10, 120), ("out", 12)], (1240, 960)), ([], (0, 0)), ([("in", 3, 5)], (0, 15)), ([("in", 3, 5), ("out", 3), ("in", 2, 9), ("out", 1)], (24, 9)), ([("in", 1, 1), ("in", 1, 2), ("in", 1, 4), ("in", 5, 8), ("out", 4), ("out", 2)], (31, 16)), ([("in", 5, 7), ("out", 0), ("out", 2), ("in", 5, 1), ("out", 4)], (36, 4))):
        t.case(f"stock_cost({moves})", stock_cost, (moves,), expected)
    for moves in ([("in", 2, 5), ("out", 3)], [("out", 1), ("in", 5, 5)], [("in", 2, 5), ("out", 2), ("out", 1)]):
        t.current = f"stock_cost({moves})"
        try:
            got = stock_cost(list(moves))
        except ValueError:
            continue
        t.fail(t.current, f"expected a ValueError, got {got!r}")


def _test_order(t):
    for year, order_cost, keep_cost in ((1000, 50, 4), (1, 1, 1), (1, 1, 100), (2, 1, 1), (3, 1, 1), (12000, 75000, 1300), (365, 20, 7), (10, 6, 2), (999, 999, 1), (6, 1, 1), (50, 3, 7), (7, 5, 9), (31, 1, 10)):
        right = min(range(1, 3000), key=lambda n: (2 * year * order_cost + n * n * keep_cost) / n)
        exact = [n for n in range(1, 3000) if (2 * year * order_cost + n * n * keep_cost) * right == (2 * year * order_cost + right * right * keep_cost) * n]
        t.case(f"order_size({year}, {order_cost}, {keep_cost})", order_size, (year, order_cost, keep_cost), exact[0])


def _test_installments(t):
    for amount, rate, payment, expected in ((1000, 10, 600, (2, 150)), (0, 2, 100, (0, 0)), (1000, 10, 100, None), (1000, 10, 101, (50, 3995)), (5000000, 1.5, 200000, (32, 1313963)), (1000, 0, 300, (4, 0)), (1000, 0, 250, (4, 0)), (50, 1, 30, (2, 1)), (150, 1, 60, (3, 3)), (2400000, 2.95, 250000, (12, 464000)), (100, 10, 110, (1, 10)), (100, 10, 109, (2, 10))):
        label = f"installments({amount}, {rate}, {payment})"
        t.case(label, installments, (amount, rate, payment), expected)
        _whole(t, label, t.call(label, installments, amount, rate, payment))


def _test_match(t):
    for invoices, transfers, expected in (({"INV-0012": 50, "INV-0007": 80}, [("inv 12", 50), ("inv-7 part 1", 30), ("hello", 5)], ({"INV-0007": 50}, [("hello", 5)])), ({}, [("INV-0001", 3)], ({}, [("INV-0001", 3)])), ({"INV-0012": 50}, [], ({"INV-0012": 50}, [])), ({"INV-0120": 10, "INV-0012": 20}, [("Payment INV0012 thanks", 25), ("INV-120", 10)], ({"INV-0012": -5}, [])),
                                          ({"INV-0003": 9, "INV-0004": 9}, [("inv 3 and inv 4", 18), ("4", 9), ("inv  4", 9), ("inv_4", 9)], ({"INV-0003": -9, "INV-0004": 9}, [("4", 9), ("inv  4", 9), ("inv_4", 9)])), ({"INV-0100": 70}, [("inv 0100", 30), ("Inv-00100", 30), ("inv 1000", 10)], ({"INV-0100": 10}, [("inv 1000", 10)])), ({"INV-0009": 5}, [("inv 5 inv 9", 5)], ({"INV-0009": 5}, [("inv 5 inv 9", 5)]))):
        t.case(f"match_payments({invoices}, {transfers})", match_payments, (invoices, transfers), expected)


def _test_bills(t):
    rng = random.Random(77)
    many = {f"B{number:03}": rng.randrange(200, 3000) for number in range(120)}
    for bills, amount, count in (({"A": 50, "B": 30, "C": 20, "D": 80}, 100, 2), ({"A": 50}, 0, 0), ({}, 5, None), ({"A": 50, "B": 30}, 70, None), ({"A": 50}, 100, None), ({"A": 1, "B": 2, "C": 3, "D": 4, "E": 10}, 10, 1), ({"A": 1, "B": 2, "C": 3, "D": 4, "E": 10}, 9, 3), ({"A": 60, "B": 25, "C": 25, "D": 25, "E": 45, "F": 30}, 75, 2), ({"A": 60, "B": 25, "C": 25, "D": 25}, 75, 3), (many, 40000, 15)):
        label = f"which_bills({bills}, {amount})" if len(bills) < 20 else f"{len(bills)} bills, amount {amount}"
        got = t.call(label, which_bills, bills, amount)
        if count is None:
            t.ok(label, got is None, f"it is impossible, so expected None, got {got!r}")
            continue
        good = isinstance(got, list) and got == sorted(set(got)) and all(name in bills for name in got)
        t.ok(label, good, f"expected a sorted list of names, got {got!r}")
        if good:
            t.ok(label, sum(bills[name] for name in got) == amount, f"these bills make {sum(bills[name] for name in got)} together: {got}")
            t.ok(label, len(got) == count, f"{count} bills are enough, but you have {len(got)}: {got}")


def _test_suppliers(t):
    for needs, offers, shipping, expected in (({'rice': 10}, {'A': {'rice': 5}, 'B': {'rice': 4}}, {'A': 0, 'B': 30}, (50, ['A'])), ({'rice': 100}, {'A': {'rice': 5}, 'B': {'rice': 4}}, {'A': 0, 'B': 30}, (430, ['B'])), ({}, {'A': {'tea': 1}}, {'A': 5}, (0, [])), ({'tea': 1}, {'A': {'rice': 1}}, {'A': 1}, None), ({'tea': 1}, {}, {}, None), ({'tea': 2, 'rice': 1}, {'A': {'tea': 5}, 'B': {'rice': 7}}, {'A': 3, 'B': 4}, (24, ['A', 'B'])), ({'oil': 4, 'tea': 4, 'egg': 8}, {'A': {'soap': 5, 'rice': 32, 'tea': 13}, 'B': {'soap': 31, 'egg': 16, 'oil': 30, 'rice': 16}, 'C': {'rice': 6, 'egg': 13}, 'D': {'egg': 34, 'rice': 40, 'soap': 18}}, {'A': 169, 'B': 23, 'C': 67, 'D': 154}, (492, ['A', 'B'])), ({'tea': 5, 'rice': 11, 'egg': 1, 'oil': 3}, {'A': {'oil': 18, 'rice': 30, 'egg': 16, 'tea': 34, 'soap': 15}, 'B': {'rice': 19, 'soap': 18}, 'C': {'tea': 12, 'oil': 23, 'egg': 6}, 'D': {'egg': 5, 'rice': 34, 'soap': 27, 'tea': 8}, 'E': {'tea': 23, 'egg': 29, 'oil': 36, 'soap': 16, 'rice': 20}}, {'A': 178, 'B': 205, 'C': 259, 'D': 43, 'E': 148}, (564, ['D', 'E'])), ({'tea': 5, 'rice': 1, 'egg': 11, 'oil': 5, 'soap': 10}, {'A': {'egg': 28, 'soap': 18, 'oil': 34}, 'B': {'soap': 23, 'egg': 37, 'rice': 36}, 'C': {'oil': 29, 'egg': 40, 'tea': 3, 'soap': 19, 'rice': 14}, 'D': {'egg': 12, 'soap': 35, 'tea': 7, 'oil': 32, 'rice': 25}, 'E': {'rice': 33, 'soap': 7, 'tea': 12, 'egg': 18}, 'F': {'soap': 6, 'tea': 13}}, {'A': 208, 'B': 139, 'C': 14, 'D': 130, 'E': 85, 'F': 54}, (541, ['C', 'E'])), ({'soap': 11, 'egg': 10, 'tea': 7}, {'A': {'tea': 8, 'oil': 38, 'rice': 26}, 'B': {'egg': 35, 'tea': 29}, 'C': {'tea': 35, 'soap': 7, 'egg': 27}, 'D': {'tea': 28, 'soap': 37, 'oil': 22}, 'E': {'soap': 4, 'tea': 20, 'oil': 4, 'rice': 22, 'egg': 12}, 'F': {'tea': 3, 'rice': 17}, 'G': {'egg': 37, 'rice': 14, 'tea': 31}, 'H': {'soap': 33, 'tea': 25, 'egg': 22, 'rice': 29, 'oil': 5}, 'I': {'soap': 24, 'egg': 8, 'tea': 18}, 'J': {'rice': 36, 'egg': 33, 'soap': 25, 'tea': 8}, 'K': {'rice': 37, 'oil': 18, 'soap': 5}, 'L': {'rice': 11, 'soap': 22, 'oil': 10}}, {'A': 5, 'B': 41, 'C': 120, 'D': 145, 'E': 14, 'F': 22, 'G': 10, 'H': 249, 'I': 79, 'J': 114, 'K': 189, 'L': 132}, (221, ['E', 'F']))):
        t.case(f"cheapest_suppliers({needs}, {offers}, {shipping})", cheapest_suppliers, (needs, offers, shipping), expected)


if __name__ == "__main__":
    if "--day" in sys.argv:
        show_day()
        raise SystemExit
    _check_all("Topic 77", [
        (barcode_ok, _test_barcode, (), ()),
        (with_tax, _test_tax, (), ()),
        (cart_total, _test_cart, (), ()),
        (balances, _test_balances, (), ()),
        (stock_cost, _test_stock, (), ()),
        (order_size, _test_order, (), ()),
        (installments, _test_installments, (), ()),
        (match_payments, _test_match, (), ()),
        (which_bills, _test_bills, (), ()),
        (cheapest_suppliers, _test_suppliers, (), ()),
    ])
