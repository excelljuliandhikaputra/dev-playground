# Topic 32 — From Words to Attention / Topik 32 — Dari Kata ke Attention

EN: How a computer reads text: word ids, embeddings, an RNN, a tiny language model, and the attention inside every modern chatbot, with NumPy only.
ID: Cara komputer membaca teks: id kata, embedding, RNN, model bahasa mini, dan attention yang ada di setiap chatbot modern, hanya dengan NumPy.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `attention_basics.py` | Lesson code: ids, `<pad>` and `<unk>`, embeddings, average vector, RNN, language model, query, key and value, mask, transformers, reading a Keras text model | Kode pembelajaran: id, `<pad>` dan `<unk>`, embedding, vektor rata-rata, RNN, model bahasa, query, key, dan value, mask, transformer, membaca model teks Keras |
| `attention_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `attention_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `reviews.csv` | Made-up data: 500 short canteen reviews in Indonesian, 1 = positive, 0 = negative | Data rekaan: 500 ulasan kantin singkat berbahasa Indonesia, 1 = positif, 0 = negatif |

## Before You Start / Sebelum Mulai

EN: Finish Topic 26 and 27 first, and know the softmax of Topic 30. You don't need Keras or TensorFlow. Keep `reviews.csv` in the same folder as the `.py` files.
ID: Selesaikan dulu Topik 26 dan 27, dan kenali softmax dari Topik 30. Kamu tidak butuh Keras atau TensorFlow. Simpan `reviews.csv` di folder yang sama dengan file `.py`.

## How to Run / Cara Menjalankan

```bash
python attention_basics.py
python attention_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Do Exercises 9 and 10 last: they use the first three.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Kerjakan Soal 9 dan 10 paling akhir: keduanya memakai tiga soal pertama.

## Your Model on Reviews / Modelmu pada Ulasan

```bash
python attention_exercises_solved.py --reviews
```

EN: When Exercise 10 passes, this trains your sentiment model on 400 reviews and tests it on 100 others. Typical output:
ID: Kalau Soal 10 sudah benar, perintah ini melatih model sentimenmu dengan 400 ulasan dan mengujinya dengan 100 ulasan lain. Contoh output:

```text
simple reviews            1.00   (53 texts)
with 'tidak' (not)        0.00   (10 texts)
with 'tapi' (but)         0.41   (37 texts)
sotonya mahal tapi enak   0.71
sotonya enak tapi mahal   0.71
```

EN: Perfect on simple reviews, useless with "not" and "but": an average forgets the order, so both sentences at the bottom get the same chance. This is the reason why RNNs and attention exist.
ID: Sempurna untuk ulasan sederhana, tidak berguna untuk "tidak" dan "tapi": rata-rata melupakan urutan, jadi kedua kalimat di bawah mendapat peluang yang sama. Inilah alasan RNN dan attention ada.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Every word gets a number | Setiap kata mendapat nomor | vocabulary, `<unk>` |
| 2 | A text as a row of ids | Teks sebagai baris id | padding |
| 3 | One vector for a whole text | Satu vektor untuk seluruh teks | embedding, average |
| 4 | Which words mean something similar? | Kata mana yang artinya mirip? | cosine similarity |
| 5 | Read word by word | Membaca kata demi kata | RNN, state |
| 6 | Your first language model | Model bahasa pertamamu | counting the next word |
| 7 | Attention | Attention | query, key, value |
| 8 | Self-attention without peeking | Self-attention tanpa mengintip | mask |
| 9 | Teach the embeddings (challenge) | Melatih embedding (tantangan) | gradient descent |
| 10 | The whole sentiment model (challenge) | Seluruh model sentimen (tantangan) | combining functions |

## Key Takeaways / Poin Penting

- An embedding is a learned vector per word. Similar words get similar vectors.
  Embedding adalah vektor hasil belajar untuk setiap kata. Kata yang mirip mendapat vektor yang mirip.
- An average of word vectors is a good start, but it forgets the order.
  Rata-rata vektor kata adalah awal yang baik, tapi ia melupakan urutan.
- An RNN reads in order and carries a state along. Attention looks at all words at once.
  RNN membaca berurutan sambil membawa state. Attention melihat semua kata sekaligus.
- Attention = softmax(Q @ K.T / sqrt(d)) @ V.
  Attention = softmax(Q @ K.T / sqrt(d)) @ V.
- A chatbot is a very large model that guesses the next token, again and again.
  Chatbot adalah model yang sangat besar yang menebak token berikutnya, berulang kali.
- Look at the mistakes per kind of text, not only at one accuracy.
  Lihat kesalahan per jenis teks, jangan hanya satu angka akurasi.
