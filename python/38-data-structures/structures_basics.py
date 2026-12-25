"""
Topic 38 - Data Structures from Scratch
Topik 38 - Struktur Data dari Nol
=======================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. What a list costs                   | Berapa biaya sebuah list
    2. A node: a value and an arrow        | Node: nilai dan panah
    3. Walking along a linked list         | Menyusuri linked list
    4. Adding and removing: move an arrow  | Menambah dan menghapus: pindahkan panah
    5. Inside a dict: the hash table       | Isi sebuah dict: hash table
    6. Collisions and full tables          | Tabrakan dan tabel yang penuh
    7. Binary search tree                  | Binary search tree
    8. Walking through a tree              | Menyusuri tree
    9. Heap: always the smallest           | Heap: selalu yang terkecil
   10. Graph: who is connected to whom     | Graph: siapa terhubung dengan siapa
   11. Roads with costs: Dijkstra          | Jalan dengan biaya: Dijkstra
   12. Which one do I take?                | Pakai yang mana?

Run this file:  python structures_basics.py
EN: Only plain Python, nothing to install. Draw every structure on paper while you read.
ID: Hanya Python biasa, tidak perlu instal apa pun. Gambar setiap struktur di kertas sambil membaca.
"""

import heapq


# ---------------------------------------------------------------------------
# 1. What a list costs
# EN: A Python list is a row of numbered boxes. Box 500 is found at once: O(1). But inserting at
#     the FRONT means that every value moves one box further: n moves, O(n).
# ID: List Python adalah deretan kotak bernomor. Kotak 500 langsung ketemu: O(1). Tapi menyisipkan
#     di DEPAN berarti setiap nilai pindah satu kotak: n perpindahan, O(n).
# ---------------------------------------------------------------------------
def moves_for_front(count):
    """How many values move if you insert `count` values at the front, one after another?"""
    return sum(range(count))


for count in (10, 100, 1000):
    print(count, moves_for_front(count))
    # 10 45
    # 100 4950
    # 1000 499500


# ---------------------------------------------------------------------------
# 2. A node: a value and an arrow
# EN: A linked list has no numbered boxes. Every value sits in its own node, and the node only
#     knows the NEXT node. `next` is the arrow. The last arrow is None. The first node is called
#     head: whoever has the head has the whole list.
# ID: Linked list tidak punya kotak bernomor. Setiap nilai ada di node-nya sendiri, dan node itu
#     hanya tahu node BERIKUTNYA. `next` adalah panahnya. Panah terakhir adalah None. Node pertama
#     disebut head: siapa yang memegang head, memegang seluruh list.
# ---------------------------------------------------------------------------
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


third = Node("Citra")
second = Node("Budi", third)
head = Node("Ani", second)              # Ani -> Budi -> Citra -> None
print(head.value, head.next.value, head.next.next.value)  # Ani Budi Citra
print(head.next.next.next)                              # None


# ---------------------------------------------------------------------------
# 3. Walking along a linked list
# EN: Start at the head and follow the arrows until None. `node = node.next` is the most important
#     line of this topic. It changes only your variable, not the list.
# ID: Mulai dari head dan ikuti panahnya sampai None. `node = node.next` adalah baris terpenting di
#     topik ini. Baris itu hanya mengubah variabelmu, bukan list-nya.
# ---------------------------------------------------------------------------
def show(head):
    text = ""
    node = head
    while node is not None:
        text += f"{node.value} -> "
        node = node.next
    return text + "None"


print(show(head))                                       # Ani -> Budi -> Citra -> None
print(show(None))                                       # None


# ---------------------------------------------------------------------------
# 4. Adding and removing: move an arrow
# EN: A new front needs one new node whose arrow points to the old head. Nothing else moves: O(1).
#     To remove a node, let the node BEFORE it point past it. The first node has no node before it,
#     so removing the first one simply means: the head is now head.next.
# ID: Menambah di depan butuh satu node baru yang panahnya menunjuk head lama. Tidak ada yang lain
#     yang pindah: O(1). Untuk menghapus sebuah node, buat node SEBELUMNYA menunjuk ke node
#     sesudahnya. Node pertama tidak punya node sebelumnya, jadi menghapus yang pertama cukup
#     berarti: head sekarang adalah head.next.
# ---------------------------------------------------------------------------
head = Node("Eka", head)
print(show(head))                                       # Eka -> Ani -> Budi -> Citra -> None

before = head.next                      # Ani
before.next = before.next.next          # Ani now points past Budi / Ani kini melewati Budi
print(show(head))                                       # Eka -> Ani -> Citra -> None
head = head.next                        # forget the first one / lupakan yang pertama
print(show(head))                                       # Ani -> Citra -> None


