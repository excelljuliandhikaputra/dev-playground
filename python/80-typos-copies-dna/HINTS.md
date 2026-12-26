# Hints: Topic 80 / Petunjuk: Topik 80

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 5 memakai Soal 4. Soal lainnya berdiri sendiri. Soal 9 dipakai oleh `--diff`.

## 1. different_places

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Periksa panjangnya dulu. Setelah itu `zip` dan hitung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(a) != len(b):
    return ___
count = 0
for x, y in zip(a, b):
    if x != ___:
        count += 1
return count
```

</details>

## 2. other_strand

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Buat dictionary A -> T, T -> A, C -> G, G -> C. Jangan lupa membalik hasilnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
other = {"A": "T", "T": "A", "C": "G", "G": ___}
result = ""
for letter in dna:
    result += other[___]
return result[::___]
```

</details>

## 3. find_almost

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Untuk setiap jendela, hitung huruf yang berbeda.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
size = len(pattern)
result = []
for start in range(len(text) - size + ___):
    window = text[start:start + ___]
    wrong = sum(x != y for x, y in zip(window, pattern))
    if wrong <= ___:
        result.append(start)
return result
```

</details>

## 4. edit_distance

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Kamu hanya butuh dua baris dari tabelnya: baris di atas dan baris yang sedang diisi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
above = list(range(len(b) + 1))
for i in range(1, len(a) + 1):
    row = [i]
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            change = above[j - 1]
        else:
            change = above[j - 1] + ___
        row.append(min(above[j] + 1, row[j - 1] + 1, ___))
    above = ___
return above[-1]
```

</details>

## 5. correct

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Buat tuple `(jarak, -frekuensi, kata)` untuk setiap kata yang dikenal. Hati-hati: `min` dari list kosong itu error.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if word in known:
    return word
found = []
for other in known:
    found.append((edit_distance(word, other), -known[other], ___))
if not found:
    return None
distance, often, best = min(___)
if distance > ___:
    return None
return best
```

</details>

## 6. protein

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. `dna.find("ATG")` memberi -1 kalau tidak ada. Lompat tiga huruf setiap kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
start = dna.find("ATG")
if start == ___:
    return ""
result = ""
for place in range(start, len(dna) - 2, ___):
    letter = CODE[dna[place:place + 3]]
    if letter == "*":
        return ___
    result += letter
return result
```

</details>

## 7. copied_part

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Buat fungsi kecil yang mengubah sebuah teks menjadi set berisi potongan. List tidak bisa masuk ke set, tuple bisa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def pieces(text):
    words = re.findall(r"\w+", text.lower())
    result = set()
    for place in range(len(words) - size + 1):
        result.add(tuple(words[place:place + ___]))
    return result

first = pieces(a)
second = pieces(b)
if len(first | second) == 0:
    return ___
return round(len(first & second) / len(first | ___), 4)
```

</details>

## 8. longest_copy

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8, tabel kiri. Ingat angka terbesar dan di mana potongannya berakhir di `a`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = 0
end = 0
above = [0] * (len(b) + 1)
for i in range(1, len(a) + 1):
    row = [0] * (len(b) + 1)
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            row[j] = above[___] + 1
            if row[j] > best:
                best = ___
                end = ___
    above = row
return a[end - best:end]
```

</details>

## 9. diff

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8 (tabel kanan) dan 9. `keep[i][j]` adalah jumlah baris yang bisa tetap mulai dari `old[i]` dan `new[j]`. Isi dari akhir ke awal, lalu berjalan dari awal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = len(old)
columns = len(new)
keep = [[0] * (columns + 1) for _ in range(rows + 1)]
for i in range(rows - 1, -1, -1):
    for j in range(columns - 1, -1, -1):
        if old[i] == new[j]:
            keep[i][j] = keep[i + 1][j + 1] + ___
        else:
            keep[i][j] = max(keep[i + 1][j], keep[i][___])
result = []
i = 0
j = 0
while i < rows and j < columns:
    if old[i] == new[j]:
        result.append((" ", old[i]))
        i += 1
        j += 1
    elif keep[i + 1][j] >= keep[i][j + 1]:
        result.append((___, old[i]))
        i += 1
    else:
        result.append(("+", ___))
        j += 1
for line in old[i:]:
    result.append(("-", line))
for line in new[j:]:
    result.append((___, line))
return result
```

</details>

## 10. put_together

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Dictionary dari awal potongan ke potongannya, dan set berisi semua akhir. Potongan pertama adalah yang awalnya tidak ada di set itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
begins = {}
ends = set()
for piece in pieces:
    begins[piece[:overlap]] = ___
    ends.add(piece[-overlap:])
for piece in pieces:
    if piece[:overlap] not in ___:
        current = piece
result = [current]
while current[-overlap:] in begins:
    current = begins[current[___:]]
    result.append(current[___:])
return "".join(result)
```

</details>
