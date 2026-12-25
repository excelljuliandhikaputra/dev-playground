/*
JavaScript 04 - Exercises (UNSOLVED) / Latihan (BELUM DIKERJAKAN)
=================================================================
EN - How to use:
    1. Copy this file once to page_exercises_solved.js and write your code there, inside the empty functions.
    2. In the folder `javascript`, run:  node serve.js     and open  http://localhost:8002/04-the-page/exercises.html
    3. After every change: save, then press F5 in the browser. console.log appears in the console: F12.
ID - Cara pakai:
    1. Salin file ini sekali menjadi page_exercises_solved.js, lalu tulis kodemu di sana, di dalam fungsi yang masih kosong.
    2. Di folder `javascript`, jalankan:  node serve.js    lalu buka  http://localhost:8002/04-the-page/exercises.html
    3. Setiap ada perubahan: simpan, lalu tekan F5 di browser. console.log muncul di console: F12.

Every function receives the elements that it needs. You don't have to search the page for them.
Setiap fungsi menerima elemen yang dibutuhkannya. Kamu tidak perlu mencarinya di halaman.
Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
*/
import { check, using } from "../checker.js";

// ---------------------------------------------------------------------------
// LEVEL 1 - WARM UP
// ---------------------------------------------------------------------------

/*
Exercise 1 / Soal 1: Safe text.
EN: Show `Hi, <name>!` in the element. A name like "<b>Ani</b>" must appear exactly like that, not in bold.
ID: Tampilkan `Hi, <name>!` di element. Nama seperti "<b>Ani</b>" harus terlihat persis begitu, bukan huruf tebal.
*/
function greet(element, name) {
  // your code here / kodemu di sini
}

/*
Exercise 2 / Soal 2: Fill a list.
EN: Show every name as an <li> in the list. The old content disappears, so calling it twice doesn't double the list.
ID: Tampilkan setiap nama sebagai <li> di dalam list. Isi lamanya hilang, jadi memanggilnya dua kali tidak membuat daftarnya dobel.
*/
function fillList(list, names) {
  // your code here / kodemu di sini
}

/*
Exercise 3 / Soal 3: A message.
EN: Show the text in the element. It has the class "error" only if isError is true. If the text is "", hide the element
    (hidden), otherwise show it.
ID: Tampilkan teksnya di element. Class "error" hanya ada kalau isError true. Kalau teksnya "", sembunyikan elemennya
    (hidden), selain itu tampilkan.
*/
function showMessage(element, text, isError) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 2 - CORE PRACTICE
// ---------------------------------------------------------------------------

/*
Exercise 4 / Soal 4: A counter.
EN: Every click on the button adds 1 to the number in output. It starts at 0, and output shows that 0 immediately.
ID: Setiap klik pada button menambah 1 pada angka di output. Mulai dari 0, dan output langsung menampilkan 0 itu.
*/
function counter(button, output) {
  // your code here / kodemu di sini
}

/*
Exercise 5 / Soal 5: A card.
EN: Return a new <article> with an <h3> (the name) and a <p> ("Score: 90"). The article has the class "card", and also the
    class "passed" if the score is 60 or more. Don't put it on the page.
ID: Kembalikan <article> baru berisi <h3> (namanya) dan <p> ("Score: 90"). Article-nya punya class "card", dan juga class
    "passed" kalau nilainya 60 atau lebih. Jangan taruh di halaman.
*/
function studentCard(student) {
  // your code here / kodemu di sini
}

/*
Exercise 6 / Soal 6: The form.
EN: When the form is submitted: stop the browser from loading a new page, call save(data), and empty the form. data is an
    object: the name of every field with its text, without spaces at the beginning and end.
ID: Saat form dikirim: cegah browser memuat halaman baru, panggil save(data), lalu kosongkan form-nya. data adalah objek:
    name setiap isian beserta teksnya, tanpa spasi di awal dan akhir.
Example / Contoh:  save({ name: "Ani", score: "90" })
*/
function onSave(form, save) {
  // your code here / kodemu di sini
}

