# Hints: JavaScript 01 / Petunjuk: JavaScript 01

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Tulis dulu solusinya dalam Python di kepalamu, lalu terjemahkan dengan tabel di README. Untuk melihat nilai di tengah fungsi, pakai `console.log({ x })`: nama dan nilainya tercetak bersama.

## 1. introduce

<details><summary>Petunjuk 1: cara berpikir</summary>

Template literal memakai backtick, bukan tanda kutip. Nilai default sudah ditulis di baris `function`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return `Hi, I'm ${___} from ${___}!`;
```

</details>

## 2. gradeOf

<details><summary>Petunjuk 1: cara berpikir</summary>

Cek dari nilai tertinggi. Batas atas tidak perlu ditulis, sama seperti di `score_to_grade` Python.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
if (score >= 85) {
    return "A";
  } else if (___) {
    return "B";
  } else if (___) {
    return "C";
  }
  return "E";
```

</details>

## 3. totalPrice

<details><summary>Petunjuk 1: cara berpikir</summary>

Total akan diisi ulang, jadi pakai `let`. Setiap harga tidak berubah, jadi pakai `const`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let total = 0;
  for (const price ___ prices) {
    total ___ price;
  }
  return total;
```

</details>

## 4. toNumber

<details><summary>Petunjuk 1: cara berpikir</summary>

`Number("")` memberi 0, jadi periksa dulu teks kosong. Untuk teks lain, `Number` memberi NaN kalau bukan angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const number = Number(text);
  if (text.trim() === ___ || ___) {
    return null;
  }
  return number;
```

</details>

## 5. percent

<details><summary>Petunjuk 1: cara berpikir</summary>

`toFixed(1)` memberi teks, jadi tidak bisa dipakai. Untuk 1 desimal: kalikan 10, bulatkan, bagi 10. Tangani dulu whole = 0.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
if (___) {
    return 0;
  }
  const exact = (part / whole) * 100;
  return Math.round(exact * 10) / ___;
```

</details>

## 6. initials

<details><summary>Petunjuk 1: cara berpikir</summary>

`split(" ")` pada spasi berlebih memberi teks kosong di antaranya. Lewati yang kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let result = "";
  for (const word of fullName.split(" ")) {
    if (___) {
      result += ___;
    }
  }
  return result;
```

</details>

## 7. typeName

<details><summary>Petunjuk 1: cara berpikir</summary>

`typeof` salah untuk tiga kasus: null, array, dan NaN. Tangani ketiganya dulu, sisanya serahkan ke `typeof`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
if (value === null) return "null";
  if (___) return "array";
  if (___) return "not a number";
  return ___;
```

</details>

## 8. payable

<details><summary>Petunjuk 1: cara berpikir</summary>

`||` akan mengganti 0 dengan 1000, dan itu salah. Operator mana yang hanya mengganti null dan undefined?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const result = price - (discount ___);
  return result < 0 ? ___ : result;
```

</details>

## 9. parseLine

<details><summary>Petunjuk 1: cara berpikir</summary>

Pakai `split(":")` lalu lihat panjang array-nya. Fungsi `toNumber` dari Soal 4 sudah memeriksa teks kosong dan bukan angka.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const parts = line.split(":");
  if (___) {
    throw new Error("no colon");
  }
  const score = toNumber(parts[1]);
  if (score === null || ___ || ___) {
    throw new Error("bad score");
  }
  return [___, score];
```

</details>

## 10. receipt

<details><summary>Petunjuk 1: cara berpikir</summary>

`padEnd` dan `padStart` hanya ada untuk teks, jadi ubah angkanya dulu dengan `String(...)`. Simpan total di variabel sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const lines = [];
  let total = 0;
  for (const [name, amount, price] of items) {
    const cost = ___;
    total += cost;
    lines.push(name.padEnd(10, ".") + String(cost).___);
  }
  lines.push("TOTAL".padEnd(10, ".") + String(___).padStart(8));
  return lines;
```

</details>
