# Hints: Topic 49 / Petunjuk: Topik 49

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Bug di topik ini tidak selalu muncul. Kalau checker berkata "hangs", cari dulu siapa yang menunggu dan apa yang ditunggunya: `join()`, `get()`, atau lock yang tidak pernah dikembalikan.

## 1. waiting_times

<details><summary>Petunjuk 1: cara berpikir</summary>

Ingat kapan prosesornya bebas. Sebuah pekerjaan mulai saat prosesor bebas DAN pekerjaannya sudah tiba, jadi pada waktu yang lebih besar dari keduanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
free = 0
waits = {}
for name, arrives, needs in jobs:
    start = ___
    waits[name] = start - ___
    free = ___
return waits
```

</details>

## 2. round_robin

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Ambil dari depan, jalankan paling lama `turn`, lalu taruh sisanya di belakang atau catat waktunya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
line = deque(jobs)
clock = 0
finished = []
while line:
    name, needs = line.___
    if needs > turn:
        clock += ___
        line.append((name, ___))
    else:
        clock += ___
        finished.append((name, ___))
return finished
```

</details>

## 3. together

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Siapkan list hasil sepanjang `functions`, supaya setiap thread bisa menulis di tempatnya sendiri. Dua loop terpisah: semua `start`, lalu semua `join`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
results = [None] * len(functions)

def run(place):
    results[___] = functions[place]()

threads = []
for place in range(len(functions)):
    threads.append(threading.Thread(target=___, args=(place,)))
for thread in threads:
    thread.___
for thread in threads:
    thread.___
return results
```

</details>

## 4. Account

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Satu lock per rekening. Pemeriksaan "cukup atau tidak" harus ada di dalam `with`, bersama perubahannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def __init__(self, balance):
    self.balance = balance
    self.lock = ___

def deposit(self, amount):
    if amount <= 0:
        raise ValueError("the amount must be larger than 0")
    with ___:
        self.balance += amount

def withdraw(self, amount):
    if amount <= 0:
        raise ValueError("the amount must be larger than 0")
    with self.lock:
        if self.balance ___:
            return ___
        self.balance ___
        return True
```

</details>

## 5. work_in_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Masukkan pasangan (posisi, item) ke antrean, supaya hasilnya bisa ditulis di tempat yang benar. Setiap thread menjalankan `while True` sampai antreannya kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
line = queue.Queue()
results = [None] * len(items)
for place, item in enumerate(items):
    line.put((place, item))

def run():
    while True:
        try:
            place, item = line.___
        except queue.Empty:
            ___
        results[place] = ___

threads = [threading.Thread(target=run) for _ in range(___)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
return results
```

</details>

## 6. fetch_all

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. Buat list berisi semua panggilan TANPA await, lalu serahkan ke `gather` dengan `*`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
calls = [___ for name in names]
answers = ___ asyncio.gather(___)
return list(answers)
```

</details>

## 7. fetch_politely

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat fungsi async kecil di dalam yang melewati pintu dulu, baru memanggil `fetch`. Jalankan fungsi kecil itu untuk semua nama dengan `gather`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
door = asyncio.Semaphore(___)

async def one(name):
    async with ___:
        return ___

return list(await asyncio.gather(*[___ for name in names]))
```

</details>

## 8. deadlock

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari setiap nama, secara alfabet, lalu ikuti panahnya. Kalau kamu kembali ke awal, itu lingkarannya. Kalau kamu bertemu nama lain yang sudah dilewati, awalnya ada di luar lingkaran. `path` mencegah loop tanpa akhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for start in sorted(waits):
    path = [start]
    name = waits[start]
    while name in waits and name not in ___:
        path.append(___)
        name = ___
    if name == ___:
        return path
return ___
```

</details>

## 9. fastest

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga lapis: `timeout` di luar, loop `as_completed` di dalamnya, dan `try` untuk server yang gagal di paling dalam. `finally` selalu berjalan, juga setelah `return`, jadi di sanalah tempat `cancel()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
tasks = [asyncio.create_task(fetch(name)) for name in names]
try:
    async with asyncio.timeout(___):
        for answer in asyncio.as_completed(___):
            try:
                return ___
            except ___:
                pass
except ___:
    pass
finally:
    for task in tasks:
        task.___
return None
```

</details>

## 10. run_tasks

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Isi heap-nya tuple (waktu bangun, nomor urut, nama). Nomor urutnya naik setiap kali ada yang tidur, jadi yang lebih dulu tidur punya nomor lebih kecil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
waiting = []
number = 0
for name in tasks:
    heapq.heappush(waiting, (___, number, name))
    number += 1
finished = []
while waiting:
    clock, _, name = heapq.heappop(___)
    try:
        seconds = next(___)
    except ___:
        finished.append((___, name))
        continue
    heapq.heappush(waiting, (___, number, name))
    number += 1
return finished
```

</details>
