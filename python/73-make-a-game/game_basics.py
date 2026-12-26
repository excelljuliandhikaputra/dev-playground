"""
Topic 73 - Make a Game
Topik 73 - Membuat Game
=======================
EN: Topics covered in this lesson file. Read it before game_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum game_exercises_unsolved.py.

    1. The loop behind every game         | Loop di balik setiap game
    2. Small steps of the same size       | Langkah kecil yang sama besar
    3. A jump that feels right            | Lompatan yang terasa pas
    4. Two boxes                          | Dua kotak
    5. One direction after the other      | Satu arah demi satu arah
    6. The camera                         | Kamera
    7. A level made of text               | Level dari teks
    8. A map that shows the way           | Peta yang menunjukkan jalan
    9. Enemies with a state               | Musuh dengan state
   10. Everything falls                   | Semuanya jatuh
   11. A program that plays               | Program yang bermain
   12. Common mistakes                    | Kesalahan umum

Run this file:  python game_basics.py
EN: You need Topic 12 (intermediate Python) and Topic 24 (algorithms, for the waiting list in Exercise 7). It
    goes well with a course about game programming. Nothing here needs a special game library: the ideas are
    the same in Unity, Godot, or pygame.
ID: Kamu butuh Topik 12 (Python menengah) dan Topik 24 (algoritma, untuk daftar tunggu di Soal 7). Cocok
    sebagai teman kuliah pemrograman game. Tidak ada yang butuh library game khusus: idenya sama di Unity,
    Godot, atau pygame.
"""


# ---------------------------------------------------------------------------
# 1. The loop behind every game
# EN: A film shows pictures that already exist. A game makes them while you play, again and again:
#         read the keys  ->  move the world a little  ->  draw everything
#     With tkinter, which comes with Python, window.after(10, draw) means "call draw again in 10 ms".
# ID: Film menampilkan gambar yang sudah ada. Game membuatnya saat kamu bermain, berulang-ulang:
#         baca tombol  ->  gerakkan dunianya sedikit  ->  gambar semuanya
#     Dengan tkinter, yang sudah ada di Python, window.after(10, draw) berarti "panggil draw lagi dalam 10 ms".
# ---------------------------------------------------------------------------
x = 0
for picture, key in enumerate(["right", "right", None, "left"]):
    x += {"right": 3, "left": -3}.get(key, 0)
    print("picture / gambar", picture, "." * x + "@")
    # picture / gambar 0 ...@
    # picture / gambar 1 ......@
    # picture / gambar 2 ......@
    # picture / gambar 3 ...@


# ---------------------------------------------------------------------------
# 2. Small steps of the same size
# EN: "3 pixels per picture" is twice as fast on a computer with twice as many pictures. So count time instead
#     of pictures: put the time that has passed into a savings box, and pay every step of the world from it.
#     The rest stays in the box. After a long break, don't try to catch up on everything: this takes time as
#     well, and the game never recovers.
# ID: "3 piksel per gambar" dua kali lebih cepat di komputer yang gambarnya dua kali lebih banyak. Jadi hitung
#     waktunya, bukan gambarnya: masukkan waktu yang sudah lewat ke celengan, dan bayar setiap langkah
#     dunianya dari sana. Sisanya tetap di celengan. Setelah jeda yang panjang, jangan mengejar semuanya: itu
#     juga butuh waktu, dan gamenya tidak pernah pulih.
# ---------------------------------------------------------------------------
saved = 13 + 35  # ms: the rest from before + the new time / sisa dari tadi + waktu yang baru
print(divmod(saved, 20))                                # (2, 8)


# ---------------------------------------------------------------------------
# 3. A jump that feels right
# EN: While jumping, the speed gets smaller by the same amount in every second (gravity), until it is 0 at the
#     top. So on the way up, the average speed is half of the speed at the start. A designer says "2 meters
#     high, after half a second at the top", and you calculate the rest.
# ID: Saat melompat, kecepatannya berkurang dengan jumlah yang sama setiap detik (gravitasi), sampai 0 di
#     puncak. Jadi selama naik, kecepatan rata-ratanya setengah dari kecepatan awal. Seorang desainer berkata
#     "2 meter tingginya, setengah detik sampai puncak", dan kamu menghitung sisanya.
# ---------------------------------------------------------------------------
height, speed = 0, 50
for second in range(1, 6):
    height, speed = height + (speed + speed - 10) / 2, speed - 10
    print(f"{second} s: height / tinggi {height:.0f}, speed / kecepatan {speed}")
    # 1 s: height / tinggi 45, speed / kecepatan 40
    # 2 s: height / tinggi 80, speed / kecepatan 30
    # 3 s: height / tinggi 105, speed / kecepatan 20
    # 4 s: height / tinggi 120, speed / kecepatan 10
    # 5 s: height / tinggi 125, speed / kecepatan 0


