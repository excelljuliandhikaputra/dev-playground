"""
Topic 54 - From Script to Tool
Topik 54 - Dari Skrip Menjadi Alat
==================================
EN: Topics covered in this lesson file. Read it before tool_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum tool_exercises_unsolved.py.

    1. Works for me isn't enough           | "Di laptopku jalan" tidak cukup
    2. Version numbers                     | Nomor versi
    3. Settings don't belong in the code   | Pengaturan tidak ditulis di kode
    4. Texts from outside                  | Teks dari luar
    5. logging instead of print            | logging, bukan print
    6. Saving without losing data          | Menyimpan tanpa kehilangan data
    7. Old files, new program              | File lama, program baru
    8. Trying again                        | Mencoba lagi
    9. Give me the clock                   | Berikan jamnya dari luar
   10. Commands and exit codes             | Perintah dan exit code
   11. The folders of a project            | Folder sebuah proyek
   12. Common mistakes                     | Kesalahan umum

Run this file:  python tool_basics.py
EN: You need Topic 39 (argparse, Path) and Topic 43 (functions as values, unittest).
ID: Kamu butuh Topik 39 (argparse, Path) dan Topik 43 (fungsi sebagai nilai, unittest).
"""

import argparse
import copy
import json
import logging
import os
import sys
import tempfile
import tomllib
from datetime import datetime, timedelta
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Works for me isn't enough
# EN: A script is for you, today, on this computer. A tool is for other people, next year, on their computers.
#     It needs settings, a diary of what happened, safe files, and honest error messages. The logic in the
#     middle stays the same.
# ID: Skrip itu untukmu, hari ini, di komputer ini. Alat itu untuk orang lain, tahun depan, di komputer
#     mereka. Ia butuh pengaturan, catatan tentang apa yang terjadi, file yang aman, dan pesan error yang
#     jujur. Logika di tengahnya tetap sama.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Version numbers
# EN: 1.4.2 means major.minor.patch. A repair makes 1.4.3, something new 1.5.0, and a change that breaks old
#     programs 2.0.0. Compare versions as tuples of numbers, never as texts: as texts, "1.9" is bigger than
#     "1.10".
# ID: 1.4.2 berarti major.minor.patch. Perbaikan menghasilkan 1.4.3, sesuatu yang baru 1.5.0, dan perubahan
#     yang merusak program lama 2.0.0. Bandingkan versi sebagai tuple angka, jangan sebagai teks: sebagai
#     teks, "1.9" lebih besar dari "1.10".
# ---------------------------------------------------------------------------
print("1.9" > "1.10", (1, 9) > (1, 10))                 # True False
print(tuple(int(part) for part in "1.10.0".split(".")))  # (1, 10, 0)


# ---------------------------------------------------------------------------
# 3. Settings don't belong in the code
# EN: Put them into a file like settings.toml, so nobody has to edit your program. tomllib.loads(text) turns
#     TOML into a dict with real types. A wrong file raises tomllib.TOMLDecodeError. Usually there are several
#     places, and the most specific one wins:
#         command line > environment variable > file > default in the program
#     A typo in a file must not be ignored silently. "prot = 9000" should be an error, otherwise you search for hours.
#     Passwords and keys never go into a file that you push to GitHub. Use environment variables for them
#     (os.environ is a dict of texts).
# ID: Taruh di file seperti settings.toml, supaya tidak ada yang perlu mengubah programmu. tomllib.loads(text)
#     mengubah TOML menjadi dict dengan tipe asli. File yang salah menghasilkan tomllib.TOMLDecodeError.
#     Biasanya ada beberapa tempat, dan yang paling khusus menang:
#         command line > environment variable > file > default di program
#     Salah ketik di file tidak boleh diabaikan diam-diam. "prot = 9000" harus menjadi error, kalau tidak,
#     kamu mencarinya berjam-jam.
#     Password dan key tidak pernah masuk ke file yang kamu push ke GitHub. Pakai environment variable untuk
#     itu (os.environ adalah dict berisi teks).
# ---------------------------------------------------------------------------
settings = tomllib.loads("""
# settings of the shop
port = 9000
debug = true
days = ["sat", "sun"]
""")
print(settings)                                         # {'port': 9000, 'debug': True, 'days': ['sat', 'sun']}
print("PATH" in os.environ, type(settings["port"]).__name__)  # True int


