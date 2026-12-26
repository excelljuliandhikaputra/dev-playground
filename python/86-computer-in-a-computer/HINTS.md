# Hints: Topic 86 / Petunjuk: Topik 86

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 9 memakai Soal 6. Soal 10 adalah Soal 5 ditambah dua instruksi. `--show` memakai Soal 5, 6, dan 9.

## 1. calculate

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Yang paling atas adalah angka kanan: ambil itu dulu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
stack = []
for instruction in program:
    if instruction[0] == "push":
        stack.append(instruction[___])
    else:
        above = stack.pop()
        below = stack.___()
        stack.append(work(instruction[0], below, ___))
return stack[0]
```

</details>

## 2. read_program

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Buang komentar, potong menjadi kata, lalu ubah angka menjadi int.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
program = []
for line in text.splitlines():
    words = line.split("#")[___].split()
    parts = []
    for word in words:
        if word.lstrip("-").isdigit():
            parts.append(___(word))
        else:
            parts.append(word)
    if parts:
        program.append(___(parts))
return program
```

</details>

## 3. deepest

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Kamu hanya butuh tinggi stack-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
height = 0
most = 0
for instruction in program:
    takes, puts = EFFECT[instruction[0]]
    if height < ___:
        return None
    height = height - takes + ___
    if height > most:
        most = ___
return most
```

</details>

## 4. place_labels

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Pertama catat tempat labelnya, lalu ganti nama di setiap jump.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
places = {}
real = []
for instruction in program:
    if instruction[0] == "label":
        places[instruction[1]] = len(___)
    else:
        real.append(instruction)
result = []
for instruction in real:
    if instruction[0] in ("jump", "jump_if_zero"):
        result.append((instruction[0], places[instruction[___]]))
    else:
        result.append(___)
return result
```

</details>

## 5. run

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Tambah `place` dulu, lalu kerjakan instruksinya. Sebelum setiap langkah: masih boleh?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
stack = []
names = {}
printed = []
place = 0
steps = 0
while place < len(program):
    if steps == ___:
        return None
    steps += 1
    instruction = program[place]
    name = instruction[0]
    place += ___
    if name == "push":
        stack.append(instruction[1])
    elif name == "load":
        stack.append(names[instruction[1]])
    elif name == "store":
        names[instruction[1]] = stack.___()
    elif name == "print":
        printed.append(stack.pop())
    elif name == "jump":
        place = instruction[1]
    elif name == "jump_if_zero":
        if stack.pop() == ___:
            place = instruction[1]
    else:
        above = stack.pop()
        below = stack.pop()
        stack.append(work(name, ___, above))
return printed
```

</details>

## 6. compile_value

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Tuple: kiri, kanan, tanda. Teks: load. Angka: push.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if isinstance(tree, tuple):
    sign, left, right = tree
    return compile_value(left) + compile_value(___) + [(SIGNS[___],)]
if isinstance(tree, str):
    return [("load", tree)]
return [(___, tree)]
```

</details>

## 7. fold

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Bangun `result` instruksi demi instruksi, dan lihat dua yang terakhir di dalamnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for instruction in program:
    can = instruction[0] in ("add", "sub", "mul", "less") and len(result) >= ___
    if can and result[-1][0] == "push" and result[-2][0] == ___:
        above = result.pop()[1]
        below = result.pop()[___]
        result.append(("push", work(instruction[0], below, above)))
    else:
        result.append(___)
return result
```

</details>

## 8. garbage

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Mulai dari `names`, tandai semua yang bisa dicapai. Sisanya sampah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
needed = set(names)
waiting = list(names)
while waiting:
    one = waiting.pop()
    for other in objects[___]:
        if other not in needed:
            needed.add(other)
            waiting.append(___)
result = []
for one in objects:
    if one not in ___:
        result.append(one)
return sorted(result)
```

</details>

## 9. compile_commands

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Fungsi dalamnya menerima `start`: nomor instruksi pertamanya. Terjemahkan isinya dulu, lalu hitung nomor jump-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def translate(commands, start):
    program = []
    for command in commands:
        here = start + len(program)
        if command[0] == "set":
            program += compile_value(command[2]) + [("store", command[___])]
        elif command[0] == "print":
            program += compile_value(command[1]) + [("print",)]
        else:
            test = compile_value(command[1])
            first = here + len(test) + ___
            body = translate(command[2], first)
            after = first + len(body) + 1
            program += test + [("jump_if_zero", ___)] + body
            if command[0] == "while":
                program += [("jump", ___)]
            else:
                other = translate(command[3], after)
                program += [("jump", after + len(___))] + other
    return program

return translate(commands, ___)
```

</details>

## 10. run_calls

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Salin mesin dari Soal 5 tanpa batas langkahnya, lalu tambahkan `call` dan `return` dengan list `frames`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
stack = []
names = {}
printed = []
frames = []
place = 0
while place < len(program):
    instruction = program[place]
    name = instruction[0]
    place += 1
    if name == "push":
        stack.append(instruction[1])
    elif name == "load":
        stack.append(names[instruction[1]])
    elif name == "store":
        names[instruction[1]] = stack.pop()
    elif name == "print":
        printed.append(stack.pop())
    elif name == "jump":
        place = instruction[1]
    elif name == "jump_if_zero":
        if stack.pop() == 0:
            place = instruction[1]
    elif name == "call":
        frames.append((___, names))
        if len(frames) > ___:
            return "stack overflow"
        place = instruction[1]
        names = ___
    elif name == "return":
        place, names = frames.___()
    else:
        above = stack.pop()
        below = stack.pop()
        stack.append(work(name, below, above))
return printed
```

</details>
