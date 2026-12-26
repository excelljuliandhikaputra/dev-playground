# Topic 70 — Maps and Geometry / Topik 70 — Peta dan Geometri

EN: How map apps work: distances on a round world, map tiles, GPS points on roads, fences, grids, and the best place for a tower.
ID: Cara kerja aplikasi peta: jarak di dunia yang bulat, potongan peta, titik GPS di jalan, pagar, grid, dan tempat terbaik untuk menara.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `maps_basics.py` | Lesson code: latitude and longitude, haversine, shoelace formula, Mercator tiles, geohash, closest spot, left or right turn, grid, Douglas-Peucker, divide and conquer | Kode pembelajaran: latitude dan longitude, haversine, rumus shoelace, tile Mercator, geohash, titik terdekat, belok kiri atau kanan, grid, Douglas-Peucker, divide and conquer |
| `maps_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `maps_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 24 (algorithms). A sheet of paper for small drawings helps more than anything else. Nothing has to be installed, and nothing is loaded from the internet.
ID: Kamu butuh Topik 24 (algoritma). Selembar kertas untuk gambar kecil paling membantu. Tidak ada yang perlu diinstal, dan tidak ada yang diunduh dari internet.

## How to Run / Cara Menjalankan

```bash
python maps_basics.py
python maps_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 8 uses the formula from Exercise 5, and Exercise 10 can use Exercise 6. All others stand alone.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 8 memakai rumus dari Soal 5, dan Soal 10 bisa memakai Soal 6. Yang lain berdiri sendiri.

## See It / Lihat Hasilnya

```bash
python maps_exercises_solved.py --map
```

EN: Draws a small town into `output_map.html`: the fence around all houses, the best place for a tower, and a GPS track with only the important points. You need Exercises 5, 6, 8, and 10 for it.
ID: Menggambar kota kecil ke `output_map.html`: pagar di sekeliling semua rumah, tempat terbaik untuk menara, dan jalur GPS dengan titik yang penting saja. Untuk ini kamu butuh Soal 5, 6, 8, dan 10.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | How far is it on a round world? | Seberapa jauh di dunia yang bulat? | haversine, radians |
| 2 | How big is this field? | Seberapa luas lahan ini? | shoelace formula |
| 3 | Which picture does the map app load? | Gambar mana yang dimuat aplikasi peta? | Mercator, map tiles |
| 4 | A place as a short word | Tempat sebagai kata pendek | geohash |
| 5 | The blue dot has to be on a road | Titik biru harus ada di jalan | closest spot on a line |
| 6 | The shortest fence around all trees | Pagar terpendek mengelilingi semua pohon | convex hull |
| 7 | How many shops are around the corner? | Berapa toko di sekitar sini? | grid |
| 8 | 5000 GPS points, but 50 would be enough | 5000 titik GPS, padahal 50 cukup | Douglas-Peucker, recursion |
| 9 | Which two ships are too close? (challenge) | Dua kapal mana yang terlalu dekat? (tantangan) | closest pair, divide and conquer |
| 10 | Where should the tower be? (challenge) | Di mana menaranya harus berdiri? (tantangan) | smallest enclosing circle |

## Key Takeaways / Poin Penting

- Degrees are not meters. Use haversine, or project to meters first.
  Derajat bukan meter. Pakai haversine, atau ubah ke meter dulu.
- Latitude first, then longitude, but x is longitude.
  Latitude dulu, lalu longitude, tapi x adalah longitude.
- One small formula tells you left or right, and it solves half of geometry.
  Satu rumus kecil memberi tahu kiri atau kanan, dan itu menyelesaikan separuh geometri.
- A grid turns 900 million comparisons into a few.
  Grid mengubah 900 juta perbandingan menjadi sedikit.
- GPS data shows where people live. Handle it with care.
  Data GPS menunjukkan tempat orang tinggal. Tangani dengan hati-hati.
