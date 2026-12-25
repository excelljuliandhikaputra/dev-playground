"""
Topic 34 - Database Design & Advanced SQL
Topik 34 - Desain Database & SQL Lanjutan
=========================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. One big table is a trap             | Satu tabel besar adalah jebakan
    2. Every fact in one place             | Setiap fakta di satu tempat
    3. Constraints: the database says no   | Constraint: database yang menolak
    4. New rows: lastrowid, OR IGNORE      | Baris baru: lastrowid, OR IGNORE
    5. What is missing? LEFT JOIN          | Apa yang tidak ada? LEFT JOIN
    6. A query inside a query, and WITH    | Query di dalam query, dan WITH
    7. Dates and empty values              | Tanggal dan nilai kosong
    8. Window functions: RANK              | Window function: RANK
    9. Running totals and the row before   | Total berjalan dan baris sebelumnya
   10. Transactions: all or nothing        | Transaksi: semua atau tidak sama sekali
   11. Index: a table of contents          | Index: daftar isi
   12. Common mistakes                     | Kesalahan umum

Run this file:  python database_basics.py
EN: Needs nothing but Python. Finish Topic 13 (SQL) first.
ID: Tidak butuh apa pun selain Python. Selesaikan dulu Topik 13 (SQL).
"""

import sqlite3


# ---------------------------------------------------------------------------
# 1. One big table is a trap
# EN: A spreadsheet of room bookings. Dina's phone number stands in it twice. If she gets a new number and
#     you change only one row, your data contradicts itself. And if you delete the last booking of Raka,
#     you also lose his phone number.
# ID: Sebuah spreadsheet peminjaman ruang. Nomor HP Dina tertulis dua kali. Kalau nomornya berganti dan
#     kamu hanya mengubah satu baris, datamu saling bertentangan. Dan kalau kamu menghapus peminjaman
#     terakhir Raka, nomor HP-nya ikut hilang.
# ---------------------------------------------------------------------------
spreadsheet = [
    ("Dina", "0811", "Lab 1", 30, "2026-03-02", 2),
    ("Raka", "0822", "Lab 1", 30, "2026-03-05", 1),
    ("Dina", "0811", "Hall", 200, "2026-04-01", 4),
]
print(len({row[1] for row in spreadsheet}), "phone numbers, written", len(spreadsheet), "times")  # 2 phone numbers, written 3 times


