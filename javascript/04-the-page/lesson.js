/*
JavaScript 04 - The Page: Elements, Events and Forms
JavaScript 04 - Halaman Web: Elemen, Event, dan Form
====================================================
EN: The browser turns your HTML into a tree of objects: the DOM. JavaScript reads and changes those objects, and the page
    changes with them. Run `node serve.js` in the javascript folder and open 04-the-page/lesson.html. Keep the console open: F12.
ID: Browser mengubah HTML-mu menjadi pohon objek: DOM. JavaScript membaca dan mengubah objek itu, dan halamannya ikut
    berubah. Jalankan `node serve.js` di folder javascript, lalu buka 04-the-page/lesson.html. Buka juga console-nya: F12.
*/

// ---------------------------------------------------------------------------
// 1. Finding an element / Mencari elemen
// EN: querySelector takes a CSS selector: "p", ".note" (class), "#s1" (id). It gives the first match, or null.
//     "Cannot read properties of null" means: your selector found nothing.
// ID: querySelector menerima CSS selector: "p", ".note" (class), "#s1" (id). Hasilnya elemen pertama yang cocok, atau null.
//     "Cannot read properties of null" berarti: selector-mu tidak menemukan apa pun.
// ---------------------------------------------------------------------------
const note = document.querySelector("#s1 .note");
note.textContent = "Teks ini diganti oleh JavaScript.";
console.log(document.querySelectorAll("section").length, document.querySelector(".nothing"));

// ---------------------------------------------------------------------------
// 2. textContent, not innerHTML / textContent, bukan innerHTML
// EN: innerHTML reads the text as HTML. If a user or a server wrote that text, they can put code into your page (XSS).
//     textContent shows it exactly as text. Use textContent.
// ID: innerHTML membaca teks sebagai HTML. Kalau teksnya ditulis pengguna atau server, mereka bisa memasukkan kode ke
//     halamanmu (XSS). textContent menampilkannya persis sebagai teks. Pakai textContent.
// ---------------------------------------------------------------------------
const typedByUser = "<img src=x onerror=alert('hacked')> Ani";
document.querySelector("#s2 .safe").textContent = typedByUser;

// ---------------------------------------------------------------------------
// 3. Making elements / Membuat elemen
// EN: createElement makes one, append puts it on the page. replaceChildren(...items) throws away the old content first, so
//     you can call the function again without doubling the list.
// ID: createElement membuatnya, append menaruhnya di halaman. replaceChildren(...items) membuang isi lamanya dulu, jadi
//     fungsinya bisa dipanggil lagi tanpa membuat daftarnya dobel.
// ---------------------------------------------------------------------------
const items = ["Ani", "Budi", "Citra"].map((name) => {
  const item = document.createElement("li");
  item.textContent = name;
  return item;
});
document.querySelector("#s3 .names").replaceChildren(...items);

// ---------------------------------------------------------------------------
// 4. class and hidden / class dan hidden
// EN: Let CSS decide how it looks. JavaScript only switches a class on or off: classList.add, remove, toggle(name, condition).
// ID: Biarkan CSS menentukan tampilannya. JavaScript hanya menyalakan atau mematikan class: classList.add, remove,
//     toggle(nama, kondisi).
// ---------------------------------------------------------------------------
const score = 120;
document.querySelector("#s4 .message").classList.toggle("error", score > 100);
document.querySelector("#s4 .secret").hidden = score <= 1000;

// ---------------------------------------------------------------------------
// 5. Events / Event
// EN: addEventListener(name, function): run this function every time it happens. Give the function, don't call it: no ( ).
// ID: addEventListener(nama, fungsi): jalankan fungsi ini setiap kali itu terjadi. Berikan fungsinya, jangan dipanggil:
//     tanpa ( ).
// ---------------------------------------------------------------------------
let clicks = 0;
const output = document.querySelector("#s5 output");
document.querySelector("#s5 button").addEventListener("click", () => {
  clicks += 1;
  output.textContent = clicks;
});

// ---------------------------------------------------------------------------
// 6. Forms / Form
// EN: Listen to "submit" on the form, not to "click" on the button: then Enter works too. preventDefault stops the browser
//     from loading a new page. FormData reads all fields that have a name. Every value is TEXT.
// ID: Dengarkan "submit" pada form, bukan "click" pada tombolnya: jadi Enter juga berfungsi. preventDefault mencegah browser
//     memuat halaman baru. FormData membaca semua isian yang punya name. Semua nilainya TEKS.
// ---------------------------------------------------------------------------
document.querySelector("#s6 form").addEventListener("submit", (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(event.target));
  console.log(data);
  document.querySelector("#s6 .result").textContent = `${data.name}: ${data.score === "" ? "belum ada nilai" : Number(data.score) + 1} (nilai + 1)`;
  event.target.reset();
});

