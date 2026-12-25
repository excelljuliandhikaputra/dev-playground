/*
JavaScript 01 - JavaScript for Python People
JavaScript 01 - JavaScript untuk yang Sudah Bisa Python
=======================================================
EN: You already know variables, conditions, loops and functions. Here is only what is DIFFERENT.
ID: Kamu sudah tahu variabel, kondisi, loop, dan fungsi. Di sini hanya yang BERBEDA.

    1. Run a file, print a value          | Menjalankan file, mencetak nilai
    2. const and let                      | const dan let
    3. One kind of number                 | Hanya satu jenis angka
    4. Text and template literals         | Teks dan template literal
    5. === and what counts as false       | === dan apa yang dianggap false
    6. if, ? :, && || and ??              | if, ? :, && || dan ??
    7. Loops                              | Loop
    8. Functions and arrows               | Fungsi dan arrow function
    9. JavaScript rarely complains        | JavaScript jarang protes
   10. Common mistakes, Python vs JS      | Kesalahan umum, Python vs JS

Run this file:  node javascript_basics.js
*/

// ---------------------------------------------------------------------------
// 1. Run a file, print a value
// EN: console.log is the print of JavaScript. Blocks use { } instead of indentation, and lines end with ;
//     Node.js runs JavaScript in the terminal, a browser runs it in a web page. The language is the same.
// ID: console.log adalah print-nya JavaScript. Blok memakai { }, bukan indentasi, dan baris diakhiri ;
//     Node.js menjalankan JavaScript di terminal, browser menjalankannya di halaman web. Bahasanya sama.
// ---------------------------------------------------------------------------
console.log("score:", 90);                                  // score: 90

// ---------------------------------------------------------------------------
// 2. const and let
// EN: const = this name always points to the same value. let = you will assign it again. Use const until you can't.
//     A const array can still change INSIDE. You will also see `var` in old code: don't use it.
// ID: const = nama ini selalu menunjuk ke nilai yang sama. let = akan kamu isi ulang. Pakai const selama bisa.
//     Array const tetap bisa berubah ISINYA. Di kode lama ada juga `var`: jangan dipakai.
// ---------------------------------------------------------------------------
const campus = "UNAIR";
let total = 0;
total += 5;
console.log(campus, total);                                 // UNAIR 5
const marks = [70];
marks.push(80);
console.log(marks);                                         // [ 70, 80 ]

// ---------------------------------------------------------------------------
// 3. One kind of number
// EN: There is no int and float, only number. / never rounds down. Use Math.floor, Math.round, Math.trunc.
//     Math.round has no second argument: round to 1 decimal with * 10 and / 10.
// ID: Tidak ada int dan float, hanya number. / tidak pernah membulatkan ke bawah. Pakai Math.floor, Math.round,
//     Math.trunc. Math.round tidak punya argumen kedua: untuk 1 desimal, kalikan 10 lalu bagi 10.
// ---------------------------------------------------------------------------
console.log(7 / 2, Math.floor(7 / 2), 7 % 2, 2 ** 3);       // 3.5 3 1 8
console.log(Math.round(86.6666 * 10) / 10);                 // 86.7
console.log((86.6666).toFixed(1), typeof (86.6666).toFixed(1));  // 86.7 string
// EN: toFixed gives TEXT, only for showing. / ID: toFixed memberi TEKS, hanya untuk ditampilkan.

// ---------------------------------------------------------------------------
// 4. Text and template literals
// EN: A template literal is the f-string of JavaScript: backticks ` ` (left of the 1 key) and ${ }.
// ID: Template literal adalah f-string-nya JavaScript: backtick ` ` (di kiri tombol 1) dan ${ }.
// ---------------------------------------------------------------------------
const name = "  Ani Wijaya ";
const clean = name.trim();
console.log(`Hi ${clean}, ${clean.length} letters`);        // Hi Ani Wijaya, 10 letters
console.log(clean.toUpperCase(), clean[0], clean.at(-1));   // ANI WIJAYA A a
console.log(clean.split(" "), clean.includes("Wi"));        // [ 'Ani', 'Wijaya' ] true
console.log("ani".padEnd(8, ".") + "90".padStart(4));       // ani.....  90

// ---------------------------------------------------------------------------
// 5. === and what counts as false
// EN: == converts the types first and gives strange answers. Always use === and !==.
//     Falsy are only: false, 0, "", null, undefined and NaN. An empty array is TRUE, unlike in Python!
// ID: == mengubah tipenya dulu dan memberi jawaban aneh. Selalu pakai === dan !==.
//     Yang dianggap false hanya: false, 0, "", null, undefined, dan NaN. Array kosong dianggap TRUE, beda dari Python!
// ---------------------------------------------------------------------------
console.log(5 == "5", 5 === "5");                           // true false
console.log(Boolean(""), Boolean("0"), Boolean([]), Boolean(0));  // false true true false
const empty = [];
console.log(empty.length === 0);                            // true

