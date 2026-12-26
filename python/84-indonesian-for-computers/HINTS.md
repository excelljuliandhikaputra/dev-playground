# Hints: Topic 84 / Petunjuk: Topik 84

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. `--read` memakai hampir semuanya.

## 1. write_out_twos

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Tiga bagian di polanya: minimal tiga huruf, angka 2, dan huruf yang mungkin ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def twice(found):
    word = found[1]
    return word + "-" + word.lower() + found[___]

return re.sub(r"\b([A-Za-z]{3,})2([A-Za-z]*)\b", ___, text)
```

</details>

## 2. split_di

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Fungsinya memeriksa apakah sisa katanya ada di `places`. Kalau tidak, kembalikan `found[0]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def check(found):
    if found[2].lower() in ___:
        return found[1] + " " + found[2]
    return found[___]

return re.sub(r"\b(di|ke)(\w+)", check, text, flags=re.IGNORECASE)
```

</details>

## 3. read_money

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Huruf kecil dulu, lalu `fullmatch`. Buang titik sebelum mengubah koma.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
units = {None: 1, "rb": 1000, "ribu": 1000, "k": 1000, "jt": 1000000, "juta": 1000000, "miliar": ___}
found = re.fullmatch(r"(?:rp\.?)?\s*([\d.]+(?:,\d+)?)\s*(rb|ribu|k|jt|juta|miliar)?", text.lower().strip())
if found is None:
    return ___
number = found[1].replace(".", "").replace(",", ___)
return round(float(number) * units[found[___]])
```

</details>

## 4. sentences

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Kumpulkan kata di `current`. Saat kalimatnya selesai, gabungkan dan mulai lagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
current = []
for word in text.split():
    current.append(word)
    if word[-1] in ".!?" and word not in ___:
        result.append(" ".join(current))
        current = ___
if current:
    result.append(" ".join(___))
return result
```

</details>

## 5. syllables

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Potong menjadi bunyi, cari tempat vokalnya, lalu tentukan di mana memotong di antara dua vokal yang berurutan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
sounds = re.findall(r"ng|ny|sy|kh|\w", word)
vowels = []
for place in range(len(sounds)):
    if sounds[place] in "aeiou":
        vowels.append(place)
result = []
start = 0
for one, two in zip(vowels, vowels[1:]):
    between = two - one - 1
    if between <= 1:
        cut = one + ___
    else:
        cut = one + ___
    result.append("".join(sounds[start:cut]))
    start = ___
result.append("".join(sounds[start:]))
return result
```

</details>

## 6. number_in_words

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Urus angka di bawah 20 dulu. Setelah itu dari satuan terbesar, dan fungsinya memanggil dirinya sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if number < 10:
    return ONES[number]
if number == 10:
    return "sepuluh"
if number == 11:
    return "sebelas"
if number < 20:
    return ONES[number - 10] + ___
units = [(1000000000, "miliar"), (1000000, "juta"), (1000, "ribu"), (100, "ratus"), (10, "puluh")]
for size, name in units:
    if number >= size:
        count, rest = divmod(number, ___)
        if count == 1 and size <= ___:
            result = "se" + name
        else:
            result = number_in_words(count) + " " + name
        if rest > 0:
            result += " " + number_in_words(___)
        return result
```

</details>

## 7. words_to_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Ganti "se-" dulu. Lalu tiga kotak: `digit`, `group`, `total`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for old, new in (("sepuluh", "satu puluh"), ("sebelas", "satu belas"), ("seratus", "satu ratus"), ("seribu", "satu ribu")):
    text = text.replace(old, new)
large = {"ribu": 1000, "juta": 1000000, "miliar": 1000000000}
total = 0
group = 0
digit = 0
for word in text.split():
    if word in ONES:
        digit = ONES.index(word)
    elif word == "belas":
        group += digit + ___
        digit = 0
    elif word == "puluh":
        group += digit * ___
        digit = 0
    elif word == "ratus":
        group += digit * 100
        digit = 0
    else:
        total += (group + ___) * large[word]
        group = ___
        digit = 0
return total + group + digit
```

</details>

## 8. me_form

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Ikuti urutan aturannya, satu `if` per aturan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
vowels = 0
for letter in root:
    if letter in "aeiou":
        vowels += 1
if vowels == 1:
    return "menge" + root
first = root[0]
if first in "ptsk" and root[1] in ___:
    prefix = {"p": "mem", "t": "men", "s": "meny", "k": "meng"}[first]
    return prefix + root[___:]
if first in "bfvp":
    return "mem" + root
if first in "dcjzts":
    return ___ + root
if first in "aeioughk":
    return "meng" + root
return ___ + root
```

</details>

## 9. find_root

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Kumpulkan semua kandidat di sebuah set: tiga langkah akhiran, lalu dua kali awalan. Baru setelah itu cari di `dictionary`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
reached = {word}
for endings in (("lah", "kah", "pun"), ("ku", "mu", "nya"), ("kan", "an", "i")):
    new = set()
    for known in reached:
        for ending in endings:
            if known.endswith(ending):
                new.add(known[:-len(___)])
    reached = reached | new
for _ in range(___):
    new = set()
    for known in reached:
        for prefix in PREFIXES:
            if known.startswith(prefix):
                for begin in PREFIXES[___]:
                    new.add(begin + known[len(prefix):])
    reached = reached | ___
found = sorted(reached & dictionary, key=lambda root: (-len(root), root))
if found:
    return found[___]
return word
```

</details>

## 10. which_language

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Buat fungsi kecil yang menyiapkan teks dan memotongnya. Untuk contoh bahasanya cukup set.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def pieces(value):
    value = " " + re.sub(r"[^a-z]+", " ", value.lower()).strip() + " "
    return [value[place:place + ___] for place in range(len(value) - 2)]

if not re.search(r"[a-z]", text.lower()):
    return (None, 0)
mine = pieces(text)
parts = {}
for language in samples:
    known = set(pieces(samples[language]))
    count = 0
    for piece in mine:
        if piece in ___:
            count += 1
    parts[language] = count / len(___)
best = min(parts, key=lambda language: (-parts[language], ___))
return (best, round(parts[best], 2))
```

</details>
