"""
Topic 67 - Safe Programs
Topik 67 - Program yang Aman
============================
EN: Topics covered in this lesson file. Read it before safe_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum safe_exercises_unsolved.py.

    1. Everything from outside can be wrong | Semua yang dari luar bisa salah
    2. Say what is allowed                | Katakan apa yang diizinkan
    3. Secrets                            | Rahasia
    4. Who may do this?                   | Siapa yang boleh melakukan ini?
    5. Data is not code (SQL)             | Data bukan kode (SQL)
    6. Stay in your folder                | Tetap di foldermu
    7. Text in a web page                 | Teks di halaman web
    8. Files from strangers               | File dari orang asing
    9. Only the fields that you expect    | Hanya field yang kamu harapkan
   10. Programs that read programs        | Program yang membaca program
   11. Common mistakes                    | Kesalahan umum

Run this file:  python safe_basics.py
EN: You need Topic 13 (SQL) and Topic 24 (recursion). Topic 29 (web app) helps. It is about protecting your
    own programs, and goes well with a course about information security.
ID: Kamu butuh Topik 13 (SQL) dan Topik 24 (rekursi). Topik 29 (web app) membantu. Isinya tentang melindungi
    programmu sendiri, dan cocok sebagai teman kuliah Keamanan Informasi.
"""

import ast
import html
import json
import re
import sqlite3
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Everything from outside can be wrong
# EN: Forms, addresses, files, JSON, even the name of an uploaded file: somebody else decides what is in it.
#     Most visitors make honest mistakes, a few try things on purpose. The same checks help against both.
#     Check at the border, where the data comes in, and on the server: checks in the browser can be switched
#     off.
# ID: Formulir, alamat, file, JSON, bahkan nama file yang diunggah: orang lain yang menentukan isinya.
#     Kebanyakan pengunjung melakukan kesalahan yang jujur, sebagian kecil sengaja mencoba-coba. Pemeriksaan
#     yang sama membantu untuk keduanya. Periksa di perbatasan, tempat datanya masuk, dan di server:
#     pemeriksaan di browser bisa dimatikan.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Say what is allowed
# EN: A list of forbidden signs is never complete. A list of allowed signs is. re.fullmatch checks the whole
#     text. Careful: $ in re.match also accepts a line break at the end, and isdigit() accepts digits from
#     other alphabets.
# ID: Daftar tanda yang dilarang tidak pernah lengkap. Daftar tanda yang diizinkan selalu lengkap.
#     re.fullmatch memeriksa seluruh teks. Hati-hati: $ di re.match juga menerima baris baru di akhir, dan
#     isdigit() menerima angka dari alfabet lain.
# ---------------------------------------------------------------------------
print(bool(re.match(r"[a-z]+$", "ani\n")), bool(re.fullmatch(r"[a-z]+", "ani\n")))  # True False
print("\u0663".isdigit(), bool(re.fullmatch(r"[0-9]", "\u0663")))    # an Arabic 3 / angka 3 Arab
print(bool(re.fullmatch(r"[A-Z]{2}[0-9]{3,5}", "IF2026")))           # {3,5}: 3 to 5 times / 3 sampai 5 kali


# ---------------------------------------------------------------------------
# 3. Secrets
# EN: Passwords and keys don't belong in the code: with git, they stay in the history forever, even if you
#     delete the line later. Read them from the environment (Topic 54). If a key was ever pushed, it is
#     burned: make a new one. Logs are read by many people, so hide secrets there too. re.sub can keep a part
#     of what it found: \1 is the first pair of brackets.
# ID: Password dan key tidak boleh ada di kode: dengan git, semuanya tersimpan di riwayat selamanya, meskipun
#     barisnya kamu hapus nanti. Baca dari environment (Topik 54). Kalau sebuah key pernah ter-push, anggap
#     sudah bocor: buat yang baru. Log dibaca banyak orang, jadi sembunyikan rahasia di sana juga. re.sub bisa
#     mempertahankan sebagian dari yang ditemukannya: \1 adalah pasangan kurung pertama.
# ---------------------------------------------------------------------------
print(re.sub(r"(phone=)[^\s&]*", r"\1***", "name=ani&phone=0812 ok"))  # name=ani&phone=*** ok
print(re.sub(r"(?:cat|dog)s?", "pet", "Cats and a dog", flags=re.IGNORECASE))  # (?:a|b) one of them, without a number / salah satunya, tanpa nomor


