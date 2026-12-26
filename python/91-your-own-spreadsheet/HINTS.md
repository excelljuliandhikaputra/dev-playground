# Hints: Topic 91 / Petunjuk: Topik 91

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 4 memakai Soal 1 dan 2. Soal 8 memakai Soal 4 dan 5. Soal 9 memakai Soal 4, 5, dan 7. Soal 10 memakai Soal 3, 8, dan 9. `--open` butuh semuanya kecuali Soal 6.

## 1. column_name

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Kurangi 1 dulu, baru bagi dengan 26. Huruf baru ditaruh di depan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
name = ""
while number > 0:
    number, rest = divmod(number - ___, 26)
    name = chr(65 + ___) + name
return name
```

</details>

## 2. cell_place

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Hapus `$`, pisahkan huruf dan angkanya, lalu baca hurufnya seperti membaca angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
letters, row = re.fullmatch(r"([A-Z]+)([0-9]+)", name.replace("$", "")).groups()
column = 0
for letter in letters:
    column = column * ___ + ord(letter) - 64
return (int(___), column)
```

</details>

## 3. read_cell

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Tangani kasus khususnya dulu, lalu pola untuk angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if text == "":
    return ___
if text.upper() in ("TRUE", "FALSE"):
    return text.upper() == "TRUE"
if text.startswith("'"):
    return text[___:]
pattern = r" *([+-]?([0-9]+\.?[0-9]*|\.[0-9]+)(e[+-]?[0-9]+)?)(%?) *"
found = re.fullmatch(pattern, text, re.IGNORECASE)
if found is None:
    return ___
number = float(found[1])
if found[4] == "%":
    number = number / ___
return number
```

</details>

## 4. cells_in

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. `"C5".split(":")` memberi list dengan satu isi, jadi satu sel tidak perlu kasus khusus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
columns = []
for corner in area.split(":"):
    row, column = cell_place(corner)
    rows.append(row)
    columns.append(column)
names = []
for row in range(min(rows), max(rows) + ___):
    for column in range(min(columns), max(___) + 1):
        names.append(column_name(column) + str(row))
return names
```

</details>

## 5. split_formula

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Satu pola dengan tujuh kemungkinan. `CELL` sudah disediakan di atas.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pattern = rf'"([^"]*)"|([A-Z][A-Z0-9]*)(?=\()|({CELL}:{CELL})|({CELL})|(TRUE|FALSE)|([0-9]+\.?[0-9]*|\.[0-9]+)|(<=|>=|<>|[^ ])'
pieces = []
for found in re.finditer(pattern, formula[1:], re.IGNORECASE):
    text, name, area, cell, boolean, number, sign = found.groups()
    if text is not None:
        pieces.append(("text", text))
    elif name:
        pieces.append(("name", name.___()))
    elif area:
        pieces.append(("range", area.upper().replace("$", "")))
    elif cell:
        pieces.append(("cell", cell.upper().replace(___, "")))
    elif boolean:
        pieces.append(("bool", boolean.upper() == ___))
    elif number:
        pieces.append(("number", ___(number)))
    else:
        pieces.append(("sign", sign))
return pieces
```

</details>

## 6. move_formula

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Polanya juga mencocokkan teks dan nama function, supaya keduanya bisa dilewati.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def new(found):
    if found[1] is None:
        return found[0]
    fixed_column, letters, fixed_row, row = found.groups()[1:]
    row, column = cell_place(letters + row)
    if fixed_column == "":
        column += ___
    if fixed_row == "":
        row += ___
    if row < 1 or column < ___:
        return "#REF!"
    return fixed_column + column_name(column) + fixed_row + str(row)

pattern = r'"[^"]*"|[A-Z][A-Z0-9]*\(|((\$?)([A-Z]{1,3})(\$?)([0-9]+))'
return re.sub(pattern, ___, formula)
```

</details>

## 7. use_function

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Kerjakan `COUNT` dan nama yang tidak dikenal sebelum mencari error.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
numbers = []
for value in values:
    if isinstance(value, (int, float)) and not isinstance(value, ___):
        numbers.append(value)
if name == "COUNT":
    return len(numbers)
if name not in ("SUM", "AVERAGE", "MIN", "MAX", "ROUND"):
    return "#NAME?"
for value in values:
    if isinstance(value, str) and value.startswith("#"):
        return ___
if name == "ROUND":
    step = Decimal(1).scaleb(-int(values[1]))
    return float(Decimal(str(values[0])).quantize(step, ___))
