# Hints: Topic 24 / Petunjuk: Topik 24

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Ambil kertas. Hampir semua algoritma di sini menjadi jelas kalau kamu mengerjakannya dengan tangan untuk 4-5 item, dan mencatat nilai setiap variabel per langkah.

## 1. first_position

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 2, tapi kamu butuh posisinya: `enumerate`. `return` di dalam loop langsung berhenti, jadi yang ditemukan pasti yang pertama. Di mana `return -1` harus ditulis: di dalam atau setelah loop?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for position, item in enumerate(items):
    if ___:
        return position
return ___
```

</details>

## 2. binary_search

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3 hampir sama, hanya hasilnya yang berbeda: posisi, bukan jumlah langkah. Loop tidak berhenti? Pastikan `low` dan `high` selalu melompati `middle`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
low, high = 0, ___
while low <= high:
    middle = ___
    value = items[middle]
    if value == target:
        return ___
    if value < target:
        low = ___
    else:
        high = ___
return -1
```

</details>

## 3. pair_with_sum

<details><summary>Petunjuk 1: cara berpikir</summary>

Untuk setiap angka, pasangannya sudah pasti: `total - number`. Apakah pasangan itu sudah pernah kamu lihat? Cek dulu, BARU simpan angka yang sekarang; kalau dibalik, sebuah angka bisa berpasangan dengan dirinya sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
seen = {}
for position, number in enumerate(numbers):
    if ___ in seen:
        return seen[___], position
    if number not in seen:
        seen[number] = ___
return None
```

</details>

## 4. is_balanced

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 5. Kurung buka: taruh di tumpukan. Kurung tutup: yang teratas harus pasangannya. Dua hal yang sering lupa: kurung tutup saat tumpukan kosong, dan kurung buka yang tersisa di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
partner = {")": "(", "]": "[", "}": "{"}
stack = []
for character in text:
    if character in "([{":
        stack.append(___)
    elif character in partner:
        if not stack or stack.pop() != ___:
            return ___
return ___
```

</details>

## 5. finish_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 6. Selama antrean belum kosong: ambil yang terdepan. Kalau halamannya cukup dicetak dalam satu giliran, ia selesai. Kalau tidak, ia kembali ke belakang dengan sisa halamannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
queue = deque(tasks)
done = []
while queue:
    name, pages = queue.popleft()
    if pages <= ___:
        done.append(___)
    else:
        queue.append((name, ___))
return done
```

</details>

## 6. selection_sort

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 7, di dalam fungsi dan dengan salinan. `result = items` BUKAN salinan: keduanya list yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = ___
for start in range(len(result)):
    smallest = start
    for position in range(___, len(result)):
        if result[position] < result[___]:
            smallest = position
    result[start], result[smallest] = ___
return result
```

</details>

## 7. folder_size

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 8, contoh `count_numbers`. Bedanya: datanya dict, jadi loop dengan `.values()`, dan yang ditambahkan adalah ukurannya. Folder kosong tidak butuh perlakuan khusus: loop-nya tidak jalan, jadi totalnya 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for content in folder.values():
    if isinstance(content, ___):
        total += ___
    else:
        total += ___
return total
```

</details>

## 8. merge

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 9 menunjukkan langkahnya. `i` adalah posisi di `left`, `j` posisi di `right`; hanya satu yang maju per langkah. Setelah loop, salah satu list masih punya sisa: `left[i:]` atau `right[j:]` (yang lain kosong).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
i, j = 0, 0
while i < len(left) and ___:
    if left[i] <= right[j]:
        result.append(left[i])
        i += 1
    else:
        result.append(___)
        ___
return result + ___ + ___
```

</details>

## 9. merge_sort

<details><summary>Petunjuk 1: cara berpikir</summary>

Percaya pada rekursinya: anggap `merge_sort()` SUDAH benar untuk list yang lebih pendek. Tugasmu tinggal: base case, potong, gabungkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(items) <= 1:
    return ___
middle = ___
left = merge_sort(___)
right = merge_sort(___)
return ___
```

</details>

## 10. shortest_path

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 10 dengan dua tambahan: cari dulu posisi S (dua loop dengan `enumerate`), dan berhenti saat tempat yang kamu ambil dari antrean adalah G. Kalau antreannya habis tanpa menemukan G, jawabannya -1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for row, line in enumerate(maze):
    for column, character in enumerate(line):
        if character == "S":
            start = ___
distance = {start: 0}
waiting = deque([start])
while waiting:
    row, column = waiting.popleft()
    if maze[row][column] == ___:
        return ___
    for row_change, column_change in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        place = (row + row_change, column + column_change)
        inside = 0 <= place[0] < len(maze) and 0 <= place[1] < ___
        if inside and maze[place[0]][place[1]] != "#" and place not in ___:
            distance[place] = ___
            waiting.append(___)
return ___
```

</details>
