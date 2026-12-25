"""
Topic 40 - Building a Whole App: Page, API, Database
Topik 40 - Membuat Aplikasi Utuh: Halaman, API, Database
========================================================
EN: Topics covered in this lesson file. Read it before task_app_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum task_app_unsolved.py.

    1. Three layers                        | Tiga lapisan
    2. Things and actions: REST            | Benda dan tindakan: REST
    3. Tables that survive a restart       | Tabel yang bertahan setelah restart
    4. Rows become dicts                   | Baris menjadi dict
    5. Filters that may be missing         | Filter yang boleh kosong
    6. Change only what was sent           | Ubah hanya yang dikirim
    7. Counting with conditions            | Menghitung dengan syarat
    8. Is this a real date?                | Apakah tanggal ini ada?
    9. True is a number                    | True itu angka
   10. A number at the end of the path     | Angka di akhir path
   11. Who can use your app?               | Siapa yang bisa memakai aplikasimu?
   12. Common mistakes                     | Kesalahan umum

Run this file:  python api_basics.py
EN: Only plain Python. You need Topic 13 (SQL) and Topic 29 (web app); Topic 34 helps.
ID: Hanya Python biasa. Kamu butuh Topik 13 (SQL) dan Topik 29 (web app); Topik 34 membantu.
"""

import sqlite3
from datetime import date


