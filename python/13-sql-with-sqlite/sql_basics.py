"""
Topic 13 - SQL with SQLite
Topik 13 - SQL dengan SQLite
=============================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. What are SQL and SQLite?              | Apa itu SQL dan SQLite?
    2. CREATE TABLE: columns and types       | CREATE TABLE: kolom dan tipe data
    3. INSERT with ? and executemany         | INSERT dengan ? dan executemany
    4. SELECT, AS, DISTINCT, ORDER BY, LIMIT | SELECT, AS, DISTINCT, ORDER BY, LIMIT
    5. WHERE: choosing rows                  | WHERE: memilih baris
    6. COUNT, AVG... GROUP BY and HAVING     | COUNT, AVG... GROUP BY dan HAVING
    7. CASE WHEN: UNAIR letter grades        | CASE WHEN: huruf mutu UNAIR
    8. JOIN: combining tables                | JOIN: menggabungkan tabel
    9. UPDATE, DELETE and a database file    | UPDATE, DELETE dan file database
   10. Why ? and not f-strings, mistakes     | Kenapa ? bukan f-string, kesalahan umum

Run this file:  python sql_basics.py
EN: Most examples use a database in memory (it disappears when the program
    ends). Section 9 also creates output_campus.db next to this file.
    The output_ file can be deleted.
ID: Sebagian besar contoh memakai database di memori (hilang saat program
    selesai). Section 9 juga membuat output_campus.db di samping file ini.
    File output_ boleh dihapus.
"""

# EN: sqlite3 comes with Python: nothing to install.
# ID: sqlite3 sudah bawaan Python: tidak perlu menginstal apa pun.
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent          # the folder this .py file is in (Topic 09)


# ---------------------------------------------------------------------------
# 1. What are SQL and SQLite?
# EN: A DATABASE keeps data in TABLES: rows and columns, like a spreadsheet
#     with strict rules. SQL (Structured Query Language) is the language you
#     use to ask a database for data, e.g. "the names of the students from
#     Surabaya, sorted A-Z". SQLite is a small database that lives in ONE
#     file (or in memory). The SQL you learn here is almost the same in
#     MySQL and PostgreSQL, and in Java (JDBC).
#     For AI/ML: real datasets usually live in databases, and SQL is how you
#     pull out the rows you need before cleaning them and training a model.
#     The steps are always the same:
#       connect -> cursor -> execute(SQL) -> fetchone() / fetchall()
#       -> commit() (only after changing data) -> close()
# ID: DATABASE menyimpan data di dalam TABEL: baris dan kolom, seperti
#     spreadsheet dengan aturan yang ketat. SQL (Structured Query Language)
#     adalah bahasa untuk meminta data dari database, misalnya "nama-nama
#     mahasiswa dari Surabaya, urut A-Z". SQLite adalah database kecil yang
#     tinggal di SATU file (atau di memori). SQL yang dipelajari di sini
#     hampir sama di MySQL dan PostgreSQL, juga di Java (JDBC).
#     Untuk AI/ML: dataset sungguhan biasanya ada di database, dan SQL-lah
#     cara mengambil baris yang dibutuhkan sebelum dibersihkan dan dipakai
#     untuk melatih model.
#     Langkahnya selalu sama:
#       connect -> cursor -> execute(SQL) -> fetchone() / fetchall()
#       -> commit() (hanya setelah mengubah data) -> close()
# ---------------------------------------------------------------------------
conn = sqlite3.connect(":memory:")    # ":memory:" = a database in RAM / database di RAM
cursor = conn.cursor()                # the object that runs SQL / objek yang menjalankan SQL

cursor.execute("""
    SELECT 'Hello, SQL!', 1 + 1
""")
first_row = cursor.fetchone()         # ONE row, as a tuple / SATU baris, berupa tuple
print(first_row)                      # ('Hello, SQL!', 2)
print(first_row[1])                   # 2

# EN: Text inside SQL uses 'single quotes'. The """triple quotes""" are the
#     Python string around the SQL, so the SQL can use several lines.
# ID: Teks di dalam SQL memakai 'tanda kutip tunggal'. """Kutip tiga""" adalah
#     string Python yang membungkus SQL, supaya SQL bisa ditulis beberapa baris.


