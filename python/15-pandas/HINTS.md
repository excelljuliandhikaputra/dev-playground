# Hints: Topic 15 / Petunjuk: Topik 15

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. make_course_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat DataFrame dari dict, lalu tambahkan kolom ketiga dari kolom kedua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
df = pd.DataFrame({"course": ___, "credits": ___})
df["minutes"] = df[___] * 50
return df
```

</details>

## 2. course_summary

<details><summary>Petunjuk 1: cara berpikir</summary>

Ambil kolomnya sekali: `column = df[course]`. Jumlah yang hilang: `.isna().sum()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return round(float(column.mean()), 2), float(___), float(___), int(___)
```

</details>

## 3. filter_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua kondisi, masing-masing di dalam kurung, digabung dengan `&`. Setelah itu pilih kolom dengan kurung siku ganda.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = df[(df[course] >= ___) & (df["city"].isin(___))]
return rows[["name", "city", ___]]
```

</details>

## 4. top_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Buang nilai kosong hanya di kolom itu, urutkan dengan dua kunci, ambil n teratas. `ascending` boleh berupa list, satu untuk setiap kunci.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clean = df.dropna(subset=[___])
ranked = clean.sort_values([course, "name"], ascending=[___, ___])
return ranked[["name", course]].head(___)
```

</details>

## 5. fill_missing

<details><summary>Petunjuk 1: cara berpikir</summary>

`df[courses].mean()` memberi satu rata-rata per kolom, dan `fillna` memasangkannya ke kolom yang benar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = df.copy()
averages = df[courses].mean().round(2)
result[courses] = df[courses].fillna(___)
return result
```

</details>

## 6. add_average_and_status

<details><summary>Petunjuk 1: cara berpikir</summary>

`axis=1` berarti menghitung ke samping, satu hasil per mahasiswa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = df.copy()
result["average"] = df[courses].mean(axis=___).round(2)
result["status"] = np.where(___, "PASS", "FAIL")
return result
```

</details>

## 7. grade_points

<details><summary>Petunjuk 1: cara berpikir</summary>

Baca dari dalam: nilai -> huruf -> bobot.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return df[column].map(lambda score: GRADE_POINTS[___(score)])
```

</details>

## 8. city_summary

<details><summary>Petunjuk 1: cara berpikir</summary>

Named aggregation: `nama_kolom_baru=("kolom_asal", "fungsi")`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = df.groupby("city").agg(
    students=("name", "count"),
    average=(___, "mean"),
    best=(___, ___),
).reset_index()
result["average"] = result["average"].round(2)
return result
```

</details>

## 9. program_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Gabungkan alat dari Soal 6 dan 8. Buat kolom True/False `passed` sebelum groupby, lalu jumlahkan dengan "sum".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = add_average_and_status(grades_df, courses)
data = data.merge(students_df, on=___, how=___)
data["passed"] = data["average"] >= 65
result = data.groupby(___).agg(students=(___), average=(___), passed=("passed", "sum")).reset_index()
```

</details>

## 10. save_full_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan lima langkah di soal satu per satu, print `.head()` setelah setiap langkah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = add_average_and_status(grades_df, courses)
data = data.merge(students_df, on="student_id", how=___)
data["program"] = data["program"].fillna(___)
data["grade"] = data["average"].map(___)
data = data.sort_values(["average", "name"], ascending=[___, ___])
data[[___]].to_csv(path, index=False)
return pd.read_csv(path)
```

</details>
