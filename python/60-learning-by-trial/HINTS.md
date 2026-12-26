# Hints: Topic 60 / Petunjuk: Topik 60

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 5 dan 6 memakai Soal 1 dan 3, Soal 5 juga memakai Soal 4. Soal 7 dan 8 hanya butuh Soal 1. Soal 9 dan 10 berdiri sendiri.

## 1. step

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Hitung tempat barunya, lalu periksa dulu apakah masih di dalam dunia, baru lihat hurufnya. Kalau tidak boleh, kembali ke tempat lama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
down, right = MOVES[action]
row = place[0] + ___
column = place[1] + ___
inside = 0 <= row < len(world) and 0 <= column < ___
if not inside or world[row][column] == ___:
    row, column = ___
sign = world[row][column]
if sign == "G":
    return (row, column), 10, True
if sign == "X":
    return (row, column), ___
return (row, column), ___
```

</details>

## 2. total_reward

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `enumerate` memberimu nomor langkahnya. Langkah pertama bernomor 0, dan apa pun pangkat 0 adalah 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for number, reward in enumerate(rewards):
    total += reward * ___
return total
```

</details>

## 3. choose

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Ambil satu angka acak dengan `rng.random()`. Kalau lebih kecil dari `chance`, pilih acak. Kalau tidak, cari yang terbaik dengan `q.get(..., 0)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if rng.random() < ___:
    return rng.choice(___)
best = ACTIONS[0]
for action in ACTIONS:
    if q.get((place, action), 0) > q.get((place, ___), 0):
        best = action
return best
```

</details>

## 4. new_value

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Hitung dulu nilai terbaik di tempat baru, tapi 0 kalau `done`. Lalu masukkan ke rumusnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
old = q.get((place, action), 0)
if done:
    later = ___
else:
    later = max(q.get((___, other), 0) for other in ACTIONS)
goal = reward + ___
return old + rate * (___)
```

</details>

## 5. train

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Dua loop: permainan, dan langkah di dalamnya. Cari dulu tempat S. Jangan lupa memindahkan robotnya di akhir setiap langkah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for row in range(len(world)):
    if "S" in world[row]:
        start = (row, world[row].index("S"))
q = {}
for game in range(games):
    place = ___
    for number in range(200):
        action = choose(q, place, chance, rng)
        new_place, reward, done = step(world, place, ___)
        q[(place, action)] = new_value(q, place, action, reward, new_place, done, rate, discount)
        place = ___
        if ___:
            break
return q
```

</details>

## 6. best_way

<details><summary>Petunjuk 1: cara berpikir</summary>

Seperti satu permainan di Soal 5, tapi dengan chance 0 dan tanpa belajar. `choose` tetap butuh sebuah rng, misalnya `random.Random(0)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for row in range(len(world)):
    if "S" in world[row]:
        place = (row, world[row].index("S"))
way = [place]
while True:
    action = choose(q, place, ___, random.Random(0))
    place, reward, done = step(world, place, action)
    if place in ___:
        return None
    way.append(place)
    if done:
        return way if reward > ___ else None
```

</details>

## 7. plan

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Simpan perubahan terbesar di setiap putaran. Boleh langsung menulis nilai barunya ke dict yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
values = {}
for row in range(len(world)):
    for column in range(len(world[0])):
        if world[row][column] in "S.":
            values[(row, column)] = 0
while True:
    change = 0
    for place in values:
        options = []
        for action in ACTIONS:
            new_place, reward, done = step(world, place, action)
            if done:
                options.append(___)
            else:
                options.append(reward + discount * ___)
        best = ___
        change = max(change, abs(best - values[place]))
        values[place] = best
    if change <= 1e-9:
        return values
```

</details>

## 8. plan_on_ice

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Tulis fungsi kecil `worth(place, action)` untuk nilai satu hasil. Nilai sebuah aksi lalu: (1 - slip) kali hasil yang diinginkan, ditambah slip / 2 kali setiap sisi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def worth(place, action):
    new_place, reward, done = step(world, place, action)
    if done:
        return reward
    return reward + discount * ___

values = {}
for row in range(len(world)):
    for column in range(len(world[0])):
        if world[row][column] in "S.":
            values[(row, column)] = 0
while True:
    change = 0
    for place in values:
        options = []
        for action in ACTIONS:
            sides = "LR" if action in ___ else "UD"
            average = (1 - slip) * worth(place, action)
            for side in sides:
                average += ___ * worth(place, side)
            options.append(average)
        change = max(change, abs(max(options) - values[place]))
        values[place] = max(options)
    if change <= 1e-9:
        return values
```

</details>

## 9. learn_nim

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kerangkanya mirip Soal 5, tapi `goal` memakai minus. Fungsi `best` mencari langkah terbaik yang diketahui untuk sebuah tumpukan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
q = {}

def best(pile):
    allowed = [take for take in takes if take <= pile]
    return max(allowed, key=lambda take: q.get((pile, take), 0))

for game in range(games):
    pile = rng.randint(1, stones)
    while pile > 0:
        take = rng.choice([take for take in takes if ___])
        left = pile - take
        if left == 0:
            goal = ___
        else:
            goal = ___
        old = q.get((pile, take), 0)
        q[(pile, take)] = old + 0.5 * (goal - old)
        pile = ___
return {pile: best(pile) for pile in range(1, stones + 1)}
```

</details>

## 10. try_moves

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Setelah langkahmu, variabel `mine` menyimpan siapa yang terakhir mengambil: awalnya kamu. Setiap langkah berikutnya membaliknya. Kalau tumpukannya kosong, yang terakhir mengambil menang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for first in takes:
    if first <= pile:
        wins = 0
        for game in range(games):
            left = pile - ___
            mine = True
            while left > 0:
                left -= rng.choice([take for take in takes if ___])
                mine = ___
            if mine:
                wins += 1
        result[first] = ___
return result
```

</details>
