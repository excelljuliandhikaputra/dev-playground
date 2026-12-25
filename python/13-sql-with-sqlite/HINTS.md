# Hints: Topic 13 / Petunjuk: Topik 13

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Resep yang sama untuk semua soal: tulis SQL, `cursor.execute(sql, (nilai,))`, lalu `fetchall()` atau `fetchone()`. Urutan bagian SQL selalu: SELECT, FROM, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

## 1. students_from_city

<details><summary>Petunjuk 1: cara berpikir</summary>

Kolom apa yang diminta? Dari tabel mana? Syaratnya apa? Urut berdasarkan apa? Jawab empat pertanyaan itu dan SQL-nya jadi. Tuple satu item butuh koma: `(city,)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
sql = """
    SELECT ___, ___
    FROM students
    WHERE ___ = ?
    ORDER BY ___
"""
```

</details>

## 2. count_students

<details><summary>Petunjuk 1: cara berpikir</summary>

`COUNT(*)` menghasilkan satu baris dengan satu kolom, jadi pakai `fetchone()[0]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
cursor.execute("SELECT COUNT(*) FROM ___ WHERE ___ = ?", (___,))
return cursor.fetchone()[0]
```

</details>

## 3. search_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga tanda `?` berarti tiga nilai di tuple, dengan urutan yang sama seperti di SQL.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
WHERE name LIKE ? AND entry_year BETWEEN ? AND ?
```

</details>

## 4. update_score

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga langkah: UPDATE, commit, SELECT. WHERE harus memuat student_id DAN course_id; tanpa WHERE, semua nilai berubah. `fetchone()` otomatis memberi None kalau barisnya tidak ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
cursor.execute("UPDATE enrollments SET ___ = ? WHERE ___ = ? AND ___ = ?", (new_score, ___, ___))
conn.commit()
```

</details>

## 5. course_stats

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris per mata kuliah berarti `GROUP BY course_id`. Nilai NULL otomatis dilewati oleh `COUNT(score)`, MIN, MAX, dan AVG.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
SELECT course_id, COUNT(___), MIN(___), ___, ROUND(AVG(___), 2)
FROM enrollments
GROUP BY ___
ORDER BY ___
```

</details>

## 6. scores_of_student

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari enrollments (tabel penghubung), lalu JOIN dua kali: sekali ke students, sekali ke courses.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
FROM enrollments AS e
JOIN students AS s ON e.student_id = ___
JOIN courses AS c ON e.course_id = ___
WHERE ___ = ?
```

</details>

## 7. top_students

<details><summary>Petunjuk 1: cara berpikir</summary>

WHERE menyaring baris sebelum dikelompokkan; HAVING menyaring kelompok sesudahnya. Rata-rata baru ada setelah GROUP BY, jadi pakai HAVING.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
GROUP BY s.id
HAVING AVG(___) >= ?
ORDER BY average DESC, ___
LIMIT ?
```

</details>

## 8. replace_enrollments

<details><summary>Petunjuk 1: cara berpikir</summary>

DELETE, lalu buat list baris baru, `executemany`, commit, COUNT. `executemany` dengan list kosong tidak masalah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = [(student_id, course_id, score) for ___, ___ in course_scores]
cursor.executemany("INSERT INTO enrollments (student_id, course_id, score) VALUES (?, ?, ?)", rows)
```

</details>

## 9. grade_report

<details><summary>Petunjuk 1: cara berpikir</summary>

CASE dicek dari atas ke bawah, seperti if/elif. Tulis `score IS NULL` paling atas (bukan `= NULL`).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
CASE
    WHEN e.score IS NULL THEN 'Not graded'
    WHEN e.score >= 85 THEN 'A'
    ___
    ELSE 'E'
END AS letter
```

</details>

## 10. course_overview

<details><summary>Petunjuk 1: cara berpikir</summary>

Tabel yang semua barisnya harus tetap ada ditulis di sebelah kiri: `courses LEFT JOIN enrollments`. Hitung kolom dari enrollments, bukan `*`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
SELECT c.name, c.credits, COUNT(e.___) AS students, ROUND(AVG(___), 2)
FROM courses AS c
LEFT JOIN enrollments AS e ON ___
GROUP BY ___
ORDER BY ___ DESC, ___
```

</details>