# ---------------------------------------------------------------------------
# 4. Texts from outside
# EN: bool("false") is True, because only the empty text is False! So write down which words mean yes and no.
#     And careful: isinstance(True, int) is True, so test for bool before int. type(x) is type(y) compares
#     exactly.
# ID: bool("false") adalah True, karena hanya teks kosong yang False! Jadi tuliskan kata mana yang berarti ya
#     dan tidak. Dan hati-hati: isinstance(True, int) adalah True, jadi periksa bool sebelum int. type(x) is
#     type(y) membandingkan dengan tepat.
# ---------------------------------------------------------------------------
print(bool("false"), isinstance(True, int), type(True) is type(1))  # True True False
print([part.strip() for part in "a, b,,c".split(",") if part.strip()])  # ['a', 'b', 'c']


# ---------------------------------------------------------------------------
# 5. logging instead of print
# EN: print is for the result, logging is for the diary. Every message has a level: DEBUG < INFO < WARNING <
#     ERROR. A logger passes messages to its handlers, and every handler decides from which level on it
#     writes, and where:
#         logging.FileHandler(path, encoding="utf-8")     into a file
#         logging.StreamHandler()                         on the screen (stderr)
#     logging.getLogger("name") always returns the SAME logger for the same name. So if you add handlers
#     twice, every message appears twice.
#     Write logger.info("price of %s", name): the text is only put together if somebody wants to read it.
# ID: print untuk hasil, logging untuk catatan. Setiap pesan punya level: DEBUG < INFO < WARNING < ERROR.
#     Logger meneruskan pesan ke handler-handler-nya, dan setiap handler menentukan mulai level mana ia
#     menulis, dan ke mana: FileHandler ke file, StreamHandler ke layar (stderr). logging.getLogger("name")
#     selalu mengembalikan logger yang SAMA untuk nama yang sama. Jadi kalau handler ditambahkan dua kali,
#     setiap pesan muncul dua kali. Tulis logger.info("price of %s", name): teksnya baru disusun kalau ada
#     yang ingin membacanya.
# ---------------------------------------------------------------------------
logger = logging.getLogger("lesson")
logger.setLevel(logging.DEBUG)                                     # what the logger lets through / yang diteruskan logger
screen = logging.StreamHandler(sys.stdout)
screen.setLevel(logging.INFO)                                      # what this handler writes / yang ditulis handler ini
screen.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
logger.addHandler(screen)
logger.debug("nobody sees this on the screen")
logger.warning("the milk is empty")                                # WARNING | the milk is empty
print(logger is logging.getLogger("lesson"), len(logger.handlers))  # True 1
for handler in list(logger.handlers):                              # a copy of the list, because it changes / salinan list, karena isinya berubah
    logger.removeHandler(handler)
    handler.close()


# ---------------------------------------------------------------------------
# 6. Saving without losing data
# EN: open(path, "w") empties the file immediately. If the program crashes now, everything is gone. So write
#     into a NEW file first, and when it is complete, os.replace(new, path) puts it in the old place in one
#     step. try ... finally cleans up, whatever happens. unlink(missing_ok=True) deletes a file, or does
#     nothing if it isn't there.
# ID: open(path, "w") langsung mengosongkan file. Kalau program crash sekarang, semuanya hilang. Jadi tulis
#     dulu ke file BARU, dan setelah lengkap, os.replace(new, path) meletakkannya di tempat yang lama dalam
#     satu langkah. try ... finally membereskan, apa pun yang terjadi. unlink(missing_ok=True) menghapus file,
#     atau tidak melakukan apa-apa kalau file-nya tidak ada.
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "data.json"
    path.write_text('{"old": 1}', encoding="utf-8")
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"a": 1, "b": {2, 3}}, file)                 # a set isn't JSON: TypeError in the middle / set bukan JSON: TypeError di tengah
    except TypeError:
        print(repr(path.read_text(encoding="utf-8")))   # '{"a": 1, "b": '
    print(path.with_name(path.name + ".new").name)      # data.json.new