# ---------------------------------------------------------------------------
# 4. Who may do this?
# EN: Two different questions: who are you (login), and are you allowed to do this? The second one is
#     forgotten more often. If /note/17 shows your note, somebody will try /note/18. So check it at every
#     action. Begin with "nothing is allowed" and add what is. Then a forgotten rule locks somebody out, but
#     never lets a stranger in.
# ID: Dua pertanyaan yang berbeda: siapa kamu (login), dan apakah kamu boleh melakukan ini? Yang kedua lebih
#     sering terlupakan. Kalau /note/17 menampilkan catatanmu, seseorang akan mencoba /note/18. Jadi periksa
#     di setiap aksi. Mulai dari "tidak ada yang diizinkan" lalu tambahkan yang boleh. Maka aturan yang
#     terlupa membuat seseorang terkunci di luar, tapi tidak pernah membiarkan orang asing masuk.
# ---------------------------------------------------------------------------
may = set()
may |= {"read"}                                                      # |= adds all of them / menambahkan semuanya
print("read" in may, "delete" in may)                   # True False


# ---------------------------------------------------------------------------
# 5. Data is not code (SQL injection)
# EN: If you put a text from outside into an SQL command, a part of the text can become a part of the command.
#     With ? the database gets the command and the data separately, and the text stays a text. A ? only works
#     for values. For the name of a column, compare it with a list of allowed names first.
# ID: Kalau kamu memasukkan teks dari luar ke dalam perintah SQL, sebagian teksnya bisa menjadi bagian dari
#     perintahnya. Dengan ? database menerima perintah dan datanya secara terpisah, dan teksnya tetap teks.
#     Tanda ? hanya bekerja untuk nilai. Untuk nama kolom, bandingkan dulu dengan daftar nama yang diizinkan.
# ---------------------------------------------------------------------------
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE notes(owner TEXT, text TEXT)")
conn.executemany("INSERT INTO notes VALUES (?, ?)", [("ani", "buy rice"), ("budi", "private!")])
typed = "x' OR 'a' = 'a"
print("put together / digabung:", conn.execute("SELECT text FROM notes WHERE owner = '" + typed + "'").fetchall())  # put together / digabung: [('buy rice',), ('private!',)]
print("with ? / dengan ?:", conn.execute("SELECT text FROM notes WHERE owner = ?", (typed,)).fetchall())  # with ? / dengan ?: []
print(conn.execute("SELECT instr('good morning', 'morn'), instr('good', 'x')").fetchone())  # the place, or 0 / tempatnya, atau 0
conn.close()


# ---------------------------------------------------------------------------
# 6. Stay in your folder (path traversal)
# EN: ".." means one folder up. And folder / "/other/file" throws the folder away completely, if the second
#     part is an absolute path. So put the path together, let resolve() calculate where it really ends (it
#     also follows links), and then ask is_relative_to. Comparing the beginning of the texts isn't enough.
# ID: ".." berarti satu folder ke atas. Dan folder / "/lain/file" membuang foldernya sama sekali, kalau bagian
#     kedua adalah path absolut. Jadi gabungkan path-nya, biarkan resolve() menghitung di mana ia sebenarnya
#     berakhir (ia juga mengikuti link), lalu tanyakan is_relative_to. Membandingkan awal teksnya saja tidak
#     cukup.
# ---------------------------------------------------------------------------
base = Path("uploads").resolve()
for name in ("a.txt", "../a.txt", "../uploads-old/a.txt"):
    path = (base / name).resolve()
    print(name, "| startswith:", str(path).startswith(str(base)), "| is_relative_to:", path.is_relative_to(base))


# ---------------------------------------------------------------------------
# 7. Text in a web page (XSS)
# EN: A browser can't know which part of a page came from a visitor. html.escape turns < and > and quotes into
#     signs that are only shown. It must happen when you write the page, for every text from outside. A link
#     is special: also after escape, an address that begins with javascript: would run code. So allow only
#     http:// and https://.
# ID: Browser tidak bisa tahu bagian mana dari sebuah halaman yang datang dari pengunjung. html.escape
#     mengubah < dan > dan tanda kutip menjadi tanda yang hanya ditampilkan. Ini harus dilakukan saat kamu
#     menulis halamannya, untuk setiap teks dari luar. Link itu khusus: juga setelah escape, alamat yang
#     diawali javascript: akan menjalankan kode. Jadi izinkan hanya http:// dan https://.
# ---------------------------------------------------------------------------
print(html.escape('<b>"Hi" & bye</b>'))                 # &lt;b&gt;&quot;Hi&quot; &amp; bye&lt;/b&gt;
print("HTTP://a.id".lower().startswith(("http://", "https://")))     # a tuple: one of them is enough / tuple: cukup salah satunya


# ---------------------------------------------------------------------------
# 8. Files from strangers
# EN: The name of a file says nothing about its content. Most kinds of files begin with fixed bytes, so
#     compare them. Limit the size, otherwise one visitor fills your disk. And save it under a new name that
#     you made yourself, in a folder from which nothing is executed.
# ID: Nama sebuah file tidak mengatakan apa pun tentang isinya. Kebanyakan jenis file diawali byte yang tetap,
#     jadi bandingkan. Batasi ukurannya, kalau tidak, satu pengunjung bisa memenuhi disk-mu. Dan simpan dengan
#     nama baru buatanmu sendiri, di folder yang isinya tidak pernah dijalankan.
# ---------------------------------------------------------------------------
print(Path("song.mp3.EXE").suffix, Path("README").suffix == "", b"GIF89a...".startswith(b"GIF8"))  # .EXE True True