# ---------------------------------------------------------------------------
# 2. Every fact in one place
# EN: The cure is called NORMALIZATION. Ask for every column: what does it describe? The phone describes a
#     student, the number of seats a room, the hours a booking. So: three tables.
#
#         students (id, name, phone)        rooms (id, name, seats)
#                      \                      /
#               bookings (id, student_id, room_id, day, hours)
#
#     One student has many bookings: the "many" side gets the column student_id, a FOREIGN KEY. Students and
#     rooms are "many to many": that always needs a table in between, here bookings.
# ID: Obatnya bernama NORMALISASI. Tanyakan untuk setiap kolom: ia menjelaskan apa? Nomor HP menjelaskan
#     mahasiswa, jumlah kursi menjelaskan ruang, jam menjelaskan peminjaman. Jadi: tiga tabel (gambar di
#     atas). Satu mahasiswa punya banyak peminjaman: sisi "banyak" mendapat kolom student_id, yaitu FOREIGN
#     KEY. Mahasiswa dan ruang adalah "banyak ke banyak": itu selalu butuh tabel di antaranya, di sini
#     bookings.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 3. Constraints: the database says no
# EN: Rules inside the table protect your data, no matter which program writes into it:
#         NOT NULL             must have a value          UNIQUE        no two rows with the same value
#         CHECK (seats > 0)    must be true               DEFAULT 1     used if you give no value
#         REFERENCES rooms(id)     this room must exist
#         PRIMARY KEY (a, b)       a key of two columns: the pair must be unique
#     SQLite only checks REFERENCES after PRAGMA foreign_keys = ON, for every new connection.
# ID: Aturan di dalam tabel melindungi datamu, program apa pun yang menulis ke sana (lihat daftar di atas).
#     SQLite hanya memeriksa REFERENCES setelah PRAGMA foreign_keys = ON, untuk setiap koneksi baru.
# ---------------------------------------------------------------------------
conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
conn.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        phone TEXT NOT NULL UNIQUE
    )""")
conn.execute("""
    CREATE TABLE rooms (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        seats INTEGER NOT NULL CHECK (seats > 0)
    )""")
conn.execute("""
    CREATE TABLE bookings (
        id INTEGER PRIMARY KEY,
        student_id INTEGER NOT NULL REFERENCES students(id),
        room_id INTEGER NOT NULL REFERENCES rooms(id),
        day TEXT NOT NULL,
        hours INTEGER NOT NULL DEFAULT 1
    )""")
conn.executemany("INSERT INTO students (name, phone) VALUES (?, ?)", [("Dina", "0811"), ("Raka", "0822"), ("Sari", "0833")])
conn.executemany("INSERT INTO rooms (name, seats) VALUES (?, ?)", [("Lab 1", 30), ("Hall", 200), ("Studio", 12)])
conn.commit()

for sql in ("INSERT INTO students (name, phone) VALUES ('Dino', '0811')",
            "INSERT INTO rooms (name, seats) VALUES ('Closet', 0)",
            "INSERT INTO bookings (student_id, room_id, day) VALUES (99, 1, '2026-03-01')"):
    try:
        conn.execute(sql)
    except sqlite3.IntegrityError as error:
        print(error)
        # UNIQUE constraint failed: students.phone
        # CHECK constraint failed: seats > 0
        # FOREIGN KEY constraint failed


# ---------------------------------------------------------------------------
# 4. New rows: lastrowid, OR IGNORE
# EN: cursor.lastrowid is the id that the new row got. INSERT OR IGNORE skips a row that breaks a UNIQUE rule
#     instead of raising an error: useful if you import a list with repeated names. A subquery in brackets
#     looks up an id for you.
# ID: cursor.lastrowid adalah id yang didapat baris baru. INSERT OR IGNORE melewati baris yang melanggar
#     aturan UNIQUE, tanpa error: berguna saat mengimpor daftar yang namanya berulang. Subquery di dalam
#     kurung mencarikan sebuah id untukmu.
# ---------------------------------------------------------------------------
cursor = conn.execute("INSERT INTO rooms (name, seats) VALUES (?, ?)", ("Garden", 50))
print("new id:", cursor.lastrowid)                      # new id: 4
conn.execute("INSERT OR IGNORE INTO rooms (name, seats) VALUES (?, ?)", ("Garden", 50))
print(conn.execute("SELECT COUNT(*) FROM rooms").fetchone())  # (4,)
for name, phone, room, seats, day, hours in spreadsheet:
    conn.execute("""
        INSERT INTO bookings (student_id, room_id, day, hours)
        VALUES ((SELECT id FROM students WHERE phone = ?), (SELECT id FROM rooms WHERE name = ?), ?, ?)
    """, (phone, room, day, hours))
conn.execute("INSERT INTO bookings (student_id, room_id, day, hours) VALUES (1, 1, '2026-04-20', 3)")
conn.commit()
print(conn.execute("SELECT * FROM bookings").fetchall())  # [(1, 1, 1, '2026-03-02', 2), (2, 2, 1, '2026-03-05', 1), (3, 1, 2, '2026-04-01', 4), (4, 1, 1, '2026-04-20', 3)]


# ---------------------------------------------------------------------------
# 5. What is missing? LEFT JOIN
# EN: A LEFT JOIN keeps every row of the left table. Where nothing matches, the columns of the right table are
#     NULL. So "WHERE right.id IS NULL" finds what is missing. And COUNT(b.id) counts only real matches, while
#     COUNT(*) would count the empty row as 1.
# ID: LEFT JOIN menyimpan semua baris tabel kiri. Kalau tidak ada yang cocok, kolom tabel kanan berisi NULL.
#     Jadi "WHERE kanan.id IS NULL" menemukan yang tidak ada. Dan COUNT(b.id) hanya menghitung yang benar-benar
#     cocok, sedangkan COUNT(*) akan menghitung baris kosong itu sebagai 1.
# ---------------------------------------------------------------------------
rows = conn.execute("""
    SELECT s.name FROM students s LEFT JOIN bookings b ON b.student_id = s.id
    WHERE b.id IS NULL
""").fetchall()
print(rows)                                             # [('Sari',)]
rows = conn.execute("""
    SELECT r.name, COUNT(b.id), COUNT(*) FROM rooms r LEFT JOIN bookings b ON b.room_id = r.id
    GROUP BY r.id ORDER BY r.id
