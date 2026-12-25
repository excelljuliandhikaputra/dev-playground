/*
JavaScript 02 - Arrays and Objects
JavaScript 02 - Array dan Objek
==================================
EN: Everything that a web page receives from an API is an array of objects. Here you learn to filter, change, sort and
    count them.
ID: Semua yang diterima halaman web dari API adalah array berisi objek. Di sini kamu belajar menyaring, mengubah,
    mengurutkan, dan menghitungnya.

    1. Objects: the dict of JavaScript    | Objek: dict-nya JavaScript
    2. Walking through an object          | Berjalan melewati objek
    3. map and filter                     | map dan filter
    4. find, some, every, includes        | find, some, every, includes
    5. reduce: many values into one       | reduce: banyak nilai jadi satu
    6. sort and its trap                  | sort dan jebakannya
    7. Destructuring                      | Destructuring
    8. Spread: copy and change            | Spread: menyalin dan mengubah
    9. ?. for data with holes             | ?. untuk data yang berlubang
   10. JSON, and common mistakes          | JSON, dan kesalahan umum

Run this file:  node arrays_basics.js
*/

// ---------------------------------------------------------------------------
// 1. Objects: the dict of JavaScript
// EN: Keys need no quotes. Read with a dot, or with [ ] if the key is in a variable. An unknown key gives undefined.
// ID: Key tidak butuh tanda kutip. Baca dengan titik, atau dengan [ ] kalau key-nya ada di variabel. Key yang tidak
//     ada memberi undefined.
// ---------------------------------------------------------------------------
const ani = { name: "Ani", score: 90, city: "Surabaya" };
const key = "city";
console.log(ani.name, ani[key], ani.age);                   // Ani Surabaya undefined
ani.score = 95;
ani.year = 2;
console.log(ani);                                           // { name: 'Ani', score: 95, city: 'Surabaya', year: 2 }
console.log("year" in ani, Object.keys(ani).length);        // true 4

// ---------------------------------------------------------------------------
// 2. Walking through an object
// EN: for...of doesn't work on an object. Object.entries gives an array of [key, value], like items() in Python.
// ID: for...of tidak bisa dipakai pada objek. Object.entries memberi array berisi [key, value], seperti items() di Python.
// ---------------------------------------------------------------------------
const stock = { tea: 4, rice: 10 };
for (const [item, amount] of Object.entries(stock)) {
  console.log(item, amount);
  // tea 4
  // rice 10
}
console.log(Object.keys(stock), Object.values(stock));      // [ 'tea', 'rice' ] [ 4, 10 ]

// ---------------------------------------------------------------------------
// 3. map and filter
// EN: map changes every element, filter keeps some of them. Both give a NEW array. Together they are the list
//     comprehension of Python: [s["name"] for s in students if s["score"] >= 60]
// ID: map mengubah setiap elemen, filter mempertahankan sebagian. Keduanya memberi array BARU. Bersama-sama, mereka
//     adalah list comprehension-nya Python: [s["name"] for s in students if s["score"] >= 60]
// ---------------------------------------------------------------------------
const students = [
  { name: "Budi", score: 55 },
  { name: "Citra", score: 88 },
  { name: "Dewi", score: 9 },
  { name: "Adi", score: 88 },
];
console.log(students.map((student) => student.score));      // [ 55, 88, 9, 88 ]
console.log(students.filter((student) => student.score >= 60).map((student) => student.name));  // [ 'Citra', 'Adi' ]
// EN: To return an object from a short arrow, put it in ( ): otherwise { } is read as a block.
// ID: Untuk mengembalikan objek dari arrow pendek, taruh di dalam ( ): kalau tidak, { } dibaca sebagai blok.
console.log([1, 2].map((n) => ({ id: n })));                // [ { id: 1 }, { id: 2 } ]

// ---------------------------------------------------------------------------
// 4. find, some, every, includes
// EN: find gives the first match or undefined. some = any(), every = all().
// ID: find memberi yang pertama cocok atau undefined. some = any(), every = all().
// ---------------------------------------------------------------------------
console.log(students.find((student) => student.name === "Dewi"), students.find((student) => student.name === "Zaki"));  // { name: 'Dewi', score: 9 } undefined
console.log(students.some((student) => student.score > 80), students.every((student) => student.score > 80));  // true false
console.log(["a", "b"].includes("b"), ["a", "b"].indexOf("z"));  // true -1

// ---------------------------------------------------------------------------
// 5. reduce: many values into one
// EN: reduce((result so far, element) => new result, start value). ALWAYS give the start value: without it, an empty
//     array crashes. A normal for...of loop is just as good.
// ID: reduce((hasil sejauh ini, elemen) => hasil baru, nilai awal). SELALU tulis nilai awalnya: tanpa itu, array kosong
//     membuat crash. Loop for...of biasa sama bagusnya.
// ---------------------------------------------------------------------------
console.log([5, 10, 20].reduce((sum, n) => sum + n, 0));    // 35
const letters = {};
for (const letter of "banana") {
  letters[letter] = (letters[letter] ?? 0) + 1;
}
console.log(letters);                                       // { b: 1, a: 3, n: 2 }
console.log(Math.max(...[3, 9, 4]), Math.max(...[]));       // 9 -Infinity

