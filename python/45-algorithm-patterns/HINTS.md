# Hints: Topic 45 / Petunjuk: Topik 45

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Tulis dulu solusi yang lambat, walaupun checker nanti bilang "too slow". Setelah itu tanyakan: apa yang kuhitung berulang-ulang? Kerangka di bawah ini adalah versi cepatnya.

## 1. best_days

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2, dengan jumlah sebagai ganti huruf vokal. Hitung kelompok pertama dengan `sum`, lalu geser: satu hari masuk, satu hari keluar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if k > len(sales):
    return None
total = sum(___)
best = total
for place in range(k, len(sales)):
    total += sales[place]
    total -= ___
    best = max(best, ___)
return best
```

</details>

## 2. range_totals

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `last` ikut dihitung, jadi kamu butuh saldo SETELAH `last`. Coba di kertas dengan contoh dari soal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
totals = [___]
for number in numbers:
    totals.append(totals[-1] + ___)
answers = []
for first, last in questions:
    answers.append(totals[___] - totals[___])
return answers
```

</details>

## 3. longest_without_repeat

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan di dict di posisi mana setiap huruf terakhir muncul. Kalau huruf yang sama masih ada di dalam jendela, sisi kiri melompat ke tepat setelah posisi itu. Kalau posisi lamanya sudah di kiri jendela, tidak terjadi apa-apa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
last, start, best = {}, 0, ""
for place, letter in enumerate(text):
    if letter in last and last[letter] >= ___:
        start = ___
    last[letter] = ___
    if place - start + 1 > ___:
        best = text[___]
return best
```

</details>

## 4. most_meetings

<details><summary>Petunjuk 1: cara berpikir</summary>

Greedy. Rapat mana yang harus dipilih pertama: yang mulai paling awal, yang paling singkat, atau yang selesai paling awal? Cari contoh yang membantah dua di antaranya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count, free = 0, None
for start, end in sorted(meetings, key=lambda meeting: ___):
    if free is None or start ___:
        count += 1
        free = ___
return count
```

</details>

## 5. exact_orders

<details><summary>Petunjuk 1: cara berpikir</summary>

"Ambil atau lewati" dari materi bagian 6, dengan sisa uang sebagai tambahan. Berhenti kalau uangnya habis (ketemu!), minus, atau menunya habis.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names, found = list(menu), []

def choose(place, left, chosen):
    if left == ___:
        found.append(chosen)
        return
    if left < 0 or place == ___:
        return
    dish = names[place]
    choose(place + 1, ___, chosen + [dish])
    choose(place + 1, ___, chosen)

choose(0, ___, [])
return found
```

</details>

## 6. fewest_coins

<details><summary>Petunjuk 1: cara berpikir</summary>

Tabel: `best[total]` = jumlah koin paling sedikit untuk total itu, atau None. Untuk setiap total, coba setiap koin sebagai koin TERAKHIR: sebelum itu totalnya `total - coin`, dan jawabannya sudah ada di tabel.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = [___]
for total in range(1, amount + 1):
    ways = []
    for coin in coins:
        if coin <= total and best[total - coin] is not None:
            ways.append(best[___] + ___)
    best.append(min(ways, default=___))
return best[___]
```

</details>

## 7. best_plan

<details><summary>Petunjuk 1: cara berpikir</summary>

Tabel: `best[free]` = poin terbanyak dengan `free` jam. Untuk setiap tugas: lewati (nilainya tetap) atau kerjakan (poin + tabel dengan jam yang tersisa). Setiap tugas hanya sekali, jadi telusuri dari besar ke kecil (materi bagian 8, contoh kedua).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = [0] * (___)
for name, need, points in tasks:
    for free in range(hours, need - 1, ___):
        best[free] = max(best[free], best[___] + ___)
return best[hours]
```

</details>

## 8. edit_distance

<details><summary>Petunjuk 1: cara berpikir</summary>

Tabel dengan baris untuk huruf a dan kolom untuk huruf b (materi bagian 9). `steps[row][column]` = langkah untuk mengubah `row` huruf pertama a menjadi `column` huruf pertama b. Dari atas: buang satu huruf. Dari kiri: sisipkan satu. Dari diagonal: ganti, dan itu gratis kalau hurufnya sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
steps = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
for row in range(len(a) + 1):
    for column in range(len(b) + 1):
        if row == 0 or column == 0:
            steps[row][column] = ___
        else:
            change = 0 if a[row - 1] == ___ else ___
            steps[row][column] = min(steps[row - 1][column] + ___, steps[row][column - 1] + 1, steps[row - 1][column - 1] + ___)
return steps[len(a)][len(b)]
```

</details>

## 9. solve_sudoku

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti para ratu di materi bagian 6. Beri nomor 0 sampai 80 pada tempatnya: baris = nomor // 9, kolom = nomor % 9. Blok 3 x 3 dimulai di `row // 3 * 3`. Periksa angkanya SEBELUM menaruhnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
board = [list(row) for row in board]

def fits(row, column, number):
    top, left = row // 3 * 3, ___
    for i in range(9):
        if board[row][i] == number or board[___][column] == number:
            return False
        if board[top + i // 3][left + ___] == number:
            return False
    return True

def fill(place):
    if place == ___:
        return True
    row, column = place // 9, ___
    if board[row][column] != 0:
        return fill(___)
    for number in range(1, 10):
        if fits(row, column, number):
            board[row][column] = ___
            if fill(place + 1):
                return True
            board[row][column] = ___
    return ___

if fill(0):
    return board
return None
```

</details>

## 10. show_changes

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua bagian. Pertama tabel: `same[row][column]` = berapa baris yang bisa tetap, dari `row` baris pertama old dan `column` baris pertama new. Lalu jalan mundur dari sudutnya (materi bagian 9): diagonal kalau barisnya sama, selain itu ke arah angka yang lebih besar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
same = [[0] * (len(new) + 1) for _ in range(len(old) + 1)]
for row in range(1, len(old) + 1):
    for column in range(1, len(new) + 1):
        if old[row - 1] == new[column - 1]:
            same[row][column] = same[row - 1][column - 1] + ___
        else:
            same[row][column] = max(___, ___)
changes, row, column = [], len(old), len(new)
while row > 0 or column > 0:
    if row > 0 and column > 0 and old[row - 1] == new[column - 1]:
        row, column = row - 1, column - 1
        changes.append("  " + ___)
    elif column > 0 and (row == 0 or same[row][column - 1] >= same[row - 1][column]):
        column -= 1
        changes.append("+ " + ___)
    else:
        row -= 1
        changes.append("- " + ___)
return changes[___]
```

</details>
