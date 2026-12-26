"""
Topic 44 - Autograd from Scratch
Topik 44 - Autograd dari Nol
================================
EN: Topics covered in this lesson file. Read it before autograd_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum autograd_exercises_unsolved.py.

    1. The problem                         | Masalahnya
    2. Measuring a slope                   | Mengukur slope
    3. Small steps with easy slopes        | Langkah kecil dengan slope yang mudah
    4. Numbers with a memory               | Angka yang punya ingatan
    5. From back to front                  | Dari belakang ke depan
    6. Two roads: add them                 | Dua jalan: jumlahkan
    7. The right order                     | Urutan yang benar
    8. Learning                            | Belajar
    9. The same in PyTorch                 | Hal yang sama di PyTorch
   10. Common mistakes                     | Kesalahan umum

Run this file:  python autograd_basics.py
EN: Only plain Python. You need Topic 27 (neural network), Topic 31 (chain rule) and Topic 43 (special methods).
ID: Hanya Python biasa. Kamu butuh Topik 27 (neural network), Topik 31 (chain rule), dan Topik 43 (special method).
"""


# ---------------------------------------------------------------------------
# 1. The problem
# EN: To learn, a network needs one slope per parameter: does the loss go up or down if I change this number?
#     In Topic 27 you worked out the formulas by hand, for one fixed network. A new layer meant new formulas.
#     A library can't know your network beforehand, so it does something smarter: it watches the calculation,
#     and finds all slopes by itself. That is autograd.
# ID: Untuk belajar, network butuh satu slope per parameter: apakah loss naik atau turun kalau angka ini
#     kuubah? Di Topik 27 kamu menurunkan rumusnya dengan tangan, untuk satu network tertentu. Layer baru
#     berarti rumus baru. Sebuah library tidak bisa tahu network-mu sebelumnya, jadi ia melakukan hal yang
#     lebih cerdas: ia mengamati perhitungannya, lalu menemukan semua slope sendiri. Itulah autograd.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 2. Measuring a slope
# EN: Always possible: go a tiny step to the right and to the left, and look at how much the result changed.
#     Good for checking, but too slow for learning: a network with a million parameters would need two million
#     calculations for ONE step.
# ID: Selalu bisa: melangkah sedikit ke kanan dan ke kiri, lalu lihat seberapa besar hasilnya berubah. Bagus
#     untuk memeriksa, tapi terlalu lambat untuk belajar: network dengan sejuta parameter butuh dua juta
#     perhitungan untuk SATU langkah.
# ---------------------------------------------------------------------------
def price(kilos):
    return 12 * kilos + 5


tiny = 0.001
print(round((price(2 + tiny) - price(2 - tiny)) / (2 * tiny), 3))  # 12.0


# ---------------------------------------------------------------------------
# 3. Small steps with easy slopes
# EN: Every calculation, however long, is a chain of small ones. And the small ones have easy slopes:
#         c = a - b     a grows by 1: c grows by 1.       b grows by 1: c FALLS by 1.     slopes 1 and -1
#         c = 3 * a     a grows by 1: c grows by 3.                                       slope 3
#         c = a ** 2    the power rule from Topic 31                                      slope 2 * a
#     The slope of a small step can depend on the numbers of this moment, as in the last line.
# ID: Setiap perhitungan, sepanjang apa pun, adalah rangkaian perhitungan kecil. Dan yang kecil punya slope
#     yang mudah (lihat di atas): pada a - b, kalau b naik 1, c TURUN 1. Slope sebuah langkah kecil bisa
#     bergantung pada angka saat itu, seperti di baris terakhir.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 4. Numbers with a memory
# EN: So we don't use plain numbers, but objects that also remember their parents: which numbers they were
#     made from, and the slope for each one. Nothing is calculated backwards yet. We only take notes on the
#     way.
# ID: Jadi kita tidak memakai angka biasa, tapi objek yang juga mengingat parent-nya: dibuat dari angka mana,
#     dan slope untuk masing-masing. Belum ada yang dihitung mundur. Kita hanya mencatat di sepanjang jalan.
# ---------------------------------------------------------------------------
class Num:
    def __init__(self, name, data, parents=()):
        self.name, self.data, self.parents, self.grad = name, data, parents, 0.0


def subtract(name, a, b):
    return Num(name, a.data - b.data, ((a, 1.0), (b, -1.0)))


