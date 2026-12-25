# Hints: Topic 12 / Petunjuk: Topik 12

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. passing_scores

<details><summary>Petunjuk 1: cara berpikir</summary>

Bentuknya: `[yang disimpan for item in list if syarat]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return [score for score in ___ if ___]
```

</details>

## 2. curve_scores

<details><summary>Petunjuk 1: cara berpikir</summary>

Di sini tidak ada yang dibuang, hanya nilainya yang berubah. Jadi `if ... else ...` ada di DEPAN `for`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return [100 if ___ > 100 else ___ for score in scores]
```

</details>

## 3. grade_book

<details><summary>Petunjuk 1: cara berpikir</summary>

`zip(names, scores)` memberi pasangan (nama, nilai). Dict comprehension: `{key: value for ...}`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return {name: ___ for name, score in zip(___, ___)}
```

</details>

## 4. grade_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Bagian dalam mengerjakan satu baris, bagian luar mengulanginya untuk semua baris.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return [[score_to_grade(___) for score in row] for row in ___]
```

</details>

## 5. rank_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua langkah: urutkan dict-nya, lalu ambil namanya saja. Key tuple dibandingkan dari kiri: rata-rata dulu, kalau sama baru nama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ranked = sorted(students, key=lambda student: (-student["average"], ___))
return [___ for student in ranked]
```

</details>

## 6. semester_status

<details><summary>Petunjuk 1: cara berpikir</summary>

Urutan pengecekannya penting dan sudah ditulis di soal. Pakai empat `return`. Untuk jumlah yang gagal: `len([...])` atau `sum(1 for ...)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if not scores:
    return "no scores"
if any(score < 0 or ___ for score in scores):
    return "invalid"
if all(___ for score in scores):
    return "all passed"
failed = len([___])
return f"{failed} failed"
```

</details>

## 7. student_record

<details><summary>Petunjuk 1: cara berpikir</summary>

`scores` di dalam fungsi adalah tuple, `info` adalah dict. Buat dict baru, lalu gabungkan dengan `result.update(info)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
average = round(sum(scores) / len(scores), 2) if scores else ___
record = {"name": name, "scores": ___, "average": average}
record.update(___)
return record
```

</details>

## 8. save_course_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan per langkah dan print hasil sementaranya. `data["courses"]` adalah list berisi dict.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
with open(source_path) as file:
    data = json.load(file)
courses = data["courses"]
best = max(courses, key=lambda course: ___)
report = {
    "student": ___,
    "total_credits": sum(___ for course in courses),
    "best_course": best[___],
    "grades": {___: ___ for course in courses},
}
with open(output_path, "w") as file:
    json.dump(___, file, indent=2)
return report
```

</details>

## 9. make_groups

<details><summary>Petunjuk 1: cara berpikir</summary>

Ikuti urutannya persis; urutan lain memberi hasil acak yang berbeda. `range(0, len(copy), size)` memberi posisi awal setiap kelompok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
random.seed(seed)
copy = names[:]
random.shuffle(copy)
return [copy[start:___] for start in range(0, ___, ___)]
```

</details>

## 10. deadline_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat fungsi bantu kecil yang mengubah "2026-12-25" menjadi date. Urutkan dulu, baru buat teksnya. `abs(days)` membuat hari yang terlambat jadi positif.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def to_date(text):
    year, month, day = text.split("-")
    return date(int(year), ___, ___)

lines = []
for task, text in sorted(tasks.items(), key=lambda item: (to_date(item[1]), item[0])):
    due = to_date(text)
    days = (due - today).days
    n = abs(days)
    unit = "day" if n == 1 else "days"
    if days > 0:
        lines.append(f"{task}: {n} {unit} left ({due.strftime('%d/%m/%Y')})")
    elif days == 0:
        ___
    else:
        ___
return lines
```

</details>
