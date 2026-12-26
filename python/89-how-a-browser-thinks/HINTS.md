# Hints: Topic 89 / Petunjuk: Topik 89

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 7 memakai Soal 1. `--open` memakai Soal 2, 4, dan 5.

## 1. specificity

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Tiga kali `re.findall`, lalu hitung. Nama tag ada di awal, atau setelah spasi atau `>`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ids = re.findall(r"#[\w-]+", selector)
classes = re.findall(r"[.:][\w-]+", ___)
tags = re.findall(r"(?:^|[\s>])([a-zA-Z]\w*)", selector)
return (len(ids), len(classes), len(___))
```

</details>

## 2. break_lines

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Simpan berapa piksel yang sudah terpakai di baris ini.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lines = []
used = 0
for word in words:
    if len(lines) > 0 and used + space + ___ <= width:
        lines[-1].append(word)
        used += space + word
    else:
        lines.append([___])
        used = ___
return lines
```

</details>

## 3. stack_blocks

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Di atas blok pertama, margin sebelumnya adalah 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
places = []
bottom = 0
last = 0
for height, above, below in blocks:
    gap = max(0, last, above) + min(0, last, ___)
    top = bottom + ___
    places.append(top)
    bottom = top + ___
    last = below
return (places, bottom + ___)
```

</details>

## 4. follow_link

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Kerjakan kasus yang mudah dulu. Untuk dua kasus terakhir: buat list bagian path, lalu telusuri dengan list `done`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
scheme, rest = page.split("://")
if "://" in link:
    return link
if link.startswith("//"):
    return scheme + ":" + link
if link.startswith("#"):
    return page.split("#")[___] + link
clean = re.split(r"[?#]", rest)[0]
if link.startswith("?"):
    return scheme + "://" + clean + ___
server, slash, path = clean.partition("/")
path = "/" + path
wanted = re.match(r"[^?#]*", link)[0]
end = link[len(wanted):]
if not wanted.startswith("/"):
    wanted = path[:path.rfind("/") + ___] + wanted
parts = wanted.split("/")[1:]
done = []
for part in parts:
    if part == "..":
        if done:
            done.___()
    elif part != ".":
        done.append(part)
if parts[-1] in (".", ".."):
    done.append("")
return scheme + "://" + server + "/" + "/".join(done) + ___
```

</details>

## 5. read_tags

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Satu pola dengan tiga kemungkinan: komentar, tag, teks.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pattern = r'(<!--.*?-->|<![^>]*>)|<(/?)([a-zA-Z][a-zA-Z0-9]*)((?:"[^"]*"|[^">])*)>|([^<]+)'
found = []
for comment, slash, name, inside, text in re.findall(pattern, html, re.DOTALL):
    if name and slash:
        found.append(("close", name.lower()))
    elif name:
        attributes = dict(re.findall(r'([a-z0-9-]+)(?:="([^"]*)")?', ___))
        found.append(("open", name.___(), attributes))
    elif text.strip():
        found.append(("text", " ".join(text.___())))
return found
```

</details>

## 6. build_tree

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. `path` berisi elemen yang sedang terbuka. Yang terakhir mendapat isi baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
page = ("page", [])
path = [page]
for tag in tags:
    if tag[0] == "text":
        path[-1][1].append(tag[1])
    elif tag[0] == "open":
        element = (tag[1], [])
        path[-1][1].append(___)
        if tag[1] not in ALONE:
            path.append(___)
    else:
        names = [name for name, content in path[1:]]
        if tag[1] in names:
            while path[-1][0] != tag[1]:
                path.pop()
            path.___()
return page
```

</details>

## 7. cascade

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kekuatan sebuah nilai: tuple dari important, specificity, dan nomor aturan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = {}
number = 0
for selector, declarations in rules:
    number += 1
    for name, value in declarations.items():
        strength = (value.endswith(" !important"), specificity(___), number)
        if name not in best or strength > best[name][___]:
            best[name] = (strength, value.removesuffix(" !important"))
result = {}
for name in sorted(best):
    result[name] = best[name][___]
return result
```

</details>

## 8. place_box

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Pertama lebar seluruhnya, lalu sisa tempat, lalu margin "auto".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
width = style.get("width", "auto")
left = style.get("margin-left", 0)
right = style.get("margin-right", 0)
extra = 2 * (style.get("padding", 0) + style.get("border", 0))
known = 0
for margin in (left, right):
    if margin != "auto":
        known += ___
if width == "auto":
    whole = max(extra, parent - ___)
    if left == "auto":
        left = 0
    return (left, whole)
if isinstance(width, str):
    width = parent * float(width.removesuffix("%")) / 100
if style.get("box-sizing") != "border-box":
    width += ___
whole = max(extra, width)
free = max(0, parent - known - ___)
if left == "auto":
    if right == "auto":
        left = free / 2
    else:
        left = ___
return (left, whole)
```

</details>

## 9. flex_widths

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Setiap kotak punya bobot: grow kalau ada sisa, shrink * basis kalau kurang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free = total - gap * (len(items) - 1)
for basis, grow, shrink in items:
    free -= ___
weights = []
for basis, grow, shrink in items:
    if free > 0:
        weights.append(grow)
    else:
        weights.append(shrink * ___)
whole = sum(weights)
if free > 0 and whole < 1:
    whole = ___
if whole == 0:
    return [basis for basis, grow, shrink in items]
result = []
for item, weight in zip(items, weights):
    result.append(item[0] + free * weight / ___)
return result
```

</details>

## 10. fits

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. `one` memeriksa satu bagian dengan satu elemen. `rest` memanggil dirinya sendiri dengan bagian yang tersisa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def one(part, element):
    tag, name, classes = element
    for word in re.findall(r"[.#]?[\w-]+|\*", part):
        if word[0] == ".":
            if word[1:] not in ___:
                return False
        elif word[0] == "#":
            if word[1:] != ___:
                return False
        elif word != "*" and word != tag:
            return False
    return True

def rest(parts, place):
    if not one(parts[-1], path[place]):
        return False
    if len(parts) == 1:
        return True
    if parts[-2] == ">":
        return place > 0 and rest(parts[:-2], place - ___)
    for above in range(place):
        if rest(parts[:___], above):
            return True
    return False

return rest(selector.split(), len(path) - 1)
```

</details>
