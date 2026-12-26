"""
Topic 72 - Programs for People
Topik 72 - Program untuk Manusia
================================
EN: Topics covered in this lesson file. Read it before people_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum people_exercises_unsolved.py.

    1. You are not the user               | Kamu bukan penggunanya
    2. Colors that everybody can read     | Warna yang bisa dibaca semua orang
    3. Asking people the right way        | Bertanya dengan cara yang benar
    4. Counting seconds before building   | Menghitung detik sebelum membuat
    5. Words for people                   | Kata-kata untuk manusia
    6. Easy texts                         | Teks yang mudah
    7. Big and close                      | Besar dan dekat
    8. Without a mouse                    | Tanpa mouse
    9. A menu made by the users           | Menu buatan pengguna
   10. Reading HTML with Python           | Membaca HTML dengan Python
   11. Beautiful paragraphs               | Paragraf yang indah
   12. Common mistakes                    | Kesalahan umum

Run this file:  python people_basics.py
EN: You need Topic 12 (intermediate Python), and Topic 45 (algorithm patterns) for Exercise 10. It goes well
    with a course about human-computer interaction (HCI).
ID: Kamu butuh Topik 12 (Python menengah), dan Topik 45 (pola algoritma) untuk Soal 10. Cocok sebagai teman
    kuliah Interaksi Manusia dan Komputer (IMK).
"""

import itertools
import math
from html.parser import HTMLParser


# ---------------------------------------------------------------------------
# 1. You are not the user
# EN: You know your app so well that you can't see its problems any more. So watch five people while they use
#     it, give them a task, and say nothing. If one person finds a certain problem with a chance of 31%, how
#     many problems do 5 people find together?
# ID: Kamu mengenal aplikasimu begitu baik sampai tidak bisa lagi melihat masalahnya. Jadi amati lima orang
#     saat memakainya, beri mereka tugas, dan jangan berkata apa-apa. Kalau satu orang menemukan sebuah
#     masalah dengan peluang 31%, berapa banyak masalah yang ditemukan 5 orang bersama-sama?
# ---------------------------------------------------------------------------
print([f"{1 - (1 - 0.31) ** people:.0%}" for people in (1, 3, 5, 15)])  # ['31%', '67%', '84%', '100%']


# ---------------------------------------------------------------------------
# 2. Colors that everybody can read
# EN: "#ff8000" is red ff, green 80, blue 00, in hexadecimal. The eye sees green much brighter than blue, so
#     each color counts differently. Contrast goes from 1 (the same color) to 21 (black on white). And never
#     show something only with a color: about 1 in 12 men can't tell red from green well. Add a word or a
#     sign.
# ID: "#ff8000" adalah merah ff, hijau 80, biru 00, dalam heksadesimal. Mata melihat hijau jauh lebih terang
#     daripada biru, jadi setiap warna dihitung berbeda. Kontras berkisar dari 1 (warna sama) sampai 21 (hitam
#     di atas putih). Dan jangan pernah menunjukkan sesuatu hanya dengan warna: kira-kira 1 dari 12 pria sulit
#     membedakan merah dan hijau. Tambahkan kata atau tanda.
# ---------------------------------------------------------------------------
color = "#ff8000"
print([int(color[start:start + 2], 16) for start in (1, 3, 5)], round((1 + 0.05) / (0 + 0.05)))  # [255, 128, 0] 21


# ---------------------------------------------------------------------------
# 3. Asking people the right way
# EN: "Do you like my app?" Friends always say yes. The System Usability Scale has 10 fixed questions, half of
#     them negative, so that nobody can just tick the same box everywhere. The result is from 0 to 100, but it
#     isn't a percentage.
# ID: "Kamu suka aplikasiku?" Teman selalu menjawab ya. System Usability Scale punya 10 pertanyaan tetap,
#     setengahnya negatif, supaya tidak ada yang bisa mencentang kotak yang sama di mana-mana. Hasilnya dari 0
#     sampai 100, tapi itu bukan persentase.
# ---------------------------------------------------------------------------
answers = [5, 1, 4, 2]
print(answers[::2], answers[1::2])  # nice questions, not so nice questions / pertanyaan positif, pertanyaan negatif


