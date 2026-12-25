# Hints: Topic 31 / Petunjuk: Topik 31

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Hitung dulu contoh kecilnya di kertas. Kalau kamu bisa mengerjakannya dengan tangan, kodenya tinggal menuliskan langkah yang sama.

## 1. dot

<details><summary>Petunjuk 1: cara berpikir</summary>

Periksa panjangnya dulu, baru hitung. `zip(a, b)` memberi pasangan angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(a) != ___:
    raise ValueError("The vectors must have the same length.")
total = 0
for first, second in zip(a, b):
    total += ___
return total
```

</details>

## 2. multiply

<details><summary>Petunjuk 1: cara berpikir</summary>

Hasilnya punya baris sebanyak A dan kolom sebanyak B. Kolom j dari B = item nomor j dari setiap baris B, jadi ambil dengan list comprehension.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for row in A:
    new_row = []
    for j in range(len(___)):
        column = [line[___] for line in B]
        new_row.append(___)
    result.append(new_row)
return result
```

</details>

## 3. rotate

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3. Ubah derajat ke radian dulu. Titiknya ada di baris, jadi pakai `points @ turn.T`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
angle = ___
turn = np.array([[np.cos(angle), ___],
                 [np.sin(angle), ___]])
return points @ ___
```

</details>

## 4. angle_between

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung hasil kali kedua panjang dulu: kalau 0, langsung kembalikan None. Lalu cosinus, `np.clip`, `np.arccos`, `np.degrees`, dan terakhir pembulatan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lengths = np.linalg.norm(a) * ___
if lengths == 0:
    return ___
cosine = np.clip(___, -1, 1)
return round(float(np.degrees(___)), 1)
```

</details>

## 5. determinant

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua kasus: `len(A) == 2` atau 3. Beri nama a sampai i pada kesembilan angkanya dengan unpacking, lalu salin rumus di basics bagian 5 dengan teliti. Tandanya plus, minus, plus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(A) == 2:
    return A[0][0] * A[1][1] - ___
(a, b, c), (d, e, f), (g, h, i) = A
return a * (e * i - f * h) - b * (___) + c * (___)
```

</details>

## 6. poly_slope

<details><summary>Petunjuk 1: cara berpikir</summary>

Posisi di list adalah pangkatnya. Setiap angka dikali posisinya, lalu semuanya bergeser satu tempat ke kiri: angka pertama hilang. `enumerate` memberi posisi dan angka sekaligus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(numbers) == 1:
    return ___
result = []
for power, number in enumerate(numbers):
    if power > 0:
        result.append(___)
return result
```

</details>

## 7. neuron_slopes

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga mesin berurutan, jadi tiga kemiringan yang dikalikan: `2 * (p - y)`, lalu `p * (1 - p)`, lalu `x` untuk w atau `1` untuk b. Hitung bagian yang sama sekali saja.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
z = w * x + b
p = 1 / (1 + np.exp(-z))
db = 2 * (p - y) * ___
dw = db * ___
return float(dw), float(db)
```

</details>

## 8. fit_exactly

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 10, tapi X bisa punya beberapa kolom. `np.column_stack` menempelkan kolom berisi 1. Hasil `solve` berisi semua bobot, dan intercept di posisi terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
table = np.column_stack([X, ___])
answer = np.linalg.solve(table.T @ table, ___)
return answer[___], float(answer[___])
```

</details>

## 9. solve_system

<details><summary>Petunjuk 1: cara berpikir</summary>

Gabungkan A dan b menjadi satu tabel float. Untuk setiap kolom: cari baris pivot HANYA dari baris `column` ke bawah, tukar, bagi, lalu nolkan kolom itu di semua baris lain. `np.argmax(np.abs(...))` menghitung dari potongan tabel, jadi tambahkan `column` ke hasilnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = len(b)
table = np.column_stack([A, b]).astype(float)
for column in range(n):
    best = column + np.argmax(np.abs(table[___, column]))
    if abs(table[best, column]) < 0.000000001:
        return ___
    table[[column, best]] = table[___]
    table[column] = table[column] / ___
    for row in range(n):
        if row != ___:
            table[row] = table[row] - ___ * table[column]
return table[:, ___]
```

</details>

## 10. strongest_direction

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop pendek dari basics bagian 7, dengan vektor awal berisi 1. Nilai eigennya dihitung sekali saja, setelah loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
v = np.ones(len(A))
for step in range(steps):
    v = ___
    v = v / ___
return float(___), v
```

</details>
