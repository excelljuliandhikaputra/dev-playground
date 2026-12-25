# Hints: Topic 23 / Petunjuk: Topik 23

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Di modul ini kamu menulis kode yang mencari kesalahan di kode lain. Tanyakan selalu: "Kalau aku mau merusak fungsi ini tanpa ketahuan, apa yang kuubah?" Lalu tulis test yang menangkapnya.

## 1. works

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 3: fungsi bisa dikirim sebagai argumen, dan `func(*args)` membuka tuple menjadi argumen. Kalau func crash, itu juga berarti salah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    return ___ == ___
except Exception:
    return ___
```

</details>

## 2. check_is_passing

<details><summary>Petunjuk 1: cara berpikir</summary>

Kesalahan paling umum ada di tepi: `>` padahal harusnya `>=`, atau batasnya 60, bukan 65. Nilai mana yang memberi hasil berbeda untuk kode yang benar dan yang salah? Jangan lupa nilai desimal tepat di bawah batas.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
cases = [(0, False), (___, False), (___, True), (100, True), (64, False), (66, True)]
return all(works(func, (score,), expected) for score, expected in cases)
```

</details>

## 3. check_average

<details><summary>Petunjuk 1: cara berpikir</summary>

Pakai pola `cases` yang sama. Setiap kasus menangkap satu jenis bug: list kosong (bagi nol), satu item, hasil yang harus dibulatkan, angka negatif, dan angka nol yang tidak boleh dilewati.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
cases = [
    ([], ___),
    ([80], ___),
    ([1, 2, 2], ___),
    ([-5, 0, 2], ___),
    ([0, 0, 9], ___),
    ([1, 2], ___),
]
return all(works(func, (scores,), expected) for scores, expected in cases)
```

</details>

## 4. check_initials

<details><summary>Petunjuk 1: cara berpikir</summary>

Bug yang mungkin: hanya mengambil huruf pertama, lupa huruf besar, gagal kalau namanya hanya satu kata, memakai `split(" ")` sehingga spasi ganda membuat crash, atau crash di teks kosong. Buat satu kasus untuk masing-masing.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
cases = [
    ("ani wijaya", ___),
    ("Citra", ___),
    ("a b c", ___),
    ("ani  wijaya", ___),
    (" ani wijaya ", ___),
    ("", ___),
    ("   ", ___),
]
return all(works(func, (name,), expected) for name, expected in cases)
```

</details>

## 5. raises

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 4. Ada tiga kemungkinan: error yang benar, error lain, dan tidak ada error sama sekali. Hanya yang pertama yang `True`. Dua `except` berurutan boleh; yang lebih khusus ditulis lebih dulu.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
try:
    func(*args)
except ___:
    return True
except Exception:
    return ___
return ___
```

</details>

## 6. parse_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 9 (guard clause): tangani satu masalah, langsung `return None`, lanjut ke masalah berikutnya. Jadi tidak perlu `if` di dalam `if`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
parts = line.split(",")
if len(parts) != ___:
    return None
name = parts[0].strip()
if name == ___:
    return None
try:
    score = int(___)
except ___:
    return None
if score < 0 or score > ___:
    return None
return name, score
```

</details>

## 7. ticket_price

<details><summary>Petunjuk 1: cara berpikir</summary>

Baca `old_ticket_price` dan cari yang berulang: tambahan akhir pekan muncul tiga kali, padahal selalu sama. Hitung dulu harga dasarnya, lalu tambahkan akhir pekan SEKALI di akhir. Semua angka diganti konstanta yang sudah disediakan di atas fungsi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
price = NORMAL_PRICE
if age < ___:
    price = ___
elif is_student:
    price = NORMAL_PRICE - NORMAL_PRICE * ___
if is_weekend:
    price = price + ___
return price
```

</details>

## 8. summary_line

<details><summary>Petunjuk 1: cara berpikir</summary>

Tidak ada angka atau kata yang boleh ditulis tetap: jumlah, batas lulus, dan "student"/"students" semuanya bergantung pada data. `scores.index(max(scores))` memberi posisi nilai tertinggi.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if not names:
    return "No students"
passed = len([score for score in scores if score >= ___])
word = "student" if ___ else "students"
best = scores.index(___)
return f"{passed} of {___} {word} passed (minimum {passing}), best: {names[best]} {scores[best]}"
```

</details>

## 9. TestShippingCost

<details><summary>Petunjuk 1: cara berpikir</summary>

Basics bagian 6. Setiap method harus diawali `test_`, dan memanggil `shipping_cost(...)`. Yang perlu diuji: tepat 1 kg, sebagian kg (1.2), beberapa kg utuh, dan error untuk 0 dan angka negatif.

Untuk error: `with self.assertRaises(ValueError):` lalu panggil fungsinya di baris yang menjorok. Satu panggilan per `with`, karena baris setelah error tidak pernah dijalankan.

</details>

## 10. first_difference

<details><summary>Petunjuk 1: cara berpikir</summary>

"Perilaku" sebuah fungsi adalah hasilnya, ATAU jenis error-nya. Buat fungsi kecil di dalam fungsi yang mengembalikan keduanya dalam bentuk yang bisa dibandingkan dengan `!=`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
def behaviour(func, args):
    try:
        return "result", ___
    except Exception as error:
        return "error", type(___)

for args in inputs:
    if behaviour(old, args) != behaviour(___):
        return ___
return None
```

</details>
