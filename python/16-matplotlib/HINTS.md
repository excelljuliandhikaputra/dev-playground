# Hints: Topic 16 / Petunjuk: Topik 16

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Resep semua soal: `fig, ax = plt.subplots()`, gambar, beri keterangan, `return fig`.

## 1. line_chart

<details><summary>Petunjuk 1: cara berpikir</summary>

Lima baris sebelum `return`: subplots, plot, judul, label x, label y.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
fig, ax = plt.subplots()
ax.plot(___, ___, marker=___)
ax.set_title(___)
ax.set_xlabel(___)
ax.set_ylabel(___)
return ___
```

</details>

## 2. average_bars

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti Soal 1, tapi dengan `ax.bar`. Batas sumbu: `ax.set_ylim(bawah, atas)`.

</details>

## 3. compare_students

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop dict-nya dengan `.items()`; satu `ax.plot` per putaran. `ax.legend()` cukup sekali, setelah loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
fig, ax = plt.subplots()
for name, scores in ___.items():
    ax.plot(___, ___, label=___)
ax.legend()
return fig
```

</details>

## 4. score_histogram

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung rata-ratanya dulu dengan `np.mean(scores)` karena dipakai dua kali: untuk posisi garis dan untuk teks label.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
fig, ax = plt.subplots()
average = np.mean(scores)
ax.hist(scores, bins=___, edgecolor="white")
ax.axvline(___, color="black", label=f"Average: {___}")
ax.___
return fig
```

</details>

## 5. relation_chart

<details><summary>Petunjuk 1: cara berpikir</summary>

Ganti garis bawah dengan `.replace("_", " ")` (Topik 07). Simpan kedua label di variabel karena dipakai juga di judul.

</details>

## 6. ranking_chart

<details><summary>Petunjuk 1: cara berpikir</summary>

Urutkan namanya berdasarkan nilainya di dict, dari kecil ke besar. Lalu buat list nilai dengan urutan nama yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = sorted(averages_by_name, key=lambda name: ___)
values = [___ for name in names]
fig, ax = plt.subplots()
ax.barh(___, ___)
return fig
```

</details>

## 7. pass_fail_bars

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat list warna dengan list comprehension yang `if ... else`-nya di depan (Topik 12, Soal 2).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
colors = [___ if score >= passing else ___ for score in scores]
fig, ax = plt.subplots()
ax.bar(names, scores, color=___)
ax.axhline(___, color="black", linestyle="--")
return fig
```

</details>

## 8. group_boxes

<details><summary>Petunjuk 1: cara berpikir</summary>

Bagian 7 di file basics hampir sama. Buat dulu nama kelompok yang terurut, lalu satu kelompok nilai per nama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = sorted(df[group_column].unique())
groups = [df.loc[df[___] == name, ___] for name in names]
fig, ax = plt.subplots()
ax.boxplot(___, tick_labels=___)
ax.set_ylabel(___)
return fig
```

</details>

## 9. habits_dashboard

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan satu kotak dulu, simpan gambarnya, lihat, baru lanjut. `axes[baris, kolom]`. Rata-rata per program: `groupby("program")["final_score"].mean()`; nama programnya ada di `.index`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
axes[0, 0].hist(___, bins=10)
axes[0, 0].set_title("Final scores")
axes[0, 1].scatter(___, ___)
axes[0, 1].set_title("Study hours and final score")
axes[1, 0].scatter(___, ___)
axes[1, 0].set_title("Attendance and final score")
averages = df.groupby(___)[___].mean()
axes[1, 1].bar(averages.index, averages)
axes[1, 1].set_title("Average per program")
fig.suptitle(___)
fig.tight_layout()
return fig
```

</details>

## 10. save_program_charts

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop program yang terurut. Di setiap putaran: figure baru, gambar, buat nama file, simpan, tutup, catat namanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
files = []
for program in sorted(df["program"].unique()):
    fig, ax = plt.subplots()
    ax.hist(df.loc[df["program"] == ___, "final_score"], bins=10)
    ax.set_title(___)
    file_name = f"output_{program.lower().replace(' ', '_')}.png"
    fig.savefig(folder / ___)
    plt.close(___)
    files.append(___)
return files
```

</details>
