# Hints: Topic 42 / Petunjuk: Topik 42

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Pakai tabel kecil yang kamu buat sendiri (3 mahasiswa, 4 menu) dan hitung satu hasil di kertas. Kerjakan berurutan: soal 5 memakai soal 4, soal 6 memakai soal 3 dan 5, soal 7 memakai soal 6.

## 1. rating_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu perintah, lihat materi bagian 2.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return df.pivot_table(index=___, columns=___, values="rating", aggfunc=___)
```

</details>

## 2. popular

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung rata-rata semua menu, lalu saring dengan syarat pada `table.count()` (materi bagian 3). Untuk mengurutkan menurut dua hal, pakai key berupa tuple dengan tanda minus (bagian 7).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
means = table.mean()[table.count() >= ___]
return sorted(means.index, key=lambda dish: (___, ___))[:n]
```

</details>

## 3. center

<details><summary>Petunjuk 1: cara berpikir</summary>

Rata-rata per baris: `mean(axis=1)`. Lalu `sub` dengan `axis=0` (materi bagian 4).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return table.sub(table.mean(axis=___), axis=___)
```

</details>

## 4. similarity

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga langkah dari materi bagian 5: tentukan menu yang dinilai keduanya, ambil nilainya sebagai array, lalu hitung cosine. Periksa kedua kasus khusus sebelum membagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
both = a.notna() & ___
a, b = a[both].to_numpy(), ___
size = np.linalg.norm(a) * ___
if len(a) < ___ or size == ___:
    return 0.0
return float(___ / size)
```

</details>

## 5. neighbours

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop melalui `centered.index`, lewati mahasiswa itu sendiri, dan simpan hanya similarity di atas 0. Urutkan di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
found = []
for other in centered.index:
    if other != ___:
        value = similarity(centered.loc[student], ___)
        if value > ___:
            found.append((other, value))
return sorted(found, key=lambda pair: (___))
```

</details>

## 6. predict_rating

<details><summary>Petunjuk 1: cara berpikir</summary>

Saring dulu tetangga yang sudah menilai menu ini, BARU ambil n yang pertama. Kalau urutannya terbalik, kadang tidak ada yang tersisa. Rata-rata berbobotnya ada di materi bagian 6.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
centered = center(table)
chosen = []
for other, weight in neighbours(centered, student):
    if pd.notna(centered.loc[other, dish]):
        chosen.append((___, weight))
chosen = chosen[___]
guess = table.loc[student].___
if chosen:
    guess += sum(value * weight for value, weight in chosen) / ___
return float(min(___, max(___, guess)))
```

</details>

## 7. recommend

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dict: menu yang belum dinilai -> tebakan. Lalu urutkan seperti di materi bagian 7.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
row = table.loc[student]
guesses = {}
for dish in row.index[___]:
    guesses[dish] = ___
return sorted(guesses, key=lambda dish: (___, dish))[:how_many]
```

</details>

## 8. recommend_anyone

<details><summary>Petunjuk 1: cara berpikir</summary>

Periksa dulu apakah namanya ada di `table.index`, karena `table.loc` akan crash untuk nama yang tidak ada. Untuk yang populer, ambil SEMUA menu populer, buang yang sudah dicoba, baru potong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
tried = []
if student ___:
    tried = table.loc[student].___.index.tolist()
if len(tried) >= ___:
    return recommend(table, student, ___, how_many)
best = popular(table, ___, len(table.columns))
return [dish for dish in best if ___][:how_many]
```

</details>

## 9. hide_ratings

<details><summary>Petunjuk 1: cara berpikir</summary>

Potong permutasinya menjadi dua, urutkan kembali kedua bagian dengan `np.sort`, lalu ambil barisnya dengan `iloc`. Setelah itu, saring test dengan dua syarat `isin` (materi bagian 9).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
places = np.random.default_rng(seed).permutation(len(df))
border = ___
test = df.iloc[np.sort(places[___])]
train = df.iloc[np.sort(places[___])]
known = test["student"].isin(___) & test["dish"].isin(___)
return train, ___
```

</details>

## 10. learn_tastes

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10, dan polanya sama dengan training loop di Topik 19. Yang mudah salah: kedua tabel harus diubah bersamaan. Satu baris dengan koma memakai nilai lama di sisi kanan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rng = np.random.default_rng(seed)
students = rng.normal(0, 0.1, (R.shape[0], size))
dishes = rng.normal(0, 0.1, (___, size))
for step in range(steps):
    E = np.where(np.isnan(R), ___, students @ dishes.T - ___)
    students, dishes = students - rate * E @ ___, dishes - rate * ___ @ students
return students, dishes
```

</details>
