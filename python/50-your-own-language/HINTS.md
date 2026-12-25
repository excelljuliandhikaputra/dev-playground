# Hints: Topic 50 / Petunjuk: Topik 50

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kerjakan berurutan. Setiap soal bisa dicek sendiri, walaupun yang setelahnya masih kosong. Kalau pohonnya membingungkan, gambar dulu di kertas (materi bagian 3). Fungsi pembaca hanya mengambil token miliknya: token setelahnya dibiarkan untuk pemanggilnya.

## 1. tokenize

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Satu pola dengan nama untuk setiap jenis. Beri grup sendiri untuk baris baru, supaya kamu bisa menghitung baris. Tanda yang terdiri dari dua karakter ditulis lebih dulu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pattern = re.compile(
    r"(?P<skip>[ \t\r]+|#[^\n]*)|(?P<line>\n)|(?P<number>\d+(\.\d+)?)"
    r'|"(?P<text>[^"\n]*)"|(?P<name>[A-Za-z_]\w*)'
    r"|(?P<sign>==|!=|___|[<>=+\-*/%(){},])"
)
tokens, place, line = [], 0, 1
while place < len(code):
    match = pattern.match(code, ___)
    if match is ___:
        raise KopiError(f"line / baris {line}: {code[place]!r}?")
    kind = match.lastgroup
    value = match[kind]
    place = match.___
    if kind == "line":
        line += ___
    elif kind != "skip":
        if kind == "number":
            value = ___ if "." in value else ___
        elif kind == "name" and value in ___:
            kind = "word"
        tokens.append((kind, value, ___))
return tokens
```

</details>

## 2. read_atom

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat jenis token berikutnya, lalu putuskan. Untuk panggilan: setelah nama ada "(". Baca nilai sampai ")", dan di depan setiap nilai kecuali yang pertama harus ada koma.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
kind = reader.kind()
if kind in ("number", "text"):
    return (kind, reader.___)
if kind == "name":
    name = reader.take()
    if reader.look() != "(":
        return ("name", ___)
    reader.take()
    values = []
    while reader.look() != ___:
        if values:
            reader.expect(___)
        values.append(___)
    reader.take()
    return ("call", name, values)
if reader.look() == "(":
    reader.take()
    tree = ___
    reader.expect(")")
    return tree
if reader.look() == "-":
    reader.take()
    return ("op", "-", ("number", 0), ___)
raise reader.error("expected a value / seharusnya sebuah nilai")
```

</details>

## 3. read_level

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5, tapi dengan `read_part` sebagai parameter. Pohon yang sudah ada selalu menjadi sisi kiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
tree = ___
while reader.look() in ___:
    sign = reader.take()
    tree = ("op", sign, ___, read_part(reader))
return tree
```

</details>

## 4. read_value

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga tingkat, dari yang paling kuat ke yang paling lemah. Tulis dua fungsi kecil di dalam, supaya bisa diberikan sebagai `read_part`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def product(reader):
    return read_level(reader, ("*", "/", "%"), ___)

def total(reader):
    return read_level(reader, ("+", "-"), ___)

return read_level(reader, ("<", ">", "<=", ">=", "==", "!="), ___)
```

</details>

## 5. read_block

<details><summary>Petunjuk 1: cara berpikir</summary>

`expect("{")`, lalu perintah demi perintah sampai "}". Jangan lupa mengambil "}" itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
reader.expect("{")
commands = []
while reader.look() != ___:
    commands.append(___)
reader.___
return commands
```

</details>

## 6. read_command

<details><summary>Petunjuk 1: cara berpikir</summary>

Perintah yang diawali nama hanya ada dua: `a = ...` dan `f(...)`. `read_atom` sudah bisa membaca keduanya. Untuk `fungsi`, `read_atom` juga membaca `total(a, b)`: semua nilainya harus berupa nama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if reader.kind() == "name":
    tree = read_atom(reader)
    if tree[0] == "call":
        return tree
    reader.expect(___)
    return ("set", tree[1], ___)
if reader.kind() != "word" or reader.look() == "lainnya":
    raise reader.error("expected a command / seharusnya sebuah perintah")
word = reader.take()
if word == "cetak":
    return ("print", read_value(reader))
if word == "kembali":
    return (___, read_value(reader))
if word == "selama":
    return ("while", read_value(reader), ___)
if word == "jika":
    question = read_value(reader)
    yes = read_block(reader)
    no = []
    if reader.look() == ___:
        reader.take()
        no = ___
    return ("if", question, yes, no)
tree = read_atom(reader)
if tree[0] != "call":
    raise reader.error("expected / seharusnya name(a, b)")
parameters = []
for value in tree[2]:
    if value[0] != ___:
        raise reader.error("a parameter must be a name / parameter harus berupa nama")
    parameters.append(value[___])
return ("function", tree[1], parameters, read_block(reader))
```

