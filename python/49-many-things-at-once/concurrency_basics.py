"""
Topic 49 - Many Things at Once
Topik 49 - Banyak Hal Sekaligus
===============================
EN: Topics covered in this lesson file. Read it before concurrency_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum concurrency_exercises_unsolved.py.

    1. Waiting or working?                 | Menunggu atau bekerja?
    2. Who may run next?                   | Siapa yang berikutnya?
    3. Threads                             | Thread
    4. The lost change                     | Perubahan yang hilang
    5. Locks                               | Lock
    6. Deadlock                            | Deadlock
    7. A line for the workers              | Antrean untuk para pekerja
    8. asyncio: one waiter, many tables    | asyncio: satu pelayan, banyak meja
    9. Which one do I need?                | Mana yang kubutuhkan?
   10. What is inside asyncio              | Apa isi asyncio
   11. Common mistakes                     | Kesalahan umum

Run this file:  python concurrency_basics.py
EN: Only plain Python (3.11 or newer). You need Topic 24 (deque), Topic 38 (heap) and Topic 43 (yield).
ID: Hanya Python biasa (3.11 atau lebih baru). Kamu butuh Topik 24 (deque), Topik 38 (heap), dan Topik 43 (yield).
"""

import asyncio
import heapq
import queue
import threading
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor


# ---------------------------------------------------------------------------
# 1. Waiting or working?
# EN: A program that downloads a page does nothing for most of the time: it waits. In this time, it could ask
#     for ten other pages. A program that calculates never waits: the processor is busy. This difference
#     decides everything in this topic.
# ID: Program yang mengunduh sebuah halaman hampir selalu tidak melakukan apa-apa: ia menunggu. Selama itu, ia
#     bisa meminta sepuluh halaman lain. Program yang menghitung tidak pernah menunggu: prosesornya sibuk.
#     Perbedaan ini menentukan segalanya di topik ini.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. Who may run next?
# EN: More programs than processors: the operating system decides who runs. Two simple rules:
#         first come, first served   simple, but one long job blocks everybody behind it
#         round robin                everybody runs for a short time, then goes to the back of the line.
#                                    Nobody waits forever.
#     The line is a deque. Follow one round by hand:
# ID: Programnya lebih banyak dari prosesornya: sistem operasi menentukan siapa yang berjalan. Dua aturan sederhana:
#         first come, first served   sederhana, tapi satu pekerjaan panjang menghalangi semua di belakangnya
#         round robin                semua berjalan sebentar, lalu kembali ke belakang antrean. Tidak ada yang
#                                    menunggu selamanya.
#     Antreannya berupa deque. Ikuti satu putaran dengan tangan:
# ---------------------------------------------------------------------------
line = deque([("browser", 3), ("music", 1)])
name, needs = line.popleft()
line.append((name, needs - 2))
print(line)                                             # deque([('music', 1), ('browser', 1)])


# ---------------------------------------------------------------------------
# 3. Threads
# EN: A thread is a second hand of your program: it runs a function while the rest goes on. start() begins,
#     join() waits until it is finished. A thread can't return anything, so it writes its result somewhere.
#     Start ALL of them first, and only then join them. Otherwise they run one after the other. args=(name,)
#     is a tuple, so the comma is needed.
# ID: Thread adalah tangan kedua programmu: ia menjalankan sebuah fungsi sementara sisanya terus berjalan.
#     start() memulai, join() menunggu sampai selesai. Thread tidak bisa mengembalikan apa pun, jadi ia
#     menulis hasilnya di suatu tempat. Start SEMUANYA dulu, baru join. Kalau tidak, mereka berjalan satu per
#     satu.
#     args=(name,) adalah tuple, jadi komanya wajib.
# ---------------------------------------------------------------------------
ready = {}


def cook(dish, seconds):
    time.sleep(seconds)                        # EN: a slow answer from somewhere / ID: jawaban lambat dari suatu tempat
    ready[dish] = f"hot {dish}"


