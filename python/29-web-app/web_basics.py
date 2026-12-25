"""
Topic 29 - Web App & API
Topik 29 - Web App & API
========================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Request and response                | Request dan response
    2. The parts of a URL                  | Bagian-bagian URL
    3. HTML: text with tags                | HTML: teks dengan tag
    4. Never trust text: html.escape       | Jangan percaya teks: html.escape
    5. JSON over the wire                  | JSON lewat jaringan
    6. A website is a function             | Website adalah sebuah fungsi
    7. Status codes                        | Kode status
    8. Checking data from strangers        | Memeriksa data dari orang asing
    9. A real server on your own PC        | Server sungguhan di PC-mu sendiri
   10. A program as client                 | Program sebagai client
   11. A trained model is a few numbers    | Model terlatih hanyalah beberapa angka
   12. Common mistakes                     | Kesalahan umum

Run this file:  python web_basics.py
EN: Only plain Python, nothing to install. No internet needed: everything stays on your PC.
ID: Hanya Python biasa, tidak perlu instal apa pun. Tidak butuh internet: semuanya di PC-mu.
"""

import html
import json
import math
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen


# ---------------------------------------------------------------------------
# 1. Request and response
# EN: The browser is the CLIENT, the website is the SERVER. It is always the same talk:
#         client -> request:   method + URL + (sometimes) a body    GET /menu
#         server -> response:  status + kind of content + text      200, text/html, "<h1>..."
#     GET  = "give me something"            (opening a page)
#     POST = "here is data, do something"   (sending a form)
#     An API is a website for programs: it answers with JSON instead of a page.
# ID: Browser adalah CLIENT, website adalah SERVER. Percakapannya selalu sama (lihat di atas):
#     client mengirim request, server membalas dengan response.
#     GET  = "beri aku sesuatu"             (membuka halaman)
#     POST = "ini datanya, kerjakan"        (mengirim form)
#     API adalah website untuk program: jawabannya JSON, bukan halaman.
# ---------------------------------------------------------------------------
request = ("GET", "/menu", "")                      # method, URL, body
response = (200, "text/html", "<h1>Menu</h1>")      # status, kind / jenis, text
print(request, "->", response)                          # ('GET', '/menu', '') -> (200, 'text/html', '<h1>Menu</h1>')


# ---------------------------------------------------------------------------
# 2. The parts of a URL
# EN: /menu?type=drink&max=8000
#     /menu is the PATH: which page. After the ? comes the QUERY: name=value pairs with & in
#     between. Two tools from the standard library do the cutting:
#         urlsplit(url).path      urlsplit(url).query      parse_qs(query)
#     parse_qs gives a LIST per name, because a name can appear twice. All values are TEXT.
# ID: /menu adalah PATH: halaman yang mana. Setelah ? ada QUERY: pasangan nama=nilai, dipisah &.
#     Dua alat bawaan Python memotongnya (lihat di atas). parse_qs memberi LIST untuk setiap
#     nama, karena sebuah nama bisa muncul dua kali. Semua nilainya berupa TEKS.
# ---------------------------------------------------------------------------
parts = urlsplit("/menu?type=drink&max=8000")
print(parts.path)                                       # /menu
print(parts.query)                                      # type=drink&max=8000
print(parse_qs(parts.query))                            # {'type': ['drink'], 'max': ['8000']}
print(parse_qs("name=Ani+Wijaya&city=Kediri%20Kota"))   # {'name': ['Ani Wijaya'], 'city': ['Kediri Kota']}
# EN: + and %20 both mean a space: a URL can't contain a real space.
# ID: + dan %20 sama-sama berarti spasi: URL tidak boleh berisi spasi asli.


