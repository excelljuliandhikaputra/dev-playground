# Hints: Topic 70 / Petunjuk: Topik 70

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Gambar dulu di kertas: titik, garis, dan sudutnya. Soal 8 memakai rumus dari Soal 5, dan Soal 10 bisa memakai `fence` dari Soal 6. Soal lain berdiri sendiri.

## 1. distance

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1 dan 2. Ubah keempat angka ke radian dulu, baru pakai rumusnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lat1 = math.radians(a[0])
lon1 = math.radians(a[1])
lat2 = math.radians(___)
lon2 = math.radians(___)
h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(___) * math.sin((lon2 - lon1) / 2) ** 2
return 2 * ___ * math.asin(math.sqrt(h))
```

</details>

## 2. area

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Pasangkan setiap sudut dengan sudut berikutnya, jumlahkan, lalu ambil setengahnya tanpa tanda minus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for i in range(len(corners)):
    x1, y1 = corners[i]
    x2, y2 = corners[(i + 1) % ___]
    total += x1 * y2 - ___
return ___(total) / 2
```

</details>

## 3. tile

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Tulis kedua rumus dari soal, lalu batasi hasilnya di antara 0 dan jumlah gambar dikurangi 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = 2 ** zoom
column = int((lon + 180) / 360 * count)
row = int((1 - math.asinh(math.tan(math.___(lat))) / math.pi) / 2 * count)
column = max(0, min(column, ___))
row = max(___, min(row, count - 1))
return column, row
```

</details>

## 4. geohash

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Simpan batas bawah dan atas untuk longitude dan latitude. Bit ke-0, 2, 4, ... adalah longitude, sisanya latitude. Setelah 5 bit, tambahkan satu huruf.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lon_low, lon_high, lat_low, lat_high = -180, 180, -90, 90
text = ""
number = 0
for bit in range(length * 5):
    if bit % 2 == 0:
        middle = (lon_low + lon_high) / 2
        upper = lon >= ___
        if upper:
            lon_low = middle
        else:
            lon_high = ___
    else:
        middle = (lat_low + lat_high) / 2
        upper = ___ >= middle
        if upper:
            lat_low = middle
        else:
            lat_high = middle
    number = number * ___ + int(upper)
    if bit % 5 == 4:
        text += ALPHABET[___]
        number = 0
return text
```

</details>

## 5. nearest_spot

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Dua loop: setiap jalan, lalu setiap potongannya. Hitung bagiannya, batasi dari 0 sampai 1, dan simpan yang terdekat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = None
for name in roads:
    line = roads[name]
    for i in range(len(line) - ___):
        ax, ay = line[i]
        bx, by = line[i + 1]
        share = ((point[0] - ax) * (bx - ax) + (point[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
        share = max(0, min(___, share))
        spot = (ax + share * (bx - ax), ay + share * ___)
        meters = math.dist(point, spot)
        if best is None or meters < best[___]:
            best = (name, spot, meters)
return best
```

</details>

## 6. fence

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Buat fungsi `half` untuk satu arah, lalu panggil dua kali: dari kiri ke kanan, dan dari kanan ke kiri. Sudut terakhir setiap bagian adalah sudut pertama bagian berikutnya, jadi buang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def half(way):
    corners = []
    for c in way:
        while len(corners) >= 2:
            a = corners[-2]
            b = corners[-1]
            turn = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            if turn > ___:
                break
            corners.___()
        corners.append(c)
    return corners[:-1]
points = sorted(___(points))
if len(points) == 1:
    return points
return half(points) + half(points[___])
```

</details>

## 7. count_near

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kotak sebuah titik adalah (x // radius, y // radius). Lewati 9 kotak untuk setiap tempat, dan bandingkan kuadratnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
grid = {}
for x, y in shops:
    square = (x // radius, y // radius)
    grid.setdefault(square, []).append(___)
result = []
for x, y in places:
    count = 0
    for column in range(x // radius - 1, x // radius + ___):
        for row in range(y // radius - 1, y // radius + 2):
            for u, v in grid.get((column, row), ___):
                if (x - u) ** 2 + (y - v) ** 2 <= ___:
                    count += 1
    result.append(count)
return result
```

</details>

## 8. simplify

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Cari titik terjauh dari potongan lurus. Kalau jaraknya lebih dari `limit`, panggil `simplify` untuk kedua bagian. Titik potongnya ada di kedua hasil, jadi buang satu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ax, ay = track[0]
bx, by = track[-1]
length = (bx - ax) ** 2 + (by - ay) ** 2
farthest = 0
place = 0
for i in range(1, len(track) - 1):
    x, y = track[i]
    share = 0
    if length > 0:
        share = ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / length
        share = max(0, min(1, share))
    away = math.dist((x, y), (ax + share * (bx - ax), ay + share * (by - ay)))
    if away > ___:
        farthest = away
        place = i
if farthest <= ___:
    return [track[0], ___]
left = simplify(track[:place + 1], limit)
right = simplify(track[___:], limit)
return left[:-1] + ___
```

</details>

## 9. closest_two

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Fungsi dalam `solve` menerima list yang sudah terurut menurut x. Di lajur tengah, berhenti begitu selisih y sudah terlalu besar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def solve(part):
    if len(part) == 1:
        return math.inf
    middle = len(part) // 2
    border = part[middle][0]
    best = min(solve(part[:middle]), solve(part[___:]))
    strip = []
    for p in part:
        if abs(p[0] - border) < ___:
            strip.append(p)
    strip.sort(key=lambda p: ___)
    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if strip[j][1] - strip[i][1] >= best:
                ___
            best = min(best, math.dist(strip[i], strip[j]))
    return best
return solve(___(points))
```

</details>

## 10. best_tower

<details><summary>Petunjuk 1: cara berpikir</summary>

Cara dengan pagar: hanya sudut pagar yang bisa ada di tepi lingkaran. Coba semua pasangan (pusatnya di tengah keduanya) dan semua kelompok tiga (pusatnya sama jauh dari ketiganya), dan simpan yang jarak ke rumah terjauhnya paling kecil. Rumus pusat untuk tiga titik sudah ada di kerangka. Cara ini memakai `fence` dari Soal 6.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
corners = fence(houses)
centers = [corners[0]]
for a, b in itertools.combinations(corners, 2):
    centers.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / ___))
for a, b, c in itertools.combinations(corners, ___):
    ux, uy = b[0] - a[0], b[1] - a[1]
    vx, vy = c[0] - a[0], c[1] - a[1]
    turn = 2 * (ux * vy - uy * vx)
    x = (vy * (ux * ux + uy * uy) - uy * (vx * vx + vy * vy)) / turn
    y = (ux * (vx * vx + vy * vy) - vx * (ux * ux + uy * uy)) / turn
    centers.append((a[0] + x, a[1] + ___))
best = None
for x, y in centers:
    radius = 0
    for corner in corners:
        radius = max(radius, math.dist((x, y), ___))
        if best is not None and radius >= best[2]:
            break
    if best is None or radius < best[___]:
        best = (x, y, radius)
return best
```

</details>