# ---------------------------------------------------------------------------
# 9. Only the fields that you expect
# EN: JSON from outside can contain more than you asked for. If you save everything, a visitor can add
#     "is_admin": true. So take only the keys that you know, and check every type. In Python, True is also an
#     int, so compare with type(...) is int. Limit the length first, before you do anything expensive.
# ID: JSON dari luar bisa berisi lebih dari yang kamu minta. Kalau semuanya disimpan, pengunjung bisa
#     menambahkan "is_admin": true. Jadi ambil hanya key yang kamu kenal, dan periksa setiap tipenya. Di
#     Python, True juga sebuah int, jadi bandingkan dengan type(...) is int. Batasi panjangnya dulu, sebelum
#     melakukan sesuatu yang berat.
# ---------------------------------------------------------------------------
print(isinstance(True, int), type(True) is int)         # True False
print({"name"} <= {"name", "age"} <= {"name", "age", "tags"})        # <= between sets: everything is also in the other one / semuanya juga ada di yang lain
try:
    json.loads("{broken")
except ValueError as error:
    print("ValueError:", error)                                      # JSONDecodeError is a kind of ValueError / sejenis ValueError


# ---------------------------------------------------------------------------
# 10. Programs that read programs (ast)
# EN: eval runs any code, so never give it a text from outside. ast.parse only reads: it turns the text into a
#     tree. Every node has a kind: Constant (a value), BinOp (left, op, right), UnaryOp (op, operand), Name
#     (id), Call (func, args, keywords), Attribute (value, attr), Assign (targets, value), JoinedStr (an
#     f-string). ast.dump shows you the tree, and ast.walk visits all nodes. A linter or a security scanner
#     works exactly like this.
# ID: eval menjalankan kode apa pun, jadi jangan pernah memberinya teks dari luar. ast.parse hanya membaca: ia
#     mengubah teksnya menjadi pohon. Setiap node punya jenis: Constant (sebuah nilai), BinOp (left, op,
#     right), UnaryOp (op, operand), Name (id), Call (func, args, keywords), Attribute (value, attr), Assign
#     (targets, value), JoinedStr (f-string). ast.dump menampilkan pohonnya, dan ast.walk mengunjungi semua
#     node. Linter atau pemindai keamanan bekerja persis seperti ini.
# ---------------------------------------------------------------------------
print(ast.dump(ast.parse("-3 + x", mode="eval").body))
print([type(op).__name__ for op in (ast.Add(), ast.Sub(), ast.Mult(), ast.Div(), ast.USub())])
code = "total = add(1, 2, loud=True)\nbox.close()"
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.Assign):
        print("line / baris", node.lineno, "assigns / mengisi:", [target.id for target in node.targets])  # line / baris 1 assigns / mengisi: ['total']
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        print("line / baris", node.lineno, "calls / memanggil:", node.func.id, [(word.arg, word.value.value) for word in node.keywords])  # line / baris 1 calls / memanggil: add [('loud', True)]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        print("line / baris", node.lineno, "calls the method / memanggil method:", node.func.attr)  # line / baris 2 calls the method / memanggil method: close


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - A list of forbidden words. There is always one more way to write it.
#     - Repairing bad data (removing "../") instead of refusing it: "....//" becomes "../".
#     - Checking the login, but not whether this note belongs to this person.
#     - Trying these things on websites of other people. Test only your own programs, or those where the owner
#       agreed in writing. In Indonesia, the UU ITE forbids access without permission.
#     - Inventing your own encryption. Use the finished, well-tested tools.
#     - Showing the whole error message to a visitor. Write it into the log, and show a short text.
# ID: - Daftar kata terlarang. Selalu ada satu cara lagi untuk menulisnya.
#     - Memperbaiki data yang buruk (menghapus "../") alih-alih menolaknya: "....//" menjadi "../".
#     - Memeriksa login, tapi tidak memeriksa apakah catatan ini milik orang ini.
#     - Mencoba hal-hal ini di website orang lain. Uji hanya programmu sendiri, atau yang pemiliknya setuju
#       secara tertulis. Di Indonesia, UU ITE melarang akses tanpa izin.
#     - Menciptakan enkripsi sendiri. Pakai alat yang sudah jadi dan teruji.
#     - Menampilkan seluruh pesan error ke pengunjung. Tulis ke log, dan tampilkan teks singkat.
# ---------------------------------------------------------------------------
print("....//secret".replace("../", ""))                # ../secret