# ---------------------------------------------------------------------------
# 2. CREATE TABLE: columns and types
# EN: A table must be created before it can hold data. Every column gets a
#     name and a type:
#       INTEGER  whole number     2024, 3
#       TEXT     text             'Surabaya'
#       REAL     decimal number   3.62  (used in section 9)
#     PRIMARY KEY = the column that identifies each row (no two rows share it)
#     NOT NULL    = this column must always have a value
#     NULL is SQL's "no value" (None in Python). score below may be NULL:
#     the student is enrolled, but not graded yet.
#     SQL keywords are written in UPPERCASE by convention (SQLite accepts
#     lowercase too), and each part goes on its own line to keep it readable.
# ID: Tabel harus dibuat dulu sebelum bisa diisi data. Setiap kolom punya
#     nama dan tipe:
#       INTEGER  bilangan bulat   2024, 3
#       TEXT     teks             'Surabaya'
#       REAL     bilangan desimal 3.62  (dipakai di section 9)
#     PRIMARY KEY = kolom penanda setiap baris (tidak boleh ada yang kembar)
#     NOT NULL    = kolom ini wajib selalu ada isinya
#     NULL adalah "tidak ada nilai" di SQL (None di Python). score di bawah
#     boleh NULL: mahasiswanya sudah mengambil, tapi belum dinilai.
#     Kata kunci SQL ditulis HURUF BESAR sesuai kebiasaan (SQLite juga
#     menerima huruf kecil), dan setiap bagian ditulis di barisnya sendiri
#     supaya mudah dibaca.
# ---------------------------------------------------------------------------
cursor.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        entry_year INTEGER NOT NULL,
        city TEXT NOT NULL
    )
""")
cursor.execute("""
    CREATE TABLE courses (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        credits INTEGER NOT NULL
    )
""")
cursor.execute("""
    CREATE TABLE enrollments (
        student_id INTEGER NOT NULL,
        course_id INTEGER NOT NULL,
        score INTEGER
    )
""")
# EN: enrollments connects the other two tables: student_id is an id from
#     students, course_id is an id from courses. One row = "this student
#     takes this course and got this score".
# ID: enrollments menghubungkan dua tabel lainnya: student_id adalah id dari
#     students, course_id adalah id dari courses. Satu baris = "mahasiswa ini
#     mengambil mata kuliah ini dan mendapat nilai ini".


# ---------------------------------------------------------------------------
# 3. INSERT with ? and executemany
# EN: INSERT INTO adds a row. Every ? is a PLACEHOLDER: sqlite3 puts the
#     values of the tuple into the ? marks in order (1st value -> 1st ?).
#     executemany() runs the same INSERT once for every tuple in a list.
#     Python None is stored as NULL. After changing data, conn.commit()
#     saves the changes (more in section 9).
#     Always use ? for values. Never paste them in with an f-string
#     (section 10 shows why).
# ID: INSERT INTO menambah satu baris. Setiap ? adalah PLACEHOLDER: sqlite3
#     memasukkan nilai-nilai dari tuple ke tanda ? secara berurutan
#     (nilai ke-1 -> ? ke-1). executemany() menjalankan INSERT yang sama
#     sekali untuk setiap tuple di dalam list. None di Python disimpan
#     sebagai NULL. Setelah mengubah data, conn.commit() menyimpan
#     perubahannya (lebih lanjut di section 9).
#     Selalu pakai ? untuk nilai. Jangan menempelkannya dengan f-string
#     (section 10 menunjukkan alasannya).
# ---------------------------------------------------------------------------
insert_student = """
    INSERT INTO students (id, name, entry_year, city)
    VALUES (?, ?, ?, ?)
"""
cursor.execute(insert_student, (1, "Ani Wijaya", 2024, "Surabaya"))

more_students = [
    (2, "Budi Santoso", 2024, "Sidoarjo"),
    (3, "Citra Lestari", 2023, "Malang"),
    (4, "Dimas Pratama", 2023, "Surabaya"),
    (5, "Eka Putri", 2025, "Gresik"),
    (6, "Excell", 2025, "Surabaya"),
    (7, "Fajar Nugroho", 2025, "Sidoarjo"),
]
cursor.executemany(insert_student, more_students)     # one call, many rows / satu panggilan, banyak baris

course_rows = [
    (1, "Algorithms", 3),
    (2, "Discrete Mathematics", 3),
    (3, "English", 2),
    (4, "Pancasila", 2),
    (5, "Calculus", 3),                 # nobody takes it yet / belum ada yang mengambil
]
cursor.executemany("""
    INSERT INTO courses (id, name, credits)
    VALUES (?, ?, ?)
