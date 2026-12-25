# Hints: Topic 14 / Petunjuk: Topik 14

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kalau bingung, print dulu `.shape` dari array-mu. Sebagian besar error NumPy berasal dari bentuk yang tidak cocok.

## 1. describe

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga atribut, tanpa tanda kurung `()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return arr.shape, ___, ___
```

</details>

## 2. to_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Ikuti empat langkah di soal, satu baris per langkah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
parts = text.split(___)
numbers = np.array(parts).astype(___)
return numbers.reshape(-1, ___)
```

</details>

## 3. random_scores

<details><summary>Petunjuk 1: cara berpikir</summary>

Batas atas `integers` tidak ikut, jadi untuk sampai 100 tulis 101.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rng = np.random.default_rng(seed)
return rng.integers(50, ___, size=(___, ___))
```

</details>

## 4. split_features_label

<details><summary>Petunjuk 1: cara berpikir</summary>

Slicing 2D: `data[baris, kolom]`. `:` berarti semua, `-1` berarti yang terakhir, `:-1` berarti semua kecuali yang terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return data[:, ___], data[:, ___]
```

</details>

## 5. discounted_totals

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis rumusnya persis seperti di soal. NumPy mengerjakan semua barang sekaligus.

</details>

## 6. curve_scores

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan `scores + bonus` di variabel baru, lalu `np.where(kondisi, kalau benar, kalau salah)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = scores + bonus
return np.where(___ > 100, ___, ___)
```

</details>

## 7. course_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu hasil per KOLOM berarti `axis=0`: baris-barisnya "diremas" menjadi satu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return np.round(scores.mean(axis=___), 2), scores.max(axis=___), scores.___(axis=___)
```

</details>

## 8. exam_eligible

<details><summary>Petunjuk 1: cara berpikir</summary>

Rata-rata dari angka 1 dan 0 adalah proporsi hadir. Satu angka per mahasiswa (baris) berarti `axis=1`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
percentage = attendance.mean(axis=___) * 100
return names[___ >= ___]
```

</details>

## 9. class_gpa

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari tabel berisi nol, lalu naikkan bobotnya langkah demi langkah. Urutannya dari grade rendah ke tinggi, supaya yang lebih tinggi menimpa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
points = np.zeros(scores.shape)
points = np.where(scores >= 50, 1.0, points)
points = np.where(scores >= 65, ___, points)
# ... lanjutkan sampai 85
gpa = points @ credits / ___
return np.round(gpa, 2)
```

</details>

## 10. top_students

<details><summary>Petunjuk 1: cara berpikir</summary>

`np.argsort` memberi POSISI dari kecil ke besar, bukan nilainya. Balik, potong, lalu pakai sebagai index untuk `names`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
averages = scores.mean(axis=___)
order = np.argsort(averages)[::-1]
return names[order[:___]].tolist()
```

</details>