if len(numbers) == 0:
    if name == "AVERAGE":
        return "#DIV/0!"
    return ___
if name == "SUM":
    return sum(numbers)
if name == "AVERAGE":
    return sum(numbers) / len(numbers)
if name == "MIN":
    return min(numbers)
return max(numbers)
```

</details>

## 8. needs

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. `cells_in` juga berfungsi untuk satu sel.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = set()
if formula.startswith("="):
    for kind, value in split_formula(formula):
        if kind == "cell" or kind == ___:
            found.update(cells_in(___))
return sorted(found)
```

</details>

## 9. calculate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9 dan 10. `level(0)` menangani tanda terlemah dan memanggil `level(1)`, dan seterusnya. `single` mengambil satu nilai. Kerjakan bertahap: dulu angka dan `+ - * /`, lalu sel, lalu function.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pieces = split_formula(formula) + [("end", "")]
levels = [("=", "<>", "<", ">", "<=", ">="), ("&",), ("+", "-"), ("*", "/"), ("^",)]
place = 0

def is_error(value):
    return isinstance(value, str) and value.startswith("#")

def take():
    nonlocal place
    place += 1
    return pieces[place - 1]

def as_text(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return str(value).upper()
    if isinstance(value, str):
        return value
    return format(value, ".15g")

def compare(left, sign, right):
    if left is None:
        left = "" if isinstance(right, str) else 0
    if right is None:
        right = "" if isinstance(left, str) else 0
    if isinstance(left, str) != isinstance(right, str):
        return sign == ___
    if isinstance(left, str):
        left, right = left.lower(), right.lower()
    if sign == "=":
        return left == right
    if sign == "<>":
        return left != right
    if sign == "<":
        return left < right
    if sign == ">":
        return left > right
    if sign == "<=":
        return left <= right
    return left >= right

def number_or_error(value):
    if isinstance(value, str) and not is_error(value):
        return ___
    return value

def combine(left, sign, right):
    if sign in "+-*/^":
        left = number_or_error(left)
        right = number_or_error(right)
    if is_error(left):
        return left
    if is_error(right):
        return ___
    if sign == "&":
        return as_text(left) + as_text(right)
    if sign in levels[0]:
        return compare(left, sign, right)
    left = float(left or 0)
    right = float(right or 0)
    if sign == "+":
        return left + right
    if sign == "-":
        return left - right
    if sign == "*":
        return left * right
    if sign == "^":
        return left ** right
    if right == 0:
        return ___
    return left / right

def level(number):
    if number == len(levels):
        return single()
    value = level(number + ___)
    while pieces[place][0] == "sign" and pieces[place][1] in levels[number]:
        sign = take()[1]
        value = combine(value, sign, level(number + 1))
    return value

def call(name):
    take()
    arguments = [level(0)]
    while take()[1] == ",":
        arguments.append(level(0))
    if name == "IF":
        if is_error(arguments[0]):
            return arguments[0]
        if arguments[0]:
            return arguments[1]
        if len(arguments) > 2:
            return arguments[2]
        return ___
    flat = []
    for argument in arguments:
        if isinstance(argument, list):
            flat.extend(argument)
        else:
            flat.append(argument)
    return use_function(name, ___)

def single():
    kind, value = take()
    if kind == "cell":
        return values.get(value)
    if kind == "range":
        return [values.get(name) for name in cells_in(value)]
    if kind == "name":
        return call(value)
    if kind == "sign" and value == "(":
        inside = level(___)
        take()
        return inside
    if kind == "sign" and value == "-":
        return combine(0, "-", ___())
    if kind == "sign":
        return single()
    return value

return level(0)
```

</details>

## 10. recalculate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. `waiting[name]` adalah jumlah sel yang masih ditunggu. Yang tidak pernah siap berada dalam lingkaran.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
waiting = {}
needed_by = {}
for name, typed in sheet.items():
    waiting[name] = 0
    for cell in needs(typed):
        if cell in sheet:
            waiting[name] += 1
            if cell not in needed_by:
                needed_by[cell] = []
            needed_by[cell].append(name)
values = {}
ready = [name for name in sheet if waiting[name] == ___]
while ready:
    name = ready.pop()
    if sheet[name].startswith("="):
        values[name] = calculate(sheet[name], ___)
    else:
        values[name] = read_cell(sheet[name])
    for other in needed_by.get(name, []):
        waiting[other] -= 1
        if waiting[other] == 0:
            ready.append(___)
result = {}
for name in sheet:
    result[name] = values[name] if name in values else ___
return result
```

</details>
