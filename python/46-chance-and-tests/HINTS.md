# Hints: Topic 46 / Petunjuk: Topik 46

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Untuk soal simulasi (4 sampai 6 dan 8 sampai 10) polanya selalu sama: ulangi berkali-kali, hitung berapa kali sesuatu terjadi, bagi dengan jumlah percobaan. Coba dulu dengan 5 percobaan dan `print` setiap langkahnya.

## 1. at_least

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Rumusnya untuk TEPAT i kali; jumlahkan untuk i = k sampai n, dengan n ikut dihitung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for i in range(k, ___):
    total += math.comb(n, i) * p ** ___ * (1 - p) ** ___
return total
```

</details>

## 2. after_alarm

<details><summary>Petunjuk 1: cara berpikir</summary>

Bayangkan 1000 file (materi bagian 3). Berapa yang bervirus dan berbunyi? Berapa yang bersih tapi berbunyi? Jawabannya: yang pertama dibagi semuanya yang berbunyi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
real = share * ___
wrong = (___) * false_alarm
return real / (___)
```

</details>

## 3. update

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4, dengan dict sebagai ganti array: kalikan, jumlahkan, bagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
new = {}
for name in beliefs:
    new[name] = beliefs[name] * ___
total = ___
return {name: value / ___ for name, value in new.items()}
```

</details>

## 4. same_birthday

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Ada hari kembar kalau set-nya lebih pendek dari jumlah orangnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = 0
for _ in range(tries):
    days = rng.integers(0, ___, ___).tolist()
    if len(set(days)) < ___:
        count += 1
return count / ___
```

</details>

## 5. bootstrap_interval

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6, dengan rata-rata sebagai ganti median. `rng.choice(values, ukuran)` sudah mengambil dengan pengulangan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
averages = []
for _ in range(repeats):
    sample = rng.choice(values, ___)
    averages.append(___)
low, high = np.percentile(averages, [___, ___])
return float(low), float(high)
```

</details>

## 6. chance_of_difference

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Setelah dikocok, `len(a)` angka pertama menjadi kelompok pertama, sisanya kelompok kedua. `abs` dipakai karena arahnya tidak penting.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
real = abs(np.mean(a) - np.mean(b)) - 0.000001
count = 0
for _ in range(repeats):
    mixed = rng.permutation(a + b)
    first, second = mixed[___], mixed[___]
    if abs(first.mean() - second.mean()) ___:
        count += 1
return count / ___
```

</details>

## 7. looks_real

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis rumus dari soalnya baris demi baris. Click rate halaman A adalah `clicks_a / n`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
both = (clicks_a + clicks_b) / ___
error = math.sqrt(both * ___ * 2 / n)
distance = abs(clicks_a / n - ___)
return distance > ___
```

</details>

## 8. how_often_found

<details><summary>Petunjuk 1: cara berpikir</summary>

`rng.binomial(n, p_a)` memainkan n pengunjung untuk halaman A sekaligus dan memberi jumlah kliknya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = 0
for _ in range(tries):
    clicks_a = rng.binomial(n, ___)
    clicks_b = rng.binomial(n, ___)
    if looks_real(clicks_a, clicks_b, ___):
        count += 1
return count / tries
```

</details>

## 9. peeking

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua loop: eksperimennya di luar, setiap kali memeriksa di dalam. Klik bertambah terus dan tidak kembali ke nol. Setelah berseru, `break`: setiap eksperimen dihitung paling banyak sekali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
count = 0
for _ in range(tries):
    clicks_a, clicks_b = 0, 0
    for look in range(1, ___):
        clicks_a += rng.binomial(___, p)
        clicks_b += rng.binomial(___, p)
        if looks_real(clicks_a, clicks_b, ___):
            count += 1
            ___
return count / tries
```

</details>

## 10. learn_while_showing

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan dua list: jumlah klik dan jumlah tampil tanpa klik per poster. `rng.random() < peluang` memainkan satu klik. `draws.index(max(draws))` memberi posisi angka terbesar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clicks = [0] * len(chances)
misses = [0] * len(chances)
for _ in range(visitors):
    draws = []
    for place in range(len(chances)):
        draws.append(rng.beta(1 + ___, 1 + ___))
    poster = ___
    if rng.random() < ___:
        clicks[poster] += 1
    else:
        ___ += 1
return [clicks[place] + ___ for place in range(len(chances))]
```

</details>