""", course_rows)

enrollment_rows = [
    (1, 1, 88), (1, 2, 92), (1, 3, 85), (1, 4, 90),     # Ani
    (2, 1, 72), (2, 2, 65), (2, 3, 80), (2, 4, 78),     # Budi
    (3, 1, 95), (3, 2, 58), (3, 3, 90),                 # Citra
    (4, 1, 45), (4, 2, 52), (4, 3, 60), (4, 4, 70),     # Dimas
    (5, 1, 80), (5, 3, 68), (5, 4, 85),                 # Eka
    (6, 1, 93), (6, 2, 84), (6, 3, 77), (6, 4, None),   # Excell: Pancasila not graded yet
]                                                       # Fajar (7): no enrollments yet
cursor.executemany("""
    INSERT INTO enrollments (student_id, course_id, score)
    VALUES (?, ?, ?)
""", enrollment_rows)
conn.commit()

print(f"Inserted {1 + len(more_students)} students, {len(course_rows)} courses, "
      f"{len(enrollment_rows)} enrollments")
# Inserted 7 students, 5 courses, 22 enrollments


# ---------------------------------------------------------------------------
# 4. SELECT, AS, DISTINCT, ORDER BY, LIMIT
# EN: SELECT chooses the COLUMNS, FROM chooses the table.
#       SELECT *      -> all columns
#       fetchall()    -> a LIST of rows; every row is a TUPLE
#       fetchone()    -> only the next row (None if there is none)
#     AS gives a column a new name (handy for calculated columns).
#     DISTINCT removes repeated rows.
#     ORDER BY sorts: ASC = small to big / A-Z (the default), DESC = big to
#     small. Without ORDER BY the order is NOT guaranteed, so always sort
#     when the order matters. LIMIT n keeps only the first n rows.
# ID: SELECT memilih KOLOM, FROM memilih tabelnya.
#       SELECT *      -> semua kolom
#       fetchall()    -> LIST berisi baris; setiap baris berupa TUPLE
#       fetchone()    -> hanya baris berikutnya (None kalau tidak ada)
#     AS memberi nama baru untuk kolom (berguna untuk kolom hasil hitungan).
#     DISTINCT membuang baris yang kembar.
#     ORDER BY mengurutkan: ASC = kecil ke besar / A-Z (default), DESC = besar
#     ke kecil. Tanpa ORDER BY urutannya TIDAK dijamin, jadi selalu urutkan
#     kalau urutan itu penting. LIMIT n hanya mengambil n baris pertama.
# ---------------------------------------------------------------------------
cursor.execute("""
    SELECT *
    FROM courses
""")
course_table = cursor.fetchall()
print(course_table[0])                  # (1, 'Algorithms', 3)
print(len(course_table))                # 5

cursor.execute("""
    SELECT name, credits
    FROM courses
    ORDER BY credits DESC, name ASC
""")
for course_name, credits in cursor.fetchall():      # unpacking (Topic 03)
    print(f"{course_name:<22}{credits} credits")
# Algorithms            3 credits
# Calculus              3 credits
# Discrete Mathematics  3 credits
# English               2 credits
# Pancasila             2 credits

# EN: 1 credit (SKS) = 170 minutes of study per week (class + assignments +
#     self-study). AS names the calculated column; cursor.description holds
#     the column names of the last SELECT (pandas uses them in Topic 15).
# ID: 1 SKS = 170 menit belajar per minggu (tatap muka + tugas terstruktur +
#     mandiri). AS memberi nama kolom hasil hitungan; cursor.description
#     menyimpan nama-nama kolom SELECT terakhir (dipakai pandas di Topik 15).
cursor.execute("""
    SELECT name AS course, credits * 170 AS minutes_per_week
    FROM courses
    ORDER BY id
""")
print(cursor.fetchone())                # ('Algorithms', 510)
print([column[0] for column in cursor.description])     # ['course', 'minutes_per_week']

cursor.execute("""
    SELECT DISTINCT city
    FROM students
    ORDER BY city
