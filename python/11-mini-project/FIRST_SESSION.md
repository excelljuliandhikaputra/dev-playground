# Your First 30 Minutes / 30 Menit Pertamamu

EN: In Indonesian. You fill in two small functions of Topic 11 and see your first [PASS].
ID: Kamu mengisi dua function kecil di Topik 11 dan melihat [PASS] pertamamu. Setelah itu kamu boleh berhenti.

## 1. Siapkan (5 menit)

Jalankan di terminal, satu per satu:

```powershell
cd $HOME\GitHub\dev-playground
```
```powershell
git pull
```
```powershell
python python\start.py 11
```
```powershell
code .
```

Di VS Code, buka `python`, `11-mini-project`, lalu `grade_manager_solved.py`. Tekan `Ctrl + F` dan cari `class Student`.

## 2. Function pertama (10 menit)

Kamu melihat `def __init__(self, name, scores):`, lalu penjelasan, lalu `pass`. Hapus `pass`, dan tulis dua baris di tempat itu, sejajar dengan `pass` tadi:

```python
        self.name = ___
        self.scores = ___
```

Isi `___` dengan parameter yang datang dari luar. Lihat baris `def`: apa saja nama parameternya?

Simpan dengan `Ctrl + S`, lalu periksa:

```powershell
python python\11-mini-project\grade_manager_solved.py --check
```

Cari baris nomor 1 di bagian atas hasilnya:

| Yang tertulis | Artinya |
|---|---|
| `[TODO]` | `pass` masih ada, atau filenya belum disimpan |
| `[FAIL]` | sudah ada isinya, tapi belum benar: baca `expected` dan `got` di bawahnya |
| `[PASS]` | benar |

Contoh: `got: "crashed: NameError: name 'score' is not defined"` berarti kamu menulis `score`, padahal nama parameternya lain. Bandingkan huruf demi huruf.

## 3. Function kedua (10 menit)

Cari `def score_to_grade`. Kamu sudah pernah menulis yang seperti ini di Topik 06. Mulai dari nilai tertinggi, dan pakai hanya `>=`:

```python
    if score >= 85:
        return "A"
    elif score >= ___:
        return "AB"
```

Lanjutkan sampai `"D"`, lalu `else` untuk `"E"`. Batas-batasnya ada di penjelasan function itu. Periksa lagi. Targetnya sekarang `Score: 2 / 21`.

## 4. Simpan ke GitHub (5 menit)

```powershell
git add python/11-mini-project/grade_manager_solved.py
```
```powershell
git commit -m "Start Python 11"
```
```powershell
git push
```

Setelah ini, pekerjaanmu juga ada di komputer yang lain (`git pull` di sana).

## Berikutnya

Selesai untuk hari ini. Sesi berikutnya ada di [STUDY_PLAN.md](../STUDY_PLAN.md), bagian "Jalur singkat". Kalau lupa sampai mana:

```powershell
python python\progress.py --short
```

Buntu lebih dari 15 menit? Buka [HINTS.md](HINTS.md).
