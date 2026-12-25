# Hints: Topic 20 / Petunjuk: Topik 20

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. make_xy

<details><summary>Petunjuk 1: cara berpikir</summary>

`features` sudah berupa list, jadi `df[features]` memberi tabel. Satu nama kolom memberi Series.

</details>

## 2. split_data

<details><summary>Petunjuk 1: cara berpikir</summary>

Hafalkan urutannya: X_train, X_test, y_train, y_test. Setelah itu susun dict-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=___, random_state=___)
return {"X_train": X_train, "X_test": ___, "y_train": ___, "y_test": ___}
```

</details>

## 3. train_linear

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga baris: buat, fit, return. Kembalikan modelnya, bukan prediksinya.

</details>

## 4. explain_model

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 5. `zip(features, model.coef_)` di dalam dict comprehension, lalu tambahkan key "intercept".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {name: round(float(weight), 2) for name, weight in zip(___, ___)}
result["intercept"] = ___
return result
```

</details>

## 5. evaluate

<details><summary>Petunjuk 1: cara berpikir</summary>

Prediksi sekali, lalu tiga metric. Urutan argumennya: kenyataan dulu, prediksi kemudian.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
prediction = model.predict(___)
rmse = np.sqrt(mean_squared_error(___, ___))
return {
    "mae": round(float(mean_absolute_error(y_test, prediction)), 2),
    "rmse": round(float(rmse), 2),
    "r2": round(float(___), 2),
}
```

</details>

## 6. improvement

<details><summary>Petunjuk 1: cara berpikir</summary>

Tebakan baseline: `np.full(berapa banyak, angka)`. Angkanya dari y_train, banyaknya dari y_test.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
guess = np.full(len(___), ___.mean())
baseline_mae = round(float(mean_absolute_error(y_test, ___)), 2)
model_mae = round(float(mean_absolute_error(y_test, ___)), 2)
return baseline_mae, model_mae, ___
```

</details>

## 7. depth_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop depths, latih tree baru di setiap putaran, append satu dict per baris, lalu `pd.DataFrame(rows)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for depth in depths:
    tree = DecisionTreeRegressor(max_depth=___, random_state=0)
    tree.fit(___, ___)
    rows.append({
        "depth": depth,
        "train_r2": round(tree.score(parts["X_train"], parts["y_train"]), 2),
        "test_r2": round(tree.score(___, ___), 2),
    })
return pd.DataFrame(rows)
```

</details>

## 8. scaled_weights

<details><summary>Petunjuk 1: cara berpikir</summary>

Latih pipeline, ambil bobot dari langkah terakhirnya, pasangkan dengan nama kolom, urutkan dengan `abs`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pipeline = make_pipeline(___, ___)
pipeline.fit(X, y)
pairs = [(name, round(float(weight), 2)) for name, weight in zip(X.columns, pipeline[-1].coef_)]
return sorted(pairs, key=lambda pair: ___, reverse=___)
```

</details>

## 9. compare_models

<details><summary>Petunjuk 1: cara berpikir</summary>

Mirip Soal 7: satu dict per model, lalu DataFrame dan `sort_values`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=___)
    rows.append({"model": ___, "mean_r2": ___, "std_r2": ___})
return pd.DataFrame(rows).sort_values(___, ascending=___)
```

</details>

## 10. what_if

<details><summary>Petunjuk 1: cara berpikir</summary>

Salin dict-nya di setiap putaran dengan `.copy()`. `pd.DataFrame([dict])` membuat tabel satu baris. Menjaga batas 0-100: `min(100, max(0, angka))`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for value in values:
    changed = student.copy()
    changed[___] = ___
    prediction = float(model.predict(pd.DataFrame([changed]))[0])
    result[value] = ___
return result
```

</details>
