/*
JavaScript 03 - Exercises (UNSOLVED) / Latihan (BELUM DIKERJAKAN)
=================================================================
EN: Write your code inside the empty functions, then run:  node async_exercises_unsolved.js
    The checker starts a small server on your own computer. No internet needed.
ID: Tulis kodemu di dalam fungsi yang masih kosong, lalu jalankan:  node async_exercises_unsolved.js
    Checker-nya menjalankan server kecil di komputermu sendiri. Tidak butuh internet.

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
Save your answers as async_exercises_solved.js. / Simpan jawabanmu sebagai async_exercises_solved.js.

The server / Server-nya:
    GET  /api/students            all students, or with ?city=Malang only some
    GET  /api/students/2          { id: 2, name: "Budi", city: "Malang" }, or 404
    POST /api/risk                { study_hours, attendance }  ->  { risk, level }, or 400 with { errors: [...] }
`base` is the start of the address, for example / adalah awal alamatnya, misalnya  http://127.0.0.1:8001
*/
import { check, throws, using } from "../checker.js";
import { startServer } from "./test_server.js";

// ---------------------------------------------------------------------------
// LEVEL 1 - WARM UP
// ---------------------------------------------------------------------------

/*
Exercise 1 / Soal 1: Wait.
EN: Return a promise that becomes `value` after `ms` milliseconds.
ID: Kembalikan promise yang menjadi `value` setelah `ms` milidetik.
Example / Contoh:  await wait(500, "tea")  ->  "tea", half a second later / setengah detik kemudian
*/
function wait(ms, value) {
  // your code here / kodemu di sini
}

/*
Exercise 2 / Soal 2: Get data, or say what is wrong.
EN: Ask the address and return its JSON as data. If the status isn't 200-299, throw an Error "HTTP <status>".
ID: Minta alamat itu dan kembalikan JSON-nya sebagai data. Kalau statusnya bukan 200-299, lempar Error "HTTP <status>".
Example / Contoh:  a page that doesn't exist / halaman yang tidak ada  ->  Error "HTTP 404"
*/
async function getJson(url) {
  // your code here / kodemu di sini
}

/*
Exercise 3 / Soal 3: An address with filters.
EN: Return `<base>/api/students?...` with all filters, made with URLSearchParams. Skip filters that are "" or null. No filters
    left -> no "?". This function isn't async.
ID: Kembalikan `<base>/api/students?...` dengan semua filter, dibuat dengan URLSearchParams. Lewati filter yang "" atau null.
    Tidak ada filter yang tersisa -> tanpa "?". Fungsi ini tidak async.
Example / Contoh:  studentsUrl("http://x", { city: "Malang", name: "" })  ->  "http://x/api/students?city=Malang"
*/
function studentsUrl(base, filters) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 2 - CORE PRACTICE
// ---------------------------------------------------------------------------

/*
Exercise 4 / Soal 4: Send data.
EN: Send `data` as JSON with POST, with the header "Content-Type". Return { status, answer }: the status and the JSON that
    comes back. A 400 is a normal answer here, so don't throw.
ID: Kirim `data` sebagai JSON dengan POST, dengan header "Content-Type". Kembalikan { status, answer }: status dan JSON yang
    kembali. 400 adalah jawaban biasa di sini, jadi jangan melempar error.
*/
async function postJson(url, data) {
  // your code here / kodemu di sini
}

/*
Exercise 5 / Soal 5: The name, or a fallback.
EN: Return the name of the student with this id. Doesn't exist (404)? Then return "unknown". Any other problem, for example
    a server that is off, must still be an error. Tip: use getJson.
ID: Kembalikan nama mahasiswa dengan id ini. Tidak ada (404)? Kembalikan "unknown". Masalah lain, misalnya server yang mati,
    harus tetap menjadi error. Tip: pakai getJson.
*/
async function studentName(base, id) {
  // your code here / kodemu di sini
}

/*
Exercise 6 / Soal 6: All at the same time.
EN: load(id) returns a promise. Load all ids at the same time and return the results in the order of ids.
ID: load(id) mengembalikan promise. Muat semua id secara bersamaan dan kembalikan hasilnya sesuai urutan ids.
*/
async function loadAll(load, ids) {
  // your code here / kodemu di sini
}

/*
Exercise 7 / Soal 7: What worked, what failed.
EN: The same, but some may fail. Return { loaded, failed }: the results that arrived, and the IDS that failed, both in order.
ID: Sama, tapi sebagian bisa gagal. Kembalikan { loaded, failed }: hasil yang tiba, dan ID yang gagal, keduanya sesuai urutan.
*/
async function loadSome(load, ids) {
  // your code here / kodemu di sini
}

/*
Exercise 8 / Soal 8: Try again.
EN: task() returns a promise. Return its result. If it fails, try again, at most `times` times in total. Still failing? Throw
    the last error.
ID: task() mengembalikan promise. Kembalikan hasilnya. Kalau gagal, coba lagi, paling banyak `times` kali seluruhnya. Masih
    gagal? Lempar error yang terakhir.
*/
async function retry(task, times) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 3 - CHALLENGE
// ---------------------------------------------------------------------------

