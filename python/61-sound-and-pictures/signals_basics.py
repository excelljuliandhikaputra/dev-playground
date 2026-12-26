"""
Topic 61 - Sound and Pictures
Topik 61 - Suara dan Gambar
===========================
EN: Topics covered in this lesson file. Read it before signals_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum signals_exercises_unsolved.py.

    1. A sound is a list of numbers        | Suara adalah deretan angka
    2. Blocks with reshape                 | Blok dengan reshape
    3. Every sound is a mix of tones       | Setiap suara adalah campuran nada
    4. Changing the mix                    | Mengubah campurannya
    5. A picture is a table of numbers     | Gambar adalah tabel angka
    6. The trap of uint8                   | Jebakan uint8
    7. Smaller pictures                    | Gambar yang lebih kecil
    8. Dark or bright                      | Gelap atau terang
    9. Things in a picture                 | Benda di dalam gambar
   10. Pictures as a mix of patterns       | Gambar sebagai campuran pola
   11. Common mistakes                     | Kesalahan umum

Run this file:  python signals_basics.py
EN: You need Topic 14. Topic 30 (convolution) is a good neighbor: there a model looks at pictures, here you
    prepare them. It goes well with a course about signal or image processing.
ID: Kamu butuh Topik 14. Topik 30 (konvolusi) adalah pasangan yang cocok: di sana sebuah model melihat gambar,
    di sini kamu menyiapkannya. Cocok sebagai teman kuliah Pengolahan Sinyal atau Pengolahan Citra.
"""

import math

import numpy as np


# ---------------------------------------------------------------------------
# 1. A sound is a list of numbers
# EN: A microphone measures the air pressure many times per second, for example 8000 times on the phone and
#     44100 times in music. This number is the rate. A pure tone is a sine wave: its frequency in Hz says how
#     many waves fit into one second. More waves sound higher. Number n is measured at the time n / rate.
# ID: Mikrofon mengukur tekanan udara berkali-kali per detik, misalnya 8000 kali di telepon dan 44100 kali di
#     musik. Angka ini disebut rate. Nada murni adalah gelombang sinus: frekuensinya dalam Hz mengatakan
#     berapa gelombang yang muat dalam satu detik. Makin banyak gelombang, makin tinggi bunyinya. Angka nomor
#     n diukur pada waktu n / rate.
# ---------------------------------------------------------------------------
rate = 8
time = np.arange(8) / rate
print(time)                                             # [0.    0.125 0.25  0.375 0.5   0.625 0.75  0.875]
print(np.sin(2 * np.pi * 1 * time).round(2))                         # 1 Hz: one wave in one second / satu gelombang dalam satu detik


