# Hints: Topic 61 / Petunjuk: Topik 61

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 4 dan 5 memakai `rfft` dan `rfftfreq` seperti Soal 3. Soal lain berdiri sendiri.

## 1. tone

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. `np.arange(n)` memberi 0, 1, ..., n - 1. Bagi dengan rate, maka jadi waktu dalam detik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
length = round(___)
time = np.arange(length) / ___
return np.sin(2 * np.pi * ___)
```

</details>

## 2. loudness

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Potong sisanya, ubah menjadi tabel dengan satu baris per blok, lalu kuadrat, rata-rata per baris (`axis=1`), akar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
full = len(signal) // size * ___
blocks = signal[:full].reshape(___)
return np.sqrt((blocks ** 2).mean(axis=___))
```

</details>

## 3. strongest_tones

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. `np.argsort` mengurutkan tempatnya dari yang terlemah ke yang terkuat, jadi yang terkuat ada di akhir. Buang tempat 0 dulu dari keduanya dengan `[1:]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
strength = np.abs(np.fft.rfft(signal))[1:]
frequencies = np.fft.rfftfreq(len(signal), ___)[1:]
places = np.argsort(strength)[___:]
return sorted(frequencies[places].tolist())
```

</details>

## 4. remove_tones

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Gabungkan dua syarat dengan `&`, masing-masing di dalam kurung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
parts = np.fft.rfft(signal)
frequencies = np.fft.rfftfreq(len(signal), 1 / rate)
unwanted = (frequencies >= low) & (___)
parts[unwanted] = ___
return np.fft.irfft(parts, ___)
```

</details>

## 5. read_dial

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Blok tombol mulai di 0, 2 * size, 4 * size, ... Untuk setiap blok, buat dict: frekuensi -> kekuatan di tempat terdekat. Lalu cari tombol yang pasangan nadanya cocok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
frequencies = np.fft.rfftfreq(size, 1 / rate)
text = ""
for begin in range(0, len(signal), ___):
    block = signal[begin:begin + size]
    strength = np.abs(np.fft.rfft(block))
    heard = {}
    for wanted in (697, 770, 852, 941, 1209, 1336, 1477):
        place = np.abs(frequencies - wanted).___
        heard[wanted] = strength[place]
    low = max((697, 770, 852, 941), key=lambda tone: heard[tone])
    high = max(___, key=lambda tone: heard[tone])
    for key, pair in KEYS.items():
        if pair == ___:
            text += key
return text
```

</details>

## 6. more_contrast

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Ubah ke float dulu. Kurangi nilai terendah, bagi dengan jaraknya (sekarang 0 sampai 1), kali 255.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
values = picture.astype(___)
low = values.min()
high = values.max()
if low == high:
    return np.zeros(picture.shape, dtype=np.uint8)
stretched = (values - ___) / (___) * 255
return stretched.___.astype(np.uint8)
```

</details>

## 7. shrink

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Kerangka ini memakai dua loop. `picture[a:b, c:d].mean()` adalah rata-rata satu blok.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = picture.shape[0] // factor
columns = picture.shape[1] // ___
result = np.zeros((rows, columns))
for row in range(rows):
    for column in range(columns):
        top = row * factor
        left = ___
        result[row, column] = picture[top:top + factor, left:___].mean()
return result
```

</details>

## 8. best_limit

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. `np.unique` memberi nilai-nilai yang ada, terurut. Yang terakhir tidak bisa menjadi limit, karena tidak ada lagi yang terang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
values = picture.ravel()
best = None
highest = -1
for limit in np.unique(values)[:___]:
    dark = values[values <= limit]
    bright = values[___]
    score = len(dark) / len(values) * len(bright) / len(values) * (bright.mean() - dark.mean()) ** 2
    if score > ___:
        best = int(limit)
        highest = score
return best
```

</details>

## 9. find_things

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `todo` adalah set berisi semua tempat True yang belum dihitung. Ambil satu, lalu kumpulkan tetangganya di list yang terus bertambah. Hapus setiap tempat dari `todo` begitu ditemukan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows, columns = np.nonzero(mask)
todo = set(zip(rows.tolist(), columns.tolist()))
sizes = []
while todo:
    thing = [todo.pop()]
    for y, x in thing:
        for near in ((y - 1, x), (y + 1, x), (y, x - 1), ___):
            if near in todo:
                todo.___
                thing.append(___)
    sizes.append(___)
return sorted(sizes, reverse=True)
```

</details>

## 10. squeeze

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Buat dulu matriks C dengan dua loop. Lalu dua loop melewati semua blok dengan langkah 8.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
C = np.zeros((8, 8))
for k in range(8):
    for n in range(8):
        C[k, n] = math.cos(math.pi * (2 * n + 1) * k / 16) / 2
C[0] = C[0] / ___
result = np.zeros(picture.shape)
kept = 0
for row in range(0, picture.shape[0], ___):
    for column in range(0, picture.shape[1], 8):
        block = picture[row:row + 8, column:column + 8].astype(float) - ___
        parts = ___
        parts[np.abs(parts) < limit] = 0
        kept += np.count_nonzero(parts)
        result[row:row + 8, column:column + 8] = ___ + 128
return result, kept / ___
```

</details>