/*
Exercise 9 / Soal 9 (Challenge): An answer for every situation.
EN: Send the student to <base>/api/risk, but wait at most `ms`. Never throw. Return
        { ok: true, risk, level }                                   if it worked
        { ok: false, message: the errors joined with a space }      if the server answers with an error status
        { ok: false, message: "The server took too long." }         after ms
        { ok: false, message: "The server can't be reached." }      if there is no answer at all
ID: Kirim mahasiswa itu ke <base>/api/risk, tapi tunggu paling lama `ms`. Jangan pernah melempar error. Kembalikan salah satu
    dari empat bentuk di atas: berhasil, server menjawab dengan status error, terlalu lama, atau tidak ada jawaban sama sekali.
*/
async function askRisk(base, student, ms) {
  // your code here / kodemu di sini
}

/*
Exercise 10 / Soal 10 (Challenge): Only the newest answer.
EN: Someone types "su" and then "sura". The answer for "su" is slow and arrives last, and the page shows the wrong list. Return
    an async function search(text) that gives load(text), but null if search was called again in the meantime.
ID: Seseorang mengetik "su" lalu "sura". Jawaban untuk "su" lambat dan tiba paling akhir, sehingga halaman menampilkan daftar
    yang salah. Kembalikan fungsi async search(text) yang memberi load(text), tapi null kalau search sudah dipanggil lagi
    sementara itu.
*/
function newestOnly(load) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
// ---------------------------------------------------------------------------
const { base, stop } = await startServer();
const OFF = "http://127.0.0.1:1";
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const GOOD = { study_hours: 12, attendance: 95 };

let active = 0;
let most = 0;
async function load(id) {
  active += 1;
  most = Math.max(most, active);
  await pause(id === 1 ? 40 : 10);
  active -= 1;
  if (id < 0) throw new Error(`no ${id}`);
  return `item ${id}`;
}

const failing = (times) => {
  let count = 0;
  return async () => {
    count += 1;
    await pause(1);
    if (count <= times) throw new Error(`attempt ${count}`);
    return `done in attempt ${count}`;
  };
};

const slowFirst = async (text) => {
  await pause(text === "su" ? 60 : 10);
  return `list for ${text}`;
};

await check("JavaScript 03 - Waiting for Data", [
  [wait, [[[10, "tea"], "tea"], [[5, 0], 0], [[1, "x"], using("and wait(80) against wait(10)", () => Promise.race([wait(80, "slow"), wait(10, "fast")]), "fast")]]],
  [getJson, [[[`${base}/api/students/2`], { id: 2, name: "Budi", city: "Malang" }], [[`${base}/api/students/99`], throws("HTTP 404")], [[`${base}/api/broken`], throws("HTTP 500")]]],
  [studentsUrl, [[["http://x", { city: "Malang", name: "" }], "http://x/api/students?city=Malang"], [["http://x", {}], "http://x/api/students"], [["http://x", { city: null }], "http://x/api/students"], [["http://x", { q: "a & b", page: 0 }], "http://x/api/students?q=a+%26+b&page=0"]], { use: ["URLSearchParams"] }],
  [postJson, [[[`${base}/api/risk`, GOOD], { status: 200, answer: { risk: 0.12, level: "low" } }], [[`${base}/api/risk`, { attendance: 50 }], { status: 400, answer: { errors: ["study_hours is missing."] } }]], { use: ["headers"] }],
  [studentName, [[[base, 1], "Ani"], [[base, 99], "unknown"], [[OFF, 1], throws("fetch failed")]]],
  [loadAll, [[[load, [1, 2, 3]], ["item 1", "item 2", "item 3"]], [[load, []], []], [[load, [4, 5, 6]], using("how many at the same time", () => most, 3)], [[load, [1, -2]], throws("no -2")]]],
  [loadSome, [[[load, [1, -2, 3, -4]], { loaded: ["item 1", "item 3"], failed: [-2, -4] }], [[load, [2]], { loaded: ["item 2"], failed: [] }], [[load, []], { loaded: [], failed: [] }]]],
  [retry, [[[failing(2), 3], "done in attempt 3"], [[failing(5), 3], throws("attempt 3")], [[failing(0), 3], "done in attempt 1"], [[failing(1), 1], throws("attempt 1")]]],
  [askRisk, [[[base, GOOD, 3000], { ok: true, risk: 0.12, level: "low" }], [[base, {}, 3000], { ok: false, message: "study_hours is missing. attendance is missing." }], [[`${base}/slow`, GOOD, 100], { ok: false, message: "The server took too long." }], [[OFF, GOOD, 3000], { ok: false, message: "The server can't be reached." }]]],
  [newestOnly, [[[slowFirst], using("then search(su) and search(sura)", (search) => Promise.all([search("su"), search("sura")]), [null, "list for sura"])], [[slowFirst], using("then only search(sura)", (search) => search("sura"), "list for sura")], [[slowFirst], using("then two searches, one after the other", async (search) => [await search("su"), await search("sura")], ["list for su", "list for sura"])]]],
]);
stop();
