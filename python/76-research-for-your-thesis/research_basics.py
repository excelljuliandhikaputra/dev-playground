"""
Topic 76 - Research for Your Thesis
Topik 76 - Penelitian untuk Tugas Akhir
========================================
EN: Topics covered in this lesson file. Read it before research_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum research_exercises_unsolved.py.

    1. One question first                 | Satu pertanyaan dulu
    2. How many people?                   | Berapa orang?
    3. Which people?                      | Orang yang mana?
    4. Good questions                     | Pertanyaan yang baik
    5. Bad answers                        | Jawaban yang buruk
    6. Do the questions fit together?     | Apakah pertanyaannya cocok satu sama lain?
    7. Two people, one label              | Dua orang, satu label
    8. Many tests, one lucky hit          | Banyak uji, satu kebetulan
    9. The order of things                | Urutan
   10. Finding papers                     | Mencari paper
   11. The bibliography                   | Daftar pustaka
   12. Common mistakes                    | Kesalahan umum

Run this file:  python research_basics.py
EN: You need Topic 12 (intermediate Python). Topic 17 (statistics) and Topic 46 (tests) help. It goes well
    with a course about research methods and with your final project. The rules of your faculty always come
    first: ask your supervisor which method and which citation style they want.
ID: Kamu butuh Topik 12 (Python menengah). Topik 17 (statistika) dan Topik 46 (uji) membantu. Cocok sebagai
    teman kuliah metodologi penelitian dan untuk Tugas Akhir. Aturan fakultasmu selalu yang utama: tanyakan
    kepada dosen pembimbing metode dan gaya sitasi mana yang mereka inginkan.
"""

import math
import statistics


# ---------------------------------------------------------------------------
# 1. One question first
# EN: "I want to do something with AI" isn't a question. "Do students find a free room faster with my app than
#     with the paper list?" is one: you can measure it, and the answer can be no. Write the question, how you
#     measure it, and what result would convince you, before you collect the first number.
# ID: "Aku ingin membuat sesuatu dengan AI" bukan pertanyaan. "Apakah mahasiswa menemukan ruang kosong lebih
#     cepat dengan aplikasiku daripada dengan daftar kertas?" adalah pertanyaan: bisa diukur, dan jawabannya
#     bisa tidak. Tulis pertanyaannya, cara mengukurnya, dan hasil apa yang akan meyakinkanmu, sebelum kamu
#     mengumpulkan angka pertama.
# ---------------------------------------------------------------------------
app, paper = [31, 25, 40, 22], [58, 35, 61, 44]
print("seconds / detik:", statistics.mean(app), "or / atau", statistics.mean(paper))  # seconds / detik: 29.5 or / atau 49.5


# ---------------------------------------------------------------------------
# 2. How many people? (sample size)
# EN: The surprise: it nearly doesn't matter how large the whole group is. 385 people are enough for a city
#     and for a country. But half the margin needs four times as many people. In Indonesia, many use Slovin's
#     formula n = N / (1 + N * e ** 2). It gives nearly the same result, but it is only made for this one kind
#     of question ("how many percent?"), not for comparing two groups (Topic 46).
# ID: Kejutannya: hampir tidak penting seberapa besar seluruh kelompoknya. 385 orang cukup untuk sebuah kota
#     dan untuk sebuah negara. Tapi setengah margin butuh empat kali lebih banyak orang. Di Indonesia, banyak
#     yang memakai rumus Slovin n = N / (1 + N * e ** 2). Hasilnya hampir sama, tapi rumus itu hanya dibuat
#     untuk satu jenis pertanyaan ini ("berapa persen?"), bukan untuk membandingkan dua kelompok (Topik 46).
# ---------------------------------------------------------------------------
for margin in (0.1, 0.05, 0.025):
    print(margin, math.ceil(1.96 ** 2 * 0.25 / margin ** 2))
    # 0.1 97
    # 0.05 385
    # 0.025 1537
print("Slovin:", math.ceil(1000 / (1 + 1000 * 0.05 ** 2)))


