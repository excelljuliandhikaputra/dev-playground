# JavaScript 05 — Project: A Page for Your Model / Proyek: Halaman untuk Modelmu

EN: A real page for the risk model from Python 22 and 29: it checks the input, asks the server, shows the result, and
remembers the last five calculations.
ID: Halaman sungguhan untuk model risiko dari Python 22 dan 29: memeriksa input, bertanya ke server, menampilkan hasilnya,
dan mengingat lima perhitungan terakhir.

## Before You Start / Sebelum Mulai

EN: Finish JavaScript 01-04 first. There is no new lesson here: everything you need is in those topics.
ID: Selesaikan dulu JavaScript 01-04. Tidak ada materi baru di sini: semua yang kamu butuhkan ada di topik-topik itu.

## Files / File

| File | EN | ID |
|---|---|---|
| `app_unsolved.js` | the ten functions that you write | sepuluh fungsi yang kamu tulis |
| `index.html`, `style.css` | the page, already finished | halamannya, sudah jadi |
| `check.html`, `check.js` | the checker | checker-nya |
| `api.js` | the server side with the model, already finished | sisi server dengan modelnya, sudah jadi |

## How to Run / Cara Menjalankan

1. Copy the file, only once / Salin file-nya, sekali saja:

   ```powershell
   Copy-Item app_unsolved.js app_solved.js
   ```

2. Start the server in the folder `javascript` / Jalankan servernya di folder `javascript`:

   ```powershell
   cd $HOME\GitHub\dev-playground\javascript
   ```
   ```powershell
   node serve.js
   ```

3. Open <http://localhost:8002/05-risk-page/check.html> while you work, and
   <http://localhost:8002/05-risk-page/index.html> when Part 4 is done. Save, then `F5`.
   Buka `check.html` selama mengerjakan, dan `index.html` setelah Bagian 4 selesai. Simpan, lalu `F5`.

## Build Order / Urutan Pengerjaan

| Session / Sesi | Functions / Fungsi | Then you have / Hasilnya |
|---|---|---|
| 1 | `checkField`, `readStudent` | checked input / input yang sudah diperiksa |
| 2 | `compareRisk`, `addToHistory`, `loadHistory` | the memory of the page / ingatan halaman |
| 3 | `askRisk` | the connection to the model / hubungan ke model |
| 4 | `showErrors`, `drawResult`, `drawHistory` | everything that is visible / semua yang terlihat |
| 5 | `start` | the finished page / halaman yang sudah jadi |

## With Your Own Python Server / Dengan Server Python-mu Sendiri

EN: Finished Python 29? Then your page can talk to your own server and model. Start both, each in its own terminal:
ID: Sudah selesai Python 29? Halamanmu bisa berbicara dengan server dan modelmu sendiri. Jalankan keduanya, masing-masing di
terminal sendiri:

```powershell
python $HOME\GitHub\dev-playground\python\29-web-app\web_exercises_solved.py --serve
```
```powershell
node $HOME\GitHub\dev-playground\javascript\serve.js --python
```

EN: Now stop the Python server and click the button: does your page explain what is wrong?
ID: Sekarang hentikan server Python-nya, lalu klik tombolnya: apakah halamanmu menjelaskan apa yang salah?

## Make It Yours / Jadikan Milikmu

1. A button "Clear history". / Tombol "Hapus riwayat".
2. Calculate again while the user types, but only 300 ms after the last key (`setTimeout`, `clearTimeout`), and show only the
   newest answer (JavaScript 03, Exercise 10).
   Hitung ulang selama pengguna mengetik, tapi baru 300 ms setelah tombol terakhir, dan tampilkan hanya jawaban terbaru.
3. "What if?": show how the risk changes with 5 more study hours.
   "Bagaimana kalau?": tampilkan perubahan risikonya dengan 5 jam belajar tambahan.
4. The same page for your sentiment model (Python 33): one text field, one answer.
   Halaman yang sama untuk model sentimenmu (Python 33): satu kotak teks, satu jawaban.

## Key Takeaways / Poin Penting

- Small functions first, then one function that connects them.
  Fungsi-fungsi kecil dulu, lalu satu fungsi yang menghubungkannya.
- Check the input twice: on the page to help the user, on the server because anyone can send anything.
  Periksa input dua kali: di halaman untuk membantu pengguna, di server karena siapa pun bisa mengirim apa saja.
- The page doesn't know whether JavaScript or Python answers. The API is the agreement between them.
  Halaman tidak tahu apakah JavaScript atau Python yang menjawab. API adalah kesepakatan di antara keduanya.
