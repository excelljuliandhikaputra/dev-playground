# Hints: Topic 52 / Petunjuk: Topik 52

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Setiap soal berdiri sendiri, kecuali Soal 5 yang memakai Soal 2. Jadi kalau macet, lompat dulu ke soal lain.

## 1. estimate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Jarak ke satu goal = beda baris + beda kolom, keduanya tanpa tanda minus. Ambil yang terkecil dari semua goal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
distances = []
for row, column in goals:
    distances.append(abs(spot[0] - ___) + ___)
return ___
```

</details>

## 2. degree

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Urutan pemeriksaannya penting: periksa dulu bagian datarnya (b sampai c). Setelah itu kamu tidak akan pernah membagi dengan nol.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
a, b, c, d = shape
if ___:
    return 1
if x <= a or ___:
    return 0
if x < b:
    return (x - a) / ___
return ___ / (d - c)
```

</details>

## 3. conclude

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Pakai penanda `changed`: loop luar terus berjalan selama putaran terakhir menemukan sesuatu yang baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
known = set(facts)
changed = True
while changed:
    changed = ___
    for conditions, conclusion in rules:
        if conclusion in known:
            continue
        if all(condition in ___ for condition in conditions):
            known.___
            changed = ___
return known
```

</details>

## 4. diagnose

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Untuk setiap aturan ada tiga kemungkinan: gejalanya tidak dijawab (lewati), masalahnya belum ada di hasil (simpan buktinya), atau sudah ada (gabungkan dengan salah satu dari tiga rumus).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for symptom, problem, weight in rules:
    if symptom not in answers:
        ___
    new = answers[symptom] * ___
    if problem not in result:
        result[problem] = ___
        continue
    old = result[problem]
    if old >= 0 and new >= 0:
        result[problem] = ___
    elif old < 0 and new < 0:
        result[problem] = ___
    else:
        result[problem] = (old + new) / (1 - min(___))
return dict(sorted(result.items(), key=lambda pair: pair[1], reverse=___))
```

</details>

## 5. fuzzy_decide

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Hitung dulu kebenaran satu aturan, lalu tambahkan ke dua jumlah berjalan: kebenaran * output, dan kebenaran saja.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
weights = 0
for shapes, output in rules:
    degrees = [degree(values[name], ___) for name, shape in shapes.items()]
    truth = ___
    total += ___
    weights += truth
if weights == 0:
    return ___
return ___
```

</details>

## 6. a_star

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Mulai dari Dijkstra-mu di Topik 38. Yang berubah hanya angka pertama di tuple yang masuk ke heap. Simpan juga dari mana kamu datang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
waiting = [(guess(start), 0, start)]
cheapest = {start: 0}
before = {}
done = set()
while waiting:
    _, cost, place = heapq.heappop(waiting)
    if place in done:
        continue
    done.add(place)
    if place == ___:
        path = [goal]
        while path[-1] != start:
            path.append(before[___])
        return cost, path[::-1]
    for neighbor, step in roads(place):
        new = ___
        if neighbor not in cheapest or new < ___:
            cheapest[neighbor] = new
            before[neighbor] = ___
            heapq.heappush(waiting, (___, new, neighbor))
return ___
```

</details>

## 7. best_move

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kasus dasarnya: permainan sudah selesai. Selain itu, coba setiap posisi kosong, buat papan barunya, dan tanyakan nilainya ke `best_move` untuk pemain lain. Hanya nilai `[0]` dari jawabannya yang kamu butuhkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = winner(board)
if result is not None:
    return {"X": 1, "O": -1, "draw": ___}[result], None
other = "O" if player == "X" else "X"
options = []
for position in range(9):
    if board[position] == ___:
        after = board[:position] + player + board[___:]
        value = best_move(after, ___)[0]
        options.append((value, position))
if player == "X":
    return ___
return ___
```

</details>

## 8. alpha_beta

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Tulis dulu minimax biasa untuk tree. Setelah itu tambahkan `low` dan `high`: teruskan keduanya ke bawah, perbarui setelah setiap cabang, dan berhenti kalau bertemu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if isinstance(tree, str):
    return ___
best = float("-inf") if highest else float("inf")
for branch in tree:
    value = alpha_beta(branch, ___, look, low, high)
    if highest:
        best = max(best, value)
        low = max(low, ___)
    else:
        best = ___
        high = ___
    if ___:
        break
return best
```

</details>

## 9. evolve

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Satu ronde: urutkan, ambil dua terbaik, lalu tambahkan anak sampai jumlahnya sama dengan group lama. Baru setelah itu ganti group-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for _ in range(rounds):
    children = sorted(group, key=score, reverse=True)[:___]
    while len(children) < ___:
        parent = max(rng.sample(group, 3), key=score)
        other = ___
        children.append(change(___))
    group = ___
return max(group, key=___)
```

</details>

## 10. learn

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Dua loop: permainan, dan di dalamnya maksimal 100 langkah. `values.get((place, action), 0)` memberi 0 untuk yang belum dikenal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
values = {}
for _ in range(rounds):
    place = ___
    for _ in range(100):
        if rng.random() < ___:
            action = rng.choice(actions)
        else:
            best = max(values.get((place, action), 0) for action in actions)
            action = rng.choice([action for action in actions if values.get((place, action), 0) == ___])
        new, reward, finished = step(place, action)
        target = reward
        if not finished:
            target += 0.9 * max(values.get((___, other), 0) for other in actions)
        old = values.get((place, action), 0)
        values[place, action] = old + 0.5 * ___
        if finished:
            ___
        place = ___
return values
```

</details>
