# Hints: Topic 78 / Petunjuk: Topik 78

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Soal 3, 5, dan 6 dipakai oleh `--world`.

## 1. dice

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Rumusnya memakai x yang lama dan memberi x yang baru. Dadunya dihitung dari x yang baru, tapi x sendiri tidak berubah karena itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x = seed
result = []
for _ in range(count):
    x = (1103515245 * ___ + 12345) % 2147483648
    result.append(x // 65536 % 6 + ___)
return result
```

</details>

## 2. pick

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Tempat di garis adalah `lucky` dikali jumlah semua bobot. Kurangi bobot satu per satu sampai tempatnya ada di dalam sebuah bagian.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
place = lucky * sum(weights.values())
for name, weight in weights.items():
    if place < ___:
        return ___
    place -= ___
```

</details>

## 3. epidemic

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Hitung `new` dan `well` dulu, baru ubah `healthy` dan `sick`. Ingat hari terbaik sampai sekarang, mulai dari hari 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
healthy = people - sick
most = sick
best = 0
for day in range(1, days + 1):
    new = infect * healthy * sick / people
    well = recover * ___
    healthy -= new
    sick = sick + new - ___
    if sick > ___:
        most = sick
        best = ___
return best, round(most), round(healthy)
```

</details>

## 4. life_step

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Setiap sel hidup menambah 1 ke kedelapan tetangganya di sebuah dictionary. Setelah itu lihat setiap tempat di dictionary itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = {}
for row, column in alive:
    for r in (row - 1, row, row + 1):
        for c in (column - 1, column, column + 1):
            if (r, c) != ___:
                count[(r, c)] = count.get((r, c), 0) + 1
new = set()
for cell in count:
    if count[cell] == ___:
        new.add(cell)
    if count[cell] == 2 and cell in ___:
        new.add(cell)
return new
```

</details>

## 5. waiting_times

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Sebuah list berisi, untuk setiap kasir, kapan kasir itu kosong. Pelanggan berikutnya mengambil yang terkecil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free = [0] * desks
result = []
for arrival, minutes in customers:
    first = min(free)
    start = max(arrival, ___)
    result.append(start - ___)
    free[free.index(first)] = start + ___
return result
```

</details>

## 6. traffic_step

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Buat jalan baru yang kosong. Untuk setiap mobil, hitung tempat kosong di depannya dengan `%` supaya melingkar, lalu lakukan ketiga langkahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
size = len(road)
new = [None] * size
for place in range(size):
    if road[place] is None:
        continue
    gap = 0
    while gap < size - 1 and road[(place + gap + 1) % size] is ___:
        gap += 1
    speed = min(road[place] + 1, top, ___)
    if place in slow:
        speed = max(0, speed - ___)
    new[(place + speed) % ___] = speed
return new
```

</details>

## 7. long_run

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Di setiap langkah, buat dictionary baru yang semuanya 0, lalu bagikan bagian setiap keadaan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
share = {}
for state in table:
    share[state] = 1 / len(table)
for _ in range(1000):
    new = {}
    for state in table:
        new[state] = 0
    for state in table:
        for following, chance in table[state].items():
            new[following] += share[___] * ___
    share = ___
return {state: round(share[state], 4) for state in table}
```

</details>

## 8. run_stock

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Dictionary `coming`: hari -> berapa buah yang datang. Ikuti ketiga langkahnya dengan urutan yang tepat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
stock = start
lost = 0
orders = 0
coming = {}
for day in range(len(demand)):
    stock += coming.pop(___, 0)
    sold = min(stock, demand[day])
    lost += demand[day] - ___
    stock -= sold
    if stock + sum(coming.values()) <= ___:
        coming[day + ___] = order_size
        orders += 1
return lost, orders, stock
```

</details>

## 9. find_loop

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Simpan setiap keadaan dengan nomor langkahnya. Begitu sebuah keadaan sudah ada, kamu tahu di mana putarannya mulai.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
seen = {}
state = start
number = 0
while state not in ___:
    seen[state] = number
    state = step(___)
    number += 1
return seen[state], number - ___
```

</details>

## 10. emergency

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7 dan 8. Dua heap: kapan setiap dokter kosong, dan pasien yang menunggu sebagai `(urgency, number)`. Satu jam `time` untuk semuanya, yang tidak pernah mundur. Kalau tidak ada yang menunggu, lompat ke pasien berikutnya yang datang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free = [0] * doctors
waiting = []
result = [0] * len(patients)
coming = 0
time = 0
for _ in patients:
    time = max(time, heapq.heappop(___))
    if not waiting:
        time = max(time, patients[coming][___])
    while coming < len(patients) and patients[coming][0] <= ___:
        heapq.heappush(waiting, (patients[coming][1], coming))
        coming += 1
    urgency, number = heapq.heappop(___)
    result[number] = ___
    heapq.heappush(free, time + patients[number][2])
return result
```

</details>