# ---------------------------------------------------------------------------
# 4. Counting seconds before building
# EN: Two designs, which one is faster? Write down every key, click, and thought, and add up the usual times.
#     It is only right for people who already know the program, but it is good enough to compare. The most
#     expensive step is thinking.
# ID: Dua rancangan, mana yang lebih cepat? Tulis setiap tombol, klik, dan pikiran, lalu jumlahkan waktu yang
#     biasa. Ini hanya benar untuk orang yang sudah mengenal programnya, tapi cukup baik untuk membandingkan.
#     Langkah termahal adalah berpikir.
# ---------------------------------------------------------------------------
part = "12K"
print(part[-1], int(part[:-1] or 1), int(""[:-1] or 1))  # K 12 1
print("menu:", round(1.35 + 1.1 + 0.2, 2), "  shortcut / pintasan:", round(1.35 + 2 * 0.28, 2))  # menu: 2.65   shortcut / pintasan: 1.91


# ---------------------------------------------------------------------------
# 5. Words for people
# EN: A computer counts in seconds and bytes, people don't. "Error 0x80070005" helps nobody. A good message
#     says what happened, why, and what to do now: "The file is open in another program. Close it and try
#     again."
# ID: Komputer menghitung dalam detik dan byte, manusia tidak. "Error 0x80070005" tidak membantu siapa pun.
#     Pesan yang baik mengatakan apa yang terjadi, kenapa, dan apa yang harus dilakukan sekarang: "File-nya
#     sedang dibuka di program lain. Tutup dulu, lalu coba lagi."
# ---------------------------------------------------------------------------
for number in (1, 3):
    print(f"{number} file{'s' if number > 1 else ''} deleted")
    # 1 file deleted
    # 3 files deleted


# ---------------------------------------------------------------------------
# 6. Easy texts
# EN: Long sentences and long words make a text hard. A program can count both. It can't tell if the text is
#     right or interesting, but it finds the page that nobody will finish.
# ID: Kalimat panjang dan kata panjang membuat teks sulit. Program bisa menghitung keduanya. Program tidak
#     bisa tahu apakah teksnya benar atau menarik, tapi bisa menemukan halaman yang tidak akan selesai dibaca
#     siapa pun.
# ---------------------------------------------------------------------------
print("(Selesai!),".strip("(),."), "akhir."[-1] in ".!?")  # Selesai! True


# ---------------------------------------------------------------------------
# 7. Big and close (Fitts's law)
# EN: A button that is twice as far away takes longer, a button that is twice as wide takes less time, and
#     both by the same amount. The corners of the screen are special: the mouse stops there, so they are
#     "infinitely" big. On a phone, the thumb needs at least about 9 mm.
# ID: Tombol yang dua kali lebih jauh butuh waktu lebih lama, tombol yang dua kali lebih lebar butuh waktu
#     lebih sedikit, dan selisih keduanya sama. Sudut layar itu istimewa: mouse berhenti di sana, jadi
#     ukurannya "tak terhingga". Di ponsel, jempol butuh minimal kira-kira 9 mm.
# ---------------------------------------------------------------------------
for distance, width in ((400, 40), (800, 40), (800, 80)):
    print(distance, width, round(math.log2(distance / width + 1), 2))
    # 400 40 3.46
    # 800 40 4.39
    # 800 80 3.46


# ---------------------------------------------------------------------------
# 8. Without a mouse
# EN: Some people can't use a mouse, and many fast people don't want to. So everything has to work with Tab,
#     Enter, and the arrow keys, in the order in which people read: row by row, from left to right. In HTML,
#     this is the order of the tags. Try your own page for one minute without the mouse.
# ID: Sebagian orang tidak bisa memakai mouse, dan banyak orang yang cepat tidak mau. Jadi semuanya harus bisa
#     dipakai dengan Tab, Enter, dan tombol panah, sesuai urutan orang membaca: baris demi baris, dari kiri ke
#     kanan. Di HTML, ini adalah urutan tag-nya. Coba halamanmu sendiri selama satu menit tanpa mouse.
# ---------------------------------------------------------------------------
widgets = [("save", 90, 12), ("name", 0, 10), ("help", 0, 60)]
print(sorted(widgets, key=lambda widget: (widget[2], widget[1])))  # by top, then by left / menurut top, lalu left


