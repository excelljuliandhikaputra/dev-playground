"""
Topic 71 - Many Computers, One Answer
Topik 71 - Banyak Komputer, Satu Jawaban
========================================
EN: Topics covered in this lesson file. Read it before cluster_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum cluster_exercises_unsolved.py.

    1. Why more than one computer?        | Kenapa lebih dari satu komputer?
    2. Count, don't look at the clock     | Hitung, jangan lihat jam
    3. Before, after, or conflict         | Sebelum, sesudah, atau konflik
    4. Bring the work to the data         | Bawa pekerjaannya ke datanya
    5. A ring of servers                  | Lingkaran server
    6. Both were offline                  | Keduanya offline
    7. More than half                     | Lebih dari setengah
    8. Ask again without paying twice     | Bertanya lagi tanpa membayar dua kali
    9. Choosing a leader                  | Memilih pemimpin
   10. The same list everywhere           | List yang sama di mana-mana
   11. Finding a difference quickly       | Menemukan perbedaan dengan cepat
   12. Common mistakes                    | Kesalahan umum

Run this file:  python cluster_basics.py
EN: You need Topic 38 (data structures) and Topic 48 (networks). It goes well with courses about distributed
    systems, cloud computing, or big data. Everything here happens in one program, so you need only one
    computer.
ID: Kamu butuh Topik 38 (struktur data) dan Topik 48 (jaringan). Cocok sebagai teman kuliah sistem
    terdistribusi, komputasi awan, atau big data. Semuanya terjadi di satu program, jadi kamu hanya butuh satu
    komputer.
"""

import hashlib


# ---------------------------------------------------------------------------
# 1. Why more than one computer?
# EN: One computer can be too slow, too small, or broken. Many computers together can do more and go on when
#     one of them dies. But now new things can go wrong: a message gets lost, comes late, or comes twice, and
#     you never know if the other side is dead or only slow. If one server works 99.9% of the time, how often
#     do all of 1000 servers work at the same time?
# ID: Satu komputer bisa terlalu lambat, terlalu kecil, atau rusak. Banyak komputer bersama bisa mengerjakan
#     lebih banyak dan tetap jalan kalau salah satunya mati. Tapi sekarang hal baru bisa salah: sebuah pesan
#     hilang, terlambat, atau datang dua kali, dan kamu tidak pernah tahu apakah sisi lain mati atau hanya
#     lambat. Kalau satu server bekerja 99,9% dari waktu, seberapa sering 1000 server bekerja semuanya
#     bersamaan?
# ---------------------------------------------------------------------------
print(f"{0.999 ** 1000:.0%} of the time / dari waktu")  # 37% of the time / dari waktu


# ---------------------------------------------------------------------------
# 2. Count, don't look at the clock (Lamport clock)
# EN: The clock of the laptop is 3 seconds ahead. So a change at 10:00:02 can really be older than one at
#     10:00:01. Lamport's idea: every computer counts its events, and every message carries the number of its
#     sender. The receiver jumps ahead if the number in the message is larger. So a message is always received
#     with a larger number than it was sent.
# ID: Jam laptopnya 3 detik lebih cepat. Jadi perubahan pada 10:00:02 bisa jadi sebenarnya lebih lama dari
#     yang pada 10:00:01. Ide Lamport: setiap komputer menghitung kejadiannya, dan setiap pesan membawa angka
#     pengirimnya. Penerimanya melompat maju kalau angka di pesannya lebih besar. Jadi sebuah pesan selalu
#     diterima dengan angka yang lebih besar dari saat dikirim.
# ---------------------------------------------------------------------------
mine, in_message = 2, 7
print(max(mine, in_message) + 1)                        # 8


# ---------------------------------------------------------------------------
# 3. Before, after, or conflict (vector clock)
# EN: One number can't tell you if two changes knew about each other. So keep one number for every computer.
#     If one side has everything of the other side, it is newer. If both have something new, it is a conflict,
#     and somebody has to merge. Git shows you exactly this as CONFLICT.
# ID: Satu angka tidak bisa memberi tahu apakah dua perubahan saling mengetahui. Jadi simpan satu angka untuk
#     setiap komputer. Kalau satu sisi punya semua yang dimiliki sisi lain, ia lebih baru. Kalau keduanya
#     punya sesuatu yang baru, itu konflik, dan seseorang harus menggabungkannya. Git menunjukkan hal yang
#     sama ini sebagai CONFLICT.
# ---------------------------------------------------------------------------
pc, laptop = {"pc": 3, "laptop": 1}, {"pc": 2, "laptop": 2}
print([name for name in pc if pc[name] > laptop.get(name, 0)], [name for name in laptop if laptop[name] > pc.get(name, 0)])  # ['pc'] ['laptop']


