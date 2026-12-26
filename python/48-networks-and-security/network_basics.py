"""
Topic 48 - Networks and Security
Topik 48 - Jaringan dan Keamanan
================================
EN: Topics covered in this lesson file. Read it before network_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum network_exercises_unsolved.py.

    1. What happens when you open a page   | Apa yang terjadi saat kamu membuka halaman
    2. An address is a number              | Alamat adalah angka
    3. Networks and the slash              | Jaringan dan garis miring
    4. The most exact route wins           | Rute yang paling spesifik menang
    5. Two programs talk                   | Dua program berbicara
    6. Bytes, not messages                 | Byte, bukan pesan
    7. HTTP is only text                   | HTTP hanyalah teks
    8. A fingerprint for data              | Sidik jari untuk data
    9. Passwords                           | Password
   10. Signatures                          | Tanda tangan
   11. Too many tries                      | Terlalu banyak percobaan
   12. Common mistakes                     | Kesalahan umum

Run this file:  python network_basics.py
EN: Only plain Python, and no internet: everything stays on your PC. You need Topic 29 (web app) and Topic 47 (bytes).
    Attack only programs that are your own. Trying passwords or looking for holes in systems of other people
    is a crime, even as a joke.
ID: Hanya Python biasa, tanpa internet: semuanya tetap di PC-mu. Kamu butuh Topik 29 (web app) dan Topik 47 (byte).
    Seranglah hanya program milikmu sendiri. Mencoba password atau mencari celah di sistem orang lain adalah
    tindak pidana, walaupun bercanda.
"""

import hashlib
import hmac
import secrets
import socket
import threading
from collections import deque


# ---------------------------------------------------------------------------
# 1. What happens when you open a page
# EN: You type https://example.com/news. Then:
#         1. DNS       "Which address belongs to example.com?"   The answer is an IP address.
#         2. IP        Your data is cut into packets. Routers pass every packet on, from network to network.
#         3. TCP       Makes a reliable connection out of it: lost packets are sent again, and the order is
#            right. The port (443) says
#                      which program on the server is meant.
#         4. TLS       Encrypts the connection and checks that the server really is example.com. That is the s
#            in https.
#         5. HTTP      "GET /news". The server answers with a status, headers and the page.
#     Every layer only knows its own job. That is why the same HTTP works over a cable, WLAN or your phone.
# ID: Kamu mengetik https://example.com/news. Lalu:
#         1. DNS       "Alamat mana yang dimiliki example.com?"  Jawabannya sebuah alamat IP.
#         2. IP        Datamu dipotong menjadi paket. Router meneruskan setiap paket, dari jaringan ke jaringan.
#         3. TCP       Membuatnya menjadi koneksi yang andal: paket yang hilang dikirim ulang, dan urutannya
#            benar. Port (443)
#                      menentukan program mana di server yang dituju.
#         4. TLS       Mengenkripsi koneksinya dan memeriksa bahwa server itu benar-benar example.com. Itulah
#            huruf s di https.
#         5. HTTP      "GET /news". Server menjawab dengan status, header, dan halamannya.
#     Setiap lapisan hanya tahu tugasnya sendiri. Karena itu HTTP yang sama bisa berjalan lewat kabel, WLAN,
#     atau ponselmu.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. An address is a number
# EN: 192.168.1.10 is only a friendly way to write 4 bytes, so one number with 32 bits. Read it like any
#     number, but with base 256 (Topic 47). to_bytes gives the 4 bytes back. IPv6 addresses work in the same
#     way, with 128 bits.
# ID: 192.168.1.10 hanyalah cara yang ramah untuk menulis 4 byte, jadi satu angka 32 bit. Bacalah seperti
#     angka biasa, tapi dengan basis 256 (Topik 47). to_bytes mengembalikan 4 byte-nya. Alamat IPv6 bekerja
#     dengan cara yang sama, dengan 128 bit.
# ---------------------------------------------------------------------------
print("10.0.0.7".split("."), ((10 * 256 + 0) * 256 + 0) * 256 + 7)  # ['10', '0', '0', '7'] 167772167
print(list((167772167).to_bytes(4, "big")))             # [10, 0, 0, 7]


