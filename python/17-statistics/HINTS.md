# Hints: Topic 17 / Petunjuk: Topik 17

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. center

<details><summary>Petunjuk 1: cara berpikir</summary>

Ubah list menjadi `pd.Series`, lalu pakai `.mean()`, `.median()`, dan `.mode()`. `.mode()` memberi Series, jadi ambil item `[0]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
series = pd.Series(values)
return round(float(___), 2), round(float(___), 2), int(series.mode()[0])
```

</details>

## 2. spread

<details><summary>Petunjuk 1: cara berpikir</summary>

Ubah ke `np.array`. `std()` milik NumPy memakai ddof=0; untuk sampel tulis `std(ddof=1)`.

</details>

## 3. quartiles

<details><summary>Petunjuk 1: cara berpikir</summary>

`np.percentile` bisa memberi tiga angka sekaligus. Hitung IQR dari angka yang belum dibulatkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
q1, median, q3 = np.percentile(values, [___, ___, ___])
return round(float(q1), 2), round(float(median), 2), round(float(q3), 2), round(float(___), 2)
```

</details>

## 4. find_outliers

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dua batas, buat mask dengan `|` (atau), lalu ambil dan urutkan. Setiap kondisi di dalam kurung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = np.array(values)
q1, q3 = np.percentile(data, [25, 75])
iqr = ___
mask = (data < ___) | (data > ___)
return np.sort(data[mask]).tolist()
```

</details>

## 5. z_scores

<details><summary>Petunjuk 1: cara berpikir</summary>

Tangani std 0 paling awal dengan `if` dan `np.zeros(...)`. Sisanya satu rumus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = np.array(values)
if data.std() == 0:
    return np.zeros(___)
return np.round((___ - ___) / ___, 2)
```

</details>

## 6. min_max_columns

<details><summary>Petunjuk 1: cara berpikir</summary>

"Per kolom" berarti `axis=0`. Hasilnya satu angka per kolom, dan broadcasting mengerjakan sisanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lowest = table.min(axis=___)
highest = ___
return np.round((table - lowest) / (___), 2)
```

</details>

## 7. correlation_text

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dan bulatkan r dulu. Lalu if/elif: dua yang positif, dua yang negatif, dan sisanya. Untuk negatif, cek -0.7 sebelum -0.3.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
r = round(float(np.corrcoef(x, y)[0, 1]), 2)
if r >= 0.7:
    return r, "strong positive"
if r >= ___:
    return r, ___
if r <= ___:
    return r, ___
if r <= ___:
    return r, ___
return r, "no clear relation"
```

</details>

## 8. chance_of_total

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris = satu lemparan dua dadu. Jumlahkan ke samping (`axis=1`), bandingkan, lalu mean dari True/False.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rng = np.random.default_rng(seed)
dice = rng.integers(1, ___, size=(___, 2))
return round(float((dice.sum(axis=___) >= ___).mean()), 3)
```

</details>

## 9. strongest_feature

<details><summary>Petunjuk 1: cara berpikir</summary>

Ambil satu kolom dari tabel korelasi, buang label yang tidak ikut, cari label dengan nilai mutlak terbesar. Ambil r-nya dari Series asli supaya tandanya tetap.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
relation = df.corr(numeric_only=True)[target].drop([target] + ___)
name = relation.abs().___()
return name, round(float(relation[___]), 2)
```

</details>

## 10. compare_groups

<details><summary>Petunjuk 1: cara berpikir</summary>

Groupby dengan tiga agregasi, `reset_index()`, lalu `margin`. Hitung low dan high SEBELUM mean dibulatkan. Terakhir pilih kolom sesuai urutan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = df.groupby(group_column).agg(
    count=(value_column, "count"), mean=(___), std=(___)).reset_index()
margin = 1.96 * result["std"] / np.sqrt(___)
result["low"] = (___).round(2)
result["high"] = (___).round(2)
result["mean"] = result["mean"].round(2)
return result[[group_column, "count", "mean", ___]]
```

</details>
