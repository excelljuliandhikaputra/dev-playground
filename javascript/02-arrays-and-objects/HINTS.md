# Hints: JavaScript 02 / Petunjuk: JavaScript 02

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kalau sebuah rantai `.filter(...).map(...)` membingungkan, simpan setiap langkahnya di variabel sendiri dan cetak dengan `console.log`.

## 1. passingNames

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua langkah: saring dulu, lalu ambil namanya. Urutannya penting, karena setelah `map` nilainya sudah tidak ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return students.filter((student) => ___).map((student) => ___);
```

</details>

## 2. average

<details><summary>Petunjuk 1: cara berpikir</summary>

Tangani dulu array kosong. Lalu jumlahkan dengan `reduce` (nilai awal 0) atau dengan loop.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
if (___) {
    return null;
  }
  const sum = numbers.reduce((total, number) => ___, ___);
  return Math.round((sum / ___) * 10) / 10;
```

</details>

## 3. withBonus

<details><summary>Petunjuk 1: cara berpikir</summary>

Salin dengan spread, lalu tulis `score` setelahnya: key yang terakhir menang. `Math.min` membatasi nilainya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return { ...student, score: Math.min(___, ___) };
```

</details>

## 4. smallestFirst

<details><summary>Petunjuk 1: cara berpikir</summary>

Tanpa fungsi pembanding, angka diurutkan sebagai teks. `toSorted` tidak mengubah array aslinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return numbers.toSorted((a, b) => ___);
```

</details>

## 5. ranking

<details><summary>Petunjuk 1: cara berpikir</summary>

Urutkan dulu: selisih nilai (b dikurangi a), dan kalau 0, bandingkan namanya. `map` juga memberi posisi sebagai argumen kedua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return students
    .toSorted((a, b) => ___ || ___)
    .map(({ name, score }, index) => `${___}. ${name} (${score})`);
```

</details>

## 6. countPerCity

<details><summary>Petunjuk 1: cara berpikir</summary>

Polanya sama dengan menghitung huruf di basics bagian 5. `??` dipakai dua kali: untuk kota yang tidak ada, dan untuk hitungan pertama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const counts = {};
  for (const student of students) {
    const city = student.city ?? ___;
    counts[city] = (counts[city] ?? ___) + 1;
  }
  return counts;
```

</details>

## 7. emailOf

<details><summary>Petunjuk 1: cara berpikir</summary>

Taruh `?.` di setiap tempat yang mungkin kosong, lalu `??` untuk nilai cadangannya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return answer?.user___ ?? ___;
```

</details>

## 8. toLines

<details><summary>Petunjuk 1: cara berpikir</summary>

`Object.entries` memberi array berisi [key, nilai]. Nilainya ada di posisi 1.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return Object.entries(object)
    .toSorted((a, b) => ___)
    .map(([key, value]) => ___);
```

</details>

## 9. addToCart

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga langkah: ubah barang yang sudah ada dengan `map`, tambahkan kalau belum ada, lalu buang yang jumlahnya 0 atau kurang dengan `filter`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const known = cart.some((item) => ___);
  const changed = cart.map((item) => (item.name === name ? { ...item, amount: ___ } : item));
  if (___) {
    changed.push({ name, amount });
  }
  return changed.filter((item) => ___);
```

</details>

## 10. summary

<details><summary>Petunjuk 1: cara berpikir</summary>

`JSON.parse` melempar error untuk teks yang rusak, jadi taruh di `try`. Setelah itu periksa apakah hasilnya array. Pakai `average` dari Soal 2.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let students;
  try {
    students = ___;
  } catch {
    return { error: "bad data" };
  }
  if (!___) {
    return { error: "bad data" };
  }
  const best = students.toSorted((a, b) => b.score - a.score)[0];
  return { count: students.length, best: best?.name ?? ___, average: average(students.map((student) => ___)) };
```

</details>