# ---------------------------------------------------------------------------
# 3. HTML: text with tags
# EN: A page is only text. Tags tell the browser what each part is: <h1> a big title, <p> a
#     paragraph, <table> a table with <tr> rows, <th> header cells and <td> normal cells.
#     Most tags are closed again: </p>. So an f-string can build a page.
# ID: Halaman web hanyalah teks. Tag memberi tahu browser apa arti setiap bagian: <h1> judul
#     besar, <p> paragraf, <table> tabel dengan baris <tr>, sel judul <th>, dan sel biasa <td>.
#     Kebanyakan tag ditutup lagi: </p>. Jadi f-string bisa membuat halaman.
# ---------------------------------------------------------------------------
menu = [{"name": "Ice tea", "price": 4000}, {"name": "Fried rice", "price": 15000}]
lines = [f"<li>{food['name']}: {food['price']}</li>" for food in menu]
print("<ul>\n" + "\n".join(lines) + "\n</ul>")
# <ul>
# <li>Ice tea: 4000</li>
# <li>Fried rice: 15000</li>
# </ul>


# ---------------------------------------------------------------------------
# 4. Never trust text: html.escape
# EN: What if a visitor types <script>...</script> as a name? The browser of the NEXT visitor
#     would run it as code. This attack is called XSS. html.escape() turns the dangerous
#     characters < > & " ' into harmless codes, which the browser shows as normal characters.
#     Rule: escape EVERY value that you put between tags, also numbers and names.
# ID: Bagaimana kalau pengunjung mengetik <script>...</script> sebagai nama? Browser pengunjung
#     BERIKUTNYA akan menjalankannya sebagai kode. Serangan ini disebut XSS. html.escape()
#     mengubah karakter berbahaya < > & " ' menjadi kode yang aman, dan browser menampilkannya
#     sebagai karakter biasa. Aturannya: escape SETIAP nilai yang kamu taruh di antara tag.
# ---------------------------------------------------------------------------
name = "<script>steal()</script>"
print(f"<p>{name}</p>")                                 # <p><script>steal()</script></p>
print(f"<p>{html.escape(name)}</p>")                    # <p>&lt;script&gt;steal()&lt;/script&gt;</p>
print(html.escape("Tom & Jerry"), "|", html.escape(str(4000)))  # Tom &amp; Jerry | 4000


# ---------------------------------------------------------------------------
# 5. JSON over the wire
# EN: You know json.dumps and json.loads from Topic 12. Programs send JSON as text. If the text
#     is broken, json.loads raises json.JSONDecodeError, which is a kind of ValueError.
# ID: json.dumps dan json.loads sudah kamu kenal dari Topik 12. Program mengirim JSON sebagai
#     teks. Kalau teksnya rusak, json.loads memunculkan json.JSONDecodeError, sejenis ValueError.
# ---------------------------------------------------------------------------
print(json.dumps({"name": "Ani", "score": 88.5, "passed": True}))  # {"name": "Ani", "score": 88.5, "passed": true}
print(json.loads('{"name": "Ani", "score": 88.5}')["score"])  # 88.5
try:
    json.loads("{name: Ani}")
except ValueError as error:
    print(type(error).__name__)                         # JSONDecodeError
print(json.loads("[1, 2]"), json.loads("5"))            # [1, 2] 5
# EN: Careful: a list or a number is valid JSON too, but maybe not what your program expects.
# ID: Hati-hati: list atau angka juga JSON yang sah, tapi mungkin bukan yang programmu harapkan.


# ---------------------------------------------------------------------------
# 6. A website is a function
# EN: Request in, response out: that is a function! Everything important fits into one function
#     app(method, url, body) -> (status, kind, text). You can test it without any browser.
# ID: Request masuk, response keluar: itu sebuah fungsi! Semua yang penting muat di satu fungsi
#     app(method, url, body) -> (status, jenis, teks). Kamu bisa mengetesnya tanpa browser.
# ---------------------------------------------------------------------------
def app(method, url, body):
    path = urlsplit(url).path
    if path != "/" and path != "/api/menu":
        return 404, "text/plain", "Not found."
    if method != "GET":
        return 405, "text/plain", "Method not allowed."
    if path == "/":
        return 200, "text/html", "<h1>Canteen</h1>"
    return 200, "application/json", json.dumps(menu)


