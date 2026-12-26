# Hints: Topic 88 / Petunjuk: Topik 88

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 3, 5, dan 6 memakai `history` dari Soal 2. Soal 9 memakai Soal 1. `--look` memakai Soal 1, 2, 3, 5, dan 9.

## 1. blob_id

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Semuanya harus berupa bytes, juga panjangnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
length = str(len(content)).___()
data = b"blob " + length + b"\0" + ___
return hashlib.sha1(data).hexdigest()
```

</details>

## 2. history

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Ikuti parent-nya, ingat yang sudah dilihat, lalu urutkan menurut waktu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
seen = {start}
waiting = [start]
while waiting:
    commit = waiting.pop()
    time, parents = commits[commit]
    for parent in ___:
        if parent not in seen:
            seen.add(parent)
            waiting.append(___)

def when(commit):
    return commits[commit][___]

return sorted(seen, key=when, reverse=___)
```

</details>

## 3. push

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Pakai `history(commits, mine)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if remote == ___:
    return "up to date"
if remote in history(commits, ___):
    return "fast-forward"
return "rejected"
```

</details>

## 4. status

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Dua keputusan terpisah: huruf pertama (head dan index), huruf kedua (index dan disk).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for path in sorted(head.keys() | index.keys()):
    if path not in head:
        first = "A"
    elif path not in index:
        first = "D"
    elif head[path] != index[path]:
        first = ___
    else:
        first = " "
    if path not in index:
        second = ___
    elif path not in disk:
        second = "D"
    elif index[path] != ___:
        second = "M"
    else:
        second = " "
    if first + second != "  ":
        result.append(first + second + " " + path)
for path in sorted(disk.keys() - ___):
    result.append("?? " + path)
return result
```

</details>

## 5. ahead_behind

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Dua set, dua kali minus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left = set(history(commits, mine))
right = set(history(commits, ___))
return (len(left - right), len(___))
```

</details>

## 6. merge_bases

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kumpulkan yang bersama, lalu buang yang ada di riwayat commit bersama lainnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
common = set(history(commits, one)) & set(history(commits, ___))
older = set()
for commit in common:
    for old in history(commits, commit):
        if old != ___:
            older.add(old)
return sorted(common - ___)
```

</details>

## 7. merge_files

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `get` memberi None untuk file yang tidak ada, jadi baru dan terhapus tidak perlu kasus khusus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
conflicts = []
for path in sorted(base.keys() | ours.keys() | theirs.keys()):
    old = base.get(path)
    left = ours.get(path)
    right = theirs.get(path)
    if left == right:
        new = left
    elif left == old:
        new = ___
    elif right == ___:
        new = left
    else:
        conflicts.append(path)
        continue
    if new is not ___:
        result[path] = new
return (result, conflicts)
```

</details>

## 8. is_ignored

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Untuk setiap bagian path dari paling atas: cari aturan terakhir yang cocok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
parts = path.split("/")
for length in range(1, len(parts) + 1):
    now = parts[:length]
    ignored = False
    for rule in rules:
        if rule == "" or rule.startswith("#"):
            continue
        back = rule.startswith("!")
        rule = rule.removeprefix("!")
        if rule.endswith("/"):
            if length == len(parts):
                continue
            rule = rule[:___]
        if "/" in rule:
            wanted = rule.removeprefix("/").split("/")
            fits = len(wanted) == len(now)
            for name, pattern in zip(now, wanted):
                if not fnmatchcase(name, ___):
                    fits = False
        else:
            fits = fnmatchcase(now[___], rule)
        if fits:
            ignored = not ___
    if ignored:
        return True
return False
```

</details>

## 9. tree_id

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Kumpulkan dulu isi setiap folder, lalu panggil `tree_id` untuk folder itu. Simpan tuple (kunci urutan, entri).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
entries = []
folders = {}
for path, content in files.items():
    name, slash, rest = path.partition("/")
    if slash:
        if name not in folders:
            folders[name] = {}
        folders[name][___] = content
    else:
        entry = b"100644 " + name.encode() + b"\0" + bytes.fromhex(blob_id(content))
        entries.append((name.encode(), entry))
for name, inside in folders.items():
    entry = b"40000 " + name.encode() + b"\0" + bytes.fromhex(tree_id(___))
    entries.append((name.encode() + ___, entry))
data = b""
for key, entry in sorted(entries):
    data += ___
return hashlib.sha1(b"tree " + str(len(data)).encode() + b"\0" + data).hexdigest()
```

</details>

## 10. merge_lines

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Cari patoknya, lalu gabungkan potongan di antaranya seperti di Soal 7. Patok terakhir adalah akhir ketiga file.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def places(new):
    found = {}
    for old, place, size in difflib.SequenceMatcher(None, base, new, autojunk=False).get_matching_blocks():
        for step in range(size):
            found[old + step] = place + ___
    return found

left = places(ours)
right = places(theirs)
fixed = []
for line in range(len(base)):
    if line in left and line in right:
        fixed.append((line, left[line], ___))
fixed.append((len(base), len(ours), len(theirs)))
result = []
a = b = c = 0
for line, mine, other in fixed:
    old = base[a:line]
    one = ours[b:mine]
    two = theirs[c:___]
    if one == two or two == old:
        result += one
    elif one == ___:
        result += two
    else:
        result += ["<<<<<<< ours"] + one + ["======="] + ___ + [">>>>>>> theirs"]
    if line < len(base):
        result.append(base[line])
    a = line + 1
    b = mine + 1
    c = other + ___
return result
```

</details>
