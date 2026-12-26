# Hints: Topic 59 / Petunjuk: Topik 59

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 2 dan 9 memakai Soal 1. Soal 8 memakai Soal 6 dan 7, dan Soal 10 memakai keduanya juga. `X[test]` mengambil baris yang True, `X[~test]` baris sisanya.

## 1. make_folds

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Baris 0, 3, 6 punya sisa pembagian yang sama. Buat k list kosong, lalu masukkan setiap nomor baris ke list nomor `row % k`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
folds = [[] for _ in range(___)]
for row in range(rows):
    folds[___].append(row)
return folds
```

</details>

## 2. cross_error

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 1. Untuk setiap fold, buat array True/False `test`. Latih dengan `~test`, ukur dengan `test`. Simpan satu error per fold, lalu ambil rata-ratanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
errors = []
for fold in make_folds(len(y), k):
    test = np.isin(np.arange(len(y)), ___)
    model = fit(X[___], y[___])
    guess = predict(model, X[___])
    errors.append(((guess - y[test]) ** 2).___)
return float(np.mean(errors))
```

</details>

## 3. grid_search

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. `dict(zip(options, values))` membuat dict pengaturannya. Panggil `score` hanya sekali per kombinasi, dan simpan hasilnya di variabel.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = None
lowest = None
for values in itertools.product(*options.values()):
    settings = dict(zip(___, values))
    error = ___
    if lowest is None or error < ___:
        best = settings
        lowest = error
return best, lowest
```

</details>

## 4. fit_ridge

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Ikuti langkah di soalnya satu per satu. Jangan mengubah X: `X - center` membuat array baru. Untuk start: rata-rata y = center @ weights + start.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
center = X.mean(axis=___)
middle = y.mean()
moved = X - center
left = moved.T @ moved + ___ * np.eye(X.shape[1])
right = moved.T @ (y - middle)
weights = np.linalg.solve(___)
start = middle - ___
return weights, float(start)
```

</details>

## 5. stop_round

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Hitung berapa putaran sudah lewat sejak putaran terbaik: `number - best`. Periksa itu setelah setiap error, sebelum mengambil error berikutnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = 0
lowest = None
for number, error in enumerate(errors, start=1):
    if lowest is None or error < lowest:
        lowest = ___
        best = ___
    if number - best >= ___:
        break
return best
```

</details>

## 6. best_stump

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Dua loop: setiap kolom, lalu setiap limit. Hitung prediksi untuk semua baris dengan `np.where`, lalu error-nya. Pakai `.sum()` untuk semua baris bersama, bukan rata-rata per sisi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = None
lowest = None
for column in range(X.shape[1]):
    values = np.unique(X[:, column])
    for limit in (values[:-1] + values[1:]) / ___:
        yes = X[:, column] <= limit
        left = y[yes].mean()
        right = y[___].mean()
        guess = np.where(yes, ___)
        error = ((y - guess) ** 2).sum()
        if lowest is None or error < lowest:
            lowest = ___
            best = (column, float(limit), float(left), float(right))
return best
```

</details>

## 7. boost_predict

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Mulai dengan array yang semua isinya `start` (`np.full`), lalu tambahkan jawaban setiap stump dikalikan rate.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
start, rate, stumps = model
result = np.full(len(X), float(___))
for column, limit, left, right in stumps:
    answers = np.where(X[:, column] <= limit, ___)
    result = result + ___
return result
```

</details>

## 8. boost

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Di setiap putaran, `boost_predict` dengan semua stump sejauh ini memberimu prediksi sekarang. Stump baru belajar dari `y - prediksi`, bukan dari y.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
start = float(y.mean())
stumps = []
for number in range(rounds):
    now = boost_predict((start, rate, stumps), X)
    missing = ___
    stumps.append(best_stump(X, ___))
return start, rate, stumps
```

</details>

## 9. out_of_fold

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Mulai dengan array nol berbentuk (jumlah baris, jumlah model). Pembagiannya sama dengan Soal 2, tapi simpan prediksinya, bukan error-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = np.zeros((len(y), ___))
for fold in make_folds(len(y), k):
    test = np.isin(np.arange(len(y)), fold)
    for column in range(len(models)):
        fit, predict = models[column]
        model = fit(X[~test], y[~test])
        result[test, column] = ___
return result
```

</details>

## 10. boost_yes_no

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Kerangkanya sama dengan Soal 8. Yang baru: peluang dari skor, dan jawaban setiap sisi yang dihitung ulang dari `missing` dan `weight`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
share = y.mean()
start = float(np.log(share / (1 - share)))
stumps = []
for number in range(rounds):
    score = boost_predict((start, rate, stumps), X)
    chance = 1 / (1 + np.exp(___))
    missing = ___
    weight = chance * (1 - chance)
    column, limit, _, _ = best_stump(X, missing)
    yes = X[:, column] <= limit
    left = missing[yes].sum() / ___
    right = missing[~yes].sum() / ___
    stumps.append((column, limit, float(left), float(right)))
return start, rate, stumps
```

</details>