def triple(name, a):
    return Num(name, a.data * 3, ((a, 3.0),))


def square(name, a):
    return Num(name, a.data ** 2, ((a, 2.0 * a.data),))


x, target = Num("x", 2.0), Num("target", 10.0)
guess = triple("guess", x)
error = subtract("error", guess, target)
loss = square("loss", error)
print(guess.data, error.data, loss.data)                # 6.0 -4.0 16.0
print([(parent.name, slope) for parent, slope in loss.parents])  # [('error', -8.0)]
print([(parent.name, slope) for parent, slope in error.parents])  # [('guess', 1.0), ('target', -1.0)]


# ---------------------------------------------------------------------------
# 5. From back to front
# EN: The chain rule says: multiply the slopes along the road. Start at the end with 1 (the loss changes
#     exactly as much as itself). Then every number passes on to its parents: its own grad * the slope.
#         loss 1.0  ->  error 1.0 * -8 = -8  ->  guess -8 * 1 = -8  ->  x -8 * 3 = -24
#     One walk from back to front, and ALL slopes are there. That is why this is so much faster than measuring.
# ID: Chain rule berkata: kalikan slope di sepanjang jalan. Mulai dari akhir dengan 1 (loss berubah persis
#     sebesar dirinya sendiri). Lalu setiap angka meneruskan ke parent-nya: grad miliknya * slope, seperti
#     hitungan di atas. Satu kali jalan dari belakang ke depan, dan SEMUA slope sudah ada. Karena itu cara ini
#     jauh lebih cepat daripada mengukur.
# ---------------------------------------------------------------------------
loss.grad = 1.0
for number in [loss, error, guess]:
    for parent, slope in number.parents:
        parent.grad += number.grad * slope
print({number.name: number.grad for number in [error, guess, target, x]})  # {'error': -8.0, 'guess': -8.0, 'target': 8.0, 'x': -24.0}
print(round((((2 + tiny) * 3 - 10) ** 2 - ((2 - tiny) * 3 - 10) ** 2) / (2 * tiny), 3), "measured / diukur")  # -24.0 measured / diukur


# ---------------------------------------------------------------------------
# 6. Two roads: add them
# EN: If a number is used twice, it influences the result in two ways, and both count. That is why the loop
#     above says += and not =. Below, x goes into both parts: 3 * x and x ** 2. With x = 2 the slopes are 3
#     and 4, and one of them has a minus.
# ID: Kalau sebuah angka dipakai dua kali, ia memengaruhi hasilnya lewat dua jalan, dan keduanya dihitung.
#     Karena itu loop di atas memakai += dan bukan =. Di bawah ini, x masuk ke kedua bagian: 3 * x dan x ** 2.
#     Dengan x = 2 slope-nya 3 dan 4, dan salah satunya mendapat tanda minus.
# ---------------------------------------------------------------------------
x = Num("x", 2.0)
left, right = triple("left", x), square("right", x)
both = subtract("both", left, right)
both.grad = 1.0
for number in [both, right, left]:
    for parent, slope in number.parents:
        parent.grad += number.grad * slope
print(both.data, x.grad)                                # 2.0 -1.0


# ---------------------------------------------------------------------------
# 7. The right order
# EN: A number may only pass on its grad when it is complete, so after everything that was made from it. In
#     our two examples we wrote the order by hand. The computer finds it with recursion: first visit all
#     parents, and only then write down yourself. A set remembers who was already visited. Read the list
#     backwards, and you have the order for section 5. It works for every kind of "first this, then that", for
#     example courses:
# ID: Sebuah angka baru boleh meneruskan grad-nya kalau sudah lengkap, jadi setelah semua yang dibuat darinya.
#     Di dua contoh tadi kita menulis urutannya dengan tangan. Komputer menemukannya dengan rekursi: kunjungi
#     dulu semua parent, baru tulis dirimu sendiri. Sebuah set mengingat siapa yang sudah dikunjungi. Baca
#     list-nya dari belakang, dan kamu punya urutan untuk bagian 5. Cara ini berlaku untuk semua jenis "ini
#     dulu, baru itu", misalnya mata kuliah:
# ---------------------------------------------------------------------------
needs = {"AI": ["statistics", "programming 2"], "statistics": ["calculus"], "programming 2": ["programming 1"], "calculus": [], "programming 1": []}
plan, visited = [], set()


