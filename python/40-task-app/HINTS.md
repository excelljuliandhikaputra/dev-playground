# Hints: Topic 40 / Petunjuk: Topik 40

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kerjakan berurutan: setiap fungsi memakai fungsi sebelumnya. Setelah Part 1 dan `app` selesai, jalankan aplikasinya. Kalau halamannya menampilkan "The server made a mistake", penyebab persisnya tertulis di terminal.

## 1. create_tables

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3, dengan `CREATE TABLE IF NOT EXISTS`. Aturannya ditulis di belakang setiap kolom: `NOT NULL`, `UNIQUE`, `REFERENCES courses(id)`, `DEFAULT 0`, `CHECK (...)` (Topik 34 bagian 3).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
conn.executescript("""
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL ___
    );
    CREATE TABLE ___ tasks (
        id INTEGER PRIMARY KEY,
        course_id INTEGER NOT NULL REFERENCES ___,
        title TEXT ___,
        due TEXT NOT NULL,
        done INTEGER NOT NULL DEFAULT ___ CHECK (done IN (___))
    );
""")
```

</details>

## 2. course_id

<details><summary>Petunjuk 1: cara berpikir</summary>

`INSERT OR IGNORE` tidak melakukan apa-apa kalau namanya sudah ada. Setelah itu, matkulnya PASTI ada, jadi cukup SELECT id-nya. `fetchone()` memberi tuple berisi satu nilai.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
with conn:
    conn.execute("INSERT OR IGNORE INTO courses (name) VALUES (?)", (___))
return conn.execute("SELECT id FROM courses WHERE ___ = ?", (name,)).fetchone()[___]
```

</details>

## 3. add_task

<details><summary>Petunjuk 1: cara berpikir</summary>

Cari dulu id matkulnya dengan fungsimu di nomor 2. Lalu INSERT dengan empat tanda `?`. Id baris baru ada di `cursor.lastrowid`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
number = course_id(conn, ___)
with conn:
    cursor = conn.execute(
        "INSERT INTO tasks (course_id, title, due, done) VALUES (?, ?, ?, ?)",
        (number, task["title"], ___, ___))
return ___
```

</details>

## 4. find_tasks

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4 dan 5 digabung. Mulai tanpa filter sampai hasilnya benar, baru tambah kedua syarat. Periksa dengan `is not None`, karena `done=False` juga sebuah filter!

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
conditions, values = [], []
if done is not None:
    conditions.append("tasks.done = ?")
    values.append(___)
if course is not None:
    conditions.append("___")
    values.append(course)
sql = """SELECT tasks.id, courses.name, tasks.title, tasks.due, tasks.done
         FROM tasks JOIN courses ON ___"""
if conditions:
    sql += " WHERE " + ___.join(conditions)
sql += " ORDER BY ___"
tasks = []
for number, name, title, due, is_done in conn.execute(sql, ___):
    tasks.append({"id": number, "course": name, "title": title, "due": due, "done": ___})
return tasks
```

</details>

## 5. get_task

<details><summary>Petunjuk 1: cara berpikir</summary>

Cara termudah: telusuri hasil `find_tasks(conn)` dan kembalikan tugas dengan id yang cocok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for task in ___:
    if ___:
        return task
return ___
```

</details>

## 6. change_task

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Telusuri daftar nama buatanmu, bukan key dari `changes`. `course` berbeda: yang disimpan adalah `course_id`, jadi nilainya hasil dari fungsi nomor 2.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
columns, values = [], []
for name in ("title", ___):
    if name in changes:
        columns.append(f"{name} = ?")
        values.append(___)
if "course" in changes:
    columns.append("___ = ?")
    values.append(course_id(conn, changes["course"]))
values.append(task_id)
with conn:
    cursor = conn.execute(f"UPDATE tasks SET {', '.join(columns)} WHERE ___ = ?", values)
return cursor.___ == 1
```

</details>

## 7. delete_task

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu DELETE dengan WHERE, lalu `rowcount` seperti di nomor 6.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
with conn:
    cursor = conn.execute("DELETE FROM tasks WHERE ___", (task_id,))
