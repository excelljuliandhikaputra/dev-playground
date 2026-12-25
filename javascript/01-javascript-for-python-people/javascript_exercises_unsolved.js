/*
JavaScript 01 - Exercises (UNSOLVED) / Latihan (BELUM DIKERJAKAN)
=================================================================
EN - How to use:
    1. Write your code inside the empty functions.
    2. Run:  node javascript_exercises_unsolved.js
       [TODO] = not started, [FAIL] = wrong, [PASS] = correct, [RULE] = right answer, but a rule was broken
ID - Cara pakai:
    1. Tulis kodemu di dalam fungsi yang masih kosong.
    2. Jalankan:  node javascript_exercises_unsolved.js
       [TODO] = belum dikerjakan, [FAIL] = salah, [PASS] = benar, [RULE] = benar, tapi ada aturan yang dilanggar

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as javascript_exercises_solved.js. / Simpan jawabanmu sebagai javascript_exercises_solved.js.
*/
import { check, throws } from "../checker.js";

// ---------------------------------------------------------------------------
// LEVEL 1 - WARM UP
// ---------------------------------------------------------------------------

/*
Exercise 1 / Soal 1: Hello!
EN: Return "Hi, I'm <name> from <city>!". Without a city, use "Surabaya". Use a template literal.
ID: Kembalikan "Hi, I'm <name> from <city>!". Tanpa kota, pakai "Surabaya". Pakai template literal.
Example / Contoh:  introduce("Ani", "Malang")  ->  "Hi, I'm Ani from Malang!"
*/
function introduce(name, city = "Surabaya") {
  // your code here / kodemu di sini
}

/*
Exercise 2 / Soal 2: Grades again.
EN: 85 or more "A", 70 or more "B", 60 or more "C", otherwise "E". Mind the decimals: 84.5 is a "B".
ID: 85 ke atas "A", 70 ke atas "B", 60 ke atas "C", selain itu "E". Perhatikan desimal: 84.5 adalah "B".
*/
function gradeOf(score) {
  // your code here / kodemu di sini
}

/*
Exercise 3 / Soal 3: The bill.
EN: Return the sum of an array of prices. An empty array -> 0.
ID: Kembalikan jumlah dari array berisi harga. Array kosong -> 0.
Example / Contoh:  totalPrice([12000, 5000])  ->  17000
*/
function totalPrice(prices) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 2 - CORE PRACTICE
// ---------------------------------------------------------------------------

/*
Exercise 4 / Soal 4: Text from a form.
EN: Everything a user types is text. Return it as a number. Not a number, or nothing but spaces -> null.
ID: Semua yang diketik pengguna adalah teks. Kembalikan sebagai angka. Bukan angka, atau hanya spasi -> null.
Examples / Contoh:  toNumber(" 12.5 ")  ->  12.5      toNumber("abc")  ->  null      toNumber("")  ->  null
*/
function toNumber(text) {
  // your code here / kodemu di sini
}

/*
Exercise 5 / Soal 5: Percent.
EN: Return how many percent `part` is of `whole`, as a NUMBER with 1 decimal. If whole is 0 -> 0.
ID: Kembalikan berapa persen `part` dari `whole`, sebagai NUMBER dengan 1 desimal. Kalau whole 0 -> 0.
Example / Contoh:  percent(2, 3)  ->  66.7
*/
function percent(part, whole) {
  // your code here / kodemu di sini
}

/*
Exercise 6 / Soal 6: Initials.
EN: Return the first letter of every word as capitals. Extra spaces don't matter.
ID: Kembalikan huruf pertama setiap kata sebagai huruf besar. Spasi berlebih tidak berpengaruh.
Example / Contoh:  initials("  ani putri wijaya ")  ->  "APW"
*/
function initials(fullName) {
  // your code here / kodemu di sini
}

/*
Exercise 7 / Soal 7: What is this?
EN: Return the type as text: "number", "string", "boolean", "undefined", "object", but also "array" for an array, "null"
    for null, and "not a number" for NaN.
ID: Kembalikan tipenya sebagai teks: "number", "string", "boolean", "undefined", "object", tapi juga "array" untuk array,
    "null" untuk null, dan "not a number" untuk NaN.
*/
function typeName(value) {
  // your code here / kodemu di sini
}

