# Hints: Topic 39 / Petunjuk: Topik 39

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Pola yang panjang tidak ditulis sekaligus. Mulai dari bagian pertama, jalankan, baru tambah bagian berikutnya. Kamu juga bisa menempel pola dan contoh teksnya di regex101.com (pilih "Python"): setiap bagian dijelaskan di sana.

## 1. is_student_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. SELURUH teks harus cocok, jadi `search` tidak cukup. Hasilnya match atau None, sedangkan yang diminta True atau False.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return re.___(r"\d___", text) is not None
```

</details>

## 2. find_dates

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3 dan 5. Tanpa kurung, `findall` memberi seluruh match. `\b` di kedua ujung menolak angka yang lebih panjang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return re.findall(r"\b\d{4}-___-______", text)
```

</details>

## 3. clean_phone

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua langkah `re.sub`. Pertama, semua yang bukan angka (`\D`) diganti teks kosong. Kedua, 62 diganti 0, tapi hanya di AWAL: tanda apa yang berarti awal teks?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
digits = re.sub(r"___", "", text)
return re.sub(r"___", "0", digits)
```

</details>

## 4. parse_log_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Empat pasang kurung, dipisah spasi: tanggal, jam, huruf besar satu atau lebih, lalu sisanya (`.+`). Periksa None dulu, baru bongkar `match.groups()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
match = re.fullmatch(r"(\d{4}-\d{2}-\d{2}) (___) (___) (.+)", line)
if match is ___:
    return None
date, time, level, message = ___
return {"date": date, "time": time, "level": level, "message": message}
```

</details>

## 5. count_levels

<details><summary>Petunjuk 1: cara berpikir</summary>

`log.splitlines()` memberi barisnya satu per satu. Hitung dengan pola `counts.get(key, 0) + 1`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for line in log.splitlines():
    parts = ___
    if parts is not None:
        level = parts[___]
        counts[level] = counts.get(level, ___) + 1
return counts
```

</details>

## 6. hide_emails

<details><summary>Petunjuk 1: cara berpikir</summary>

Cari: satu huruf (simpan dengan kurung), lalu nol atau lebih karakter nama, lalu `@`. Karakter nama: `[\w.+-]`. Bagian setelah `@` tidak perlu dicari, karena tidak berubah. Di teks pengganti, `\1` adalah huruf yang disimpan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
return re.sub(r"(\w)[\w.+-]___@", r"___***@", text)
```

</details>

## 7. new_name

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari teks tetapnya, `WhatsApp Image `, lalu tambah kurung untuk tanggal, jam, menit, detik, dan akhiran. Titik harus ditulis `\.`. Bagian ` (1)` boleh ada boleh tidak: taruh di dalam kurung dengan `?` di belakangnya, dan tulis kurung aslinya sebagai `\(` dan `\)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pattern = r"WhatsApp Image (\d{4}-\d{2}-\d{2}) at (\d{2})\.(\d{2})___(\d{2})( \(\d+\))___(\.\w+)"
match = re.fullmatch(pattern, ___)
if match is None:
    return None
date, hour, minute, second, copy_number, ending = match.groups()
return f"{date}_{hour}-{minute}-{___}{___}"
```

</details>

## 8. files_by_type

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9: metode apa yang juga masuk ke subfolder? Hasilnya juga berisi folder, jadi periksa `is_file()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for path in Path(folder).___("*"):
    if path.___:
        ending = path.suffix.___
        counts[ending] = counts.get(ending, 0) + 1
return counts
```

</details>

## 9. rename_plan

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan semua nama yang sudah terpakai di sebuah set: isi folder sekarang, ditambah setiap nama baru yang kamu rencanakan. Selama kandidatnya sudah terpakai, naikkan nomornya. `Path("a.jpeg").stem` adalah `a`, dan `.suffix` adalah `.jpeg`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = sorted(path.name for path in Path(folder).iterdir())
taken = ___
plan = []
for name in names:
    wanted = ___
    if wanted is None:
        continue
    candidate = wanted
    number = 2
    while candidate in ___:
        candidate = f"{Path(wanted).stem}_{number}{Path(wanted).suffix}"
        number += ___
    taken.add(___)
    plan.append((name, ___))
return plan
```

</details>

## 10. tidy

<details><summary>Petunjuk 1: cara berpikir</summary>

Pola `backup_plan` di materi bagian 10. Nama subfolder: akhiran dalam huruf kecil tanpa titiknya, atau "other" kalau kosong. Rencana selalu dibuat; hanya `mkdir` dan `rename` yang bergantung pada `really`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
plan = []
for path in sorted(Path(folder).iterdir()):
    if path.is_dir() or path.name.startswith(___):
        continue
    kind = path.suffix.lower()[1:]
    if kind == "":
        kind = ___
    target = Path(folder) / kind / ___
    if ___:
        continue
    plan.append((path.name, f"{kind}/{path.name}"))
    if ___:
        target.parent.mkdir(exist_ok=True)
        path.rename(___)
return plan
```

</details>
