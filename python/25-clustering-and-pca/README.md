# Topic 25 — Clustering & PCA / Topik 25 — Clustering & PCA

EN: Machine learning without answers: finding groups in data, and squeezing many columns into two.
ID: Machine learning tanpa jawaban: menemukan kelompok di dalam data, dan memadatkan banyak kolom menjadi dua.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `clustering_basics.py` | Lesson code: distance, k-means by hand, `KMeans`, scaling, inertia and silhouette, describing clusters, `PCA`, a chart of the clusters | Kode pembelajaran: jarak, k-means manual, `KMeans`, skala, inertia dan silhouette, menjelaskan cluster, `PCA`, grafik cluster |
| `clustering_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `clustering_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `canteen_customers.csv` | Made-up data: 200 customers of a canteen with visits, spending, minutes per visit and share of snacks | Data rekaan: 200 pelanggan kantin dengan jumlah kunjungan, belanja, menit per kunjungan, dan porsi camilan |

## Install / Instalasi

EN: The same libraries as Topic 20 and 16: scikit-learn, pandas and, for the lesson only, matplotlib. Keep `canteen_customers.csv` in the **same folder** as the `.py` files.
ID: Library yang sama dengan Topik 20 dan 16: scikit-learn, pandas, dan matplotlib (hanya untuk materi). Simpan `canteen_customers.csv` di **folder yang sama** dengan file `.py`.

## How to Run / Cara Menjalankan

```bash
python clustering_basics.py
python clustering_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Cluster numbers are arbitrary, so the checker compares the groups, not the numbers.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Nomor cluster itu bebas, jadi checker membandingkan kelompoknya, bukan nomornya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | How far apart? | Seberapa jauh? | Pythagoras with NumPy |
| 2 | Step 1 of k-means | Langkah 1 k-means | broadcasting, `argmin` |
| 3 | Step 2 of k-means | Langkah 2 k-means | masks, `mean(axis=0)` |
| 4 | The whole algorithm | Seluruh algoritmanya | repeat until nothing changes |
| 5 | Scale, then cluster | Skalakan, lalu kelompokkan | `StandardScaler`, `KMeans` |
| 6 | Elbow and silhouette | Siku dan silhouette | `inertia_`, `silhouette_score` |
| 7 | What do the clusters mean? | Apa arti cluster-nya? | `groupby` |
| 8 | Fewer columns | Kolom lebih sedikit | `PCA` |
| 9 | How many components do I need? (challenge) | Berapa komponen yang kubutuhkan? (tantangan) | `explained_variance_ratio_` |
| 10 | Which group does a new customer join? (challenge) | Pelanggan baru masuk kelompok mana? (tantangan) | `predict`, one scaler for both |

## Key Takeaways / Poin Penting

- Unsupervised = there is no `y`. Nobody can tell you whether the groups are "right", only whether they are useful.
  Unsupervised = tidak ada `y`. Tidak ada yang bisa bilang kelompoknya "benar", hanya berguna atau tidak.
- Scale first, otherwise the column with the biggest numbers decides everything.
  Skalakan dulu, kalau tidak, kolom dengan angka terbesar menentukan semuanya.
- Inertia always falls with more clusters: look for the elbow, or take the best silhouette.
  Inertia selalu turun kalau cluster bertambah: cari sikunya, atau ambil silhouette terbaik.
- K-means finds k groups in ANY data, even in noise.
  K-means menemukan k kelompok di data APA PUN, bahkan di noise.
- PCA components are mixtures of columns, made for looking and compressing.
  Komponen PCA adalah campuran kolom, dibuat untuk melihat dan memadatkan.