# ---------------------------------------------------------------------------
# 2. Blocks with reshape
# EN: 5 numbers don't fit into blocks of 2. So cut off the rest first: 5 // 2 * 2 is 4. reshape(-1, 2) makes
#     rows of 2 numbers, and -1 means: calculate yourself how many rows. The loudness is not the mean, because
#     plus and minus cancel each other out. So square first, then take the mean, then the root.
# ID: 5 angka tidak pas dibagi menjadi blok berisi 2. Jadi potong dulu sisanya: 5 // 2 * 2 adalah 4.
#     reshape(-1, 2) membuat baris berisi 2 angka, dan -1 berarti: hitung sendiri berapa barisnya. Kerasnya
#     suara bukan rata-rata, karena plus dan minus saling menghapus. Jadi kuadratkan dulu, lalu rata-ratanya,
#     lalu akarnya.
# ---------------------------------------------------------------------------
signal = np.array([3, -3, 1, 1, 9])
blocks = signal[:len(signal) // 2 * 2].reshape(-1, 2)
print(blocks.tolist(), blocks.mean(axis=1), np.sqrt((blocks ** 2).mean(axis=1)))  # [[3, -3], [1, 1]] [0. 1.] [3. 1.]


# ---------------------------------------------------------------------------
# 3. Every sound is a mix of tones (Fourier)
# EN: You can build every signal from sine waves. np.fft.rfft finds the recipe: how much of every frequency is
#     in it. The result contains complex numbers, np.abs gives the strength. rfftfreq needs the time between
#     two numbers, 1 / rate, and tells you the frequency of every place. Place 0 is the frequency 0, the part
#     that never moves. With 1 second of sound, the frequencies are 0, 1, 2, ... Hz. With 0.1 seconds, they
#     are only 0, 10, 20, ... Hz: a short sound can't be measured exactly. The highest one is half of the
#     rate.
# ID: Kamu bisa menyusun setiap sinyal dari gelombang sinus. np.fft.rfft menemukan resepnya: seberapa banyak
#     setiap frekuensi ada di dalamnya. Hasilnya berisi bilangan kompleks, np.abs memberi kekuatannya.
#     rfftfreq butuh jarak waktu antara dua angka, 1 / rate, dan memberi tahu frekuensi setiap tempat. Tempat
#     0 adalah frekuensi 0, bagian yang tidak pernah bergerak. Dengan 1 detik suara, frekuensinya 0, 1, 2, ...
#     Hz. Dengan 0.1 detik, hanya 0, 10, 20, ... Hz: suara pendek tidak bisa diukur dengan teliti. Yang
#     tertinggi adalah setengah dari rate.
# ---------------------------------------------------------------------------
rate = 20
time = np.arange(20) / rate
mix = 5 + 1.0 * np.sin(2 * np.pi * 3 * time) + 0.5 * np.sin(2 * np.pi * 8 * time)
strength = np.abs(np.fft.rfft(mix))
frequencies = np.fft.rfftfreq(len(mix), 1 / rate)
for frequency, value in zip(frequencies, strength):
    print(f"{frequency:>4.0f} Hz {value:>6.1f} {'#' * round(value / 2)}")
print(np.argsort([5, 1, 9, 7]))                                      # the places, from the smallest to the biggest value / tempatnya, dari nilai terkecil ke terbesar
print(np.abs(frequencies - 7.7).argmin())                            # the place that is nearest to 7.7 Hz / tempat yang paling dekat dengan 7.7 Hz


# ---------------------------------------------------------------------------
# 4. Changing the mix
# EN: Set a part of the recipe to 0, and cook again: np.fft.irfft turns the recipe back into a signal. This
#     removes a hum, makes a voice clearer, or turns the bass down. The recipe doesn't say whether the signal
#     had 20 or 21 numbers, so give irfft the length.
# ID: Ubah satu bagian resepnya menjadi 0, lalu masak lagi: np.fft.irfft mengubah resep kembali menjadi
#     sinyal. Ini menghilangkan dengungan, menjernihkan suara, atau mengecilkan bas. Resepnya tidak mengatakan
#     apakah sinyalnya punya 20 atau 21 angka, jadi beri irfft panjangnya.
# ---------------------------------------------------------------------------
parts = np.fft.rfft(mix)
parts[frequencies >= 5] = 0
clean = np.fft.irfft(parts, len(mix))
print(mix[:4].round(2), clean[:4].round(2))


# ---------------------------------------------------------------------------
# 5. A picture is a table of numbers
# EN: picture[row, column] is one pixel, from 0 (black) to 255 (white). A color picture has three such tables:
#     red, green and blue. The shape is (height, width), so the row comes first. Slices cut out a part:
#     picture[0:2, 1:3].
# ID: picture[baris, kolom] adalah satu piksel, dari 0 (hitam) sampai 255 (putih). Gambar berwarna punya tiga
#     tabel seperti itu: merah, hijau, dan biru. Shape-nya (tinggi, lebar), jadi baris lebih dulu. Slice
#     memotong sebagian: picture[0:2, 1:3].
# ---------------------------------------------------------------------------
picture = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print(picture.shape, picture[0, 2], picture[0:2, 1:3].tolist())  # (3, 3) 30 [[20, 30], [50, 60]]


# ---------------------------------------------------------------------------
# 6. The trap of uint8
# EN: Pictures from files have the type uint8: one byte per pixel, only 0 to 255. If a result is bigger, it
#     silently begins again at 0. So change to float first, calculate, round, and only then go back to uint8.
#     Without round, 63.9 becomes 63.
# ID: Gambar dari file bertipe uint8: satu byte per piksel, hanya 0 sampai 255. Kalau hasilnya lebih besar, ia
#     diam-diam mulai lagi dari 0. Jadi ubah dulu ke float, hitung, bulatkan, dan baru kembali ke uint8. Tanpa
#     round, 63.9 menjadi 63.
# ---------------------------------------------------------------------------
small = np.array([100, 200], dtype=np.uint8)
print(small + small, small.astype(float) + small)       # [200 144] [200. 400.]
print(np.array([63.9]).astype(np.uint8), np.array([63.9]).round().astype(np.uint8))  # [63] [64]


# ---------------------------------------------------------------------------
# 7. Smaller pictures
# EN: Taking only every second pixel loses thin lines. The mean of every block is better. reshape can cut a
#     table into blocks: a 4 x 6 picture becomes (2, 2, 3, 2) = 2 rows of blocks, 2 pixels down, 3 columns of
#     blocks, 2 pixels to the right. Then take the mean over the axes 1 and 3, the pixels inside a block. Two
#     loops also work.
# ID: Mengambil hanya setiap piksel kedua menghilangkan garis tipis. Rata-rata setiap blok lebih baik. reshape
#     bisa memotong tabel menjadi blok: gambar 4 x 6 menjadi (2, 2, 3, 2) = 2 baris blok, 2 piksel ke bawah, 3
#     kolom blok, 2 piksel ke kanan. Lalu ambil rata-rata pada axis 1 dan 3, yaitu piksel di dalam satu blok.
#     Dua loop juga bisa.
# ---------------------------------------------------------------------------
print(np.arange(24).reshape(4, 6).reshape(2, 2, 3, 2).mean(axis=(1, 3)))
# [[ 3.5  5.5  7.5]
#  [15.5 17.5 19.5]]


# ---------------------------------------------------------------------------
# 8. Dark or bright
# EN: To count coins, you only want to know: coin or table? Everything above a limit is True. But which limit?
#     Try all of them, and take the one where the two groups are far apart and both are big enough. That is
#     Otsu's method, and every scanner app uses something like it.
# ID: Untuk menghitung koin, kamu hanya ingin tahu: koin atau meja? Semua yang di atas sebuah limit bernilai
#     True. Tapi limit yang mana? Coba semuanya, lalu ambil yang membuat dua kelompok berjauhan dan keduanya
#     cukup besar. Itulah metode Otsu, dan setiap aplikasi scanner memakai sesuatu yang mirip.
# ---------------------------------------------------------------------------
values = np.array([10, 12, 11, 200, 210])
for limit in (10, 12, 200):
    dark = values <= limit
    print(limit, round(dark.mean() * (~dark).mean() * (values[~dark].mean() - values[dark].mean()) ** 2, 1))


# ---------------------------------------------------------------------------
# 9. Things in a picture
# EN: Take one True pixel, then its neighbors, then their neighbors, until nothing new comes. That is one
#     thing. Then begin again with a pixel that is still left. A list that grows while you go through it does
#     this without recursion (Topic 24). np.nonzero returns the rows and the columns of all True pixels, zip
#     turns them into places.
# ID: Ambil satu piksel True, lalu tetangganya, lalu tetangga mereka, sampai tidak ada yang baru. Itu satu
#     benda. Lalu mulai lagi dengan piksel yang masih tersisa. List yang bertambah saat kamu melewatinya bisa
#     melakukan ini tanpa rekursi (Topik 24). np.nonzero mengembalikan baris dan kolom dari semua piksel True,
#     zip mengubahnya menjadi tempat.
# ---------------------------------------------------------------------------
mask = np.array([[True, False, True], [False, False, True]])
rows, columns = np.nonzero(mask)
print(list(zip(rows.tolist(), columns.tolist())))       # [(0, 0), (0, 2), (1, 2)]


# ---------------------------------------------------------------------------
# 10. Pictures as a mix of patterns (JPEG)
# EN: Part 3 also works for pictures. A block of 8 x 8 pixels is a mix of 64 patterns, from one flat gray to a
#     fine chessboard. In a photo, most of the fine patterns are almost 0. Set them to 0 and don't save them:
#     the file is 10 times smaller, and you hardly see it. C is the matrix with the 8 waves, and C.T goes
#     back, because C @ C.T is the identity matrix.
# ID: Bagian 3 juga berlaku untuk gambar. Blok berisi 8 x 8 piksel adalah campuran 64 pola, dari satu abu-abu
#     rata sampai papan catur yang rapat. Di sebuah foto, kebanyakan pola yang rapat hampir 0. Ubah menjadi 0
#     dan jangan simpan: file-nya 10 kali lebih kecil, dan kamu hampir tidak melihatnya. C adalah matriks
#     dengan 8 gelombang, dan C.T mengembalikannya, karena C @ C.T adalah matriks identitas.
# ---------------------------------------------------------------------------
# The same with 2 x 2 pixels / Hal yang sama dengan 2 x 2 piksel
C = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
block = np.array([[10.0, 11.0], [10.0, 11.0]])
parts = C @ block @ C.T
print(parts.round(2).tolist(), np.count_nonzero(np.abs(parts) > 5))
parts[np.abs(parts) < 5] = 0
print((C.T @ parts @ C).round(2).tolist())                           # only one number was saved / hanya satu angka yang disimpan


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Calculating with uint8. The result is wrong without any error message.
#     - Mixing up rows and columns: picture[y, x], not picture[x, y].
#     - Forgetting the frequency 0. If the signal isn't around 0, it is always the strongest one.
#     - Changing the picture that you received: a slice is a window into the same data. Use .copy().
#     - Preparing training pictures differently from new pictures. Then the model sees something that it doesn't know.
# ID: - Menghitung dengan uint8. Hasilnya salah tanpa pesan error apa pun.
#     - Tertukar antara baris dan kolom: picture[y, x], bukan picture[x, y].
#     - Lupa frekuensi 0. Kalau sinyalnya tidak berada di sekitar 0, itu selalu yang terkuat.
#     - Mengubah gambar yang kamu terima: slice adalah jendela ke data yang sama. Pakai .copy().
#     - Menyiapkan gambar latih dengan cara berbeda dari gambar baru. Maka modelnya melihat sesuatu yang tidak
#       dikenalnya.
# ---------------------------------------------------------------------------
