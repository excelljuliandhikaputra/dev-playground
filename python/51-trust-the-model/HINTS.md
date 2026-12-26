# Hints: Topic 51 / Petunjuk: Topik 51

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Tulis dulu dengan kalimat apa yang dihitung, untuk 4 atau 5 baris di kertas. Hampir semua soal di sini adalah "pilih baris yang tepat, lalu ambil rata-ratanya".

## 1. rank_quality

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Pisahkan peluang menjadi dua array: milik angka satu dan milik angka nol. Buat tabel semua selisihnya. Rata-rata dari True/False adalah proporsinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ones = chances[labels == 1]
zeros = chances[___]
difference = ones[:, None] - ___
points = (difference > 0) + 0.5 * (difference == ___)
return points.___
```

</details>

## 2. chance_error

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Orang yang selalu menyebut rata-rata berkata `labels.mean()` untuk setiap baris.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
error = ((chances - ___) ** 2).mean()
simple = ((___ - labels) ** 2).mean()
return error, 1 - ___
```

</details>

## 3. cheapest_threshold

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Mulai dari threshold tertinggi dan turun. Ganti yang terbaik hanya kalau yang baru LEBIH murah: dengan begitu, yang tertinggi menang kalau sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = None
for threshold in [___, *sorted(set(chances.tolist()), reverse=___)]:
    flagged = chances >= threshold
    missed = (labels[___] == 1).sum()
    alarms = (labels[___] == 0).sum()
    cost = missed * cost_missed + ___
    if best is None or cost ___ best[1]:
        best = (threshold, cost)
return best
```

</details>

## 4. calibration_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4 untuk nomor bagiannya. Setelah itu tinggal `groupby("part")` dengan tiga hasil. Bagian yang kosong tidak muncul dengan sendirinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
part = np.minimum((chances * bins).astype(int), ___)
table = pd.DataFrame({"part": part, "chance": chances, "label": labels})
result = table.groupby(___).agg(
    said=("chance", "mean"),
    happened=(___),
    count=("label", ___),
)
return result.reset_index(drop=___)
```

</details>

## 5. importance

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Hitung skor normalnya satu kali. Untuk setiap kolom dan setiap ulangan: buat salinan BARU dari tabel asli, acak satu kolom di salinan itu, hitung skornya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
normal = score(table, labels)
result = {}
for column in table.columns:
    scores = []
    for _ in range(repeats):
        broken = ___
        broken[column] = rng.permutation(___)
        scores.append(score(___, labels))
    result[column] = ___
return pd.Series(result).sort_values(ascending=___)
```

</details>

## 6. by_group

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Buat mask untuk kelompoknya, lalu gabungkan dengan `labels == 1` atau `labels == 0`. Periksa apakah ada barisnya sebelum mengambil rata-rata.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = {}
for group in sorted(set(groups.tolist())):
    here = groups == ___
    found = flagged[here & (labels == ___)]
    alarm = flagged[here & (labels == ___)]
    rows[group] = {
        "count": here.___,
        "flagged": flagged[___].mean(),
        "found": found.mean() if len(found) else np.nan,
        "alarm": ___,
    }
return pd.DataFrame.from_dict(rows, orient="index")
```

</details>

## 7. moved

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4 dan 8. Batasnya hanya dari `old`, lalu dipakai untuk keduanya. Untuk 4 bagian ada 3 batas: 1/4, 2/4, 3/4.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
borders = np.quantile(___, np.arange(1, bins) / bins)

def shares(values):
    part = np.searchsorted(borders, values, side=___)
    counts = np.bincount(part, minlength=___)
    return np.maximum(counts / ___, 0.001)

a, b = shares(old), shares(___)
return ((b - a) * np.log(___)).sum()
```

</details>

## 8. never_seen

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Buat dulu satu Series True/False per kolom: "ini aneh". Setelah itu kumpulkan nama kolomnya baris demi baris, dengan `.iloc[row]` karena index-nya bisa apa saja.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
strange = {}
for column in new.columns:
    known = history[column]
    if pd.api.types.is_numeric_dtype(known):
        strange[column] = ~new[column].between(known.min(), ___)
    else:
        strange[column] = ___new[column].isin(known.dropna())
result = []
for row in range(len(new)):
    result.append([column for column in new.columns if strange[column].___])
return result
```

</details>

## 9. repair_chances

<details><summary>Petunjuk 1: cara berpikir</summary>

Nomor bagian untuk data yang diketahui DAN untuk peluang baru, dengan rumus yang sama. Mulai dari salinan peluang baru, lalu ganti bagian demi bagian yang punya data.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
known = np.minimum((chances * bins).astype(int), bins - 1)
parts = np.minimum((___ * bins).astype(int), bins - 1)
result = new_chances.astype(float)
for part in range(bins):
    rows = labels[known == ___]
    if len(rows) > ___:
        result[___] = rows.mean()
return result
```

</details>

## 10. smallest_change

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Loop luar: berapa kolom yang diubah, mulai dari 0. Kumpulkan semua cara yang berhasil untuk jumlah itu. Kalau ada, ambil yang peluangnya terkecil dan selesai.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for amount in range(len(options) + ___):
    best = None
    for columns in itertools.combinations(options, ___):
        choices = [options[column] for column in columns]
        for values in itertools.product(*___):
            change = dict(zip(columns, values))
            chance = chance_of({**row, ___})
            if chance < limit and (best is None or chance < best[0]):
                best = (chance, change)
    if best is not None:
        return ___
return ___
```

</details>
