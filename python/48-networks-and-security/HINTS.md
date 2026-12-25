# Hints: Topic 48 / Petunjuk: Topik 48

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 1 sampai 4 adalah hitungan yang sama dengan ujian jaringan komputer: kerjakan dulu satu contoh di kertas. Untuk soal 5 dan 6, tanyakan setiap kali: bagaimana kalau datanya baru datang setengah?

## 1. ip_to_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Sama seperti `from_base` di Topik 47, dengan basis 256.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
number = 0
for part in ip.split(___):
    number = number * ___ + ___
return number
```

</details>

## 2. same_network

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3: jaringan dengan `bits` bit punya `2 ** (32 - bits)` alamat. Dua alamat bertetangga kalau bloknya sama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
size = 2 ** ___
block_a = ip_to_number(ip_a) ___
block_b = ip_to_number(ip_b) // size
return ___
```

</details>

## 3. network_facts

<details><summary>Petunjuk 1: cara berpikir</summary>

Blok kali ukurannya adalah alamat pertama. Alamat terakhir adalah alamat pertama + ukuran - 1. `to_bytes(4, "big")` memberi 4 angka untuk dijadikan teks lagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ip, bits = text.split("/")
size = 2 ** (32 - ___)
first = ip_to_number(ip) // size * ___
last = first + ___
first_text = ".".join([str(byte) for byte in first.to_bytes(4, "big")])
last_text = ".".join([str(byte) for byte in ___.to_bytes(4, "big")])
return {"network": first_text, "broadcast": last_text, "hosts": ___}
```

</details>

## 4. best_route

<details><summary>Petunjuk 1: cara berpikir</summary>

Mencari maksimum dengan syarat: ingat jumlah bit terbaik sejauh ini. Mulai dari -1, karena rute dengan 0 bit juga sah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = -1
target = None
for network, where in routes:
    start, bits = network.split("/")
    bits = int(bits)
    if same_network(start, ___, bits) and bits > ___:
        best = ___
        target = ___
return target
```

</details>

## 5. LineReader

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Sisa yang belum lengkap harus bertahan sampai panggilan berikutnya, jadi simpan di `self`. Decode setelah dipotong, bukan sebelumnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self):
    self.rest = ___

def feed(self, data):
    parts = (___).split(b"\n")
    self.rest = ___
    lines = []
    for part in ___:
        lines.append(part.removesuffix(b"\r").___)
    return lines
```

</details>

## 6. parse_request

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Potong dulu di baris kosong. Kalau baris kosongnya belum ada, atau body-nya lebih pendek dari Content-Length, jawabannya None.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
head, end, body = data.partition(___)
if end == b"":
    return ___
lines = head.decode("utf-8").split("\r\n")
method, path, version = ___.split(" ")
headers = {}
for line in lines[1:]:
    name, value = line.split(":", ___)
    headers[name.___] = value.strip()
length = int(headers.get("content-length", ___))
if len(body) < ___:
    return None
return {"method": method, "path": path, "headers": headers, "body": ___}
```

</details>

## 7. store_password

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. `pbkdf2_hmac` memberi bytes, dan `.hex()` mengubahnya menjadi teks.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = hashlib.pbkdf2_hmac("sha256", password.___, ___, ___)
return f"{rounds}${salt.hex()}${___}"
```

</details>

## 8. check_password

<details><summary>Petunjuk 1: cara berpikir</summary>

Kamu tidak bisa membalik hash. Buat teks yang sama sekali lagi dengan `store_password`, lalu bandingkan kedua teksnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rounds, salt, result = stored.split(___)
again = store_password(password, bytes.fromhex(___), int(___))
return hmac.compare_digest(___, stored)
```

</details>

## 9. Tickets

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Potong tiket dari belakang dengan `rpartition`, karena nama boleh berisi titik. Periksa tanda tangannya DULU, baru percaya isinya. Encode kedua sisi sebelum `compare_digest`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, secret):
    self.secret = secret

def sign(self, text):
    return hmac.new(___, text.encode("utf-8"), "sha256").hexdigest()

def make(self, name, until):
    text = f"{name}.{until}"
    return text + "." + ___

def read(self, ticket, now):
    text, dot, signature = ticket.___(".")
    right = self.sign(___)
    if not hmac.compare_digest(signature.encode("utf-8"), right.encode("utf-8")):
        return ___
    name, dot, until = text.rpartition(".")
    if now > ___:
        return None
    return ___
```

</details>

## 10. Guard

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Satu deque per orang, di dalam dict. Urutannya: buang yang lama, hitung, lalu catat hanya kalau diizinkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, limit, seconds):
    self.limit = limit
    self.seconds = seconds
    self.tries = {}

def allow(self, who, now):
    if who not in self.tries:
        self.tries[who] = ___
    times = self.tries[who]
    while times and times[0] <= ___:
        times.___
    if len(times) ___:
        return False
    times.append(___)
    return True
```

</details>
