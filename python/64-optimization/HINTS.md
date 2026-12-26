# Hints: Topic 64 / Petunjuk: Topik 64

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Setiap soal berdiri sendiri. Soal 4 adalah pemanasan untuk Soal 9.

## 1. average_wait

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Simpan di list kapan setiap loket kosong lagi. Pelanggan mengambil yang paling awal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free_at = [0] * counters
waited = 0
for arrives, minutes in customers:
    place = free_at.index(min(free_at))
    begin = max(arrives, ___)
    waited += begin - ___
    free_at[place] = ___
if not customers:
    return 0
return waited / ___
```

</details>

## 2. how_many_to_bake

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Coba semua jumlah dari 0 sampai permintaan terbesar. Simpan yang terbaik, dan ganti hanya kalau benar-benar lebih tinggi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = 0
highest = 0
for number in range(max(demand) + ___):
    total = 0
    for wanted in demand:
        total += price * min(number, ___) - cost * ___
    if total ___ highest:
        best = number
        highest = total
return best
```

</details>

## 3. pack_boxes

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. `for ... else`: bagian `else` hanya jalan kalau loop-nya selesai tanpa `break`, jadi kalau tidak ada kotak yang muat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
boxes = []
for size in sorted(sizes, reverse=___):
    for box in boxes:
        if sum(box) + size <= ___:
            box.append(size)
            ___
    else:
        boxes.append(___)
return boxes
```

</details>

## 4. best_corner

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Tambahkan x >= 0 dan y >= 0 sebagai batas biasa: -x <= 0 dan -y <= 0. `combinations(lines, 2)` memberi semua pasangan garis.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lines = limits + [(-1, 0, 0), ___]
best = None
highest = None
for first, second in combinations(lines, 2):
    p1, q1, r1 = first
    p2, q2, r2 = second
    d = p1 * q2 - p2 * q1
    if d == 0:
        ___
    x = (r1 * q2 - r2 * q1) / d
    y = (p1 * r2 - p2 * r1) / d
    if all(p * x + q * y <= ___ + 1e-9 for p, q, r in lines):
        profit = goal[0] * x + ___
        if best is None or profit > highest:
            best = (x, y)
            highest = ___
return best
```

</details>

## 5. cheapest_first

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Urutkan semua jalur sebagai tuple (biaya, i, j): urutan tuple persis seperti aturan di soal. Salin supply dan demand dulu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
have = list(supply)
need = list(demand)
ways = []
for i in range(len(have)):
    for j in range(len(need)):
        ways.append((___, i, j))
plan = {}
total = 0
for price, i, j in sorted(ways):
    amount = min(have[i], ___)
    if amount > 0:
        plan[(i, j)] = amount
        have[i] -= amount
        need[j] -= ___
        total += ___
return plan, total
```

</details>

## 6. untangle

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Untuk bagian dari tempat i sampai j, sambungan yang berubah adalah a-b (sebelum i, dan i) dan c-d (j, dan setelah j). Mulai lagi selama ada perbaikan. Lewati kasus di mana seluruh rute (atau semuanya kecuali satu kota) dibalik, karena panjangnya tidak berubah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
order = list(order)
n = len(order)
better = True
while better:
    better = ___
    for i in range(n):
        for j in range(i + 1, n):
            if j - i >= n - 2:
                continue
            a = cities[order[i - 1]]
            b = cities[order[i]]
            c = cities[order[___]]
            d = cities[order[(j + 1) % ___]]
            before = math.dist(a, b) + math.dist(c, d)
            after = math.dist(a, ___) + math.dist(b, ___)
            if after < before - 1e-6:
                order[i:j + 1] = order[i:j + 1][::___]
                better = True
return order
```

</details>

## 7. cool_down

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Dua variabel: `current` (di mana kamu sekarang) dan `best` (yang terbaik yang pernah dilihat).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
current = start
best = start
for step in range(steps):
    new = change(current, rng)
    worse = cost(new) - cost(___)
    if worse <= 0 or rng.random() < math.exp(___ / heat):
        current = ___
    if cost(current) < cost(best):
        best = ___
    heat = heat * ___
return best
```

</details>

## 8. best_team

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `best` adalah dict: set tugas yang sudah diambil (sebagai bilangan bulat) -> (total, list tugas). Untuk setiap orang, buat dict baru dari dict lama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = {0: (0, [])}
for row in hours:
    after = {}
    for taken in best:
        total, tasks = best[taken]
        for task in range(len(row)):
            if taken & 1 << task:
                ___
            both = taken | ___
            new_total = total + ___
            if both not in after or new_total < after[both][0]:
                after[both] = (new_total, tasks + ___)
    best = ___
total, tasks = list(best.values())[0]
return tasks
```

</details>

## 9. simplex

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6: langkah a, b, dan c. Cetak tabelnya setelah setiap langkah dengan contoh dari soal, dan bandingkan dengan output materi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = len(goal)
m = len(limits)
table = []
for i in range(m):
    rests = [0] * m
    rests[i] = ___
    table.append(list(limits[i]) + rests + [___])
table.append([-value for value in ___] + [0] * (m + 1))
base = [n + i for i in range(m)]
while True:
    column = None
    for j in range(n + m):
        if table[-1][j] < -1e-9:
            column = j
            break
    if column is None:
        ___
    ways = []
    for i in range(m):
        if table[i][column] > ___:
            ways.append((table[i][-1] / table[i][column], base[i], i))
    if not ways:
        return ___
    chosen = min(ways)[2]
    base[chosen] = ___
    number = table[chosen][column]
    table[chosen] = [value / number for value in table[chosen]]
    for i in range(m + 1):
        if i != chosen:
            factor = table[i][column]
            table[i] = [a - ___ * b for a, b in zip(table[i], table[chosen])]
amounts = [0] * (n + m)
for i in range(m):
    amounts[base[i]] = ___
return table[-1][-1], amounts[:n]
```

</details>

## 10. best_load

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Urutkan dulu berdasarkan nilai per berat. Kerangka ini memakai list `todo` berisi tuple (nomor barang berikutnya, sisa tempat, nilai sejauh ini).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
things = sorted(things, key=lambda thing: thing[1] / thing[0], reverse=True)
best = 0
todo = [(0, limit, 0)]
while todo:
    number, room, value = todo.pop()
    best = max(best, ___)
    hope = value
    left = room
    for weight, worth in things[number:]:
        part = min(1, ___)
        hope += part * worth
        left -= part * weight
        if part < 1:
            break
    if number == len(things) or hope ___ best:
        continue
    weight, worth = things[number]
    todo.append((number + 1, room, ___))
    if weight <= room:
        todo.append((number + 1, ___, value + worth))
return best
```

</details>
