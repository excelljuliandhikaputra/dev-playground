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
return result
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
result = df.copy()
result["program"] = df["program"].map(lambda text: PROGRAM_NAMES[___])
return result
```

</details>

## 5. remove_impossible

<details><summary>Petunjuk 1: cara berpikir</summary>

`limits.items()` memberi (kolom, (terendah, tertinggi)). Perbandingan dengan NaN selalu False, jadi nilai yang hilang otomatis tetap hilang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = df.copy()
for column, (lowest, highest) in limits.items():
    wrong = (df[column] < lowest) | (___)
    result[column] = np.where(wrong, ___, df[column])
return result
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
result = df.copy()
result["grade"] = df["final_score"].map(___)
result["status"] = np.where(___, "PASS", "FAIL")
hours = df["study_hours"]
result["study_group"] = np.where(hours >= 14, "high", np.where(hours >= 8, ___, ___))
return result
```

</details>

## 9. group_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Kolom True/False: mean-nya adalah proporsi lulus. Kalikan 100 dan bulatkan setelah agregasi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
data = df.copy()
data["passed"] = data["status"] == "PASS"
result = data.groupby(column).agg(
    students=(___), average=(___), pass_rate=("passed", "mean")).reset_index()
result["average"] = result["average"].round(___)
result["pass_rate"] = (___).round(1)
return result.sort_values(___, ascending=___)
```

</details>

## 10. rank_habits

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat list tuple dengan `np.corrcoef(...)[0, 1]`, lalu urutkan dengan `key=lambda pair: abs(pair[1])` dan `reverse=True`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pairs = []
for habit in habits:
    r = np.corrcoef(df[___], df[___])[0, 1]
    pairs.append((habit, round(float(r), 2)))
return sorted(pairs, key=lambda pair: ___, reverse=___)
```

</details>

## 11. save_charts

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga blok yang mirip: subplots, gambar, judul dan label, savefig, close. Untuk grafik batang, simpan hanya kelompok yang ada di `averages.index`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
fig, ax = plt.subplots()
ax.hist(___, bins=10)
ax.set_title("Final scores")
ax.set_xlabel("Final score")
ax.set_ylabel("Students")
fig.savefig(folder / "output_scores.png")
plt.close(fig)

averages = df.groupby("study_group")["final_score"].mean()
groups = [group for group in ["low", "medium", "high"] if group in ___]
fig, ax = plt.subplots()
ax.bar(groups, [averages[___] for group in groups])
ax.set_title("Average score per study group")
ax.set_xlabel("Study group")
ax.set_ylabel("Average final score")
ax.set_ylim(0, 100)
fig.savefig(folder / ___)
plt.close(fig)

fig, ax = plt.subplots()
ax.scatter(___, ___)
ax.set_title("Study hours and final score")
ax.set_xlabel("Study hours per week")
ax.set_ylabel("Final score")
fig.savefig(folder / ___)
plt.close(fig)
return ["output_scores.png", "output_groups.png", "output_habits.png"]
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
pass_rate = (df["status"] == ___).mean() * 100
lines = [
    "# Study Habits Report",
    "",
    f"- Students: {___}",
    f"- Average score: {___:.1f}",
    f"- Pass rate: {___:.1f}%",
    f"- Best study group: {___}",
    f"- Strongest habit: {habit} (r = {___:.2f})",
]
text = "\n".join(___) + "\n"
with open(path, "w", encoding="utf-8") as file:
    file.write(___)
return text
```

</details>