begin = time.perf_counter()
threads = [threading.Thread(target=cook, args=(dish, 0.1)) for dish in ("rice", "egg", "tea")]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print(len(ready), ready["egg"], time.perf_counter() - begin < 0.25)  # 3 hot egg True


# ---------------------------------------------------------------------------
# 4. The lost change
# EN: tickets += 1 looks like one step, but it is three: read, add, write. If another thread comes in between,
#     both read the same old number, and one change is lost. This is a race condition. The nasty part: it
#     usually works on your PC, and fails once a week on the server. Here sleep makes it happen every time.
# ID: tickets += 1 terlihat seperti satu langkah, padahal tiga: baca, tambah, tulis. Kalau thread lain masuk
#     di antaranya, keduanya membaca angka lama yang sama, dan satu perubahan hilang. Inilah race condition.
#     Bagian yang menyebalkan: di PC-mu biasanya berhasil, lalu gagal seminggu sekali di server. Di sini sleep
#     membuatnya selalu terjadi.
# ---------------------------------------------------------------------------
sold = {"tickets": 0}


def sell():
    old = sold["tickets"]
    time.sleep(0.02)
    sold["tickets"] = old + 1


def at_once(function, count):
    threads = [threading.Thread(target=function) for _ in range(count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


at_once(sell, 5)
print("5 sold / 5 terjual:", sold)                      # 5 sold / 5 terjual: {'tickets': 1}


# ---------------------------------------------------------------------------
# 5. Locks
# EN: A lock is the key to a room with only one key. Whoever comes to `with lock:` waits until the key is
#     free. Everything that belongs together must be inside: the check AND the change. If you check before the
#     lock, the answer can be wrong already when you use it. `with` gives the key back even after a return or
#     an error. Keep the room small: what is inside runs one after the other.
# ID: Lock adalah kunci sebuah ruangan yang kuncinya hanya satu. Siapa pun yang tiba di `with lock:` menunggu
#     sampai kuncinya bebas. Semua yang saling terkait harus ada di dalam: pemeriksaan DAN perubahannya. Kalau
#     kamu memeriksa sebelum lock, jawabannya bisa sudah salah saat kamu memakainya. `with` mengembalikan
#     kuncinya juga setelah return atau error. Buat ruangannya kecil: isinya berjalan satu per satu.
# ---------------------------------------------------------------------------
lock = threading.Lock()
sold["tickets"] = 0


def sell_safely():
    with lock:
        sell()


at_once(sell_safely, 5)
print("5 sold / 5 terjual:", sold)                      # 5 sold / 5 terjual: {'tickets': 5}


# ---------------------------------------------------------------------------
# 6. Deadlock
# EN: Ani holds the pan and waits for the spoon. Budi holds the spoon and waits for the pan. Nobody ever moves
#     again. It needs a circle of waiting, so there is a simple protection: everybody takes the locks in the
#     same order (always the pan first). A lock that is taken twice by the same thread also waits for itself.
#     Databases search for such circles and cancel one of the transactions.
# ID: Ani memegang wajan dan menunggu sendok. Budi memegang sendok dan menunggu wajan. Tidak ada yang bergerak
#     lagi. Ini butuh lingkaran saling menunggu, jadi perlindungannya sederhana: semua mengambil lock dengan
#     urutan yang sama (selalu wajan dulu). Lock yang diambil dua kali oleh thread yang sama juga menunggu
#     dirinya sendiri.
#     Database mencari lingkaran seperti ini dan membatalkan salah satu transaksinya.
# ---------------------------------------------------------------------------
waits = {"ani": "budi", "budi": "ani"}
print(waits[waits["ani"]])                              # ani
with lock:
    print("a second time?", lock.acquire(timeout=0.05))  # a second time? False


# ---------------------------------------------------------------------------
# 7. A line for the workers
# EN: queue.Queue is a line that is safe for many threads. put() adds, get() takes the next one and WAITS if
#     there is nothing. get_nowait() doesn't wait: it raises queue.Empty. If all work is in the line before
#     the start, an empty line means: go home.
#     In real programs, ThreadPoolExecutor does all of this. In the exercise you build it once yourself.
# ID: queue.Queue adalah antrean yang aman untuk banyak thread. put() menambah, get() mengambil yang
#     berikutnya dan MENUNGGU kalau kosong. get_nowait() tidak menunggu: ia menghasilkan queue.Empty. Kalau
#     semua pekerjaan sudah masuk antrean sebelum mulai, antrean kosong berarti: boleh pulang. Di program
#     sungguhan, ThreadPoolExecutor mengerjakan semua ini. Di soal, kamu membuatnya sekali sendiri.
# ---------------------------------------------------------------------------
orders = queue.Queue()
orders.put((0, "rice"))
print(orders.get_nowait())                              # (0, 'rice')
try:
    orders.get_nowait()
except queue.Empty:
    print("nothing left / habis")                       # nothing left / habis
with ThreadPoolExecutor(max_workers=2) as pool:
    print(list(pool.map(len, ["rice", "egg", "noodles"])))  # [4, 3, 7]


# ---------------------------------------------------------------------------
# 8. asyncio: one waiter, many tables
# EN: One waiter doesn't stand at a table until the food is ready. They take the next order meanwhile. asyncio
#     works like this, in ONE thread:
#         async def       a function that can pause. Calling it does nothing yet, it only gives a coroutine
#         await           "I have to wait here, somebody else may go on"
#         asyncio.run     starts everything, once, at the outermost place
#         gather          runs several at the same time and gives the results in the same order. The * unpacks a list
#         create_task     starts one in the background; task.cancel() stops it
#         Semaphore(2)    a door that lets only 2 in at the same time: async with door:
#         timeout         async with asyncio.timeout(seconds): raises TimeoutError when it takes too long
#         as_completed    a loop over the answers, the fastest first
#     Because the others only go on at an `await`, there are far fewer surprises than with threads.
# ID: Seorang pelayan tidak berdiri di satu meja sampai makanannya siap. Sementara itu ia mengambil pesanan
#     berikutnya. asyncio bekerja seperti itu, dalam SATU thread:
#         async def       fungsi yang bisa berhenti sejenak. Memanggilnya belum melakukan apa-apa, hanya
#                         memberi sebuah coroutine
#         await           "aku harus menunggu di sini, yang lain silakan lanjut"
#         asyncio.run     memulai semuanya, sekali, di tempat paling luar
#         gather          menjalankan beberapa sekaligus dan memberi hasilnya dengan urutan yang sama. Tanda *
#                         membongkar list
#         create_task     memulai satu di latar belakang; task.cancel() menghentikannya
#         Semaphore(2)    pintu yang hanya mengizinkan 2 masuk bersamaan: async with door:
#         timeout         async with asyncio.timeout(detik): menghasilkan TimeoutError kalau terlalu lama
#         as_completed    loop atas jawaban, yang tercepat lebih dulu
#     Karena yang lain hanya lanjut saat ada `await`, kejutannya jauh lebih sedikit daripada thread.
# ---------------------------------------------------------------------------
async def order(dish, seconds):
    await asyncio.sleep(seconds)
    return f"hot {dish}"


async def lunch():
    print(await asyncio.gather(*[order(dish, 0.05) for dish in ("rice", "egg")]))  # ['hot rice', 'hot egg']

    door = asyncio.Semaphore(1)

    async def one_by_one(dish):
        async with door:
            return await order(dish, 0.02)

    print(await asyncio.gather(one_by_one("tea"), one_by_one("soup")))  # ['hot tea', 'hot soup']

    tasks = [asyncio.create_task(order("slow satay", 0.2)), asyncio.create_task(order("fast tea", 0.02))]
    for answer in asyncio.as_completed(tasks):
        print("first:", await answer)                   # first: hot fast tea
        break
    for task in tasks:
        task.cancel()

    try:
        async with asyncio.timeout(0.03):
            await order("very slow soup", 5)
    except TimeoutError:
        print("too slow, I'm leaving")                  # too slow, I'm leaving


asyncio.run(lunch())


# ---------------------------------------------------------------------------
# 9. Which one do I need?
# EN: Normal Python lets only ONE thread at a time run Python code (the GIL). While a thread waits, others may
#     go on, so threads help with waiting. But ten threads that calculate share one processor, and nothing
#     gets faster. (There is a special "free-threaded" version of Python without this limit.)
#         waiting, up to some dozens at once         threads (ThreadPoolExecutor)
#         waiting, hundreds or thousands at once     asyncio, if the library supports it
#         calculating                                several processes (ProcessPoolExecutor), or NumPy, which
#                                                    calculates outside of Python
#         neither slow nor many                      none of them. The simple loop has the fewest bugs
# ID: Python biasa hanya mengizinkan SATU thread menjalankan kode Python pada satu waktu (GIL). Selama sebuah
#     thread menunggu, yang lain boleh lanjut, jadi thread membantu saat menunggu. Tapi sepuluh thread yang
#     menghitung berbagi satu prosesor, dan tidak ada yang jadi lebih cepat. (Ada versi khusus Python yang
#     "free-threaded" tanpa batasan ini.)
#         menunggu, sampai puluhan sekaligus         thread (ThreadPoolExecutor)
#         menunggu, ratusan atau ribuan sekaligus    asyncio, kalau library-nya mendukung
#         menghitung                                 beberapa proses (ProcessPoolExecutor), atau NumPy, yang
#                                                    menghitung di luar Python
#         tidak lambat dan tidak banyak              tidak satu pun. Loop sederhana paling sedikit bug-nya
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 10. What is inside asyncio
# EN: No magic: a loop and a heap. A generator (Topic 43) can pause at every yield. next(generator) lets it go
#     on until the next yield, and StopIteration says that it is finished. The loop always continues the one
#     that wakes up first. The number in the middle decides when two have the same time: the smaller number
#     first.
# ID: Bukan sihir: sebuah loop dan sebuah heap. Generator (Topik 43) bisa berhenti di setiap yield.
#     next(generator) melanjutkannya sampai yield berikutnya, dan StopIteration berarti sudah selesai.
#     Loop-nya selalu melanjutkan yang bangun paling dulu. Angka di tengah menentukan kalau waktunya sama:
#     yang lebih kecil lebih dulu.
# ---------------------------------------------------------------------------
def make_tea():
    yield 3
    print("tea is ready")                               # tea is ready


tea = make_tea()
print("wake me up in", next(tea))                       # wake me up in 3
try:
    next(tea)
except StopIteration:
    print("finished")                                   # finished
wakes = [(5, 0, "egg"), (3, 1, "tea"), (3, 2, "rice")]
heapq.heapify(wakes)
print([heapq.heappop(wakes)[2] for _ in range(3)])      # ['tea', 'rice', 'egg']


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - start() and join() in the same loop: that is one after the other, with extra work.
#     - target=work() instead of target=work: this calls the function at once, in the main thread.
#     - Checking outside the lock, changing inside.
#     - Forgetting await: you get "<coroutine object ...>" and a warning "was never awaited".
#     - time.sleep in an async function: it blocks everybody. Use await asyncio.sleep.
#     - Using threads because it sounds fast. Measure first (Topic 24).
# ID: - start() dan join() di loop yang sama: itu berarti satu per satu, dengan kerja tambahan.
#     - target=work() alih-alih target=work: ini langsung memanggil fungsinya, di thread utama.
#     - Memeriksa di luar lock, mengubah di dalam.
#     - Lupa await: kamu mendapat "<coroutine object ...>" dan peringatan "was never awaited".
#     - time.sleep di fungsi async: ia menghentikan semuanya. Pakai await asyncio.sleep.
#     - Memakai thread karena terdengar cepat. Ukur dulu (Topik 24).
# ---------------------------------------------------------------------------
