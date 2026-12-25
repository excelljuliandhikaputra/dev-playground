# Topic 18 — Project: Study Habits Analysis / Topik 18 — Proyek: Analisis Kebiasaan Belajar

EN: A complete data analysis, from a messy CSV file to a report with charts. It combines Topic 12-17.
ID: Analisis data yang utuh, dari file CSV yang berantakan sampai laporan bergrafik. Proyek ini menggabungkan Topik 12-17.

## Goal / Tujuan

EN: Someone collected a survey about study habits and handed you the raw file: strange column names, three spellings of the same program, a student with 180% attendance, copied rows and holes. Clean it, answer the question **"which habit goes together with good scores?"**, and write a report that somebody else can read.
ID: Seseorang mengumpulkan survei kebiasaan belajar lalu memberimu file mentahnya: nama kolom aneh, tiga cara menulis program yang sama, mahasiswa dengan kehadiran 180%, baris ganda, dan data kosong. Bersihkan, jawab pertanyaan **"kebiasaan mana yang berhubungan dengan nilai bagus?"**, lalu tulis laporan yang bisa dibaca orang lain.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `study_analysis_unsolved.py` | Starter skeleton with 12 functions, an empty `main()` and a checker (`--check`) | Kerangka awal berisi 12 fungsi, `main()` kosong, dan checker (`--check`) |
| `study_analysis_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `study_survey_raw.csv` | Made-up survey: 100 messy rows | Survei rekaan: 100 baris yang berantakan |
| `HINTS.md` | Graded hints, to open only when stuck | Petunjuk bertingkat, dibuka hanya kalau buntu |
| `output_*` | Charts and report made by your program, skipped by Git | Grafik dan laporan buatan programmu, diabaikan Git |

## New Tools / Alat Baru

EN: Five small things you haven't seen yet. / ID: Lima hal kecil yang belum pernah kamu lihat.

| Code | What it does (EN) | Fungsinya (ID) |
|---|---|---|
| `df.duplicated()` | `True` for every row that is a copy of an earlier row | `True` untuk setiap baris yang merupakan salinan baris sebelumnya |
| `df.drop_duplicates()` | A new table without those rows | Tabel baru tanpa baris-baris itu |
| `df.reset_index(drop=True)` | Numbers the rows 0, 1, 2, ... again; the old index is thrown away | Menomori ulang baris 0, 1, 2, ...; index lama dibuang |
| `df.columns = [...]` | Gives all columns a new name at once | Memberi nama baru untuk semua kolom sekaligus |
| `abs(x)` | Removes the minus sign: `abs(-0.7)` is `0.7` | Membuang tanda minus: `abs(-0.7)` adalah `0.7` |

## How to Run / Cara Menjalankan

```bash
python study_analysis_unsolved.py --check
python study_analysis_unsolved.py
```

EN: Needs pandas and matplotlib. The first command tests your functions, the second one runs your `main()`.
ID: Butuh pandas dan matplotlib. Perintah pertama menguji fungsimu, perintah kedua menjalankan `main()` buatanmu.

## Build Order / Urutan Pengerjaan

| Step | What to do (EN) | Yang dikerjakan (ID) | Done when / Selesai kalau |
|:-:|---|---|---|
| 1 | Open the CSV in VS Code and write down every problem you see | Buka CSV di VS Code dan catat semua masalah yang kamu lihat | you found at least 5 problems / minimal 5 masalah |
| 2 | Column names and overview | Nama kolom dan overview | `[PASS] 1-2` |
| 3 | Rows, programs, impossible values, holes | Baris ganda, program, nilai mustahil, data kosong | `[PASS] 3-6` |
| 4 | `clean_data`: put the steps in the right order | `clean_data`: susun langkahnya dengan urutan yang benar | `[PASS] 7` |
| 5 | New columns, groups, ranking | Kolom baru, kelompok, peringkat | `[PASS] 8-10` |
| 6 | Charts and report | Grafik dan laporan | `Score: 12 / 12` |
| 7 | Write `main()` and your three conclusions | Tulis `main()` dan tiga kesimpulanmu | every box below is ticked / semua kotak di bawah tercentang |

EN: Run `--check` after EVERY function, not only at the end.
ID: Jalankan `--check` setelah SETIAP fungsi, jangan hanya di akhir.

## Sample Run / Contoh Jalannya Program

EN: One possible `main()`. Your layout may differ, the numbers may not. Your three conclusions come after this.
ID: Salah satu bentuk `main()`. Tampilanmu boleh berbeda, angkanya tidak. Tiga kesimpulanmu ditulis setelah ini.

```text
Before: {'rows': 100, 'columns': 7, 'duplicates': 4, 'missing': 13}
After:  {'rows': 96, 'columns': 7, 'duplicates': 0, 'missing': 0}

--- Results per program ---
            program  students  average  pass_rate
        Informatics        40     70.1       62.5
Information Systems        29     67.2       58.6
       Data Science        27     67.1       66.7

--- Results per study_group ---
study_group  students  average  pass_rate
       high        19     79.9       94.7
     medium        55     68.0       65.5
        low        22     59.2       27.3

--- Habits and final score ---
study_hours         0.77
attendance          0.50
assignments_done    0.39
sleep_hours         0.05

Saved: output_scores.png, output_groups.png, output_habits.png

# Study Habits Report

- Students: 96
- Average score: 68.4
- Pass rate: 62.5%
- Best study group: high
- Strongest habit: study_hours (r = 0.77)
```

## Self-Check / Cek Sendiri

- [ ] `--check` gives 12 / 12.
  `--check` memberi 12 / 12.
- [ ] I opened all three charts, and each has a title and axis labels.
  Aku sudah membuka ketiga grafik, dan semuanya punya judul dan label sumbu.
- [ ] Running the program twice gives the same report.
  Menjalankan program dua kali memberi laporan yang sama.
- [ ] I deleted the `output_*` files and the program made them again.
  Aku menghapus file `output_*` dan program membuatnya lagi.
- [ ] My conclusions mention numbers, and I don't write "causes" where I only know "goes together with".
  Kesimpulanku menyebut angka, dan aku tidak menulis "menyebabkan" kalau yang kutahu hanya "berhubungan dengan".
- [ ] I can explain why the holes are filled AFTER the impossible values are removed.
  Aku bisa menjelaskan kenapa data kosong diisi SETELAH nilai mustahil dibuang.

## Stretch Goals / Tantangan Tambahan

- [ ] Add a box plot of the scores per program.
  Tambahkan box plot nilai per program.
- [ ] Add the 95% confidence interval of Topic 17 to the group report. Which groups overlap?
  Tambahkan interval kepercayaan 95% dari Topik 17 ke laporan kelompok. Kelompok mana yang tumpang tindih?
- [ ] Repeat the analysis with a dataset of your own, for example your study hours of the last two weeks.
  Ulangi analisisnya dengan data milikmu sendiri, misalnya jam belajarmu dua minggu terakhir.
- [ ] Portfolio: write `REPORT.md` with your best chart (saved without `output_` in its name) and your conclusions.
  Portofolio: tulis `REPORT.md` berisi grafik terbaikmu (disimpan tanpa `output_` di namanya) dan kesimpulanmu.
