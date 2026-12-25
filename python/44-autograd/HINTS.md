# Hints: Topic 44 / Petunjuk: Topik 44

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Alat pemeriksa terbaikmu adalah soal 1. Untuk setiap fungsi baru, bandingkan slope-nya dengan `slope(...)`: `slope(lambda x: x * 7, 5)` harus sama dengan slope untuk a di `multiply(Value(5), Value(7))`.

## 1. slope

<details><summary>Petunjuk 1: cara berpikir</summary>

Naik dibagi jarak. Jarak antara kedua titiknya 2 * h, bukan h.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
h = 0.00001
return (f(___) - f(___)) / (___)
```

</details>

## 2. add

<details><summary>Petunjuk 1: cara berpikir</summary>

Kalau a naik 1, a + b naik berapa? Untuk b sama saja. Ingat: datanya `a.data`, tapi parent-nya `a` itu sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return Value(a.data + ___, ((a, ___), (b, ___)))
```

</details>

## 3. multiply

<details><summary>Petunjuk 1: cara berpikir</summary>

Pada 5 * 7: kalau 5 menjadi 6, hasilnya naik 7. Jadi slope untuk a adalah angka milik siapa?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return Value(a.data * b.data, ((a, ___), (b, ___)))
```

</details>

## 4. power

<details><summary>Petunjuk 1: cara berpikir</summary>

Power rule: slope dari x ** n adalah n * x ** (n - 1). Perhatikan komanya: tuple berisi satu pasangan ditulis `((a, slope),)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
part = ___ * a.data ** ___
return Value(a.data ** n, ((a, part),))
```

</details>

## 5. relu

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua kasus, jadi `if` dengan dua `return` boleh saja.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if a.data > ___:
    return Value(a.data, ((a, ___),))
return Value(0.0, ((a, ___),))
```

</details>

## 6. in_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama persis dengan mata kuliah di materi bagian 7. Parent-nya ada di `value.parents`, sebagai pasangan (parent, slope).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
order, seen = [], set()

def visit(value):
    if value not in seen:
        seen.add(___)
        for parent, part in ___:
            visit(___)
        order.append(___)

visit(___)
return order
```

</details>

## 7. backward

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga bagian: semua grad menjadi nol, grad milik `end` menjadi 1, lalu loop dari materi bagian 5 dengan `reversed(...)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
order = in_order(end)
for value in order:
    value.grad = ___
end.grad = ___
for value in reversed(order):
    for parent, part in value.parents:
        parent.grad ___ value.grad * ___
```

</details>

## 8. neuron

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari bias, lalu tambahkan weight * input satu per satu. Jangan memakai `.data` di sini: hasilnya harus ingat parent-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = bias
for weight, number in zip(weights, inputs):
    total = total + ___
if bent:
    return ___
return ___
```

</details>

## 9. Network

<details><summary>Petunjuk 1: cara berpikir</summary>

`zip(sizes, sizes[1:])` memberi pasangan (jumlah input, jumlah neuron) untuk setiap layer. Di `__call__`, output satu layer menjadi input layer berikutnya, sama seperti `Pipeline` di Topik 43.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, sizes, seed):
    rng = random.Random(seed)
    self.layers = []
    for before, size in zip(sizes, sizes[1:]):
        layer = []
        for _ in range(size):
            weights = [Value(rng.uniform(-1, 1)) for _ in range(___)]
            layer.append((weights, ___))
        self.layers.append(layer)

def __call__(self, x):
    for place, layer in enumerate(self.layers):
        bent = place < ___
        x = [neuron(weights, bias, ___, bent) for weights, bias in layer]
    return ___

def parameters(self):
    found = []
    for layer in self.layers:
        for weights, bias in layer:
            found.extend(___)
            found.append(___)
    return found
```

</details>

## 10. train

<details><summary>Petunjuk 1: cara berpikir</summary>

Loss dibangun dengan `+`, `-`, `**`, dan `/` biasa, dimulai dari `Value(0.0)`. Output network adalah list, jadi ambil `[0]`. Yang disimpan adalah `loss.data`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
losses = []
for step in range(steps):
    loss = Value(0.0)
    for row, target in zip(X, y):
        loss = loss + (network(row)[0] - ___) ** ___
    loss = loss / ___
    backward(___)
    for value in network.parameters():
        value.data -= ___
    losses.append(___)
return losses
```

</details>
