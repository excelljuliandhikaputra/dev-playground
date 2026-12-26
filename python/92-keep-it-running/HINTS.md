# Hints: Topic 92 / Petunjuk: Topik 92

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

`--watch` memakai Soal 2, 3, 4, 6, dan 8.

## 1. downtime

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Hitung dulu berapa menit dalam days hari.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
minutes = days * 24 * ___
return minutes * (100 - ___) / 100
```

</details>

## 2. read_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Bangun polanya bagian demi bagian, dan coba setiap kali dengan satu baris contoh.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pattern = r'\S+ \S+ \S+ \[[^:\]]+:(\d\d:\d\d:\d\d) [^\]]+\] "([A-Z]+) ([^ "]+) [^ "]+" (\d{3}) (?:\d+|-) (\d+\.?\d*)'
found = re.fullmatch(pattern, line)
if found is None:
    return ___
time, method, path, status, seconds = found.groups()
return {"time": time, "method": method, "path": path.split(___)[0], "status": ___(status), "seconds": float(seconds)}
```

</details>

## 3. percentile

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Hitung tempatnya (dibulatkan ke atas), dan ingat bahwa list mulai dari 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
place = -(-percent * len(values) // ___)
return ___(values)[place - 1]
```

</details>

## 4. per_minute

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Pakai satu angka untuk setiap menit, lalu lewati semuanya dengan `range`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for time in times:
    minute = int(time[:2]) * 60 + int(time[3:___])
    counts[minute] = counts.get(minute, 0) + 1
if not counts:
    return ___
result = []
for minute in range(min(counts), max(counts) + ___):
    result.append((f"{minute // 60:02}:{minute % 60:02}", counts.get(minute, ___)))
return result
```

</details>

## 5. same_problem

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Dua kali `re.sub`, lalu hitung, lalu urutkan dengan dua kunci.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for message in messages:
    pattern = re.sub(r'"[^"]*"', ___, message)
    pattern = re.sub(r"\w*\d\w*", ___, pattern)
    counts[pattern] = counts.get(pattern, 0) + 1
return sorted(counts.items(), key=lambda pair: (-pair[1], pair[___]))
```

</details>

## 6. alerts

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Ingat dua hal: apakah alarmnya sedang menyala, dan sudah berapa menit berturut-turut keadaannya berlawanan dengan itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = []
ringing = False
in_a_row = 0
for place in range(len(values)):
    bad = values[place] > limit
    if bad != ringing:
        in_a_row += 1
    else:
        in_a_row = ___
    if in_a_row == ___:
        in_a_row = 0
        if ringing:
            found[-1] = (found[-1][0], ___)
            ringing = False
        else:
            found.append((place, None))
            ringing = ___
return found
```

</details>

## 7. chance_up

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Untuk setiap bagian: peluang bahwa SEMUA salinannya rusak.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
chance = 1
for part in parts:
    if not isinstance(part, list):
        part = [part]
    broken = 1
    for copy in part:
        broken = broken * (1 - ___)
    chance = chance * (___ - broken)
return chance
```

</details>

## 8. suspect

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Tiga langkah: setiap key, setiap nilainya, lalu bagi permintaannya menjadi dua kelompok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def failed(group):
    count = 0
    for request in group:
        if not request["ok"]:
            count += 1
    return count / len(___)

if len(requests) == 0:
    return None
best = None
best_difference = -2
for key in requests[0]:
    if key == ___:
        continue
    for value in {request[key] for request in requests}:
        inside = [request for request in requests if request[key] == value]
        outside = [request for request in requests if request[key] != value]
        if len(inside) < ___ or len(outside) == 0:
            continue
        difference = failed(inside) - failed(___)
        if difference > best_difference:
            best_difference = difference
            best = (key, ___)
return best
```

</details>

## 9. own_time

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `reached` adalah titik sampai mana kamu sudah menghitung. Mulainya di awal span itu sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for name, parent, start, end in spans:
    children = []
    for span in spans:
        if span[1] == ___:
            children.append((span[2], span[3]))
    covered = 0
    reached = start
    for child_start, child_end in ___(children):
        child_start = max(child_start, ___)
        child_end = min(child_end, ___)
        if child_end > child_start:
            covered += child_end - child_start
            reached = child_end
    result[name] = end - start - ___
return result
```

</details>

## 10. breaker

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. `opened` adalah waktu breaker terbuka, atau `None` kalau semuanya normal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
failures = 0
opened = None
for time, answers in requests:
    if opened is not None and time < opened + ___:
        result.append("blocked")
    elif answers:
        result.append("ok")
        failures = ___
        opened = ___
    else:
        result.append("failed")
        failures += 1
        if opened is not None or failures == ___:
            opened = ___
return result
```

</details>