/*
Exercise 7 / Soal 7: Filter while typing.
EN: While someone types in the input, hide every <li> in the list that doesn't contain the text. Capitals don't matter. An
    empty input shows everything again. The event is called "input".
ID: Selama seseorang mengetik di input, sembunyikan setiap <li> di list yang tidak memuat teks itu. Huruf besar tidak
    berpengaruh. Input kosong menampilkan semuanya lagi. Nama event-nya "input".
*/
function liveFilter(input, list) {
  // your code here / kodemu di sini
}

/*
Exercise 8 / Soal 8: Remove buttons.
EN: Every <li> has a <button>. A click on it removes that <li>. It must also work for items that are added later, so put ONE
    listener on the list. A click on the text does nothing.
ID: Setiap <li> punya <button>. Klik pada tombol itu menghapus <li>-nya. Harus berfungsi juga untuk item yang ditambahkan
    belakangan, jadi pasang SATU listener pada list. Klik pada teksnya tidak melakukan apa-apa.
*/
function removable(list) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// LEVEL 3 - CHALLENGE
// ---------------------------------------------------------------------------

/*
Exercise 9 / Soal 9 (Challenge): Loading, done, error.
EN: A click on the button calls load(), which returns a promise. While waiting, output shows "Loading..." and the button is
    disabled. After that, output shows the result, or "Error: <message>". In both cases the button works again.
ID: Klik pada button memanggil load(), yang mengembalikan promise. Selama menunggu, output menampilkan "Loading..." dan
    button-nya disabled. Setelah itu, output menampilkan hasilnya, atau "Error: <pesan>". Di kedua kasus, button-nya
    berfungsi lagi.
*/
function loadButton(button, output, load) {
  // your code here / kodemu di sini
}

/*
Exercise 10 / Soal 10 (Challenge): Data first, page second.
EN: Return an object with two functions, and keep the tasks in an array inside storeList:
        add(text)      adds a task at the end. Text that is empty or only spaces is ignored.
        toggle(index)  switches the task at this position between done and not done.
    After every change, draw the whole list again: an <li> per task, with the class "done" if it is done. summary shows
    "1 of 3 done". At the beginning the list is empty and summary shows "0 of 0 done".
ID: Kembalikan objek berisi dua fungsi, dan simpan tugasnya di array di dalam storeList:
        add(text)      menambah tugas di akhir. Teks yang kosong atau hanya spasi diabaikan.
        toggle(index)  mengubah tugas di posisi ini antara selesai dan belum selesai.
    Setelah setiap perubahan, gambar ulang seluruh daftarnya: satu <li> per tugas, dengan class "done" kalau selesai. summary
    menampilkan "1 of 3 done". Di awal, daftarnya kosong dan summary menampilkan "0 of 0 done".
*/
function storeList(list, summary) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// CHECKER - do not edit below this line / jangan ubah bagian di bawah ini
// ---------------------------------------------------------------------------
const stage = document.querySelector("#stage");
const make = (html) => {
  const box = document.createElement("div");
  box.innerHTML = html;
  stage.append(box);
  return box.firstElementChild;
};
const texts = (list) => [...list.children].map((item) => item.textContent);
const visible = (list) => [...list.children].filter((item) => !item.hidden).map((item) => item.textContent);
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const type = (input, text) => {
  input.value = text;
  input.dispatchEvent(new Event("input", { bubbles: true }));
};

const hi = make("<p></p>");
const bold = make("<p>old</p>");
const list = make("<ul><li>old</li></ul>");
const again = make("<ul></ul>");
const message = make("<p hidden></p>");
const oldError = make('<p class="big error">old</p>');
const clickMe = make("<button></button>");
const total = make("<output></output>");
const form = make('<form><input name="name" value=" Ani "><input name="score" value="90"><button>ok</button></form>');
const saved = [];
const box = make("<input>");
const names = make("<ul><li>Ani</li><li>Budi</li><li>Hani</li></ul>");
const tasks = make("<ul><li>a <button>x</button></li><li>b <button>x</button></li></ul>");
const loader = make("<button></button>");
const result = make("<output></output>");
let works = true;
const load = async () => {
  await pause(20);
  if (!works) throw new Error("<busy>");
  return "<b>3</b> students";
};
const todo = make("<ul></ul>");
const sum = make("<p></p>");
const card = (article) => [article.localName, [...article.classList].sort(), [...article.children].map((child) => `${child.localName}: ${child.textContent}`), article.isConnected];