# ---------------------------------------------------------------------------
# 7. Old files, new program
# EN: Version 2 of your program wants prices, but the files of version 1 only have names. Write the version
#     into every file, and keep one small function per step: 1 -> 2, 2 -> 3. Then a very old file simply walks
#     through all of them. copy.deepcopy copies the inner lists and dicts, too.
# ID: Versi 2 programmu butuh harga, tapi file dari versi 1 hanya berisi nama. Tulis versinya di setiap file,
#     dan simpan satu fungsi kecil per langkah: 1 -> 2, 2 -> 3. File yang sangat lama tinggal melewati
#     semuanya. copy.deepcopy juga menyalin list dan dict di dalamnya.
# ---------------------------------------------------------------------------
steps = [lambda number: number * 10, lambda number: number + 1]
number = 5
for step in steps[1 - 1:]:                                         # from version 1 on / mulai dari versi 1
    number = step(number)
print(number)                                           # 51
data = {"menu": ["teh"]}
other = copy.deepcopy(data)
other["menu"].append("kopi")
print(data)                                             # {'menu': ['teh']}


# ---------------------------------------------------------------------------
# 8. Trying again
# EN: The network fails sometimes, and a second later it works again. So try again, but politely: wait 1, 2,
#     4, 8 seconds ("exponential backoff"). Only for errors that can go away, like ConnectionError and
#     TimeoutError. A ValueError stays a ValueError. A lonely `raise` inside except sends the same error on.
# ID: Jaringan kadang gagal, dan sedetik kemudian berfungsi lagi. Jadi coba lagi, tapi dengan sopan: tunggu 1,
#     2, 4, 8 detik ("exponential backoff"). Hanya untuk error yang bisa hilang sendiri, seperti
#     ConnectionError dan TimeoutError. ValueError tetap ValueError. `raise` tanpa apa-apa di dalam except
#     meneruskan error yang sama.
# ---------------------------------------------------------------------------
print([2 ** number for number in range(5)])             # [1, 2, 4, 8, 16]


# ---------------------------------------------------------------------------
# 9. Give me the clock
# EN: A function that calls datetime.now() inside gives another result every day, so you can't test it. Let
#     the caller pass `now`, `send` or `sleep` as a parameter. The real program passes the real ones, a test
#     passes fakes: a fixed time, a function that only writes into a list. This idea is called dependency
#     injection. Two datetimes minus each other give a timedelta, and timedelta // timedelta is a whole
#     number.
# ID: Fungsi yang memanggil datetime.now() di dalamnya memberi hasil berbeda setiap hari, jadi tidak bisa
#     diuji. Biarkan pemanggilnya memberikan `now`, `send`, atau `sleep` sebagai parameter. Program aslinya
#     memberikan yang asli, tes memberikan tiruan: waktu yang tetap, atau fungsi yang hanya menulis ke list.
#     Ide ini bernama dependency injection. Dua datetime yang dikurangkan menghasilkan timedelta, dan
#     timedelta // timedelta adalah bilangan bulat.
# ---------------------------------------------------------------------------
def greeting(now):
    return "Good morning" if now.hour < 12 else "Hello"


