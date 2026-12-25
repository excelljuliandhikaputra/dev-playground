# Hints: Topic 26 / Petunjuk: Topik 26

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 1-5 membuat versi kecil dari alat scikit-learn, soal 6-10 memakai alat aslinya.

## 1. tokenize

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 2, dalam satu fungsi. `split()` tanpa argumen membuang spasi berlebih, jadi "..." otomatis menjadi list kosong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clean = "".join(character if character.___ else ___ for character in text.___)
return clean.___
```

</details>

## 2. word_counts

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop di dalam loop: setiap teks, lalu setiap kata. `counts.get(word, 0)` memberi 0 kalau katanya belum ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = {}
for text in texts:
    for word in ___:
        counts[word] = counts.get(word, 0) + ___
return counts
```

</details>

## 3. build_vocabulary

<details><summary>Petunjuk 1: cara berpikir</summary>

Pakai `word_counts()`, saring dengan `if`, lalu urutkan dengan `sorted`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
counts = word_counts(texts)
return sorted(word for word in counts if ___)
```

</details>

## 4. to_matrix

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3, dengan `tokenize()` sebagai pengganti `split()`. List di dalam list: baris = teks, kolom = kata.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for text in texts:
    words = ___
    rows.append([words.count(word) for word in ___])
return np.array(rows)
```

</details>

## 5. cosine

<details><summary>Petunjuk 1: cara berpikir</summary>

Rumusnya ada di basics bagian 11. Panjang sebuah baris = akar dari jumlah kuadratnya. Cek nol SEBELUM membagi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
lengths = np.sqrt((a ** 2).sum()) * ___
if lengths == 0:
    return ___
return round(float(___ / lengths), 2)
```

</details>

## 6. train_filter

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 7, dua baris pertama dari model. Label teks menjadi 1/0 dengan perbandingan dan `.astype(int)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
model = make_pipeline(___, ___)
model.fit(texts, (labels == ___).astype(int))
return model
```

</details>

## 7. mistakes

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat tabel lengkap dulu dengan tiga kolom, baru saring barisnya dengan mask.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
table = pd.DataFrame({"text": texts, "real": real, "guess": ___})
return table[table["real"] ___ table["guess"]]
```

</details>

## 8. spam_words

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 9. `argsort` mengurutkan dari kecil ke besar; `[::-1]` membaliknya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
words = model[0].get_feature_names_out()
chances = model[-1].feature_log_prob_
difference = chances[1] - ___
order = np.argsort(difference)[___]
return words[order[:___]].tolist()
```

</details>

## 9. compare_vectorizers

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 10. Buat pipeline baru untuk setiap vectorizer, lalu panggil `cross_val_score` dua kali dengan `scoring` yang berbeda. Vectorizer-nya HARUS di dalam pipeline.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for name, vectorizer in vectorizers.items():
    model = make_pipeline(___, MultinomialNB())
    precision = cross_val_score(model, texts, y, cv=folds, scoring="precision").mean()
    recall = cross_val_score(model, texts, y, cv=___, scoring=___).mean()
    rows.append({"name": name, "precision": round(precision, 2), "recall": round(recall, 2)})
return pd.DataFrame(rows).sort_values([___], ascending=[False, False])
```

</details>

## 10. search

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 11. `fit_transform` untuk dokumen, `transform` saja untuk query, dan query harus berupa list. Lalu gabungkan dokumen dan skor dengan `zip`, buang yang nol, urutkan, potong.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
vectorizer = TfidfVectorizer()
table = vectorizer.___(documents)
scores = cosine_similarity(vectorizer.___([query]), table)[0]
pairs = [(document, round(float(score), 2)) for document, score in zip(documents, scores) if ___]
return sorted(pairs, key=lambda pair: ___, reverse=True)[:n]
```

</details>
