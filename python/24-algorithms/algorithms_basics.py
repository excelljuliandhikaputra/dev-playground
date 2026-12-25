"""
Topic 24 - Algorithms & Data Structures
Topik 24 - Algoritma & Struktur Data
=======================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Counting steps: Big-O               | Menghitung langkah: Big-O
    2. Linear search                       | Pencarian linear
    3. Binary search                       | Pencarian biner
    4. dict and set: instant lookup        | dict dan set: pencarian instan
    5. Stack: last in, first out           | Stack: masuk terakhir, keluar pertama
    6. Queue: first in, first out          | Queue: masuk pertama, keluar pertama
    7. Selection sort                      | Selection sort
    8. Recursion                           | Rekursi
    9. Merge sort                          | Merge sort
   10. Shortest path in a grid (BFS)       | Jalan terpendek di grid (BFS)
   11. Common mistakes                     | Kesalahan umum

Run this file:  python algorithms_basics.py
EN: Only plain Python, nothing to install.
ID: Hanya Python biasa, tidak perlu instal apa pun.
"""

from collections import deque


# ---------------------------------------------------------------------------
# 1. Counting steps: Big-O
# EN: An algorithm is a recipe. To compare two recipes we don't measure seconds (a faster
#     laptop changes those), we count how the number of STEPS grows with the size n:
#         O(1)        always the same            looking up a dict key
#         O(log n)    n doubles -> 1 step more   binary search
#         O(n)        n doubles -> doubles       one loop
#         O(n log n)  a little more than n       good sorting
#         O(n^2)      n doubles -> 4 times       a loop inside a loop
# ID: Algoritma adalah resep. Untuk membandingkan dua resep, kita tidak mengukur detik (laptop
#     yang lebih cepat mengubahnya), tapi menghitung bagaimana jumlah LANGKAH tumbuh seiring
#     ukuran n (lihat tabel di atas).
# ---------------------------------------------------------------------------
print("n       n*n")
for n in (10, 100, 1000):
    print(f"{n:<7} {n * n}")
    # 10      100
    # 100     10000
    # 1000    1000000


# ---------------------------------------------------------------------------
# 2. Linear search
# EN: Look at every item from the start. Works on any list. Worst case: n steps.
# ID: Lihat setiap item dari awal. Bisa untuk list apa pun. Kasus terburuk: n langkah.
# ---------------------------------------------------------------------------
def linear_steps(items, target):
    steps = 0
    for item in items:
        steps += 1
        if item == target:
            break
    return steps


numbers = list(range(1000))             # 0, 1, 2, ..., 999
print(linear_steps(numbers, 999))                       # 1000


# ---------------------------------------------------------------------------
# 3. Binary search
# EN: Only for a SORTED list. Look at the middle: too small? Forget the left half. Too big?
#     Forget the right half. Every step throws away half of the list, like searching a name in
#     a phone book.
# ID: Hanya untuk list yang TERURUT. Lihat bagian tengah: terlalu kecil? Lupakan separuh kiri.
#     Terlalu besar? Lupakan separuh kanan. Setiap langkah membuang separuh list, seperti
#     mencari nama di buku telepon.
# ---------------------------------------------------------------------------
def binary_steps(items, target):
    low, high = 0, len(items) - 1       # the part where the target can still be
    steps = 0
    while low <= high:
        steps += 1
        middle = (low + high) // 2
        if items[middle] == target:
            return steps
        if items[middle] < target:
            low = middle + 1            # it must be on the right / pasti di kanan
        else:
            high = middle - 1           # it must be on the left / pasti di kiri
    return steps


print(binary_steps(numbers, 999))                       # 10
print(binary_steps(list(range(1000000)), 999999))       # 20


# ---------------------------------------------------------------------------
# 4. dict and set: instant lookup
# EN: `x in some_list` checks item by item: O(n). `x in some_set` and `x in some_dict` jump
#     straight to the right place: O(1). So REMEMBER what you have already seen in a set or
#     dict, instead of searching the list again.
# ID: `x in list` mengecek satu per satu: O(n). `x in set` dan `x in dict` langsung melompat ke
#     tempatnya: O(1). Jadi INGAT yang sudah kamu lihat di set atau dict, daripada mencari
#     ulang di list.
# ---------------------------------------------------------------------------
def first_repeated(items):
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


print(first_repeated(["Ani", "Budi", "Citra", "Budi", "Ani"]))  # Budi


# ---------------------------------------------------------------------------
# 5. Stack: last in, first out
# EN: A pile of plates: you add on top and take from the top. A normal list does it: append()
#     and pop(). Used for undo, the back button, and checking brackets.
# ID: Tumpukan piring: tambah di atas, ambil dari atas. List biasa sudah bisa: append() dan
#     pop(). Dipakai untuk undo, tombol back, dan mengecek kurung.
# ---------------------------------------------------------------------------
history = []
history.append("home")
history.append("courses")
history.append("grades")
print(history.pop())                                    # grades
print(history[-1], history)                             # courses ['home', 'courses']
# EN: [-1] looks at the top without taking it. / ID: [-1] melihat yang teratas tanpa mengambil.


# ---------------------------------------------------------------------------
# 6. Queue: first in, first out
# EN: A line at the canteen. list.pop(0) is slow, because all other items must move. deque
#     (say "deck") is made for this: append() at the back, popleft() at the front.
# ID: Antrean di kantin. list.pop(0) lambat, karena semua item lain harus bergeser. deque
#     (dibaca "dek") dibuat untuk ini: append() di belakang, popleft() di depan.
# ---------------------------------------------------------------------------
line = deque(["Ani", "Budi"])
line.append("Citra")
print(line.popleft(), "is served")                      # Ani is served
print(list(line), len(line))                            # ['Budi', 'Citra'] 2