print(greeting(datetime(2026, 1, 1, 9)), greeting(datetime(2026, 1, 1, 15)))  # Good morning Hello
waits = []
sleep = waits.append                                               # a fake sleep: it only takes notes / sleep tiruan: hanya mencatat
sleep(2)
print(waits, timedelta(hours=5, minutes=59) // timedelta(hours=1))  # [2] 5


# ---------------------------------------------------------------------------
# 10. Commands and exit codes
# EN: git add, git push: programs with several commands. In argparse these are subparsers, and options.command
#     tells you which one was used (dest="command"). When a program ends, it leaves a number: 0 = fine,
#     everything else = a problem. Other programs only see this number. sys.exit(number) sets it, and raises a
#     SystemExit. argparse uses 2 for wrong usage. Errors belong on stderr: print(..., file=sys.stderr). Then
#     `python tool.py list > menu.txt` only puts the result into the file.
# ID: git add, git push: program dengan beberapa perintah. Di argparse ini disebut subparser, dan
#     options.command memberi tahu perintah mana yang dipakai (dest="command"). Saat program selesai, ia
#     meninggalkan sebuah angka: 0 = baik, selain itu = ada masalah. Program lain hanya melihat angka ini.
#     sys.exit(angka) mengaturnya, dan menghasilkan SystemExit. argparse memakai 2 untuk pemakaian yang salah.
#     Error masuk ke stderr: print(..., file=sys.stderr). Jadi `python tool.py list > menu.txt` hanya
#     memasukkan hasilnya ke file.
# ---------------------------------------------------------------------------
parser = argparse.ArgumentParser(prog="library")
commands = parser.add_subparsers(dest="command", required=True)
borrow = commands.add_parser("borrow")
borrow.add_argument("title")
borrow.add_argument("days", type=int)
commands.add_parser("status")
options = parser.parse_args(["borrow", "Dune", "14"])
print(options.command, options.title, options.days)     # borrow Dune 14
try:
    sys.exit(3)
except SystemExit as stop:
    print("exit code", stop.code)                       # exit code 3


# ---------------------------------------------------------------------------
# 11. The folders of a project
# EN:     my-tool/
#             README.md               what it is, how to install it, how to use it
#             pyproject.toml          name, version, which Python, which command starts it
#             src/my_tool/            the package: a folder with __init__.py
#                 __init__.py
#                 main.py             def main(): ... return 0
#                 __main__.py         runs when somebody types: python -m my_tool
#             tests/test_main.py
#     [project.scripts] my-tool = "my_tool.main:main" means: the command my-tool calls main() in
#     my_tool/main.py, and the returned number becomes the exit code. In the project folder, `python -m pip
#     install -e .` installs it so that your changes work immediately (it needs the internet once).
#     path.rglob("*") goes through all folders, path.parent.mkdir(parents=True, exist_ok=True) creates what is
#     missing.
# ID: Struktur folder di atas: README.md menjelaskan apa ini, cara menginstal, dan cara memakainya;
#     pyproject.toml berisi nama, versi, Python yang dibutuhkan, dan perintah yang menjalankannya; src/my_tool
#     adalah package-nya, sebuah folder dengan __init__.py; __main__.py berjalan saat seseorang mengetik
#     python -m my_tool. [project.scripts] my-tool = "my_tool.main:main" berarti: perintah my-tool memanggil
#     main() di my_tool/main.py, dan angka yang dikembalikan menjadi exit code-nya. Di folder proyeknya,
#     `python -m pip install -e .` menginstalnya sehingga perubahanmu langsung berlaku (butuh internet
#     sekali). path.rglob("*") menelusuri semua folder, path.parent.mkdir(parents=True, exist_ok=True) membuat
#     folder yang belum ada.
# ---------------------------------------------------------------------------
project = tomllib.loads("""
[project]
name = "my-tool"
version = "0.1.0"

[project.scripts]
my-tool = "my_tool.main:main"
""")
print(project["project"]["scripts"])                    # {'my-tool': 'my_tool.main:main'}
print("my-tool".replace("-", "_"))                      # my_tool


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - except Exception: pass. The program goes on, and nobody ever learns why the result is wrong. Log it at least.
#     - A password in the code. Deleting it later doesn't help: it stays in the git history.
#     - Paths like C:\\Users\\Ani\\data.json in the code. They only exist on one computer.
#     - One main.py with 2000 lines. Put the logic into functions without print and input, then you can test it.
#     - Building all of this for a script that you need once. Start small, and add a part when you miss it.
# ID: - except Exception: pass. Programnya jalan terus, dan tidak ada yang pernah tahu kenapa hasilnya salah.
#     Minimal catat.
#     - Password di dalam kode. Menghapusnya nanti tidak membantu: ia tetap ada di riwayat git.
#     - Path seperti C:\\Users\\Ani\\data.json di dalam kode. Path itu hanya ada di satu komputer.
#     - Satu main.py berisi 2000 baris. Taruh logikanya di fungsi tanpa print dan input, supaya bisa diuji.
#     - Membuat semua ini untuk skrip yang hanya kamu butuhkan sekali. Mulai dari yang kecil, dan tambahkan
#       bagian saat kamu membutuhkannya.
# ---------------------------------------------------------------------------
