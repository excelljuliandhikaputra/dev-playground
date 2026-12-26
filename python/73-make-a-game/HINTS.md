# Hints: Topic 73 / Petunjuk: Topik 73

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Kerjakan Soal 1 sampai 6 dan 8 dulu, supaya gamenya (`--play`) bisa dimainkan. Untuk soal dengan gerakan, gambar kotaknya di kertas dan tulis angkanya.

## 1. updates

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Simpan sisa waktunya di satu variabel di luar loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
saved = 0
result = []
for passed in times:
    saved += ___
    count = saved // step
    saved = saved % ___
    result.append(min(count, ___))
return result
```

</details>

## 2. jump

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Tinggi = kecepatan rata-rata * waktu, dan rata-ratanya setengah dari kecepatan awal. Kecepatannya habis setelah `seconds` detik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
speed = ___ * height / seconds
gravity = speed / ___
return speed, gravity
```

</details>

## 3. overlap

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Tulis keempat kasus di mana keduanya tidak bertumpuk.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if a[0] + a[2] <= b[0]:
    return False
if b[0] + b[2] <= ___:
    return False
if a[1] + a[3] <= ___:
    return False
if b[1] + b[3] <= a[1]:
    return ___
return True
```

</details>

## 4. move

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Untuk setiap dinding yang tingginya bertumpuk dengan kotaknya: kalau ia ada di jalan, perpendek dx. Setelah itu lakukan hal yang sama untuk dy, dengan left yang baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left, top, width, height = box
sides = set()
side = None
for x, y, w, h in walls:
    if y < top + height and y + h > top:
        if dx > 0 and x >= left + width and x - (left + width) < dx:
            dx = x - (left + width)
            side = ___
        if dx < 0 and x + w <= left and x + w - left > dx:
            dx = x + w - left
            side = "left"
if side:
    sides.add(side)
left += ___
side = None
for x, y, w, h in walls:
    if x < left + width and x + w > ___:
        if dy > 0 and y >= top + height and y - (top + height) < dy:
            dy = y - (top + height)
            side = "bottom"
        if dy < 0 and y + h <= top and y + h - top > dy:
            dy = ___
            side = ___
if side:
    sides.add(side)
return (left, top + dy, width, height), sides
```

</details>

## 5. camera

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Tulis fungsi dalam untuk satu arah, lalu panggil dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def one(place, seen, whole):
    if whole < seen:
        return (whole - seen) / ___
    start = place - seen / 2
    if start < 0:
        return ___
    if start > whole - seen:
        return ___
    return start
return one(player[0], view[0], level[0]), one(player[1], view[1], ___)
```

</details>

## 6. read_walls

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Simpan kotak yang masih bisa bertambah tinggi di dict `growing`: (awal, akhir) -> baris pertama. Kalau baris berikutnya tidak punya potongan yang sama, kotaknya selesai.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
boxes = []
growing = {}
for r in range(len(rows) + 1):
    pieces = []
    if r < len(rows):
        row = rows[r] + "."
        start = None
        for c in range(len(row)):
            if row[c] == "#" and start is None:
                start = ___
            if row[c] != "#" and start is not None:
                pieces.append((start, ___))
                start = None
    for piece in list(growing):
        if piece not in pieces:
            first = growing.pop(piece)
            boxes.append((piece[0] * size, first * size, (piece[1] - piece[0]) * size, (r - ___) * size))
    for piece in pieces:
        if piece not in growing:
            growing[piece] = ___
return sorted(boxes, key=lambda box: (box[1], ___))
```

</details>

## 7. steps_to

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Semua tujuan masuk ke antrean di awal dengan angka 0. Setiap petak baru mendapat angka petak sebelumnya + 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for row in rows:
    result.append([None] * len(row))
waiting = []
for r, c in goals:
    result[r][c] = ___
    waiting.append((r, c))
for r, c in waiting:
    for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if y < 0 or x < 0 or y >= len(rows) or x >= len(rows[0]):
            continue
        if rows[y][x] == ___ or result[y][x] is not None:
            continue
        result[y][x] = result[r][c] + ___
        waiting.append(___)
return result
```

</details>

## 8. Guard

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Satu `if` untuk setiap state. Di setiap state, tanyakan dulu: apakah pemainnya terlihat?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, notice, patience):
    self.notice = notice
    self.patience = patience
    self.state = ___
    self.count = 0

def update(self, sees):
    if self.state == "walk":
        if sees:
            self.count += 1
        else:
            self.count = ___
        if self.count == self.notice:
            self.state = "chase"
    elif self.state == "chase":
        if not sees:
            self.state = "search"
            self.count = ___
    else:
        if sees:
            self.state = ___
        elif self.count == self.patience:
            self.state = "walk"
            self.count = ___
        else:
            self.count += 1
    return self.state
```

</details>

## 9. settle

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Kumpulkan dulu semua yang hilang di sebuah set. Setelah itu bangun setiap kolom dari awal, dan ubah kolomnya kembali menjadi baris.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
height = len(board)
width = len(board[0])
points = 0
turn = 1
while True:
    gone = set()
    for r in range(height):
        for c in range(width):
            candy = board[r][c]
            if candy == ".":
                continue
            if c + 2 < width and board[r][c + 1] == candy and board[r][c + 2] == candy:
                gone.update([(r, c), (r, c + 1), ___])
            if r + 2 < height and board[r + 1][c] == candy and board[r + 2][c] == candy:
                gone.update([(r, c), (r + 1, c), (r + 2, c)])
    if not gone:
        return ___
    points += len(gone) * ___
    turn += 1
    columns = []
    for c in range(width):
        text = ""
        for r in range(height):
            if (r, c) not in gone and board[r][c] != ".":
                text += ___
        columns.append(text.rjust(height, ___))
    board = ["".join(row) for row in zip(*columns)]
```

</details>

## 10. best_drop

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Tiga bagian: menilai sebuah papan, menjatuhkan piece di satu tempat, dan mencoba semua putaran dan tempat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
height = len(board)
width = len(board[0])
def badness(rows):
    total = 0
    for column in zip(*rows):
        text = "".join(column).lstrip(".")
        total += len(text) + 5 * text.count(___)
    return total
def fits(piece, down, left):
    for r in range(len(piece)):
        for c in range(len(piece[0])):
            if piece[r][c] == "#":
                if r + down >= height:
                    return ___
                if r + down >= 0 and board[r + down][c + left] == "#":
                    return False
    return True
best = None
for turn in range(___):
    piece = ["".join(row) for row in zip(*piece[::-1])]
    for left in range(width - len(piece[0]) + 1):
        down = -len(piece)
        while fits(piece, down + 1, left):
            down += ___
        if down < 0:
            continue
        rows = [list(row) for row in board]
        for r in range(len(piece)):
            for c in range(len(piece[0])):
                if piece[r][c] == "#":
                    rows[r + down][c + left] = ___
        rows = ["".join(row) for row in rows if ___ in row]
        while len(rows) < height:
            rows.insert(0, "." * width)
        if best is None or badness(rows) < badness(best):
            best = ___
return best
```

</details>
