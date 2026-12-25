# Hints: Topic 47 / Petunjuk: Topik 47

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kerjakan dulu satu contoh kecil dengan pensil. Untuk melihat bit sebuah angka saat mencari kesalahan, pakai `print(f"{angka:08b}")`.

## 1. to_binary

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Sisa pertama adalah digit terakhir, jadi digit baru ditaruh di DEPAN teksnya. Bagaimana dengan 0?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if number == 0:
    return "0"
digits = ""
while number > 0:
    digits = str(___) + ___
    number = ___
return digits
```

</details>

## 2. from_base

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Posisi huruf di `"0123456789abcdef"` adalah nilainya. Ubah dulu semuanya menjadi huruf kecil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for letter in text.___:
    value = "0123456789abcdef".index(letter)
    total = ___
return total
```

</details>

## 3. rights

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3: `number & 4` tidak nol kalau saklar 4 menyala.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
if number & 4:
    result.append("read")
if number & ___:
    result.append("write")
if ___:
    result.append("run")
return result
```

</details>

## 4. signed

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dulu seperti biasa dengan `from_base`. Kalau bit pertamanya 1, ia sudah dihitung sebagai +8 (untuk 4 bit), padahal harusnya -8. Selisihnya 16, yaitu 2 ** 4.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
value = from_base(bits, ___)
if bits[0] == ___:
    value -= 2 ** ___
return value
```

</details>

## 5. scramble

<details><summary>Petunjuk 1: cara berpikir</summary>

`enumerate` memberi posisinya. `posisi % len(key)` membuat key berulang dari awal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for place, byte in enumerate(data):
    result.append(byte ^ key[___])
return ___
```

</details>

## 6. squeeze

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan hasilnya sebagai list angka: jumlah, byte, jumlah, byte, ... Dua item terakhir adalah deretan yang sedang dihitung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for byte in data:
    if result and result[-1] == ___ and result[-2] < ___:
        result[-2] += ___
    else:
        result.append(1)
        result.append(___)
return bytes(result)
```

</details>

## 7. unsqueeze

<details><summary>Petunjuk 1: cara berpikir</summary>

Jalan dua langkah sekali. `bytes([97]) * 4` mengulang sebuah byte.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = b""
for place in range(0, len(data), ___):
    count = data[place]
    byte = data[___]
    result += bytes([byte]) * ___
return result
```

</details>

## 8. utf8

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. 110xxxxx berarti 192 + bit-nya, 1110xxxx berarti 224 + bit-nya, 11110xxx berarti 240 + bit-nya, dan 10xxxxxx berarti 128 + 6 bit. `code % 64` memberi 6 bit terakhir, `code // 64 % 64` 6 bit sebelumnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
code = ord(letter)
last = 128 + code % 64
if code < 128:
    return bytes([___])
if code < 2048:
    return bytes([192 + ___, last])
middle = 128 + code // 64 % 64
if code < 65536:
    return bytes([224 + ___, middle, last])
second = 128 + ___
return bytes([240 + code // 64 // 64 // 64, second, middle, last])
```

</details>

## 9. picture_file

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dulu semua barisnya (materi bagian 8, termasuk `-length % 4`), karena header butuh ukurannya. Kalau checker menyebut nomor byte, cocokkan dengan daftar header di soal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
body = b""
for row in ___:
    line = b""
    for red, green, blue in row:
        line += bytes([___])
    body += line + bytes(___)
header = b"BM"
for number in (54 + len(body), 0, 54, 40, ___, ___):
    header += number.to_bytes(4, "little")
for number in (1, 24):
    header += number.to_bytes(___, "little")
for number in (0, ___, 0, 0, 0, 0):
    header += number.to_bytes(4, "little")
return header + body
```

</details>

## 10. shortest_codes

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Sebuah kelompok cukup disimpan sebagai tuple (jumlah, teks berisi huruf-hurufnya). Kerjakan "aabc" dengan pensil dulu. Teks kosong dan teks dengan satu jenis huruf ditangani di awal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(set(text)) == 1:
    return {text[0]: "0"}
codes = {}
groups = []
for letter in set(text):
    codes[letter] = ""
    heapq.heappush(groups, (___, letter))
while len(groups) > ___:
    count_a, group_a = heapq.heappop(groups)
    count_b, group_b = ___
    for letter in group_a:
        codes[letter] = "0" + ___
    for letter in group_b:
        codes[letter] = "1" + codes[letter]
    heapq.heappush(groups, (___, ___))
return codes
```

</details>