# ---------------------------------------------------------------------------
# 7. Selection sort
# EN: Find the smallest item, put it first; find the smallest of the rest, put it second; ...
#     Easy to understand, but O(n^2). In real life you use sorted(), which is O(n log n).
# ID: Cari item terkecil, taruh di depan; cari yang terkecil dari sisanya, taruh di urutan
#     kedua; dan seterusnya. Mudah dipahami, tapi O(n^2). Di dunia nyata pakai sorted(), yang
#     O(n log n).
# ---------------------------------------------------------------------------
cards = [4, 3, 5, 1, 2]
for start in range(len(cards)):
    smallest = start
    for position in range(start + 1, len(cards)):
        if cards[position] < cards[smallest]:
            smallest = position
    cards[start], cards[smallest] = cards[smallest], cards[start]      # swap / tukar
    print(cards)
    # [1, 3, 5, 4, 2]
    # [1, 2, 5, 4, 3]
    # [1, 2, 3, 4, 5]
    # [1, 2, 3, 4, 5]
    # [1, 2, 3, 4, 5]


# ---------------------------------------------------------------------------
# 8. Recursion
# EN: A function that calls itself with a SMALLER problem. It always needs two parts:
#         base case        so small that you know the answer -> stop
#         recursive case   make the problem smaller and call yourself
#     countdown_sum(3) = 3 + countdown_sum(2) = 3 + 2 + countdown_sum(1) = 3 + 2 + 1 + 0
#     Recursion shines when the data itself is nested, like folders inside folders.
# ID: Fungsi yang memanggil dirinya sendiri dengan masalah yang LEBIH KECIL. Selalu butuh dua
#     bagian:
#         base case        sudah sangat kecil sehingga jawabannya diketahui -> berhenti
#         recursive case   perkecil masalahnya lalu panggil diri sendiri
#     Rekursi paling berguna kalau datanya sendiri bertingkat, seperti folder di dalam folder.
# ---------------------------------------------------------------------------
def countdown_sum(n):
    if n == 0:                          # base case
        return 0
    return n + countdown_sum(n - 1)     # recursive case


print(countdown_sum(3), countdown_sum(100))             # 6 5050


def count_numbers(data):
    """Count the numbers in a list that can contain lists."""
    total = 0
    for item in data:
        if isinstance(item, list):      # isinstance: is this item a list? / apakah item ini list?
            total += count_numbers(item)
        else:
            total += 1
    return total


print(count_numbers([1, [2, 3], [4, [5, 6]]]))          # 6


# ---------------------------------------------------------------------------
# 9. Merge sort
# EN: Divide and conquer: split the list in two halves, sort each half (recursion!), and merge
#     two sorted halves by always taking the smaller first item. Watch how the merge goes:
#         [1, 5]  [2, 3]   ->  1
#         [5]     [2, 3]   ->  1 2
#         [5]     [3]      ->  1 2 3
#         [5]     []       ->  1 2 3 5
#     You write merge and merge sort yourself in Exercise 8 and 9.
# ID: Pecah lalu taklukkan: bagi list menjadi dua, urutkan setiap bagian (rekursi!), lalu
#     gabungkan dua bagian terurut dengan selalu mengambil item depan yang lebih kecil (lihat
#     contoh di atas). Kamu menulis sendiri merge dan merge sort di Soal 8 dan 9.
# ---------------------------------------------------------------------------
data = [5, 1, 3, 2]
middle = len(data) // 2
print(data[:middle], data[middle:])                     # [5, 1] [3, 2]


# ---------------------------------------------------------------------------
# 10. Shortest path in a grid (BFS)
# EN: Breadth-first search: visit everything 1 step away, then 2 steps away, and so on, like a
#     wave in water. A QUEUE gives exactly that order, a SET remembers where you have been. The
#     first time you reach the goal, you know the shortest way. Below: how many steps to every
#     place in a small room (# = wall).
# ID: Breadth-first search: kunjungi semua yang berjarak 1 langkah, lalu 2 langkah, dan
#     seterusnya, seperti gelombang di air. QUEUE memberi urutan itu, SET mengingat tempat yang
#     sudah dikunjungi. Saat pertama kali sampai di tujuan, itulah jalan terpendek. Di bawah:
#     jarak ke setiap tempat di ruangan kecil (# = tembok).
# ---------------------------------------------------------------------------
room = ["..#.",
        "#...",
        "..#."]
distance = {(0, 0): 0}                          # (row, column) -> steps; also our "seen" set
waiting = deque([(0, 0)])
while waiting:
    row, column = waiting.popleft()
    for row_change, column_change in ((-1, 0), (1, 0), (0, -1), (0, 1)):    # up, down, left, right
        place = (row + row_change, column + column_change)
        inside = 0 <= place[0] < len(room) and 0 <= place[1] < len(room[0])
        if inside and room[place[0]][place[1]] != "#" and place not in distance:
            distance[place] = distance[(row, column)] + 1
            waiting.append(place)
print(distance[(1, 1)], distance[(0, 3)], distance[(2, 0)])  # 2 5 4


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
#
# binary search on an unsorted list     -> wrong answers without any error.
#                                          jawaban salah tanpa pesan error.
# low = middle instead of middle + 1    -> the loop never ends.
#                                          loop tidak pernah berhenti.
# recursion without a base case         -> RecursionError: maximum recursion depth exceeded.
# forgetting `return` in the recursive case -> the answer is None.
#                                          jawabannya None.
# BFS without a "seen" set              -> you walk in circles forever.
#                                          berputar-putar selamanya.
# pop() on an empty list or deque       -> IndexError. Check it first: if stack:
#                                          cek dulu: if stack:
# ---------------------------------------------------------------------------
