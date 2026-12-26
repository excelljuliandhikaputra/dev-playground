# Hints: Topic 79 / Petunjuk: Topik 79

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 9 memakai Soal 2. Soal lainnya berdiri sendiri. Soal 1 sampai 6 dan 9 dipakai oleh `--laptop`.

## 1. not_beaten

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Tulis dulu fungsi kecil `beats(x, y)`. Kalau "less" lebih baik, kalikan kedua angkanya dengan -1, maka setelah itu selalu "lebih besar lebih baik".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def beats(x, y):
    really = False
    for a, b, kind in zip(x, y, kinds):
        if kind == "less":
            a, b = -a, -b
        if a < b:
            return ___
        if a > b:
            really = ___
    return ___

result = []
for name in options:
    if not any(beats(options[other], options[name]) for other in options):
        result.append(___)
return sorted(result)
```

</details>

## 2. saw

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3 dan 4. `list(zip(*options.values()))` memberi kolomnya. Untuk urutannya: skor terbesar dulu, lalu nama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
columns = list(zip(*options.values()))
scores = {}
for name in options:
    score = 0
    for value, column, weight, kind in zip(options[name], columns, weights, kinds):
        if kind == "more":
            part = value / ___
        else:
            part = ___ / value
        score += part * weight / sum(___)
    scores[name] = score
order = sorted(scores, key=lambda name: (-scores[name], name))
return {name: round(scores[name], 4) for name in order}
```

</details>

## 3. wp

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Mulai kekuatan setiap pilihan dari 1, lalu kalikan. Skornya baru bisa dihitung kalau semua kekuatan sudah ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
strength = {}
for name in options:
    product = 1
    for value, weight, kind in zip(options[name], weights, kinds):
        power = weight / sum(weights)
        if kind == "less":
            power = -___
        product *= value ** ___
    strength[name] = product
total = sum(strength.values())
order = sorted(strength, key=lambda name: (-strength[name], name))
return {name: round(strength[name] / ___, 4) for name in order}
```

</details>

## 4. topsis

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Kerjakan kolom demi kolom: hitung angka barunya, lalu simpan yang terbaik dan yang terburuk. Jaraknya bisa dihitung dengan `math.dist`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = {name: [] for name in options}
dream = []
nightmare = []
for place in range(len(kinds)):
    column = [options[name][place] for name in options]
    root = math.sqrt(sum(value ** 2 for value in column))
    new = [value / root * weights[place] / sum(weights) for value in column]
    for name, value in zip(options, new):
        rows[name].append(value)
    if kinds[place] == "more":
        dream.append(max(new))
        nightmare.append(___)
    else:
        dream.append(___)
        nightmare.append(max(new))
scores = {}
for name in options:
    good = math.dist(rows[name], ___)
    bad = math.dist(rows[name], dream)
    scores[name] = good / (good + ___)
order = sorted(scores, key=lambda name: (-scores[name], name))
return {name: round(scores[name], 4) for name in order}
```

</details>

## 5. ahp_weights

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Pertama jumlah setiap kolom. Lalu untuk setiap baris: rata-rata dari angka dibagi jumlah kolomnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
size = len(matrix)
sums = []
for place in range(size):
    sums.append(sum(row[place] for row in matrix))
weights = []
for row in matrix:
    total = 0
    for place in range(size):
        total += row[place] / sums[___]
    weights.append(round(total / ___, 4))
return weights
```

</details>

## 6. consistency

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Hitung bobotnya sekali lagi tanpa pembulatan. Lalu ikuti langkah 2 dan 3 di soalnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
size = len(matrix)
if size <= ___:
    return 0
sums = [sum(column) for column in zip(*matrix)]
weights = []
for row in matrix:
    weights.append(sum(value / total for value, total in zip(row, sums)) / size)
results = []
for row, mine in zip(matrix, weights):
    together = sum(value * weight for value, weight in zip(row, weights))
    results.append(together / ___)
largest = sum(results) / ___
return round((largest - size) / (size - 1) / RANDOM_INDEX[___], 4)
```

</details>

## 7. least_regret

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Pertama yang terbaik di setiap kolom. Jalan melalui nama yang sudah diurutkan, dan ganti pemenangnya hanya kalau penyesalannya benar-benar lebih kecil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = [max(column) for column in zip(*profit.values())]
winner = None
smallest = None
for name in sorted(profit):
    regret = max(top - value for top, value in zip(best, ___))
    if winner is None or regret < ___:
        winner = name
        smallest = ___
return winner
```

</details>

## 8. tree_value

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Tiga kasus. Di dua kasus yang terakhir, fungsinya memanggil dirinya sendiri untuk setiap bagian.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if not isinstance(tree, tuple):
    return ___
kind, parts = tree
if kind == "choose":
    return max(tree_value(part) for part in parts.___)
total = 0
for chance, part in parts:
    total += ___ * tree_value(part)
return total
```

</details>

## 9. tipping_point

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Pemenang adalah key pertama dari hasil `saw`: `list(saw(...))[0]`. Untuk setiap persentase baru, hitung bobot lainnya dan tanya `saw` lagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
winner = list(saw(options, weights, kinds))[0]
old = weights[which]
for percent in range(old + 1, ___):
    new = []
    for place, weight in enumerate(weights):
        if place == which:
            new.append(___)
        else:
            new.append(weight * (100 - percent) / (100 - ___))
    if list(saw(options, new, kinds))[0] != ___:
        return percent
return None
```

</details>

## 10. best_package

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Simpan untuk setiap jumlah uang yang dihabiskan: nilai terbaik dan nama-namanya. Jalan melalui salinan, supaya proyek yang sama tidak dipakai dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = {0: (0, [])}
for name in projects:
    cost, value = projects[name]
    for spent, (total, names) in list(best.items()):
        more = spent + ___
        if more > budget:
            continue
        if more not in best or total + value > best[___][0]:
            best[more] = (total + value, names + [___])
winner = (0, [])
for pair in best.values():
    if pair[0] > winner[0]:
        winner = ___
return winner[0], sorted(winner[1])
```

</details>