""").fetchall()
print(rows)                                             # [('Lab 1', 3, 3), ('Hall', 1, 1), ('Studio', 0, 1), ('Garden', 0, 1)]


# ---------------------------------------------------------------------------
# 6. A query inside a query, and WITH
# EN: A query in brackets can stand in for one value: WHERE seats > (SELECT AVG(seats) FROM rooms). WITH gives a
#     query a name, so you can use its result like a table, even twice. Build a hard query step by step this
#     way: first the WITH part alone, then the rest.
# ID: Query di dalam kurung bisa menggantikan satu nilai: WHERE seats > (SELECT AVG(seats) FROM rooms). WITH
#     memberi nama pada sebuah query, jadi hasilnya bisa kamu pakai seperti tabel, bahkan dua kali. Susun query
#     yang sulit selangkah demi selangkah dengan cara ini: bagian WITH dulu, baru sisanya.
# ---------------------------------------------------------------------------
print(conn.execute("SELECT name FROM rooms WHERE seats > (SELECT AVG(seats) FROM rooms)").fetchall())  # [('Hall',)]
rows = conn.execute("""
    WITH totals AS (
        SELECT room_id, SUM(hours) AS total FROM bookings GROUP BY room_id
    )
    SELECT r.name, t.total FROM totals t JOIN rooms r ON r.id = t.room_id
    WHERE t.total = (SELECT MAX(total) FROM totals)
""").fetchall()
print(rows)                                             # [('Lab 1', 6)]


# ---------------------------------------------------------------------------
# 7. Dates and empty values
# EN: SQLite stores dates as text "YYYY-MM-DD", so they sort correctly. substr(day, 1, 7) is the month.
#     julianday() turns a date into a number of days, so you can subtract. The result is a decimal number: CAST(...
#     AS INTEGER) makes it whole. COALESCE(a, b) is a, or b if a is NULL. MAX(a, b) with two values is the bigger
#     one of the two.
# ID: SQLite menyimpan tanggal sebagai teks "YYYY-MM-DD", jadi urutannya benar. substr(day, 1, 7) adalah bulannya.
#     julianday() mengubah tanggal menjadi jumlah hari, jadi bisa dikurangkan. Hasilnya angka desimal: CAST(... AS
#     INTEGER) membuatnya bulat. COALESCE(a, b) adalah a, atau b kalau a NULL. MAX(a, b) dengan dua nilai adalah
#     yang lebih besar di antara keduanya.
# ---------------------------------------------------------------------------
rows = conn.execute("""
    SELECT substr('2026-03-05', 1, 7), CAST(julianday('2026-03-05') - julianday('2026-02-27') AS INTEGER),
           COALESCE(NULL, 'today'), MAX(0, 3 - 7)