print(app("GET", "/", ""))                              # (200, 'text/html', '<h1>Canteen</h1>')
print(app("GET", "/api/menu", ""))                      # (200, 'application/json', '[{"name": "Ice tea", "price": 4000}, {"name": "Fried rice", "price": 15000}]')
print(app("GET", "/secret", ""))                        # (404, 'text/plain', 'Not found.')
print(app("POST", "/", ""))                             # (405, 'text/plain', 'Method not allowed.')


# ---------------------------------------------------------------------------
# 7. Status codes
# EN: The first number says how it went:
#         200 OK                    400 Bad Request (the client sent wrong data)
#         404 Not Found             405 Method Not Allowed (right path, wrong method)
#         500 Internal Server Error (YOUR code crashed)
#     4xx = the client's mistake, 5xx = the server's mistake.
# ID: Angka pertama memberi tahu hasilnya: 200 berhasil, 400 client mengirim data yang salah,
#     404 path tidak ada, 405 path benar tapi method salah, 500 kodemu sendiri yang crash.
#     4xx = kesalahan client, 5xx = kesalahan server.
# ---------------------------------------------------------------------------
for status in (200, 400, 404, 405, 500):
    print(status, "ok" if status < 400 else "client's mistake" if status < 500 else "server's mistake")
    # 200 ok
    # 400 client's mistake
    # 404 client's mistake
    # 405 client's mistake
    # 500 server's mistake


# ---------------------------------------------------------------------------
# 8. Checking data from strangers
# EN: Anyone can send anything to a server. Check every value, and collect ALL problems, so the
#     visitor doesn't have to fix them one by one. float() raises ValueError for "abc", and
#     TypeError for None or a list.
# ID: Siapa pun bisa mengirim apa pun ke server. Periksa setiap nilai, dan kumpulkan SEMUA
#     masalahnya, supaya pengunjung tidak perlu memperbaikinya satu per satu. float() memberi
#     ValueError untuk "abc", dan TypeError untuk None atau list.
# ---------------------------------------------------------------------------
def check_order(data):
    errors = []
    if data.get("food") not in ("Ice tea", "Fried rice"):
        errors.append("food is unknown.")
    try:
        amount = float(data.get("amount"))
        if not 1 <= amount <= 20:
            errors.append("amount must be between 1 and 20.")
    except (TypeError, ValueError):
        errors.append("amount must be a number.")
    return errors


print(check_order({"food": "Ice tea", "amount": "2"}))  # []
print(check_order({"food": "Pizza", "amount": 99}))     # ['food is unknown.', 'amount must be between 1 and 20.']
print(check_order({}))                                  # ['food is unknown.', 'amount must be a number.']


# ---------------------------------------------------------------------------
# 9. A real server on your own PC
# EN: Python has a small server built in. You write a class that inherits from
#     BaseHTTPRequestHandler (Topic 10). Its method do_GET runs for every GET request. The class
#     below only translates between the network and app(). Over the network everything is BYTES:
#     text.encode("utf-8") makes bytes, .decode("utf-8") makes text again.
#     Address 127.0.0.1 (also called localhost) = this PC only. Others can't reach it. Port 0
#     means "choose any free port". This small server is for learning, not for a real website.
#     Normally server.serve_forever() keeps running until you press Ctrl + C. Here it runs in a
#     THREAD (at the same time as the lesson), so the file can continue.
# ID: Python punya server kecil bawaan. Kamu menulis class yang mewarisi BaseHTTPRequestHandler
#     (Topik 10). Method do_GET-nya jalan untuk setiap request GET. Class di bawah ini hanya
#     menerjemahkan antara jaringan dan app(). Lewat jaringan semuanya berupa BYTES:
#     text.encode("utf-8") membuat bytes, .decode("utf-8") mengembalikannya menjadi teks.
#     Alamat 127.0.0.1 (disebut juga localhost) = hanya PC ini. Orang lain tidak bisa membukanya.
#     Port 0 berarti "pilih port kosong mana saja". Server kecil ini untuk belajar, bukan untuk
#     website sungguhan. Biasanya server.serve_forever() jalan terus sampai kamu menekan
#     Ctrl + C. Di sini ia jalan di THREAD (bersamaan dengan materi), supaya file bisa berlanjut.
# ---------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, kind, text = app("GET", self.path, "")
        data = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):       # no log line per request / tanpa baris log per request
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)
address = f"http://127.0.0.1:{server.server_port}"
threading.Thread(target=server.serve_forever, daemon=True).start()
print("The server is running.")                         # The server is running.


