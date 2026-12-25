# Hints: Topic 41 / Petunjuk: Topik 41

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Cetak data kecil di setiap langkah: `print(sales.head(10))`. Kalau hasilmu terlihat aneh, hampir selalu tanggalnya yang tertukar, tidak urut, atau ada hari yang hilang.

## 1. to_sales

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua langkah: ubah kolom `date` menjadi tanggal sungguhan (materi bagian 1), lalu kelompokkan `portions` menurut tanggal itu (bagian 2). `groupby` sekaligus mengurutkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
dates = pd.to_datetime(df["date"], format=___)
return df["portions"].groupby(___).___
```

</details>

## 2. fill_days

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris, lihat materi bagian 4.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return sales.asfreq(___, fill_value=___)
```

</details>

## 3. per_month

<details><summary>Petunjuk 1: cara berpikir</summary>

`resample("MS")` memberi satu nilai per bulan, juga untuk bulan yang totalnya 0. Setelah itu buat dict-nya dengan comprehension, dan tulis tanggalnya dengan `strftime`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
months = sales.resample(___).sum()
return {day.strftime(___): int(total) for day, total in months.___}
```

</details>

## 4. weekday_averages

<details><summary>Petunjuk 1: cara berpikir</summary>

Kelompokkan menurut `sales.index.day_of_week` (0 sampai 6, jadi urutannya sudah benar), lalu ganti angkanya dengan nama. Kalau dikelompokkan menurut nama, urutannya menjadi alfabetis.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
means = sales.groupby(___).mean()
return {names[___]: round(float(mean), 1) for number, mean in means.items()}
```

</details>

## 5. smooth

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris, lihat materi bagian 6.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return sales.rolling(___).___
```

</details>

## 6. change_in_a_week

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dulu `before`: nilai seminggu sebelumnya, dengan `shift`. Lalu buat syarat yang hanya benar kalau `before` lebih dari 0. Perbandingan dengan NaN selalu False, jadi hari-hari pertama ikut hilang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
before = sales.shift(___)
usable = before > ___
change = (sales[usable] - before[usable]) / ___ * 100
return change.round(___)
```

</details>

## 7. split_by_time

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung dulu posisi batasnya: panjang data dikurangi `test_days`. Periksa batasnya sebelum memotong. Hati-hati dengan `iloc[-test_days:]`: untuk sisanya kamu tetap butuh batas yang sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
border = len(sales) - ___
if border < ___:
    raise ___("Not enough days for training.")
return sales.iloc[___], sales.iloc[___]
```

</details>

## 8. simple_forecasts

<details><summary>Petunjuk 1: cara berpikir</summary>

Tanggalnya: `date_range` mulai satu hari setelah `train.index[-1]`. Untuk "season", ambil 7 nilai terakhir sebagai list, lalu ulangi dengan `number % 7` (materi bagian 9).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
dates = pd.date_range(train.index[-1] + pd.Timedelta(days=___), periods=___)
week = train.iloc[___].tolist()
return pd.DataFrame({
    "last": train.iloc[___],
    "mean": ___,
    "season": [week[___] for number in range(days)],
}, index=___)
```

</details>

## 9. make_features

<details><summary>Petunjuk 1: cara berpikir</summary>

Setiap kolom satu baris. Yang berbahaya adalah "mean_7": `sales.rolling(7)` menyertakan hari ini, padahal itu jawabannya. Lihat materi bagian 10. Di akhir, buang baris yang belum lengkap.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
table = pd.DataFrame({
    "yesterday": sales.shift(___),
    "last_week": sales.shift(___),
    "mean_7": sales.___.rolling(7).mean(),
    "weekday": sales.index.___,
    "target": ___,
})
return table.___
```

</details>

## 10. backtest

<details><summary>Petunjuk 1: cara berpikir</summary>

Variabel `now` adalah jumlah hari yang sudah kamu ketahui. Ia mulai di `first` dan maju `days` setiap putaran, jadi `range` dengan tiga argumen cocok. Putaran terakhir yang boleh: `now + days` sama dengan `len(sales)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
errors = []
for now in range(first, len(sales) - days + ___, ___):
    guesses = np.array(forecast(sales.iloc[___], days))
    real = sales.iloc[___].to_numpy()
    errors.append(round(float(np.abs(___).mean()), 2))
return errors
```

</details>
