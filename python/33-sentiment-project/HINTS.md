# Hints: Topic 33 / Petunjuk: Topik 33

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Jalankan `sentiment_basics.py` dulu, lalu ikuti urutan di `README.md`. Untuk Part 1, coba fungsimu pada beberapa ulasan asli dengan `print()`: di situlah masalah bahasanya terlihat.

## 1. shorten

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3 menunjukkan cara menemukan satu deretan huruf yang sama. Ulangi itu sampai akhir kata: setelah satu deretan selesai, deretan berikutnya mulai di `end`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result, start = "", 0
while start < len(word):
    end = start
    while end < len(word) and ___:
        end += 1
    if end - start >= ___:
        result += word[start]
    else:
        result += ___
    start = ___
return result
```

</details>

## 2. clean_text

<details><summary>Petunjuk 1: cara berpikir</summary>

Empat langkah berurutan: huruf kecil dan spasi (seperti Topik 26), pecah, `shorten()`, lalu `SLANG`. Urutannya penting: "gakkk" baru ada di kamus setelah dipendekkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
letters = "".join(c if ___ else " " for c in text.lower())
words = [___ for word in letters.split()]
return " ".join(SLANG.get(___, ___) for word in words)
```

</details>

## 3. mark_negation

<details><summary>Petunjuk 1: cara berpikir</summary>

Loop `for` biasa menyulitkan, karena kadang kamu maju satu kata dan kadang dua. Pakai `while` dengan posisi `i`, dan cek dulu apakah masih ada kata berikutnya.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
words = clean.split()
result, i = [], 0
while i < len(words):
    if words[i] in NEGATIONS and ___:
        result.append(words[i] + "_" + ___)
        i += ___
    else:
        result.append(words[i])
        i += ___
return " ".join(result)
```

</details>

## 4. label_of

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga kemungkinan, dua `if`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if stars <= ___:
    return "negative"
if stars == ___:
    return "neutral"
return "positive"
```

</details>

## 5. load_reviews

<details><summary>Petunjuk 1: cara berpikir</summary>

Seperti pembersihan di Topik 18. Duplikat dihapus paling akhir, berdasarkan kolom "clean": "Bagus!" dan "bagusss" baru sama setelah dibersihkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
df = pd.read_csv(path).dropna(subset=[___])
df = df[(df["stars"] >= 1) & (___)].copy()
df["clean"] = df["text"].apply(___)
df["label"] = df["stars"].apply(___)
df = df.drop_duplicates(subset=___).reset_index(drop=True)
return df[["date", "text", "clean", "label"]]
```

</details>

## 6. make_models

<details><summary>Petunjuk 1: cara berpikir</summary>

Tiga pipeline yang hanya berbeda di vectorizer-nya. `mark_negation` diberikan tanpa kurung (basics bagian 6).

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
models = {"always the same": DummyClassifier(strategy=___)}
vectorizers = {
    "words": TfidfVectorizer(),
    "words and pairs": TfidfVectorizer(ngram_range=___),
    "marked negation": TfidfVectorizer(preprocessor=___),
}
for name, vectorizer in vectorizers.items():
    models[name] = make_pipeline(vectorizer, LogisticRegression(class_weight=___, max_iter=1000))
return models
```

</details>

## 7. compare_models

<details><summary>Petunjuk 1: cara berpikir</summary>

Satu baris per model: hitung skornya, simpan sebagai dict di list, lalu jadikan DataFrame dan urutkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for name, model in models.items():
    scores = cross_val_score(model, texts, labels, cv=5, scoring=___)
    rows.append({"model": name, "score": round(float(___), 3)})
df = pd.DataFrame(rows).sort_values("score", ascending=___)
return df.reset_index(drop=True)
```

</details>

## 8. kind_of

<details><summary>Petunjuk 1: cara berpikir</summary>

Pecah dulu menjadi kata. Kalau kamu mencari langsung di teksnya, "sebelum" juga cocok dengan "belum".

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
words = clean.split()
if "tapi" in ___:
    return "but"
for word in NEGATIONS:
    if ___:
        return "negation"
return "simple"
```

</details>

## 9. report_by_kind

<details><summary>Petunjuk 1: cara berpikir</summary>

Kumpulkan True/False per jenis di sebuah dict berisi list. `sum()` dari list True/False menghitung berapa yang True.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
right = {}
for text, label, guess in zip(texts, labels, guesses):
    kind = ___
    right.setdefault(kind, [])
    right[kind].append(___)
rows = []
for kind, results in right.items():
    rows.append({"kind": kind, "reviews": len(results), "accuracy": round(___, 2)})
return pd.DataFrame(rows).sort_values(___).reset_index(drop=True)
```

</details>

## 10. worst_mistakes

<details><summary>Petunjuk 1: cara berpikir</summary>

Buat DataFrame dengan semua tebakan, simpan hanya yang salah, urutkan, lalu ambil n teratas. Peluang tertinggi setiap baris: `.max(axis=1)`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
df = pd.DataFrame({"text": list(texts), "label": list(labels)})
df["guess"] = model.predict(texts)
df["chance"] = model.predict_proba(texts).max(axis=___)
wrong = df[___]
wrong = wrong.sort_values("chance", ascending=___).head(n)
wrong = wrong.round({"chance": 2})
return wrong.reset_index(drop=True)
```

</details>

## 11. strong_words

<details><summary>Petunjuk 1: cara berpikir</summary>

Cari dulu baris yang benar: posisi `label` di `model.classes_`. Setelah itu sama seperti basics bagian 8, tapi dengan `np.argsort` untuk n kata, bukan satu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
row = model.classes_.tolist().index(___)
weights = model[-1].coef_[___]
order = np.argsort(weights)[___]
words = model[0].get_feature_names_out()
return words[order[:n]].tolist()
```

</details>

## 12. read_review

<details><summary>Petunjuk 1: cara berpikir</summary>

Tangani dulu teks kosong. `predict_proba` butuh sebuah list, dan jawabannya satu baris: ambil `[0]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
clean = ___
if clean == "":
    return "unsure", 0.0
chances = model.predict_proba([clean])[0]
chance = float(chances.max())
label = str(model.classes_[___])
if ___:
    label = "unsure"
return label, round(chance, 2)
```

</details>

## 13. month_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Tujuh karakter pertama dari tanggal adalah bulannya: `df["date"].str[:7]`. Rata-rata dari True/False adalah bagian yang True.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
months = df["date"].str[:7]
rows = []
for month in sorted(months.unique()):
    labels = df[___]["label"]
    share = (labels == ___).mean() * 100
    rows.append({"month": month, "reviews": len(labels), "negative": round(float(share), 1)})
return pd.DataFrame(rows)
```

</details>

## Menu

<details><summary>Petunjuk 1: cara berpikir</summary>

Tulis `main()` paling akhir, satu menu per kali. Muat dan bagi data satu kali di atas `while`, dan mulai dengan `model = None`, supaya menu 3 tahu apakah modelnya sudah ada.

</details>
