# Topic 75 — Software Projects / Topik 75 — Proyek Software

EN: Why group projects are late, and what you can calculate about it: estimates, versions, risks, and how git merge works.
ID: Mengapa proyek kelompok terlambat, dan apa yang bisa kamu hitung tentangnya: perkiraan, versi, risiko, dan cara kerja git merge.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `project_basics.py` | Lesson code: PERT estimates, velocity, burndown chart, semantic versioning, Little's law, bus factor, risk management, Monte Carlo simulation, three-way merge | Kode pembelajaran: perkiraan PERT, velocity, burndown chart, semantic versioning, hukum Little, bus factor, manajemen risiko, simulasi Monte Carlo, three-way merge |
| `project_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `project_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12 (intermediate Python). Regular expressions (Topic 37) help in Exercise 4. Nothing has to be installed.
ID: Kamu butuh Topik 12 (Python menengah). Regular expression (Topik 37) membantu di Soal 4. Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python project_basics.py
python project_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## When Will It Really Be Finished? / Kapan Benar-Benar Selesai?

```bash
python project_exercises_solved.py --forecast
```

EN: Your Exercise 9 plays a group project with nine tasks. If every task took as long as everybody thinks, it would be finished on day 20. Look at the chance for this day. Then put the tasks of your own group project into `GROUP_PROJECT`.
ID: Soal 9 buatanmu memainkan proyek kelompok dengan sembilan tugas. Kalau setiap tugas berlangsung selama perkiraan semua orang, proyeknya selesai di hari 20. Lihat peluang untuk hari itu. Lalu masukkan tugas-tugas proyek kelompokmu sendiri ke `GROUP_PROJECT`.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | Three guesses are better than one | Tiga perkiraan lebih baik dari satu | PERT |
| 2 | "How long will it take?" | "Berapa lama lagi?" | velocity |
| 3 | Why does the line go up again? | Mengapa garisnya naik lagi? | burndown chart |
| 4 | From commits to a version number | Dari commit ke nomor versi | semantic versioning, regex |
| 5 | Is 1.10 newer than 1.9? | Apakah 1.10 lebih baru dari 1.9? | sort key |
| 6 | Everything is started, nothing is finished | Semua dimulai, tidak ada yang selesai | Little's law |
| 7 | What if Ani gets sick? | Bagaimana kalau Ani sakit? | bus factor, combinations |
| 8 | Which worry deserves money? | Kekhawatiran mana yang layak dibayar? | risk management |
| 9 | Play the project 20,000 times (challenge) | Mainkan proyeknya 20.000 kali (tantangan) | Monte Carlo |
| 10 | Your own git merge (challenge) | Git merge buatanmu sendiri (tantangan) | three-way merge |

## Key Takeaways / Poin Penting

- There is more room for "later" than for "earlier".
  Ruang untuk "lebih lambat" lebih besar daripada untuk "lebih cepat".
- Promise a date you reach in 8 or 9 of 10 cases, not the likely one.
  Janjikan tanggal yang tercapai dalam 8 atau 9 dari 10 kasus, bukan yang paling mungkin.
- Start less at the same time, and everything is finished faster.
  Mulai lebih sedikit sekaligus, dan semuanya selesai lebih cepat.
- A version number is a promise to the people who use your code.
  Nomor versi adalah janji kepada orang yang memakai kodemu.
- A conflict only means that two people changed the same place.
  Conflict hanya berarti dua orang mengubah tempat yang sama.