// ---------------------------------------------------------------------------
// 6. if, ? :, && || and ??
// EN: Conditions stand in ( ). elif is written `else if`. and/or/not are && || !.
//     condition ? a : b is Python's `a if condition else b`.
//     a ?? b gives b only if a is null or undefined. a || b also replaces 0 and "".
// ID: Kondisi ditulis di dalam ( ). elif ditulis `else if`. and/or/not adalah && || !.
//     kondisi ? a : b adalah `a if kondisi else b` di Python.
//     a ?? b memberi b hanya kalau a null atau undefined. a || b juga mengganti 0 dan "".
// ---------------------------------------------------------------------------
const score = 72;
if (score >= 85) {
  console.log("A");
} else if (score >= 60 && score < 85) {
  console.log("passed");                                    // passed
}
console.log(score >= 60 ? "PASS" : "FAIL");                 // PASS
console.log(0 ?? 100, 0 || 100, undefined ?? 100);          // 0 100 100

// ---------------------------------------------------------------------------
// 7. Loops
// EN: for...of walks through the values, like Python. for...in gives the POSITIONS as text: avoid it for arrays.
// ID: for...of berjalan melewati nilainya, seperti Python. for...in memberi POSISI-nya sebagai teks: hindari untuk array.
// ---------------------------------------------------------------------------
for (const mark of [70, 80]) {
  console.log(mark + 1);
  // 71
  // 81
}
for (let i = 0; i < 3; i++) {
  if (i === 1) continue;
  console.log("i =", i);
  // i = 0
  // i = 2
}

// ---------------------------------------------------------------------------
// 8. Functions and arrows
// EN: Two ways to write the same thing. An arrow function without { } returns its expression by itself.
//     With { } you need `return`. A missing argument is `undefined`, not an error.
// ID: Dua cara menulis hal yang sama. Arrow function tanpa { } otomatis mengembalikan ekspresinya.
//     Dengan { } kamu butuh `return`. Argumen yang tidak diberikan bernilai `undefined`, bukan error.
// ---------------------------------------------------------------------------
function add(a, b = 10) {
  return a + b;
}
const double = (x) => x * 2;
console.log(add(1), add(1, 2), double(4));                  // 11 3 8
console.log(double());                                      // NaN

// ---------------------------------------------------------------------------
// 9. JavaScript rarely complains
// EN: Where Python stops with an error, JavaScript often continues with undefined, NaN or Infinity. So check the
//     input yourself, and throw your own error. NaN is not equal to itself: use Number.isNaN(x).
// ID: Di tempat Python berhenti dengan error, JavaScript sering lanjut dengan undefined, NaN, atau Infinity. Jadi
//     periksa sendiri input-nya, dan buat error-mu sendiri. NaN tidak sama dengan dirinya: pakai Number.isNaN(x).
// ---------------------------------------------------------------------------
console.log([1, 2, 3][10], 5 / 0, 0 / 0, "5" * 2, "5" + 2);  // undefined Infinity NaN 10 52
console.log(Number("12.5"), Number("abc"), Number(""), Number("  "));  // 12.5 NaN 0 0
console.log(NaN === NaN, Number.isNaN(Number("abc")));      // false true
console.log(typeof 5, typeof "5", typeof [], typeof null, typeof undefined, Array.isArray([]));  // number string object object undefined true

function readAge(text) {
  const age = Number(text);
  if (Number.isNaN(age)) {
    throw new Error(`not a number: ${text}`);
  }
  return age;
}

try {
  readAge("ten");
} catch (error) {
  console.log("caught:", error.message);                    // caught: not a number: ten
}

// ---------------------------------------------------------------------------
// 10. Common mistakes, Python vs JS / Kesalahan umum
// EN: - == instead of ===.
//     - "5" + 2 is "52". Convert first: Number(text).
//     - Number("") is 0, not an error. Check for empty text yourself.
//     - if (array) is always true. Check array.length.
//     - An arrow function with { } but without return gives undefined.
//     - A const inside { } doesn't exist outside of it.
// ID: - == alih-alih ===.
//     - "5" + 2 adalah "52". Ubah dulu: Number(teks).
//     - Number("") adalah 0, bukan error. Periksa sendiri teks yang kosong.
//     - if (array) selalu true. Periksa array.length.
//     - Arrow function dengan { } tapi tanpa return memberi undefined.
//     - const di dalam { } tidak ada di luarnya.
// ---------------------------------------------------------------------------
