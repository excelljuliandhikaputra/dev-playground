# Hints: Topic 76 / Petunjuk: Topik 76

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Soal 2, 3, dan 5 dipakai oleh `--survey`.

## 1. how_many

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Hitung n0 dulu. Rumus kedua hanya kalau `people` bukan None. `math.ceil` baru di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = 1.96 ** 2 * 0.25 / margin ** ___
if people is not None:
    n = n / (1 + (n - 1) / ___)
return math.ceil(___)
```

</details>

## 2. turn_around

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Buat baris baru, jangan ubah yang lama. Pada skala 1 sampai 5 angka barunya 6 dikurangi yang lama. Bagaimana untuk skala lain?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for row in rows:
    new = []
    for place in range(len(row)):
        answer = row[place]
        if place in negative and answer is not ___:
            answer = highest + ___ - answer
        new.append(___)
    result.append(new)
return result
```

</details>

## 3. usable

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Catat siapa yang sudah pernah kamu lihat, sebelum kamu memeriksa apakah formulirnya bagus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
seen = set()
result = []
for person, seconds, answers in forms:
    if person in seen:
        continue
    seen.add(___)
    if None in answers:
        continue
    if seconds < 2 * ___:
        continue
    if len(set(answers)) == ___:
        continue
    result.append(person)
return result
```

</details>

## 4. share_out

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `//` memberi bagian yang dibulatkan ke bawah, `%` memberi sisanya. Prodi dengan sisa terbesar mendapat tempat yang masih ada. `sorted` menjaga urutan kalau sisanya sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
everybody = sum(groups.values())
result = {}
rest = {}
for name, size in groups.items():
    result[name] = total * size // ___
    rest[name] = total * size % everybody
free = total - sum(___)
order = sorted(rest, key=lambda name: ___)
for name in order[:___]:
    result[name] += 1
return result
```

</details>

## 5. cronbach_alpha

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Kamu butuh jumlah setiap orang (baris) dan varians setiap pertanyaan (kolom).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
k = len(rows[0])
sums = [sum(row) for row in ___]
if statistics.variance(sums) == ___:
    return None
single = 0
for question in zip(*___):
    single += statistics.variance(question)
return k / (k - ___) * (1 - single / statistics.variance(sums))
```

</details>

## 6. kappa

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Hitung `agree` dan `luck` satu per satu, seperti di rumusnya. `list.count` menghitung sebuah label.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = len(first)
same = 0
for a, b in zip(first, second):
    if a == b:
        same += 1
agree = same / ___
luck = 0
for label in set(first):
    luck += (first.count(label) / n) * (second.count(___) / n)
if luck == ___:
    return 1.0
return (agree - luck) / (1 - ___)
```

</details>

## 7. still_true

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Urutkan posisinya, bukan nilainya, supaya kamu tahu di mana True harus ditulis. `left` adalah berapa uji yang belum diperiksa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = [False] * len(chances)
order = sorted(range(len(chances)), key=lambda place: ___)
left = len(chances)
for place in order:
    if chances[place] <= limit / ___:
        result[place] = ___
        left -= 1
    else:
        ___
return result
```

</details>

## 8. reference

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Buat potongan-potongannya satu per satu di variabel sendiri: penulis, judul, issue, doi. Gabungkan di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = []
for author in paper["authors"]:
    words = author.split()
    if len(words) == 1:
        names.append(words[0])
    else:
        letters = [word[0] + "." for word in words[:___]]
        names.append(words[-1] + ", " + " ".join(___))
if len(names) == 1:
    authors = names[0]
else:
    authors = ", ".join(names[:-1]) + ___ + names[-1]
if not authors.endswith("."):
    authors += "."
title = paper["title"]
if title[-1] not in ___:
    title += "."
issue = ""
if paper["issue"] is not None:
    issue = "(" + str(paper["issue"]) + ")"
text = f"{authors} ({paper['year']}). {title} {paper['journal']}, {paper['volume']}{issue}, {paper['pages']}."
if paper["doi"] is not None:
    text += " https://doi.org/" + ___
return text
```

</details>

## 9. fair_orders

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Urutan pertama melompat bolak-balik: 0, 1, n-1, 2, n-2, 3, ... Urutan berikutnya adalah yang sama, dengan 1 ditambahkan ke setiap angka (dan % n). Untuk jumlah ganjil, tambahkan juga semua urutan dari belakang ke depan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = len(things)
first = [0]
low, high = 1, n - 1
while len(first) < n:
    first.append(low)
    low += 1
    if len(first) < ___:
        first.append(___)
        high -= 1
orders = []
for start in range(n):
    orders.append([things[(number + ___) % n] for number in first])
if n % 2 == ___:
    for order in orders[:]:
        orders.append(order[::___])
return orders
```

</details>

## 10. snowball

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Bangun dulu satu dictionary dengan semua tetangga di kedua arah. Lalu putaran demi putaran. Tandai sebuah paper sebagai dilihat sebelum memanggil `fits`, juga kalau ia tidak cocok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
neighbors = {}
for paper, others in cites.items():
    for other in others:
        neighbors.setdefault(paper, []).append(other)
        neighbors.setdefault(other, []).append(___)
seen = set(start)
rounds = [sorted(start)]
while rounds[-1]:
    new = []
    for paper in rounds[___]:
        for other in neighbors.get(paper, []):
            if other not in ___:
                seen.add(other)
                if fits(___):
                    new.append(other)
    rounds.append(sorted(new))
return rounds[:___]
```

</details>
