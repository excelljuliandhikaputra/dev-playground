# Hints: Topic 82 / Petunjuk: Topik 82

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 4, 6, dan 9 memakai Soal 1. Soal lainnya berdiri sendiri.

## 1. month_length

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Urus Februari dulu, dengan ketiga aturan kabisatnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if month == 2:
    if year % 400 == 0:
        return 29
    if year % 100 == 0:
        return ___
    if year % 4 == 0:
        return ___
    return 28
if month in (4, 6, 9, ___):
    return 30
return 31
```

</details>

## 2. time_ago

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat list satuan dari yang terbesar. Yang pertama yang muat adalah jawabannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
units = [("year", 365 * 86400), ("month", 30 * 86400), ("week", 7 * 86400), ("day", 86400), ("hour", ___), ("minute", 60)]
for name, size in units:
    if seconds >= size:
        count = seconds // ___
        if count == 1:
            return f"1 {name} ago"
        return f"{count} {name}___ ago"
return ___
```

</details>

## 3. age

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Kurangi tahunnya, lalu kurangi satu kalau ulang tahunnya belum lewat.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
years = today.year - born.year
if (today.month, today.day) < (born.month, ___):
    years -= ___
return years
```

</details>

## 4. day_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Tahun-tahun sebelumnya, ditambah bulan-bulan sebelumnya, ditambah tanggalnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
before = year - 1
days = before * 365 + before // 4 - before // 100 + before // ___
for number in range(1, ___):
    days += month_length(year, number)
return days + ___
```

</details>

## 5. weton

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Hitung jaraknya dari 17 Agustus 1945, lalu `% 5`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
distance = (day - date(1945, 8, 17)).days
name = DAYS[day.weekday()]
market = MARKET_DAYS[distance % ___]
return f"{name} {___}"
```

</details>

## 6. add_months

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Nomor bulan tanpa celah, lalu `divmod`. Jangan lupa `+ 1` untuk bulannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
number = day.year * 12 + day.month - 1 + ___
year, month = divmod(number, 12)
month += ___
last = month_length(year, month)
return date(year, month, min(day.day, ___))
```

</details>

## 7. deadline

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Majukan satu hari dulu, baru periksa apakah hari itu dihitung.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
day = start
left = work_days
while left > 0:
    day = day + timedelta(days=___)
    if day.weekday() < ___ and day not in holidays:
        left -= 1
return day
```

</details>

## 8. same_moment

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. `fromisoformat`, `astimezone`, lalu `strftime`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
moment = datetime.fromisoformat(text)
result = {}
for place, hours in places.items():
    zone = timezone(timedelta(hours=___))
    there = moment.astimezone(___)
    result[place] = there.strftime("%Y-%m-%d ___")
return result
```

</details>

## 9. every_month

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Kumpulkan semua hari yang cocok di sebuah bulan, periksa panjang list-nya, lalu ambil yang diminta.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for month in range(1, 13):
    found = []
    for number in range(1, month_length(year, month) + ___):
        day = date(year, month, number)
        if day.weekday() == ___:
            found.append(day)
    if which == -1:
        result.append(found[___])
    elif len(found) >= which:
        result.append(found[which - ___])
return result
```

</details>

## 10. free_time

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7 dan 11. Ubah semua teks menjadi `datetime`, kumpulkan semua janji di satu list, urutkan, lalu cari celahnya. Tambahkan janji palsu di `end` supaya celah terakhir juga ketemu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
first = datetime.fromisoformat(start)
last = datetime.fromisoformat(end)
blocks = [(last, last)]
for appointments in busy.values():
    for begin, stop in appointments:
        blocks.append((datetime.fromisoformat(begin), datetime.fromisoformat(stop)))
blocks.sort()
result = []
taken = first
for begin, stop in blocks:
    begin = min(begin, ___)
    if begin - taken >= timedelta(minutes=___):
        one = taken.astimezone(first.tzinfo).isoformat(timespec="minutes")
        two = begin.astimezone(first.tzinfo).isoformat(timespec="minutes")
        result.append((one, ___))
    taken = max(taken, ___)
return result
```

</details>
