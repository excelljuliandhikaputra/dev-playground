# Topic 16 — Matplotlib / Topik 16 — Matplotlib

EN: Learning how to turn numbers into charts, and how to choose a chart that answers a question.
ID: Belajar mengubah angka menjadi grafik, dan memilih grafik yang bisa menjawab sebuah pertanyaan.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `matplotlib_basics.py` | Lesson code: `plt.subplots`, line, bar, histogram, scatter and box plots, titles, labels, legends, several charts in one figure, `savefig` | Kode pembelajaran: `plt.subplots`, grafik garis, batang, histogram, scatter, dan box plot, judul, label, legenda, beberapa grafik dalam satu figure, `savefig` |
| `matplotlib_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `matplotlib_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |
| `study_habits.csv` | Made-up data: 120 students with study hours, sleep hours, attendance, assignments done, commute minutes and final score | Data rekaan: 120 mahasiswa dengan jam belajar, jam tidur, kehadiran, tugas selesai, menit perjalanan, dan nilai akhir |

## Install / Instalasi

EN: Matplotlib is not part of Python. Install it once:
ID: Matplotlib bukan bawaan Python. Instal sekali saja:

```bash
python -m pip install matplotlib pandas
python -c "import matplotlib; print(matplotlib.__version__)"
```

## How to Run / Cara Menjalankan

```bash
python matplotlib_basics.py
python matplotlib_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. It looks inside your chart: the data, the title, the labels and the legend.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Checker melihat isi grafikmu: data, judul, label, dan legendanya.

> [!NOTE]
> EN: Charts are saved as `output_*.png` in this folder; no window opens. Click a file in VS Code to see it. These files are temporary: `.gitignore` makes Git skip them.
>
> ID: Grafik disimpan sebagai `output_*.png` di folder ini; tidak ada jendela yang terbuka. Klik file-nya di VS Code untuk melihatnya. File ini sementara: `.gitignore` membuat Git mengabaikannya.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Line chart | Grafik garis | `ax.plot`, title, labels |
| 2 | Bar chart that starts at 0 | Grafik batang yang mulai dari 0 | `ax.bar`, `set_ylim` |
| 3 | Compare several students | Membandingkan beberapa mahasiswa | loop + `label`, `legend` |
| 4 | Histogram with the average | Histogram dengan rata-rata | `hist`, `axvline` |
| 5 | Relation of two columns | Hubungan dua kolom | `scatter`, labels from column names |
| 6 | Ranking | Peringkat | `sorted` + `barh` |
| 7 | Pass/fail colors | Warna lulus/tidak lulus | list comprehension, `color=` |
| 8 | One box per group | Satu box per kelompok | `boxplot`, `tick_labels` |
| 9 | Dashboard with four charts (challenge) | Dashboard empat grafik (tantangan) | `subplots(2, 2)` |
| 10 | One picture per program (challenge) | Satu gambar per program (tantangan) | `savefig`, `plt.close` |

## Key Takeaways / Poin Penting

- Start every chart with `fig, ax = plt.subplots()`; draw and label with `ax`, save with `fig`.
  Mulai setiap grafik dengan `fig, ax = plt.subplots()`; gambar dan beri label dengan `ax`, simpan dengan `fig`.
- Line = change over time, bar = compare groups, histogram = spread of one column, scatter = relation of two columns.
  Garis = perubahan waktu, batang = membandingkan kelompok, histogram = sebaran satu kolom, scatter = hubungan dua kolom.
- A chart without a title and axis labels is not finished.
  Grafik tanpa judul dan label sumbu belum selesai.
- Bars start at 0, otherwise small differences look huge.
  Batang dimulai dari 0, kalau tidak, perbedaan kecil terlihat besar.
- Close figures with `plt.close(fig)` when you make many of them.
  Tutup figure dengan `plt.close(fig)` kalau kamu membuat banyak.
