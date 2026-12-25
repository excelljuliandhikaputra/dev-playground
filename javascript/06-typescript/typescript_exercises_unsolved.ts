/*
JavaScript 06 - Exercises (UNSOLVED) / Latihan (BELUM DIKERJAKAN)
=================================================================
EN: Replace `unknown` with your types, add types to the parameters and results, and write the functions. Then run:
        node typescript_exercises_unsolved.ts
    The checker looks at both: does it work, and does TypeScript refuse wrong use? Don't use `any`.
ID: Ganti `unknown` dengan tipemu, tambahkan tipe pada parameter dan hasil, lalu tulis fungsinya. Lalu jalankan:
        node typescript_exercises_unsolved.ts
    Checker memeriksa keduanya: apakah jalan, dan apakah TypeScript menolak pemakaian yang salah? Jangan pakai `any`.

Red lines under empty functions are normal at the beginning. / Garis merah di bawah fungsi kosong itu normal di awal.
Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as typescript_exercises_solved.ts. / Simpan jawabanmu sebagai typescript_exercises_solved.ts.
*/
import { throws } from "../checker.js";
import { checkTypes } from "./type_checker.js";

// ---------------------------------------------------------------------------
// LEVEL 1 - WARM UP
// ---------------------------------------------------------------------------

/*
Exercise 1 / Soal 1: The shape of a student.
EN: A Student has a name (text), a score (number), and maybe a city (text).
ID: Seorang Student punya name (teks), score (angka), dan mungkin city (teks).
*/
export type Student = unknown;

/*
Exercise 2 / Soal 2: Passed?
EN: Takes a Student, gives true or false: is the score 60 or more?
ID: Menerima Student, memberi true atau false: apakah nilainya 60 atau lebih?
*/
export function passed(student) {
  // your code here / kodemu di sini
}

/*
Exercise 3 / Soal 3: The average, or nothing.
EN: Takes an array of numbers. Gives the average, or null for an empty array. The type of the result must say both.
ID: Menerima array berisi angka. Memberi rata-ratanya, atau null untuk array kosong. Tipe hasilnya harus menyebut keduanya.
*/
export function average(numbers) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 2 - CORE PRACTICE
// ---------------------------------------------------------------------------

/*
Exercise 4 / Soal 4: Only three words.
EN: A Level is "low", "medium" or "high", nothing else. levelOf takes a risk: 0.6 or more is "high", 0.3 or more is "medium".
ID: Level adalah "low", "medium", atau "high", tidak ada yang lain. levelOf menerima risiko: 0.6 ke atas "high", 0.3 ke atas
    "medium".
*/
export type Level = unknown;

export function levelOf(risk) {
  // your code here / kodemu di sini
}

/*
Exercise 5 / Soal 5: Three kinds of values.
EN: value is a text, a number, or an array of texts. Return:  "hello" -> "5 letters"    12 -> "number 12"    ["a", "b"] -> "2 items"
ID: value adalah teks, angka, atau array berisi teks. Kembalikan seperti contoh di atas.
*/
export function describe(value) {
  // your code here / kodemu di sini
}

/*
Exercise 6 / Soal 6: The answer of your API.
EN: An Answer is one of two shapes: { ok: true, risk, level } or { ok: false, message }. textOf gives "31% (medium)" or
    "Error: <message>".
ID: Answer adalah salah satu dari dua bentuk: { ok: true, risk, level } atau { ok: false, message }. textOf memberi
    "31% (medium)" atau "Error: <message>".
*/
export type Answer = unknown;

export function textOf(answer) {
  // your code here / kodemu di sini
}

/*
Exercise 7 / Soal 7: A function as a parameter.
EN: Return a new array with change(number) for every number. change takes a number and gives a number.
ID: Kembalikan array baru berisi change(number) untuk setiap angka. change menerima angka dan memberi angka.
*/
export function applyAll(numbers, change) {
  // your code here / kodemu di sini
}

/*
Exercise 8 / Soal 8: The first one, of any type.
EN: Return the first element of an array, or undefined. From an array of texts comes a text, from an array of numbers a number.
    You need a generic: <T>.
ID: Kembalikan elemen pertama sebuah array, atau undefined. Dari array berisi teks keluar teks, dari array berisi angka keluar
    angka. Kamu butuh generic: <T>.
*/
export function firstOf(items) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 3 - CHALLENGE
// ---------------------------------------------------------------------------

/*
Exercise 9 / Soal 9 (Challenge): Count anything.
EN: keyOf(item) gives a text for every item. Return an object: text -> how many items have it. It must work for items of any type,
    and keyOf must know that type.
ID: keyOf(item) memberi teks untuk setiap item. Kembalikan objek: teks -> berapa item yang memilikinya. Harus berfungsi untuk item
    bertipe apa pun, dan keyOf harus mengenal tipe itu.
Example / Contoh:  countBy(["a", "bb", "cc"], (word) => `${word.length}`)  ->  { "1": 1, "2": 2 }
*/
export function countBy(items, keyOf) {
  // your code here / kodemu di sini
}

