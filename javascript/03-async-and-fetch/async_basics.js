/*
JavaScript 03 - Waiting for Data: async and fetch
JavaScript 03 - Menunggu Data: async dan fetch
=================================================
EN: A web page must keep working while it waits for a server. That is why JavaScript never stands still to wait. This
    file starts its own small server (test_server.js), so you need no internet.
ID: Halaman web harus tetap bisa dipakai selama menunggu server. Karena itu JavaScript tidak pernah berhenti untuk
    menunggu. File ini menjalankan server kecilnya sendiri (test_server.js), jadi kamu tidak butuh internet.

    1. JavaScript doesn't wait            | JavaScript tidak menunggu
    2. A promise: a value for later       | Promise: nilai untuk nanti
    3. async and await                    | async dan await
    4. The forgotten await                | await yang terlupa
    5. fetch: ask a server                | fetch: bertanya ke server
    6. 404 is not an error for fetch      | 404 bukan error bagi fetch
    7. Sending data with POST             | Mengirim data dengan POST
    8. Safe addresses: URLSearchParams    | Alamat yang aman: URLSearchParams
    9. Several requests at once           | Beberapa permintaan sekaligus
   10. Too slow, and common mistakes      | Terlalu lama, dan kesalahan umum

Run this file:  node async_basics.js
*/
import { startServer } from "./test_server.js";

const { base, stop } = await startServer();

// ---------------------------------------------------------------------------
// 1. JavaScript doesn't wait
// EN: setTimeout(function, ms) says: run this later. The program goes on immediately. So "second" is printed first!
// ID: setTimeout(fungsi, ms) berarti: jalankan ini nanti. Programnya langsung lanjut. Jadi "second" tercetak lebih dulu!
// ---------------------------------------------------------------------------
const order = [];
setTimeout(() => order.push("first line, but later"), 20);
order.push("second line");
await new Promise((resolve) => setTimeout(resolve, 40));
console.log(order);                                         // [ 'second line', 'first line, but later' ]

// ---------------------------------------------------------------------------
// 2. A promise: a value for later
// EN: A promise is like the number you get at a food stall: not the food, but it will become the food. You make one by
//     calling resolve(value) when it is ready, or reject(error) when it failed.
// ID: Promise itu seperti nomor antrean di warung: bukan makanannya, tapi nanti menjadi makanan. Kamu membuatnya dengan
//     memanggil resolve(nilai) saat sudah siap, atau reject(error) saat gagal.
// ---------------------------------------------------------------------------
function cook(food, ms) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (food === "stone") {
        reject(new Error("can't cook that"));
      } else {
        resolve(`${food} is ready`);
      }
    }, ms);
  });
}
console.log(cook("rice", 5));                               // Promise { <pending> }

// ---------------------------------------------------------------------------
// 3. async and await
// EN: await = wait here until the promise has its value. It is allowed in a function that is marked async (and at the
//     top level of a module). While you wait, the rest of the page keeps working. An async function always returns a promise.
// ID: await = tunggu di sini sampai promise-nya punya nilai. Boleh dipakai di fungsi yang ditandai async (dan di tingkat
//     teratas module). Selama menunggu, bagian lain halaman tetap jalan. Fungsi async selalu mengembalikan promise.
// ---------------------------------------------------------------------------
async function lunch() {
  const rice = await cook("rice", 5);
  const egg = await cook("egg", 5);
  return [rice, egg];
}
console.log(await lunch());                                 // [ 'rice is ready', 'egg is ready' ]
try {
  await cook("stone", 5);
} catch (error) {
  console.log("caught:", error.message);                    // caught: can't cook that
}

// ---------------------------------------------------------------------------
// 4. The forgotten await
// EN: The most common mistake. If you see [object Promise], Promise { ... } or undefined where you expected data: an
//     await is missing.
// ID: Kesalahan yang paling sering. Kalau kamu melihat [object Promise], Promise { ... }, atau undefined di tempat yang
//     seharusnya berisi data: ada await yang kurang.
// ---------------------------------------------------------------------------
const plate = lunch();
console.log(`${plate}`, plate.length);                      // [object Promise] undefined
console.log((await plate).length);                          // 2

// ---------------------------------------------------------------------------
// 5. fetch: ask a server
// EN: Two awaits: first the answer arrives (status), then its content is read. json() turns the text into data.
// ID: Dua await: pertama jawabannya tiba (status), lalu isinya dibaca. json() mengubah teksnya menjadi data.
// ---------------------------------------------------------------------------
const response = await fetch(`${base}/api/students/2`);
console.log(response.status, response.ok);                  // 200 true
const student = await response.json();
console.log(student.name);                                  // Budi