# ---------------------------------------------------------------------------
# 4. Bring the work to the data (MapReduce)
# EN: 100 TB don't move quickly, but a small function does. So send the function to the computers that already
#     have the data. Map: each one makes pairs (key, value) from its part. Shuffle: all pairs with the same
#     key go to the same computer. Reduce: it makes one result out of them. Hadoop and Spark work like this,
#     and groupby in pandas, too.
# ID: 100 TB tidak bisa dipindah dengan cepat, tapi sebuah fungsi kecil bisa. Jadi kirim fungsinya ke komputer
#     yang sudah punya datanya. Map: masing-masing membuat pasangan (key, value) dari bagiannya. Shuffle:
#     semua pasangan dengan key yang sama pergi ke komputer yang sama. Reduce: ia membuat satu hasil darinya.
#     Hadoop dan Spark bekerja seperti ini, begitu juga groupby di pandas.
# ---------------------------------------------------------------------------
pairs = [("hot", 31), ("cold", 12), ("hot", 35)]
groups = {}
for key, value in pairs:
    groups.setdefault(key, []).append(value)
print(groups, {key: max(values) for key, values in groups.items()})  # {'hot': [31, 35], 'cold': [12]} {'hot': 35, 'cold': 12}


# ---------------------------------------------------------------------------
# 5. A ring of servers (consistent hashing)
# EN: "Server number = hash % 5" is simple, but with a sixth server almost every key gets a new home, and
#     terabytes have to move. On a ring, a new server only takes a piece from its neighbor. Don't use hash()
#     for this: for texts, it gives other numbers every time you start Python.
# ID: "Nomor server = hash % 5" itu sederhana, tapi dengan server keenam hampir setiap key mendapat rumah
#     baru, dan data berukuran terabyte harus pindah. Di sebuah lingkaran, server baru hanya mengambil
#     sepotong dari tetangganya. Jangan memakai hash() untuk ini: untuk teks, angkanya berbeda setiap kali
#     kamu menjalankan Python.
# ---------------------------------------------------------------------------
print(int.from_bytes(hashlib.sha256(b"photo-1").digest()[:4], "big"))  # 2657991430
print((10 - 90) % 100, (95 - 90) % 100)  # steps clockwise from 90 on a ring of 100 / langkah searah jarum jam dari 90


# ---------------------------------------------------------------------------
# 6. Both were offline (merging without asking)
# EN: If two devices change the same thing, a rule has to decide, and it has to give the same result in every
#     order: merge(a, b) == merge(b, a). "The newest one wins" is the simplest rule. It needs a tie-break, and
#     it needs a note for deleted things, because "not there" could also mean "never heard of it".
# ID: Kalau dua perangkat mengubah hal yang sama, sebuah aturan harus memutuskan, dan hasilnya harus sama
#     dalam urutan apa pun: merge(a, b) == merge(b, a). "Yang terbaru menang" adalah aturan paling sederhana.
#     Ia butuh penentu saat seri, dan butuh catatan untuk hal yang dihapus, karena "tidak ada" juga bisa
#     berarti "belum pernah mendengarnya".
# ---------------------------------------------------------------------------
print(max((5, "hp"), (5, "pc")), max((7, "hp"), (5, "pc")))  # tuples are compared from left to right / tuple dibandingkan dari kiri
print(dict(sorted(({"b": 1} | {"a": 2, "b": 3}).items())))  # | joins two dicts, the right one wins / | menggabungkan dua dict, yang kanan menang


# ---------------------------------------------------------------------------
# 7. More than half (quorum)
# EN: Write to 2 of 3 servers, read from 2 of 3: at least one server was there both times, so you always see
#     the newest value. The rule: write + read > number of servers. And two groups can never both have more
#     than half, so there are never two leaders at the same time.
# ID: Tulis ke 2 dari 3 server, baca dari 2 dari 3: minimal satu server ada di kedua kesempatan, jadi kamu
#     selalu melihat nilai terbaru. Aturannya: tulis + baca > jumlah server. Dan dua kelompok tidak pernah
#     bisa sama-sama punya lebih dari setengah, jadi tidak pernah ada dua pemimpin bersamaan.
# ---------------------------------------------------------------------------
for write, read in ((2, 2), (1, 2), (3, 1)):
    print(f"write {write}, read {read} of 3 -> always the newest / selalu yang terbaru: {write + read > 3}")