// ---------------------------------------------------------------------------
// 7. One listener for a whole list / Satu listener untuk seluruh daftar
// EN: A click also arrives at all parents of the element. So listen on the <ul>: that also works for items that are added
//     later. event.target is what was clicked, closest("li") walks up to its list item.
// ID: Klik juga sampai ke semua induk elemennya. Jadi dengarkan pada <ul>: itu juga berfungsi untuk item yang ditambahkan
//     belakangan. event.target adalah yang diklik, closest("li") naik ke item daftarnya.
// ---------------------------------------------------------------------------
const tasks = document.querySelector("#s7 .tasks");
tasks.addEventListener("click", (event) => {
  if (event.target.matches("button")) {
    event.target.closest("li").classList.toggle("done");
  }
});
document.querySelector("#s7 .add").addEventListener("click", () => {
  const copy = tasks.children[0].cloneNode(true);
  copy.classList.remove("done");
  tasks.append(copy);
});

// ---------------------------------------------------------------------------
// 8. Data first, page second / Data dulu, halaman kemudian
// EN: Keep the truth in a variable, not in the page. Every change: change the data, then call one function that draws it.
// ID: Simpan data aslinya di variabel, bukan di halaman. Setiap perubahan: ubah datanya, lalu panggil satu fungsi yang
//     menggambarnya.
// ---------------------------------------------------------------------------
let stars = 3;
function draw() {
  document.querySelector("#s8 .stars").textContent = `${"★".repeat(stars)}${"☆".repeat(5 - stars)} (${stars} dari 5)`;
  document.querySelector("#s8 .less").disabled = stars === 0;
  document.querySelector("#s8 .more").disabled = stars === 5;
}
document.querySelector("#s8 .less").addEventListener("click", () => {
  stars -= 1;
  draw();
});
document.querySelector("#s8 .more").addEventListener("click", () => {
  stars += 1;
  draw();
});
draw();

// ---------------------------------------------------------------------------
// 9. Waiting for a server / Menunggu server
// EN: Three states: loading, done, error. Always show all three. Switch the button off while loading, and switch it on again
//     in finally, so also after an error. Here a timer plays the server, and every second click fails.
// ID: Tiga keadaan: memuat, selesai, error. Selalu tampilkan ketiganya. Matikan tombolnya selama memuat, dan nyalakan lagi
//     di finally, jadi juga setelah error. Di sini timer berperan sebagai server, dan setiap klik kedua gagal.
// ---------------------------------------------------------------------------
let tries = 0;
async function askServer() {
  await new Promise((resolve) => setTimeout(resolve, 800));
  tries += 1;
  if (tries % 2 === 0) throw new Error("server sedang sibuk");
  return "3 mahasiswa";
}
const loadButton = document.querySelector("#s9 button");
const status = document.querySelector("#s9 .status");
loadButton.addEventListener("click", async () => {
  loadButton.disabled = true;
  status.classList.remove("error");
  status.textContent = "Memuat...";
  try {
    status.textContent = await askServer();
  } catch (error) {
    status.classList.add("error");
    status.textContent = `Gagal: ${error.message}. Coba lagi.`;
  } finally {
    loadButton.disabled = false;
  }
});

// ---------------------------------------------------------------------------
// 10. Common mistakes / Kesalahan umum
// EN: - addEventListener("click", save()) runs save immediately. Write save, without ( ).
//     - No preventDefault: the page reloads and your data is gone.
//     - Opening the .html file by double click: modules don't work that way. Use node serve.js.
//     - Comparing input.value with a number: it is text.
//     - A <div> as a button: the keyboard can't reach it. Use <button>, and give every <input> a <label>.
// ID: - addEventListener("click", save()) langsung menjalankan save. Tulis save, tanpa ( ).
//     - Tanpa preventDefault: halamannya dimuat ulang dan datamu hilang.
//     - Membuka file .html dengan klik dua kali: module tidak jalan dengan cara itu. Pakai node serve.js.
//     - Membandingkan input.value dengan angka: isinya teks.
//     - <div> sebagai tombol: tidak bisa dijangkau keyboard. Pakai <button>, dan beri setiap <input> sebuah <label>.
// ---------------------------------------------------------------------------