# ---------------------------------------------------------------------------
# 3. Networks and the slash
# EN: In 10.0.0.7/29, the first 29 bits name the network, the last 32 - 29 = 3 bits name the device. So this
#     network has 2 ** 3 = 8 addresses. It is like house numbers in blocks of 8: number // 8 is the block, and
#     block * 8 is its first number. The first address names the network itself, the last one means "everybody
#     here" (broadcast). For devices, 8 - 2 = 6 are left.
# ID: Di 10.0.0.7/29, 29 bit pertama menamai jaringannya, dan 32 - 29 = 3 bit terakhir menamai perangkatnya.
#     Jadi jaringan ini punya 2 ** 3 = 8 alamat. Seperti nomor rumah dalam blok berisi 8: angka // 8 adalah
#     bloknya, dan blok * 8 adalah nomor pertamanya. Alamat pertama menamai jaringannya sendiri, yang terakhir
#     berarti "semua yang ada di sini" (broadcast). Untuk perangkat, tersisa 8 - 2 = 6.
# ---------------------------------------------------------------------------
for last in (0, 7, 8, 21):
    print(last, "block", last // 8, "from", last // 8 * 8, "to", last // 8 * 8 + 7)
    # 0 block 0 from 0 to 7
    # 7 block 0 from 0 to 7
    # 8 block 1 from 8 to 15
    # 21 block 2 from 16 to 23


# ---------------------------------------------------------------------------
# 4. The most exact route wins
# EN: A router has a table: which network is reached over which cable. Often several lines fit. Then the
#     longest one wins, because it knows more about the address. 0.0.0.0/0 fits everything: it is the way out
#     for all the rest ("default gateway"). It is like mail: "Indonesia" fits, "Surabaya" fits better, "Jalan
#     Airlangga 4" fits best.
# ID: Router punya tabel: jaringan mana dicapai lewat kabel mana. Sering ada beberapa baris yang cocok. Yang
#     menang adalah yang paling panjang, karena ia lebih tahu tentang alamatnya. 0.0.0.0/0 cocok dengan
#     semuanya: itu jalan keluar untuk semua sisanya ("default gateway"). Seperti surat: "Indonesia" cocok,
#     "Surabaya" lebih cocok, "Jalan Airlangga 4" paling cocok.
# ---------------------------------------------------------------------------
fitting = [("0.0.0.0/0", "internet"), ("10.0.0.0/8", "campus"), ("10.0.0.0/29", "lab")]
print(max(fitting, key=lambda route: int(route[0].split("/")[1])))  # ('10.0.0.0/29', 'lab')


# ---------------------------------------------------------------------------
# 5. Two programs talk
# EN: A socket is one end of a connection. The server waits on an address and a port, the client connects to
#     it. 127.0.0.1 is always "this PC", and port 0 means "give me any free one". Both sides send and receive
#     BYTES. The server runs in a second thread here, so that both can work at the same time.
#         listener.accept()   waits for a client and returns (connection, address)
#         sendall(data)       sends everything
#         recv(100)           waits, then returns 1 to 100 bytes, or b"" if the other side has hung up
# ID: Socket adalah salah satu ujung koneksi. Server menunggu di sebuah alamat dan port, client
#     menghubunginya. 127.0.0.1 selalu berarti "PC ini", dan port 0 berarti "beri aku port kosong mana saja".
#     Kedua sisi mengirim dan menerima BYTES. Server di sini berjalan di thread kedua, supaya keduanya bisa
#     bekerja bersamaan.
#         listener.accept()   menunggu client dan mengembalikan (connection, address)
#         sendall(data)       mengirim semuanya
#         recv(100)           menunggu, lalu mengembalikan 1 sampai 100 byte, atau b"" kalau sisi lain sudah
#                             menutup koneksi
# ---------------------------------------------------------------------------
def answer_once(listener):
    connection, address = listener.accept()
    with connection:
        question = connection.recv(100)
        connection.sendall(b"You said: " + question)


with socket.create_server(("127.0.0.1", 0)) as listener:
    threading.Thread(target=answer_once, args=(listener,), daemon=True).start()
    with socket.create_connection(listener.getsockname(), timeout=5) as client:
        client.sendall("halo".encode("utf-8"))
        print(client.recv(100))                         # b'You said: halo'


# ---------------------------------------------------------------------------
# 6. Bytes, not messages
# EN: TCP keeps the order, but not the borders. If you send "satu\n" and "dua\n", the other side may receive
#     "sat" and "u\ndua\n". On your own PC it nearly always arrives in one piece, so this mistake only shows
#     up later, on a real network. The recipe: put everything into a buffer, take out what is complete, keep
#     the rest. After split, the last part is always the incomplete one (or empty). Decode only complete
#     lines: half an "é" can't be decoded.
# ID: TCP menjaga urutan, tapi tidak menjaga batasnya. Kalau kamu mengirim "satu\n" dan "dua\n", sisi lain
#     bisa menerima "sat" dan "u\ndua\n". Di PC sendiri hampir selalu tiba utuh, jadi kesalahan ini baru
#     muncul nanti, di jaringan sungguhan. Resepnya: masukkan semuanya ke buffer, ambil yang sudah lengkap,
#     simpan sisanya. Setelah split, bagian terakhir selalu yang belum lengkap (atau kosong). Decode hanya
#     baris yang sudah lengkap: setengah "é" tidak bisa di-decode.
# ---------------------------------------------------------------------------
buffer = b""
for piece in (b"sat", b"u\ndua\nti", b"ga\n"):
    *complete, buffer = (buffer + piece).split(b"\n")
    print(piece, "->", complete, "rest / sisa", buffer)
    # b'sat' -> [] rest / sisa b'sat'
    # b'u\ndua\nti' -> [b'satu', b'dua'] rest / sisa b'ti'
    # b'ga\n' -> [b'tiga'] rest / sisa b''
print("satu\r".removesuffix("\r"), "satu".removesuffix("\r"))  # satu satu


# ---------------------------------------------------------------------------
# 7. HTTP is only text
# EN: This is all a browser sends: a first line, headers, an empty line, and maybe a body. Lines end with
#     \r\n. The body can contain anything, also empty lines and pictures, so only Content-Length says where it
#     ends. partition cuts at the FIRST place: before, the separator itself, after. If the separator isn't
#     there, the second part is empty. rpartition cuts at the last place.
# ID: Hanya ini yang dikirim browser: baris pertama, header, baris kosong, dan mungkin body. Barisnya diakhiri
#     \r\n. Body bisa berisi apa saja, juga baris kosong dan gambar, jadi hanya Content-Length yang menentukan
#     di mana ia berakhir. partition memotong di tempat PERTAMA: sebelum, pemisahnya sendiri, sesudah. Kalau
#     pemisahnya tidak ada, bagian keduanya kosong. rpartition memotong di tempat terakhir.
# ---------------------------------------------------------------------------
request = b"GET /menu HTTP/1.1\r\nHost: localhost\r\n\r\n"
print(request.partition(b"\r\n\r\n"))                   # (b'GET /menu HTTP/1.1\r\nHost: localhost', b'\r\n\r\n', b'')
print(b"GET /me".partition(b"\r\n\r\n"))                # (b'GET /me', b'', b'')
print("budi.s.500".rpartition("."), "Time: 10:30".split(":", 1))  # ('budi.s', '.', '500') ['Time', ' 10:30']


# ---------------------------------------------------------------------------
# 8. A fingerprint for data
# EN: A hash function turns any data into a short fingerprint. The same data always gives the same one, one
#     changed letter gives a completely different one, and nobody can calculate the way back. git names every
#     commit like this, and downloads are checked with it. hashlib works with bytes. hexdigest() gives text,
#     bytes.fromhex and .hex() go to and fro.
# ID: Fungsi hash mengubah data apa pun menjadi sidik jari yang pendek. Data yang sama selalu memberi hasil
#     yang sama, satu huruf yang berubah memberi hasil yang sama sekali berbeda, dan tidak ada yang bisa
#     menghitung jalan kembalinya. git menamai setiap commit seperti ini, dan unduhan diperiksa dengannya.
#     hashlib bekerja dengan bytes. hexdigest() memberi teks, bytes.fromhex dan .hex() untuk bolak-balik.
# ---------------------------------------------------------------------------
for text in ("kopi", "kopi", "kopj"):
    print(text, hashlib.sha256(text.encode("utf-8")).hexdigest()[:20])
    # kopi 5f48a5df5e2ecb1282c9
    # kopi 5f48a5df5e2ecb1282c9
    # kopj 7001a986deddacf6582d
print(b"ab".hex(), bytes.fromhex("6162"))               # 6162 b'ab'


# ---------------------------------------------------------------------------
# 9. Passwords
# EN: If somebody steals your database, the passwords must not be in it. Three steps:
#         hash     store only the fingerprint. But: thieves have lists with the hashes of all popular passwords.
#         salt     mix in random bytes, different for every user, and store them next to it. Now those lists
#                  are useless, and equal passwords look different.
#         slow     repeat the hash hundreds of thousands of times (rounds). You don't notice 0.1 seconds at
#                  the login. Somebody who tries a billion passwords does.
#     To check a login, do the same again with the stored salt and rounds, and compare. secrets gives random
#     bytes that nobody can predict; random does not!
#     In a real project, use a finished login system (for example the one in Django) instead of your own.
# ID: Kalau ada yang mencuri database-mu, password-nya tidak boleh ada di sana. Tiga langkah:
#         hash     simpan hanya sidik jarinya. Tapi: pencuri punya daftar berisi hash dari semua password populer.
#         salt     campurkan byte acak, berbeda untuk setiap pengguna, dan simpan di sebelahnya. Sekarang
#                  daftar itu tidak berguna, dan password yang sama terlihat berbeda.
#         lambat   ulangi hash-nya ratusan ribu kali (rounds). Kamu tidak merasakan 0,1 detik saat login.
#                  Orang yang mencoba satu miliar password merasakannya.
#     Untuk memeriksa login, lakukan hal yang sama lagi dengan salt dan rounds yang tersimpan, lalu
#     bandingkan. secrets memberi byte acak yang tidak bisa
#     ditebak siapa pun; random tidak!
#     Di proyek sungguhan, pakai sistem login yang sudah jadi (misalnya milik Django), bukan buatan sendiri.
# ---------------------------------------------------------------------------
for salt in (b"salt of ani", b"salt of budi"):
    print(hashlib.pbkdf2_hmac("sha256", b"kopi", salt, 1000).hex()[:20])
    # 8971fdbd0ca6b340e81a
    # 3358d19a8b754e542074
print(len(secrets.token_bytes(16)), secrets.token_bytes(4) == secrets.token_bytes(4))  # 16 False


# ---------------------------------------------------------------------------
# 10. Signatures
# EN: The server gives out a ticket: "ani may come in until 500". How does it know later that nobody has
#     written "admin" on it? It adds a fingerprint of the text TOGETHER with a secret key (HMAC). Without the
#     key, nobody can calculate the right signature for another text. The text itself stays readable, so no
#     secrets on tickets! Login tokens on real websites (JWT) work like this.
#     Compare with hmac.compare_digest: == stops at the first wrong character, and the time it takes would
#     tell an attacker how much was right.
#     It takes bytes, or text without special letters, so encode first.
# ID: Server memberikan tiket: "ani boleh masuk sampai 500". Bagaimana ia tahu nanti bahwa tidak ada yang
#     menulis "admin" di sana? Ia menambahkan sidik jari dari teksnya BERSAMA sebuah kunci rahasia (HMAC).
#     Tanpa kunci itu, tidak ada yang bisa menghitung tanda tangan yang benar untuk teks lain. Teksnya sendiri
#     tetap terbaca, jadi jangan menulis rahasia di tiket! Token login di situs sungguhan (JWT) bekerja
#     seperti ini. Bandingkan dengan hmac.compare_digest: == berhenti di karakter salah yang pertama, dan
#     lamanya akan memberi tahu penyerang seberapa banyak yang sudah benar. Ia menerima bytes, atau teks tanpa
#     huruf khusus, jadi encode dulu.
# ---------------------------------------------------------------------------
key = b"a secret of the server"
for text in ("ani.500", "admin.500"):
    print(text, hmac.new(key, text.encode("utf-8"), "sha256").hexdigest()[:20])
    # ani.500 a1fcff019fe4b58e6019
    # admin.500 f0457e5b4e3e9b172562
print(hmac.compare_digest("abc".encode("utf-8"), "abd".encode("utf-8")))  # False


# ---------------------------------------------------------------------------
# 11. Too many tries
# EN: The best hash doesn't help if somebody may guess 1000 times per second and your password is "123456".
#     Remember the times of the last tries, throw away those that are too old, and count the rest. The oldest
#     one is always in front, so a deque (Topic 24) fits.
# ID: Hash terbaik tidak membantu kalau orang boleh menebak 1000 kali per detik dan password-mu "123456".
#     Ingat waktu percobaan terakhir, buang yang sudah terlalu lama, lalu hitung sisanya. Yang tertua selalu
#     ada di depan, jadi deque (Topik 24) cocok.
# ---------------------------------------------------------------------------
times, now, seconds = deque([1, 4, 9]), 12, 10
while times and times[0] <= now - seconds:
    times.popleft()
print(times, len(times))                                # deque([4, 9]) 2


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Believing that one recv is one message.
#     - Listening on 0.0.0.0 while you try things out: then everybody in the same WLAN can reach your program.
#       Use 127.0.0.1.
#     - Writing passwords or keys into your code and pushing it to GitHub. They stay in the history, even
#       after you delete the line. If it has happened: change the password at once.
#     - Telling an attacker too much: "wrong password" says that the name exists. Better: "wrong name or password".
#     - Trusting what the client sends: names, prices, file paths. Check everything on the server.
#     - Inventing your own encryption. XOR from Topic 47 is a toy.
# ID: - Percaya bahwa satu recv adalah satu pesan.
#     - Mendengarkan di 0.0.0.0 saat mencoba-coba: semua orang di WLAN yang sama bisa menghubungi programmu.
#       Pakai 127.0.0.1.
#     - Menulis password atau kunci di kode lalu mem-push-nya ke GitHub. Ia tetap ada di riwayat, walaupun
#       barisnya kamu hapus. Kalau sudah terjadi: segera ganti password-nya.
#     - Memberi tahu penyerang terlalu banyak: "password salah" berarti namanya memang ada. Lebih baik: "nama
#       atau password salah".
#     - Memercayai kiriman client: nama, harga, path file. Periksa semuanya di server.
#     - Menciptakan enkripsi sendiri. XOR dari Topik 47 hanyalah mainan.
# ---------------------------------------------------------------------------
