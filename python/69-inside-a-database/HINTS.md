# Hints: Topic 69 / Petunjuk: Topik 69

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri, jadi boleh dikerjakan dalam urutan apa pun. Soal 9 dan 10 paling sulit: gambar dulu pohon atau kumpulannya di kertas.

## 1. read_row

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Potong 18 byte milik baris itu, lalu potong lagi menjadi 4, 12, dan 2 byte. Potongan di luar halaman kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
row = page[number * 18:(number + 1) * ___]
if len(row) == 0:
    return ___
student = int.from_bytes(row[0:4], "big")
name = row[4:___].rstrip(b"\0").decode("utf-8")
gpa = int.from_bytes(row[16:18], "big") / ___
return student, name, gpa
```

</details>

## 2. pages_to_read

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Dua rentang bersentuhan kalau masing-masing mulai sebelum yang lain berakhir. Lewati halaman kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for number, page in enumerate(ranges):
    if page is None:
        ___
    smallest, largest = page
    if smallest <= ___ and largest >= ___:
        result.append(number)
return result
```

</details>

## 3. join

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Masukkan tabel kanan ke dict berisi list, lalu lewati tabel kiri sekali saja.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = {}
for key, value in right:
    rows.setdefault(key, ___).append(value)
result = []
for key, value in left:
    if key is None:
        continue
    for other in rows.get(key, ___):
        result.append((key, value, ___))
return sorted(result)
```

</details>

## 4. encode_column

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Buat dict dari nama ke nomornya, supaya tidak perlu mencari di list. `groupby` memberi kelompok tetangga yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = sorted(___(values))
numbers = {}
for number, name in enumerate(names):
    numbers[name] = ___
runs = []
for name, group in itertools.___(values):
    runs.append((numbers[name], len(list(___))))
return names, runs
```

</details>

## 5. Bloom

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Simpan tempat yang menyala di sebuah set. `maybe` harus memeriksa semua tempat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, size, count):
    self.size = size
    self.count = count
    self.on = ___

def add(self, text):
    for place in spots(text, self.size, self.count):
        self.on.___(place)

def maybe(self, text):
    for place in spots(text, self.size, self.count):
        if place not in self.on:
            return ___
    return ___
```

</details>

## 6. merge_sorted

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Heap berisi (nilai, nomor bagian). Setelah mengeluarkan yang terkecil, baca nilai berikutnya hanya dari bagian yang sama. `end` adalah tanda buatan sendiri untuk "habis".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
end = object()
readers = [iter(part) for part in parts]
heap = []
for number in range(len(readers)):
    value = next(readers[number], end)
    if value is not end:
        heapq.heappush(heap, (value, ___))
while heap:
    value, number = heapq.___(heap)
    yield ___
    value = next(readers[___], end)
    if value is not end:
        heapq.heappush(heap, (value, number))
```

</details>

## 7. Store

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Memori adalah dict, file adalah list terurut. Di `get`, periksa dengan `in`, karena None berarti sudah dihapus dan pencarian harus berhenti di sana.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, limit):
    self.limit = limit
    self.memory = {}
    self.files = []

def set(self, key, value):
    self.memory[key] = value
    if len(self.memory) == self.limit:
        self.files.append(sorted(self.memory.___))
        self.memory = ___

def delete(self, key):
    self.set(key, ___)

def get(self, key):
    if key in self.memory:
        return self.memory[key]
    for file in ___(self.files):
        rows = dict(file)
        if key in rows:
            return ___
    return None

def compact(self):
    newest = {}
    for file in self.files:
        newest.___(file)
    rows = []
    for key in sorted(newest):
        if newest[key] is not None:
            rows.append((key, newest[key]))
    self.files = []
    if rows:
        self.files.append(___)
```

</details>

## 8. serial_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kumpulkan dulu untuk setiap transaksi siapa yang harus datang sebelumnya. Lalu ambil berulang kali nama pertama yang semua pendahulunya sudah selesai.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
before = {}
for name, kind, item in schedule:
    before[name] = set()
for i in range(len(schedule)):
    for j in range(i + 1, len(schedule)):
        one, first, item = schedule[i]
        two, second, other = schedule[j]
        if one != two and item == ___ and (first == "write" or second == ___):
            before[two].add(___)
order = []
while len(order) < len(before):
    chosen = None
    for name in sorted(before):
        if name not in order and before[name] <= set(___):
            chosen = name
            break
    if chosen is None:
        return ___
    order.append(chosen)
return order
```

</details>

## 9. insert

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Fungsi dalam `put(node)` memasukkan key di bawah node ini. Kalau node-nya harus dipotong, ia mengembalikan (key yang naik, node kanan baru), kalau tidak, None. Parent memasukkan keduanya ke list miliknya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def put(node):
    keys = node["keys"]
    children = node["children"]
    if key in keys:
        return None
    place = 0
    while place < len(keys) and keys[place] < ___:
        place += 1
    if not children:
        keys.insert(place, key)
    else:
        cut = put(children[___])
        if cut is not None:
            keys.insert(place, cut[0])
            children.insert(___, cut[1])
    if len(keys) <= limit:
        return None
    middle = len(keys) // ___
    up = keys[middle]
    right = {"keys": keys[middle + 1:], "children": children[___:]}
    node["keys"] = keys[:middle]
    node["children"] = children[:___]
    return up, right
if root is None:
    return {"keys": [key], "children": []}
cut = put(root)
if cut is None:
    return ___
return {"keys": [cut[0]], "children": [root, ___]}
```

</details>

## 10. cheapest_plan

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Hitung untuk setiap kumpulan (angka dari 1) berapa barisnya, lalu biaya terbaiknya: barisnya sendiri ditambah biaya termurah dari kumpulan yang kurang satu tabel. Kumpulan yang lebih kecil selalu punya angka yang lebih kecil, jadi sudah dihitung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = {}
for tables in range(1, 2 ** len(sizes)):
    inside = [table for table in range(len(sizes)) if tables >> table & 1]
    if len(inside) == 1:
        best[tables] = ___
        continue
    rows = 1
    for i in range(len(inside)):
        rows *= sizes[inside[i]]
        for j in range(i + 1, len(inside)):
            rows *= share.get((inside[i], ___), 1)
    cheapest = None
    for table in inside:
        smaller = best[tables ^ (1 << ___)]
        if cheapest is None or smaller < ___:
            cheapest = smaller
    best[tables] = ___
return best[2 ** len(sizes) - ___]
```

</details>
