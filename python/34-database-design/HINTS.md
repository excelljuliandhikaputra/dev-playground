# Hints: Topic 34 / Petunjuk: Topik 34

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Buat dulu query-nya tanpa Python: `conn = library()`, lalu `print(conn.execute("...").fetchall())`. Untuk query yang panjang, jalankan bagian `WITH` sendirian dulu dan lihat hasilnya, baru tambahkan sisanya.

## 1. create_canteen

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga perintah `CREATE TABLE`, dan urutannya penting untuk dibaca: `orders` merujuk ke dua tabel lain. Pola tiap aturan ada di basics bagian 3. Beberapa aturan boleh berdampingan di satu kolom.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
conn.execute("""
    CREATE TABLE customers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        phone TEXT ___
    )""")
conn.execute("""
    CREATE TABLE dishes (
        id INTEGER PRIMARY KEY,
        name TEXT ___,
        price INTEGER NOT NULL CHECK (___)
    )""")
conn.execute("""
    CREATE TABLE orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL REFERENCES ___,
        dish_id INTEGER NOT NULL REFERENCES ___,
        day TEXT NOT NULL,
        amount INTEGER NOT NULL DEFAULT ___ CHECK (___)
    )""")
```

</details>

## 2. add_member

<details><summary>Petunjuk 1: cara berpikir</summary>

`with conn:` menyimpan kalau berhasil dan membatalkan kalau gagal. `try` harus di LUAR `with`. Id barunya ada di `cursor.lastrowid`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    with conn:
        cursor = conn.execute("INSERT INTO members (name, email) VALUES (?, ?)", ___)
        return cursor.___
except sqlite3.___:
    return None
```

</details>

## 3. never_borrowed

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 5: simpan semua buku dengan `LEFT JOIN`, lalu cari baris yang sisi kanannya kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return conn.execute("""
    SELECT b.title
    FROM books b LEFT JOIN loans l ON ___
    WHERE ___
    ORDER BY b.title
""").fetchall()
```

</details>

## 4. import_rows

<details><summary>Petunjuk 1: cara berpikir</summary>

Untuk setiap baris: anggota (`INSERT OR IGNORE`), buku (`INSERT OR IGNORE`), lalu peminjaman. Id untuk peminjaman dicari dengan dua subquery, seperti di basics bagian 4. Hitung jumlah barisnya paling akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
with conn:
    for name, email, title, category, copies, loan_date, return_date in rows:
        conn.execute("INSERT OR IGNORE INTO members (name, email) VALUES (?, ?)", (name, email))
        conn.execute("INSERT OR IGNORE INTO books (title, category, copies) VALUES (?, ?, ?)", ___)
        conn.execute("""
            INSERT INTO loans (member_id, book_id, loan_date, return_date)
            VALUES ((SELECT id FROM members WHERE ___), (SELECT id FROM books WHERE ___), ?, ?)
        """, ___)
member_count = conn.execute("SELECT COUNT(*) FROM members").fetchone()[0]
book_count = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
loan_count = conn.execute("SELECT COUNT(*) FROM loans").fetchone()[0]
return member_count, book_count, loan_count
```

</details>

## 5. busy_members

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua langkah. Bagian `WITH` menghitung peminjaman per anggota. Query utamanya membandingkan setiap hitungan dengan rata-rata dari tabel yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return conn.execute("""
    WITH counts AS (
        SELECT m.name, COUNT(*) AS loans
        FROM loans l JOIN members m ON m.id = l.member_id
        GROUP BY ___
    )
    SELECT name, loans FROM counts
    WHERE loans > (SELECT ___ FROM counts)
    ORDER BY ___, name
""").fetchall()
```

</details>

## 6. loans_per_month

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dulu per bulan di `WITH` (basics bagian 7 untuk bulannya), lalu jumlahkan hitungan itu secara berjalan (basics bagian 9).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return conn.execute("""
    WITH months AS (
        SELECT substr(loan_date, 1, ___) AS month, COUNT(*) AS loans
        FROM loans GROUP BY month
    )
    SELECT month, loans, SUM(___) OVER (ORDER BY ___)
    FROM months ORDER BY month
""").fetchall()
```

</details>

## 7. top_per_category

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga langkah: hitung per buku (`COUNT(l.id)` dengan `LEFT JOIN`, supaya buku tanpa peminjaman bernilai 0), beri peringkat per kategori, lalu saring. Dua `WITH` dipisahkan koma.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return conn.execute("""
    WITH counts AS (
        SELECT b.category, b.title, COUNT(___) AS loans
        FROM books b LEFT JOIN loans l ON l.book_id = b.id
        GROUP BY b.id
    ), places AS (
        SELECT category, title, loans,
               RANK() OVER (PARTITION BY ___ ORDER BY ___) AS place
        FROM counts
    )
    SELECT category, title, loans, place FROM places
    WHERE ___
    ORDER BY category, place, title
""", (n,)).fetchall()
```

</details>

## 8. borrow

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua perintah di dalam satu `with conn:`. Kamu tidak perlu mengecek apa pun sendiri: `CHECK (copies >= 0)` dan `REFERENCES` yang menolak, dan `with` membatalkan langkah yang sudah terjadi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    with conn:
        conn.execute("INSERT INTO loans (member_id, book_id, loan_date) VALUES (?, ?, ?)", (member_id, book_id, day))
        conn.execute("UPDATE books SET copies = ___ WHERE id = ?", (___,))
    return True
except sqlite3.IntegrityError:
    return ___
```

</details>

## 9. days_since_last

<details><summary>Petunjuk 1: cara berpikir</summary>

`LAG(l.loan_date)` memberi tanggal peminjaman sebelumnya. `PARTITION BY` membuatnya mulai dari awal untuk setiap anggota. Selisih dengan NULL tetap NULL, jadi None muncul dengan sendirinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return conn.execute("""
    WITH pairs AS (
        SELECT m.name, l.loan_date,
               LAG(l.loan_date) OVER (PARTITION BY ___ ORDER BY ___) AS before
        FROM loans l JOIN members m ON m.id = l.member_id
    )
    SELECT name, loan_date, CAST(julianday(loan_date) - julianday(___) AS INTEGER)
    FROM pairs ORDER BY name, loan_date
""").fetchall()
```

</details>

## 10. fines

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dulu hari terlambat per peminjaman di `WITH`: tanggal kembali (atau `today` kalau NULL) dikurangi tanggal pinjam dikurangi hari gratis, minimal 0. Baru jumlahkan per anggota. Urutan `?` di dalam teks SQL harus sama dengan urutan di tuple.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return conn.execute("""
    WITH late AS (
        SELECT member_id,
               MAX(0, CAST(julianday(COALESCE(___, ?)) - julianday(loan_date) AS INTEGER) - ?) AS days
        FROM loans
    )
    SELECT m.name, SUM(late.days) * ? AS fine
    FROM late JOIN members m ON m.id = late.member_id
    GROUP BY m.id HAVING ___
    ORDER BY ___, m.name
""", ___).fetchall()
```

</details>
