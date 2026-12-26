# Hints: Topic 74 / Petunjuk: Topik 74

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Soal 4 dan 8 dipakai oleh `--room`, jadi kerjakan keduanya dulu kalau kamu ingin melihat hasilnya.

## 1. to_unit

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Berapa bagian dari seluruh rentang? raw dibagi angka terbesar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
largest = 2 ** bits - ___
if raw == 0 or raw == ___:
    return None
return low + (high - ___) * raw / largest
```

</details>

## 2. count_presses

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Simpan dua hal: keadaan yang kamu percaya, dan sudah berapa kali berturut-turut kamu melihat angka yang lain.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
state = 0
seen = 0
presses = 0
for now in signal:
    if now == state:
        seen = ___
    else:
        seen += 1
    if seen == ___:
        state = now
        seen = 0
        if state == ___:
            presses += 1
return presses
```

</details>

## 3. battery_days

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Hitung rata-rata arusnya: jumlah (arus * detik) dibagi jumlah detik. Lalu jam, lalu hari.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
used = sleep * ___
seconds = pause
for current, duration in jobs:
    used += current * ___
    seconds += duration
average = used / ___
hours = ___ / average
return hours / 24
```

</details>

## 4. thermostat

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Hanya dua `if`: satu menyalakan, satu mematikan. Selain itu variabelnya tidak berubah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
on = ___
result = []
for temperature in temperatures:
    if temperature < ___:
        on = True
    if temperature > high:
        on = ___
    result.append(on)
return result
```

</details>

## 5. without_spikes

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Potong list-nya di sekitar posisi, urutkan, dan ambil tengahnya. Awal potongan tidak boleh negatif.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for i in range(len(values)):
    start = max(___, i - size)
    near = sorted(values[start:i + size + ___])
    middle = len(near) // 2
    if len(near) % 2 == 1:
        result.append(near[___])
    else:
        result.append((near[middle - 1] + near[middle]) / ___)
return result
```

</details>

## 6. matches

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Potong keduanya di "/". Jalan melalui polanya: "#" selesai, "+" cocok dengan apa saja, yang lain harus sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
wanted = pattern.split("/")
parts = topic.split("/")
for i in range(len(wanted)):
    if wanted[i] == "#":
        return ___
    if i >= len(parts):
        return ___
    if wanted[i] != "+" and wanted[i] != ___:
        return False
return len(wanted) == ___
```

</details>

## 7. believe

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Keempat langkah dari soal, dengan urutan yang sama. Langkah 2 sampai 4 hanya kalau ada pembacaan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
estimate = start
result = []
for reading in readings:
    doubt = doubt + ___
    if reading is not None:
        trust = doubt / (doubt + ___)
        estimate = estimate + trust * (reading - ___)
        doubt = doubt * (1 - ___)
    result.append((estimate, doubt))
return result
```

</details>

## 8. Pid

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Hitung total yang baru di variabel biasa. Simpan ke `self.total` hanya kalau power-nya ada di antara 0 dan 100.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, p, i, d):
    self.p = p
    self.i = i
    self.d = d
    self.total = 0
    self.last_error = ___

def control(self, target, value, seconds):
    error = target - ___
    total = self.total + error * seconds
    if self.last_error is None:
        change = 0
    else:
        change = (error - self.last_error) / ___
    self.last_error = ___
    power = self.p * error + self.i * total + self.d * change
    if power > 100:
        return ___
    if power < 0:
        return 0
    self.total = ___
    return power
```

</details>

## 9. find_steps

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Kumpulkan posisi puncaknya, urutkan dari yang tertinggi, dan tandai posisi di sekitar setiap langkah yang diambil sebagai terlarang. Set membuat pengecekannya cepat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
peaks = []
for i in range(1, len(values) - 1):
    if values[i] > limit and values[i] > values[i - 1] and values[i] >= values[___]:
        peaks.append(i)
peaks.sort(key=lambda i: ___)
taken = []
forbidden = set()
for i in peaks:
    if i in ___:
        continue
    taken.append(i)
    for j in range(i - gap + 1, i + ___):
        forbidden.add(j)
return ___
```

</details>

## 10. wake_up_times

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Urutkan menurut waktu paling lambat. Kalau waktu bangun terakhir sudah cocok untuk tugas ini, tidak perlu apa-apa. Kalau tidak, bangun selambat mungkin.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
times = []
for earliest, latest in sorted(jobs, key=lambda job: job[___]):
    if times and times[-1] >= ___:
        continue
    times.append(___)
return times
```

</details>
