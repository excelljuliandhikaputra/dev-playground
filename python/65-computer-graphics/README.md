# Topic 65 — Computer Graphics / Topik 65 — Grafika Komputer

EN: Draw lines, curves and triangles yourself, and in the end a picture with shadows and mirrors, only with Python.
ID: Menggambar garis, kurva, dan segitiga sendiri, dan di akhir sebuah gambar dengan bayangan dan cermin, hanya dengan Python.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `graphics_basics.py` | Lesson code: pixels, Bezier curves, inside or outside, barycentric coordinates, matrices, clipping, perspective, z-buffer, ray tracing | Kode pembelajaran: piksel, kurva Bezier, di dalam atau di luar, koordinat barycentric, matriks, clipping, perspektif, z-buffer, ray tracing |
| `graphics_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `graphics_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 12, and Exercises 1 to 3 of Topic 31 (dot product, matrices). Nothing has to be installed.
ID: Kamu butuh Topik 12, dan Soal 1 sampai 3 dari Topik 31 (dot product, matriks). Tidak ada yang perlu diinstal.

## How to Run / Cara Menjalankan

```bash
python graphics_basics.py
python graphics_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. Exercise 9 uses Exercise 4, and Exercise 10 uses Exercise 7. The others don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal 9 memakai Soal 4, dan Soal 10 memakai Soal 7. Yang lain tidak saling bergantung.

## See It / Lihat Hasilnya

```bash
python graphics_exercises_solved.py --cube
python graphics_exercises_solved.py --scene
```

EN: `--cube` draws a cube with your lines in the terminal. `--scene` follows 96000 rays of light and writes `output_scene.png`: six balls with shadows and reflections. Change the balls in `show_scene` and make your own picture. Don't push the `output_` file, you can make it again at any time.
ID: `--cube` menggambar kubus dengan garis buatanmu di terminal. `--scene` mengikuti 96000 sinar cahaya dan menulis `output_scene.png`: enam bola dengan bayangan dan pantulan. Ubah bola-bolanya di `show_scene` dan buat gambarmu sendiri. File `output_` tidak perlu di-push, kamu bisa membuatnya lagi kapan saja.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | A line made of squares | Garis dari kotak-kotak | pixels, rounding |
| 2 | How a font draws an S | Cara font menggambar huruf S | Bezier curves |
| 3 | Did the mouse click on the shape? | Apakah mouse mengeklik bentuknya? | point in polygon |
| 4 | A bit of every corner | Sedikit dari setiap sudut | barycentric coordinates |
| 5 | Many movements, one matrix | Banyak gerakan, satu matriks | homogeneous coordinates |
| 6 | Only what fits on the screen | Hanya yang muat di layar | clipping |
| 7 | Does the ray hit the ball? | Apakah sinarnya mengenai bola? | ray and sphere |
| 8 | Far things are small | Yang jauh terlihat kecil | perspective projection |
| 9 | What is in front? (challenge) | Apa yang di depan? (tantangan) | z-buffer |
| 10 | Follow the light (challenge) | Ikuti cahayanya (tantangan) | ray tracing, recursion |

## Key Takeaways / Poin Penting

- The screen is a table of squares, so everything gets rounded.
  Layar adalah tabel berisi kotak-kotak, jadi semuanya dibulatkan.
- One matrix can do many movements at once, and the first one is on the right.
  Satu matriks bisa melakukan banyak gerakan sekaligus, dan gerakan pertama ada di kanan.
- Dividing by the distance makes a picture look real.
  Membagi dengan jarak membuat gambar terlihat nyata.
- Every pixel remembers how near its nearest thing is.
  Setiap piksel mengingat seberapa dekat benda terdekatnya.
- The dot product says how directly the light hits.
  Dot product mengatakan seberapa lurus cahaya mengenai permukaan.