/*
Exercise 8 / Soal 8: The missing discount.
EN: Return price minus discount. If no discount is given (undefined or null), it is 1000. But a discount of 0 means: no
    discount! Never return less than 0.
ID: Kembalikan price dikurangi discount. Kalau discount tidak diberikan (undefined atau null), nilainya 1000. Tapi discount
    0 berarti: tanpa diskon! Jangan pernah mengembalikan kurang dari 0.
Examples / Contoh:  payable(5000)  ->  4000      payable(5000, 0)  ->  5000      payable(500, null)  ->  0
*/
function payable(price, discount) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 3 - CHALLENGE
// ---------------------------------------------------------------------------

/*
Exercise 9 / Soal 9 (Challenge): Complain on purpose.
EN: Read a line "name: score" and return [name, score]. Spaces don't matter. Throw an Error with
        "no colon" in the message if there isn't exactly one ":",
        "bad score" if the score is empty or not a number from 0 to 100.
ID: Baca baris "nama: nilai" lalu kembalikan [nama, nilai]. Spasi tidak berpengaruh. Lempar Error dengan pesan yang berisi
        "no colon" kalau tidak ada tepat satu ":",
        "bad score" kalau nilainya kosong atau bukan angka dari 0 sampai 100.
Example / Contoh:  parseLine("Ani : 90")  ->  ["Ani", 90]
*/
function parseLine(line) {
  // your code here / kodemu di sini
}

/*
Exercise 10 / Soal 10 (Challenge): The receipt.
EN: items is an array of [name, amount, price]. Return an array of lines: the name padded with "." to 10 characters, then
    amount * price padded with spaces on the left to 8. The last line is the same for "TOTAL".
ID: items adalah array berisi [nama, jumlah, harga]. Kembalikan array berisi baris: nama yang ditambah "." sampai 10
    karakter, lalu jumlah * harga yang ditambah spasi di kiri sampai 8 karakter. Baris terakhir sama, untuk "TOTAL".
Example / Contoh:  receipt([["tea", 2, 3000]])  ->  ["tea.......    6000", "TOTAL.....    6000"]
*/
function receipt(items) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
// ---------------------------------------------------------------------------
await check("JavaScript 01 - JavaScript for Python People", [
  [introduce, [[["Ani", "Malang"], "Hi, I'm Ani from Malang!"], [["Budi"], "Hi, I'm Budi from Surabaya!"]], { use: ["`"] }],
  [gradeOf, [[[85], "A"], [[84.5], "B"], [[70], "B"], [[69.9], "C"], [[60], "C"], [[59.9], "E"], [[100], "A"], [[0], "E"]]],
  [totalPrice, [[[[12000, 5000]], 17000], [[[]], 0], [[[1, 2, 3]], 6]]],
  [toNumber, [[[" 12.5 "], 12.5], [["abc"], null], [[""], null], [["   "], null], [["0"], 0], [["-3"], -3], [["12 kg"], null]]],
  [percent, [[[2, 3], 66.7], [[1, 4], 25], [[5, 0], 0], [[0, 9], 0], [[1, 3], 33.3], [[3, 2], 150]]],
  [initials, [[["  ani putri wijaya "], "APW"], [["Budi"], "B"], [["a   b"], "AB"], [["   "], ""]]],
  [typeName, [[[5], "number"], [["5"], "string"], [[true], "boolean"], [[undefined], "undefined"], [[{}], "object"], [[[]], "array"], [[null], "null"], [[NaN], "not a number"], [["abc"], "string"]]],
  [payable, [[[5000], 4000], [[5000, 0], 5000], [[500, null], 0], [[5000, 700], 4300], [[1000, 1000], 0], [[300, 301], 0]], { use: ["??"] }],
  [parseLine, [[["Ani : 90"], ["Ani", 90]], [["Budi:0"], ["Budi", 0]], [["Citra:100"], ["Citra", 100]], [["Dewi 90"], throws("no colon")], [["a:b:c"], throws("no colon")], [["Eka:"], throws("bad score")], [["Eka: x"], throws("bad score")], [["Eka: 101"], throws("bad score")], [["Eka: -1"], throws("bad score")]]],
  [receipt, [[[[["tea", 2, 3000]]], ["tea.......    6000", "TOTAL.....    6000"]], [[[["rice", 1, 12000], ["egg", 3, 2500]]], ["rice......   12000", "egg.......    7500", "TOTAL.....   19500"]], [[[]], ["TOTAL.....       0"]]]],
]);
