# Hints: Topic 68 / Petunjuk: Topik 68

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri, jadi boleh dikerjakan dalam urutan apa pun. Untuk `--search` kamu butuh Soal 1, 6, 9, dan 10.

## 1. build_index

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Dua loop: setiap teks, lalu setiap kata di dalamnya. `setdefault` membuat dict dalam yang kosong kalau katanya baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
index = {}
for name, text in texts.items():
    for word in ___:
        counts = index.setdefault(word, ___)
        counts[name] = counts.get(name, ___) + 1
return index
```

</details>

## 2. find_all

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Mulai dengan teks dari kata pertama, lalu persempit dengan setiap kata berikutnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = set(index.get(must[0], {}))
for word in must[1:]:
    names = names ___ set(index.get(word, {}))
for word in must_not:
    names = names ___ set(index.get(word, ___))
return ___(names)
```

</details>

## 3. quality_at

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Hitung hasil yang bagus di antara k yang pertama. Kedua angka memakai hitungan yang sama, tapi dibagi dengan hal yang berbeda.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
hits = 0
for name in result[:___]:
    if name in ___:
        hits += 1
return hits / ___, hits / ___
```

</details>

## 4. find_phrase

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Untuk setiap posisi kata pertama: apakah kata nomor `step` ada di posisi `start + step`?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = []
for name, starts in places.get(words[0], {}).items():
    for start in starts:
        fits = True
        for step in range(1, len(words)):
            there = places.get(words[step], {}).get(name, ___)
            if ___ not in there:
                fits = ___
        if fits:
            found.append((name, ___))
return sorted(found)
```

</details>

## 5. root_of

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Coba semua gabungan awalan dan akhiran. Periksa dulu apakah keduanya cocok, baru potong. Huruf yang ditelan ditaruh lagi di depan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
possible = []
for beginning, letter in BEGINNINGS:
    for ending in ENDINGS:
        for last in LAST_ENDINGS:
            tail = ending + ___
            if word.startswith(beginning) and word.endswith(tail):
                rest = word.removesuffix(tail).___(beginning)
                if letter + rest in roots:
                    possible.append(___)
if not possible:
    return ___
return min(possible, key=lambda root: (___, root))
```

</details>

## 6. bm25

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Hitung `rare` sekali per kata, lalu tambahkan nilainya ke setiap teks yang mengandung kata itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
average = sum(lengths.values()) / len(lengths)
N = len(lengths)
scores = {}
for word in words:
    counts = index.get(word, {})
    n = ___
    rare = math.log(1 + (N - n + 0.5) / (___))
    for name, f in counts.items():
        length = ___
        value = rare * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * length / ___))
        scores[name] = scores.get(name, 0) + ___
return scores
```

</details>

## 7. pack

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Ingat angka sebelumnya, mulai dari 0. Selama selisihnya 128 atau lebih, tulis satu potongan dengan + 128.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = []
last = 0
for number in numbers:
    gap = number - ___
    last = ___
    while gap >= ___:
        data.append(gap % 128 + 128)
        gap = gap ___ 128
    data.append(___)
return bytes(data)
```

</details>

## 8. ndcg

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Fungsi kecil `value` menghitung nilai sebuah list berisi poin. Panggil dua kali: untuk result dan untuk urutan terbaik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def value(numbers):
    total = 0
    for i in range(min(k, len(numbers))):
        total += numbers[i] / math.log2(i + ___)
    return total
mine = []
for name in result:
    mine.append(points.get(name, ___))
best = value(sorted(points.values(), reverse=___))
if best == 0:
    return 0
return ___ / best
```

</details>

## 9. did_you_mean

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Potong kata di setiap tempat menjadi kiri dan kanan. Huruf yang kelebihan dihapus, huruf yang hilang disisipkan, huruf yang salah diganti, dan dua tetangga ditukar. Lalu simpan hanya yang ada di `counts`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if word in counts:
    return word
possible = set()
for i in range(len(word) + 1):
    left = word[:i]
    right = word[i:]
    possible.add(left + right[___])
    if len(right) >= 2:
        possible.add(left + right[1] + ___ + right[2:])
    for letter in "abcdefghijklmnopqrstuvwxyz":
        possible.add(left + letter + ___)
        possible.add(left + letter + ___)
known = []
for other in possible:
    if other in ___:
        known.append(other)
if not known:
    return word
return min(known, key=lambda other: (___, other))
```

</details>

## 10. best_part

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. `inside` menghitung kata query di dalam jendela. Setiap langkah: satu kata masuk, satu keluar, lalu bandingkan. Hapus key yang jumlahnya 0, supaya `len(inside)` benar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
inside = {}
best = 0
start = 0
for place in range(len(words)):
    new = words[place]
    if new in query:
        inside[new] = inside.get(new, 0) + 1
    if place >= ___:
        old = words[place - size]
        if old in inside:
            inside[old] -= ___
            if inside[old] == 0:
                del ___
    if place >= size - 1 and len(inside) ___ best:
        best = len(inside)
        start = place - size + ___
return start
```

</details>
