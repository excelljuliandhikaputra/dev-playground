# Hints: Topic 53 / Petunjuk: Topik 53

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Cetak hasil setiap langkah kecil untuk 3 baris data. Kebanyakan bug di topik ini terlihat begitu kamu melihat isi kolomnya.

## 1. to_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Bersihkan dulu: `str(text)`, huruf kecil, tanpa spasi, tanpa "rp". Cari satuannya di ujung ("juta", "jt", "ribu", "rb") dan ingat pengalinya. Setelah itu periksa dengan regular expression apakah sisanya benar-benar angka, sebelum memanggil `float`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
text = re.sub(r"\s", "", str(text)).lower().replace("rp", "")
times = 1
for unit, value in (("juta", 1000000), ("jt", 1000000), ("ribu", ___), ("rb", 1000)):
    if text.endswith(unit):
        text = text[: -len(unit)]
        times = ___
        break
if not re.fullmatch(r"-?\d[\d.]*(,\d+)?", text):
    return ___
return float(text.replace(".", ___).replace(",", ___)) * times
```

</details>

## 2. fix_typos

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Tulis fungsi kecil untuk SATU teks, lalu pakai `values.map(fix)`. Dict `right` menerjemahkan huruf kecil kembali ke ejaan yang benar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
right = {name.lower(): name for name in known}

def fix(text):
    if pd.isna(text):
        return ___
    found = difflib.get_close_matches(text.strip().___, list(right), n=1, cutoff=___)
    if not found:
        return np.nan
    return right[___]

return values.map(___)
```

</details>

## 3. to_long

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Tiga langkah: `melt`, buang yang kosong, urutkan berdasarkan key. `kind="stable"` menjaga urutan bulannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
long = table.melt(id_vars=___, var_name="month", value_name=___)
long = long.dropna(subset=___)
return long.sort_values(___, kind="stable").reset_index(drop=___)
```

</details>

## 4. read_dates

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Ubah dulu "17 Agustus 2026" menjadi "17/8/2026", sehingga hanya tersisa dua format. Lalu baca kolomnya dua kali, dan isi yang kosong dari hasil pertama dengan hasil kedua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def simple(text):
    text = str(text).strip().lower()
    match = re.fullmatch(r"(\d{1,2})\s+([a-z]{3})[a-z]*\s+(\d{4})", text)
    if match is None:
        return ___
    month = MONTHS.get(match[2], 0)
    return f"{match[1]}/{___}/{match[3]}"

text = values.map(simple)
first = pd.to_datetime(text, format="%Y-%m-%d", errors=___)
second = pd.to_datetime(text, format=___, errors="coerce")
return first.fillna(___)
```

</details>

## 5. split_orders

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Susun polanya dari tiga bagian: jumlah (boleh tidak ada), nama (`.*?`, sependek mungkin), ukuran (boleh tidak ada). Hasil `extract` masih teks, jadi ubah dua kolom menjadi angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
pattern = r"^\s*(?:(?P<amount>\d+)\s*x\s+)?(?P<item>.*?)\s*(?:\((?P<ml>\d+)\s*ml\))?\s*$"
parts = values.str.___
parts["amount"] = pd.to_numeric(parts["amount"]).fillna(___).astype(int)
parts["ml"] = ___.astype(float)
return parts
```

</details>

## 6. stack

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Untuk setiap cabang: rename, tambahkan kolom source, pilih kolom dengan `reindex`. Baru setelah itu `concat`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
columns = ["source", *dict.fromkeys(names.___)]
tables = []
for source, table in parts.items():
    table = table.rename(columns=___)
    table = table.assign(source=___)
    tables.append(table.reindex(columns=___))
return pd.concat(tables, ignore_index=___)
```

</details>

## 7. fill_by_group

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Dua kali `fillna`: pertama dengan median kelompoknya, lalu dengan median semuanya untuk yang masih kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = table.___
middle = table.groupby(group)[column].transform(___)
everybody = table[column].___
result[column] = table[column].fillna(middle).fillna(___)
return result
```

</details>

## 8. problems

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua loop: baris dari `iterrows()`, dan di dalamnya kolom dari `rules`. Periksa dulu apakah nilainya kosong. Setelah itu satu rangkaian `elif`, supaya satu sel hanya punya satu masalah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for index, row in table.iterrows():
    for column, rule in rules.items():
        value = row[column]
        if pd.isna(value):
            if rule.get("required"):
                result.append((index, column, ___))
        elif "low" in rule and value < ___:
            result.append((index, column, "too low"))
        elif "high" in rule and ___:
            result.append((index, column, "too high"))
        elif "allowed" in rule and value ___:
            result.append((index, column, "unknown"))
return result
```

</details>

## 9. one_per_person

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Buat Series `person` berisi kunci yang bersih. Urutkan barisnya berdasarkan jumlah nilai kosong, lalu `groupby(...).first()` mengerjakan sisanya. Terakhir, kembalikan urutan orangnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
person = table[key].map(lambda text: " ".join(text.___.split()))
missing = table.isna().sum(axis=___).to_numpy()
order = missing.argsort(kind="stable")
best = table.iloc[___].groupby(person.iloc[order].to_numpy(), sort=False).___
people = person.drop_duplicates()
return best.loc[___].reset_index(drop=True)[table.columns.tolist()]
```

</details>

## 10. read_export

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Baca dulu file sebagai teks biasa untuk mencari tiga hal: encoding, pemisah, dan nomor baris header. Baru setelah itu panggil `pd.read_csv`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
encoding = "utf-8-sig"
try:
    text = Path(path).read_text(encoding=encoding)
except ___:
    encoding = ___
    text = Path(path).read_text(encoding=encoding)

def find_header():
    for separator in (";", "\t", ","):
        for number, line in enumerate(text.split("\n")):
            if line.count(separator) >= ___:
                return separator, ___

separator, header = find_header()
table = pd.read_csv(path, sep=separator, skiprows=___, dtype=___, encoding=encoding)
table.columns = table.columns.str.___
table = table.dropna(how=___)
first = table.iloc[:, 0].fillna("").str.strip().str.lower()
return table[~first.str.startswith(___)].reset_index(drop=True)
```

</details>