""")
cities = [row[0] for row in cursor.fetchall()]          # comprehension (Topic 12)
print(cities)                           # ['Gresik', 'Malang', 'Sidoarjo', 'Surabaya']

cursor.execute("""
    SELECT student_id, course_id, score
    FROM enrollments
    ORDER BY score DESC
    LIMIT 3
""")
print(cursor.fetchall())                # [(3, 1, 95), (6, 1, 93), (1, 2, 92)]


# ---------------------------------------------------------------------------
# 5. WHERE: choosing rows
# EN: WHERE keeps only the rows where the condition is true.
#       =  <>  <  >  <=  >=     (SQL compares with ONE =; <> means "not equal")
#       BETWEEN a AND b         from a to b, both ends included
#       IN (a, b, c)            one of these values
#       LIKE 'E%'               % = any text, _ = exactly one character
#                               (SQLite's LIKE ignores upper/lower case for A-Z)
#       IS NULL / IS NOT NULL   "has no value" (= NULL never works, see section 10)
#       AND, OR, NOT            combine conditions; use ( ) when you mix AND and OR
#     Values from Python go in with ? and a tuple. Fixed text written inside
#     the SQL uses single quotes: 'Surabaya'.
# ID: WHERE hanya menyisakan baris yang kondisinya bernilai benar.
#       =  <>  <  >  <=  >=     (SQL membandingkan dengan SATU =; <> artinya "tidak sama")
#       BETWEEN a AND b         dari a sampai b, kedua ujungnya ikut
#       IN (a, b, c)            salah satu dari nilai-nilai ini
#       LIKE 'E%'               % = teks apa saja, _ = tepat satu karakter
#                               (LIKE di SQLite tidak membedakan huruf besar/kecil A-Z)
#       IS NULL / IS NOT NULL   "tidak ada nilainya" (= NULL tidak pernah jalan, lihat section 10)
#       AND, OR, NOT            menggabung kondisi; pakai ( ) kalau mencampur AND dan OR
#     Nilai dari Python masuk lewat ? dan sebuah tuple. Teks tetap yang ditulis
#     langsung di SQL memakai kutip tunggal: 'Surabaya'.
# ---------------------------------------------------------------------------
sql = """
    SELECT name
    FROM students
    WHERE city = ?
    ORDER BY name
"""
cursor.execute(sql, ("Surabaya",))      # ("Surabaya",) = a tuple with ONE item / tuple berisi SATU item
surabaya_rows = cursor.fetchall()
print(surabaya_rows)                    # [('Ani Wijaya',), ('Dimas Pratama',), ('Excell',)]
print([row[0] for row in surabaya_rows])            # ['Ani Wijaya', 'Dimas Pratama', 'Excell']

cursor.execute("""
    SELECT student_id, course_id, score
    FROM enrollments
    WHERE score BETWEEN ? AND ?
    ORDER BY score DESC
""", (75, 79))
print(cursor.fetchall())                # [(2, 4, 78), (6, 3, 77)]

cursor.execute("""
    SELECT name, city
    FROM students
    WHERE city IN ('Sidoarjo', 'Gresik')
    ORDER BY name
""")
print(cursor.fetchall())
# [('Budi Santoso', 'Sidoarjo'), ('Eka Putri', 'Gresik'), ('Fajar Nugroho', 'Sidoarjo')]

cursor.execute("""
    SELECT name
    FROM students
    WHERE name LIKE 'E%'
    ORDER BY name
""")
print(cursor.fetchall())                # [('Eka Putri',), ('Excell',)]

cursor.execute("""
    SELECT student_id, course_id
    FROM enrollments
    WHERE score IS NULL
""")
print(cursor.fetchall())                # [(6, 4)]  (Excell, Pancasila: not graded yet / belum dinilai)

cursor.execute("""
    SELECT name, city
    FROM students
    WHERE entry_year = 2025 AND NOT city = 'Surabaya'
    ORDER BY name
""")                                    # NOT city = 'Surabaya' = city <> 'Surabaya' (same / sama saja)
print(cursor.fetchall())                # [('Eka Putri', 'Gresik'), ('Fajar Nugroho', 'Sidoarjo')]

cursor.execute("""
    SELECT name
    FROM students
    WHERE (city = 'Malang' OR city = 'Gresik') AND entry_year >= 2024
    ORDER BY name
