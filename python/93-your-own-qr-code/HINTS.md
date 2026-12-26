# Hints: Topic 93 / Petunjuk: Topik 93

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

`--make` memakai kesepuluh soal. Kalau ponselmu tidak bisa membaca hasilnya padahal semua soal `[PASS]`, perbesar gambarnya dan pastikan tepi putihnya terlihat.

## 1. pick_version

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Lewati versi dari yang terkecil, dan berhenti di yang pertama muat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for version, room in ROOM.items():
    if len(text.___("utf-8")) <= ___:
        return version
return None
```

</details>

## 2. to_numbers

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Bangun dulu teks bit-nya sampai lengkap, baru potong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = text.encode("utf-8")
bits = "0100" + f"{len(data):08b}"
for byte in data:
    bits += f"{byte:___}"
bits += "0000"
numbers = []
for place in range(0, len(bits), ___):
    numbers.append(int(bits[place:place + 8], ___))
filler = 236
while len(numbers) < ___:
    numbers.append(filler)
    if filler == 236:
        filler = ___
    else:
        filler = 236
return numbers
```

</details>

## 3. times

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. `b & 1` adalah bit terakhir, `b >> 1` membuangnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = 0
while b > 0:
    if b & 1:
        result ^= ___
    a = a * 2
    if a > ___:
        a ^= 285
    b = b >> 1
return ___
```

</details>

## 4. divisor

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan divisor(2) dulu di kertas: `[1]` menjadi `[1, 1]`, lalu `[1, 1, 0]` ditambah 2 kali `[1, 1]` yang digeser satu tempat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
factors = [1]
r = 1
for _ in range(count):
    longer = factors + [___]
    for place in range(len(factors)):
        longer[place + ___] ^= times(factors[place], r)
    factors = ___
    r = times(r, ___)
return factors
```

</details>

## 5. check_numbers

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6, dengan `^=` sebagai ganti `-=` dan `times` sebagai ganti `*`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rest = data + [0] * (len(factors) - 1)
for place in range(len(___)):
    number = rest[place]
    for step in range(len(factors)):
        rest[place + step] ^= times(___, factors[step])
return rest[len(data)___]
```

</details>

## 6. draw_target

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Lewati semua sel grid-nya, bukan sel sasarannya: dengan begitu kamu tidak pernah keluar dari grid.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
new = [line[:] for line in grid]
for r in range(len(grid)):
    for c in range(len(grid)):
        distance = ___(abs(r - row), abs(c - column))
        if distance < len(___):
            new[r][c] = rings[___]
return new
```

</details>

## 7. zigzag

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Balik daftar barisnya setelah setiap pasangan kolom.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
cells = []
upward = True
column = len(grid) - 1
while column > 0:
    if column == 6:
        column = ___
    rows = range(len(grid))
    if upward:
        rows = ___(rows)
    for row in rows:
        for c in (column, column - 1):
            if grid[row][c] is ___:
                cells.append((row, c))
    upward = not ___
    column -= 2
return cells
```

</details>

## 8. apply_mask

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Salin grid-nya baris demi baris, lalu ubah salinannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
new = [line[:] for line in grid]
for row, column in cells:
    if number == 0:
        turn = (row + column) % 2 == 0
    elif number == 1:
        turn = ___ % 2 == 0
    elif number == 2:
        turn = column % ___ == 0
    else:
        turn = (row + column) % 3 == 0
    if turn:
        new[row][column] = 1 - ___
return new
```

</details>

## 9. ugliness

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Hitung garisnya dan perseginya terpisah. Sel tambahan `None` di ujung menutup kelompok terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
points = 0
for line in list(grid) + list(zip(___)):
    length = 0
    before = None
    for cell in list(line) + [None]:
        if cell == before:
            length += 1
        else:
            if length >= 5:
                points += length - ___
            before = cell
            length = ___
for row in range(len(grid) - 1):
    for column in range(len(grid) - 1):
        four = {grid[row][column], grid[row][column + 1], grid[row + 1][column], grid[row + 1][column + 1]}
        if len(four) == ___:
            points += 3
return points
```

</details>

## 10. format_bits

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan dengan list berisi 0 dan 1. Pembagiannya sama seperti Soal 5, hanya dengan bit.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
bits = [int(bit) for bit in five] + [0] * 10
key = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1]
for place in range(___):
    if bits[place] == 1:
        for step in range(11):
            bits[place + step] ^= key[___]
together = five + "".join(str(bit) for bit in bits[___:])
result = ""
for bit, other in zip(together, "101010000010010"):
    result += str(int(bit) ^ int(___))
return result
```

</details>
