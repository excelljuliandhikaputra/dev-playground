# JavaScript 02 — Arrays and Objects / Array dan Objek

EN: Filter, change, sort and count the kind of data that every API sends: an array of objects.
ID: Menyaring, mengubah, mengurutkan, dan menghitung jenis data yang dikirim setiap API: array berisi objek.

## Before You Start / Sebelum Mulai

EN: Finish JavaScript 01 first. `node --version` should print v22 or higher.
ID: Selesaikan dulu JavaScript 01. `node --version` harus menampilkan v22 atau lebih tinggi.

## How to Run / Cara Menjalankan

```powershell
node arrays_basics.js
```
```powershell
Copy-Item arrays_exercises_unsolved.js arrays_exercises_solved.js
```
```powershell
node arrays_exercises_solved.js
```

EN: Copy the file only once, then write in your copy. Stuck for 15 minutes? Open `HINTS.md`.
ID: Salin file-nya sekali saja, lalu kerjakan di salinannya. Buntu 15 menit? Buka `HINTS.md`.

## Python → JavaScript

| Python | JavaScript |
|---|---|
| `student["name"]` | `student.name` |
| `counts.get(key, 0)` | `counts[key] ?? 0` |
| `for key, value in d.items():` | `for (const [key, value] of Object.entries(d)) { }` |
| `[f(x) for x in items]` | `items.map((x) => f(x))` |
| `[x for x in items if x > 5]` | `items.filter((x) => x > 5)` |
| `any(...)`, `all(...)` | `items.some(...)`, `items.every(...)` |
| `sum(numbers)` | `numbers.reduce((sum, n) => sum + n, 0)` |
| `max(numbers)` | `Math.max(...numbers)` |
| `sorted(numbers)` | `numbers.toSorted((a, b) => a - b)` |
| `{**old, "score": 60}` | `{ ...old, score: 60 }` |
| `json.dumps(x)`, `json.loads(text)` | `JSON.stringify(x)`, `JSON.parse(text)` |

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Who passed? | Siapa yang lulus? | `filter`, `map` |
| 2 | The average | Rata-rata | `reduce` |
| 3 | One student with a bonus | Mahasiswa dengan bonus | spread |
| 4 | Smallest first | Terkecil dulu | `toSorted` |
| 5 | The ranking | Peringkat | sorting by two rules |
| 6 | How many per city? | Berapa per kota? | counting in an object |
| 7 | Data with holes | Data yang berlubang | `?.` and `??` |
| 8 | An object as a table | Objek sebagai tabel | `Object.entries` |
| 9 | Add to the cart (challenge) | Tambah ke keranjang (tantangan) | changing without mutating |
| 10 | The answer of an API (challenge) | Jawaban API (tantangan) | `JSON.parse`, `try` |

## Key Takeaways / Poin Penting

- Numbers need `toSorted((a, b) => a - b)`. Without the function they are sorted as text.
  Angka butuh `toSorted((a, b) => a - b)`. Tanpa fungsi itu, angka diurutkan sebagai teks.
- Make a new array or object instead of changing the one you received.
  Buat array atau objek baru, jangan mengubah yang kamu terima.
- `Cannot read properties of undefined` means: the thing BEFORE the dot is missing.
  `Cannot read properties of undefined` berarti: yang ada SEBELUM titik tidak ada.
- Always give `reduce` a start value. / Selalu beri `reduce` nilai awal.
