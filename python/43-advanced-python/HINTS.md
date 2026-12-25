# Hints: Topic 43 / Petunjuk: Topik 43

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kalau sebuah class terasa besar, tulis satu method, lalu coba di bawahnya dengan `print`. Checker selalu menyebut kode persis yang gagal, misalnya `Vector([1, 2]) == [1, 2]`: salin baris itu dan jalankan sendiri.

## 1. Vector

<details><summary>Petunjuk 1: cara berpikir</summary>

Empat method, polanya sama dengan `Money` di materi bagian 1. `list(numbers)` membuat salinan. Di `__add__`, periksa panjangnya dulu, lalu pakai `zip`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, numbers):
    self.numbers = ___

def __repr__(self):
    return f"Vector({___})"

def __eq__(self, other):
    return isinstance(other, ___) and self.numbers == ___

def __add__(self, other):
    if len(self.numbers) != len(other.numbers):
        raise ___("The vectors have different lengths.")
    return ___([a + b for a, b in ___])
```

</details>

## 2. Dataset

<details><summary>Petunjuk 1: cara berpikir</summary>

Lihat `Week` di materi bagian 2. `__getitem__` cukup satu baris: sebuah tuple berisi dua hal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, X, y):
    if ___:
        raise ValueError("X and y have different lengths.")
    self.X = X
    self.y = ___

def __len__(self):
    return ___

def __getitem__(self, place):
    return self.X[place], ___
```

</details>

## 3. make_course_class

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Class boleh ditulis di dalam fungsi. Yang dikembalikan adalah `Course`, tanpa tanda kurung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
@dataclass
class Course:
    name: ___
    credits: int = ___
    scores: list = field(default_factory=___)

    def ___(self):
        if self.credits < ___:
            raise ValueError("A course needs at least 1 credit.")

    def average(self):
        if not self.scores:
            return ___
        return ___

return ___
```

</details>

## 4. Temperature

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan hanya SATU nilai, `_celsius`. Fahrenheit selalu dihitung dari sana. Kalau setter fahrenheit mengisi `self.celsius`, pemeriksaannya ikut berjalan dengan sendirinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, celsius):
    self.celsius = celsius

@property
def celsius(self):
    return ___

@celsius.setter
def celsius(self, value):
    if value < ___:
        raise ValueError("Colder than absolute zero.")
    ___ = value

@property
def fahrenheit(self):
    return ___

@fahrenheit.setter
def fahrenheit(self, value):
    self.celsius = ___
```

</details>

## 5. batches

<details><summary>Petunjuk 1: cara berpikir</summary>

Kumpulkan elemen di sebuah list kecil. Setiap kali penuh: `yield`, lalu mulai list BARU. Setelah loop, mungkin masih ada sisa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
batch = []
for item in items:
    batch.append(item)
    if len(batch) == ___:
        yield batch
        batch = ___
if ___:
    yield batch
```

</details>

## 6. MeanModel

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga method. Di `__init__`, `self.mean_ = None` berarti "belum belajar", dan itulah yang diperiksa `predict`. Hati-hati: rata-rata 0 bukan berarti belum belajar, jadi periksa dengan `is None`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.mean_ = ___

def fit(self, X, y):
    self.mean_ = ___
    return ___

def predict(self, X):
    if self.mean_ is ___:
        raise ___("Call fit first.")
    return [self.mean_] * ___
```

</details>

## 7. count_calls

<details><summary>Petunjuk 1: cara berpikir</summary>

Polanya sama dengan `loud` di materi bagian 8. Atribut `calls` dibuat setelah wrapper selesai ditulis, dan ditambah di dalamnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
@wraps(func)
def wrapper(*args, **kwargs):
    wrapper.calls += ___
    return func(___)

wrapper.calls = ___
return ___
```

</details>

## 8. Pipeline

<details><summary>Petunjuk 1: cara berpikir</summary>

Di setiap putaran, `X` diganti dengan hasil transform, sehingga step berikutnya menerima data yang sudah diubah. `predict` mirip, tapi tanpa `fit`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, steps, model):
    self.steps = steps
    self.model = model

def fit(self, X, y):
    for step in self.steps:
        step.fit(X)
        X = ___
    self.model.fit(___)
    return ___

def predict(self, X):
    for step in self.steps:
        X = ___
    return ___
```

</details>

## 9. try_again

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga lantai seperti `repeat` di materi bagian 9. Di wrapper: coba `times - 1` kali dengan `try`, dan satu kali terakhir tanpa `try`, supaya exception-nya diteruskan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for number in range(___):
            try:
                return ___
            except Exception:
                continue
        return ___
    return ___
return ___
```

</details>

## 10. changed

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan salinan dict di `__enter__`, sebelum mengubahnya. Di `__exit__`, kosongkan dict-nya lalu isi lagi dari salinan. Jangan menulis `self.data = self.old`: itu hanya mengganti nama, bukan isi dict milik pemanggil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, data, **news):
    self.data = data
    self.news = news

def __enter__(self):
    self.old = ___
    self.data.update(___)
    return ___

def __exit__(self, kind, error, trace):
    self.data.clear()
    self.data.update(___)
    return ___
```

</details>
