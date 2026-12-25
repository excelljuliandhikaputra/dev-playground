/*
JavaScript 02 - Exercises (UNSOLVED) / Latihan (BELUM DIKERJAKAN)
=================================================================
EN: Write your code inside the empty functions, then run:  node arrays_exercises_unsolved.js
ID: Tulis kodemu di dalam fungsi yang masih kosong, lalu jalankan:  node arrays_exercises_unsolved.js

Rule / Aturan: never change the data you receive. / jangan pernah mengubah data yang kamu terima.
Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as arrays_exercises_solved.js. / Simpan jawabanmu sebagai arrays_exercises_solved.js.

A student looks like this / Seorang mahasiswa terlihat seperti ini:
    { name: "Ani", score: 90, city: "Surabaya" }
*/
import { check } from "../checker.js";

// ---------------------------------------------------------------------------
// LEVEL 1 - WARM UP
// ---------------------------------------------------------------------------

/*
Exercise 1 / Soal 1: Who passed?
EN: Return the names of all students with a score of 60 or more. No loop: use filter and map.
ID: Kembalikan nama semua mahasiswa dengan nilai 60 atau lebih. Tanpa loop: pakai filter dan map.
*/
function passingNames(students) {
  // your code here / kodemu di sini
}

/*
Exercise 2 / Soal 2: The average.
EN: Return the average of an array of numbers, rounded to 1 decimal. An empty array -> null.
ID: Kembalikan rata-rata array berisi angka, dibulatkan 1 desimal. Array kosong -> null.
*/
function average(numbers) {
  // your code here / kodemu di sini
}

/*
Exercise 3 / Soal 3: One student with a bonus.
EN: Return a NEW student with `points` added to the score, but never more than 100. All other keys stay.
ID: Kembalikan mahasiswa BARU dengan `points` ditambahkan ke nilainya, tapi tidak lebih dari 100. Semua key lain tetap.
Example / Contoh:  withBonus({ name: "Ani", score: 97 }, 5)  ->  { name: "Ani", score: 100 }
*/
function withBonus(student, points) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 2 - CORE PRACTICE
// ---------------------------------------------------------------------------

/*
Exercise 4 / Soal 4: Smallest first.
EN: Return a new array with the numbers from small to large. [10, 9, 100] -> [9, 10, 100]
ID: Kembalikan array baru dengan angka dari kecil ke besar. [10, 9, 100] -> [9, 10, 100]
*/
function smallestFirst(numbers) {
  // your code here / kodemu di sini
}

/*
Exercise 5 / Soal 5: The ranking.
EN: Return lines like "1. Citra (88)": the highest score first, on a tie in alphabetical order.
ID: Kembalikan baris seperti "1. Citra (88)": nilai tertinggi lebih dulu, kalau seri urut abjad.
*/
function ranking(students) {
  // your code here / kodemu di sini
}

/*
Exercise 6 / Soal 6: How many per city?
EN: Return an object with the number of students per city. A student without a city counts as "unknown".
ID: Kembalikan objek berisi jumlah mahasiswa per kota. Mahasiswa tanpa kota dihitung sebagai "unknown".
Example / Contoh:  ->  { Surabaya: 2, unknown: 1 }
*/
function countPerCity(students) {
  // your code here / kodemu di sini
}

/*
Exercise 7 / Soal 7: Data with holes.
EN: An API returns { user: { profile: { email: "..." } } }, but every part can be missing. Return the email, or "-".
ID: Sebuah API mengembalikan { user: { profile: { email: "..." } } }, tapi setiap bagiannya bisa tidak ada. Kembalikan
    email-nya, atau "-".
*/
function emailOf(answer) {
  // your code here / kodemu di sini
}

/*
Exercise 8 / Soal 8: An object as a table.
EN: Turn { tea: 4, rice: 10 } into lines "rice = 10", "tea = 4": the largest number first (no ties).
ID: Ubah { tea: 4, rice: 10 } menjadi baris "rice = 10", "tea = 4": angka terbesar lebih dulu (tidak ada seri).
*/
function toLines(object) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 3 - CHALLENGE
// ---------------------------------------------------------------------------

