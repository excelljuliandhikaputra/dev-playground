# Hints: Topic 57 / Petunjuk: Topik 57

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 9 memakai Soal 6, dan Soal 10 memakai Soal 8. Gambar kurvanya dulu di kertas, lalu tandai low, high, dan tempat yang kamu periksa. Kalau hasilnya hampir benar, cetak nilai di setiap langkah.

## 1. roots

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Kalau b positif, `-b - sqrt(...)` aman, kalau tidak, `-b + sqrt(...)` yang aman. Solusi kedua adalah c / a dibagi solusi pertama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
inside = b * b - 4 * a * c
if inside < 0:
    return ___
if inside == 0:
    return [-b / (2 * a)]
if b > 0:
    first = (-b ___ math.sqrt(inside)) / (2 * a)
else:
    first = (-b ___ math.sqrt(inside)) / (2 * a)
second = ___
return sorted([first, second])
```

</details>

## 2. find_root

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Simpan f(low) sekali saja di awal. Di dalam loop cukup satu panggilan f per putaran. "Tandanya sama" bisa ditulis `(a > 0) == (b > 0)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
at_low = f(low)
at_high = f(high)
if at_low == 0:
    return ___
if at_high == 0:
    return ___
if (at_low > 0) == (at_high > 0):
    raise ValueError("the signs must be different")
while high - low > ___:
    middle = (low + high) / 2
    if (f(middle) > 0) == (at_low > 0):
        low = ___
    else:
        high = ___
return (low + high) / 2
```

</details>

## 3. newton

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Hitung panjang langkahnya dulu, baru geser x. Kalau loop-nya selesai tanpa return, solusinya tidak ditemukan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x = start
for number in range(50):
    steep = slope(x)
    if steep == ___:
        raise ValueError("the slope is 0")
    step = ___
    x = x - step
    if abs(step) <= tolerance:
        return ___
raise ValueError("no solution after 50 steps")
```

</details>

## 4. lowest

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Ambil dua tempat di sepertiga dan dua pertiga jalan. Kalau yang kiri lebih rendah, buang sepertiga yang kanan. Kalau tidak, buang sepertiga yang kiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
while high - low > tolerance:
    third = (high - low) / 3
    left = low + third
    right = high - third
    if f(left) < f(right):
        ___
    else:
        ___
return (low + high) / 2
```

</details>

## 5. curve_through

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Dua loop: yang luar untuk setiap titik, yang dalam mengalikan satu pecahan untuk setiap titik lain.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for place, y in points:
    part = 1
    for other, _ in points:
        if other != ___:
            part = part * (x - other) / (___)
    total = total + ___
return total
```

</details>

## 6. simpson

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Tempat nomor `i` ada di `low + i * h`. Nomor ganjil mendapat bobot 4, nomor genap bobot 2, dan kedua ujungnya bobot 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if parts <= 0 or parts % 2 == 1:
    raise ValueError("parts must be even")
h = (high - low) / ___
total = f(low) + f(high)
for i in range(1, ___):
    if i % 2 == 1:
        total += ___ * f(low + i * h)
    else:
        total += ___ * f(low + i * h)
return total * ___
```

</details>

## 7. settle

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Untuk baris i: kurangi `right[i]` dengan semua bagian lain, lalu bagi dengan `matrix[i][i]`. Simpan nilai barunya langsung ke `x[i]`. Tulis syaratnya sebagai `not perubahan <= tolerance`, karena setiap perbandingan dengan nan bernilai False.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x = [0.0] * len(right)
for number in range(1000):
    calm = True
    for i, row in enumerate(matrix):
        rest = right[i]
        for j in range(len(x)):
            if j != ___:
                rest -= ___
        new = rest / ___
        if not abs(new - x[i]) <= tolerance:
            calm = ___
        x[i] = ___
    if calm:
        return x
raise ValueError("the numbers don't settle")
```

</details>

## 8. runge_kutta

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Tulis fungsi kecil `ahead` yang menggeser setiap nilai sejauh `wide * speed`. Setelah itu, setiap k hanya satu baris. Buat list baru untuk `values`, jangan ubah list yang diterima.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def ahead(values, speeds, wide):
    return [value + ___ for value, speed in zip(values, speeds)]

h = (end - time) / ___
for number in range(steps):
    k1 = change(time, values)
    k2 = change(time + h / 2, ahead(values, k1, h / 2))
    k3 = change(___, ahead(values, ___, h / 2))
    k4 = change(time + h, ahead(values, k3, ___))
    values = [value + h / 6 * (a + 2 * b + 2 * c + d) for value, a, b, c, d in zip(values, k1, k2, k3, k4)]
    time = ___
return values
```

</details>

## 9. area

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Fungsinya memanggil dirinya sendiri. Kasus yang selesai: kedua hasilnya cocok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
middle = (low + high) / 2
whole = simpson(f, low, high, 2)
halves = simpson(f, low, middle, 2) + simpson(f, ___, 2)
if abs(whole - halves) <= ___:
    return ___
return area(f, low, middle, tolerance / 2) + area(f, ___)
```

</details>

## 10. landing

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10 dan 11. `change` mengembalikan [vx, vy, percepatan x, percepatan y]. Untuk langkah terakhir: kalau satu langkah membawa bola ke bawah tanah, jangan pakai langkah itu, tapi coba lagi dengan setengahnya. Langkahnya menjadi sangat kecil tepat di tempat bola mendarat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def change(time, values):
    x, y, vx, vy = values
    v = math.hypot(vx, vy)
    return [vx, ___, -drag * v * vx, ___]

turn = math.radians(angle)
values = [0.0, 0.0, speed * math.cos(turn), ___]
time = 0.0
h = 0.01
while h > 1e-7:
    after = runge_kutta(change, time, values, ___, 1)
    if after[1] < 0:
        ___
    else:
        values = after
        time = time + h
return values[0], time
```

</details>
