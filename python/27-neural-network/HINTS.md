# Hints: Topic 27 / Petunjuk: Topik 27

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Error yang paling sering muncul di sini adalah soal bentuk (shape). Tulis bentuk setiap array sebagai komentar di samping barisnya sambil mengerjakan, lalu hapus setelah selesai.

## 1. relu

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3. `np.maximum` (bukan `np.max`) membandingkan item per item.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return np.maximum(___, ___)
```

</details>

## 2. sigmoid

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 1. `np.exp` bekerja untuk seluruh array sekaligus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return 1 / (1 + np.exp(___))
```

</details>

## 3. start_network

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 4. Urutan `rng.normal` penting: W1 dulu, baru W2, supaya angkanya sama dengan checker. Kolom W1 = jumlah hidden neuron = baris W2.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rng = np.random.default_rng(seed)
W1 = rng.normal(size=(inputs, ___))
W2 = rng.normal(size=(___, 1))
return {"W1": W1, "b1": np.zeros(___), "W2": W2, "b2": np.zeros(___)}
```

</details>

## 4. forward

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 5. Dua langkah yang sama: kali bobot, tambah bias, aktivasi. `[:, 0]` di akhir mengubah (baris, 1) menjadi (baris,).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
A1 = relu(X @ network["W1"] + ___)
p = sigmoid(___ @ network["W2"] + ___)[:, 0]
return A1, p
```

</details>

## 5. cross_entropy

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 6 dengan satu baris tambahan di awal: `np.clip`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
p = np.clip(p, 0.000001, ___)
return float(-np.mean(y * np.log(p) + (___) * np.log(___)))
```

</details>

## 6. backward

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 7, lima langkah. `[:, None]` mengubah (baris,) menjadi (baris, 1), supaya bisa dikalikan dengan `@`. Tanda `*` di langkah 4 adalah perkalian per item, bukan `@`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
A1, p = forward(X, network)
error = (p - y)[:, None] / ___
blame = (error @ network["W2"].T) * (___)
return {
    "W1": X.T @ ___,
    "b1": blame.sum(axis=0),
    "W2": ___ @ error,
    "b2": ___.sum(axis=0),
}
```

</details>

## 7. train

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 9. Dict comprehension membuat network yang benar-benar baru, jadi network yang kamu terima tidak berubah. Loss dihitung SETELAH langkahnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
losses = []
for epoch in range(epochs):
    slopes = backward(X, y, network)
    network = {name: network[name] - ___ for name in network}
    A1, p = forward(X, ___)
    losses.append(cross_entropy(___))
return network, losses
```

</details>

## 8. accuracy

<details><summary>Petunjuk 1: cara berpikir</summary>

`p >= 0.5` memberi True/False. Bandingkan dengan y, lalu rata-ratakan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
A1, p = forward(X, network)
return round(float(((p >= ___) == ___).mean()), 2)
```

</details>

## 9. measured_slopes

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 8, diulang untuk setiap posisi. Salin SEMUA array setiap kali (`part.copy()`), kalau tidak, perubahan kecilnya menumpuk.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = np.zeros(network[name].shape)
for position in np.ndindex(network[name].shape):
    losses = []
    for change in (h, ___):
        test = {key: part.copy() for key, part in network.items()}
        test[name][position] += ___
        A1, p = forward(X, ___)
        losses.append(cross_entropy(y, p))
    result[position] = (losses[0] - losses[1]) / ___
return result
```

</details>

## 10. best_hidden

<details><summary>Petunjuk 1: cara berpikir</summary>

Pola "terbaik sejauh ini". Mulai dari ukuran terkecil (`sorted`) dan pakai `>` (bukan `>=`), maka yang kecil menang kalau seri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
X, y = train_data
X_check, y_check = check_data
best, best_score = None, None
for size in ___:
    start = start_network(X.shape[1], ___, seed)
    network, losses = train(X, y, start, rate, epochs)
    score = accuracy(___, network)
    if best is None or score ___ best_score:
        best, best_score = ___
return best, best_score
```

</details>
