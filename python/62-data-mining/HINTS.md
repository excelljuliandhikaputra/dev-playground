# Hints: Topic 62 / Petunjuk: Topik 62

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Setiap soal berdiri sendiri. Kalau checker berkata "terlalu lama", jangan percepat loop-mu: cari cara yang tidak membandingkan semuanya.

## 1. rule_quality

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Hitung dulu tiga jumlah: keranjang berisi `first`, berisi `second`, berisi keduanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = len(baskets)
with_first = sum(first in basket for basket in baskets)
with_second = sum(___ for basket in baskets)
with_both = sum(first in basket ___ second in basket for basket in baskets)
confidence = with_both / ___
return with_both / n, confidence, confidence / (___)
```

</details>

## 2. similarity

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `&` adalah irisan, `|` adalah gabungan. Tangani dua set kosong lebih dulu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
everything = a | b
if not everything:
    return ___
return len(___) / len(everything)
```

</details>

## 3. how_strange

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Untuk setiap titik, urutkan jarak ke semua titik lain. Bandingkan nomornya, bukan titiknya, karena dua titik bisa berada di tempat yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for own in range(len(points)):
    distances = []
    for other in range(len(points)):
        if ___:
            distances.append(math.dist(points[own], points[other]))
    distances.sort()
    result.append(distances[___])
return result
```

</details>

## 4. frequent_sets

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Simpan untuk setiap set di keranjang nomor berapa saja ia ada. Maka keranjang untuk dua set bersama adalah irisannya (`&`), dan kamu tidak perlu membaca semua keranjang lagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
where = {}
for number, basket in enumerate(baskets):
    for product in basket:
        where.setdefault(frozenset([product]), set()).add(number)
single = {items: places for items, places in where.items() if len(places) >= ___}
result = {}
level = single
while level:
    bigger = {}
    for items, places in level.items():
        result[items] = ___
        for one, others in single.items():
            together = places & ___
            if not one <= items and len(together) >= least:
                bigger[items | ___] = together
    level = ___
return result
```

</details>

## 5. important_pages

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Hitung dulu berapa peluang yang hilang di halaman tanpa tautan (`lost`). Itu dibagi rata ke semua halaman.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = len(links)
chances = {page: 1 / count for page in links}
for _ in range(rounds):
    lost = sum(chances[page] for page in links if not ___)
    new = {page: (1 - stay) / count + stay * ___ for page in links}
    for page in links:
        for goal in links[page]:
            new[goal] += stay * chances[page] / ___
    chances = ___
return chances
```

</details>

## 6. fingerprint

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Untuk setiap nomor i, cari yang terendah dari semua kata.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for i in range(___):
    result.append(min(number_for(___) for word in words))
return result
```

</details>

## 7. possible_twins

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Key kotaknya adalah tuple (posisi, potongan). Potongan harus menjadi tuple, karena list tidak bisa menjadi key. `combinations(sorted(names), 2)` memberi semua pasangan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
boxes = {}
for name, numbers in prints.items():
    for begin in range(0, len(numbers), ___):
        piece = tuple(numbers[begin:___])
        boxes.setdefault((___, piece), []).append(name)
result = set()
for names in boxes.values():
    for pair in combinations(___, 2):
        result.add(pair)
return result
```

</details>

## 8. fair_sample

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Selama list-mu belum penuh, tambahkan saja. Setelah itu, undi sebuah tempat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
chosen = []
for n, item in enumerate(stream, start=1):
    if len(chosen) < ___:
        chosen.append(item)
    else:
        place = rng.randrange(___)
        if place < ___:
            chosen[place] = ___
return chosen
```

</details>

## 9. dense_groups

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Buat dulu daftar tetangga setiap titik. Untuk setiap titik inti yang belum punya kelompok, mulai kelompok baru dan pergi dari tetangga ke tetangga dengan list yang terus bertambah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
near = []
for point in points:
    near.append([number for number in range(len(points)) if math.dist(point, points[number]) <= ___])
groups = [___] * len(points)
count = 0
for begin in range(len(points)):
    if groups[begin] != -1 or len(near[begin]) < ___:
        continue
    groups[begin] = count
    todo = [begin]
    for number in todo:
        if len(near[number]) < least:
            continue
        for other in near[number]:
            if groups[other] == ___:
                groups[other] = count
                todo.append(___)
    count += ___
return groups
```

</details>

## 10. often_seen

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga kasus, persis seperti di soal. Di kasus ketiga, buat dict baru: jangan menghapus dari dict yang sedang kamu lewati.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counters = {}
for item in stream:
    if item in counters:
        counters[item] += 1
    elif len(counters) < ___:
        counters[item] = ___
    else:
        smaller = {}
        for key, count in counters.items():
            if count > ___:
                smaller[key] = ___
        counters = smaller
return counters
```

</details>
