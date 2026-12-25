# Hints: JavaScript 06 / Petunjuk: JavaScript 06

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Buka file ini di VS Code. Arahkan mouse ke garis merah: pesannya menyebut apa yang diharapkan (`expected`) dan apa yang kamu berikan. Baca bagian pertama kalimatnya dulu.

## 1. Student

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis tiga key dengan tipenya, masing-masing diakhiri `;`. Tanda apa yang membuat sebuah key boleh tidak ada?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export type Student = {
  name: ___;
  score: ___;
  city___: string;
};
```

</details>

## 2. passed

<details><summary>Petunjuk 1: cara berpikir</summary>

Tipe parameternya adalah tipe yang baru kamu buat. Tipe hasilnya ditulis setelah tanda `)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function passed(student: ___): ___ {
  return ___;
}
```

</details>

## 3. average

<details><summary>Petunjuk 1: cara berpikir</summary>

Hasilnya bisa dua macam, jadi tipenya memakai `|`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function average(numbers: number[]): number | ___ {
  if (___) {
    return null;
  }
  let sum = 0;
  for (const number of numbers) {
    sum += number;
  }
  return ___;
}
```

</details>

## 4. Level, levelOf

<details><summary>Petunjuk 1: cara berpikir</summary>

Daftarkan ketiga teksnya dengan `|` di antaranya, lengkap dengan tanda kutip. Hasil `levelOf` bertipe `Level`, bukan `string`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export type Level = "low" | ___;

export function levelOf(risk: number): ___ {
  if (risk >= 0.6) {
    return "high";
  } else if (___) {
    return "medium";
  }
  return "low";
}
```

</details>

## 5. describe

<details><summary>Petunjuk 1: cara berpikir</summary>

Periksa satu per satu: `typeof` untuk angka, `Array.isArray` untuk array. Yang tersisa pasti teks, dan TypeScript tahu itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function describe(value: string | ___): string {
  if (typeof value === ___) {
    return `number ${value}`;
  }
  if (___) {
    return `${value.length} items`;
  }
  return `${___} letters`;
}
```

</details>

## 6. Answer, textOf

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis dua bentuk objek dengan `|` di antaranya. `ok` bukan `boolean`, tapi persis `true` di bentuk pertama dan persis `false` di bentuk kedua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export type Answer =
  | { ok: true; risk: number; level: ___ }
  | { ok: ___; message: ___ };

export function textOf(answer: Answer): string {
  if (___) {
    return `${Math.round(answer.risk * 100)}% (${answer.level})`;
  }
  return `Error: ${___}`;
}
```

</details>

## 7. applyAll

<details><summary>Petunjuk 1: cara berpikir</summary>

Tipe sebuah fungsi ditulis seperti arrow function: `(nama: tipe) => tipe hasil`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function applyAll(numbers: number[], change: (n: ___) => ___): number[] {
  return numbers.map((n) => ___);
}
```

</details>

## 8. firstOf

<details><summary>Petunjuk 1: cara berpikir</summary>

`<T>` ditulis tepat setelah nama fungsi. Setelah itu `T` bisa dipakai seperti tipe biasa. Lihat fungsi `last` di materi bagian 9.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function firstOf<___>(items: ___): T | ___ {
  return items[___];
}
```

</details>

## 9. countBy

<details><summary>Petunjuk 1: cara berpikir</summary>

Tipe `keyOf` adalah fungsi yang menerima `T` dan memberi teks. Isi fungsinya sama dengan `countPerCity` di JavaScript 02. Objek kosong `{}` perlu diberi tipe.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function countBy<T>(items: T[], keyOf: (item: ___) => ___): Record<string, ___> {
  const counts: Record<string, number> = {};
  for (const item of items) {
    const key = ___;
    counts[key] = (counts[key] ?? ___) + 1;
  }
  return counts;
}
```

</details>

## 10. parseStudent

<details><summary>Petunjuk 1: cara berpikir</summary>

Periksa berurutan: apakah ini objek, bukan null, punya kedua key, dan apakah tipenya benar. Setelah setiap pemeriksaan, TypeScript mengizinkan lebih banyak. Jangan pakai `as`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```ts
export function parseStudent(text: string): ___ {
  const data: unknown = JSON.parse(text);
  if (typeof data === "object" && data !== ___ && "name" in data && ___) {
    if (typeof data.name === ___ && typeof data.score === ___) {
      return { name: data.name, score: ___ };
    }
  }
  throw new Error("not a student");
}
```

</details>
