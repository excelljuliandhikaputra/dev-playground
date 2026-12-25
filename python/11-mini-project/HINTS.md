# Hints: Topic 11 / Petunjuk: Topik 11

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. Student.__init__

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti class di Topik 10: simpan setiap parameter ke atribut milik objek itu sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
self.name = ___
self.scores = ___
```

</details>

## 2-5. get_average, get_grade, get_gpa, has_passed

<details><summary>Petunjuk 1: cara berpikir</summary>

Keempatnya cukup satu baris. Jangan menghitung ulang: panggil fungsi Part 2 dengan `self.scores`, atau method lain dengan `self.`. Kerjakan Part 2 (check 8-12) dulu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def get_average(self):
    return average(___)

def get_grade(self):
    return score_to_grade(self.___())
```

</details>

## 6. __str__

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu f-string yang di-return (bukan di-print). Dua desimal: `:.2f`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return f"{___} (average {___:.2f}, grade {___})"
```

</details>

## 7. to_row

<details><summary>Petunjuk 1: cara berpikir</summary>

Susun f-string bagian per bagian, lalu bandingkan dengan contoh. Rata kanan `:>3`, rata kiri `:<26`, rata kanan dengan 2 desimal `:>7.2f`. Hitung dulu statusnya di variabel terpisah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
status = "PASS" if ___ else "FAIL"
return f"{number:>3}  {self.name:<26}{___:>7.2f}  {___:<5}{___:>5.2f}  {status}"
```

</details>

## 8. score_to_grade

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari batas tertinggi dan pakai `>=` saja. Kalau program sampai di `elif` kedua, nilainya pasti di bawah 85, jadi batas atas tidak perlu ditulis.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if score >= 85:
    return "A"
elif score >= ___:
    return ___
```

</details>

## 9. grade_points

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dict dari grade ke bobot. `.get(key, default)` memberi nilai default kalau key-nya tidak ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
points = {"A": 4.0, "AB": ___, ___}
return points.get(___, ___)
```

</details>

## 10. is_passing

<details><summary>Petunjuk 1: cara berpikir</summary>

Lima huruf dianggap lulus. Pakai `in` dengan list atau tuple; hasilnya sudah True/False, jadi tidak perlu if.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return grade in (___)
```

</details>

## 11. average

<details><summary>Petunjuk 1: cara berpikir</summary>

Cek list kosong dulu, baru membagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(scores) == 0:
    return ___
return round(___ / ___, 2)
```

</details>

## 12. weighted_gpa

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua accumulator: total bobot x SKS dan total SKS. Loop memakai index karena `scores[i]` berpasangan dengan `credits[i]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for i in range(len(scores)):
    points = grade_points(score_to_grade(___))
    total += points * ___
# setelah loop: cek sum(credits) == 0, lalu bagi dan bulatkan
```

</details>

## 13. validate_score

<details><summary>Petunjuk 1: cara berpikir</summary>

`int(text)` sudah melempar ValueError untuk "abc", "85.5", dan "". Tangkap lalu raise lagi dengan pesanmu sendiri, supaya pesannya jelas. Setelah itu cek rentangnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    score = int(text)
except ValueError:
    raise ValueError("___")
if score < 0 or ___:
    raise ValueError("Score must be between 0 and 100.")
return score
```

</details>

## 14. validate_name

<details><summary>Petunjuk 1: cara berpikir</summary>

`strip()` dulu, baru cek satu per satu dan raise kalau salah. Untuk angka: loop setiap karakter dan pakai `isdigit()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
name = text.strip()
if name == "":
    raise ValueError(___)
if len(name) > ___:
    raise ValueError(___)
for character in name:
    if ___:
        raise ValueError(___)
return name.___()
```

</details>

## 15. find_student

<details><summary>Petunjuk 1: cara berpikir</summary>

Rapikan nama yang dicari sekali saja sebelum loop. Bandingkan dua-duanya dalam huruf kecil. `return None` diletakkan SETELAH loop, bukan di dalam `else`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
target = name.strip().lower()
for student in students:
    if ___ == target:
        return student
return None
```

</details>

## 16-17. best_student, worst_student

<details><summary>Petunjuk 1: cara berpikir</summary>

Anggap mahasiswa pertama yang terbaik, lalu bandingkan dengan yang lain. Pakai `>` (bukan `>=`) supaya yang pertama menang kalau seri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(students) == 0:
    return None
best = students[0]
for student in students:
    if ___ > ___:
        best = student
return best
```

</details>

## 18-19. class_average, count_passing

<details><summary>Petunjuk 1: cara berpikir</summary>

Check 18: kumpulkan `get_average()` setiap mahasiswa ke list, lalu pakai ulang `average()`. Check 19: counter biasa dengan `has_passed()`.

</details>

## 20. save_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat lagi contoh `csv.writer` di Topik 09. Header adalah satu list: `["name"] + COURSE_NAMES`. Baris mahasiswa juga satu list: `[nama] + nilai`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
with open(file_path, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name"] + ___)
    for student in students:
        writer.writerow([___] + ___)
return ___
```

</details>

## 21. load_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Bungkus dengan `try/except FileNotFoundError`. Lewati header dengan `next(reader, None)`. Untuk setiap baris: kosong -> `continue`; jumlah kolom salah -> hitung lalu `continue`; sisanya masuk `try/except ValueError`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for row in reader:
    if not row:
        continue
    if len(row) != ___:
        skipped += 1
        continue
    try:
        name = validate_name(row[0])
        scores = []
        for text in row[1:]:
            scores.append(___)
        students.append(Student(name, scores))
    except ValueError:
        ___
```

</details>

## Menu (main_menu)

<details><summary>Petunjuk 1: cara berpikir</summary>

Jangan menulis semuanya sekaligus. Buat dulu `while True` yang hanya mengenal "0" dan pilihan tak dikenal, lalu jalankan. Setelah itu tambah satu menu, jalankan, tambah lagi. Buat satu fungsi kecil per menu, misalnya `menu_add(students)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
while True:
    print(___)                       # tampilkan menu
    choice = input("Choose (0-7): ").strip()
    if choice == "0":
        print("Goodbye!")
        break
    elif choice == "1":
        menu_add(students)
    else:
        print(___)

# pola "tanya sampai benar"
while True:
    try:
        name = validate_name(input("Name: "))
        break
    except ValueError as error:
        print(f"Error: {error} Try again.")
```

</details>