""")
print(cursor.fetchall())                # [('Eka Putri',)]  (Citra is from Malang, but entered in 2023)


# ---------------------------------------------------------------------------
# 6. COUNT, AVG... GROUP BY and HAVING
# EN: Aggregate functions turn many rows into ONE value:
#       COUNT(*)        number of rows
#       COUNT(score)    number of rows where score is NOT NULL
#       SUM  AVG  MIN  MAX   (they skip NULL)
#       ROUND(x, 2)     round to 2 decimals
#     GROUP BY column -> one result row PER value of that column
#                       ("per course", "per city", "per student").
#     WHERE filters ROWS before grouping; HAVING filters GROUPS after it.
#     It's the accumulator job you did with loops in Topic 05, but the
#     database does it for you, even for millions of rows.
# ID: Fungsi agregat mengubah banyak baris menjadi SATU nilai:
#       COUNT(*)        jumlah baris
#       COUNT(score)    jumlah baris yang score-nya TIDAK NULL
#       SUM  AVG  MIN  MAX   (NULL dilewati)
#       ROUND(x, 2)     membulatkan ke 2 desimal
#     GROUP BY kolom  -> satu baris hasil UNTUK SETIAP nilai kolom itu
#                       ("per mata kuliah", "per kota", "per mahasiswa").
#     WHERE menyaring BARIS sebelum dikelompokkan; HAVING menyaring KELOMPOK
#     setelahnya. Ini pekerjaan akumulator yang dulu kamu buat dengan loop
#     di Topik 05, tapi kini database yang mengerjakannya, bahkan untuk
#     jutaan baris.
# ---------------------------------------------------------------------------
cursor.execute("""
    SELECT COUNT(*), COUNT(score), MIN(score), MAX(score), ROUND(AVG(score), 2)
    FROM enrollments
""")
print(cursor.fetchone())                # (22, 21, 45, 95, 76.52)

cursor.execute("""
    SELECT SUM(credits)
    FROM courses
""")
total_credits = cursor.fetchone()[0]    # fetchone() -> (13,), then [0] -> 13
print(total_credits)                    # 13

cursor.execute("""
    SELECT city, COUNT(*) AS students
    FROM students
    GROUP BY city
    ORDER BY students DESC, city
""")
print(cursor.fetchall())                # [('Surabaya', 3), ('Sidoarjo', 2), ('Gresik', 1), ('Malang', 1)]

cursor.execute("""
    SELECT course_id, COUNT(*) AS passed
    FROM enrollments
    WHERE score >= 65
    GROUP BY course_id
    ORDER BY course_id
""")                                    # WHERE first, then GROUP BY / WHERE dulu, baru GROUP BY
print(cursor.fetchall())                # [(1, 5), (2, 3), (3, 5), (4, 4)]

cursor.execute("""
    SELECT student_id, ROUND(AVG(score), 2) AS average
    FROM enrollments
    GROUP BY student_id
    HAVING AVG(score) >= 80
    ORDER BY average DESC
""")
print(cursor.fetchall())                # [(1, 88.75), (6, 84.67), (3, 81.0)]


# ---------------------------------------------------------------------------
# 7. CASE WHEN: UNAIR letter grades
# EN: CASE WHEN is SQL's if / elif / else. The WHEN lines are checked from
#     top to bottom and the first true one wins; ELSE is "otherwise". It
#     always ends with END, and AS names the new column.
#     Careful with NULL: score >= 85 is not true for NULL (NULL means
#     "unknown"), so a NULL score would fall all the way down to ELSE 'E'.
#     Check IS NULL first.
#     UNAIR scale: A >= 85, AB 80-84, B 75-79, BC 70-74, C 65-69, D 50-64, E < 50
# ID: CASE WHEN adalah if / elif / else versi SQL. Baris WHEN dicek dari atas
#     ke bawah dan yang pertama bernilai benar yang dipakai; ELSE artinya
#     "selain itu". Selalu diakhiri END, dan AS memberi nama kolom barunya.
#     Hati-hati dengan NULL: score >= 85 tidak bernilai benar untuk NULL
#     (NULL artinya "tidak diketahui"), jadi nilai NULL akan jatuh sampai ke
#     ELSE 'E'. Cek IS NULL paling awal.
#     Skala UNAIR: A >= 85, AB 80-84, B 75-79, BC 70-74, C 65-69, D 50-64, E < 50
# ---------------------------------------------------------------------------
cursor.execute("""
    SELECT student_id,
           score,
           CASE
               WHEN score IS NULL THEN 'Not graded'
               WHEN score >= 85 THEN 'A'
               WHEN score >= 80 THEN 'AB'
               WHEN score >= 75 THEN 'B'
               WHEN score >= 70 THEN 'BC'
               WHEN score >= 65 THEN 'C'
               WHEN score >= 50 THEN 'D'
               ELSE 'E'
           END AS letter
    FROM enrollments
    WHERE course_id = 4
    ORDER BY student_id