// ---------------------------------------------------------------------------
// 6. 404 is not an error for fetch
// EN: fetch only throws if there is no answer at all (server off, no network). 404 and 500 ARE answers. So check
//     response.ok (true for 200-299) yourself.
// ID: fetch hanya melempar error kalau tidak ada jawaban sama sekali (server mati, tidak ada jaringan). 404 dan 500 ITU
//     jawaban. Jadi periksa sendiri response.ok (true untuk 200-299).
// ---------------------------------------------------------------------------
const missing = await fetch(`${base}/api/students/99`);
console.log(missing.ok, missing.status, await missing.json());  // false 404 { errors: [ 'Not found.' ] }
try {
  await fetch("http://127.0.0.1:1/");
} catch (error) {
  console.log(error.name);                                  // TypeError
} finally {
  console.log("finally always runs");                       // finally always runs
}

// ---------------------------------------------------------------------------
// 7. Sending data with POST
// EN: The body must be text: JSON.stringify. The header tells the server what kind of text it is.
// ID: Body harus berupa teks: JSON.stringify. Header memberi tahu server jenis teksnya.
// ---------------------------------------------------------------------------
const posted = await fetch(`${base}/api/risk`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ study_hours: 12, attendance: 95 }),
});
console.log(await posted.json());                           // { risk: 0.12, level: 'low' }

// ---------------------------------------------------------------------------
// 8. Safe addresses: URLSearchParams
// EN: A space or & in a value breaks a hand-made address. URLSearchParams writes them in a safe way.
// ID: Spasi atau & di dalam nilai merusak alamat buatan tangan. URLSearchParams menuliskannya dengan aman.
// ---------------------------------------------------------------------------
const params = new URLSearchParams({ city: "Sura & baya" });
params.set("page", 2);
console.log(params.toString());                             // city=Sura+%26+baya&page=2
const people = await (await fetch(`${base}/api/students?${new URLSearchParams({ city: "Malang" })}`)).json();
console.log(people);                                        // [ { id: 2, name: 'Budi', city: 'Malang' } ]

// ---------------------------------------------------------------------------
// 9. Several requests at once
// EN: await in a loop = one after the other. Promise.all starts all of them and waits for the last one. If one fails,
//     Promise.all fails. Promise.allSettled never fails: it tells you what happened to each.
// ID: await di dalam loop = satu per satu. Promise.all memulai semuanya dan menunggu yang terakhir. Kalau satu gagal,
//     Promise.all gagal. Promise.allSettled tidak pernah gagal: ia melaporkan nasib masing-masing.
// ---------------------------------------------------------------------------
let start = Date.now();
for (const food of ["rice", "egg", "tea"]) {
  await cook(food, 100);
}
const oneByOne = Date.now() - start;
start = Date.now();
const all = await Promise.all(["rice", "egg", "tea"].map((food) => cook(food, 100)));
console.log(all, "faster:", Date.now() - start < oneByOne / 2);  // [ 'rice is ready', 'egg is ready', 'tea is ready' ] faster: true
const settled = await Promise.allSettled([cook("rice", 5), cook("stone", 5)]);
console.log(settled[0]);                                    // { status: 'fulfilled', value: 'rice is ready' }
console.log(settled[1].status, settled[1].reason.message);  // rejected can't cook that

// ---------------------------------------------------------------------------
// 10. Too slow, and common mistakes / Terlalu lama, dan kesalahan umum
// EN: AbortSignal.timeout(ms) stops the request after ms. The error is then called TimeoutError.
//     - Forgetting await, also in front of response.json().
//     - Not checking response.ok.
//     - await inside map: map gives an array of promises, so put Promise.all around it.
//     - await inside forEach: forEach doesn't wait. Use for...of.
//     - No catch: the user sees a page that does nothing.
// ID: AbortSignal.timeout(ms) menghentikan permintaan setelah ms. Error-nya bernama TimeoutError.
//     - Lupa await, juga di depan response.json().
//     - Tidak memeriksa response.ok.
//     - await di dalam map: map memberi array berisi promise, jadi bungkus dengan Promise.all.
//     - await di dalam forEach: forEach tidak menunggu. Pakai for...of.
//     - Tanpa catch: pengguna melihat halaman yang diam saja.
// ---------------------------------------------------------------------------
try {
  await fetch(`${base}/slow/api/students`, { signal: AbortSignal.timeout(50) });
} catch (error) {
  console.log(error.name);                                  // TimeoutError
}
stop();
