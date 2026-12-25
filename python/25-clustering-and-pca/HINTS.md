# Hints: Topic 25 / Petunjuk: Topik 25

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 1-4 membangun k-means dari nol, soal 5-10 memakai scikit-learn. Cetak `.shape` setiap kali kamu ragu.

## 1. distance

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 2. Selisih, kuadratkan, jumlahkan, akar, ubah ke float, bulatkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return round(float(np.sqrt(((___) ** 2).___)), 2)
```

</details>

## 2. nearest_center

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3. `points[:, None, :]` membuat setiap titik dikurangi semua pusat. Setelah `sum(axis=2)` bentuknya (titik, pusat); kolom mana yang terkecil di setiap baris? (Akar tidak perlu: urutannya sama.)

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
distances = ((points[:, None, :] - ___) ** 2).sum(axis=___)
return distances.___(axis=1)
```

</details>

## 3. move_centers

<details><summary>Petunjuk 1: cara berpikir</summary>

Untuk setiap nomor pusat: ambil titik-titiknya dengan mask, lalu rata-ratakan per kolom. Tidak ada titik? Pakai pusat yang lama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
new = []
for number in range(len(centers)):
    group = points[labels == ___]
    if len(group) > 0:
        new.append(group.mean(axis=___))
    else:
        new.append(___)
return np.array(new)
```

</details>

## 4. my_kmeans

<details><summary>Petunjuk 1: cara berpikir</summary>

Pakai dua fungsimu bergantian. Simpan pusat baru di variabel lain dulu, supaya bisa dibandingkan dengan yang lama. `break` menghentikan loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for step in range(max_steps):
    labels = nearest_center(___)
    new = move_centers(___)
    if np.allclose(___):
        break
    centers = ___
return labels, centers
```

</details>

## 5. cluster_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 4 dan 5. Urutannya: skala, salin tabelnya, latih KMeans, simpan label sebagai kolom.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
X = StandardScaler().fit_transform(___)
model = KMeans(n_clusters=___, n_init=10, random_state=0).fit(X)
result = df.copy()
result["cluster"] = model.___
return result
```

</details>

## 6. k_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 6. Pola yang sama seperti tabel perbandingan di Topik 20: list berisi dict, lalu `pd.DataFrame`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for k in ks:
    model = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    rows.append({
        "k": k,
        "inertia": round(model.___, 1),
        "silhouette": round(silhouette_score(X, ___), 2),
    })
return pd.DataFrame(rows)
```

</details>

## 7. describe_clusters

<details><summary>Petunjuk 1: cara berpikir</summary>

`groupby("cluster")` dipakai dua kali: `mean()` untuk kolom-kolomnya dan `count()` untuk jumlah barisnya. `reset_index()` mengubah "cluster" dari index menjadi kolom biasa. Terakhir: urutkan, lalu pilih urutan kolomnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
groups = df.groupby("cluster")
result = groups[columns].mean().round(1).reset_index()
result["customers"] = groups["cluster"].___.tolist()
result = result.sort_values(["customers", "cluster"], ascending=[___])
return result[["cluster", "customers"] + ___]
```

</details>

## 8. flatten

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 8. `explained_variance_ratio_` adalah array: jumlahkan, ubah ke float, bulatkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
X = StandardScaler().fit_transform(df[columns])
pca = PCA(n_components=___)
flat = pca.___(X)
return flat, round(float(pca.explained_variance_ratio_.___), 2)
```

</details>

## 9. components_needed

<details><summary>Petunjuk 1: cara berpikir</summary>

Jumlahkan bagiannya satu per satu sampai cukup. Hati-hati dengan `minimum` = 1.0: jumlah float bisa menjadi 0.9999999999, jadi beri sedikit kelonggaran.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pca = PCA().fit(StandardScaler().fit_transform(df[columns]))
total = 0
for number, share in enumerate(pca.explained_variance_ratio_, start=___):
    total += ___
    if total >= minimum - 0.000001:
        return ___
return len(columns)
```

</details>

## 10. assign_new

<details><summary>Petunjuk 1: cara berpikir</summary>

Kunci: scaler di-`fit` HANYA dengan df, lalu `transform` untuk keduanya. `model.predict` memberi cluster untuk pelanggan baru. Setelah itu ambil hanya pelanggan lama dari cluster yang sama, dan cari jarak terkecil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
scaler = StandardScaler().fit(df[columns])
X = scaler.transform(df[columns])
X_new = scaler.transform(___)
model = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
result = []
for row, label in zip(X_new, model.predict(___)):
    same = model.labels_ == ___
    distances = ((X[same] - ___) ** 2).sum(axis=1)
    result.append(int(df[same]["customer_id"].iloc[___]))
return result
```

</details>