# ---------------------------------------------------------------------------
# 9. A menu made by the users (card sorting)
# EN: Should "Pay" be under "Orders" or under "Account"? Don't guess. Write every page on a card and let
#     people make groups. Then join the two groups that people put together most often, again and again. This
#     is hierarchical clustering (Topic 25), only with people instead of distances.
# ID: Apakah "Bayar" harus ada di bawah "Pesanan" atau "Akun"? Jangan menebak. Tulis setiap halaman di sebuah
#     kartu dan biarkan orang membuat kelompok. Lalu gabungkan dua kelompok yang paling sering disatukan
#     orang, berulang kali. Ini hierarchical clustering (Topik 25), hanya dengan orang sebagai ganti jarak.
# ---------------------------------------------------------------------------
print(list(itertools.product(["pay", "cart"], ["orders"])))  # all pairs between two groups / semua pasangan antara dua kelompok


# ---------------------------------------------------------------------------
# 10. Reading HTML with Python
# EN: HTMLParser goes through a page and calls your methods: one for every opening tag, one for every closing
#     tag, one for the text between them. attrs is a list of pairs, dict(attrs) is easier. self.getpos()[0] is
#     the line. feed(...) starts it, close() ends it. If you need values between the calls, set them before
#     feed.
# ID: HTMLParser melewati sebuah halaman dan memanggil method-mu: satu untuk setiap tag pembuka, satu untuk
#     setiap tag penutup, satu untuk teks di antaranya. attrs adalah list berisi pasangan, dict(attrs) lebih
#     mudah. self.getpos()[0] adalah barisnya. feed(...) memulainya, close() mengakhirinya. Kalau kamu butuh
#     nilai di antara panggilan, siapkan sebelum feed.
# ---------------------------------------------------------------------------
class Shower(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print("line / baris", self.getpos()[0], "open / buka", tag, dict(attrs))

    def handle_data(self, data):
        if data.strip():
            print("   text / teks", repr(data))

    def handle_endtag(self, tag):
        print("   close / tutup", tag)


shower = Shower()
shower.feed('<label for="mail">Mail</label>\n<input id="mail">')
shower.close()


# ---------------------------------------------------------------------------
# 11. Beautiful paragraphs
# EN: Filling every line as much as possible is easy, but it sometimes leaves an ugly short line. The program
#     TeX looks at the whole paragraph instead. The trick is dynamic programming (Topic 45): the best way to
#     write the words from here on doesn't depend on the lines before.
# ID: Mengisi setiap baris sebanyak mungkin itu mudah, tapi kadang menyisakan baris pendek yang jelek. Program
#     TeX melihat seluruh paragraf. Triknya adalah dynamic programming (Topik 45): cara terbaik menulis
#     kata-kata mulai dari sini tidak bergantung pada baris sebelumnya.
# ---------------------------------------------------------------------------
for lines in (["aaa bb", "cc", "ddddd"], ["aaa", "bb cc", "ddddd"]):
    print(lines, "cost / biaya", sum((6 - len(line)) ** 2 for line in lines[:-1]))
    # ['aaa bb', 'cc', 'ddddd'] cost / biaya 16
    # ['aaa', 'bb cc', 'ddddd'] cost / biaya 10


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Testing with other programmers only.
#     - Explaining the app during the test. On the real day, you won't be there.
#     - Light gray text, because it looks modern.
#     - A placeholder inside of the field as its only label. It disappears while you type.
#     - "Are you sure?" for everything. Nobody reads it any more; an undo button is better.
#     - Trusting only the checker: it finds a missing alt, but not a useless one.
# ID: - Hanya menguji dengan sesama programmer.
#     - Menjelaskan aplikasinya saat tes. Di hari yang sebenarnya, kamu tidak ada di sana.
#     - Teks abu-abu muda, karena terlihat modern.
#     - Placeholder di dalam field sebagai satu-satunya label. Ia hilang saat kamu mengetik.
#     - "Apakah kamu yakin?" untuk semuanya. Tidak ada lagi yang membacanya; tombol undo lebih baik.
#     - Hanya percaya pada checker: ia menemukan alt yang tidak ada, tapi bukan alt yang tidak berguna.
# ---------------------------------------------------------------------------