# ---------------------------------------------------------------------------
# 5. Inside a dict: the hash table
# EN: How does a dict find a key among a million without searching? It CALCULATES the place. A hash
#     function turns the text into a number, and % turns the number into a bucket. Same text, same
#     bucket, every time.
# ID: Bagaimana dict menemukan sebuah key di antara sejuta tanpa mencari? Tempatnya DIHITUNG. Hash
#     function mengubah teks menjadi angka, dan % mengubah angka itu menjadi nomor bucket. Teks
#     yang sama selalu mendapat bucket yang sama.
# ---------------------------------------------------------------------------
def bucket_number(key, size):
    number = 0
    for character in key:
        number = number * 31 + ord(character)       # ord("A") is 65: every character has a number
    return number % size


for name in ("Ani", "Budi", "Citra", "Dimas"):
    print(name, bucket_number(name, 4))
    # Ani 0
    # Budi 0
    # Citra 1
    # Dimas 2


# ---------------------------------------------------------------------------
# 6. Collisions and full tables
# EN: Two keys in the same bucket: a collision. That is normal, so every bucket is a small list of
#     [key, value] pairs. A search looks only into ONE bucket. If the buckets get long, the table is
#     too small: make a bigger one and put everything in again. A dict does that by itself.
# ID: Dua key di bucket yang sama: tabrakan (collision). Itu normal, jadi setiap bucket adalah list
#     kecil berisi pasangan [key, value]. Pencarian hanya melihat SATU bucket. Kalau bucket-nya
#     menjadi panjang, tabelnya terlalu kecil: buat yang lebih besar lalu masukkan semuanya lagi.
#     Dict melakukan itu sendiri.
# ---------------------------------------------------------------------------
def longest_bucket(names, size):
    table = [[] for _ in range(size)]   # not [[]] * size: that is the SAME list many times
    for name in names:
        table[bucket_number(name, size)].append([name, 0])
    return max(len(bucket) for bucket in table)


names = [f"student{number}" for number in range(1000)]
for size in (4, 100, 2000):
    print(size, longest_bucket(names, size))
    # 4 252
    # 100 15
    # 2000 3


# ---------------------------------------------------------------------------
# 7. Binary search tree
# EN: A tree node has two arrows. The rule: everything on the LEFT is smaller, everything on the
#     RIGHT is bigger. A search compares and then goes left or right, so every step skips a whole
#     branch. A tree is recursive: the left arrow points to a smaller tree with the same rule.
# ID: Node tree punya dua panah. Aturannya: semua di KIRI lebih kecil, semua di KANAN lebih besar.
#     Pencarian membandingkan lalu pergi ke kiri atau kanan, jadi setiap langkah melewati satu
#     cabang penuh. Tree itu rekursif: panah kiri menunjuk ke tree yang lebih kecil dengan aturan
#     yang sama.
# ---------------------------------------------------------------------------
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


#          50
#        /    \
#      30      70
#        \    /
#        40  60
tree = TreeNode(50, TreeNode(30, None, TreeNode(40)), TreeNode(70, TreeNode(60), None))


def contains(tree, value):
    if tree is None:                    # base case: nothing left to search
        return False
    if value == tree.value:
        return True
    if value < tree.value:
        return contains(tree.left, value)
    return contains(tree.right, value)


print(contains(tree, 40), contains(tree, 45))           # True False


# ---------------------------------------------------------------------------
# 8. Walking through a tree
# EN: The recursive pattern: handle None, then combine the answer of the left tree, the node itself,
#     and the answer of the right tree. Height: how many levels? 1000 values need only about 10
#     levels, IF they arrive mixed. If they arrive sorted, the tree becomes a chain.
# ID: Pola rekursifnya: tangani None, lalu gabungkan jawaban tree kiri, node itu sendiri, dan jawaban
#     tree kanan. Tinggi (height): ada berapa tingkat? 1000 nilai hanya butuh kira-kira 10 tingkat,
#     KALAU datang secara acak. Kalau datang terurut, tree-nya menjadi rantai.
# ---------------------------------------------------------------------------
def total(tree):
    if tree is None:
        return 0
    return total(tree.left) + tree.value + total(tree.right)


def height(tree):
    if tree is None:
        return 0
    return 1 + max(height(tree.left), height(tree.right))


print(total(tree), height(tree))                        # 250 3
chain = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
print(height(chain))                                    # 4


