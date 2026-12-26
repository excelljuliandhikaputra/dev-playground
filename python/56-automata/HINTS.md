# Hints: Topic 56 / Petunjuk: Topik 56

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Gambar mesinnya dulu di kertas: lingkaran untuk state, panah untuk langkah. Soal 5 dan 6 memakai Soal 4. Soal 3, 6, dan 9 memakai trik yang sama: loop atas list `states` yang bertambah selama loop.

## 1. accepts

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Simpan state sekarang di satu variabel. Kalau langkahnya tidak ada di dict, langsung tolak. Jawabannya baru diketahui setelah huruf terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
state = machine["start"]
for letter in text:
    if (state, letter) not in machine["moves"]:
        return ___
    state = machine["moves"][___]
return state in machine[___]
```

</details>

## 2. divisible_machine

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Kalau bilangan sejauh ini punya sisa `rest`, bilangan dengan satu digit lagi punya sisa `(2 * rest + digit) % n`. Buat satu langkah untuk setiap sisa dan setiap digit.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
moves = {}
for rest in range(n):
    for digit in "01":
        moves[rest, digit] = (___) % n
return {"start": 0, "accept": ___, "moves": moves}
```

</details>

## 3. combine

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `first["moves"].get((one, letter))` mengembalikan None kalau langkahnya tidak ada. Dari state None juga tidak ada langkah, jadi ia otomatis tetap None.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
start = (first["start"], second["start"])
moves = {}
states = [start]
for one, two in states:
    for letter in letters:
        after = (first["moves"].get((one, letter)), ___)
        moves[(one, two), letter] = ___
        if after not in states:
            states.append(___)
accept = {(one, two) for one, two in states if rule(one in first["accept"], ___)}
return {"start": start, "accept": accept, "moves": moves}
```

</details>

## 4. reachable

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Langkah gratis ada di `machine["moves"]` dengan huruf `""`. Pakai `.get(..., ())`, karena tidak semua state punya langkah gratis.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = list(states)
for state in found:
    for after in machine["moves"].get((state, ___), ()):
        if after not in found:
            found.append(___)
return ___
```

</details>

## 5. accepts_any

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4 dan 5. Mulai dari `reachable` milik state awal. Untuk setiap huruf: kumpulkan semua langkah dari semua state, lalu pakai `reachable` lagi. Di akhir, cukup satu state penerima.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
states = reachable(machine, {machine["start"]})
for letter in text:
    after = set()
    for state in states:
        after = after | set(machine["moves"].get((___), ()))
    states = reachable(machine, ___)
return len(states & machine["accept"]) > ___
```

</details>

## 6. without_choices

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Sama seperti Soal 3, tapi state-nya frozenset. Langkah dari satu kelompok sama seperti satu huruf di Soal 5.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
start = frozenset(reachable(machine, {machine["start"]}))
moves = {}
states = [start]
for group in states:
    for letter in letters:
        after = set()
        for state in group:
            after = after | set(machine["moves"].get((state, letter), ()))
        after = frozenset(___)
        moves[group, letter] = after
        if after not in states:
            states.append(after)
accept = {group for group in states if group & ___}
return {"start": start, "accept": accept, "moves": moves}
```

</details>

## 7. words

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Simpan daftar tunggu yang dimulai dengan "S". Cari simbol pertama di teksnya: kalau tidak ada, katanya sudah jadi. Kalau ada, buat satu teks baru untuk setiap aturan. Set `seen` mencegah teks yang sama diproses dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
waiting = ["S"]
seen = {"S"}
result = []
for text in waiting:
    places = [place for place, letter in enumerate(text) if letter in grammar]
    if not places:
        result.append(___)
        continue
    place = places[0]
    for part in grammar[text[place]]:
        new = text[:place] + ___ + text[place + 1:]
        if len(new) <= ___ and new not in seen:
            seen.add(new)
            waiting.append(___)
return ___
```

</details>

## 8. run_tape

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Simpan pitanya sebagai dict {tempat: huruf}. Periksa dulu apakah mesinnya harus berhenti, baru jalankan satu langkah. Loop-nya berputar `limit + 1` kali, karena setelah langkah terakhir masih perlu satu pemeriksaan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
tape = dict(enumerate(text))
head = 0
state = "start"
for step in range(limit + 1):
    rule = program.get((state, tape.get(head, ___)))
    if state == ___ or rule is None:
        if not tape:
            return state, ""
        letters = [tape.get(place, "_") for place in range(min(tape), max(tape) + 1)]
        return state, "".join(letters).strip(___)
    letter, direction, state = rule
    tape[head] = ___
    if direction == "R":
        head += 1
    elif direction == "L":
        ___
raise TimeoutError("it is still running")
```

</details>

## 9. smallest

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Langkahnya: (1) kumpulkan state yang bisa dicapai, (2) beri setiap state nomor kelompok, (3) hitung perilakunya dan beri nomor baru, sampai jumlah kelompoknya tidak bertambah, (4) buat mesin baru dari nomor-nomor itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
states = [machine["start"]]
for state in states:
    for letter in letters:
        after = machine["moves"][state, letter]
        if after not in states:
            states.append(after)
group = {state: state in machine["accept"] for state in states}
while True:
    behavior = {}
    for state in states:
        behind = [group[machine["moves"][state, letter]] for letter in letters]
        behavior[state] = (___, *behind)
    numbers = {kind: number for number, kind in enumerate(set(behavior.values()))}
    before = len(set(group.values()))
    group = {state: numbers[___] for state in states}
    if len(numbers) == ___:
        break
moves = {}
for state in states:
    for letter in letters:
        moves[group[state], letter] = group[___]
return {"start": group[machine["start"]], "accept": {group[state] for state in states if state in machine["accept"]}, "moves": moves}
```

</details>

## 10. matches

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 12. Dua fungsi: `read` mengubah pola menjadi pohon, dan `ends` menjawab "kalau mulai dari tempat-tempat ini, di mana bagian ini bisa berakhir?". Sebuah huruf memajukan setiap tempat yang cocok. Untuk "row", jalankan bagiannya satu per satu. Untuk "or", gabungkan. Untuk "star", ulangi sampai tidak ada tempat baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def read(place):
    rows = []
    while True:
        row = []
        while place < len(pattern) and pattern[place] not in "|)":
            if pattern[place] == "(":
                part, place = read(___)
            else:
                part = pattern[place]
            place += 1
            if place < len(pattern) and pattern[place] == ___:
                part = ("star", part)
                place += 1
            row.append(part)
        rows.append(("row", row))
        if place == len(pattern) or pattern[place] == ___:
            return ("or", rows), place
        place += 1

def ends(part, spots):
    if isinstance(part, str):
        return {spot + 1 for spot in spots if spot < len(text) and part in (___, text[spot])}
    kind, inside = part
    if kind == "row":
        for one in inside:
            spots = ends(one, ___)
        return spots
    if kind == "or":
        return {spot for row in inside for spot in ends(___)}
    found = spots
    new = spots
    while new:
        new = ends(inside, new) - ___
        found = found | new
    return found

tree, place = read(0)
return ___ in ends(tree, {0})
```

</details>