</details>

## 7. show

<details><summary>Petunjuk 1: cara berpikir</summary>

Periksa `bool` dulu. Materi bagian 9 untuk `is_integer`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if isinstance(value, bool):
    return "benar" if value else ___
if isinstance(value, float) and value.___:
    return str(___)
return str(value)
```

</details>

## 8. combine

<details><summary>Petunjuk 1: cara berpikir</summary>

Urutannya: menyambung teks, `==` dan `!=`, lalu pasangan yang tidak masuk akal, membagi dengan 0, dan terakhir perhitungannya. Setelah itu kamu tahu bahwa keduanya angka, atau keduanya teks dengan tanda pembanding.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left_text, right_text = isinstance(left, str), isinstance(right, str)
if sign == "+" and (left_text ___ right_text):
    return ___
if sign == "==":
    return left == right
if sign == "!=":
    return ___
if left_text != right_text or (left_text and sign in ___):
    raise KopiError(f"{show(left)} {sign} {show(right)} makes no sense / tidak masuk akal")
if sign in ("/", "%") and right == ___:
    raise KopiError("you can't divide by 0 / tidak bisa membagi dengan 0")
actions = {
    "+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b,
    "/": lambda a, b: a / b, "%": lambda a, b: a % b,
    "<": lambda a, b: a < b, ">": lambda a, b: a > b,
    "<=": lambda a, b: a <= b, ">=": lambda a, b: a >= b,
}
return actions[___](left, right)
```

</details>

## 9. calculate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Bagian pertama tuple menyebut jenisnya. Hitung dulu semua yang ada di dalam, baru yang ini.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
kind = tree[0]
if kind in ("number", "text"):
    return tree[1]
if kind == "name":
    if tree[1] not in ___:
        raise KopiError(f"unknown name / nama tidak dikenal: {tree[1]}")
    return world.names[tree[1]]
if kind == "op":
    left = calculate(tree[2], world)
    right = ___
    return combine(tree[1], left, right)
values = [___ for value in tree[2]]
return call_function(tree[1], values, world)
```

</details>

## 10. run_block

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu cabang per jenis perintah. `if` di Python sudah menganggap False, 0, dan "" sebagai salah, sama seperti Kopi. Blok di dalam `if` dan `while` dijalankan dengan `run_block` lagi, di dunia yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for command in commands:
    world.___
    kind = command[0]
    if kind == "set":
        world.names[command[1]] = calculate(command[2], world)
    elif kind == "print":
        world.output.append(___)
    elif kind == "if":
        if calculate(command[1], world):
            run_block(___, world)
        else:
            run_block(___, world)
    elif kind == "while":
        while ___:
            world.step()
            run_block(command[2], world)
    elif kind == "function":
        world.functions[command[1]] = ___
    elif kind == "return":
        raise ___(calculate(command[1], world))
    else:
        calculate(command, world)
```

</details>

## 11. call_function

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7 dan 8. `world.inside(names)` membuat dunia barunya. `kembali` datang sebagai exception `Return`, dengan nilainya di `.value`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if name not in world.functions:
    raise KopiError(f"unknown function / fungsi tidak dikenal: {name}")
parameters, commands = world.functions[name]
if len(parameters) != ___:
    raise KopiError(f"{name} needs / butuh {len(parameters)}")
names = world.names | dict(zip(___))
try:
    run_block(commands, ___)
except Return as result:
    return ___
return ___
```

</details>

## 12. run_program

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat `world` sebelum `try`, supaya output yang sudah ada tidak hilang. Tiga `except`, masing-masing menambah satu baris.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
world = World()
try:
    reader = Reader(___)
    commands = []
    while reader.kind() != ___:
        commands.append(read_command(reader))
    run_block(commands, world)
except KopiError as error:
    world.output.append(f"KESALAHAN: {error}")
except ___:
    world.output.append("KESALAHAN: a function calls itself forever")
except ___:
    world.output.append("KESALAHAN: kembali outside of a function")
return ___
```

</details>