# ---------------------------------------------------------------------------
# 4. Two boxes
# EN: Almost every game calculates with boxes instead of the real shapes. Two boxes don't touch if one of them
#     is completely left, right, above, or below of the other one. Otherwise, they overlap. Many players like
#     it better if the box of the enemy is a bit smaller than its picture.
# ID: Hampir semua game menghitung dengan kotak, bukan bentuk aslinya. Dua kotak tidak bersentuhan kalau salah
#     satunya sepenuhnya di kiri, kanan, atas, atau bawah yang lain. Selain itu, keduanya bertumpuk. Banyak
#     pemain lebih suka kalau kotak musuhnya sedikit lebih kecil dari gambarnya.
# ---------------------------------------------------------------------------
for left in (5, 10, 15):
    print("0-10 and / dan", f"{left}-{left + 4}:", 0 < left + 4 and left < 10)
    # 0-10 and / dan 5-9: True
    # 0-10 and / dan 10-14: False
    # 0-10 and / dan 15-19: False


# ---------------------------------------------------------------------------
# 5. One direction after the other
# EN: If you first move and then ask "am I inside of a wall?", a fast box is already behind it. Better: find
#     the first wall on the way and go only that far. And do it first sideways, then up or down. Then the
#     player can run along the floor and slide down a wall, although it is always touching something.
# ID: Kalau kamu bergerak dulu lalu bertanya "apakah aku di dalam dinding?", kotak yang cepat sudah ada di
#     baliknya. Lebih baik: cari dinding pertama di jalannya dan bergerak sejauh itu saja. Dan lakukan ke
#     samping dulu, baru naik atau turun. Dengan begitu pemainnya bisa berlari di lantai dan meluncur turun di
#     dinding, walaupun selalu menyentuh sesuatu.
# ---------------------------------------------------------------------------
right_side, way = 10, 50
walls_on_the_way = [45, 30, 90]  # left edges / tepi kiri
print(min([way] + [wall - right_side for wall in walls_on_the_way if wall >= right_side]))  # 20


# ---------------------------------------------------------------------------
# 6. The camera
# EN: The camera is only one subtraction: place on the screen = place in the level - place of the camera. min
#     and max keep it inside of the level.
# ID: Kamera hanyalah satu pengurangan: tempat di layar = tempat di level - tempat kamera. min dan max
#     menjaganya tetap di dalam level.
# ---------------------------------------------------------------------------
for player in (30, 500, 990):
    camera = min(max(player - 200, 0), 1000 - 400)
    print("player / pemain", player, "camera / kamera", camera, "on the screen / di layar", player - camera)
    # player / pemain 30 camera / kamera 0 on the screen / di layar 30
    # player / pemain 500 camera / kamera 300 on the screen / di layar 200
    # player / pemain 990 camera / kamera 600 on the screen / di layar 390


# ---------------------------------------------------------------------------
# 7. A level made of text
# EN: In a text file, you can see your level while you write it, and everybody can make new ones without
#     programming. The program reads it with two loops. Joining walls makes the game faster, and nobody gets
#     stuck between two tiles any more.
# ID: Di file teks, kamu bisa melihat levelmu saat menulisnya, dan semua orang bisa membuat level baru tanpa
#     programming. Programnya membacanya dengan dua loop. Menggabungkan dinding membuat game lebih cepat, dan
#     tidak ada lagi yang tersangkut di antara dua petak.
# ---------------------------------------------------------------------------
level = ["..o", "G##"]
for row, text in enumerate(level):
    for column, tile in enumerate(text):
        if tile != ".":
            print(repr(tile), "at / di", (column * 40, row * 40))


# ---------------------------------------------------------------------------
# 8. A map that shows the way (flow field)
# EN: Start at the player and write 0. All neighbors get 1, their neighbors 2, and so on: this is
#     breadth-first search (Topic 24), but only once for all enemies. A for loop also visits what you append
#     to the list while it runs, so the list is the waiting line.
# ID: Mulai dari pemain dan tulis 0. Semua tetangganya mendapat 1, tetangga mereka 2, dan seterusnya: ini
#     breadth-first search (Topik 24), tapi hanya sekali untuk semua musuh. Loop for juga mengunjungi apa yang
#     kamu append ke list saat ia berjalan, jadi list itu adalah antreannya.
# ---------------------------------------------------------------------------
waiting = [1]
for number in waiting:
    if number < 8:
        waiting += [2 * number, 2 * number + 1]
