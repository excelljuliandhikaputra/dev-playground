# Hints: Topic 18 / Petunjuk: Topik 18

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. clean_column_names

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop nama kolom dengan list comprehension dan sambung tiga method string.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = df.copy()
result.columns = [name.___().___().replace(" ", "_") for name in df.columns]
```

</details>

## 2. overview

<details><summary>Petunjuk 1: cara berpikir</summary>

`df.isna().sum()` memberi satu angka per kolom; `.sum()` sekali lagi memberi satu angka untuk seluruh tabel. Ubah ke `int`.

</details>

## 3. remove_duplicates

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris: dua method yang disebut di soal, disambung.

</details>

## 4. clean_programs

<details><summary>Petunjuk 1: cara berpikir</summary>

Di dalam lambda: rapikan teksnya, lalu pakai sebagai key untuk PROGRAM_NAMES.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result["program"] = df["program"].map(lambda text: PROGRAM_NAMES[___])
```

</details>

## 5. remove_impossible

<details><summary>Petunjuk 1: cara berpikir</summary>

`limits.items()` memberi (kolom, (terendah, tertinggi)). Perbandingan dengan NaN selalu False, jadi nilai yang hilang otomatis tetap hilang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for column, (lowest, highest) in limits.items():
    wrong = (df[column] < lowest) | (___)
    result[column] = np.where(wrong, ___, df[column])
```

</details>

## 6. fill_with_median

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti `fill_missing` di Topik 15, dengan `.median()` dan tanpa pembulatan.

</details>

## 7. clean_data

<details><summary>Petunjuk 1: cara berpikir</summary>

Setiap langkah menerima hasil langkah sebelumnya. Nama kolom harus rapi dulu, karena langkah lain memakai nama itu. Nilai mustahil dibuang sebelum lubangnya diisi, karena kalau tidak, 180 ikut menentukan median.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = clean_column_names(raw)
result = ___(result)
result = ___(result)
result = remove_impossible(result, ___)
return fill_with_median(result, list(___))
```

</details>

## 8. add_result_columns

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua kolom pertama sama seperti Topik 15. Untuk tiga kelompok, taruh `np.where` kedua di bagian "kalau salah" milik yang pertama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
np.where(hours >= 14, "high", np.where(hours >= 8, ___, ___))
```

</details>

## 9. group_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Kolom True/False: mean-nya adalah proporsi lulus. Kalikan 100 dan bulatkan setelah agregasi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data["passed"] = data["status"] == "PASS"
result = data.groupby(column).agg(students=(___), average=(___), pass_rate=("passed", "mean")).reset_index()
```

</details>

## 10. rank_habits

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat list tuple dengan `np.corrcoef(...)[0, 1]`, lalu urutkan dengan `key=lambda pair: abs(pair[1])` dan `reverse=True`.

</details>

## 11. save_charts

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga blok yang mirip: subplots, gambar, judul dan label, savefig, close. Untuk grafik batang, simpan hanya kelompok yang ada di `averages.index`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
averages = df.groupby("study_group")["final_score"].mean()
groups = [group for group in ["low", "medium", "high"] if group in ___]
ax.bar(groups, [averages[___] for group in groups])
```

</details>

## 12. write_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat list berisi baris, sambung dengan `"\n".join(lines) + "\n"`, tulis ke file, lalu return teksnya. Item pertama `rank_habits` langsung bisa dibongkar menjadi dua variabel.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
habit, r = rank_habits(df, habits, "final_score")[0]
best = group_report(df, "study_group")["study_group"].iloc[0]
```

</details>
