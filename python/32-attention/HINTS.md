# Hints: Topic 32 / Petunjuk: Topik 32

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Buat dulu embedding mainan dengan 3-4 kata dan 2 kolom, lalu `print()` hasil setiap langkah. Bentuk array (`.shape`) hampir selalu menunjukkan di mana salahnya.

## 1. build_ids

<details><summary>Petunjuk 1: cara berpikir</summary>

Hitung kata dengan dict seperti di Topik 26, lalu urutkan dengan key berupa tuple: jumlah dibuat negatif supaya yang tersering di depan, lalu katanya untuk A-Z. Dua tempat sudah dipakai <pad> dan <unk>, jadi hanya `limit - 2` kata yang boleh masuk.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for text in texts:
    for word in text.lower().split():
        counts[word] = ___
ids = {"<pad>": 0, "<unk>": 1}
order = sorted(counts, key=lambda word: (___, word))
for word in order[:___]:
    ids[word] = ___
return ids
```

</details>

## 2. encode

<details><summary>Petunjuk 1: cara berpikir</summary>

`ids.get(word, 1)` memberi 1 untuk kata asing. Trik untuk panjangnya: tambahkan banyak nol, lalu potong. Itu mengurus kedua kasus sekaligus.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
row = [ids.get(word, ___) for word in text.lower().split()]
return (row + [0] * length)[:___]
```

</details>

## 3. text_vector

<details><summary>Petunjuk 1: cara berpikir</summary>

Buang nol dengan mask (`row != 0`). Sisa id-nya bisa langsung dipakai sebagai index: `embedding[words]` memberi satu baris per kata. Tangani dulu kasus tanpa kata.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
words = row[___]
if len(words) == 0:
    return np.zeros(___)
return embedding[words].mean(axis=___)
```

</details>

## 4. nearest_words

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat dict kata -> cosine similarity untuk semua kata lain, lalu urutkan dari yang terbesar. Id 0 dan 1 dilewati.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
target = embedding[ids[word]]
scores = {}
for other, number in ids.items():
    if number > 1 and ___:
        vector = embedding[number]
        scores[other] = (vector @ target) / (np.linalg.norm(vector) * ___)
return sorted(scores, key=lambda other: ___)[:n]
```

</details>

## 5. rnn_states

<details><summary>Petunjuk 1: cara berpikir</summary>

State awalnya nol, sepanjang `b`. Di setiap langkah, `h` lama dipakai untuk membuat `h` baru, lalu simpan di list.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
h = np.zeros(len(b))
states = []
for x in X:
    h = np.tanh(x @ Wx + ___ + b)
    states.append(___)
return np.array(states)
```

</details>

## 6. continue_text

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua bagian. Bagian hitung ada di basics bagian 6. Bagian tulis: loop `while` dengan dua syarat, yaitu belum cukup panjang DAN kata terakhir punya pengikut.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
followers = {}
for text in texts:
    words = text.lower().split()
    for first, second in zip(words, words[1:]):
        followers.setdefault(first, {})
        followers[first][second] = followers[first].get(second, 0) + ___
result = [start]
while len(result) < length and ___:
    options = followers[result[-1]]
    best = sorted(options, key=lambda word: (___, word))[0]
    result.append(___)
return " ".join(result)
```

</details>

## 7. attention

<details><summary>Petunjuk 1: cara berpikir</summary>

Empat baris untuk empat langkah di basics bagian 7. Bentuk skornya (pertanyaan, key). Kurangi dulu dengan skor terbesar di setiap baris, supaya `np.exp` tidak meledak.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
scores = Q @ ___ / np.sqrt(___)
powers = np.exp(scores - scores.max(axis=1, keepdims=True))
weights = powers / powers.sum(axis=___, keepdims=True)
return ___, weights
```

</details>

## 8. self_attention

<details><summary>Petunjuk 1: cara berpikir</summary>

Sama seperti soal 7, dengan dua tambahan: Q, K, V dibuat dari X, dan skor di atas diagonal diubah menjadi `-np.inf` SEBELUM softmax.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
Q, K, V = X @ Wq, ___, ___
scores = Q @ K.T / np.sqrt(K.shape[1])
forbidden = np.triu(np.ones(scores.shape), k=1) == 1
scores[forbidden] = ___
powers = np.exp(scores - scores.max(axis=1, keepdims=True))
weights = powers / powers.sum(axis=1, keepdims=True)
return weights @ V, weights
```

</details>

## 9. train_step

<details><summary>Petunjuk 1: cara berpikir</summary>

Bagian w dan b sama dengan logistic regression. Yang baru hanya kemiringan embedding: mulai dari nol, loop setiap teks, lalu setiap kata di teks itu, dan tambahkan bagiannya ke baris kata itu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
embedding, w, b = model["embedding"], model["w"], model["b"]
vectors = np.array([text_vector(embedding, row) for row in rows])
p = 1 / (1 + np.exp(-(vectors @ w + b)))
blames = ___
slopes = np.zeros(embedding.shape)
for row, blame in zip(rows, blames):
    words = row[row != 0]
    for word in words:
        slopes[word] += ___
return {
    "embedding": embedding - rate * slopes,
    "w": w - rate * (___),
    "b": float(b - rate * ___),
}
```

</details>

## 10. train_sentiment

<details><summary>Petunjuk 1: cara berpikir</summary>

Tidak ada rumus baru, hanya menyambung soal 1, 2, dan 9. Urutan angka acaknya penting: embedding dulu, baru w.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
ids = build_ids(texts, 1000)
length = max(len(text.split()) for text in texts)
rows = np.array([___ for text in texts])
rng = np.random.default_rng(seed)
embedding = rng.normal(0, 0.1, size=(___, columns))
w = rng.normal(0, 0.1, size=columns)
model = {"embedding": embedding, "w": w, "b": 0.0}
for epoch in range(epochs):
    model = ___
return {"ids": ids, "length": length, "embedding": model["embedding"], "w": model["w"], "b": model["b"]}
```

</details>
