# Hints: Topic 55 / Petunjuk: Topik 55

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 6 memakai Soal 4. Soal lain berdiri sendiri. Kerjakan contoh kecilnya di kertas dulu: hampir semua soal di sini lebih mudah dipahami dengan pensil.

## 1. counterexample

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. `product([False, True], repeat=count)` sudah menghasilkan barisnya dalam urutan yang benar. `formula(*values)` memberikan nilai-nilai dalam tuple sebagai argumen terpisah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for values in product([False, True], repeat=___):
    if not formula(___):
        return ___
return ___
```

</details>

## 2. relation_kind

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Tulis satu `if all(...)` untuk setiap kata. Untuk transitif kamu butuh dua loop: setiap pasangan (a, b) dengan setiap pasangan (c, d) yang mulai di b.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = set()
if all((a, a) in pairs for a in ___):
    result.add("reflexive")
if all(___ in pairs for a, b in pairs):
    result.add("symmetric")
if all(a == b or ___ for a, b in pairs):
    result.add("antisymmetric")
if all(___ in pairs for a, b in pairs for c, d in pairs if ___):
    result.add("transitive")
return result
```

</details>

## 3. count_divisible

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Kelompok berukuran 1, 3, 5, ... ditambahkan, berukuran 2, 4, 6, ... dikurangi. Untuk setiap kelompok, hitung kelipatan `math.lcm` dari anggotanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for size in range(1, len(divisors) + 1):
    for group in combinations(divisors, ___):
        amount = limit // math.lcm(*___)
        if size % 2 == 1:
            total += amount
        else:
            ___
return total
```

</details>

## 4. bezout

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Paling pendek dengan rekursi: tanyakan jawabannya untuk `(b, a % b)`, lalu ubah x dan y dengan rumus di materi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if b == 0:
    return a, ___, 0
g, x, y = bezout(b, ___)
return g, ___, x - a // b * ___
```

</details>

## 5. power_mod

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Sama seperti contoh di materi, tapi dengan `% modulus` setelah setiap perkalian. `% modulus` di akhir penting untuk modulus 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = 1
base = base % modulus
while exponent > 0:
    if exponent % 2 == 1:
        result = result * ___ % modulus
    base = ___ % modulus
    exponent = ___
return result % ___
```

</details>

## 6. make_keys

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. `bezout(e, circle)` memberimu x dengan e * x + circle * y == 1. x bisa negatif, `%` memperbaikinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
circle = (p - 1) * ___
g, x, y = bezout(e, circle)
if g != ___:
    raise ValueError("no inverse: choose another e")
return ___, x % ___
```

</details>

## 7. groups_of

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Buat dulu dict `friends` dengan kedua arah. Lalu untuk setiap anggota yang belum terlihat, kumpulkan seluruh kelompoknya. `seen` harus berupa set.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
friends = {item: [] for item in items}
for a, b in pairs:
    friends[a].append(b)
    friends[b].append(___)
result = []
seen = set()
for item in sorted(items):
    if item in seen:
        ___
    seen.add(item)
    group = [item]
    for member in group:
        for friend in friends[___]:
            if friend not in seen:
                seen.add(friend)
                group.___
    result.append(___)
return result
```

</details>

## 8. kth_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Setiap item pertama punya blok berukuran (sisa item - 1)!. `divmod` memberi tahu blok nomor berapa, dan nomor di dalam bloknya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left = sorted(items)
result = []
while left:
    block = math.factorial(___)
    place, k = divmod(___, block)
    result.append(left.pop(___))
return result
```

</details>

## 9. color_map

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Tulis fungsi `fill(colors, count)` yang mewarnai nama berikutnya dengan `count` warna, dan mengembalikan None kalau tidak bisa. Lalu coba count = 0, 1, 2, ...

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = list(neighbors)

def fill(colors, count):
    if len(colors) == len(names):
        return ___
    name = names[len(colors)]
    used = {colors.get(other) for other in neighbors[name]}
    for color in range(count):
        if color not in ___:
            found = fill({**colors, name: ___}, count)
            if found is not None:
                return ___
    return None

count = 0
while fill({}, count) is None:
    ___
return fill({}, count)
```

</details>

## 10. solve

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. `known(clauses, number)` menyederhanakan klausa setelah satu nilai diketahui: klausa yang sudah benar hilang, kemungkinan yang salah dihapus. `search` memakai nilai gratis dulu, dan baru menebak kalau tidak ada lagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
variables = {abs(number) for clause in clauses for number in clause}

def known(clauses, number):
    return [[one for one in clause if one != ___] for clause in clauses if number not in ___]

def search(clauses, values):
    if [] in clauses:
        return ___
    if not clauses:
        return ___
    for clause in clauses:
        if len(clause) == ___:
            sure = clause[0]
            return search(known(clauses, sure), {**values, abs(sure): ___})
    guess = clauses[0][0]
    for number in (guess, ___):
        found = search(known(clauses, number), {**values, abs(number): number > 0})
        if found is not None:
            return found
    return None

values = search(clauses, {})
if values is None:
    return None
return {variable: values.get(variable, True) for variable in ___}
```

</details>