# ---------------------------------------------------------------------------
# 9. Heap: always the smallest
# EN: A heap answers one question fast: what is the smallest now? heappush and heappop cost only
#     O(log n), even while new values keep coming. Tuples are compared by their first part, so put
#     the priority first.
# ID: Heap menjawab satu pertanyaan dengan cepat: mana yang terkecil sekarang? heappush dan heappop
#     hanya butuh O(log n), bahkan saat nilai baru terus datang. Tuple dibandingkan dari bagian
#     pertamanya, jadi taruh prioritas di depan.
# ---------------------------------------------------------------------------
emergency = []
heapq.heappush(emergency, (3, "headache"))
heapq.heappush(emergency, (1, "heart attack"))
heapq.heappush(emergency, (2, "broken arm"))
while emergency:
    priority, patient = heapq.heappop(emergency)
    print(priority, patient)
    # 1 heart attack
    # 2 broken arm
    # 3 headache


# ---------------------------------------------------------------------------
# 10. Graph: who is connected to whom
# EN: Nodes with any number of arrows: friends, roads, web pages, imports. In Python a dict is enough:
#     name -> list of neighbours. A graph can have circles, so always remember whom you have visited.
#     Without that set the loop below never ends.
# ID: Node dengan panah berapa pun: pertemanan, jalan, halaman web, import. Di Python cukup dict:
#     nama -> list tetangga. Graph bisa punya lingkaran, jadi selalu ingat siapa yang sudah
#     dikunjungi. Tanpa set itu, loop di bawah tidak pernah selesai.
# ---------------------------------------------------------------------------
links = {"home": ["about", "blog"], "about": ["home"], "blog": ["home", "post"], "post": [], "old": ["home"]}
visited = {"home"}
waiting = ["home"]
while waiting:
    page = waiting.pop()
    for neighbour in links[page]:
        if neighbour not in visited:
            visited.add(neighbour)
            waiting.append(neighbour)
print(sorted(visited))                                  # ['about', 'blog', 'home', 'post']


# ---------------------------------------------------------------------------
# 11. Roads with costs: Dijkstra
# EN: BFS (Topic 24) counts roads. But two short roads can be faster than one long one. Dijkstra's idea:
#     always continue from the place with the smallest total so far. That is exactly what a heap
#     gives you. The first time a place comes OUT of the heap, its total is final.
#     By hand, from A:   A 0 | B 1 (over A) | C 3 (over B, not 5 directly)
# ID: BFS (Topik 24) menghitung jumlah jalan. Tapi dua jalan pendek bisa lebih cepat daripada satu
#     jalan panjang. Ide Dijkstra: selalu lanjutkan dari tempat dengan total terkecil sejauh ini.
#     Itulah yang diberikan heap. Saat sebuah tempat KELUAR dari heap untuk pertama kali, totalnya
#     sudah final.
# ---------------------------------------------------------------------------
roads = {"A": {"B": 1, "C": 5}, "B": {"C": 2}, "C": {}}
heap = [(0, "A")]
total_so_far, place = heapq.heappop(heap)
for neighbour, cost in roads[place].items():
    heapq.heappush(heap, (total_so_far + cost, neighbour))
print(heap)                                             # [(1, 'B'), (5, 'C')]
total_so_far, place = heapq.heappop(heap)
print(place, total_so_far, "-> next / berikutnya:", roads[place])  # B 1 -> next / berikutnya: {'C': 2}


# ---------------------------------------------------------------------------
# 12. Which one do I take?
# EN:  position 0, 1, 2 ...            list
#      find by name                     dict / set       (hash table)
#      first in, first out              deque            (a linked list inside)
#      always the smallest              heapq
#      sorted AND often changing        binary search tree
#      connections                      dict of lists    (graph)
#      In real programs you take the ready-made ones. Building them once shows you what they cost.
#
#      Common mistakes:
#      - Losing the rest: `head.next = new` before you saved the old head.next.
#      - Forgetting the empty case: head or tree is None.
#      - Forgetting to return the head: the caller keeps the old one.
# ID:  Lihat tabel di atas: posisi, cari berdasarkan nama, masuk pertama keluar pertama, selalu yang
#      terkecil, terurut DAN sering berubah, hubungan. Di program sungguhan pakai yang sudah jadi.
#      Membuatnya sekali menunjukkan berapa biayanya.
#
#      Kesalahan umum:
#      - Kehilangan sisanya: `head.next = new` sebelum head.next yang lama disimpan.
#      - Lupa kasus kosong: head atau tree adalah None.
#      - Lupa mengembalikan head: pemanggil tetap memegang yang lama.
# ---------------------------------------------------------------------------