// ---------------------------------------------------------------------------
// 6. sort and its trap
// EN: Without a function, sort compares TEXT: 10 comes before 9. Give a function that returns a negative number if a
//     should come first. sort also changes the array itself. toSorted gives a new one (Node 20 or newer).
// ID: Tanpa fungsi, sort membandingkan TEKS: 10 datang sebelum 9. Beri fungsi yang mengembalikan angka negatif kalau a
//     harus lebih dulu. sort juga mengubah array-nya sendiri. toSorted memberi array baru (Node 20 ke atas).
// ---------------------------------------------------------------------------
console.log([10, 9, 100].toSorted());                       // [ 10, 100, 9 ]
console.log([10, 9, 100].toSorted((a, b) => a - b), [10, 9, 100].toSorted((a, b) => b - a));  // [ 9, 10, 100 ] [ 100, 10, 9 ]
console.log(["budi", "Ani"].toSorted(), ["budi", "Ani"].toSorted((a, b) => a.localeCompare(b)));  // [ 'Ani', 'budi' ] [ 'Ani', 'budi' ]
// EN: Two rules: if the first difference is 0, || goes on with the second. / ID: Dua aturan: kalau selisih pertama 0, || lanjut ke yang kedua.
const ranked = students.toSorted((a, b) => b.score - a.score || a.name.localeCompare(b.name));
console.log(ranked.map((student) => student.name));         // [ 'Adi', 'Citra', 'Budi', 'Dewi' ]

// ---------------------------------------------------------------------------
// 7. Destructuring
// EN: Take values out of an object by NAME, out of an array by POSITION. Also in the parameters of a function.
// ID: Mengambil nilai dari objek berdasarkan NAMA, dari array berdasarkan POSISI. Bisa juga di parameter fungsi.
// ---------------------------------------------------------------------------
const { name, score } = students[1];
const [first, ...others] = [1, 2, 3];
console.log(name, score, first, others);                    // Citra 88 1 [ 2, 3 ]
const label = ({ name, score }) => `${name}: ${score}`;
console.log(label(students[0]));                            // Budi: 55

// ---------------------------------------------------------------------------
// 8. Spread: copy and change
// EN: { ...old, score: 60 } copies all keys, and the last one wins. [...a, ...b] glues arrays together.
//     Careful: an object inside the object is not copied, both share it.
// ID: { ...lama, score: 60 } menyalin semua key, dan yang terakhir menang. [...a, ...b] menggabungkan array.
//     Hati-hati: objek di dalam objek tidak ikut disalin, keduanya memakainya bersama.
// ---------------------------------------------------------------------------
const better = { ...students[0], score: 60 };
console.log(better, students[0].score);                     // { name: 'Budi', score: 60 } 55
console.log([...[1, 2], 3, ...[4]]);                        // [ 1, 2, 3, 4 ]

// ---------------------------------------------------------------------------
// 9. ?. for data with holes
// EN: Reading a key of undefined crashes: the most famous error of JavaScript. a?.b stops and gives undefined.
// ID: Membaca key dari undefined membuat crash: error paling terkenal di JavaScript. a?.b berhenti dan memberi undefined.
// ---------------------------------------------------------------------------
const user = { name: "Eka" };
try {
  console.log(user.address.city);
} catch (error) {
  console.log(error.message);                               // Cannot read properties of undefined (reading 'city')
}
console.log(user.address?.city, user.address?.city ?? "unknown");  // undefined unknown

// ---------------------------------------------------------------------------
// 10. JSON, and common mistakes / JSON, dan kesalahan umum
// EN: JSON.stringify makes text, JSON.parse makes data. Broken text throws a SyntaxError.
//     - Forgetting `return` in map((x) => { ... }) gives an array of undefined.
//     - sort without a function on numbers.
//     - Two objects with the same content are not ===. Compare a key, for example the id.
//     - const b = a doesn't copy, exactly like in Python.
// ID: JSON.stringify membuat teks, JSON.parse membuat data. Teks yang rusak melempar SyntaxError.
//     - Lupa `return` di map((x) => { ... }) memberi array berisi undefined.
//     - sort tanpa fungsi pada angka.
//     - Dua objek dengan isi yang sama tidak ===. Bandingkan salah satu key-nya, misalnya id.
//     - const b = a tidak menyalin, persis seperti di Python.
// ---------------------------------------------------------------------------
const text = JSON.stringify({ name: "Ani", marks: [80, 90] });
console.log(text, JSON.parse(text).marks[1]);               // {"name":"Ani","marks":[80,90]} 90
console.log({ id: 1 } === { id: 1 });                       // false
