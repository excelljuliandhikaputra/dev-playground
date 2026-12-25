/*
JavaScript 06 - TypeScript: Mistakes Found Before You Run
JavaScript 06 - TypeScript: Kesalahan Ketahuan Sebelum Dijalankan
=================================================================
EN: TypeScript is JavaScript plus types. The types disappear when the program runs, but until then your editor reads them
    and draws a red line under every mistake. Open this file in VS Code and hover over the names.
ID: TypeScript adalah JavaScript ditambah tipe. Tipenya hilang saat program dijalankan, tapi sebelum itu editor membacanya
    dan memberi garis merah di bawah setiap kesalahan. Buka file ini di VS Code, lalu arahkan mouse ke nama-namanya.

    1. The first types                    | Tipe pertama
    2. TypeScript guesses well            | TypeScript pandai menebak
    3. Types for functions                | Tipe untuk fungsi
    4. Shapes: type                       | Bentuk: type
    5. One of these: unions               | Salah satu dari ini: union
    6. Checking first: narrowing          | Memeriksa dulu: narrowing
    7. Success or failure as a type       | Berhasil atau gagal sebagai tipe
    8. Functions as values                | Fungsi sebagai nilai
    9. Generics: a type with a gap        | Generics: tipe yang punya celah
   10. any, unknown and data from outside | any, unknown, dan data dari luar

Run this file:  node typescript_basics.ts      (Node 24 or newer / Node 24 ke atas)
*/

// "@ts-expect-error" says: the next line has a mistake on purpose. / artinya: baris berikutnya sengaja salah.

// ---------------------------------------------------------------------------
// 1. The first types
// EN: Write ": type" after the name. The common ones: string, number, boolean, string[] (an array of strings).
// ID: Tulis ": tipe" setelah namanya. Yang umum: string, number, boolean, string[] (array berisi string).
// ---------------------------------------------------------------------------
let city: string = "Surabaya";
const marks: number[] = [80, 90];
// @ts-expect-error  Type 'number' is not assignable to type 'string'.
city = 5;
// @ts-expect-error  Argument of type 'string' is not assignable to parameter of type 'number'.
marks.push("70");
console.log(city, marks);                                   // 5 [ 80, 90, '70' ]
// EN: See: the program still runs, with the mistake in it. Only the editor and the checker complain. Node ignores types.
// ID: Lihat: programnya tetap jalan, dengan kesalahannya. Hanya editor dan checker yang protes. Node mengabaikan tipe.

// ---------------------------------------------------------------------------
// 2. TypeScript guesses well
// EN: With a start value you don't have to write the type. Write types for parameters, and let it guess the rest.
// ID: Kalau ada nilai awal, tipenya tidak perlu ditulis. Tulis tipe untuk parameter, dan biarkan ia menebak sisanya.
// ---------------------------------------------------------------------------
const name = "Ani";
// @ts-expect-error  Property 'toUppercase' does not exist on type '"Ani"'. Did you mean 'toUpperCase'?
console.log(name.toUppercase);                              // undefined

// ---------------------------------------------------------------------------
// 3. Types for functions
// EN: Types for the parameters, and after the ) the type of the result. ? makes a parameter optional.
// ID: Tipe untuk parameternya, dan setelah ) tipe hasilnya. ? membuat parameter boleh tidak diisi.
// ---------------------------------------------------------------------------
function percent(part: number, whole: number, digits?: number): string {
  return `${((part / whole) * 100).toFixed(digits ?? 0)}%`;
}
console.log(percent(2, 3), percent(2, 3, 1));               // 67% 66.7%
// @ts-expect-error  Expected 2-3 arguments, but got 1.
console.log(percent(2));                                    // NaN%

// ---------------------------------------------------------------------------
// 4. Shapes: type
// EN: A type describes which keys an object has. Too few keys, a wrong key or a wrong type: red line.
//     (interface Student { ... } does nearly the same.)
// ID: type menjelaskan key apa saja yang dimiliki sebuah objek. Key kurang, key salah, atau tipe salah: garis merah.
//     (interface Student { ... } hampir sama.)
// ---------------------------------------------------------------------------
type Student = {
  name: string;
  score: number;
  city?: string;
};
const ani: Student = { name: "Ani", score: 90 };
// @ts-expect-error  Property 'score' is missing in type '{ name: string; }' but required in type 'Student'.
const budi: Student = { name: "Budi" };
console.log(ani.score, budi.score, ani.city);               // 90 undefined undefined

