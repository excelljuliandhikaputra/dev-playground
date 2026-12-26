# Hints: Topic 77 / Petunjuk: Topik 77

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Soal 2, 3, 4, dan 5 dipakai oleh `--day`.

## 1. barcode_ok

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Periksa dulu apakah teksnya tepat 13 angka. Setelah itu baru jumlahkan, dengan bobot 1 dan 3 bergantian.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(code) != 13 or not code.isdigit():
    return False
total = 0
for place, digit in enumerate(code):
    weight = 3 if place % 2 == ___ else 1
    total += int(digit) * ___
return total % 10 == ___
```

</details>

## 2. with_tax

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Jumlahkan dulu semua harga, baru hitung pajaknya. Untuk membulatkan dengan `//`, tambahkan setengah dari 100.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
net = sum(prices)
tax = (net * percent + ___) // ___
return net, tax, ___
```

</details>

## 3. cart_total

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Produk tanpa promo dibayar semuanya. Untuk produk dengan promo, kelompoknya berisi `buy + free` buah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
total = 0
for product, count in cart.items():
    pay = count
    if product in offers:
        buy, free = offers[product]
        groups = count // (buy + ___)
        rest = count % (buy + free)
        pay = groups * ___ + min(buy, ___)
    total += pay * prices[product]
return total
```

</details>

## 4. balances

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. `.get(account, 0)` untuk akun yang belum ada. Mengurutkan dan membuang yang 0 baru di akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = {}
for to, source, amount in entries:
    result[to] = result.get(to, 0) + amount
    result[source] = result.get(source, 0) - ___
final = {}
for account in sorted(___):
    if result[account] != ___:
        final[account] = result[account]
return final
```

</details>

## 5. stock_cost

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Buat list sendiri berisi `[count, price]`. Saat menjual, ambil dari isi pertama: sebanyak yang dibutuhkan, atau sebanyak yang ada di sana.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
stock = []
sold = 0
for move in moves:
    count = move[1]
    if move[0] == "in":
        stock.append([count, move[2]])
        continue
    while count > 0:
        if not stock:
            raise ValueError("not enough")
        taken = min(count, stock[0][___])
        sold += taken * stock[0][1]
        count -= ___
        stock[0][0] -= taken
        if stock[0][0] == 0:
            stock.pop(___)
return sold, sum(count * price for count, price in stock)
```

</details>

## 6. order_size

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Akarnya dibulatkan ke bawah, minimal 1. Lalu hitung biaya untuk angka itu dan angka berikutnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def cost(n):
    return year / n * order_cost + n / 2 * ___

low = max(1, int((2 * year * order_cost / keep_cost) ** ___))
if cost(low + 1) < cost(___):
    return low + 1
return ___
```

</details>

## 7. installments

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Di setiap bulan: hitung bunga, periksa apakah pembayarannya cukup, lalu kurangi utangnya. `math.floor(x + 0.5)` membulatkan ,5 ke atas.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
months = 0
paid = 0
while amount > 0:
    interest = math.floor(amount * rate / 100 + 0.5)
    if payment <= ___:
        return None
    paid += ___
    amount = max(0, amount + interest - ___)
    months += 1
return months, paid
```

</details>

## 8. match_payments

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Buat dictionary bantu dari angka ke nomor invoice, misalnya 12 -> "INV-0012". Bekerja di salinan `invoices`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
names = {}
for name in invoices:
    names[int(name[4:])] = name
left = dict(invoices)
unknown = []
for text, amount in transfers:
    found = re.search(r"inv[ -]?(\d+)", text, re.IGNORECASE)
    if found and int(found[1]) in ___:
        left[names[int(found[1])]] -= ___
    else:
        unknown.append(___)
return {name: value for name, value in left.items() if value != 0}, unknown
```

</details>

## 9. which_bills

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. `best` menyimpan jumlah -> list nama yang terpendek. Untuk setiap tagihan, jalan melalui salinan `best`, supaya tagihan yang sama tidak dipakai dua kali.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = {0: []}
for name, bill in bills.items():
    for total, names in list(best.items()):
        more = total + ___
        if more > amount:
            continue
        if more not in best or len(names) + 1 < len(best[___]):
            best[more] = names + [___]
if amount not in best:
    return None
return sorted(best[amount])
```

</details>

## 10. cheapest_suppliers

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Loop luar: semua ukuran dan semua kelompok. Untuk satu kelompok: biaya kirim semuanya, ditambah harga termurah di kelompok itu untuk setiap produk. Kalau satu produk tidak ada, kelompok itu tidak bisa dipakai.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
best = None
for size in range(len(offers) + 1):
    for group in itertools.combinations(sorted(offers), size):
        cost = sum(shipping[supplier] for supplier in ___)
        possible = True
        for product, count in needs.items():
            prices = [offers[supplier][product] for supplier in group if product in offers[supplier]]
            if prices:
                cost += count * ___
            else:
                possible = ___
        if possible and (best is None or cost < best[0]):
            best = (cost, list(group))
return best
```

</details>
