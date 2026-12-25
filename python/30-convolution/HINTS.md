# Hints: Topic 30 / Petunjuk: Topik 30

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Gambar kecil di kertas sangat membantu di modul ini. Tulis gambar 4 x 4 dan kernel 3 x 3, lalu geser kernel-nya dengan jari.

## 1. patch_score

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 2. Potong bagian gambar dengan slicing dua arah: baris `row` sampai `row + size`, begitu juga kolomnya. Lalu `*` dan `.sum()`. Ukurannya dari `len(kernel)`, bukan angka 3.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
size = len(kernel)
window = image[row:row + size, ___]
return float((window * ___).___)
```

</details>

## 2. output_size

<details><summary>Petunjuk 1: cara berpikir</summary>

Rumusnya ada di basics bagian 5. Yang mudah terlupa: kapan kernel tidak muat? Bandingkan ukuran gambar TERMASUK pinggirannya dengan kernel.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
full = size + ___
if full < ___:
    return 0
return (full - kernel) // ___ + 1
```

</details>

## 3. add_border

<details><summary>Petunjuk 1: cara berpikir</summary>

Ukuran barunya bertambah `2 * width` di kedua arah. Setelah membuat array nol, taruh gambarnya dengan slicing: mulai di `width`, sepanjang ukuran gambar aslinya. Jangan pakai `-width` sebagai ujung slice, karena itu gagal untuk width 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows, columns = image.shape
result = np.zeros((rows + 2 * width, ___))
result[width:width + rows, ___] = ___
return result
```

</details>

## 4. convolve

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dulu berapa posisi yang muat: `rows = image.shape[0] - len(kernel) + 1`. Lalu dua loop, dan `patch_score` untuk setiap posisi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = image.shape[0] - len(kernel) + 1
columns = ___
result = np.zeros((rows, columns))
for row in range(rows):
    for column in range(columns):
        result[row, column] = ___
return result
```

</details>

## 5. max_pool

<details><summary>Petunjuk 1: cara berpikir</summary>

Bloknya tidak tumpang tindih: blok nomor `row` mulai di `row * size`, bukan di `row`. Jumlah blok = ukuran `// size`, jadi sisa baris dan kolom otomatis diabaikan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows, columns = image.shape[0] // size, image.shape[1] // size
result = np.zeros((rows, columns))
for row in range(rows):
    for column in range(columns):
        top, left = row * size, ___
        block = image[top:top + size, ___]
        result[row, column] = ___
return result
```

</details>

## 6. feature_maps

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop semua kernel, panggil `convolve`, terapkan ReLU (`np.maximum(0, ...)`), kumpulkan di list, lalu ubah list-nya menjadi satu array dengan `np.array`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
maps = []
for kernel in kernels:
    scores = ___
    maps.append(np.maximum(0, ___))
return ___
```

</details>

## 7. softmax

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga langkah: kurangi dengan z terbesar, `np.exp`, lalu bagi dengan jumlahnya. Cek sendiri: jumlah hasilnya harus 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
powers = np.exp(z - ___)
return powers / ___
```

</details>

## 8. image_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu gambar menjadi satu baris. Untuk setiap gambar: buat semua map, kecilkan setiap map dengan `max_pool`, jadikan satu array, lalu `.ravel()` untuk meratakannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
table = []
for image in images:
    pooled = []
    for one_map in ___:
        pooled.append(___)
    table.append(np.array(pooled).___)
return np.array(table)
```

</details>

## 9. summary

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan `shape` di sebuah variabel dan perbarui di setiap layer: output satu layer adalah input layer berikutnya. Hitung jumlah bobot SEBELUM mengubah `shape`, karena rumusnya memakai bentuk input. `pool` dan `flatten` tidak punya bobot.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
shape = input_shape
result = []
for layer in layers:
    name = layer[0]
    weights = 0
    if name == "conv":
        number, size = layer[1], layer[2]
        weights = (size * size * ___ + 1) * number
        shape = (shape[0] - size + 1, shape[1] - size + 1, ___)
    elif name == "pool":
        shape = (shape[0] // layer[1], shape[1] // layer[1], ___)
    elif name == "flatten":
        shape = (___,)
    else:
        weights = (___) * layer[1]
        shape = (layer[1],)
    result.append((name, shape, weights))
return result
```

</details>

## 10. learn_kernel

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop training yang sama dengan Topik 19 dan 27: prediksi, error, kemiringan, geser. Prediksinya adalah `convolve` untuk setiap gambar, dijadikan satu array. Untuk kemiringan bobot (i, j), ambil piksel yang ditemui bobot itu: gambar yang digeser i ke bawah dan j ke kanan, seukuran feature map. Hitung SEMUA kemiringan dulu, baru ubah kernel-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
kernel = np.zeros((size, size))
rows, columns = targets.shape[1], targets.shape[2]
for epoch in range(epochs):
    predictions = np.array([convolve(image, kernel) for image in images])
    error = ___
    slopes = np.zeros((size, size))
    for i in range(size):
        for j in range(size):
            pixels = images[:, i:i + rows, ___]
            slopes[i, j] = 2 * np.mean(___)
    kernel = kernel - ___
return kernel
```

</details>
