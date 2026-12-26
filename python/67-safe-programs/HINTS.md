# Hints: Topic 67 / Petunjuk: Topik 67

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri, jadi boleh dikerjakan dalam urutan apa pun. Polanya selalu sama: mulai dari "tidak boleh", lalu izinkan hanya yang disebut di soal.

## 1. good_username

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Satu pola: satu huruf, lalu 2 sampai 19 tanda yang diizinkan. Pakai `re.fullmatch`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = re.___(r"[a-z][a-z0-9_]{2,___}", text)
return found is not ___
```

</details>

## 2. hide_secrets

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Pola untuk key-nya: tanda key (boleh nol), salah satu dari tiga kata, tanda key lagi, lalu `=`. Taruh semuanya di dalam kurung, supaya `\1` mengembalikannya. Pola untuk nilainya sama dengan di materi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
key = r"([\w-]*(?:password|token|___)[\w-]*=)"
value = r"[^\s&]*"
return re.sub(key + value, r"___***", line, flags=re.___)
```

</details>

## 3. allowed

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Mulai dengan set kosong, lalu tambahkan aksi untuk setiap aturan yang cocok. Beberapa aturan bisa cocok sekaligus, jadi pakai `if`, bukan `elif`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
may = set()
if note["public"]:
    may |= {"read"}
if user is not ___:
    if user["name"] == note["owner"]:
        may |= {"read", "edit", ___}
    if user["name"] in note["shared"]:
        may |= {"read", ___}
    if user["role"] == ___:
        may |= {"read", "delete"}
return action ___ may
```

</details>

## 4. search_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. `instr` mencari teks tanpa arti khusus untuk % dan _. `lower` di kedua sisi membuat huruf besar tidak berpengaruh. Kolomnya boleh masuk ke f-string hanya setelah dicek.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if sort not in ("name", "city", ___):
    raise ___("unknown column")
command = f"""
    SELECT name, city, gpa FROM students
    WHERE instr(lower(name), lower(___)) > 0
    ORDER BY {sort}, name
"""
return conn.execute(command, (___,)).fetchall()
```

</details>

## 5. safe_path

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Resolve foldernya dulu, lalu path lengkapnya. Folder itu sendiri juga ditolak.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
base = Path(folder).resolve()
path = (base / name).___
if path == ___:
    raise ValueError("this is the folder itself")
if not path.___(base):
    raise ValueError("outside of the folder")
return path
```

</details>

## 6. comment_html

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Periksa link yang asli (huruf kecil semua) sebelum dipakai, dan escape semuanya saat menulis HTML.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
safe_name = html.escape(name)
safe_text = html.escape(___)
if link.lower().startswith(("http://", ___)):
    safe_link = html.escape(___)
    return f'<p><a href="{safe_link}">{safe_name}</a>: {safe_text}</p>'
return f"<p>{___}: {safe_text}</p>"
```

</details>

## 7. upload_problems

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. `Path(name).suffix` memberi hanya akhiran terakhir. "content" hanya diperiksa kalau akhirannya dikenal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
problems = []
if len(data) == 0 or len(data) > ___:
    problems.append("size")
ending = Path(name).suffix.___
if ending not in SIGNS:
    problems.append(___)
elif not data.startswith(___):
    problems.append("content")
return problems
```

</details>

## 8. read_profile

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Periksa satu per satu, dalam urutan di soal. `json.loads` sudah me-raise ValueError sendiri kalau JSON-nya rusak.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(text) > ___:
    raise ValueError("too long")
data = json.loads(text)
if not isinstance(data, ___):
    raise ValueError("not an object")
if "name" not in data or "age" not in data:
    raise ValueError("something is missing")
for key in data:
    if key not in ("name", "age", ___):
        raise ValueError("unknown key")
name = data["name"]
if not isinstance(name, str) or not 1 <= len(___) <= 50:
    raise ValueError("wrong name")
age = data["age"]
if type(age) is not ___ or not 1 <= age <= 120:
    raise ValueError("wrong age")
tags = data.get("tags", ___)
if not isinstance(tags, list) or len(tags) > 5:
    raise ValueError("wrong tags")
for tag in tags:
    if not isinstance(tag, ___):
        raise ValueError("wrong tags")
return {"name": name.strip(), "age": age, "tags": tags}
```

</details>

## 9. calculate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Fungsi di dalamnya menghitung satu node, dan memanggil dirinya sendiri untuk bagian kiri dan kanan. Semua yang tidak dikenal sampai ke `raise` di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def value(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, ___):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -value(___)
    if isinstance(node, ast.BinOp):
        left = value(node.left)
        right = ___
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return ___
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ___):
            return left / right
    raise ___("not allowed")
if len(text) > 100:
    raise ValueError("too long")
try:
    tree = ast.parse(text, mode="eval")
    return value(tree.___)
except (SyntaxError, ___):
    raise ValueError("can't calculate this")
```

</details>

## 10. find_risks

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Kunjungi semua node dengan `ast.walk`. Untuk Call ada tiga pemeriksaan, untuk Assign satu. Kumpulkan di sebuah set, supaya tidak ada duplikat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = set()
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id in ("eval", ___):
            found.add((node.lineno, "eval"))
        for word in node.keywords:
            if word.arg == "shell" and isinstance(word.value, ast.Constant) and word.value.value is ___:
                found.add((node.lineno, "shell"))
        if isinstance(node.func, ast.Attribute) and node.func.attr in ("execute", "executemany"):
            if node.args and isinstance(node.args[___], (ast.JoinedStr, ast.___)):
                found.add((node.lineno, "sql"))
    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
        text = node.value.value
        if isinstance(text, str) and text != ___:
            for target in node.targets:
                if isinstance(target, ast.Name):
                    for word in ("password", "token", "secret"):
                        if word in target.id.___:
                            found.add((node.lineno, "secret"))
return ___
```

</details>
