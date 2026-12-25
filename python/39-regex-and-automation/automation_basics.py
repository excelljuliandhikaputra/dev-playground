"""
Topic 39 - Regex & Automation: Let the Computer Do the Boring Part
Topik 39 - Regex & Otomasi: Biarkan Komputer Mengerjakan yang Membosankan
=========================================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. A pattern instead of a word         | Pola, bukan kata
    2. The building blocks                 | Bahan-bahannya
    3. How many?                           | Berapa banyak?
    4. Groups: cut out the parts           | Group: memotong bagiannya
    5. Find all                            | Temukan semua
    6. Replace                             | Ganti
    7. Is the WHOLE text right?            | Apakah SELURUH teksnya benar?
    8. Greedy and modest                   | Rakus dan secukupnya
    9. Files and folders                   | File dan folder
   10. Plan first, then move               | Rencanakan dulu, baru pindahkan
   11. Your own command: argparse          | Perintah buatanmu: argparse
   12. When not to use it                  | Kapan tidak memakainya

Run this file:  python automation_basics.py
EN: Only plain Python, nothing to install. The files of this lesson live in a temporary folder.
ID: Hanya Python biasa, tidak perlu instal apa pun. File di materi ini berada di folder sementara.
"""

import argparse
import re
import tempfile
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. A pattern instead of a word
# EN: "Is there a year in this text?" You can't answer that with `in`, because you don't know which
#     year. A regular expression (regex) describes what it LOOKS like: \d means a digit.
#     re.search gives a match, or None. match.group() is the text that was found.
#     Always write r"..." (raw): then Python leaves the backslashes alone.
# ID: "Apakah ada tahun di teks ini?" Itu tidak bisa dijawab dengan `in`, karena kamu tidak tahu
#     tahun yang mana. Regular expression (regex) menjelaskan BENTUKNYA: \d berarti satu angka.
#     re.search memberi sebuah match, atau None. match.group() adalah teks yang ditemukan.
#     Selalu tulis r"..." (raw): dengan begitu Python tidak mengutak-atik backslash-nya.
# ---------------------------------------------------------------------------
text = "The exam is on 2026-12-28 in room 5."
match = re.search(r"\d\d\d\d", text)
print(match.group())                                    # 2026
print(re.search(r"\d\d\d\d", "no year here"))           # None


# ---------------------------------------------------------------------------
# 2. The building blocks
# EN:  \d  a digit                    [abc]   one of a, b, c
#      \w  a letter, digit or _       [A-Z]   one capital letter
#      \s  a space, tab or new line   [^,]    anything except a comma
#      .   any character              ^  $    start and end of the text
#      \D  \W  \S  the opposites      \b      the edge of a word
#      A character with a special meaning needs a backslash:  \.  \(  \)  \+  \?
# ID:  Lihat tabel di atas: angka, huruf, spasi, karakter apa pun, salah satu dari, apa pun kecuali,
#      awal dan akhir teks, tepi sebuah kata. Huruf besar berarti kebalikannya.
#      Karakter yang punya arti khusus butuh backslash:  \.  \(  \)  \+  \?
# ---------------------------------------------------------------------------
print(re.search(r"room \d", text).group())              # room 5
print(re.search(r"[A-Z]\w\w", "my name is Ani").group())  # Ani
print(re.search(r"\d.\d", "v1x2 or 3.5").group(), re.search(r"\d\.\d", "v1x2 or 3.5").group())  # 1x2 3.5


# ---------------------------------------------------------------------------
# 3. How many?
# EN:  +  one or more     *  zero or more     ?  zero or one     {4}  exactly 4     {2,3}  2 or 3
#      It always belongs to the block directly in front of it.
# ID:  +  satu atau lebih   *  nol atau lebih   ?  nol atau satu   {4}  tepat 4   {2,3}  2 atau 3
#      Selalu berlaku untuk bahan tepat di depannya.
# ---------------------------------------------------------------------------
print(re.search(r"\d{4}-\d{2}-\d{2}", text).group())    # 2026-12-28
print(re.search(r"colou?r", "my favourite color").group())  # color
print(re.search(r"Rp ?\d+", "price: Rp12000").group(), "|", re.search(r"Rp ?\d+", "price: Rp 500").group())  # Rp12000 | Rp 500


