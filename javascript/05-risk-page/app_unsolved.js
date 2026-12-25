/*
JavaScript 05 - Project: A Page for Your Model (UNSOLVED)
JavaScript 05 - Proyek: Halaman untuk Modelmu (BELUM DIKERJAKAN)
================================================================
EN: The page asks for four numbers, sends them to the model on the server, and shows the risk. Copy this file once to
    app_solved.js and fill in the functions there. README.md explains the order and how to run it.
ID: Halaman ini meminta empat angka, mengirimnya ke model di server, lalu menampilkan risikonya. Salin file ini sekali menjadi
    app_solved.js, lalu isi fungsi-fungsinya di sana. README.md menjelaskan urutan dan cara menjalankannya.

    index.html   the real page / halaman sebenarnya        check.html   the checker
*/

export const FIELDS = {
  study_hours: { min: 0, max: 80 },
  sleep_hours: { min: 2, max: 14 },
  attendance: { min: 0, max: 100 },
  assignments_done: { min: 0, max: 10 },
};

// ---------------------------------------------------------------------------
// PART 1 - DATA (no page needed) / DATA (belum butuh halaman)
// ---------------------------------------------------------------------------

/*
1. EN: Return what is wrong with the text that was typed into the field `name`, or null if it is fine:
       ""  or only spaces             "Fill this in."
       not a number                   "This must be a number."
       outside min and max            "Between 0 and 80."  (with the numbers of FIELDS[name])
   ID: Kembalikan apa yang salah dengan teks yang diketik di isian `name`, atau null kalau benar. Lihat tabel di atas.
*/
export function checkField(name, text) {
  // your code here / kodemu di sini
}

/*
2. EN: data has the text of every field. Return { student, errors }. student has the NUMBERS of the correct fields, errors has the
       messages of the wrong ones. Go through the keys of FIELDS.
   ID: data berisi teks setiap isian. Kembalikan { student, errors }. student berisi ANGKA dari isian yang benar, errors berisi
       pesan dari isian yang salah. Lewati semua key di FIELDS.
   Example / Contoh:  { student: { study_hours: 10, sleep_hours: 7, attendance: 85 }, errors: { assignments_done: "Fill this in." } }
*/
export function readStudent(data) {
  // your code here / kodemu di sini
}

/*
3. EN: Compare two risks (0 to 1) and return text in whole percent points: "12 points lower than before", "3 points higher than
       before", or "Same as before". If `before` is undefined, return "".
   ID: Bandingkan dua risiko (0 sampai 1) dan kembalikan teks dalam poin persen bulat. Kalau `before` undefined, kembalikan "".
   Example / Contoh:  compareRisk(0.2, 0.32)  ->  "12 points lower than before"
*/
export function compareRisk(now, before) {
  // your code here / kodemu di sini
}

/*
4. EN: Return a new history with the entry at the beginning. Keep at most 5 entries.
   ID: Kembalikan history baru dengan entry di awal. Simpan paling banyak 5 entry.
*/
export function addToHistory(history, entry) {
  // your code here / kodemu di sini
}

/*
5. EN: storage works like localStorage: getItem(key) gives text or null. Return the array that is stored as JSON under "history".
       Nothing stored, broken JSON, or not an array -> [].
   ID: storage bekerja seperti localStorage: getItem(key) memberi teks atau null. Kembalikan array yang tersimpan sebagai JSON di
       "history". Tidak ada isinya, JSON rusak, atau bukan array -> [].
*/
export function loadHistory(storage) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// PART 2 - THE SERVER / SERVER
// ---------------------------------------------------------------------------

/*
6. EN: Send the student as JSON with POST to "/api/risk", and wait at most `ms`. Never throw. Return
           { ok: true, risk, level }
           { ok: false, message }    the errors of the server joined with a space, or "The server took too long.",
                                     or "The server can't be reached."
   ID: Kirim student sebagai JSON dengan POST ke "/api/risk", dan tunggu paling lama `ms`. Jangan pernah melempar error. Kembalikan
       salah satu bentuk di atas. (Mirip dengan Soal 9 di JavaScript 03.)
*/
export async function askRisk(student, ms = 5000) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// PART 3 - DRAWING / MENGGAMBAR
// ---------------------------------------------------------------------------

/*
7. EN: For every field: put its message (or "") into the element with the id "<name>-error", and set the attribute aria-invalid of
       the input to "true" or "false". Then put the cursor into the first wrong field with focus().
   ID: Untuk setiap isian: tulis pesannya (atau "") di elemen dengan id "<name>-error", dan isi atribut aria-invalid pada input-nya
       dengan "true" atau "false". Lalu pindahkan kursor ke isian salah yang pertama dengan focus().
   Tip:  form.elements[name]   form.querySelector(`#${name}-error`)   element.setAttribute(name, value)
*/
export function showErrors(form, errors) {
  // your code here / kodemu di sini
}

/*
8. EN: box contains a .number, a .level and a .fill. Show "31%", then "medium risk" (the level), and make .fill 31% wide
       (style.width). box has the class "high" only if the level is "high". Show the box (hidden).
   ID: box berisi .number, .level, dan .fill. Tampilkan "31%", lalu "medium risk" (level-nya), dan buat lebar .fill 31%
       (style.width). box punya class "high" hanya kalau level-nya "high". Tampilkan box-nya (hidden).
*/
export function drawResult(box, risk, level) {
  // your code here / kodemu di sini
}

/*
9. EN: Show the history as <li> elements: "31%: study 10, sleep 7, attendance 85, assignments 7". The old items disappear.
   ID: Tampilkan history sebagai elemen <li> seperti contoh di atas. Isi lamanya hilang.
   An entry / Sebuah entry:  { student: { study_hours: 10, ... }, risk: 0.31 }
*/
export function drawHistory(list, history) {
  // your code here / kodemu di sini
}

// ---------------------------------------------------------------------------
// PART 4 - PUT IT TOGETHER / GABUNGKAN SEMUANYA
// ---------------------------------------------------------------------------

/*
10. EN: page has { form, button, status, result, list }. ask is askRisk, storage is localStorage.
        At the start: load the history and draw it.
        When the form is submitted:
          - no new page. Read the student and show the errors. Is anything wrong? Stop here, don't ask the server.
          - the button is disabled and status says "Calculating...", until the answer is there.
          - ok: draw the result, add { student, risk } to the history, save it as JSON under "history", draw it, and let status
            say how the risk changed since the previous entry (compareRisk).
          - not ok: status shows the message. The history stays as it is.
    ID: page berisi { form, button, status, result, list }. ask adalah askRisk, storage adalah localStorage.
        Di awal: muat history dan gambar.
        Saat form dikirim:
          - tanpa halaman baru. Baca student-nya dan tampilkan error-nya. Ada yang salah? Berhenti di sini, jangan tanya server.
          - button disabled dan status berisi "Calculating...", sampai jawabannya tiba.
          - ok: gambar hasilnya, tambahkan { student, risk } ke history, simpan sebagai JSON di "history", gambar, dan biarkan
            status menjelaskan perubahan risikonya sejak entry sebelumnya (compareRisk).
          - tidak ok: status menampilkan pesannya. History tetap seperti semula.
*/
export function start(page, ask, storage) {
  // your code here / kodemu di sini
}