/*
Exercise 9 / Soal 9 (Challenge): Add to the cart.
EN: cart is an array of { name, amount }. Return a new cart in which `name` has `amount` more. Is it not in the cart yet?
    Then add it at the end. If the new amount is 0 or less, the item disappears.
ID: cart adalah array berisi { name, amount }. Kembalikan cart baru di mana `name` bertambah `amount`. Belum ada di cart?
    Tambahkan di akhir. Kalau jumlah barunya 0 atau kurang, barangnya hilang.
Example / Contoh:  addToCart([{ name: "tea", amount: 1 }], "tea", 2)  ->  [{ name: "tea", amount: 3 }]
*/
function addToCart(cart, name, amount) {
  // your code here / kodemu di sini
}

/*
Exercise 10 / Soal 10 (Challenge): The answer of an API.
EN: text is JSON with an array of students. Return { count, best, average }: the number of students, the name of the best
    one (the first on a tie), and the average score with 1 decimal. An empty array -> { count: 0, best: null, average: null }.
    Broken JSON, or JSON that isn't an array -> { error: "bad data" }.
ID: text adalah JSON berisi array mahasiswa. Kembalikan { count, best, average }: jumlah mahasiswa, nama yang terbaik (yang
    pertama kalau seri), dan rata-rata nilai dengan 1 desimal. Array kosong -> { count: 0, best: null, average: null }.
    JSON yang rusak, atau JSON yang bukan array -> { error: "bad data" }.
*/
function summary(text) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
// ---------------------------------------------------------------------------
const GROUP = [
  { name: "Budi", score: 55, city: "Malang" },
  { name: "Citra", score: 88, city: "Surabaya" },
  { name: "Dewi", score: 9 },
  { name: "Adi", score: 88, city: "Surabaya" },
  { name: "Eka", score: 60, city: null },
];
const CART = [{ name: "tea", amount: 1 }, { name: "rice", amount: 2 }];

await check("JavaScript 02 - Arrays and Objects", [
  [passingNames, [[[GROUP], ["Citra", "Adi", "Eka"]], [[[]], []], [[[{ name: "A", score: 59.9 }]], []]], { use: ["filter", "map"], avoid: ["for"] }],
  [average, [[[[80, 90, 90]], 86.7], [[[5]], 5], [[[]], null], [[[0, 0]], 0], [[[70, 75]], 72.5]]],
  [withBonus, [[[{ name: "Ani", score: 97 }, 5], { name: "Ani", score: 100 }], [[{ name: "Budi", score: 50, city: "Malang" }, 5], { name: "Budi", score: 55, city: "Malang" }], [[{ score: 90 }, 10], { score: 100 }]]],
  [smallestFirst, [[[[10, 9, 100]], [9, 10, 100]], [[[]], []], [[[3, -1, 2]], [-1, 2, 3]], [[[5, 5, 1]], [1, 5, 5]]]],
  [ranking, [[[GROUP], ["1. Adi (88)", "2. Citra (88)", "3. Eka (60)", "4. Budi (55)", "5. Dewi (9)"]], [[[]], []]]],
  [countPerCity, [[[GROUP], { Malang: 1, Surabaya: 2, unknown: 2 }], [[[]], {}]]],
  [emailOf, [[[{ user: { profile: { email: "ani@example.com" } } }], "ani@example.com"], [[{ user: { profile: {} } }], "-"], [[{ user: {} }], "-"], [[{}], "-"], [[null], "-"]]],
  [toLines, [[[{ tea: 4, rice: 10 }], ["rice = 10", "tea = 4"]], [[{}], []], [[{ a: 9, b: 100, c: 20 }], ["b = 100", "c = 20", "a = 9"]]]],
  [addToCart, [[[CART, "tea", 2], [{ name: "tea", amount: 3 }, { name: "rice", amount: 2 }]], [[CART, "egg", 6], [...CART, { name: "egg", amount: 6 }]], [[CART, "rice", -2], [{ name: "tea", amount: 1 }]], [[CART, "tea", -5], [{ name: "rice", amount: 2 }]], [[[], "egg", 1], [{ name: "egg", amount: 1 }]], [[CART, "egg", 0], CART]]],
  [summary, [[[JSON.stringify(GROUP)], { count: 5, best: "Citra", average: 60 }], [["[]"], { count: 0, best: null, average: null }], [["[{"], { error: "bad data" }], [['{"name": "Ani"}'], { error: "bad data" }], [["null"], { error: "bad data" }], [['[{"name": "A", "score": 1}, {"name": "B", "score": 2}, {"name": "C", "score": 2}]'], { count: 3, best: "B", average: 1.7 }]]],
]);