// ---------------------------------------------------------------------------
// 5. One of these: unions
// EN: | means "or". With texts you list exactly what is allowed, and the editor even suggests them.
// ID: | berarti "atau". Dengan teks, kamu mendaftar persis apa yang boleh, dan editor bahkan menyarankannya.
// ---------------------------------------------------------------------------
type Level = "low" | "medium" | "high";
const level: Level = "high";
// @ts-expect-error  Type '"hihg"' is not assignable to type 'Level'.
const typo: Level = "hihg";
console.log(level, typo);                                   // high hihg

// ---------------------------------------------------------------------------
// 6. Checking first: narrowing
// EN: With number | null you can't calculate yet. After an if, TypeScript knows more: here it follows your checks.
// ID: Dengan number | null kamu belum bisa menghitung. Setelah if, TypeScript tahu lebih banyak: ia mengikuti pemeriksaanmu.
// ---------------------------------------------------------------------------
function best(numbers: number[]): number | null {
  return numbers.length === 0 ? null : Math.max(...numbers);
}
const top = best([70, 95]);
// @ts-expect-error  'top' is possibly 'null'.
console.log(top + 1);                                       // 96
if (top !== null) {
  console.log(top + 1);                                     // 96
}
function size(value: string | string[] | number): number {
  if (typeof value === "number") return value;
  if (Array.isArray(value)) return value.length;
  return value.trim().length;
}
console.log(size(" ani "), size(["a", "b"]), size(7));      // 3 2 7

// ---------------------------------------------------------------------------
// 7. Success or failure as a type
// EN: Two shapes with the same key (ok). After checking ok, TypeScript knows which of the two it is. So nobody can forget
//     the error: reading .students without checking is a red line.
// ID: Dua bentuk dengan key yang sama (ok). Setelah ok diperiksa, TypeScript tahu yang mana dari keduanya. Jadi tidak ada
//     yang bisa melupakan error-nya: membaca .students tanpa memeriksa langsung bergaris merah.
// ---------------------------------------------------------------------------
type Loaded = { ok: true; students: Student[] } | { ok: false; message: string };
function show(result: Loaded): string {
  if (!result.ok) {
    return `Failed: ${result.message}`;
  }
  return `${result.students.length} students`;
}
console.log(show({ ok: true, students: [ani] }), "|", show({ ok: false, message: "HTTP 500" }));  // 1 students | Failed: HTTP 500

// ---------------------------------------------------------------------------
// 8. Functions as values
// EN: (student: Student) => string is the type of a function: it takes a Student and gives a string.
// ID: (student: Student) => string adalah tipe sebuah fungsi: menerima Student dan memberi string.
// ---------------------------------------------------------------------------
function list(students: Student[], format: (student: Student) => string): string {
  return students.map(format).join(", ");
}
console.log(list([ani, { name: "Citra", score: 75 }], (student) => `${student.name} ${student.score}`));  // Ani 90, Citra 75

// ---------------------------------------------------------------------------
// 9. Generics: a type with a gap
// EN: <T> is a gap that is filled at every call. What goes in as string[] comes out as string. Record<string, number> is an
//     object with text as keys and numbers as values.
// ID: <T> adalah celah yang diisi di setiap pemanggilan. Yang masuk sebagai string[] keluar sebagai string.
//     Record<string, number> adalah objek dengan key teks dan nilai angka.
// ---------------------------------------------------------------------------
function last<T>(items: T[]): T | undefined {
  return items.at(-1);
}
console.log(last(["a", "b"])?.toUpperCase(), last([1, 2])?.toFixed(1));  // B 2.0
const counts: Record<string, number> = { low: 2 };
counts.high = 1;
console.log(counts);                                        // { low: 2, high: 1 }

// ---------------------------------------------------------------------------
// 10. any, unknown and data from outside
// EN: any switches TypeScript off. Avoid it. unknown is the honest version: "I don't know yet", so you have to check first.
//     Types say nothing about data from a server or a file: response.json() and JSON.parse give any. Put it into unknown and
//     check it yourself.
//     Common mistakes: `as Student` checks nothing, it only silences TypeScript. And enum doesn't work in Node: use a union.
// ID: any mematikan TypeScript. Hindari. unknown adalah versi jujurnya: "aku belum tahu", jadi kamu harus memeriksa dulu.
//     Tipe tidak menjamin data dari server atau file: response.json() dan JSON.parse memberi any. Masukkan ke unknown lalu
//     periksa sendiri.
//     Kesalahan umum: `as Student` tidak memeriksa apa pun, hanya membungkam TypeScript. Dan enum tidak jalan di Node: pakai
//     union.
// ---------------------------------------------------------------------------
const data: unknown = JSON.parse('{ "risk": 0.31 }');
// @ts-expect-error  'data' is of type 'unknown'.
console.log(data.risk);                                     // 0.31
if (typeof data === "object" && data !== null && "risk" in data && typeof data.risk === "number") {
  console.log(data.risk.toFixed(1));                        // 0.3
}
