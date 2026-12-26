# Hints: Topic 65 / Petunjuk: Topik 65

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 9 memakai `corner_weights` (Soal 4), dan Soal 10 memakai `hit_ball` (Soal 7). Soal lain berdiri sendiri.

## 1. draw_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Jumlah langkahnya adalah jarak yang lebih panjang. Di langkah ke-n, kamu sudah menempuh bagian n / steps dari kedua arah. Hati-hati kalau start sama dengan end: jangan membagi dengan 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
dx = end[0] - start[0]
dy = end[1] - start[1]
steps = max(abs(dx), ___)
if steps == 0:
    return ___
result = []
for n in range(steps + ___):
    x = start[0] + round(dx * n / steps)
    y = start[1] + round(___)
    result.append((x, y))
return result
```

</details>

## 2. curve_point

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Setiap putaran membuat list yang lebih pendek satu titik. `zip(points, points[1:])` memberi semua pasangan tetangga.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
while len(points) > ___:
    shorter = []
    for first, second in zip(points, points[1:]):
        x = (1 - t) * first[0] + t * ___
        y = (1 - t) * first[1] + ___
        shorter.append((x, y))
    points = ___
return points[0]
```

</details>

## 3. is_inside

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Hitung sisi yang dilewati di sebelah kanan. Ganjil berarti di dalam.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x, y = point
crossings = 0
for first, second in zip(corners, corners[1:] + corners[:1]):
    a, b = first
    c, d = second
    if (b > y) != (___):
        where = a + (y - b) * (c - a) / (___)
        if where > ___:
            crossings += 1
return crossings % 2 == ___
```

</details>

## 4. corner_weights

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Untuk setiap sudut, ganti sudut itu dengan titiknya dan hitung luasnya, lalu bagi dengan luas seluruhnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def area(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])
whole = area(a, b, c)
wa = area(point, b, c) / whole
wb = area(a, ___, c) / whole
wc = area(a, b, ___) / whole
return wa, wb, wc
```

</details>

## 5. combine

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Mulai dengan matriks yang tidak mengubah apa-apa. Untuk setiap gerakan: hasil baru = matriks gerakan ini @ hasil lama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
for step in steps:
    if step[0] == "move":
        one = [[1, 0, step[1]], [0, 1, ___], [0, 0, 1]]
    elif step[0] == "scale":
        one = [[step[1], 0, 0], [0, step[2], 0], [0, 0, 1]]
    else:
        angle = math.___(step[1])
        one = [[math.cos(angle), -math.sin(angle), 0], [___, math.cos(angle), 0], [0, 0, 1]]
    new = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            new[i][j] = sum(one[i][k] * ___ for k in range(3))
    result = ___
return result
```

</details>

## 6. cut_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Periksa dua arah (x dan y) dengan cara yang sama. Kalau bergerak ke arah positif, kamu masuk di 0 dan keluar di `size`; kalau ke arah negatif, sebaliknya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
first = 0
last = 1
for axis, size in ((0, width), (1, height)):
    move = end[axis] - start[axis]
    if move == 0:
        if start[axis] < 0 or start[axis] > ___:
            return None
        continue
    enter = (0 - start[axis]) / move
    leave = (___ - start[axis]) / move
    if move < 0:
        enter, leave = ___
    first = max(first, enter)
    last = min(last, ___)
if first >= last:
    return ___
dx = end[0] - start[0]
dy = end[1] - start[1]
return (start[0] + first * dx, start[1] + first * dy), (start[0] + ___ * dx, start[1] + last * dy)
```

</details>

## 7. hit_ball

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Hitung b dan c dari soal. Periksa dulu apakah angka di dalam akar negatif. Lalu coba solusi yang kecil, baru yang besar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
away = minus(origin, center)
b = dot(away, direction)
c = dot(away, away) - ___
under = b * b - ___
if under < 0:
    return ___
for t in (-b - math.sqrt(under), ___):
    if t > 0.0001:
        return t
return None
```

</details>

## 8. to_screen

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. zoom adalah berapa piksel ke samping untuk x = 1 pada jarak 1. `math.tan` memakai radian, dan hanya setengah sudutnya yang ada di setiap sisi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
x, y, z = point
if z <= 0:
    return None
zoom = width / 2 / math.tan(math.radians(___))
return width / 2 + zoom * x / ___, height / 2 ___ zoom * y / z
```

</details>

## 9. paint

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Untuk setiap piksel, lewati semua segitiga dan ingat yang terdekat. `a[:2]` adalah (x, y) dari sebuah sudut.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
picture = []
for y in range(height):
    row = ""
    for x in range(width):
        nearest = math.inf
        shown = "."
        for a, b, c, sign in triangles:
            wa, wb, wc = corner_weights((x + 0.5, ___), a[:2], b[:2], c[:2])
            if wa < 0 or wb < 0 or ___:
                continue
            z = wa * a[2] + wb * b[2] + ___
            if z < nearest:
                nearest = ___
                shown = sign
        row += ___
    picture.append(row)
return picture
```

</details>

## 10. trace

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9 dan 10. Ikuti lima langkah di soal, satu per satu. Uji dulu tanpa bayangan dan cermin: tes pertamanya hanya butuh langkah 1 sampai 4.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
nearest = None
for ball in balls:
    t = hit_ball(origin, direction, ball[0], ball[1])
    if t is not None and (nearest is None or t < ___):
        nearest = t
        first = ___
if nearest is None:
    return sky(direction)
center, radius, color, mirror = first
place = plus(origin, times(___, direction))
normal = unit(minus(place, ___))
to_light = unit(minus(light, place))
distance = math.dist(light, place)
power = max(0, dot(normal, ___))
for ball in balls:
    t = hit_ball(place, to_light, ball[0], ball[1])
    if t is not None and t < ___:
        power = ___
own = times(0.1 + 0.9 * power, color)
if mirror == 0 or bounces == 0:
    return own
mirrored = minus(direction, times(2 * dot(direction, normal), ___))
seen = trace(___, mirrored, balls, light, ___)
return plus(times(1 - mirror, own), times(mirror, seen))
```

</details>