# ---------------------------------------------------------------------------
# 10. A program as client
# EN: urlopen(url) sends a GET request, like a browser. To send JSON, make a Request with data
#     (in bytes): then it becomes a POST. For 4xx and 5xx, urlopen raises HTTPError. That error
#     is a response too: it has .code and .read().
# ID: urlopen(url) mengirim request GET, seperti browser. Untuk mengirim JSON, buat Request dengan
#     data (berupa bytes): otomatis menjadi POST. Untuk 4xx dan 5xx, urlopen memunculkan
#     HTTPError. Error itu juga sebuah response: punya .code dan .read().
# ---------------------------------------------------------------------------
with urlopen(address + "/api/menu") as answer:
    print(answer.status, json.loads(answer.read().decode("utf-8")))  # 200 [{'name': 'Ice tea', 'price': 4000}, {'name': 'Fried rice', 'price': 15000}]

try:
    urlopen(address + "/secret")
except HTTPError as error:
    print(error.code, error.read().decode("utf-8"))     # 404 Not found.

order = Request(address + "/", data=json.dumps({"food": "Ice tea"}).encode("utf-8"),
                headers={"Content-Type": "application/json"})
print(order.get_method())                               # POST

server.shutdown()                       # stop the server / hentikan server
server.server_close()


# ---------------------------------------------------------------------------
# 11. A trained model is a few numbers
# EN: The logistic regression of Topic 21 does this: standardize every feature, multiply by its
#     weight, add everything plus the intercept, and put the sum into the sigmoid. If you save
#     the means, stds, weights and intercept, the server doesn't need scikit-learn at all.
#     Example with ONE feature: 6 study hours, mean 10, std 4, weight -2, intercept -0.5.
# ID: Logistic regression dari Topik 21 bekerja begini: standardisasi setiap fitur, kalikan dengan
#     bobotnya, jumlahkan semuanya plus intercept, lalu masukkan ke sigmoid. Kalau kamu menyimpan
#     mean, std, bobot, dan intercept-nya, server sama sekali tidak butuh scikit-learn.
#     Contoh dengan SATU fitur: 6 jam belajar, mean 10, std 4, bobot -2, intercept -0.5.
# ---------------------------------------------------------------------------
z = (6 - 10) / 4
total = -0.5 + z * -2
print(z, total, round(1 / (1 + math.exp(-total)), 2))   # -1.0 1.5 0.82


# ---------------------------------------------------------------------------
# 12. Common mistakes / Kesalahan umum
# EN: - Putting a value into HTML without html.escape(): XSS.
#     - Forgetting that query values are text: "9" > "10" is True.
#     - Answering 200 with an error text. Programs look at the status first.
#     - "Address already in use": the old server is still running. Ctrl + C in that terminal.
#     - Changing the code without restarting the server: it still runs the old code.
#     - Listening on 0.0.0.0: then the whole Wi-Fi network can open your program.
# ID: - Menaruh nilai di HTML tanpa html.escape(): XSS.
#     - Lupa bahwa nilai query berupa teks: "9" > "10" hasilnya True.
#     - Menjawab 200 dengan teks error. Program melihat statusnya dulu.
#     - "Address already in use": server lama masih jalan. Ctrl + C di terminal itu.
#     - Mengubah kode tanpa menyalakan ulang server: ia masih menjalankan kode lama.
#     - Mendengarkan di 0.0.0.0: seluruh jaringan Wi-Fi bisa membuka programmu.
# ---------------------------------------------------------------------------
print("9" > "10", 9 > 10)                               # True False