/*
Exercise 10 / Soal 10 (Challenge): Don't trust the server.
EN: text is JSON from a server. If it really is a student (name is a text, score is a number), return { name, score } as a Student.
    Otherwise throw an Error "not a student". Start with:  const data: unknown = JSON.parse(text);
ID: text adalah JSON dari server. Kalau isinya memang mahasiswa (name berupa teks, score berupa angka), kembalikan { name, score }
    sebagai Student. Selain itu lempar Error "not a student". Mulai dengan:  const data: unknown = JSON.parse(text);
*/
export function parseStudent(text) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
// ---------------------------------------------------------------------------
await checkTypes("JavaScript 06 - TypeScript", import.meta.url, [
  {
    names: ["Student"],
    good: ['const s: my.Student = { name: "Ani", score: 90 };', 'const s: my.Student = { name: "Ani", score: 90, city: "Malang" };'],
    bad: ['const s: my.Student = { name: "Ani" };', 'const s: my.Student = { name: "Ani", score: "90" };', "const s: my.Student = { name: 5, score: 90 };", 'const s: my.Student = { name: "Ani", score: 90, city: 5 };', 'const s: my.Student = { name: "Ani", score: 90, age: 20 };'],
  },
  {
    names: ["passed"],
    run: [passed, [[[{ name: "Ani", score: 60 }], true], [[{ name: "Budi", score: 59.9 }], false]]],
    good: ['const ok: boolean = code.passed({ name: "Ani", score: 60 });'],
    bad: ['code.passed("Ani");', 'code.passed({ name: "Ani" });', 'const text: string = code.passed({ name: "Ani", score: 60 });'],
  },
  {
    names: ["average"],
    run: [average, [[[[80, 90]], 85], [[[]], null], [[[0]], 0]]],
    good: ["const result: number | null = code.average([1, 2]);"],
    bad: ["const result: number = code.average([1, 2]);", 'code.average(["1"]);', "code.average(5);"],
  },
  {
    names: ["Level", "levelOf"],
    run: [levelOf, [[[0.6], "high"], [[0.59], "medium"], [[0.3], "medium"], [[0.29], "low"]]],
    good: ["const level: my.Level = code.levelOf(0.5);", 'const all: my.Level[] = ["low", "medium", "high"];'],
    bad: ['const level: my.Level = "hihg";', 'code.levelOf("0.5");', 'if (code.levelOf(0.5) === "big") {}'],
  },
  {
    names: ["describe"],
    run: [describe, [[["hello"], "5 letters"], [[12], "number 12"], [[["a", "b"]], "2 items"], [[""], "0 letters"], [[0], "number 0"]]],
    good: ['const text: string = code.describe("a") + code.describe(1) + code.describe(["a"]);'],
    bad: ["code.describe(true);", "code.describe([1]);", 'const n: number = code.describe("a");'],
  },
  {
    names: ["Answer", "textOf"],
    run: [textOf, [[[{ ok: true, risk: 0.317, level: "medium" }], "32% (medium)"], [[{ ok: false, message: "HTTP 500" }], "Error: HTTP 500"], [[{ ok: true, risk: 0, level: "low" }], "0% (low)"]]],
    good: ['const a: my.Answer = { ok: true, risk: 0.3, level: "medium" };', 'const a: my.Answer = { ok: false, message: "off" };', "export const f = (a: my.Answer) => (a.ok ? a.risk : a.message);"],
    bad: ['const a: my.Answer = { ok: true, message: "off" };', 'const a: my.Answer = { ok: false, risk: 0.3, level: "low" };', 'const a: my.Answer = { ok: true, risk: 0.3, level: "big" };', "export const f = (a: my.Answer) => a.risk;", 'code.textOf("a");'],
  },
  {
    names: ["applyAll"],
    run: [applyAll, [[[[1, 2], (n: number) => n * 10], [10, 20]], [[[], (n: number) => n], []]]],
    good: ["const doubled: number[] = code.applyAll([1, 2], (n) => n * 2);"],
    bad: ['code.applyAll([1], (n) => "x");', 'code.applyAll(["a"], (n) => 1);', "code.applyAll([1], (n) => n.trim());", "const text: string[] = code.applyAll([1], (n) => n);"],
  },
  {
    names: ["firstOf"],
    run: [firstOf, [[[["a", "b"]], "a"], [[[7]], 7], [[[]], undefined]]],
    good: ['const text: string | undefined = code.firstOf(["a"]);', "const n: number | undefined = code.firstOf([1]);"],
    bad: ['const n: number | undefined = code.firstOf(["a"]);', 'const text: string = code.firstOf(["a"]);', "code.firstOf(5);"],
  },
  {
    names: ["countBy"],
    run: [countBy, [[[["a", "bb", "cc"], (word: string) => `${word.length}`], { 1: 1, 2: 2 }], [[[], (item: string) => item], {}]]],
    good: ['const counts: Record<string, number> = code.countBy([{ city: "Malang" }], (item) => item.city);', "code.countBy([1, 2], (n) => n.toFixed(0));"],
    bad: ["code.countBy([1, 2], (n) => n);", "code.countBy([1, 2], (n) => n.trim());", 'const text: string = code.countBy(["a"], (word) => word).a;'],
  },
  {
    names: ["parseStudent"],
    run: [parseStudent, [[['{"name": "Ani", "score": 90}'], { name: "Ani", score: 90 }], [['{"name": "Ani", "score": 90, "admin": true}'], { name: "Ani", score: 90 }], [['{"name": "Ani"}'], throws("not a student")], [['{"score": 5}'], throws("not a student")], [['{"name": "Ani", "score": "90"}'], throws("not a student")], [['{"name": 5, "score": 90}'], throws("not a student")], [["null"], throws("not a student")], [['"Ani"'], throws("not a student")]]],
    good: ['const s: my.Student = code.parseStudent("{}");'],
    bad: ["code.parseStudent(5);", 'const s: string = code.parseStudent("{}");'],
  },
]);
