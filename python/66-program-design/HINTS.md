# Hints: Topic 66 / Petunjuk: Topik 66

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri, jadi boleh dikerjakan dalam urutan apa pun. Di class, setiap list dan dict dibuat di `__init__` dengan `self.`, bukan langsung di bawah `class`.

## 1. lowest_price

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Mulai dengan harga normal, lalu coba setiap fungsi dengan harga normal itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = price
for offer in offers:
    new = ___
    if new < ___:
        best = new
return best
```

</details>

## 2. Machine

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `self.table.get(state, {})` memberi semua aksi yang mungkin, atau dict kosong. Periksa dulu, baru ubah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, table, start):
    self.table = table
    self.state = start
    self.history = ___

def do(self, action):
    possible = self.table.get(self.state, ___)
    if action not in ___:
        raise ___(f"{action} is not possible now")
    self.state = possible[action]
    self.history.append(___)
    return self.state
```

</details>

## 3. Box

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. `weight` cukup memanggil `weight()` dari setiap isi. Hanya `count` yang harus membedakan kotak dan barang. Hitung setiap kali ditanya, jangan menyimpan jumlahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, own):
    self.own = own
    self.things = []

def add(self, thing):
    self.things.append(thing)
    return ___

def weight(self):
    total = ___
    for thing in self.things:
        total += ___
    return total

def count(self):
    number = 0
    for thing in self.things:
        if isinstance(thing, ___):
            number += ___
        else:
            number += 1
    return number
```

</details>

## 4. Bell

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Loop di `ring` harus memakai salinan list, karena sebuah fungsi boleh memanggil `leave` atau `listen` di tengahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.functions = []

def listen(self, func):
    if func ___ self.functions:
        self.functions.append(func)

def leave(self, func):
    if func in self.functions:
        self.functions.___(func)

def ring(self, message):
    crashed = []
    for func in ___:
        try:
            func(___)
        except Exception:
            crashed.append(___)
    return crashed
```

</details>

## 5. Commands

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. `command(name)` mengembalikan decorator, dan decorator itu mengembalikan fungsinya. Di `run`, ubah hanya kata pertama menjadi huruf kecil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.functions = {}

def command(self, name):
    if name in self.functions:
        raise ValueError(f"{name} already exists")
    def save(func):
        self.functions[name] = ___
        return ___
    return ___

def names(self):
    return ___(self.functions)

def run(self, line):
    words = line.split()
    if not words:
        raise ValueError("an empty line")
    name = words[0].___
    if name not in self.functions:
        raise ___(f"unknown command: {name}")
    return self.functions[name](*___)
```

</details>

## 6. History

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Dua list: yang sudah dilakukan dan yang sudah dibatalkan. `pop()` mengambil yang terakhir. Panggil `action()` sebelum menyimpan apa pun, supaya langkah yang crash tidak ikut tersimpan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.done = []
    self.undone = []

def do(self, action, reverse):
    ___
    self.done.append((action, reverse))
    self.undone = ___

def undo(self):
    if not self.done:
        return False
    step = self.done.pop()
    step[1]()
    self.undone.append(___)
    return True

def redo(self):
    if not ___:
        return False
    step = self.undone.pop()
    step[___]()
    self.done.append(step)
    return True
```

</details>

## 7. remind

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Besok adalah `today + timedelta(days=1)`. Tangkap hanya `OSError`, supaya bug tetap terlihat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
worked = []
failed = []
tomorrow = today + timedelta(days=___)
for task in tasks:
    if task["done"] or task["due"] != ___:
        continue
    try:
        send(task["email"], f"{task['name']} is due tomorrow")
        worked.append(___)
    except ___:
        failed.append(task["name"])
return worked, failed
```

</details>

## 8. Cached

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Simpan waktu bersama jawabannya. Periksa dengan `in`, karena None juga bisa menjadi jawaban. `raise` tanpa apa-apa di dalam `except` meneruskan exception yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, load, seconds, clock):
    self.load = load
    self.seconds = seconds
    self.clock = clock
    self.saved = {}

def get(self, key):
    now = ___
    if key in self.saved:
        when, answer = self.saved[key]
        if now - when < ___:
            return answer
    try:
        answer = self.load(key)
    except Exception:
        if key in self.saved:
            return self.saved[key][___]
        ___
    self.saved[key] = (___, answer)
    return answer

def forget(self, key):
    if key in self.saved:
        del ___
```

</details>

## 9. chain

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Mulai dari dalam: fungsi paling dalam adalah `last`. Lalu bungkus dengan layer terakhir, layer sebelumnya, dan seterusnya. Fungsi kecil `wrap` diperlukan supaya setiap lapisan mengingat layer-nya sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def wrap(layer, following):
    return lambda request: layer(request, ___)
result = ___
for layer in reversed(layers):
    result = wrap(layer, ___)
return ___
```

</details>

## 10. Workshop

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. `get` memanggil dirinya sendiri untuk setiap benda yang dibutuhkan. Ingat nama yang sedang dibuat: kalau muncul lagi, ada lingkaran. `finally` menghapus namanya juga kalau terjadi error.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.builders = {}
    self.things = {}
    self.busy = set()

def add(self, name, build):
    self.builders[name] = ___

def get(self, name):
    if name in self.things:
        return ___
    if name not in self.builders or name in self.___:
        raise ValueError(f"can't build {name}")
    self.busy.add(name)
    try:
        needed = []
        for other in inspect.signature(self.builders[name]).parameters:
            needed.append(___)
        self.things[name] = self.builders[name](*___)
    finally:
        self.busy.remove(name)
    return self.things[name]
```

</details>