print(waiting)                                          # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]


# ---------------------------------------------------------------------------
# 9. Enemies with a state (state machine)
# EN: An enemy that reacts to everything at once feels like a machine. So it gets a state, and for every
#     state, you write down what can happen in it. This also works for menus, doors, and the player ("stands",
#     "runs", "falls"). Without a state, you get ten True/False variables that contradict each other.
# ID: Musuh yang langsung bereaksi pada semuanya terasa seperti mesin. Jadi ia diberi state, dan untuk setiap
#     state kamu menulis apa yang bisa terjadi di dalamnya. Ini juga cocok untuk menu, pintu, dan pemain
#     ("berdiri", "berlari", "jatuh"). Tanpa state, kamu mendapat sepuluh variabel True/False yang saling
#     bertentangan.
# ---------------------------------------------------------------------------
state = "closed"
for event in ("push", "wait", "push"):
    state = {("closed", "push"): "open", ("open", "wait"): "closed"}.get((state, event), state)
    print(event, "->", state)
    # push -> open
    # wait -> closed
    # push -> open


# ---------------------------------------------------------------------------
# 10. Everything falls
# EN: First find everything that disappears, then remove it all at once. If you remove while you search, the
#     second half of a cross is not found any more. Falling is easy if you look at columns: take the candies
#     without the empty tiles, and fill up with dots at the top. zip(*rows) turns rows into columns, and back.
# ID: Cari dulu semua yang hilang, lalu hapus semuanya sekaligus. Kalau kamu menghapus sambil mencari, paruh
#     kedua dari sebuah silang tidak ditemukan lagi. Jatuh itu mudah kalau kamu melihat kolomnya: ambil
#     permennya tanpa petak kosong, lalu isi dengan titik di atas. zip(*rows) mengubah baris menjadi kolom,
#     dan sebaliknya.
# ---------------------------------------------------------------------------
print("a.b.".replace(".", "").rjust(4, "."), ["".join(column) for column in zip(*["abc", "def"])])  # ..ab ['ad', 'be', 'cf']


# ---------------------------------------------------------------------------
# 11. A program that plays
# EN: Try every possible move, give each result a number, and take the best one. The number is the clever
#     part: it says what a good position looks like. For falling blocks, that is low and without holes. A
#     piece turns by 90 degrees if you read its rows from the bottom to the top and turn them into columns.
# ID: Coba setiap langkah yang mungkin, beri setiap hasil sebuah angka, dan ambil yang terbaik. Angkanya
#     adalah bagian pintarnya: ia mengatakan seperti apa posisi yang bagus. Untuk balok yang jatuh, itu
#     berarti rendah dan tanpa lubang. Sebuah piece berputar 90 derajat kalau kamu membaca barisnya dari bawah
#     ke atas dan mengubahnya menjadi kolom.
# ---------------------------------------------------------------------------
piece = ["#..", "###"]
for row in zip(*piece[::-1]):
    print("".join(row))
    # ##
    # #.
    # #.
print("..#.#".lstrip("."))  # everything below the top of a column / semua di bawah puncak sebuah kolom


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Starting with the giant game of your dreams. Make one screen that is fun first.
#     - Beautiful pictures before the first playable version. Colored boxes are enough.
#     - Speed per picture instead of per second.
#     - y grows downwards on the screen: jumping means a negative speed.
#     - Making it too hard, because you have played it 500 times. Watch somebody else (Topic 72).
#     - Using pictures and music of others without permission. Look for a free license, and name the author.
# ID: - Memulai dengan game raksasa impianmu. Buat dulu satu layar yang seru.
#     - Gambar indah sebelum versi pertama yang bisa dimainkan. Kotak berwarna sudah cukup.
#     - Kecepatan per gambar, bukan per detik.
#     - y membesar ke bawah di layar: melompat berarti kecepatan negatif.
#     - Membuatnya terlalu sulit, karena kamu sudah memainkannya 500 kali. Amati orang lain (Topik 72).
#     - Memakai gambar dan musik orang lain tanpa izin. Cari yang lisensinya bebas, dan sebutkan pembuatnya.
# ---------------------------------------------------------------------------
