# Hints: JavaScript 05 / Petunjuk: JavaScript 05

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kerjakan sesuai urutan. Fungsi 1-5 tidak butuh halaman sama sekali. Setelah fungsi 10 selesai, buka `index.html` dan coba sendiri halamanmu.

## 1. checkField

<details><summary>Petunjuk 1: cara berpikir</summary>

Periksa dari yang paling dasar: kosong, bukan angka, di luar batas. Setiap pemeriksaan langsung `return`. Batasnya ada di `FIELDS[name]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const { min, max } = FIELDS[name];
  const number = Number(text);
  if (___) {
    return "Fill this in.";
  }
  if (___) {
    return "This must be a number.";
  }
  if (number < min || ___) {
    return `Between ${min} and ${max}.`;
  }
  return ___;
```

</details>

## 2. readStudent

<details><summary>Petunjuk 1: cara berpikir</summary>

Lewati semua key di `FIELDS`, panggil `checkField` untuk masing-masing, lalu taruh hasilnya di salah satu dari dua objek.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const student = {};
  const errors = {};
  for (const name of Object.keys(FIELDS)) {
    const problem = checkField(name, ___);
    if (problem === null) {
      student[name] = ___;
    } else {
      errors[name] = ___;
    }
  }
  return ___;
```

</details>

## 3. compareRisk

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung selisihnya, kalikan 100, bulatkan dengan `Math.round`. `Math.abs` membuang tanda minusnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
if (before === undefined) {
    return "";
  }
  const points = Math.round((___) * 100);
  if (points === 0) {
    return "Same as before";
  }
  return `${Math.abs(points)} points ${points < 0 ? ___ : ___} than before`;
```

</details>

## 4. addToHistory

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat array baru dengan spread, entry-nya di depan. `slice(0, 5)` mengambil 5 yang pertama.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return [___, ...history].slice(___);
```

</details>

## 5. loadHistory

<details><summary>Petunjuk 1: cara berpikir</summary>

`JSON.parse(null)` memberi null, jadi periksa dengan `Array.isArray`. JSON yang rusak melempar error, jadi butuh `try`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
try {
    const history = JSON.parse(storage.getItem(___));
    return ___ ? history : [];
  } catch {
    return ___;
  }
```

</details>

## 6. askRisk

<details><summary>Petunjuk 1: cara berpikir</summary>

Ini hampir sama dengan Soal 9 di JavaScript 03. Buka jawabanmu di sana.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
try {
    const response = await fetch(___, {
      method: ___,
      headers: { "Content-Type": "application/json" },
      body: ___,
      signal: AbortSignal.timeout(___),
    });
    const answer = await response.json();
    if (!response.ok) {
      return { ok: false, message: ___ };
    }
    return { ok: true, risk: answer.risk, level: answer.level };
  } catch (error) {
    if (error.name === ___) {
      return { ok: false, message: "The server took too long." };
    }
    return { ok: false, message: "The server can't be reached." };
  }
```

</details>

## 7. showErrors

<details><summary>Petunjuk 1: cara berpikir</summary>

Lewati SEMUA isian, bukan hanya yang salah: pesan lama harus hilang. Isian yang tidak ada di `errors` mendapat `""` dan `"false"`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let first = null;
  for (const name of Object.keys(FIELDS)) {
    const input = form.elements[name];
    form.querySelector(`#${name}-error`).textContent = errors[name] ?? ___;
    input.setAttribute("aria-invalid", String(name in ___));
    if (name in errors && first === null) {
      first = ___;
    }
  }
  if (first !== null) {
    first.___;
  }
```

</details>

## 8. drawResult

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dulu teks persennya, karena dipakai dua kali: sebagai teks dan sebagai lebar.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const percent = `${Math.round(___)}%`;
  box.querySelector(".number").textContent = percent;
  box.querySelector(".level").textContent = ___;
  box.querySelector(".fill").style.width = ___;
  box.classList.toggle("high", ___);
  box.hidden = ___;
```

</details>

## 9. drawHistory

<details><summary>Petunjuk 1: cara berpikir</summary>

Polanya sama dengan `fillList` di JavaScript 04: `map` membuat `<li>`, `replaceChildren` memasangnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const items = history.map(({ student, risk }) => {
    const item = document.createElement(___);
    item.textContent = `${Math.round(risk * 100)}%: study ${student.study_hours}, sleep ${student.sleep_hours}, attendance ${___}, assignments ${___}`;
    return item;
  });
  list.___(...items);
```

</details>

## 10. start

<details><summary>Petunjuk 1: cara berpikir</summary>

Semua bagiannya sudah kamu tulis. Fungsi ini hanya memanggilnya dalam urutan yang benar. Panggil `compareRisk` SEBELUM entry baru masuk ke history, karena setelah itu `history[0]` sudah berisi yang baru.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let history = ___;
  drawHistory(page.list, history);

  page.form.addEventListener("submit", async (event) => {
    event.___;
    const { student, errors } = readStudent(Object.fromEntries(new FormData(page.form)));
    showErrors(page.form, errors);
    if (Object.keys(errors).length > ___) {
      return;
    }
    page.button.disabled = true;
    page.status.textContent = "Calculating...";
    const answer = ___ ask(student);
    page.button.disabled = ___;
    if (!answer.ok) {
      page.status.textContent = ___;
      return;
    }
    drawResult(page.result, answer.risk, answer.level);
    page.status.textContent = compareRisk(answer.risk, ___);
    history = addToHistory(history, { student, risk: answer.risk });
    storage.setItem("history", ___);
    drawHistory(page.list, ___);
  });
```

</details>