# ---------------------------------------------------------------------------
# 1. Three layers
# EN:  page (HTML, JavaScript)   shows things, sends JSON          runs in the browser
#      API (Python)              checks, decides, answers          runs on the server
#      database (SQLite)         remembers                         a file on the server
#      The page never touches the database. Everyone can send anything to your API, also without your
#      page, so the API checks EVERYTHING, even if the page has checked it already.
# ID:  halaman: menampilkan dan mengirim JSON (di browser). API: memeriksa, memutuskan, menjawab (di
#      server). Database: mengingat (sebuah file di server).
#      Halaman tidak pernah menyentuh database. Siapa pun bisa mengirim apa pun ke API-mu, juga tanpa
#      halamanmu, jadi API memeriksa SEMUANYA, walaupun halamannya sudah memeriksa.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 2. Things and actions: REST
# EN: The path names the THING, the method names the ACTION. Most APIs in the world work like this:
#         GET     /api/books        all books                 200
#         POST    /api/books        a new book                201 Created
#         PATCH   /api/books/7      change something in it    200
#         DELETE  /api/books/7      throw it away             204 No Content (the answer is empty)
#     And for mistakes:  400 bad data | 404 no such thing | 405 not with this method
#     Not good:  /api/deleteBook?id=7 . A GET must never change anything, because browsers and search
#     engines open links without asking.
# ID: Path menyebut BENDANYA, method menyebut TINDAKANNYA. Kebanyakan API di dunia bekerja seperti
#     ini (lihat tabel). Untuk kesalahan: 400 datanya buruk, 404 bendanya tidak ada, 405 tidak dengan
#     method ini. Yang kurang baik: /api/deleteBook?id=7 . GET tidak boleh mengubah apa pun, karena
#     browser dan mesin pencari membuka link tanpa bertanya.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 3. Tables that survive a restart
# EN: The app starts every day, but the tables may only be created once: IF NOT EXISTS. executescript
#     runs several statements, separated by ; .
# ID: Aplikasinya dijalankan setiap hari, tapi tabelnya hanya boleh dibuat sekali: IF NOT EXISTS.
#     executescript menjalankan beberapa perintah, dipisahkan ; .
# ---------------------------------------------------------------------------
conn = sqlite3.connect(":memory:")
for start in (1, 2):
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS authors (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            author_id INTEGER NOT NULL REFERENCES authors(id),
            title TEXT NOT NULL,
            pages INTEGER,
            read INTEGER NOT NULL DEFAULT 0
        );
    """)
    print("start", start, "ok")
    # start 1 ok
    # start 2 ok

with conn:
    conn.executemany("INSERT INTO authors (name) VALUES (?)", [("Tere Liye",), ("Dee Lestari",), ("Andrea Hirata",)])
    conn.executemany("INSERT INTO books (author_id, title, pages, read) VALUES (?, ?, ?, ?)",
                     [(1, "Bumi", 440, 1), (2, "Perahu Kertas", 444, 0), (1, "Hujan", 320, 0)])


# ---------------------------------------------------------------------------
# 4. Rows become dicts
# EN: The database gives tuples, JSON needs names. SQLite has no True and False, only 1 and 0, so
#     translate that too, with bool().
# ID: Database memberi tuple, JSON butuh nama. SQLite tidak punya True dan False, hanya 1 dan 0, jadi
#     terjemahkan itu juga, dengan bool().
# ---------------------------------------------------------------------------
row = conn.execute("SELECT id, title, read FROM books WHERE id = 1").fetchone()
print(row)                                              # (1, 'Bumi', 1)
print({"id": row[0], "title": row[1], "read": bool(row[2])})  # {'id': 1, 'title': 'Bumi', 'read': True}


# ---------------------------------------------------------------------------
# 5. Filters that may be missing
# EN: Sometimes the page wants all books, sometimes only one author, sometimes only unread ones. Collect
#     the conditions in one list and their values in another, and join them with AND. The text of the
#     conditions is written by YOU; what the user typed only goes into the values.
# ID: Kadang halaman meminta semua buku, kadang hanya satu penulis, kadang hanya yang belum dibaca.
#     Kumpulkan syaratnya di satu list dan nilainya di list lain, lalu sambung dengan AND. Teks
#     syaratnya KAMU yang menulis; yang diketik pengguna hanya masuk ke nilainya.
# ---------------------------------------------------------------------------
def find_books(author=None, shortest=None):
    conditions, values = [], []
    if author is not None:
        conditions.append("authors.name = ?")
        values.append(author)
    if shortest is not None:
        conditions.append("books.pages >= ?")
        values.append(shortest)
    sql = "SELECT books.title FROM books JOIN authors ON authors.id = books.author_id"
    if conditions:
        sql += " WHERE " + " AND ".join(conditions)
    return [title for (title,) in conn.execute(sql + " ORDER BY books.title", values)]


print(find_books())                                     # ['Bumi', 'Hujan', 'Perahu Kertas']
print(find_books(author="Tere Liye"))                   # ['Bumi', 'Hujan']
print(find_books(author="Tere Liye", shortest=400))     # ['Bumi']


# ---------------------------------------------------------------------------
# 6. Change only what was sent
# EN: PATCH sends only what changes, for example {"read": 1}. The same trick: collect "column = ?" and
#     the values. Danger: a column name can't be a ? . So never take the names from the data. Go through
#     YOUR list of allowed names and look which of them are in the data.
#     cursor.rowcount tells how many rows were changed: 0 means there is no such id.
# ID: PATCH hanya mengirim yang berubah, misalnya {"read": 1}. Triknya sama: kumpulkan "kolom = ?" dan
#     nilainya. Bahaya: nama kolom tidak bisa berupa ? . Jadi jangan pernah mengambil namanya dari data.
#     Telusuri daftar nama yang diizinkan buatanMU dan lihat mana yang ada di data.
#     cursor.rowcount memberi tahu berapa baris yang berubah: 0 berarti id itu tidak ada.
# ---------------------------------------------------------------------------
def change_book(book_id, changes):
    columns, values = [], []
    for name in ("title", "pages", "read"):
        if name in changes:
            columns.append(f"{name} = ?")
            values.append(changes[name])
    sql = f"UPDATE books SET {', '.join(columns)} WHERE id = ?"
    print(sql, (*values, book_id))
    with conn:
        cursor = conn.execute(sql, (*values, book_id))
    return cursor.rowcount


print(change_book(2, {"read": 1, "pages = 0 --": "hacker"}))  # 1
print(change_book(99, {"read": 1}))                     # 0


# ---------------------------------------------------------------------------
# 7. Counting with conditions
# EN: In SQLite a comparison gives 1 or 0, so SUM(condition) counts the rows where it is true. LEFT JOIN
#     keeps authors without books, but then the SUM is NULL: COALESCE(..., 0) makes it 0. CASE WHEN takes a
#     value only under a condition (otherwise NULL, which MIN and MAX ignore).
# ID: Di SQLite, perbandingan memberi 1 atau 0, jadi SUM(syarat) menghitung baris yang memenuhi. LEFT JOIN
#     mempertahankan penulis tanpa buku, tapi SUM-nya menjadi NULL: COALESCE(..., 0) menjadikannya 0.
#     CASE WHEN mengambil nilai hanya dengan syarat (selain itu NULL, yang diabaikan MIN dan MAX).
# ---------------------------------------------------------------------------
for line in conn.execute("""
        SELECT authors.name, COALESCE(SUM(books.read = 1), 0), COALESCE(SUM(books.pages > 400), 0),
               MIN(CASE WHEN books.read = 0 THEN books.title END)
        FROM authors LEFT JOIN books ON books.author_id = authors.id
        GROUP BY authors.id ORDER BY authors.name"""):
    print(line)
    # ('Andrea Hirata', 0, 0, None)
    # ('Dee Lestari', 1, 1, None)
    # ('Tere Liye', 1, 1, 'Hujan')


# ---------------------------------------------------------------------------
# 8. Is this a real date?
# EN: date.fromisoformat raises ValueError for a date that doesn't exist, and TypeError for something that
#     is not a text. But it also accepts other ways to write a date. .isoformat() turns the date back into
#     the normal text: if that is not what came in, it was written differently.
# ID: date.fromisoformat memunculkan ValueError untuk tanggal yang tidak ada, dan TypeError untuk sesuatu
#     yang bukan teks. Tapi ia juga menerima cara lain menulis tanggal. .isoformat() mengubah tanggal
#     kembali ke teks normal: kalau tidak sama dengan yang masuk, berarti cara menulisnya berbeda.
# ---------------------------------------------------------------------------
for text in ("2026-12-31", "2026-02-30", "20261231", None):
    try:
        print(repr(text), "->", date.fromisoformat(text).isoformat())
        # '2026-12-31' -> 2026-12-31
        # '20261231' -> 2026-12-31
    except (TypeError, ValueError) as error:
        print(repr(text), "->", type(error).__name__)
        # '2026-02-30' -> ValueError
        # None -> TypeError
print("2026-12-31" < "2027-01-01")                      # True
# EN: Dates written like this can be compared and sorted as plain text. That is why databases love them.
# ID: Tanggal yang ditulis begini bisa dibandingkan dan diurutkan sebagai teks biasa. Karena itu database
#     menyukainya.


# ---------------------------------------------------------------------------
# 9. True is a number
# EN: In Python True == 1. If your API wants true or false, 1 would slip through `value in (True, False)`.
#     isinstance(value, bool) is strict.
# ID: Di Python True == 1. Kalau API-mu meminta true atau false, 1 akan lolos dari
#     `value in (True, False)`. isinstance(value, bool) lebih ketat.
# ---------------------------------------------------------------------------
print(1 in (True, False), isinstance(1, bool), isinstance(True, bool))  # True False True


# ---------------------------------------------------------------------------
# 10. A number at the end of the path
# EN: rpartition cuts a text at the LAST separator, into exactly three parts. isdecimal() is True if a text
#     consists only of digits, so int() can't crash.
# ID: rpartition memotong teks di pemisah TERAKHIR, menjadi tepat tiga bagian. isdecimal() bernilai True
#     kalau teks hanya berisi angka, jadi int() tidak bisa crash.
# ---------------------------------------------------------------------------
print("/api/books/7".rpartition("/"))                   # ('/api/books', '/', '7')
print("/api/books".rpartition("/"))                     # ('/api', '/', 'books')
print("7".isdecimal(), "books".isdecimal(), "".isdecimal(), "-7".isdecimal())  # True False False False
conn.close()


# ---------------------------------------------------------------------------
# 11. Who can use your app?
# EN: The server listens on 127.0.0.1: only programs on your own PC reach it, not even your phone. That is on
#     purpose, because this app has no login. Before an app goes on the internet it needs accounts, https and
#     a real server program. Frameworks (Flask, FastAPI, Django) help with that, and after this topic you
#     know what they do for you.
# ID: Server mendengarkan di 127.0.0.1: hanya program di PC-mu sendiri yang bisa mengaksesnya, HP-mu pun tidak.
#     Itu disengaja, karena aplikasi ini tidak punya login. Sebelum masuk internet, sebuah aplikasi butuh
#     akun, https, dan program server sungguhan. Framework (Flask, FastAPI, Django) membantu di situ, dan
#     setelah topik ini kamu tahu apa yang mereka kerjakan untukmu.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - INSERT without `with conn:`: everything looks fine until you restart the app.
#     - Trusting the page: "the form has a date field, so due is always a date". Not for other programs.
#     - DELETE FROM tasks without WHERE: the whole table is empty.
#     - Answering 200 with an error text: the page thinks it worked.
#     - Stopping and starting: Python only reads your file at the start. After every change: Ctrl + C, run again.
# ID: - INSERT tanpa `with conn:`: semuanya terlihat baik sampai aplikasinya dijalankan ulang.
#     - Percaya pada halaman: "form-nya punya kolom tanggal, jadi due pasti tanggal". Tidak untuk program lain.
#     - DELETE FROM tasks tanpa WHERE: seluruh tabel menjadi kosong.
#     - Menjawab 200 dengan teks error: halamannya mengira berhasil.
#     - Lupa menjalankan ulang: Python hanya membaca file-mu di awal. Setelah setiap perubahan: Ctrl + C, jalankan
#       lagi.
# ---------------------------------------------------------------------------
