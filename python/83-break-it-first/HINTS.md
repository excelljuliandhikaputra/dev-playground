# Hints: Topic 83 / Petunjuk: Topik 83

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 10 memakai Soal 9. Soal lainnya berdiri sendiri. `--hunt` memakai Soal 4, 6, 9, dan 10.

## 1. edges

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Masukkan keenam angka ke sebuah set, lalu `sorted`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
numbers = {low - 1, low, low + 1, high - 1, high, high + ___}
return ___(numbers)
```

</details>

## 2. every_combination

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `product(*options.values())` memberi tuple nilai. `zip` menggabungkannya lagi dengan nama pengaturannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for values in product(*options.values()):
    result.append(dict(zip(options, ___)))
return result
```

</details>

## 3. how_reliable

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Hitung berapa kali tesnya baik. Crash berarti tidak baik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
good = 0
for _ in range(runs):
    try:
        if test():
            good += ___
    except Exception:
        pass
if good == ___:
    return "ok"
if good == 0:
    return ___
return "flaky"
```

</details>

## 4. counterexample

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Jangan mengubah `inputs` menjadi list: ia bisa tidak ada habisnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for value in inputs:
    try:
        result = function(copy.deepcopy(___))
    except Exception:
        return ___
    if not rule(value, ___):
        return value
return None
```

</details>

## 5. differences

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Buat fungsi kecil yang mengembalikan hasilnya atau nama error-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def run(function, value):
    try:
        return function(value)
    except Exception as error:
        return type(error).___

result = []
for value in inputs:
    first = run(old, value)
    second = run(___, value)
    if first != ___:
        result.append((value, first, second))
return result
```

</details>

## 6. shrink

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Kalau list yang lebih pendek masih gagal, pakai itu dan mulai lagi dari tempat 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
small = list(data)
place = 0
while place < len(small):
    shorter = small[:place] + small[place + ___:]
    if fails(___):
        small = shorter
        place = ___
    else:
        place += 1
return small
```

</details>

## 7. tests_first

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Pilih yang membawa baris baru paling banyak, sampai tidak ada yang baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
done = set()
chosen = []
while True:
    best = None
    for name in sorted(covers):
        new = len(covers[name] - ___)
        if new > 0 and (best is None or new > len(covers[best] - done)):
            best = ___
    if best is None:
        return chosen
    chosen.append(best)
    done = done | covers[___]
```

</details>

## 8. way_to_break

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Breadth-first search dengan `deque`. Tombolnya diurutkan menurut alfabet. `before` menyimpan dari mana kamu datang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
before = {start: None}
waiting = deque([start])
while waiting:
    state = waiting.popleft()
    if broken(state):
        way = []
        while before[state] is not None:
            state, name = before[___]
            way.append(name)
        return way[::___]
    for name in sorted(actions):
        following = actions[name](state)
        if following not in ___:
            before[following] = (state, name)
            waiting.append(___)
return None
```

</details>

## 9. mutants

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Pola `[<>=!]=|[<>]` menemukan tanda dua huruf dulu, baru yang satu huruf.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
partner = {"<": "<=", "<=": "<", ">": ">=", ">=": ">", "==": "!=", "!=": ___}
result = []
for found in re.finditer(r"[<>=!]=|[<>]", code):
    sign = found.group()
    result.append(code[:found.start()] + partner[___] + code[found.___():])
return result
```

</details>

## 10. survivors

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Untuk setiap mutant: anggap ia selamat, lalu coba semua tes. Hasil lain atau crash berarti tertangkap.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for mutant in mutants(code):
    alive = True
    try:
        space = {}
        exec(mutant, space)
        for arguments, expected in tests:
            if space[name](*___) != ___:
                alive = ___
    except Exception:
        alive = False
    if alive:
        result.append(___)
return result
```

</details>
