# Hints: Topic 75 / Petunjuk: Topik 75

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Soal 9 dipakai oleh `--forecast`.

## 1. estimate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Dua jumlah yang berjalan: waktu, dan kuadrat ketidakpastian. Akarnya baru di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
expected = 0
squares = 0
for best, likely, worst in tasks:
    expected += (best + ___ * likely + worst) / 6
    squares += ((worst - best) / 6) ** ___
return expected, math.sqrt(___)
```

</details>

## 2. sprints_left

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Hitung tiga kecepatan dulu, lalu bagi untuk masing-masing. Hati-hati dengan kecepatan 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
last = finished[___:]
speeds = [max(finished), sum(last) / ___, min(finished)]
result = []
for speed in speeds:
    if speed == 0:
        result.append(___)
    else:
        result.append(math.ceil(___ / speed))
return tuple(result)
```

</details>

## 3. burndown

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Untuk setiap hari, jalan melalui semua kejadian dan pakai hanya yang terjadi di hari itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left = points
result = []
for day in range(1, days + ___):
    for event_day, kind, size in events:
        if event_day != ___:
            continue
        if kind == "done":
            left -= size
        else:
            left ___ size
    result.append(___)
return result
```

</details>

## 4. next_version

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Pola di materi menemukan type, bagian, dan tanda seru. Ingat hanya perubahan yang paling besar: 3, 2, 1, atau 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
biggest = 0
for message in messages:
    found = re.match(r"(\w+)(\([^)]*\))?(!?): ", message)
    if found:
        if found[3] == "!":
            biggest = ___
        elif found[1] == "feat":
            biggest = max(biggest, 2)
        elif found[1] == ___:
            biggest = max(biggest, 1)
    for line in message.split("\n"):
        if line.startswith(___):
            biggest = 3
major, minor, patch = version.split(".")
if biggest == 3:
    return f"{int(major) + 1}.0.0"
if biggest == 2:
    return f"{major}.{int(minor) + ___}.0"
if biggest == 1:
    return f"{major}.{minor}.{int(patch) + 1}"
return ___
```

</details>

## 5. sort_versions

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Tulis fungsi kecil yang mengubah satu versi menjadi tuple, dan berikan ke sorted. Bagian kedua tuple: 0 dengan pre-release, 1 tanpa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def key(version):
    numbers, dash, before = version.partition("-")
    first = [int(part) for part in numbers.split(".")]
    if before == "":
        return first, ___, []
    parts = []
    for part in before.split("."):
        if part.isdigit():
            parts.append((___, int(part)))
        else:
            parts.append((1, ___))
    return first, 0, parts

return sorted(versions, key=___)
```

</details>

## 6. flow

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Tugas yang belum selesai ikut dihitung di "open" sampai hari `days`, tapi tidak di dua angka lainnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
times = []
busy = 0
for start, end in tasks:
    if end is None:
        busy += ___ - start
    else:
        busy += end - start
        times.append(___)
if times:
    lead = sum(times) / len(times)
else:
    lead = ___
return lead, len(times) / ___, busy / days
```

</details>

## 7. bus_factor

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Coba 0 orang, lalu semua kelompok berisi 1 orang, lalu 2, dan seterusnya. Yang pertama berhasil adalah jawabannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
people = set()
for names in knows.values():
    people.update(___)
for size in range(len(people) + 1):
    for away in itertools.combinations(sorted(people), ___):
        lost = 0
        for names in knows.values():
            if set(names) <= set(___):
                lost += 1
        if lost > len(knows) / ___:
            return size
```

</details>

## 8. worth_it

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Hitung penghematan bersih setiap risiko. Supaya tidak ada pembulatan, kalikan semuanya dengan 100: maka persennya hilang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
saved = {}
for name, chance, damage, price, chance_after in risks:
    win = (chance - ___) * damage - price * 100
    if win > ___:
        saved[name] = win
return sorted(saved, key=lambda name: (___, name))
```

</details>

## 9. finish_chance

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Di setiap putaran, simpan waktu selesai setiap tugas di dictionary. Fungsi di dalam fungsi yang memanggil dirinya sendiri mengurus urutannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
good = 0
for number in range(rounds):
    ends = {}

    def end_of(name):
        if name not in ends:
            best, likely, worst, needs = tasks[name]
            start = 0
            for need in needs:
                start = max(start, end_of(___))
            ends[name] = start + random.triangular(best, ___, likely)
        return ends[name]

    last = 0
    for name in tasks:
        last = max(last, ___)
    if last <= ___:
        good += 1
return good / ___
```

</details>

## 10. merge

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Kumpulkan titik tetapnya. Untuk setiap titik tetap, potong ketiga file dari posisi terakhir sampai titik itu, bandingkan, lalu maju. Di akhir masih ada satu potongan lagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def piece(old, first, second):
    if first == old:
        return ___
    if second == old or first == second:
        return ___
    return ["<<<<<<< mine"] + first + ["======="] + second + [___]

result = []
a = b = c = 0
for line in base:
    if line in mine and line in ___:
        i, j, k = base.index(line), mine.index(line), yours.index(line)
        result += piece(base[a:i], mine[b:j], yours[c:k])
        result.append(___)
        a, b, c = i + 1, j + 1, ___
result += piece(base[a:], mine[b:], yours[c:])
return result
```

</details>
