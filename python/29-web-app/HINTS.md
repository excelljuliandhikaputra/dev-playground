# Hints: Topic 29 / Petunjuk: Topik 29

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua fungsi di sini bisa dites tanpa browser. Kalau bingung, `print()` hasilnya dan bandingkan dengan contoh di soal.

## 1. split_url

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 2. `urlsplit(url)` memberi `.path` dan `.query`. `parse_qs` memberi list per nama; kamu hanya butuh item pertamanya, jadi pakai dict comprehension.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
parts = urlsplit(url)
params = {}
for name, values in parse_qs(___).items():
    params[name] = ___
return ___, params
```

</details>

## 2. json_answer

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris: tuple berisi tiga hal. Jangan kembalikan dict-nya, tapi teks JSON-nya.

</details>

## 3. html_page

<details><summary>Petunjuk 1: cara berpikir</summary>

Escape judulnya sekali, simpan di variabel, lalu pakai dua kali. Susun 7 baris itu sebagai list dan sambung dengan `"\n".join(...)`. Di baris `<head>` ada tanda `"`, jadi pakai tanda `'` untuk f-string-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
safe = html.escape(___)
lines = [
    "<!DOCTYPE html>",
    "<html>",
    f'<head><meta charset="utf-8"><title>{___}</title></head>',
    "<body>",
    f"<h1>{___}</h1>",
    ___,
    "</body></html>",
]
return ___, "text/html", "\n".join(lines)
```

</details>

## 4. html_table

<details><summary>Petunjuk 1: cara berpikir</summary>

Tangani list kosong dulu. Judul kolom ada di `rows[0]`. `html.escape` hanya menerima teks, jadi ubah nilainya dengan `str()` lebih dulu. `"".join(...)` menyambung sel tanpa pemisah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if not rows:
    return "<p>No data.</p>"
header = "".join(f"<th>{html.escape(str(key))}</th>" for key in ___)
lines = ["<table>", f"<tr>{header}</tr>"]
for row in rows:
    cells = "".join(f"<td>{___}</td>" for value in ___)
    lines.append(f"<tr>{___}</tr>")
lines.append("</table>")
return "\n".join(lines)
```

</details>

## 5. read_json

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua pengecekan yang terpisah. `json.loads` di dalam `try`; error-nya sejenis ValueError. Setelah itu, periksa apakah hasilnya dict dengan `isinstance`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    data = json.loads(body)
except ___:
    raise ValueError("Body must be JSON.")
if not isinstance(data, ___):
    raise ValueError(___)
return data
```

</details>

## 6. check_student

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 8. Loop `limits`, bukan `data`. Setiap nama berakhir di salah satu dari empat hasil; `continue` langsung lanjut ke nama berikutnya. Tulis syaratnya sebagai "di DALAM batas": perbandingan dengan nan selalu False, jadi nan otomatis masuk ke bagian error.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clean, errors = {}, []
for name, (lowest, highest) in limits.items():
    if name not in ___:
        errors.append(f"{name} is missing.")
        continue
    try:
        value = float(___)
    except (___):
        errors.append(f"{name} must be a number.")
        continue
    if ___:
        clean[name] = value
    else:
        errors.append(f"{name} must be between {lowest} and {highest}.")
return ___
```

</details>

## 7. risk

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 11, tapi dengan beberapa fitur: mulai dari intercept, lalu tambahkan `z * weight` untuk setiap fitur di dalam loop. Sigmoid dihitung sekali saja, setelah loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = model["intercept"]
for name, weight in model["weight"].items():
    z = (student[name] - ___) / ___
    total += ___
return round(1 / (1 + math.exp(___)), 2)
```

</details>

## 8. find_route

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga kemungkinan, dari yang paling spesifik. Key di `routes` adalah tuple `(method, path)`. Untuk 405: kumpulkan semua path yang ada, tanpa melihat method-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if (method, path) in routes:
    return 200, ___
paths = [key[___] for key in routes]
if path in paths:
    return ___, None
return ___, None
```

</details>

## 9. app

<details><summary>Petunjuk 1: cara berpikir</summary>

Kerjakan satu halaman dulu, jalankan checker, lalu tambah halaman berikutnya. Potong URL-nya dengan `split_url`, saring mahasiswanya, tulis satu fungsi kecil per halaman, lalu serahkan pilihannya ke `find_route`. Fungsi di dalam fungsi boleh memakai variabel dari luarnya, misalnya `body` dan `students`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
path, params = split_url(url)
students = STUDENTS
if "program" in params:
    students = [row for row in STUDENTS if row["program"] == ___]

def home():
    return html_page("Student Risk", FORM)

def student_page():
    return html_page("Students", ___)

def student_api():
    return ___

def risk_api():
    try:
        data = read_json(body)
    except ValueError as error:
        return json_answer({"errors": [___]}, 400)
    clean, errors = check_student(data, LIMITS)
    if errors:
        return json_answer(___)
    chance = risk(clean, MODEL)
    return json_answer({"risk": chance, "level": ___})

routes = {("GET", "/"): home, ("GET", "/students"): student_page,
          ("GET", "/api/students"): student_api, (___): risk_api}
status, page = find_route(routes, method, path)
if status == 404:
    return json_answer({"errors": ["Not found."]}, 404)
if status == 405:
    return json_answer({"errors": ["Method not allowed."]}, ___)
return ___
```

</details>

## 10. ask

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 10. Kalau ada data, bungkus URL-nya dalam `Request` dengan data berupa bytes. Hati-hati: `if data:` salah untuk dict kosong, pakai `is not None`. Isi `HTTPError` dibaca dengan cara yang sama seperti jawaban biasa.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
request = url
if data is not None:
    request = Request(url, data=json.dumps(data).___)
try:
    with urlopen(___) as answer:
        return answer.status, json.loads(answer.read().decode("utf-8"))
except HTTPError as error:
    return ___, json.loads(___.decode("utf-8"))
```

</details>