""")
for student_id, score, letter in cursor.fetchall():
    print(student_id, score, letter)
# 1 90 A
# 2 78 B
# 4 70 BC
# 5 85 A
# 6 None Not graded

cursor.execute("""
    SELECT student_id,
           CASE WHEN score >= 65 THEN 'PASS' ELSE 'FAIL' END AS result
    FROM enrollments
    WHERE course_id = 2
    ORDER BY student_id
""")
print(cursor.fetchall())                # [(1, 'PASS'), (2, 'PASS'), (3, 'FAIL'), (4, 'FAIL'), (6, 'PASS')]


# ---------------------------------------------------------------------------
# 8. JOIN: combining tables
# EN: enrollments only stores numbers (student_id, course_id). To see the
#     NAMES, JOIN it with the other tables; ON says which columns must match.
#       JOIN (= INNER JOIN): only rows that have a match in BOTH tables.
#       LEFT JOIN: EVERY row of the left (first) table; when there is no
#                  match, the columns of the other table are NULL (None).
#     students and courses both have a column `name`, so write table.column
#     (students.name). A short alias (FROM students AS s) saves typing: s.name
#     Storing every student and course once and joining them back when
#     needed is normal database design.
# ID: enrollments hanya menyimpan angka (student_id, course_id). Untuk melihat
#     NAMA-nya, JOIN dengan tabel lain; ON menentukan kolom mana yang harus cocok.
#       JOIN (= INNER JOIN): hanya baris yang punya pasangan di KEDUA tabel.
#       LEFT JOIN: SEMUA baris tabel kiri (pertama); kalau tidak ada
#                  pasangannya, kolom dari tabel lain berisi NULL (None).
#     students dan courses sama-sama punya kolom `name`, jadi tulis
#     tabel.kolom (students.name). Alias pendek (FROM students AS s) menghemat
#     ketikan: s.name
#     Menyimpan setiap mahasiswa dan mata kuliah sekali saja lalu
#     menggabungkannya saat dibutuhkan adalah desain database yang normal.
# ---------------------------------------------------------------------------
cursor.execute("""
    SELECT students.name, enrollments.score
    FROM enrollments
    JOIN students ON students.id = enrollments.student_id
    WHERE enrollments.course_id = 1
    ORDER BY enrollments.score DESC
    LIMIT 3
""")
print(cursor.fetchall())                # [('Citra Lestari', 95), ('Excell', 93), ('Ani Wijaya', 88)]

cursor.execute("""
    SELECT s.name, c.name, e.score
    FROM enrollments AS e
    JOIN students AS s ON s.id = e.student_id
    JOIN courses AS c ON c.id = e.course_id
    WHERE s.name = ?
    ORDER BY c.name
""", ("Excell",))
for student_name, course_name, score in cursor.fetchall():
    print(f"{student_name}: {course_name:<22}{score}")
# Excell: Algorithms            93
# Excell: Discrete Mathematics  84
# Excell: English               77
# Excell: Pancasila             None

cursor.execute("""
    SELECT s.name, COUNT(e.course_id) AS courses_taken
    FROM students AS s
    LEFT JOIN enrollments AS e ON e.student_id = s.id
    GROUP BY s.id
    ORDER BY courses_taken, s.name
""")
left_rows = cursor.fetchall()
print(len(left_rows))                   # 7  (every student / semua mahasiswa)
print(left_rows[:3])                    # [('Fajar Nugroho', 0), ('Citra Lestari', 3), ('Eka Putri', 3)]

cursor.execute("""
    SELECT s.name, COUNT(e.course_id) AS courses_taken
    FROM students AS s
    JOIN enrollments AS e ON e.student_id = s.id
    GROUP BY s.id
    ORDER BY courses_taken, s.name
