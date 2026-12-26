# Hints: Topic 90 / Petunjuk: Topik 90

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 8 memakai Soal 7. `--read` memakai Soal 1, 3, 4, 5, 6, 8, dan 10. Kalau bingung melihat tree-nya, cetak dulu: `print(ast.dump(ast.parse(code), indent=2))`.

## 1. count_parts

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `elif` tidak perlu ditangani khusus: di dalam tree ia sudah menjadi `If`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {"functions": 0, "loops": 0, "ifs": 0}
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.FunctionDef):
        counts["functions"] += 1
    elif isinstance(node, (ast.For, ast.___)):
        counts["loops"] += 1
    elif isinstance(node, ast.___):
        counts["ifs"] += 1
return counts
```

</details>

## 2. called

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Lihat `node.func`: apakah ia `Name` atau `Attribute`?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = set()
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name):
            names.add(node.func.___)
        elif isinstance(node.func, ast.Attribute):
            names.add("." + node.func.___)
return sorted(names)
```

</details>

## 3. long_functions

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Simpan juga baris awalnya, supaya kamu bisa mengurutkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = []
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.FunctionDef):
        lines = node.end_lineno - node.lineno + ___
        if lines > limit:
            found.append((node.___, node.name, lines))
result = []
for start, name, lines in ___(found):
    result.append((name, lines))
return result
```

</details>

## 4. unused_imports

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Kumpulkan dua set: yang di-import dan yang dipakai. Lalu kurangkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
imported = set()
used = set()
for node in ast.walk(ast.parse(code)):
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        for alias in node.names:
            if alias.asname:
                imported.add(alias.___)
            else:
                imported.add(alias.name.split(".")[___])
    elif isinstance(node, ast.Name):
        used.add(node.id)
return sorted(imported - ___)
```

</details>

## 5. complexity

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Loop luar hanya melewati `.body`, loop dalam memakai `ast.walk(function)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for function in ast.parse(code).body:
    if isinstance(function, ast.FunctionDef):
        total = 1
        for node in ast.walk(___):
            if isinstance(node, (ast.If, ast.IfExp, ast.For, ast.While, ast.ExceptHandler)):
                total += 1
            elif isinstance(node, ast.comprehension):
                total += 1 + len(node.___)
            elif isinstance(node, ast.BoolOp):
                total += len(node.values) - ___
        result[function.name] = total
return result
```

</details>

## 6. traps

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Untuk perbandingan: tanda ke-i berada di antara `sides[i]` dan `sides[i + 1]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = []
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.arguments):
        for value in node.defaults + node.kw_defaults:
            if isinstance(value, (ast.List, ast.Dict, ast.___)):
                found.append((value.lineno, "default"))
    elif isinstance(node, ast.Compare):
        sides = [node.left] + node.comparators
        for i in range(len(node.ops)):
            if isinstance(node.ops[i], (ast.Eq, ast.NotEq)):
                for side in (sides[i], sides[___]):
                    if isinstance(side, ast.Constant) and side.value is None:
                        found.append((node.lineno, "none"))
    elif isinstance(node, ast.ExceptHandler):
        if node.type is ___:
            found.append((node.lineno, "except"))
return sorted(found)
```

</details>

## 7. uses

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Setiap bagian dari `.body` punya pemilik: nama function-nya, atau `""`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
body = ast.parse(code).body
result = {}
for part in body:
    if isinstance(part, ast.FunctionDef):
        result[part.name] = set()
functions = list(result)
result[""] = set()
for part in body:
    owner = ""
    if isinstance(part, ast.FunctionDef):
        owner = part.___
    for node in ast.walk(part):
        if isinstance(node, ast.Name) and node.id in ___:
            result[owner].add(node.id)
return {name: sorted(found) for name, found in result.items()}
```

</details>

## 8. never_used

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Mulai dari `""` dan ikuti panahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
graph = uses(code)
reached = set()
waiting = [___]
while waiting:
    name = waiting.pop()
    if name not in reached:
        reached.add(name)
        waiting.extend(graph[___])
return [name for name in graph if name not in ___]
```

</details>

## 9. rename

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Kumpulkan dulu semua tempatnya, lalu ganti dari belakang ke depan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lines = code.splitlines(keepends=True)
tokens = list(tokenize.generate_tokens(io.StringIO(code).readline))
places = []
for i in range(len(tokens)):
    if tokens[i].type == tokenize.NAME and tokens[i].string == old:
        after_dot = i > 0 and tokens[i - 1].string == ___
        argument = tokens[i + 1].string == ___
        if not after_dot and not argument:
            places.append(tokens[i].start)
for row, column in ___(places):
    line = lines[row - 1]
    lines[row - 1] = line[:column] + new + line[column + len(___):]
return "".join(lines)
```

</details>

## 10. copies

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Beri setiap nama miliknya sebuah nomor sesuai urutan kemunculannya, lalu bandingkan `ast.dump`-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
groups = {}
for function in ast.parse(code).body:
    if not isinstance(function, ast.FunctionDef):
        continue
    title = function.name
    own = {title}
    for node in ast.walk(function):
        if isinstance(node, ast.arg):
            own.add(node.arg)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.___):
            own.add(node.id)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            own.add(node.name)
    numbers = {}
    for node in ast.walk(function):
        if isinstance(node, ast.keyword):
            continue
        for field in ("name", "arg", "id"):
            name = getattr(node, field, None)
            if name in ___:
                if name not in numbers:
                    numbers[name] = len(numbers)
                setattr(node, field, f"name {numbers[___]}")
    shape = ast.dump(function)
    if shape not in groups:
        groups[shape] = []
    groups[shape].append(title)
return [group for group in groups.values() if len(group) > ___]
```

</details>
