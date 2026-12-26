# Hints: Topic 87 / Petunjuk: Topik 87

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 2, 4, dan 10 memakai soal sebelumnya. `--crack` memakai Soal 4 dan 10.

## 1. caesar

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Cari nomornya di `ABC`, tambah shift, `% 26`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = ""
for letter in text:
    small = letter.lower()
    if small in ABC:
        new = ABC[(ABC.index(small) + shift) % ___]
        if letter.isupper():
            new = new.___()
        result += new
    else:
        result += ___
return result
```

</details>

## 2. break_caesar

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Batalkan dengan `caesar(text, -shift)`, hitung poinnya, simpan yang terbaik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = 0
best_points = -1
for shift in range(26):
    points = 0
    for letter in caesar(text, ___).lower():
        if letter in ABC:
            points += common[___]
    if points > best_points:
        best = ___
        best_points = points
return (best, caesar(text, -best))
```

</details>

## 3. cheaters

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Hitung sendiri hash dari `side:salt` dan bandingkan dengan janjinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for player, promise, side, salt in games:
    text = side + ":" + ___
    right = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if right != ___ and player not in result:
        result.append(player)
return result
```

</details>

## 4. vigenere

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Hitung berapa huruf yang sudah lewat di `used`. Shift-nya bisa kamu serahkan ke `caesar`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = ""
used = 0
for letter in text:
    if letter.lower() in ABC:
        shift = ABC.index(key[used % ___])
        result += caesar(letter, shift * ___)
        used += ___
    else:
        result += letter
return result
```

</details>

## 5. same_key_twice

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Dua kali XOR dengan yang sama saling menghapus. `zip` berhenti di yang terpendek.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = []
for one, two, letter in zip(first, second, ___):
    result.append(one ^ two ^ ___)
return bytes(result)
```

</details>

## 6. agree

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. `pow` dengan tiga angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
send = pow(base, my_secret, ___)
common = pow(___, my_secret, prime)
return (send, common)
```

</details>

## 7. phone_code

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Ikuti kelima langkahnya satu per satu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
secret = secret.replace(" ", "").upper()
while len(secret) % ___ != 0:
    secret += "="
key = base64.b32decode(secret)
counter = moment // ___
digest = hmac.new(key, counter.to_bytes(8, "big"), "sha1").digest()
place = digest[___] % 16
number = int.from_bytes(digest[place:place + ___], "big") % 2 ** 31
return str(number % 10 ** digits).zfill(___)
```

</details>

## 8. next_lucky_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Dari dua selisih kamu mendapat `a`, dari `a` kamu mendapat `c`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
first = numbers[1] - numbers[0]
second = numbers[2] - numbers[___]
a = second * pow(first, ___, size) % size
c = (numbers[1] - numbers[0] * a) % size
return (numbers[___] * a + c) % size
```

</details>

## 9. open_safe

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Untuk setiap bagian: mulai dengan nilainya, lalu kalikan untuk semua bagian lain.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for x, value in parts:
    piece = value
    for other, other_value in parts:
        if other != ___:
            piece = piece * other * pow(other - x, -1, ___) % prime
    total += ___
return total % prime
```

</details>

## 10. break_vigenere

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Untuk setiap panjang: satu `break_caesar` per posisi kunci. Lalu ambil yang terpendek dengan minimal 95% poin terbaik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
letters = ""
for letter in text.lower():
    if letter in ABC:
        letters += letter
tries = []
for length in range(1, longest + ___):
    key = ""
    points = 0
    for start in range(length):
        shift, column = break_caesar(letters[start::___], common)
        key += ABC[___]
        for letter in column:
            points += common[letter]
    tries.append((points, key))
best = max(tries)[0]
for points, key in tries:
    if points >= 0.95 * ___:
        return key
```

</details>