return ___
```

</details>

## 8. course_summary

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Mulai dengan `SELECT courses.name FROM courses LEFT JOIN tasks ... GROUP BY courses.id`, lalu tambah satu kolom setiap kali. "Terlambat" punya dua syarat: `tasks.done = 0 AND tasks.due < ?`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = conn.execute("""
    SELECT courses.name,
           COALESCE(SUM(tasks.done = 0), 0),
           COALESCE(SUM(___), 0),
           COALESCE(SUM(tasks.done = 0 AND ___), 0),
           ___(CASE WHEN tasks.done = 0 THEN ___ END)
    FROM courses ___ tasks ON tasks.course_id = courses.id
    GROUP BY courses.id
    ORDER BY ___
""", (today,))
summary = []
for name, still_open, done, late, next_due in rows:
    summary.append({"course": name, "open": still_open, "done": done, "late": ___, "next_due": next_due})
return summary
```

</details>

## 9. check_task

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan `is_date` (nomor 10) dulu. Lalu satu loop untuk course dan title, karena aturannya sama, dan dua blok terpisah untuk due dan done. Urutan errors mengikuti urutan nama. Pesan "Nothing to change." paling akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clean, errors = {}, []
for name in ("course", "title"):
    if name not in data:
        if everything:
            errors.append(f"{name} is missing.")
    elif not isinstance(data[name], ___) or data[name].strip() == "":
        errors.append(f"{name} must be a text.")
    elif len(data[name].strip()) > ___:
        errors.append(f"{name} is too long.")
    else:
        clean[name] = ___
if "due" not in data:
    if everything:
        errors.append("due is missing.")
elif ___:
    clean["due"] = data["due"]
else:
    errors.append("due must be a date like 2026-12-31.")
if "done" not in data:
    if everything:
        clean["done"] = ___
elif isinstance(data["done"], ___):
    clean["done"] = data["done"]
else:
    errors.append("done must be true or false.")
if clean == {} and ___:
    errors.append("Nothing to change.")
return clean, errors
```

</details>

## 10. is_date

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8: ubah ke tanggal, ubah kembali ke teks, bandingkan. Dua jenis error berarti False.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    return date.fromisoformat(value).___ == value
except (TypeError, ___):
    return False
```

</details>

## 11. split_path

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10: `rpartition("/")` memberi tiga bagian. Yang di tengah hanya garis miringnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
front, slash, last = path.rpartition(___)
if last.___:
    return front, ___
return path, None
```

</details>

## 12. app

<details><summary>Petunjuk 1: cara berpikir</summary>

Pecah menjadi langkah: (1) potong URL dan path, (2) tentukan method apa saja yang boleh untuk path ini, (3) tangani 404 dan 405, (4) satu blok per request. Untuk POST dan PATCH, pemeriksaannya sama, hanya `everything` yang berbeda.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
path, params = split_url(url)
path, task_id = split_path(path)
if path == "/api/courses" and task_id is None:
    allowed = ["GET"]
elif path == "/api/tasks" and task_id is None:
    allowed = ["GET", ___]
elif path == "/api/tasks":
    allowed = [___]
else:
    return 404, {"errors": ["Not found."]}
if method ___:
    return 405, {"errors": ["Method not allowed."]}

if path == "/api/courses":
    return 200, ___
if method == "GET":
    done = params.get("done")
    if done not in (None, "0", "1"):
        return ___, {"errors": ["done must be 0 or 1."]}
    if done is not None:
        done = int(done)
    return 200, find_tasks(conn, done, params.get(___))
if task_id is not None and get_task(conn, task_id) is None:
    return ___, {"errors": ["Not found."]}
if method == "DELETE":
    ___
    return 204, None

try:
    data = read_json(body)
except ValueError as error:
    return 400, {"errors": [___]}
clean, errors = check_task(data, everything=___)
if errors:
    return 400, {"errors": errors}
if method == "POST":
    task_id = ___
    return 201, get_task(conn, task_id)
change_task(conn, task_id, ___)
return 200, ___
```

</details>