""")
inner_rows = cursor.fetchall()
print(len(inner_rows))                  # 6  (Fajar is missing / Fajar tidak muncul)
print(inner_rows[0])                    # ('Citra Lestari', 3)

cursor.execute("""
    SELECT c.name
    FROM courses AS c
    LEFT JOIN enrollments AS e ON e.course_id = c.id
    WHERE e.course_id IS NULL
""")                                    # rows WITHOUT a match / baris TANPA pasangan
print(cursor.fetchall())                # [('Calculus',)]


# ---------------------------------------------------------------------------
# 9. UPDATE, DELETE and a database file
# EN: UPDATE changes values, DELETE removes rows. ALWAYS add a WHERE:
#     without it EVERY row is changed or deleted.
#     Changes wait in a "transaction" until conn.commit() saves them for real.
#     Without commit() they are lost when the connection closes.
#     A FILE database keeps its data after the program ends: connect() to a
#     file path instead of ":memory:" (the file is created if it's missing).
#     close() it when you are done (Windows can't delete an open .db file).
# ID: UPDATE mengubah nilai, DELETE menghapus baris. SELALU tambahkan WHERE:
#     tanpa WHERE, SEMUA baris ikut diubah atau dihapus.
#     Perubahan menunggu di dalam "transaksi" sampai conn.commit() benar-benar
#     menyimpannya. Tanpa commit(), perubahan hilang saat koneksi ditutup.
#     Database FILE tetap menyimpan datanya setelah program selesai: connect()
#     ke path file, bukan ":memory:" (file dibuat kalau belum ada).
#     Tutup dengan close() setelah selesai (Windows tidak bisa menghapus file
#     .db yang masih terbuka).
# ---------------------------------------------------------------------------
cursor.execute("""
    UPDATE enrollments
    SET score = ?
    WHERE student_id = ? AND course_id = ?
""", (88, 6, 4))
conn.commit()

cursor.execute("""
    SELECT score
    FROM enrollments
    WHERE student_id = 6 AND course_id = 4
""")
print(cursor.fetchone())                # (88,)  (Excell's Pancasila is graded now / sudah dinilai)

cursor.execute("""
    DELETE FROM students
    WHERE id = ?
""", (7,))
conn.commit()

cursor.execute("""
    SELECT COUNT(*)
    FROM students
""")
print(cursor.fetchone()[0])             # 6  (Fajar Nugroho was deleted / sudah dihapus)

# EN: DROP TABLE IF EXISTS deletes the old table (if there is one), so every
#     run starts fresh. An INTEGER PRIMARY KEY that you leave out is numbered
#     for you: 1, 2, 3...
# ID: DROP TABLE IF EXISTS menghapus tabel lama (kalau ada), supaya setiap kali
#     dijalankan mulai dari awal. INTEGER PRIMARY KEY yang tidak kamu isi akan
#     dinomori otomatis: 1, 2, 3...
db_file = HERE / "output_campus.db"
file_conn = sqlite3.connect(db_file)
file_cursor = file_conn.cursor()
file_cursor.execute("""
    DROP TABLE IF EXISTS gpa_history
""")
file_cursor.execute("""
    CREATE TABLE gpa_history (
        id INTEGER PRIMARY KEY,
        student TEXT NOT NULL,
        semester INTEGER NOT NULL,
        gpa REAL NOT NULL
    )
""")
file_cursor.executemany("""
    INSERT INTO gpa_history (student, semester, gpa)
    VALUES (?, ?, ?)
""", [("Ani Wijaya", 1, 3.45), ("Ani Wijaya", 2, 3.62)])
file_conn.commit()
file_conn.close()
print(f"Saved {db_file.name}")          # Saved output_campus.db

# EN: A NEW connection to the same file still finds the rows: they were saved.
# ID: Koneksi BARU ke file yang sama tetap menemukan barisnya: datanya tersimpan.
reopened = sqlite3.connect(db_file)
reopened_cursor = reopened.cursor()
reopened_cursor.execute("""
    SELECT id, student, semester, gpa
    FROM gpa_history
    ORDER BY semester