# ---------------------------------------------------------------------------
# 4. Groups: cut out the parts
# EN: Round brackets cut the match into parts. group(1) is the first pair of brackets, groups() gives
#     all of them as a tuple. That tuple can be unpacked. Check for None BEFORE you use a match.
# ID: Kurung bulat memotong match menjadi beberapa bagian. group(1) adalah pasangan kurung pertama,
#     groups() memberi semuanya sebagai tuple. Tuple itu bisa dibongkar. Periksa None SEBELUM
#     memakai sebuah match.
# ---------------------------------------------------------------------------
match = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
print(match.group(), match.group(1), match.groups())    # 2026-12-28 2026 ('2026', '12', '28')

line = "Budi Santoso: 87"
match = re.search(r"(.+): (\d+)", line)
if match is not None:
    name, score = match.groups()
    print(name, int(score) + 1)                         # Budi Santoso 88

# EN: A longer text is handled line by line. splitlines() cuts it at every line break.
# ID: Teks yang lebih panjang dikerjakan baris demi baris. splitlines() memotongnya di setiap ganti baris.
lines = "Ani: 90\nabsent\nBudi: 87"
for line in lines.splitlines():
    print(line, "|", re.fullmatch(r"(.+): (\d+)", line) is not None)
    # Ani: 90 | True
    # absent | False
    # Budi: 87 | True


# ---------------------------------------------------------------------------
# 5. Find all
# EN: re.findall gives a list of all matches. Careful: with ONE pair of brackets you only get the part
#     in brackets, with several pairs you get tuples. \b stops a match in the middle of a longer word.
# ID: re.findall memberi list berisi semua match. Hati-hati: dengan SATU pasang kurung kamu hanya
#     mendapat bagian di dalam kurung, dengan beberapa pasang kamu mendapat tuple. \b mencegah match
#     di tengah kata yang lebih panjang.
# ---------------------------------------------------------------------------
prices = "coffee 12000, tea 5000, table12 is free"
print(re.findall(r"\d+", prices))                       # ['12000', '5000', '12']
print(re.findall(r"\b\d+\b", prices))                   # ['12000', '5000']
print(re.findall(r"(\w+) (\d+)", prices))               # [('coffee', '12000'), ('tea', '5000')]


# ---------------------------------------------------------------------------
# 6. Replace
# EN: re.sub(pattern, new, text) replaces every match. In `new`, \1 is the text of the first pair of
#     brackets.
# ID: re.sub(pola, baru, teks) mengganti setiap match. Di dalam `baru`, \1 adalah teks dari pasangan
#     kurung pertama.
# ---------------------------------------------------------------------------
print(re.sub(r"\s+", " ", "too   many \n spaces"))      # too many spaces
print(re.sub(r"\D", "", "Rp 12.000,-"))                 # 12000
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", text))  # The exam is on 28/12/2026 in room 5.


# ---------------------------------------------------------------------------
# 7. Is the WHOLE text right?
# EN: search is happy if the pattern is somewhere inside. To check what someone typed, use fullmatch:
#     nothing may be left over in front or behind.
# ID: search sudah puas kalau polanya ada di mana saja di dalam teks. Untuk memeriksa ketikan
#     seseorang, pakai fullmatch: tidak boleh ada sisa di depan atau di belakang.
# ---------------------------------------------------------------------------
for typed in ("60115", "60115 Surabaya", "6011"):
    print(repr(typed), re.search(r"\d{5}", typed) is not None, re.fullmatch(r"\d{5}", typed) is not None)
    # '60115' True True
    # '60115 Surabaya' True False
    # '6011' False False


# ---------------------------------------------------------------------------
# 8. Greedy and modest
# EN: + and * take as MUCH as possible. With a ? behind them they take as LITTLE as possible.
# ID: + dan * mengambil SEBANYAK mungkin. Dengan ? di belakangnya, mereka mengambil SESEDIKIT mungkin.
# ---------------------------------------------------------------------------
quotes = 'He said "yes" and then "no".'
print(re.findall(r'"(.+)"', quotes))                    # ['yes" and then "no']
print(re.findall(r'"(.+?)"', quotes))                   # ['yes', 'no']


# ---------------------------------------------------------------------------
# 9. Files and folders
# EN: A Path knows its name, stem (without the ending) and suffix (the ending). iterdir() lists one
#     folder, glob("*.pdf") only what fits, rglob("*") also looks into all subfolders. The order can
#     differ between computers, so use sorted(). Paths are joined with / .
# ID: Path tahu name, stem (tanpa akhiran), dan suffix (akhirannya). iterdir() membaca satu folder,
#     glob("*.pdf") hanya yang cocok, rglob("*") juga masuk ke semua subfolder. Urutannya bisa
#     berbeda di setiap komputer, jadi pakai sorted(). Path digabung dengan / .
# ---------------------------------------------------------------------------
temporary = tempfile.TemporaryDirectory()       # is deleted at the end / dihapus di akhir
folder = Path(temporary.name)
(folder / "old").mkdir()
for name in ("report.pdf", "photo.JPG", "notes.txt", "old/report.pdf"):
    (folder / name).write_text("hello")