def visit(course):
    if course not in visited:
        visited.add(course)
        for earlier in needs[course]:
            visit(earlier)
        plan.append(course)


visit("AI")
print(plan)                                             # ['calculus', 'statistics', 'programming 1', 'programming 2', 'AI']


# ---------------------------------------------------------------------------
# 8. Learning
# EN: Now gradient descent is easy, and always the same three steps: calculate the loss, walk backwards,
#     change every parameter a little against its slope. The loop doesn't know what is inside the network, and
#     it doesn't need to.
# ID: Sekarang gradient descent menjadi mudah, dan selalu tiga langkah yang sama: hitung loss, jalan mundur,
#     ubah setiap parameter sedikit melawan slope-nya. Loop ini tidak tahu apa isi network-nya, dan memang
#     tidak perlu tahu.
# ---------------------------------------------------------------------------
x = Num("x", 2.0)
for step in range(4):
    guess = triple("guess", x)
    error = subtract("error", guess, target)
    loss = square("loss", error)
    for number in [x, guess, error]:
        number.grad = 0.0
    loss.grad = 1.0
    for number in [loss, error, guess]:
        for parent, slope in number.parents:
            parent.grad += number.grad * slope
    print(f"x = {x.data:.3f}   loss = {loss.data:.3f}   slope = {x.grad:.2f}")
    # x = 2.000   loss = 16.000   slope = -24.00
    # x = 2.960   loss = 1.254   slope = -6.72
    # x = 3.229   loss = 0.098   slope = -1.88
    # x = 3.304   loss = 0.008   slope = -0.53
    x.data -= 0.04 * x.grad


# ---------------------------------------------------------------------------
# 9. The same in PyTorch
# EN: PyTorch is this idea with whole tables (tensors) instead of single numbers, and on a graphics card if
#     you have one. You will recognise every line. (Only for reading: you don't need to install it for this
#     topic.)
#         x = torch.tensor(2.0, requires_grad=True)     a Value that remembers
#         loss = (3 * x - 10) ** 2                      the operators take notes
#         loss.backward()                               your Exercise 7
#         x.grad                                        tensor(-24.)
#     One difference: PyTorch does NOT set the old grads to zero. It adds to them. So every training loop there calls
#     optimizer.zero_grad() before loss.backward(), and then optimizer.step() changes the parameters.
# ID: PyTorch adalah ide ini dengan tabel utuh (tensor) sebagai ganti angka tunggal, dan di kartu grafis kalau
#     kamu punya. Kamu akan mengenali setiap barisnya (lihat di atas; hanya untuk dibaca, tidak perlu diinstal
#     untuk topik ini). Satu perbedaan: PyTorch TIDAK mengembalikan grad lama ke nol. Ia menambahkannya.
#     Karena itu setiap training loop di sana memanggil optimizer.zero_grad() sebelum loss.backward(), lalu
#     optimizer.step() mengubah parameternya.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 10. Common mistakes
# EN: - = instead of += when passing on: a number that is used twice loses one of its roads.
#     - Old grads that still count in the next step. The learning then goes wild, without any error message.
#     - Passing on too early, before all roads have arrived. That is what the order is for.
#     - Working with .data in the middle of a calculation: the result has forgotten its parents.
#     - Expecting speed. One object per number is slow. It is for understanding, and for small networks.
#     - Very long chains: our recursion goes one level deeper per link, and Python stops at about 1000 levels.
# ID: - = sebagai ganti += saat meneruskan: angka yang dipakai dua kali kehilangan salah satu jalannya.
#     - Grad lama yang masih ikut dihitung di langkah berikutnya. Belajarnya jadi kacau, tanpa pesan error apa pun.
#     - Meneruskan terlalu cepat, sebelum semua jalan tiba. Untuk itulah urutannya.
#     - Memakai .data di tengah perhitungan: hasilnya lupa pada parent-nya.
#     - Mengharapkan kecepatan. Satu objek per angka itu lambat. Ini untuk memahami, dan untuk network kecil.
#     - Rantai yang sangat panjang: rekursi kita turun satu tingkat per mata rantai, dan Python berhenti di
#       sekitar 1000 tingkat.
# ---------------------------------------------------------------------------
