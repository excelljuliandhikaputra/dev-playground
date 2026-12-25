# Hints: Topic 21 / Petunjuk: Topik 21

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. make_label

<details><summary>Petunjuk 1: cara berpikir</summary>

Perbandingan memberi True/False; `.astype(int)` mengubahnya menjadi 1/0.

</details>

## 2. split_balanced

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti Topik 20 Soal 2, ditambah `stratify=y`. Kembalikan empat nilai.

</details>

## 3. train_classifier

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3: `make_pipeline(...)`, fit, return.

</details>

## 4. accuracy_and_baseline

<details><summary>Petunjuk 1: cara berpikir</summary>

Akurasi = mean dari `(prediction == y_test)`. Untuk baseline, cari kelas tersering di y_train, lalu hitung proporsinya di y_test.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
accuracy = round(float((prediction == ___).mean()), 2)
common = y_train.mode()[0]
baseline = round(float((___ == common).mean()), 2)
return accuracy, baseline
```

</details>

## 5. count_outcomes

<details><summary>Petunjuk 1: cara berpikir</summary>

Huruf kedua adalah tebakan model (p = 1, n = 0), huruf pertama menyatakan tebakannya benar (t) atau salah (f). Jadi fp: ditebak 1, aslinya 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return {
    "tp": int(((real == 1) & (prediction == 1)).sum()),
    "fp": int(((real == ___) & (prediction == ___)).sum()),
    "fn": int(((real == ___) & (prediction == ___)).sum()),
    "tn": int(((real == ___) & (prediction == ___)).sum()),
}
```

</details>

## 6. quality

<details><summary>Petunjuk 1: cara berpikir</summary>

Rumusnya di basics bagian 7. Lindungi setiap pembagian dengan `x if c else y`. Bulatkan hanya di `return`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
tp, fp, fn = outcomes["tp"], outcomes["fp"], outcomes["fn"]
precision = tp / (tp + fp) if tp + fp > 0 else 0.0
recall = ___
f1 = ___ if precision + recall > 0 else 0.0
return round(precision, 2), round(recall, 2), round(f1, 2)
```

</details>

## 7. risk_list

<details><summary>Petunjuk 1: cara berpikir</summary>

Ambil kolom peluang kelas 1 dengan `[:, 1]`. Urutannya: tambah kolom, urutkan, ambil n, baru bulatkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = students[["student_id"]].copy()
result["risk"] = model.predict_proba(students[___])[:, ___]
result = result.sort_values(___, ascending=___).head(___)
result["risk"] = result["risk"].round(2)
return result
```

</details>

## 8. apply_threshold

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti Soal 1, dengan `>=`.

</details>

## 9. best_k

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan rata-rata setiap k. Pakai "terbaik sejauh ini" dengan `>` supaya k yang lebih dulu menang kalau seri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best, best_mean = None, None
for k in ks:
    model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
    mean = cross_val_score(model, ___, ___, cv=___).mean()
    if best is None or mean > best_mean:
        best, best_mean = ___
return best, round(float(___), 2)
```

</details>

## 10. choose_threshold

<details><summary>Petunjuk 1: cara berpikir</summary>

Untuk setiap threshold: buat tebakan, hitung hasilnya, ambil recall. Kumpulkan yang memenuhi syarat, lalu ambil yang terbesar. List kosong -> None.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
good = []
for threshold in thresholds:
    guess = apply_threshold(risk, threshold)
    precision, recall, f1 = quality(count_outcomes(real, ___))
    if ___:
        good.append(threshold)
return ___ if good else None
```

</details>
