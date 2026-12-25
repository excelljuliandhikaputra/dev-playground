# JavaScript 01 — JavaScript for Python People / JavaScript untuk yang Sudah Bisa Python

EN: Only what is different from Python: `const` and `let`, `===`, template literals, `??`, and why JavaScript rarely complains.
ID: Hanya yang berbeda dari Python: `const` dan `let`, `===`, template literal, `??`, dan kenapa JavaScript jarang protes.

## Before You Start / Sebelum Mulai

EN: Finish Python 01-11 first. You need Node.js: `node --version` should print v22 or higher. Nothing else to install.
ID: Selesaikan dulu Python 01-11. Kamu butuh Node.js: `node --version` harus menampilkan v22 atau lebih tinggi. Tidak ada lagi yang perlu diinstal.

## How to Run / Cara Menjalankan

```powershell
node javascript_basics.js
```
```powershell
Copy-Item javascript_exercises_unsolved.js javascript_exercises_solved.js
```
```powershell
node javascript_exercises_solved.js
```

EN: Copy the file only once, then write in your copy. Stuck for 15 minutes? Open `HINTS.md`.
ID: Salin file-nya sekali saja, lalu kerjakan di salinannya. Buntu 15 menit? Buka `HINTS.md`.

## Python → JavaScript

| Python | JavaScript |
|---|---|
| `print(x)` | `console.log(x)` |
| `x = 5` | `const x = 5;` or / atau `let x = 5;` |
| `f"Hi {name}"` | `` `Hi ${name}` `` |
| `==`, `!=` | `===`, `!==` |
| `and`, `or`, `not` | `&&`, `\|\|`, `!` |
| `a if ok else b` | `ok ? a : b` |
| `elif` | `else if` |
| `None` | `null`, `undefined` |
| `len(items)` | `items.length` |
| `items.append(x)` | `items.push(x)` |
| `items[-1]` | `items.at(-1)` |
| `for x in items:` | `for (const x of items) { }` |
| `for i in range(3):` | `for (let i = 0; i < 3; i++) { }` |
| `def add(a, b=1):` | `function add(a, b = 1) { }` |
| `lambda x: x * 2` | `(x) => x * 2` |
| `7 // 2` | `Math.floor(7 / 2)` |
| `text.strip()`, `text.upper()` | `text.trim()`, `text.toUpperCase()` |
| `",".join(items)` | `items.join(",")` |
| `raise ValueError("...")` | `throw new Error("...")` |
| `except ValueError as error:` | `catch (error) { }` |

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Hello! | Halo! | template literal, default value |
| 2 | Grades again | Huruf mutu lagi | `else if` |
| 3 | The bill | Tagihan | `let`, `for...of` |
| 4 | Text from a form | Teks dari formulir | `Number`, `NaN` |
| 5 | Percent | Persen | `Math.round` |
| 6 | Initials | Inisial | `split`, `toUpperCase` |
| 7 | What is this? | Apa ini? | `typeof` and its traps |
| 8 | The missing discount | Diskon yang tidak ada | `??` |
| 9 | Complain on purpose (challenge) | Sengaja protes (tantangan) | `throw` |
| 10 | The receipt (challenge) | Struk (tantangan) | `padEnd`, destructuring |

## Key Takeaways / Poin Penting

- Use `const` until you need to assign again, then `let`. Never `var`.
  Pakai `const` sampai kamu perlu mengisi ulang, lalu `let`. Jangan pernah `var`.
- Always `===`. / Selalu `===`.
- Text from a form is text: convert it with `Number` and check for `NaN` and empty text.
  Teks dari formulir adalah teks: ubah dengan `Number`, lalu periksa `NaN` dan teks kosong.
- An empty array is truthy. Check `.length`.
  Array kosong dianggap true. Periksa `.length`.
- `??` keeps 0 and `""`, `||` replaces them.
  `??` mempertahankan 0 dan `""`, `||` menggantinya.