# ---------------------------------------------------------------------------
# 3. Which people?
# EN: 1000 friends are worse than 100 people chosen by luck. Friends are similar to you. If you want every
#     study program in your sample, give each one its share. The rest after rounding down goes to the largest
#     fractions: with whole numbers, // and % give both parts without any rounding error.
# ID: 1000 teman lebih buruk dari 100 orang yang dipilih acak. Teman-temanmu mirip denganmu. Kalau kamu ingin
#     setiap prodi ada di sampelmu, beri masing-masing bagiannya. Sisa setelah dibulatkan ke bawah diberikan
#     ke pecahan yang terbesar: dengan bilangan bulat, // dan % memberi kedua bagian tanpa kesalahan
#     pembulatan.
# ---------------------------------------------------------------------------
print(7 * 50 / 100, 7 * 50 // 100, 7 * 50 % 100)  # 3.5 places: 3, and 50 of 100 are left / 3,5 tempat: 3, dan sisa 50 dari 100


# ---------------------------------------------------------------------------
# 4. Good questions
# EN: Ask about one thing at a time ("fast and beautiful" are two). Mix positive and negative sentences, so
#     people have to read. Before you calculate anything, turn the negative ones around: on a scale from 1 to
#     5, the new number is 6 minus the old one. If you forget this, all your results are wrong, and there is
#     no error message.
# ID: Tanyakan satu hal setiap kali ("cepat dan indah" itu dua). Campurkan kalimat positif dan negatif, supaya
#     orang harus membaca. Sebelum menghitung apa pun, balik yang negatif: pada skala 1 sampai 5, angka
#     barunya adalah 6 dikurangi yang lama. Kalau kamu lupa, semua hasilmu salah, dan tidak ada pesan error.
# ---------------------------------------------------------------------------
print([6 - answer for answer in (1, 2, 3, 4, 5)])


# ---------------------------------------------------------------------------
# 5. Bad answers
# EN: Some people only want to be finished: 3, 3, 3, 3, 3 in ten seconds. Decide the rules for throwing away
#     forms before you see the results, and write in your thesis how many you threw away and why. Throwing
#     away answers because you don't like them is cheating.
# ID: Sebagian orang hanya ingin cepat selesai: 3, 3, 3, 3, 3 dalam sepuluh detik. Tentukan aturan membuang
#     formulir sebelum kamu melihat hasilnya, dan tulis di Tugas Akhirmu berapa yang kamu buang dan mengapa.
#     Membuang jawaban karena kamu tidak menyukainya adalah kecurangan.
# ---------------------------------------------------------------------------
first = {}
for person, seconds in (("Ani", 50), ("Budi", 40), ("Ani", 9)):
    first.setdefault(person, seconds)  # only writes if the key is new / hanya menulis kalau key-nya baru
print(first, len(set([3, 3, 3])))                       # {'Ani': 50, 'Budi': 40} 1


# ---------------------------------------------------------------------------
# 6. Do the questions fit together? (Cronbach's alpha)
# EN: You can't measure "satisfaction" with one question, so you ask five and add them up. This only makes
#     sense if all five measure the same thing. Alpha is near 1 then. Many people want at least 0.7. A low or
#     even negative alpha often means that you forgot to turn a question around. zip(*rows) turns rows into
#     columns.
# ID: Kamu tidak bisa mengukur "kepuasan" dengan satu pertanyaan, jadi kamu bertanya lima dan menjumlahkannya.
#     Ini hanya masuk akal kalau kelimanya mengukur hal yang sama. Alpha-nya dekat 1 dalam kasus itu. Banyak
#     orang menginginkan minimal 0,7. Alpha yang rendah atau bahkan negatif sering berarti kamu lupa membalik
#     sebuah pertanyaan. zip(*rows) mengubah baris menjadi kolom.
# ---------------------------------------------------------------------------
rows = [[1, 2], [3, 3], [5, 4]]
print(list(zip(*rows)), statistics.variance([1, 3, 5]), statistics.variance([3, 6, 9]))  # [(1, 3, 5), (2, 3, 4)] 4 9


# ---------------------------------------------------------------------------
# 7. Two people, one label (Cohen's kappa)
# EN: Your model learns from labels that people made. If two people don't agree about them, no model can be
#     good. But 90 percent agreement can be nothing: if both say "not spam" nearly always, they agree by luck.
#     Kappa removes this luck. Above 0.6 is often called good, above 0.8 very good.
# ID: Modelmu belajar dari label yang dibuat orang. Kalau dua orang tidak setuju tentang label itu, tidak ada
#     model yang bisa bagus. Tapi 90 persen setuju bisa berarti nol: kalau keduanya hampir selalu berkata
#     "bukan spam", mereka setuju karena kebetulan. Kappa menghilangkan kebetulan ini. Di atas 0,6 sering
#     disebut baik, di atas 0,8 sangat baik.
# ---------------------------------------------------------------------------
luck = 0.95 * 0.95 + 0.05 * 0.05  # both say "no" 95 times out of 100 / keduanya berkata "tidak" 95 dari 100 kali
print("agree only by luck / setuju hanya karena kebetulan:", round(luck, 3))  # agree only by luck / setuju hanya karena kebetulan: 0.905


# ---------------------------------------------------------------------------
# 8. Many tests, one lucky hit
# EN: With p <= 0.05, one of 20 tests of nothing at all looks like a discovery. If you test 20 questions, the
#     chance of at least one false alarm is 64 percent. So make the limit stricter, and write down all tests
#     that you did, also the boring ones.
# ID: Dengan p <= 0,05, satu dari 20 uji terhadap hal yang sebenarnya tidak ada terlihat seperti penemuan.
#     Kalau kamu menguji 20 pertanyaan, peluang minimal satu alarm palsu adalah 64 persen. Jadi perketat
#     batasnya, dan tulis semua uji yang kamu lakukan, juga yang membosankan.
# ---------------------------------------------------------------------------
print(round(1 - 0.95 ** 20, 2))                         # 0.64
chances = [0.03, 0.001, 0.04]
print(sorted(range(3), key=lambda place: chances[place]))  # the positions, the smallest value first / posisinya, nilai terkecil dulu


# ---------------------------------------------------------------------------
# 9. The order of things (counterbalancing)
# EN: If everybody tests your app after the old one, they already know the task: your app wins without being
#     better. So half of them begin with yours. With more than two things, a table helps in which everything
#     is once at each position. Shifting by one, with % to begin again, makes such a table. But then B always
#     comes after A. Exercise 9 repairs this.
# ID: Kalau semua orang mencoba aplikasimu setelah yang lama, mereka sudah tahu tugasnya: aplikasimu menang
#     tanpa lebih baik. Jadi separuhnya mulai dengan milikmu. Dengan lebih dari dua hal, sebuah tabel
#     membantu, di mana semuanya muncul sekali di setiap posisi. Menggeser satu langkah, dengan % untuk mulai
#     dari awal lagi, membuat tabel seperti itu. Tapi kemudian B selalu datang setelah A. Soal 9
#     memperbaikinya.
# ---------------------------------------------------------------------------
for start in range(3):
    print(["ABC"[(start + step) % 3] for step in range(3)])
    # ['A', 'B', 'C']
    # ['B', 'C', 'A']
    # ['C', 'A', 'B']


# ---------------------------------------------------------------------------
# 10. Finding papers
# EN: Google Scholar gives you 40,000 results. Better: begin with two or three good papers. Look at what they
#     cite (backward) and who cites them (forward), read the abstracts, keep the ones that fit, and repeat
#     with the new ones. When nothing new appears, you probably know the field. This is a breadth-first search
#     (Topic 38).
# ID: Google Scholar memberimu 40.000 hasil. Lebih baik: mulai dengan dua atau tiga paper yang bagus. Lihat
#     apa yang mereka kutip (ke belakang) dan siapa yang mengutip mereka (ke depan), baca abstraknya, simpan
#     yang cocok, dan ulangi dengan yang baru. Kalau tidak ada lagi yang baru, kamu mungkin sudah mengenal
#     bidangnya. Ini adalah breadth-first search (Topik 38).
# ---------------------------------------------------------------------------
cites = {"b": ["a"], "c": ["a", "b"]}
cited_by = {}
for one, others in cites.items():
    for other in others:
        cited_by.setdefault(other, []).append(one)
print(cited_by)                                         # {'a': ['b', 'c'], 'b': ['c']}


# ---------------------------------------------------------------------------
# 11. The bibliography
# EN: Use a free program like Zotero or Mendeley for real work: it collects the papers and writes the list.
#     Exercise 8 shows what happens inside, with a short version of APA style. Every idea that isn't yours
#     needs a source, also if you say it in your own words, and also if an AI told you: look for the real
#     paper and read it. AI programs sometimes invent papers.
# ID: Untuk pekerjaan sungguhan, pakai program gratis seperti Zotero atau Mendeley: program itu mengumpulkan
#     paper dan menulis daftarnya. Soal 8 menunjukkan apa yang terjadi di dalamnya, dengan versi singkat gaya
#     APA. Setiap ide yang bukan milikmu butuh sumber, juga kalau kamu menulisnya dengan kata-katamu sendiri,
#     dan juga kalau AI yang memberitahumu: cari paper aslinya dan baca. Program AI kadang mengarang paper.
# ---------------------------------------------------------------------------
*others, last = "Siti Nur Aini".split()
print(last, others, " ".join(name[0] + "." for name in others))  # Aini ['Siti', 'Nur'] S. N.


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Collecting data first and looking for a question later.
#     - Asking only your class, and writing "Indonesian students think ...".
#     - Collecting names, phone numbers, and student numbers that you don't need. Personal data is protected
#       by law, and people must agree first.
#     - "Not significant" doesn't mean "no difference". Perhaps you asked too few people.
#     - Showing only the results that you like.
#     - Keeping the data on one laptop only.
# ID: - Mengumpulkan data dulu dan mencari pertanyaannya belakangan.
#     - Hanya bertanya di kelasmu, lalu menulis "Mahasiswa Indonesia berpendapat ...".
#     - Mengumpulkan nama, nomor telepon, dan NIM yang tidak kamu butuhkan. Data pribadi dilindungi
#       undang-undang, dan orang harus setuju dulu.
#     - "Tidak signifikan" bukan berarti "tidak ada perbedaan". Mungkin kamu bertanya kepada terlalu sedikit orang.
#     - Hanya menunjukkan hasil yang kamu suka.
#     - Menyimpan data hanya di satu laptop.
# ---------------------------------------------------------------------------
