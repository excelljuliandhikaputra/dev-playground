# Hints: Topic 28 / Petunjuk: Topik 28

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Jalankan `images_basics.py` dulu, lalu ikuti urutan di `README.md`. Pakai `print(to_text(...))` untuk melihat apa yang dilakukan kodemu pada sebuah gambar.

## 1. prepare

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3, satu baris.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return images.reshape(___, ___) / ___
```

</details>

## 2. split_three

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 4. Potongan kedua memakai `X_rest` dan `y_rest`, juga di `stratify`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
X_train, X_rest, y_train, y_rest = train_test_split(X, y, test_size=___, random_state=seed, stratify=y)
X_check, X_test, y_check, y_test = train_test_split(X_rest, y_rest, test_size=___, random_state=seed, stratify=___)
return {"train": (X_train, y_train), "check": ___, "test": ___}
```

</details>

## 3. to_text

<details><summary>Petunjuk 1: cara berpikir</summary>

Ubah 64 angka kembali menjadi 8 x 8, lalu loop per baris dan per piksel. Cek 0.7 lebih dulu, baru 0.3. Gabungkan barisnya dengan `"\n".join(...)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lines = []
for line in row.reshape(SIZE, SIZE):
    text = ""
    for pixel in line:
        if pixel >= ___:
            text += "#"
        elif pixel >= ___:
            text += "+"
        else:
            text += ___
    lines.append(text)
return ___.join(lines)
```

</details>

## 4. average_images

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 5 menunjukkan angka 3. Lakukan untuk angka 0 sampai 9.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return np.array([X[y == ___].mean(axis=___) for digit in range(___)])
```

</details>

## 5. nearest_average

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama persis dengan `nearest_center` di Topik 25 soal 2: `X` adalah titiknya, `averages` pusatnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
distances = ((X[:, None, :] - ___) ** 2).sum(axis=___)
return distances.___
```

</details>

## 6. shift

<details><summary>Petunjuk 1: cara berpikir</summary>

Gambar 8 x 8 ditaruh di tengah kertas 10 x 10, jadi ada tepi kosong selebar 1 di semua sisi. Menggeser gambar ke KANAN sama dengan menggeser jendela potongnya ke KIRI. Tanpa geseran, jendelanya mulai di posisi 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
big = np.zeros((len(X), SIZE + 2, SIZE + 2))
big[:, 1:SIZE + 1, 1:SIZE + 1] = X.reshape(-1, SIZE, SIZE)
top = 1 - ___
left = 1 - ___
small = big[:, top:top + SIZE, ___]
return small.reshape(___)
```

</details>

## 7. augment

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis kelima geseran sebagai list tuple, dengan (0, 0) untuk yang asli. Labelnya tidak berubah: angka 3 yang digeser tetap angka 3.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
moves = [(0, 0), (-1, 0), (1, 0), ___, ___]
parts = [shift(X, down, right) for down, right in moves]
return np.vstack(parts), np.tile(___, ___)
```

</details>

## 8. compare_models

<details><summary>Petunjuk 1: cara berpikir</summary>

Pola yang sama seperti Topik 22. `(model.predict(X) == y).mean()` adalah akurasi. `train` adalah tuple, jadi buka dulu menjadi X dan y.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
X_train, y_train = train
X_check, y_check = check
X_moved = shift(X_check, ___)
rows = []
for name, model in models.items():
    model.fit(___)
    rows.append({
        "model": name,
        "check": round((model.predict(X_check) == y_check).mean(), 3),
        "moved": round((model.predict(___) == ___).mean(), 3),
    })
return pd.DataFrame(rows).sort_values(["check", "moved"], ascending=[False, False])
```

</details>

## 9. most_confused

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung pasangan (asli, tebakan) dengan dict, seperti `word_counts` di Topik 26. Key-nya tuple. Untuk urutannya: jumlah dari besar ke kecil (pakai minus), lalu angka asli, lalu tebakan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for digit, wrong in zip(real.tolist(), guess.tolist()):
    if digit != wrong:
        counts[(digit, wrong)] = counts.get((digit, wrong), 0) + ___
mistakes = [(pair[0], pair[1], count) for pair, count in counts.items()]
mistakes.sort(key=lambda mistake: (___, mistake[0], ___))
return mistakes[:n]
```

</details>

## 10. recognize

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 7. Satu gambar harus menjadi tabel satu baris: `reshape(1, -1)`. `argmax()` memberi nomor KOLOM; `model.classes_` memberi tahu angka mana yang ada di kolom itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
chances = model.predict_proba(row.reshape(1, -1))[0]
sure = float(chances.___)
if sure < minimum:
    digit = ___
else:
    digit = int(model.classes_[___])
return digit, round(sure, 2)
```

</details>

## 11. read_drawing

<details><summary>Petunjuk 1: cara berpikir</summary>

Baca file baris per baris (Topik 09) dan buang baris kosong. Lalu tiga pemeriksaan, masing-masing dengan `raise ValueError("...")` (Topik 22). `INK[character]` mengubah karakter menjadi angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
with open(path) as file:
    lines = [line.strip() for line in file if ___]
if len(lines) != ___:
    raise ValueError(f"The drawing needs {SIZE} lines, this one has {len(lines)}.")
pixels = []
for line in lines:
    if len(line) != SIZE:
        raise ValueError(f"This line doesn't have {SIZE} characters: {line}")
    for character in line:
        if character not in ___:
            raise ValueError(f"Use only . + #, not {character}")
        pixels.append(___)
return np.array(pixels)
```

</details>

## Menu main()

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis dulu loop `while True` dengan hanya menu 0, lalu tambahkan satu menu setiap kali. Simpan `model = None` SEBELUM loop; menu 3 dan 4 mengecek `if model is None`.

Untuk menu 2, pilih model berdasarkan tabel menu 1 (kolom "check" dan "moved"), bukan berdasarkan skor test. Bungkus `read_drawing` dengan `try` / `except (ValueError, FileNotFoundError) as error`.

</details>
