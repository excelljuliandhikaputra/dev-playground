# Hints: Topic 19 / Petunjuk: Topik 19

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kerjakan berurutan. Hampir semua soal hanya 1-5 baris; yang sulit adalah idenya. Kalau bingung, kembali ke bagian file basics yang disebut.

## 1. predict

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 1. Satu baris, NumPy mengerjakan semua x sekaligus.

</details>

## 2. mse

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 2. Selisih, kuadratkan, rata-ratakan, ubah ke float.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return float(((___ - ___) ** 2).mean())
```

</details>

## 3. slope_at

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3. `f` adalah fungsi, jadi panggil dengan `f(...)`. Perhatikan kurung di bagian penyebut.

</details>

## 4. walk_downhill

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 4, tapi setiap x disimpan. List-nya dimulai dengan `start`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
path = [start]
x = start
for step in range(steps):
    x = ___
    path.append(___)
return path
```

</details>

## 5. gradients

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 6. Hitung error sekali, pakai dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
error = predict(x, w, b) - ___
return float(2 * (___ * ___).mean()), float(2 * ___)
```

</details>

## 6. train_step

<details><summary>Petunjuk 1: cara berpikir</summary>

Ambil dw dan db dari `gradients()`. Jangan lupa: MINUS.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
dw, db = gradients(___)
return w - ___, b - ___
```

</details>

## 7. train

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 7. `w, b = train_step(...)` mengganti keduanya sekaligus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
w, b = 0.0, 0.0
losses = []
for epoch in range(epochs):
    w, b = train_step(___)
    losses.append(mse(real, predict(___)))
return w, b, losses
```

</details>

## 8. best_rate

<details><summary>Petunjuk 1: cara berpikir</summary>

`train(...)` mengembalikan tiga nilai; loss terakhir ada di `losses[-1]`. Pakai loop dengan "terbaik sejauh ini", atau `min()` dengan `key=`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best, best_loss = None, None
for rate in rates:
    w, b, losses = train(x, real, rate, epochs)
    if best is None or ___ < best_loss:
        best, best_loss = ___, ___
return best
```

</details>

## 9. train_many

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 8. Sama seperti Soal 7, tapi `w * x` menjadi `X @ weights` dan `error * x` menjadi `X.T @ error`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
weights = np.zeros(X.shape[1])
b = 0.0
for epoch in range(epochs):
    error = (X @ weights + b) - real
    weight_slopes = 2 * (___ @ ___) / len(X)
    b_slope = ___
    weights = ___
    b = ___
```

</details>

## 10. fit_and_predict

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 9. Simpan mean dan std milik X di variabel, lalu pakai keduanya untuk X maupun X_new.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
mean, std = X.mean(axis=0), X.std(axis=0)
weights, b = train_many((X - mean) / std, ___, ___, ___)
scaled_new = (X_new - ___) / ___
return np.round(scaled_new @ weights + b, 1)
```

</details>
