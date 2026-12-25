# Hints: Topic 36 / Petunjuk: Topik 36

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Di topik ini kodenya sudah ada, tapi rusak. Petunjuk 1 memberi tahu cara mencari penyebabnya, Petunjuk 2 menunjukkan kode yang sudah benar dengan bagian kosong. Coba dulu rencana di basics bagian 10.

## 1. total_price

<details><summary>Petunjuk 1: cara berpikir</summary>

Baca baris terakhir error-nya: jenis nilai apa yang dijumlahkan? Isi list-nya datang dari `input()`, jadi tipenya apa?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for price in prices:
    total = total + ___
return total
```

</details>

## 2. increases

<details><summary>Petunjuk 1: cara berpikir</summary>

Untuk list berisi 3 nilai, `range(len(marks))` memberi i = 0, 1, 2. Tulis di kertas elemen mana yang dibaca `marks[i + 1]` saat i = 2. Ada berapa pasangan tetangga di list berisi 3 nilai?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = 0
for i in range(___):
    if marks[i + 1] > marks[i]:
        count += 1
return count
```

</details>

## 3. phone_line

<details><summary>Petunjuk 1: cara berpikir</summary>

`KeyError` muncul di baris `contacts[name]`, sebelum `if`-nya sempat jalan. Method dict mana yang memberi nilai cadangan (Topik 03)?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
name = name.strip()
number = contacts.___
return f"{name}: {number}"
```

</details>

## 4. count_passing

<details><summary>Petunjuk 1: cara berpikir</summary>

Taruh `print(f"{mark=} {count=}")` sebagai baris terakhir di dalam loop. Kapan `count` kembali ke 0? Coba juga list kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
___
for mark in marks:
    if mark >= 60:
        count += 1
return count
```

</details>

## 5. warmest

<details><summary>Petunjuk 1: cara berpikir</summary>

Telusuri dengan tangan untuk [-12, -5]: apakah -12 > 0? Apakah -5 > 0? Jadi `highest` harus dimulai dari apa?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
highest = ___
for temperature in temperatures:
    if temperature > highest:
        highest = temperature
return highest
```

</details>

## 6. all_filled

<details><summary>Petunjuk 1: cara berpikir</summary>

Berapa kali loop ini berputar? Taruh `print(f"{answer=}")` di baris pertama loop. Kapan kamu baru boleh yakin bahwa SEMUA jawaban terisi?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for answer in answers:
    if answer.strip() == "":
        return False
___
```

</details>

## 7. without_failing

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat basics bagian 7 d: loop dan `remove` pada list yang sama. Jangan menghapus dari list lama, kumpulkan yang bagus di list baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
good = ___
for mark in marks:
    if mark ___:
        good.append(mark)
return good
```

</details>

## 8. new_student

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat basics bagian 7 e: list di baris `def` hanya dibuat sekali. Ubah juga baris `def` menjadi `marks=None`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if marks is ___:
    marks = ___
return {"name": name, "marks": marks}
```

</details>

## 9. seat_map

<details><summary>Petunjuk 1: cara berpikir</summary>

Ada dua bug. Pertama, jalankan `seat_map(2, 3, [(1, 2)])` dan lihat baris mana yang terisi: apakah itu baris 1? Kedua, lihat basics bagian 7 e: `* rows` membuat berapa list yang berbeda?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
seats = [["."] * columns for ___]
for row, column in taken:
    seats[___][column - 1] = "X"
return seats
```

</details>

## 10. ranking

<details><summary>Petunjuk 1: cara berpikir</summary>

Cari satu per satu, dan jalankan setelah setiap perbaikan. (1) Apa isi `line` saat crash? Pakai `print(f"{line=}")`. (2) Apakah "100" > "90" untuk teks? (3) Siapa yang lebih dulu kalau nilainya sama? Lihat Topik 12 bagian 3, atau pakai minus di depan nilai supaya yang tertinggi di depan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
students = []
for line in text.split("\n"):
    if ___:
        continue
    name, mark = line.split(":")
    students.append((___, ___))
students.sort(key=lambda student: (___, student[0]))
return students
```

</details>