path = folder / "photo.JPG"
print(path.name, path.stem, path.suffix, path.suffix.lower())  # photo.JPG photo .JPG .jpg
print(sorted(item.name for item in folder.iterdir() if item.is_file()))  # ['notes.txt', 'photo.JPG', 'report.pdf']
print([item.name for item in folder.iterdir() if item.is_dir()])  # ['old']
print(len(list(folder.glob("*.pdf"))), len(list(folder.rglob("*.pdf"))))  # 1 2


# ---------------------------------------------------------------------------
# 10. Plan first, then move
# EN: A script that moves 500 files wrongly is faster than you can look. Therefore three habits:
#     1. First only make a PLAN and print it. This is called a dry run.
#     2. Never write over an existing file: check target.exists(). On Mac and Linux, rename replaces
#        a file without asking!
#     3. Try it on a COPY of a folder.
# ID: Script yang salah memindahkan 500 file bekerja lebih cepat daripada matamu. Karena itu, tiga
#     kebiasaan:
#     1. Pertama hanya buat RENCANA lalu print. Ini disebut dry run.
#     2. Jangan pernah menimpa file yang ada: periksa target.exists(). Di Mac dan Linux, rename
#        mengganti file tanpa bertanya!
#     3. Coba dulu di SALINAN folder.
# ---------------------------------------------------------------------------
def backup_plan(folder, really=False):
    plan = []
    for path in sorted(folder.glob("*.txt")):
        target = folder / "old" / path.name
        if target.exists():
            continue
        plan.append((path.name, f"old/{path.name}"))
        if really:
            target.parent.mkdir(exist_ok=True)
            path.rename(target)
    return plan


print(backup_plan(folder), (folder / "notes.txt").exists())  # [('notes.txt', 'old/notes.txt')] True
print(backup_plan(folder, really=True), (folder / "notes.txt").exists())  # [('notes.txt', 'old/notes.txt')] False
print(backup_plan(folder))                              # []
temporary.cleanup()


# ---------------------------------------------------------------------------
# 11. Your own command: argparse
# EN: argparse reads what stands behind `python tool.py`. A name without dashes is required, a name
#     with -- is optional. action="store_true" makes a switch: False, unless you write it. You also
#     get a help page for free:  python tool.py --help
#     Here a list plays the role of the terminal. In a real tool you write parser.parse_args().
# ID: argparse membaca apa yang ada di belakang `python tool.py`. Nama tanpa tanda minus wajib diisi,
#     nama dengan -- boleh tidak ada. action="store_true" membuat sakelar: False, kecuali kamu
#     menulisnya. Kamu juga mendapat halaman bantuan gratis:  python tool.py --help
#     Di sini sebuah list berperan sebagai terminal. Di program sungguhan: parser.parse_args().
# ---------------------------------------------------------------------------
parser = argparse.ArgumentParser(description="Tidy a folder.")
parser.add_argument("folder", type=Path)
parser.add_argument("--really", action="store_true", help="move the files, not only show the plan")
parser.add_argument("--limit", type=int, default=100)
args = parser.parse_args(["Downloads", "--limit", "5"])
print(args.folder, args.really, args.limit)             # Downloads False 5


# ---------------------------------------------------------------------------
# 12. When not to use it
# EN: - A fixed word: `in`, .startswith(), .replace() and .split(",") are easier to read.
#     - CSV, JSON, HTML, dates: use csv, json, a parser, datetime. They know all special cases.
#     - "Is this a real e-mail address?" No pattern can tell. Send an e-mail.
#     Common mistakes: forgetting r"...", forgetting the backslash in \. , using a match without
#     checking for None, and search where you meant fullmatch.
#     Build a pattern in small steps, and test it on regex101.com (choose "Python").
# ID: - Kata yang tetap: `in`, .startswith(), .replace(), dan .split(",") lebih mudah dibaca.
#     - CSV, JSON, HTML, tanggal: pakai csv, json, parser, datetime. Mereka tahu semua kasus khusus.
#     - "Apakah alamat e-mail ini benar-benar ada?" Tidak ada pola yang tahu. Kirim e-mail.
#     Kesalahan umum: lupa r"...", lupa backslash di \. , memakai match tanpa memeriksa None, dan
#     memakai search padahal maksudnya fullmatch.
#     Susun pola sedikit demi sedikit, dan uji di regex101.com (pilih "Python").
# ---------------------------------------------------------------------------
