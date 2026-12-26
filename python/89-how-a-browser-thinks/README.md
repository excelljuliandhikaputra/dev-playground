# Topic 89 — How a Browser Thinks / Topik 89 — Cara Browser Berpikir

EN: From text to a page: tags, the tree, which CSS rule wins, margins, the box model, flex, and selectors.
ID: Dari teks menjadi halaman: tag, tree, aturan CSS mana yang menang, margin, box model, flex, dan selector.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `browser_basics.py` | Lesson code: specificity, line breaks, margin collapsing, relative links, tokenizer, DOM, cascade, box model, flex, matching selectors | Kode pembelajaran: specificity, pemotongan baris, margin collapsing, link relatif, tokenizer, DOM, cascade, box model, flex, mencocokkan selector |
| `browser_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `browser_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topics 01 to 12, and Topic 39 (regular expressions). It helps if you have seen some HTML and CSS (Topic 29, or JavaScript 04). Nothing has to be installed. The right answers for links, layout, cascade, and selectors come from a real browser.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 39 (regular expression). Akan membantu kalau kamu pernah melihat HTML dan CSS (Topik 29, atau JavaScript 04). Tidak ada yang perlu diinstal. Jawaban benar untuk link, layout, cascade, dan selector berasal dari browser sungguhan.

## How to Run / Cara Menjalankan

```bash
python browser_basics.py
python browser_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 7 uses your Exercise 1.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 7 memakai Soal 1 buatanmu.

## Your Own Browser / Browser Buatanmu

```bash
python browser_exercises_solved.py --open
python browser_exercises_solved.py --open page.html
```

EN: Shows a page as text in the terminal, with numbered links and their complete addresses. Without a file name it shows an example. It only reads files on your computer, never the internet. It needs your Exercises 2, 4, and 5.
ID: Menampilkan halaman sebagai teks di terminal, dengan link bernomor dan alamat lengkapnya. Tanpa nama file, ia menampilkan sebuah contoh. Ia hanya membaca file di komputermu, tidak pernah internet. Ini butuh Soal 2, 4, dan 5 buatanmu.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Why is my CSS ignored? | Kenapa CSS-ku diabaikan? | specificity |
| 2 | Where does the next line begin? | Di mana baris berikutnya dimulai? | greedy line breaks |
| 3 | The margin that disappears | Margin yang menghilang | margin collapsing |
| 4 | Where does href="../img/a.png" lead? | Ke mana href="../img/a.png" mengarah? | relative URLs |
| 5 | From text to tags | Dari teks ke tag | tokenizer, regex |
| 6 | The page is a tree | Halaman adalah sebuah tree | DOM |
| 7 | Five rules, one color | Lima aturan, satu warna | cascade |
| 8 | Why isn't my box in the middle? | Kenapa kotakku tidak di tengah? | box model |
| 9 | What does "flex: 1" really mean? | Apa arti "flex: 1" sebenarnya? | flex-grow, flex-shrink |
| 10 | Does ".menu > li a" fit this link? | Apakah ".menu > li a" cocok dengan link ini? | selectors, backtracking |

## Key Takeaways / Poin Penting

- One id beats any number of classes.
  Satu id mengalahkan class sebanyak apa pun.
- width is only the content, unless you use border-box.
  width hanyalah isinya, kecuali kamu memakai border-box.
- margin: auto needs a width.
  margin: auto butuh width.
- flex shares what is left, not the whole row.
  flex membagi yang tersisa, bukan seluruh baris.
- A relative link begins in the folder of the page.
  Link relatif dimulai dari folder halamannya.
