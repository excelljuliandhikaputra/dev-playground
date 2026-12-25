# Hints: Topic 22 / Petunjuk: Topik 22

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

## 1. load_history

<details><summary>Petunjuk 1: cara berpikir</summary>

Mirip `make_xy` (Topik 20) dan `make_label` (Topik 21). Daftar kolomnya: `NUMBERS + TEXTS`.

</details>

## 2. split_history

<details><summary>Petunjuk 1: cara berpikir</summary>

Persis `split_balanced` dari Topik 21, dengan test_size=0.2.

</details>

## 3. build_pipeline

<details><summary>Petunjuk 1: cara berpikir</summary>

Contoh lengkapnya ada di `pipeline_basics.py` bagian 4 dan 5. Ganti nama kolomnya dengan NUMBERS dan TEXTS. Jangan panggil `fit`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
number_steps = make_pipeline(SimpleImputer(strategy=___), StandardScaler())
text_steps = make_pipeline(___, OneHotEncoder(handle_unknown="ignore"))
prepare = ColumnTransformer([("numbers", number_steps, ___), ("texts", ___, ___)])
return make_pipeline(prepare, ___)
```

</details>

## 4. compare_models

<details><summary>Petunjuk 1: cara berpikir</summary>

Seperti `compare_models` di Topik 20, tapi setiap model dibungkus `build_pipeline` dan dinilai dua kali dengan `scoring=` berbeda.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
rows = []
for name, model in models.items():
    pipeline = build_pipeline(___)
    recall = cross_val_score(pipeline, X_train, y_train, cv=folds, scoring="recall").mean()
    accuracy = cross_val_score(pipeline, X_train, y_train, cv=___, scoring=___).mean()
    rows.append({"model": name, "recall": round(recall, 3), "accuracy": ___})
return pd.DataFrame(rows).sort_values(___, ascending=False)
```

</details>

## 5. train_best

<details><summary>Petunjuk 1: cara berpikir</summary>

Baris pertama tabel adalah pemenangnya: `["model"].iloc[0]`. Pakai nama itu untuk mengambil model dari dict.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
table = compare_models(models, X_train, y_train)
name = table["model"].iloc[___]
pipeline = build_pipeline(___)
pipeline.fit(___)
return name, pipeline
```

</details>

## 6. test_report

<details><summary>Petunjuk 1: cara berpikir</summary>

Prediksi sekali, lalu empat metric dengan (y_test, prediction). Baseline: proporsi 0 di y_test.

</details>

## 7. load_model

<details><summary>Petunjuk 1: cara berpikir</summary>

`if not path.exists(): return None`, lalu `joblib.load(path)`.

</details>

## 8. read_number

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua pengecekan: `float()` di dalam try, lalu batasnya. Tulis `if not terendah <= value <= tertinggi`; bentuk itu juga menangkap nan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    value = float(text)
except ValueError:
    raise ValueError(f"{name} must be a number.")
lowest, highest = LIMITS[___]
if not ___:
    raise ValueError(f"{name} must be between {___} and {___}.")
return value
```

</details>

## 9. risk_level

<details><summary>Petunjuk 1: cara berpikir</summary>

Dua `if` dari yang tertinggi, lalu sisanya.

</details>

## 10. predict_student

<details><summary>Petunjuk 1: cara berpikir</summary>

`pd.DataFrame([student])` membuat tabel satu baris. Peluangnya ada di `[0, 1]`: baris pertama, kolom kedua.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
table = pd.DataFrame([___])
risk = round(float(model.predict_proba(table)[___]), 2)
return risk, ___
```

</details>

## 11. predict_file

<details><summary>Petunjuk 1: cara berpikir</summary>

Gabungan `risk_list` (Topik 21) dan `save_full_report` (Topik 15). Bulatkan dulu, baru buat level dan urutkan, karena soal meminta level dari angka yang sudah dibulatkan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
students = pd.read_csv(source_path)
result = students[["student_id"]].copy()
result["risk"] = model.predict_proba(students[___])[:, 1].round(2)
result["level"] = result["risk"].map(___)
result = result.sort_values(["risk", "student_id"], ascending=[___, ___])
result.to_csv(output_path, index=False)
return result
```

</details>

## Menu (main)

<details><summary>Petunjuk 1: cara berpikir</summary>

Mulai dari menu 1, karena menu 2 dan 3 butuh model yang tersimpan. Untuk menu 2: loop NUMBERS, dan untuk setiap nama ulangi pertanyaan sampai `read_number` berhasil. Untuk TEXTS, terima hanya jawaban yang ada di daftar pilihan.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
student = {}
for name in NUMBERS:
    while True:
        try:
            student[name] = read_number(input(f"{name}: "), name)
            break
        except ValueError as error:
            print(f"Error: {error}")
```

</details>