""")
print(reopened_cursor.fetchall())       # [(1, 'Ani Wijaya', 1, 3.45), (2, 'Ani Wijaya', 2, 3.62)]
reopened.close()


# ---------------------------------------------------------------------------
# 10. Why ? and not f-strings, common mistakes
# EN: NEVER put values into SQL with an f-string, .format() or +. If the
#     value comes from a user, they can type a piece of SQL instead of a
#     name and change what your query does. This attack is called
#     SQL INJECTION. With ?, sqlite3 always treats the value as plain data,
#     never as SQL.
# ID: JANGAN PERNAH memasukkan nilai ke SQL dengan f-string, .format() atau +.
#     Kalau nilainya berasal dari pengguna, mereka bisa mengetik potongan SQL
#     sebagai ganti nama dan mengubah isi query-mu. Serangan ini disebut
#     SQL INJECTION. Dengan ?, sqlite3 selalu memperlakukan nilainya sebagai
#     data biasa, tidak pernah sebagai SQL.
# ---------------------------------------------------------------------------
typed_name = "x' OR '1'='1"             # what a sneaky user types / yang diketik pengguna iseng

unsafe_sql = f"""
    SELECT name, city
    FROM students
    WHERE name = '{typed_name}'
"""                                     # DON'T do this / JANGAN begini
cursor.execute(unsafe_sql)
print(len(cursor.fetchall()))           # 6  (EVERY student leaked / SEMUA mahasiswa bocor)
# EN: The SQL became  WHERE name = 'x' OR '1'='1'  and '1'='1' is always true.
# ID: SQL-nya menjadi  WHERE name = 'x' OR '1'='1'  dan '1'='1' selalu benar.

safe_sql = """
    SELECT name, city
    FROM students
    WHERE name = ?
"""
cursor.execute(safe_sql, (typed_name,))
print(len(cursor.fetchall()))           # 0  (nobody has that strange name / tidak ada yang bernama aneh itu)

conn.close()                            # done with the memory database / selesai dengan database memori

# EN: Common mistakes (commented out because they are wrong):
# ID: Kesalahan umum (dijadikan komentar karena salah):

# cursor.execute(sql, ("Surabaya"))     -> ("Surabaya") is only a string, not a tuple:
#                                          ProgrammingError: Incorrect number of bindings supplied.
#                                          The current statement uses 1, and there are 8 supplied.
#                                          Write ("Surabaya",) with a comma / tulis ("Surabaya",) pakai koma

# WHERE score = NULL                    -> always empty: nothing "equals" NULL. Use WHERE score IS NULL
#                                          selalu kosong: tidak ada yang "sama dengan" NULL. Pakai IS NULL

# WHERE city = "Surabaya"               -> in SQL, text uses 'single quotes'; "double quotes" are
#                                          for column names (SQLite sometimes forgives it, others don't)
#                                          di SQL, teks memakai 'kutip tunggal'; "kutip ganda" untuk nama kolom

# UPDATE enrollments SET score = 0      -> no WHERE: EVERY score becomes 0!
#                                          tanpa WHERE: SEMUA nilai menjadi 0!

# WHERE AVG(score) >= 80                -> OperationalError: misuse of aggregate function AVG()
#                                          filter groups with HAVING / saring kelompok dengan HAVING

# ORDER BY name WHERE city = ?          -> OperationalError: near "WHERE": syntax error
#                                          the clauses have a fixed order (below) / urutan klausa sudah tetap

# (forgot conn.commit())                -> the changes are gone when the connection closes
#                                          perubahan hilang saat koneksi ditutup

# rows = cursor.fetchall()
# rows_again = cursor.fetchall()        -> [] : the rows were already taken; keep them in a variable
#                                          barisnya sudah diambil; simpan di variabel

# Clause order / Urutan klausa:
#   SELECT ... FROM ... JOIN ... ON ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... LIMIT
#
# SQL vs Python (what you did by hand in Topic 03-12 / yang dulu kamu kerjakan manual):
#   SQL                              Python
#   SELECT name FROM students        [student["name"] for student in students]
#   WHERE city = 'Surabaya'          if student["city"] == "Surabaya"
#   ORDER BY name                    sorted(students, key=lambda student: student["name"])
#   COUNT(*), AVG(score)             len(scores), sum(scores) / len(scores)
#   GROUP BY city                    a dict: city -> list of students
#   CASE WHEN ... THEN ... END       if / elif / else
