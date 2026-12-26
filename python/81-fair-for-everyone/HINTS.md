# Hints: Topic 81 / Petunjuk: Topik 81

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. `--lunch` memakai Soal 1, 2, 4, 5, dan 10.

## 1. most_first_places

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Kumpulkan dulu semua tempat pertama di sebuah list, lalu `min` dengan tuple `(-jumlah, nama)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
first = []
for ballot in ballots:
    first.append(ballot[___])
return min(first, key=lambda option: (-first.count(option), ___))
```

</details>

## 2. points_for_places

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `enumerate(reversed(ballot))` memberi 0 untuk pilihan terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
points = {}
for option in ballots[0]:
    points[option] = 0
for ballot in ballots:
    for value, option in enumerate(___):
        points[option] += ___
order = sorted(points, key=lambda option: (___, option))
return {option: points[option] for option in order}
```

</details>

## 3. nobody_moves

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Untuk setiap kotak: apakah poin orang pertama yang terbesar di kolomnya, dan poin orang kedua yang terbesar di barisnya?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for r in range(len(table)):
    for c in range(len(table[r])):
        first, second = table[r][c]
        best_first = max(row[___][0] for row in table)
        best_second = max(pair[1] for pair in table[___])
        if first == best_first and second == ___:
            result.append((r, c))
return result
```

</details>

## 4. wins_every_duel

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Dua loop: setiap pilihan melawan setiap pilihan lain. Tempat yang lebih kecil lebih baik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for option in ballots[0]:
    wins = 0
    for other in ballots[0]:
        better = 0
        for ballot in ballots:
            if ballot.index(option) < ballot.index(___):
                better += 1
        if 2 * better > ___:
            wins += 1
    if wins == len(ballots[0]) - ___:
        return option
return None
```

</details>

## 5. one_by_one

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Simpan pilihan yang masih ada (`left`) menurut alfabet dan yang sudah dicoret (`out`). Untuk "yang terakhir menurut alfabet", balik list-nya: `min` mengambil yang pertama kalau beberapa sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left = sorted(ballots[0])
out = []
while True:
    first = []
    for ballot in ballots:
        for option in ballot:
            if option in ___:
                first.append(option)
                break
    for option in left:
        if 2 * first.count(option) > ___:
            return out + [option]
    weakest = min(reversed(left), key=___)
    left.remove(weakest)
    out.append(___)
```

</details>

## 6. share_seats

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Satu loop per kursi. `min` dengan tuple yang berisi minus dari nilainya, minus jumlah mahasiswanya, dan namanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for name in members:
    result[name] = 0
for _ in range(___):
    winner = min(members, key=lambda name: (-members[name] / (2 * result[name] + ___), -members[name], name))
    result[winner] += ___
return result
```

</details>

## 7. new_ratings

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Ambil kedua angka lama DULU, baru hitung. `now.get(a, 1500)` untuk pemain baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
now = dict(ratings)
for a, b, result in games:
    one = now.get(a, 1500)
    two = now.get(b, ___)
    expected = 1 / (1 + 10 ** ((two - ___) / 400))
    change = 32 * (result - expected)
    now[a] = one + change
    now[b] = two - ___
rounded = {}
for name in now:
    rounded[name] = round(now[name], 1)
order = sorted(rounded, key=lambda name: (___, name))
return {name: rounded[name] for name in order}
```

</details>

## 8. pair_up

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `waiting` berisi mahasiswa yang masih harus bertanya. `asked` berisi berapa perusahaan yang sudah ditanya setiap mahasiswa. `taken` berisi perusahaan -> mahasiswa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rank = {}
for company in companies:
    rank[company] = {name: place for place, name in enumerate(companies[company])}
result = dict.fromkeys(students)
asked = dict.fromkeys(students, 0)
taken = {}
waiting = list(students)
while waiting:
    name = waiting.pop()
    if asked[name] == len(students[name]):
        continue
    company = students[name][asked[name]]
    asked[name] += ___
    if name not in rank[company]:
        waiting.append(___)
    elif company not in taken:
        taken[company] = name
        result[name] = ___
    else:
        before = taken[company]
        if rank[company][name] < rank[company][___]:
            taken[company] = name
            result[name] = company
            result[before] = ___
            waiting.append(before)
        else:
            waiting.append(name)
return result
```

</details>

## 9. fair_share

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Untuk setiap urutan: mulai dengan kelompok kosong, tambahkan satu teman, dan catat kenaikan harganya. Huruf kelompoknya harus menurut alfabet.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = {}
for name in names:
    total[name] = 0
for order in permutations(names):
    group = ""
    for name in order:
        larger = "".join(sorted(group + ___))
        total[name] += price[larger] - price[___]
        group = ___
result = {}
for name in names:
    result[name] = round(total[name] / math.factorial(___), 2)
return result
```

</details>

## 10. tournament

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Tanya kedua pemain dulu, baru simpan keputusannya. `[:]` membuat salinan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
value = {"CC": 3, "DD": 1, "DC": 5, "CD": 0}
points = dict.fromkeys(players, 0)
for one, two in combinations(players, 2):
    first = []
    second = []
    for _ in range(rounds):
        a = players[one](first[:], second[:])
        b = players[two](___, first[:])
        first.append(a)
        second.append(___)
        points[one] += value[a + b]
        points[two] += value[___]
return sorted(points.items(), key=lambda pair: (-pair[1], ___))
```

</details>