await check("JavaScript 04 - The Page", [
  [greet, [[[hi, "Ani"], using("the text", () => hi.textContent, "Hi, Ani!")], [[bold, "<b>Ani</b>"], using("the text on the page", () => bold.textContent, "Hi, <b>Ani</b>!")]]],
  [fillList, [[[list, ["Ani", "Budi"]], using("the items", () => texts(list), ["Ani", "Budi"])], [[again, ["<i>x</i>"]], using("called twice", () => { fillList(again, ["<i>x</i>"]); return texts(again); }, ["<i>x</i>"])], [[list, []], using("the number of items", () => list.children.length, 0)]]],
  [showMessage, [
    [[message, "Saved", false], using("[text, class, hidden]", () => [message.textContent, message.className, message.hidden], ["Saved", "", false])],
    [[message, "Too <b>big</b>", true], using("[text, class, hidden]", () => [message.textContent, message.className, message.hidden], ["Too <b>big</b>", "error", false])],
    [[oldError, "", false], using("[class, hidden]", () => [oldError.className, oldError.hidden], ["big", true])],
  ]],
  [counter, [[[clickMe, total], using("before and after two clicks", () => { const before = total.textContent; clickMe.click(); clickMe.click(); return [before, total.textContent]; }, ["0", "2"])]]],
  [studentCard, [[[{ name: "Ani", score: 60 }], using("[tag, classes, content, on the page]", card, ["article", ["card", "passed"], ["h3: Ani", "p: Score: 60"], false])], [[{ name: "<b>", score: 59.5 }], using("[tag, classes, content, on the page]", card, ["article", ["card"], ["h3: <b>", "p: Score: 59.5"], false])]]],
  [onSave, [[[form, (data) => saved.push(data)], using("before submitting", () => saved.length, 0)], [[make("<form></form>"), () => {}], using("[new page prevented, saved, the field afterwards]", () => { form.elements.name.value = "  Budi "; form.elements.score.value = "75"; const loads = form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true })); return [!loads, saved, form.elements.name.value]; }, [true, [{ name: "Budi", score: "75" }], " Ani "])]]],
  [liveFilter, [[[box, names], using("after typing AN", () => { type(box, "AN"); return visible(names); }, ["Ani", "Hani"])], [[make("<input>"), make("<ul></ul>")], using("after typing z, and after emptying it", () => { type(box, "z"); const none = visible(names); type(box, ""); return [none, visible(names)]; }, [[], ["Ani", "Budi", "Hani"]])]]],
  [removable, [[[tasks], using("after a click on the text, on the second button, and on a new item", () => { const lengths = []; tasks.children[0].click(); lengths.push(tasks.children.length); tasks.children[1].querySelector("button").click(); lengths.push(tasks.children[0].textContent.trim()); tasks.insertAdjacentHTML("beforeend", "<li>c <button>x</button></li>"); tasks.children[1].querySelector("button").click(); lengths.push(tasks.children.length); return lengths; }, [2, "a x", 1])]]],
  [loadButton, [[[loader, result, load], using("before the click, while loading, afterwards", async () => { const seen = [result.textContent]; loader.click(); seen.push(result.textContent, loader.disabled); await pause(60); seen.push(result.textContent, loader.disabled); return seen; }, ["", "Loading...", true, "<b>3</b> students", false])], [[make("<button></button>"), make("<output></output>"), load], using("if load fails", async () => { works = false; loader.click(); await pause(60); return [result.textContent, loader.disabled]; }, ["Error: <busy>", false])]]],
  [storeList, [[[todo, sum], using("after add, add, add(spaces) and toggle(1)", (store) => { const start = [todo.children.length, sum.textContent]; store.add("<i>learn</i>"); store.add("push"); store.add("  "); start.push(todo.children.length); store.toggle(1); const done = [...todo.children].map((item) => item.classList.contains("done")); const now = [texts(todo), done, sum.textContent]; store.toggle(1); return [start, now, sum.textContent]; }, [[0, "0 of 0 done", 2], [["<i>learn</i>", "push"], [false, true], "1 of 2 done"], "0 of 2 done"])]]],
]);
stage.replaceChildren();
