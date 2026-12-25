# Hints: JavaScript 03 / Petunjuk: JavaScript 03

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Kalau hasilnya `undefined`, `{}`, atau `Promise`, cari `await` yang kurang. Untuk melihat apa yang dikirim server, jalankan `node test_server.js` di terminal kedua, lalu buka alamatnya di browser.

## 1. wait

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat promise baru. Di dalamnya, `setTimeout` memanggil `resolve` setelah `ms`. Fungsi ini mengembalikan promise-nya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return new Promise((resolve) => setTimeout(() => ___, ___));
```

</details>

## 2. getJson

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga langkah: minta, periksa `response.ok`, baca isinya. Ingat, fetch tidak melempar error untuk 404.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const response = await fetch(url);
  if (___) {
    throw new Error(`HTTP ${___}`);
  }
  return response.___;
```

</details>

## 3. studentsUrl

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari `URLSearchParams` kosong, lalu isi hanya filter yang ada nilainya. Hati-hati: angka 0 adalah nilai yang sah, jadi jangan pakai `if (value)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const params = new URLSearchParams();
  for (const [key, value] of Object.entries(filters)) {
    if (value !== "" && ___) {
      params.set(___);
    }
  }
  const query = params.toString();
  return `${base}/api/students${query === "" ? ___ : `?${query}`}`;
```

</details>

## 4. postJson

<details><summary>Petunjuk 1: cara berpikir</summary>

Argumen kedua `fetch` berisi method, headers, dan body. Body harus berupa teks. Jangan lupa `await` di depan `response.json()`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const response = await fetch(url, {
    method: ___,
    headers: { "Content-Type": "application/json" },
    body: ___,
  });
  return { status: ___, answer: await ___ };
```

</details>

## 5. studentName

<details><summary>Petunjuk 1: cara berpikir</summary>

`getJson` melempar Error "HTTP 404". Tangkap, periksa pesannya, dan lempar ulang semua error lain dengan `throw error`. `await` di dalam `try` wajib ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
try {
    const student = await getJson(`${base}/api/students/${id}`);
    return ___;
  } catch (error) {
    if (error.message === ___) {
      return "unknown";
    }
    throw ___;
  }
```

</details>

## 6. loadAll

<details><summary>Petunjuk 1: cara berpikir</summary>

`map` membuat array berisi promise yang semuanya langsung berjalan. Apa yang menunggu semuanya sekaligus?

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
return Promise.___(ids.map((id) => ___));
```

</details>

## 7. loadSome

<details><summary>Petunjuk 1: cara berpikir</summary>

`Promise.allSettled` memberi satu objek per id, sesuai urutan. `status`-nya "fulfilled" (ada `value`) atau "rejected". Untuk `failed`, saring `ids` memakai posisinya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
const results = await Promise.allSettled(ids.map((id) => load(id)));
  return {
    loaded: results.filter((result) => result.status === ___).map((result) => ___),
    failed: ids.filter((id, index) => results[index].status === ___),
  };
```

</details>

## 8. retry

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop `times` kali. Kalau berhasil, `return` langsung keluar dari fungsi. Kalau gagal, simpan error-nya dan lanjut. Tanpa `await` di depan `task()`, `catch` tidak menangkap apa pun.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let lastError;
  for (let i = 0; i < ___; i++) {
    try {
      return ___ task();
    } catch (error) {
      lastError = ___;
    }
  }
  throw ___;
```

</details>

## 9. askRisk

<details><summary>Petunjuk 1: cara berpikir</summary>

Gabungkan Soal 4 dengan `signal`. Semua yang bisa gagal ada di dalam `try`. Di `catch`, `error.name` membedakan "terlalu lama" dari "tidak ada jawaban".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
try {
    const response = await fetch(`${base}/api/risk`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(student),
      signal: AbortSignal.timeout(___),
    });
    const answer = await response.json();
    if (___) {
      return { ok: true, risk: answer.risk, level: answer.level };
    }
    return { ok: false, message: answer.errors.___ };
  } catch (error) {
    if (error.name === ___) {
      return { ok: false, message: "The server took too long." };
    }
    return { ok: false, message: "The server can't be reached." };
  }
```

</details>

## 10. newestOnly

<details><summary>Petunjuk 1: cara berpikir</summary>

Beri setiap pencarian nomor. Simpan nomor terbaru di luar fungsi `search`, dan nomor milik sendiri di dalamnya. Setelah menunggu, bandingkan keduanya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```js
let newest = 0;
  return async (text) => {
    newest += 1;
    const mine = ___;
    const result = await load(text);
    return ___ ? result : ___;
  };
```

</details>
