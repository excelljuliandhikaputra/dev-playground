# Hints: Topic 35 / Petunjuk: Topik 35

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Pakai data kecil dari `trees_basics.py` (6 baris) untuk mencoba setiap fungsi, dan hitung satu contoh di kertas. Setiap soal memakai soal-soal sebelumnya, jadi kerjakan berurutan.

## 1. gini

<details><summary>Petunjuk 1: cara berpikir</summary>

`np.unique(y, return_counts=True)` memberi jumlah setiap label. Bagi dengan `len(y)` untuk mendapat bagiannya. Tangani dulu array kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(y) == 0:
    return 0.0
labels, counts = np.unique(y, return_counts=True)
shares = counts / ___
return float(1 - (___).sum())
```

</details>

## 2. majority

<details><summary>Petunjuk 1: cara berpikir</summary>

Ambil label di posisi jumlah terbesar. `argmax` memberi posisi pertama kalau seri, dan labelnya sudah terurut.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
labels, counts = np.unique(y, return_counts=True)
return labels[___]
```

</details>

## 3. candidate_limits

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3: geser nilai yang berbeda satu posisi, jumlahkan dengan tetangganya, lalu bagi dua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
different = np.unique(values)
middles = (different[:-1] + ___) / 2
return middles.___
```

</details>

## 4. split_score

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dua kelompok dengan mask, lalu rata-rata berbobot seperti di basics bagian 4.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
left = y[___]
right = y[___]
total = len(left) * gini(left) + ___
return round(total / ___, 6)
```

</details>

## 5. best_split

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua loop, seperti mencari nilai terkecil. Pakai `<`, bukan `<=`, supaya yang pertama menang kalau seri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best, best_score = None, None
for column in columns:
    values = X[:, column]
    for limit in ___:
        score = split_score(values, y, limit)
        if best is None or ___:
            best = ___
            best_score = score
return best
```

</details>

## 6. predict_one

<details><summary>Petunjuk 1: cara berpikir</summary>

Selama kamu belum di daun, ganti `tree` dengan salah satu sisinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
while ___:
    if row[tree["column"]] <= ___:
        tree = tree["left"]
    else:
        tree = ___
return tree["guess"]
```

</details>

## 7. build_tree

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis dulu ketiga base case. Setelah itu, buat mask untuk sisi kiri, dan panggil `build_tree` dua kali: dengan `mask` dan dengan `~mask`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if depth == 0 or ___:
    return {"guess": majority(y)}
split = best_split(X, y, columns)
if split is None:
    return {"guess": ___}
column, limit = split
mask = X[:, column] <= limit
return {
    "column": column,
    "limit": limit,
    "left": build_tree(X[mask], y[mask], ___, columns),
    "right": build_tree(X[___], y[~mask], depth - 1, columns),
}
```

</details>

## 8. tree_text

<details><summary>Petunjuk 1: cara berpikir</summary>

Daun adalah base case. Untuk sebuah pertanyaan, buat dulu teks kedua sisinya dengan indent yang lebih panjang, lalu gabungkan empat bagian dengan `"\n".join(...)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if "guess" in tree:
    return indent + "-> " + str(tree["guess"])
name = names[tree["column"]]
limit = tree["limit"]
left = tree_text(tree["left"], names, ___)
right = tree_text(___, names, indent + "    ")
return "\n".join([f"{indent}{name} <= {limit}", left, ___, right])
```

</details>

## 9. build_forest

<details><summary>Petunjuk 1: cara berpikir</summary>

Urutan angka acaknya penting: dulu baris, lalu kolom, untuk setiap pohon. Buat `rng` satu kali saja, di luar loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rng = np.random.default_rng(seed)
k = int(np.sqrt(___))
forest = []
for number in range(trees):
    rows = rng.integers(0, len(X), len(X))
    columns = rng.choice(X.shape[1], size=___, replace=False)
    tree = build_tree(___, ___, depth, sorted(columns.tolist()))
    forest.append(tree)
return forest
```

</details>

## 10. forest_predict

<details><summary>Petunjuk 1: cara berpikir</summary>

Untuk setiap baris: kumpulkan tebakan semua pohon, jadikan array, lalu ambil `majority`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for row in X:
    votes = [___ for tree in forest]
    result.append(___)
return np.array(result)
```

</details>
