# Hints: Topic 71 / Petunjuk: Topik 71

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Semua soal berdiri sendiri. Untuk Soal 8 dan 9, tulis dulu aturannya sebagai komentar, lalu ubah satu per satu menjadi kode, dengan urutan yang sama.

## 1. number_events

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Simpan angka terakhir setiap komputer di satu dict, dan angka setiap pesan di dict lain.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clocks = {}
messages = {}
result = []
for computer, kind, message in events:
    number = clocks.get(computer, ___)
    if kind == "receive":
        number = ___(number, messages[message])
    number += 1
    clocks[computer] = ___
    if kind == "send":
        messages[message] = ___
    result.append(number)
return result
```

</details>

## 2. compare

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Cari dulu dua fakta: apakah a punya sesuatu yang lebih, dan apakah b punya sesuatu yang lebih. Lalu keempat jawabannya mudah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
a_has_more = False
b_has_more = False
for name in list(a) + list(b):
    if a.get(name, 0) > b.get(name, ___):
        a_has_more = True
    if a.get(name, 0) < b.get(name, 0):
        b_has_more = ___
if a_has_more and b_has_more:
    return ___
if a_has_more:
    return "after"
if b_has_more:
    return ___
return "same"
```

</details>

## 3. map_reduce

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Kelompokkan semua pasangan dengan `setdefault`, lalu panggil `reducer` sekali untuk setiap key yang terurut.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
groups = {}
for part in parts:
    for key, value in ___:
        groups.setdefault(key, ___).append(value)
result = {}
for key in ___(groups):
    result[key] = reducer(key, ___)
return result
```

</details>

## 4. owners

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Urutkan server menurut tempatnya. Yang tempatnya di depan key datang dulu, lalu sisanya dari awal lingkaran.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ring = sorted(servers, key=place)
start = place(key)
after = []
wrapped = []
for server in ring:
    if place(server) >= ___:
        after.append(server)
    else:
        wrapped.append(___)
return (after + ___)[:copies]
```

</details>

## 5. merge_carts

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Mulai dengan salinan a. Untuk setiap item di b, bandingkan (time, device): potongan `entry[:2]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = dict(___)
for item, entry in b.items():
    if item not in result or entry[:2] > result[item][:___]:
        result[item] = ___
return dict(sorted(result.___))
```

</details>

## 6. read_newest

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Saring dulu server yang menjawab, lalu cari version terbesar, lalu cari server yang tertinggal.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
answered = {}
for server, answer in answers.items():
    if answer is not ___:
        answered[server] = answer
if len(answered) < ___:
    return None, []
newest = None
for answer in answered.values():
    if newest is None or answer[0] > ___:
        newest = answer
old = []
for server in sorted(answered):
    if answered[server][0] < newest[0]:
        old.append(___)
return newest[___], old
```

</details>

## 7. Bank

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Periksa dulu apakah nomor permintaannya sudah pernah datang. Simpan juga jawaban "not enough money".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, money):
    self.money = ___
    self.answers = {}

def pay(self, request, giver, taker, amount):
    if request in self.answers:
        return ___
    if self.balance(giver) < amount:
        answer = "not enough money"
    else:
        self.money[giver] = self.balance(giver) - amount
        self.money[taker] = self.balance(___) + amount
        answer = "ok"
    self.answers[request] = ___
    return answer

def balance(self, name):
    return self.money.get(name, ___)
```

</details>

## 8. Voter

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Kerjakan kelima aturan dari atas ke bawah. Term baru diingat walaupun jawabannya nanti False.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, log):
    self.log = log
    self.term = 0
    self.voted_for = None

def vote(self, term, candidate, last_term, length):
    if term < self.term:
        return ___
    if term > self.term:
        self.term = ___
        self.voted_for = ___
    if self.voted_for is not None and self.voted_for != ___:
        return False
    my_last_term = 0
    if self.log:
        my_last_term = self.log[-1][___]
    if my_last_term > last_term:
        return False
    if my_last_term == last_term and len(self.log) > ___:
        return False
    self.voted_for = candidate
    return True
```

</details>

## 9. append

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Periksa dulu apakah cocok. Lalu lewati entri baru satu per satu: sudah ada dengan term yang sama, term-nya berbeda, atau belum ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if len(log) < start:
    return None
if start > 0 and log[start - 1][0] != ___:
    return None
result = list(log)
for i in range(len(entries)):
    position = ___
    if position < len(result) and result[position][0] != entries[i][0]:
        result = result[:___]
    if position == len(result):
        result.append(___)
return result
```

</details>

## 10. find_differences

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Rekursi: rentang yang sama tidak punya perbedaan. Rentang berisi satu file yang berbeda adalah jawabannya sendiri. Selain itu, belah dua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def search(low, high):
    if same(low, high):
        return ___
    if high - low == 1:
        return [___]
    middle = (low + high) // 2
    return search(low, ___) + search(middle, ___)
if count == 0:
    return []
return search(0, count)
```

</details>
