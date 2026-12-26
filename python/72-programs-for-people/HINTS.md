# Hints: Topic 72 / Petunjuk: Topik 72

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Soal 9 paling panjang: kerjakan satu masalah dulu (misalnya "no lang"), jalankan, lalu tambahkan yang berikutnya.

## 1. contrast

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Buat fungsi dalam yang menghitung brightness satu warna, lalu panggil dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def brightness(color):
    parts = []
    for start in (1, 3, ___):
        c = int(color[start:start + 2], ___) / 255
        if c <= 0.04045:
            parts.append(c / 12.92)
        else:
            parts.append(((c + 0.055) / 1.055) ** ___)
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]
a = brightness(one)
b = brightness(two)
return round((max(a, b) + 0.05) / (___ + 0.05), 2)
```

</details>

## 2. usability

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Posisi 0, 2, 4, ... di list adalah pertanyaan positif (1, 3, 5, ...).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for answers in people:
    points = 0
    for i in range(10):
        if i % 2 == 0:
            points += answers[i] - ___
        else:
            points += ___ - answers[i]
    total += points * 2.5
return total / ___
```

</details>

## 3. task_time

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Huruf terakhir adalah langkahnya, semua di depannya adalah jumlahnya. Kalau di depannya kosong, jumlahnya 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for part in steps.split():
    letter = part[___]
    if letter not in SECONDS:
        raise ___(f"unknown step: {part}")
    count = 1
    if len(part) > 1:
        count = ___
    total += count * SECONDS[letter]
return total
```

</details>

## 4. ago

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Mulai dari yang kecil: detik, menit, jam, lalu hari. Tambahkan s hanya kalau angkanya bukan 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if seconds < 60:
    return ___
if seconds < 3600:
    number, word = seconds // 60, "minute"
elif seconds < ___:
    number, word = seconds // 3600, "hour"
else:
    number, word = seconds // 86400, ___
number = int(number)
if number != 1:
    word += ___
return f"{number} {word} ago"
```

</details>

## 5. reading_level

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Tiga hitungan: kata, kalimat, dan kata panjang. Setelah loop, periksa apakah kata terakhir menutup kalimatnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
words = text.split()
if not words:
    return ___
sentences = 0
long_words = 0
for word in words:
    if word[-1] in ___:
        sentences += 1
    if len(word.strip(".,!?:;")) > ___:
        long_words += 1
if words[-1][-1] not in ".!?":
    sentences += ___
return round(len(words) / sentences + 100 * long_words / len(words), 1)
```

</details>

## 6. pointing_law

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Buat dua list, difficulty dan seconds, hitung rata-ratanya, lalu tulis kedua rumus dari soal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x = []
y = []
for distance, width, seconds in trials:
    x.append(math.log2(distance / width + ___))
    y.append(seconds)
mean_x = sum(x) / len(x)
mean_y = sum(y) / len(y)
top = 0
bottom = 0
for i in range(len(x)):
    top += (x[i] - mean_x) * (y[i] - ___)
    bottom += (x[i] - mean_x) ** ___
b = top / bottom
return mean_y - b * ___, b
```

</details>

## 7. tab_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Urutkan semuanya menurut top lalu left. Yang pertama menentukan barisnya; pisahkan sisanya menjadi "baris ini" dan "nanti".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rest = sorted(widgets, key=lambda widget: (widget[2], widget[1]))
result = []
while rest:
    first = rest[0]
    middle = first[2] + first[3] / ___
    row = []
    later = []
    for widget in rest:
        if widget[2] < ___:
            row.append(widget)
        else:
            later.append(widget)
    row.sort(key=lambda widget: ___)
    for widget in row:
        result.append(widget[___])
    rest = ___
return result
```

</details>

## 8. build_menu

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Fungsi dalam menghitung kedekatan dua kelompok. Lalu cari pasangan dengan kedekatan terbesar, gabungkan, dan ulangi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def closeness(one, two):
    together = 0
    for a in one:
        for b in two:
            for sorting in sortings:
                for group in sorting:
                    if a in group and b in group:
                        together += ___
    return together / (len(one) * ___)
groups = []
for group in sortings[0]:
    for card in group:
        groups.append([card])
while len(groups) > ___:
    best = None
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            value = closeness(groups[i], groups[j])
            if best is None or value > ___:
                best = (value, i, j)
    value, i, j = best
    groups[i] = groups[i] + groups[j]
    del groups[___]
return sorted(sorted(group) for group in groups)
```

</details>

## 9. check_page

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Simpan yang perlu diingat di `self`: tingkat heading terakhir, apakah sedang di dalam label, dan tombol yang sedang terbuka. Field tanpa label baru bisa diputuskan di akhir, karena label-nya bisa datang setelahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
problems = []
label_ids = []
fields = []
class Reader(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        line = self.getpos()[0]
        if tag == "html" and not attrs.get("lang"):
            problems.append((line, "no lang"))
        if tag == "img":
            if ___ not in attrs:
                problems.append((line, "no alt"))
            self.handle_data(attrs.get("alt") or "")
        if tag == "label":
            self.in_label = True
            label_ids.append(attrs.get(___))
        if tag in ("input", "select", "textarea"):
            needs = not (tag == "input" and attrs.get("type") in ("hidden", "submit", ___))
            if needs and not self.in_label and not attrs.get("aria-label"):
                fields.append((line, attrs.get("id")))
        if tag in ("a", "button"):
            self.start = line
            self.text = attrs.get("aria-label") or ""
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            if level > self.level + ___:
                problems.append((line, "heading jump"))
            self.level = ___
    def handle_data(self, data):
        self.text += ___
    def handle_endtag(self, tag):
        if tag == "label":
            self.in_label = ___
        if tag in ("a", "button") and self.text.strip() == "":
            problems.append((self.start, ___))
reader = Reader()
reader.level = 0
reader.in_label = False
reader.text = ""
reader.feed(page)
reader.close()
for line, name in fields:
    if name is None or name not in ___:
        problems.append((line, "no label"))
return sorted(problems)
```

</details>

## 10. wrap_lines

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. `best[i]` adalah biaya terkecil untuk menulis kata i sampai akhir, `cut[i]` adalah kata pertama di baris berikutnya. Hitung dari belakang, lalu ikuti `cut` dari depan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
n = len(words)
best = [0] * (n + 1)
cut = [n] * (n + 1)
for i in range(n - 1, -1, ___):
    best[i] = None
    length = -1
    for j in range(i, n):
        length += len(words[j]) + 1
        if length > ___:
            break
        cost = best[___] + (width - length) ** 2
        if j == n - 1:
            cost = ___
        if best[i] is None or cost < best[i]:
            best[i] = cost
            cut[i] = ___
lines = []
i = 0
while i < n:
    lines.append(" ".join(words[i:cut[i]]))
    i = ___
return lines
```

</details>
