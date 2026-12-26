# Hints: Topic 85 / Petunjuk: Topik 85

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. `--draw` memakai semuanya.

## 1. star_corners

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Sudut berikutnya adalah `(place + step) % corners`. Berhenti kalau kembali ke 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
path = [0]
place = step % ___
while place != ___:
    path.append(place)
    place = (place + step) % corners
return path
```

</details>

## 2. rhythm

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Mulai dengan list berisi titik, lalu isi x di tempat setiap ketukan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
signs = ["."] * steps
for beat in range(beats):
    signs[math.ceil(beat * steps / ___)] = "x"
return "".join(___)
```

</details>

## 3. kaleidoscope

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Cermin kanan untuk setiap baris, lalu cermin bawah untuk seluruh list.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
half = []
for row in rows:
    half.append(row + row[::___])
return half + half[::___]
```

</details>

## 4. grow

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Di setiap langkah, bangun teks baru tanda demi tanda.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for _ in range(steps):
    new = ""
    for sign in start:
        new += rules.get(sign, ___)
    start = ___
return start
```

</details>

## 5. draw

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Hitung dengan angka lengkap, dan bulatkan hanya saat menyimpan garisnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x = 0
y = 0
direction = 90
remembered = []
lines = []
for sign in commands:
    if sign == "F":
        new_x = x + math.cos(math.radians(direction))
        new_y = y + math.___(math.radians(direction))
        lines.append(((round(x, 3), round(y, 3)), (round(new_x, 3), round(new_y, 3))))
        x = new_x
        y = ___
    elif sign == "+":
        direction += angle
    elif sign == "-":
        direction ___ angle
    elif sign == "[":
        remembered.append((x, y, direction))
    elif sign == "]":
        x, y, direction = remembered.___()
return lines
```

</details>

## 6. fit

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Satu skala untuk kedua arah. Ukur setiap titik dari tengah gambar, dan y dibalik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
all_x = []
all_y = []
for line in lines:
    for x, y in line:
        all_x.append(x)
        all_y.append(y)
middle_x = (min(all_x) + max(all_x)) / 2
middle_y = (min(all_y) + max(all_y)) / 2
scale = size / max(max(all_x) - min(all_x), max(all_y) - ___)
result = []
for line in lines:
    new = []
    for x, y in line:
        new_x = size / 2 + (x - middle_x) * scale
        new_y = size / 2 ___ (y - middle_y) * scale
        new.append((round(new_x, 2), round(new_y, 2)))
    result.append(tuple(___))
return result
```

</details>

## 7. followers

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. `zip(words, words[1:])` memberi setiap kata bersama kata berikutnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
words = text.split()
result = {}
for word, following in zip(words, words[___:]):
    if word not in result:
        result[word] = ___
    result[word].append(___)
return result
```

</details>

## 8. tell

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Selama masih ada celah: isi yang pertama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = re.search(r"#(\w+)#", text)
while found:
    choice = rng.choice(rules[found[___]])
    text = text[:found.start()] + choice + text[found.___():]
    found = re.search(r"#(\w+)#", ___)
return text
```

</details>

## 9. mountains

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Untuk setiap lapisan: tempatnya, bilangan bulat sebelumnya, dan `t`. `%` membuat list-nya mulai lagi dari awal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for layer in range(layers):
    place = x * 2 ** layer
    before = int(place)
    t = place - ___
    a = values[before % len(values)]
    b = values[(before + 1) % ___]
    height = a + (b - a) * (3 * t ** 2 - 2 * t ** 3)
    total += height / 2 ** ___
return round(total, 4)
```

</details>

## 10. maze

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. `way` adalah jalan dari awal sampai tempatmu sekarang. Tidak ada tetangga baru? Mundur satu langkah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
way = [(0, 0)]
seen = {(0, 0)}
doors = set()
while way:
    x, y = way[___]
    choices = []
    for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= a < width and 0 <= b < height and (a, b) not in ___:
            choices.append((a, b))
    if choices:
        cell = rng.choice(choices)
        doors.add((min(cell, (x, y)), ___(cell, (x, y))))
        seen.add(cell)
        way.append(___)
    else:
        way.___()
return doors
```

</details>
