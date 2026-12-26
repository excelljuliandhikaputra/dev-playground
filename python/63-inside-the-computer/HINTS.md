# Hints: Topic 63 / Petunjuk: Topik 63

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Setiap soal berdiri sendiri. Yang paling mudah: 1, 2, dan 4.

## 1. real_address

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. `divmod(address, size)` memberi page dan tempat di dalamnya. Tanyakan `in table`, karena frame 0 juga frame yang sah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
page, place = divmod(address, ___)
if page ___ table:
    return None
return table[page] * ___
```

</details>

## 2. read_file

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Ikuti rantainya sampai -1. Sebelum membaca sebuah blok, periksa dulu apakah nomornya sah dan belum pernah dilihat. `text[-2]` tidak error di Python, jadi periksa juga yang negatif.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
text = ""
seen = set()
number = first
while number != ___:
    if number in ___ or number < 0 or number >= ___:
        return None
    seen.add(number)
    text += ___
    number = ___
return text
```

</details>

## 3. rebuild

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. XOR-kan semua disk yang masih hidup, byte demi byte. Mulai dengan disk hidup yang pertama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
alive = [disk for disk in disks if disk is not ___]
result = alive[0]
for disk in alive[1:]:
    result = bytes(a ___ b for a, b in zip(result, disk))
return ___
```

</details>

## 4. fifo_loads

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Pakai list: yang baru masuk di belakang, yang keluar dari depan. Kalau page-nya sudah ada, jangan lakukan apa-apa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
memory = []
loads = 0
for page in pages:
    if page in memory:
        ___
    loads += 1
    if len(memory) == ___:
        memory.pop(___)
    memory.append(page)
return loads
```

</details>

## 5. fewest_loads

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Lihat sisa list mulai dari sekarang. `rest.index(old)` memberi seberapa lama lagi page itu dibutuhkan. Yang tidak ada di `rest` mendapat angka yang lebih besar dari semuanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
memory = []
loads = 0
for now, page in enumerate(pages):
    if page in memory:
        continue
    loads += 1
    if len(memory) == frames:
        rest = pages[___:]
        distances = {}
        for old in memory:
            distances[old] = rest.index(old) if old in rest else ___
        memory.remove(max(memory, key=___))
    memory.append(page)
return loads
```

</details>

## 6. disk_route

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Bagi menjadi dua list: yang di atas atau sama dengan start (urut naik), dan yang di bawah (urut turun).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
up = sorted(track for track in waiting if track ___ start)
down = sorted((track for track in waiting if track < start), reverse=___)
route = up + ___
moved = 0
here = start
for track in route:
    moved += abs(track - ___)
    here = ___
return route, moved
```

</details>

## 7. repair

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Hitung XOR dari nomor semua tempat yang berisi 1. Salin list-nya sebelum memperbaiki, dan ingat bahwa tempat 1 punya index 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
wrong = 0
for place in range(1, 8):
    if bits[place - 1] == 1:
        wrong = wrong ^ ___
fixed = list(bits)
if wrong != 0:
    fixed[wrong - 1] = 1 - fixed[___]
return [fixed[___], fixed[4], fixed[5], fixed[___]]
```

</details>

## 8. safe_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Ulangi: cari satu program yang bisa selesai, ambil kembali barangnya, hapus dari daftar tunggu. Kalau tidak ada yang bisa, kembalikan None.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free = list(free)
waiting = list(has)
order = []
while waiting:
    chosen = None
    for name in waiting:
        if all(want ___ there for want, there in zip(needs[name], free)):
            chosen = name
    if chosen is None:
        return ___
    free = [there + back for there, back in zip(free, ___)]
    waiting.remove(chosen)
    order.append(___)
return order
```

</details>

## 9. memory_places

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Simpan di dict `used`: nama -> (awal, akhir). Untuk "new", lewati potongan yang terpakai secara terurut dan lihat celah sebelum masing-masing. Akhir memori adalah potongan terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
used = {}
result = []
for action in actions:
    if action[0] == "free":
        del used[___]
        continue
    name, length = action[1], action[2]
    pieces = sorted(used.values()) + [(size, size)]
    place = 0
    found = None
    for begin, end in pieces:
        if begin - place >= ___:
            found = place
            break
        place = ___
    if found is not None:
        used[name] = (found, ___)
    result.append(___)
return result
```

</details>

## 10. recover

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Cari dulu job mana yang selesai. Lalu dua loop: maju untuk yang selesai, mundur untuk yang belum. `result.pop(key, None)` menghapus sebuah key dan tidak error kalau key-nya tidak ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = dict(disk)
done = set()
for entry in journal:
    if entry[0] == "done":
        done.add(___)
for entry in journal:
    if entry[0] == "write" and entry[1] in done:
        result[entry[2]] = ___
for entry in reversed(journal):
    if entry[0] == "write" and entry[1] ___ done:
        if entry[3] is None:
            result.pop(___, None)
        else:
            result[entry[2]] = ___
return result
```

</details>