""").fetchone()
print(rows)                                             # ('2026-03', 6, 'today', 0)


# ---------------------------------------------------------------------------
# 8. Window functions: RANK
# EN: GROUP BY melts many rows into one. A WINDOW FUNCTION keeps every row and adds a column that looks at the
#     other rows: function() OVER (PARTITION BY group ORDER BY column). PARTITION BY starts again for every
#     group. RANK() gives equal rows the same place and then skips: 1, 1, 3. You can't use the new column in WHERE
#     of the same query: put the query into a WITH first.
# ID: GROUP BY melebur banyak baris menjadi satu. WINDOW FUNCTION mempertahankan setiap baris dan menambah kolom
#     yang melihat baris lain: fungsi() OVER (PARTITION BY kelompok ORDER BY kolom). PARTITION BY memulai dari awal
#     untuk setiap kelompok. RANK() memberi baris yang sama tempat yang sama, lalu melompat: 1, 1, 3. Kolom barunya
#     tidak bisa dipakai di WHERE query yang sama: masukkan query itu ke WITH dulu.
# ---------------------------------------------------------------------------
for row in conn.execute("""
        WITH places AS (
            SELECT student_id, day, hours, RANK() OVER (PARTITION BY student_id ORDER BY hours DESC) AS place
            FROM bookings
        )
        SELECT * FROM places WHERE place <= 2 ORDER BY student_id, place"""):
    print(row)
    # (1, '2026-04-01', 4, 1)
    # (1, '2026-04-20', 3, 2)
    # (2, '2026-03-05', 1, 1)


# ---------------------------------------------------------------------------
# 9. Running totals and the row before
# EN: SUM(...) OVER (ORDER BY day) adds up everything until this row: a running total. LAG(day) OVER (ORDER BY day)
#     is the value of the row before, or NULL in the first row.
# ID: SUM(...) OVER (ORDER BY day) menjumlahkan semuanya sampai baris ini: total berjalan. LAG(day) OVER (ORDER BY
#     day) adalah nilai dari baris sebelumnya, atau NULL di baris pertama.
# ---------------------------------------------------------------------------
for row in conn.execute("SELECT day, hours, SUM(hours) OVER (ORDER BY day), LAG(day) OVER (ORDER BY day) FROM bookings ORDER BY day"):
    print(row)
    # ('2026-03-02', 2, 2, None)
    # ('2026-03-05', 1, 3, '2026-03-02')
    # ('2026-04-01', 4, 7, '2026-03-05')
    # ('2026-04-20', 3, 10, '2026-04-01')


# ---------------------------------------------------------------------------
# 10. Transactions: all or nothing
# EN: Moving money = take from A, give to B. If the program crashes in between, the money is gone. A TRANSACTION
#     makes both steps one: both happen, or none. In Python: "with conn:". No error -> commit. An error inside ->
#     rollback, everything since the start is undone, and the error goes on, so catch it OUTSIDE the with.
# ID: Memindahkan uang = ambil dari A, beri ke B. Kalau program crash di tengahnya, uangnya hilang. TRANSAKSI
#     menjadikan kedua langkah itu satu: keduanya terjadi, atau tidak sama sekali. Di Python: "with conn:". Tanpa
#     error -> commit. Ada error di dalamnya -> rollback, semua sejak awal dibatalkan, dan error-nya diteruskan,
#     jadi tangkap DI LUAR with.
# ---------------------------------------------------------------------------
try:
    with conn:
        conn.execute("UPDATE rooms SET seats = 31 WHERE name = 'Lab 1'")        # works / berhasil
        conn.execute("UPDATE rooms SET seats = -5 WHERE name = 'Hall'")         # breaks CHECK / melanggar CHECK
except sqlite3.IntegrityError as error:
    print("undone:", error)                             # undone: CHECK constraint failed: seats > 0
print(conn.execute("SELECT name, seats FROM rooms WHERE name IN ('Lab 1', 'Hall')").fetchall())  # [('Hall', 200), ('Lab 1', 30)]


# ---------------------------------------------------------------------------
# 11. Index: a table of contents
# EN: Without an index, SQLite reads the whole table to find a value (SCAN). An index is a sorted list, so it can
#     jump (SEARCH), as in the binary search of Topic 24. EXPLAIN QUERY PLAN shows which one happens. PRIMARY KEY
#     and UNIQUE get an index by themselves. Add others only for columns you often search: every index makes
#     writing a bit slower.
# ID: Tanpa index, SQLite membaca seluruh tabel untuk menemukan sebuah nilai (SCAN). Index adalah daftar terurut,
#     jadi ia bisa melompat (SEARCH), seperti binary search di Topik 24. EXPLAIN QUERY PLAN menunjukkan mana yang
#     terjadi. PRIMARY KEY dan UNIQUE otomatis punya index. Tambahkan yang lain hanya untuk kolom yang sering dicari:
#     setiap index membuat penulisan sedikit lebih lambat.
# ---------------------------------------------------------------------------
question = "EXPLAIN QUERY PLAN SELECT * FROM bookings WHERE day = '2026-03-05'"
print(conn.execute(question).fetchone()[-1])            # SCAN bookings
conn.execute("CREATE INDEX bookings_day ON bookings(day)")
print(conn.execute(question).fetchone()[-1])            # SEARCH bookings USING INDEX bookings_day (day=?)


# ---------------------------------------------------------------------------
# 12. Common mistakes / Kesalahan umum
# EN: - Forgetting PRAGMA foreign_keys = ON: REFERENCES is then only decoration.
#     - Several values in one column ("Lab 1, Hall"). Make a table in between instead.
#     - COUNT(*) after a LEFT JOIN: rows without a match count as 1.
#     - "= NULL" is never true. Write IS NULL.
#     - try/except INSIDE "with conn:": the with doesn't see the error and commits the half work.
#     - INSERT OR IGNORE also hides other broken rules, such as NOT NULL and CHECK. Only use it for doubles.
# ID: - Lupa PRAGMA foreign_keys = ON: REFERENCES hanya menjadi hiasan.
#     - Beberapa nilai di satu kolom ("Lab 1, Hall"). Buat tabel di antaranya.
#     - COUNT(*) setelah LEFT JOIN: baris tanpa pasangan dihitung 1.
#     - "= NULL" tidak pernah benar. Tulis IS NULL.
#     - try/except DI DALAM "with conn:": with tidak melihat error-nya dan menyimpan pekerjaan yang setengah jadi.
#     - INSERT OR IGNORE juga menyembunyikan pelanggaran lain, seperti NOT NULL dan CHECK. Pakai hanya untuk duplikat.
# ---------------------------------------------------------------------------
print(conn.execute("SELECT NULL = NULL, NULL IS NULL").fetchone())  # (None, 1)
conn.close()
