# Hints: Topic 58 / Petunjuk: Topik 58

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 3 memakai Soal 2, dan Soal 8 memakai Soal 1. Kalau checker berkata "terlalu lama", jawabanmu mungkin sudah benar untuk data kecil. Cari baris yang melihat semua item di setiap putaran.

## 1. study_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Buat dua dict: `waiting` (berapa yang masih ditunggu) dan `opens` (siapa yang menunggu mata kuliah ini). Mata kuliah yang hanya muncul di dalam list juga harus masuk ke `waiting`, dengan nilai 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
waiting = {}
opens = {}
for course, before in needs.items():
    waiting[course] = len(set(before))
    for other in set(before):
        waiting.setdefault(other, ___)
        opens.setdefault(other, []).append(___)
ready = [course for course in waiting if waiting[course] == ___]
heapq.heapify(ready)
order = []
while ready:
    course = heapq.heappop(ready)
    order.append(course)
    for after in opens.get(course, []):
        waiting[after] -= ___
        if waiting[after] == 0:
            heapq.heappush(ready, ___)
if len(order) < ___:
    raise ValueError("there is a circle")
return order
```

</details>

## 2. Teams

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Dict `boss` hanya berisi orang yang punya ketua. Dict `count` menyimpan ukuran tim di ketua teratasnya. Tulis satu method tambahan, `find`, yang mencari ketua teratas dengan `while`. Saat menggabungkan, tim yang lebih kecil mendapat ketua dari tim yang lebih besar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.boss = {}
    self.count = {}

def find(self, person):
    while person in self.boss:
        person = ___
    return person

def join(self, a, b):
    a = self.find(a)
    b = self.find(b)
    if a == b:
        return ___
    if self.size(a) > self.size(b):
        a, b = b, a
    both = self.size(a) + self.size(b)
    self.boss[a] = ___
    self.count[b] = ___
    return True

def same(self, a, b):
    return self.find(a) == ___

def size(self, a):
    return self.count.get(___, 1)
```

</details>

## 3. cheapest_cables

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `sorted(cables)` sudah mengurutkan menurut biaya. `teams.join(a, b)` memberi tahu apakah kabel ini berguna. Di akhir, hitung apakah kabelnya cukup: jumlah gedung dikurangi 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
teams = Teams()
chosen = []
buildings = set()
for cost, a, b in sorted(cables):
    buildings.add(a)
    buildings.add(b)
    if teams.join(___):
        chosen.append(___)
if len(buildings) > 0 and len(chosen) != ___:
    return None
return chosen
```

</details>

## 4. Autocomplete

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Urutkan katanya sekali di `__init__`. Di `suggest`, `bisect_left` menemukan tempat pertama, lalu berjalan ke kanan selama katanya cocok. Baru setelah itu urutkan yang ditemukan menurut jumlahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, words):
    self.words = words
    self.row = ___

def suggest(self, start, count):
    place = bisect.bisect_left(self.row, ___)
    found = []
    while place < len(self.row) and self.row[place].startswith(___):
        found.append(self.row[place])
        place += 1
    found.sort(key=lambda word: (___, word))
    return found[:___]
```

</details>

## 5. find_melody

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Dua loop yang hampir sama. Yang pertama mencari melodi di dalam dirinya sendiri dan mengisi `back`. Yang kedua mencarinya di dalam lagu. `size` selalu berarti: sebanyak ini nada melodi yang sedang cocok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
back = [0]
size = 0
for note in melody[1:]:
    while size > 0 and note != melody[size]:
        size = back[___]
    if note == melody[size]:
        size += 1
    back.append(___)
result = []
size = 0
for place, note in enumerate(notes):
    while size > 0 and note != melody[size]:
        size = ___
    if note == melody[size]:
        size += 1
    if size == len(melody):
        result.append(place - ___ + 1)
        size = back[size - 1]
return result
```

</details>

## 6. Sales

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Kerangka ini memakai cara sederhana: satu jumlah per 300 hari. `total` menghitung jumlah hari 0 sampai sebelum `day` di method tambahan `before`: dulu semua blok yang utuh, lalu sisa harinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, days):
    self.days = [0] * days
    self.blocks = [0] * (days // 300 + 1)

def add(self, day, amount):
    self.days[day] += amount
    self.blocks[___] += amount

def before(self, day):
    full = day // 300
    return sum(self.blocks[:full]) + sum(self.days[full * 300:___])

def total(self, first, last):
    return self.before(___) - self.before(___)
```

</details>

## 7. Memory

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Kalau jawabannya sudah ada, keluarkan dengan `pop` dan masukkan lagi, supaya pindah ke akhir. Kalau penuh, hapus key pertama. Periksa dengan `in`, karena None juga bisa menjadi jawaban.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, size, load):
    self.size = size
    self.load = load
    self.known = {}

def get(self, key):
    if key in self.known:
        answer = self.known.pop(___)
    else:
        answer = ___
        if len(self.known) == ___:
            oldest = next(iter(self.known))
            del self.known[___]
    self.known[key] = answer
    return answer
```

</details>

## 8. critical_path

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Dua loop: maju untuk akhir setiap tugas, mundur untuk akhir paling lambat yang diperbolehkan. `study_order` memberimu urutannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
order = study_order({name: before for name, (days, before) in tasks.items()})
ends = {}
for name in order:
    days, before = tasks[name]
    ends[name] = days + max((ends[other] for other in before), default=___)
total = max(ends.values(), default=0)
latest = {name: ___ for name in tasks}
for name in reversed(order):
    days, before = tasks[name]
    for other in before:
        latest[other] = min(latest[other], ___)
return total, sorted(name for name in tasks if ___)
```

</details>

## 9. assign

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `owner` menyimpan pekerjaan -> orang. Fungsi `place` mencoba setiap pekerjaan: kalau bebas, ambil. Kalau tidak, minta pemiliknya mencari yang lain dengan fungsi yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
owner = {}

def place(person, asked):
    for job in wishes[person]:
        if job in asked:
            continue
        asked.add(___)
        if job not in owner or place(___, asked):
            owner[job] = ___
            return True
    return ___

for person in wishes:
    place(person, set())
return {person: job for job, person in owner.items()}
```

</details>

## 10. biggest_flow

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Setiap putaran: (1) cari jalan terpendek dengan ruang kosong, dan ingat dari mana kamu datang, (2) berjalan mundur dari sink untuk mendapatkan jalannya, (3) kirim sebanyak pipa tersempit, dan tambahkan ruang ke arah sebaliknya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free = {}
for (a, b), liters in pipes.items():
    free[a, b] = free.get((a, b), 0) + liters
    free.setdefault((b, a), ___)
total = 0
while True:
    came = {source: None}
    row = [source]
    for place in row:
        for (a, b), liters in free.items():
            if a == place and b not in came and liters > ___:
                came[b] = ___
                row.append(b)
    if sink not in came:
        return ___
    way = []
    place = sink
    while place != source:
        way.append((came[place], place))
        place = ___
    most = min(free[step] for step in way)
    for a, b in way:
        free[a, b] -= most
        free[b, a] += ___
    total += ___
```

</details>
