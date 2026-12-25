# Hints: JavaScript 04 / Petunjuk: JavaScript 04

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Buka console dengan `F12`. Kalau sebuah fungsi tidak melakukan apa-apa, tulis `console.log("sampai di sini")` di dalam listener-nya: apakah listener itu jalan?

## 1. greet

<details><summary>Petunjuk 1: cara berpikir</summary>

`innerHTML` membaca teks sebagai HTML, `textContent` tidak.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
element.___ = `Hi, ${name}!`;
```

</details>

## 2. fillList

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat satu `<li>` untuk setiap nama dengan `map`, lalu ganti seluruh isi daftarnya sekaligus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const items = names.map((name) => {
    const item = document.createElement(___);
    item.___ = name;
    return ___;
  });
  list.___(...items);
```

</details>

## 3. showMessage

<details><summary>Petunjuk 1: cara berpikir</summary>

`classList.toggle(nama, kondisi)` menyalakan class kalau kondisinya true dan mematikannya kalau false. `hidden` bisa langsung diisi true atau false. Jangan isi `className`, karena itu menghapus class lain.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
element.textContent = text;
  element.classList.toggle("error", ___);
  element.hidden = ___;
```

</details>

## 4. counter

<details><summary>Petunjuk 1: cara berpikir</summary>

Simpan angkanya di variabel di luar listener, supaya tidak kembali ke 0 di setiap klik.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let count = 0;
  output.textContent = ___;
  button.addEventListener(___, () => {
    count ___ 1;
    output.textContent = ___;
  });
```

</details>

## 5. studentCard

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat tiga elemen, isi teksnya, lalu masukkan `<h3>` dan `<p>` ke dalam article dengan `append`. Fungsi ini mengembalikan article-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const card = document.createElement("article");
  card.classList.add("card");
  card.classList.toggle("passed", ___);
  const title = document.createElement(___);
  title.textContent = ___;
  const line = document.createElement("p");
  line.textContent = ___;
  card.append(___);
  return card;
```

</details>

## 6. onSave

<details><summary>Petunjuk 1: cara berpikir</summary>

Dengarkan "submit" pada form. `new FormData(form)` memberi pasangan [name, nilai], jadi bisa dipakai di `for...of`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
form.addEventListener("submit", (event) => {
    event.___;
    const data = {};
    for (const [key, value] of new FormData(form)) {
      data[key] = ___;
    }
    save(___);
    form.___;
  });
```

</details>

## 7. liveFilter

<details><summary>Petunjuk 1: cara berpikir</summary>

Setiap kali event "input" terjadi, periksa semua `<li>` di `list.children`. Ubah kedua teksnya ke huruf kecil sebelum membandingkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
input.addEventListener("input", () => {
    const text = input.value.___;
    for (const item of list.children) {
      const matches = item.textContent.toLowerCase().includes(___);
      item.hidden = ___;
    }
  });
```

</details>

## 8. removable

<details><summary>Petunjuk 1: cara berpikir</summary>

Klik pada tombol juga sampai ke `<ul>`. `event.target` adalah elemen yang diklik. Periksa dulu apakah itu tombol, lalu cari `<li>`-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
list.addEventListener("click", (event) => {
    if (event.target.matches(___)) {
      event.target.closest(___).___;
    }
  });
```

</details>

## 9. loadButton

<details><summary>Petunjuk 1: cara berpikir</summary>

Listener-nya harus `async`. Urutannya: matikan tombol, tulis "Loading...", lalu `try` / `catch` / `finally`. Apa yang harus terjadi di kedua kasus, taruh di `finally`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
button.addEventListener("click", ___ () => {
    button.disabled = true;
    output.textContent = "Loading...";
    try {
      output.textContent = ___ load();
    } catch (error) {
      output.textContent = ___;
    } finally {
      button.disabled = ___;
    }
  });
```

</details>

## 10. storeList

<details><summary>Petunjuk 1: cara berpikir</summary>

Setiap tugas adalah objek `{ text, done }` di dalam array. Tulis dulu fungsi `draw` yang menggambar semuanya dari array itu. Setelah itu `add` dan `toggle` hanya mengubah array, lalu memanggil `draw`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const tasks = [];
  function draw() {
    const items = tasks.map((task) => {
      const item = document.createElement("li");
      item.textContent = ___;
      item.classList.toggle("done", ___);
      return item;
    });
    list.replaceChildren(...items);
    const done = tasks.filter((task) => ___).length;
    summary.textContent = `${done} of ${___} done`;
  }
  draw();
  return {
    add(text) {
      if (___) {
        tasks.push({ text, done: ___ });
        draw();
      }
    },
    toggle(index) {
      tasks[index].done = ___;
      ___;
    },
  };
```

</details>