# ---------------------------------------------------------------------------
# 8. Ask again without paying twice (idempotency)
# EN: No answer came back. If you don't ask again, maybe nothing happened. If you ask again, maybe it happens
#     twice. The way out: give every request its own number. The server remembers the numbers and their
#     answers. Real payment systems call this an idempotency key.
# ID: Tidak ada jawaban yang kembali. Kalau kamu tidak bertanya lagi, mungkin tidak ada yang terjadi. Kalau
#     kamu bertanya lagi, mungkin terjadi dua kali. Jalan keluarnya: beri setiap permintaan nomornya sendiri.
#     Servernya mengingat nomor-nomor itu beserta jawabannya. Sistem pembayaran sungguhan menyebutnya
#     idempotency key.
# ---------------------------------------------------------------------------
seen = {}
for request in ("r1", "r2", "r1"):
    print(request, "old answer / jawaban lama" if request in seen else "do it / kerjakan")
    seen[request] = "ok"


# ---------------------------------------------------------------------------
# 9. Choosing a leader (Raft)
# EN: It is easiest if one server decides the order of all changes. If it dies, the others vote. Every
#     election has a larger number (term), everybody has one vote per term, and nobody votes for a server that
#     knows less than they do. So the new leader always has everything that was already safe.
# ID: Paling mudah kalau satu server menentukan urutan semua perubahan. Kalau ia mati, yang lain memilih.
#     Setiap pemilihan punya nomor yang lebih besar (term), setiap orang punya satu suara per term, dan tidak
#     ada yang memilih server yang tahu lebih sedikit dari dirinya. Jadi pemimpin barunya selalu punya semua
#     yang sudah aman.
# ---------------------------------------------------------------------------
print((3, 2) > (2, 9), (3, 2) > (3, 4))  # first the term of the last entry, then the length / term entri terakhir dulu, lalu panjangnya


# ---------------------------------------------------------------------------
# 10. The same list everywhere (log replication)
# EN: If all servers do the same steps in the same order, they all have the same result. So the leader sends
#     its list of steps. "Here comes entry 7, and before it there is one from term 3." If that doesn't fit,
#     the receiver says no, and the leader goes one step back until it fits.
# ID: Kalau semua server melakukan langkah yang sama dalam urutan yang sama, hasilnya sama di semuanya. Jadi
#     pemimpinnya mengirim daftar langkahnya. "Ini entri 7, dan sebelumnya ada satu dari term 3." Kalau tidak
#     cocok, penerimanya menolak, dan pemimpinnya mundur satu langkah sampai cocok.
# ---------------------------------------------------------------------------
log = [(1, "a"), (1, "b"), (2, "old")]
print(log[:2] + [(3, "new")], len(log))                 # [(1, 'a'), (1, 'b'), (3, 'new')] 3


# ---------------------------------------------------------------------------
# 11. Finding a difference quickly (Merkle tree)
# EN: Two checksums are the same: the files are the same, no matter how big they are. For a million files,
#     first compare one checksum over all of them. Different? Then the left half and the right half. After
#     about 20 rounds you know the one file that is different. Git compares folders like this.
# ID: Dua checksum sama: filenya sama, sebesar apa pun. Untuk sejuta file, bandingkan dulu satu checksum untuk
#     semuanya. Berbeda? Lalu setengah kiri dan setengah kanan. Setelah kira-kira 20 putaran kamu tahu satu
#     file yang berbeda. Git membandingkan folder dengan cara ini.
# ---------------------------------------------------------------------------
size, rounds = 1_000_000, 0
while size > 1:
    size, rounds = (size + 1) // 2, rounds + 1
print(rounds)                                           # 20


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Using many computers when one is enough. pandas can handle millions of rows on your laptop.
#     - Believing that no answer means "it didn't happen".
#     - Trying again at once and forever. Wait longer every time (Topic 54, backoff).
#     - Sorting events of different computers by their clocks.
#     - Four servers instead of three: more than half is then 3, so still only one may die.
#     - A backup that nobody ever tried to restore.
# ID: - Memakai banyak komputer padahal satu sudah cukup. pandas bisa mengolah jutaan baris di laptopmu.
#     - Percaya bahwa tidak ada jawaban berarti "tidak terjadi".
#     - Mencoba lagi seketika dan selamanya. Tunggu makin lama setiap kali (Topik 54, backoff).
#     - Mengurutkan kejadian dari komputer yang berbeda menurut jamnya.
#     - Empat server, bukan tiga: lebih dari setengahnya menjadi 3, jadi tetap hanya satu yang boleh mati.
#     - Backup yang tidak pernah dicoba untuk dipulihkan.
# ---------------------------------------------------------------------------
