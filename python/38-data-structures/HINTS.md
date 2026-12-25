# Hints: Topic 38 / Petunjuk: Topik 38

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Gambar dulu di kertas: setiap node adalah kotak, setiap `next` adalah panah. Ubah gambarnya langkah demi langkah, baru tulis kodenya. Bingung melihat isi list-nya? Salin fungsi `show` dari materi bagian 3 dan print hasilnya.

## 1. to_list

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3 sama persis, hanya hasilnya list, bukan teks. Loop tidak berhenti? Baris terakhir di dalam loop harus memindahkan `node`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
values = []
node = ___
while node is not ___:
    values.append(___)
    node = ___
return values
```

</details>

## 2. add_front

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Node baru menunjuk ke head yang lama. Cukup satu baris, dan kasus kosong ikut benar dengan sendirinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return Node(___, ___)
```

</details>

## 3. get

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung nomor bucket dengan `bucket_number(key, len(table))`, lalu cari hanya di bucket itu. Setiap `pair` adalah `[key, value]`. Di mana `return None` ditulis: di dalam atau setelah loop?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
bucket = table[bucket_number(key, ___)]
for pair in bucket:
    if ___:
        return ___
return None
```

</details>

## 4. put

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai seperti `get`. Kalau key ditemukan, ubah `pair[1]` lalu berhenti dengan `return`. Kalau loop selesai tanpa menemukan, berarti key-nya baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
bucket = table[bucket_number(key, len(table))]
for pair in bucket:
    if pair[0] == key:
        ___ = value
        ___
bucket.append(___)
```

</details>

## 5. remove_value

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga kasus: list kosong, yang dihapus node pertama, dan yang dihapus node lain. Untuk kasus ketiga kamu harus berdiri di node SEBELUMNYA, jadi periksa `node.next.value`, bukan `node.value`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if head is None:
    return None
if head.value == value:
    return ___
node = head
while node.next is not None:
    if ___ == value:
        node.next = ___
        return head
    node = node.next
return ___
```

</details>

## 6. insert

<details><summary>Petunjuk 1: cara berpikir</summary>

Rekursif, seperti `contains` di materi bagian 7. Tree kosong: buat `TreeNode(value)`. Selain itu, sisipkan ke cabang kiri atau kanan, dan SIMPAN hasilnya kembali ke cabang itu. Jangan lupa mengembalikan tree-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if tree is None:
    return ___
if value < tree.value:
    tree.left = insert(___, value)
elif ___:
    tree.right = insert(tree.right, value)
return ___
```

</details>

## 7. in_order

<details><summary>Petunjuk 1: cara berpikir</summary>

Pola `total` di materi bagian 8, tapi dengan list: list kiri + list berisi satu nilai + list kanan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if tree is None:
    return ___
return in_order(tree.left) + ___ + ___
```

</details>

## 8. reachable

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10 sama persis. Tandai tetangga sebagai dikunjungi SAAT kamu memasukkannya ke daftar tunggu, supaya ia tidak masuk dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
visited = {start}
waiting = [___]
while waiting:
    name = waiting.pop()
    for neighbour in ___:
        if neighbour ___:
            visited.add(neighbour)
            waiting.append(___)
return visited
```

</details>

## 9. reverse

<details><summary>Petunjuk 1: cara berpikir</summary>

Kamu butuh tiga variabel: `done` (bagian yang sudah dibalik), `node` (yang sedang dikerjakan), dan `rest` (sisanya). Simpan `rest` DULU, karena setelah panahnya diputar kamu tidak bisa sampai ke sana lagi. Kerjakan 1 -> 2 -> 3 di kertas.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
done = None
node = head
while node is not None:
    rest = ___
    node.next = ___
    done = ___
    node = ___
return ___
```

</details>

## 10. cheapest_route

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11, diulang sampai heap kosong. Ambil tempat dengan total terkecil. Apakah itu tujuannya? Selesai. Sudah pernah diproses? Lewati dengan `continue`. Kalau belum, masukkan semua tetangganya dengan total yang baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
heap = [(0, start)]
finished = set()
while heap:
    minutes, place = heapq.heappop(heap)
    if place == goal:
        return ___
    if place in finished:
        ___
    finished.add(place)
    for neighbour, cost in roads[place].items():
        heapq.heappush(heap, (___, neighbour))
return ___
```

</details>
