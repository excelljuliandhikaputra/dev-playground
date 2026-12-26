"""
Topic 46 - Chance and Tests
Topik 46 - Peluang dan Pengujian
================================
EN: Topics covered in this lesson file. Read it before chance_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum chance_exercises_unsolved.py.

    1. Luck looks like skill               | Keberuntungan terlihat seperti keahlian
    2. Calculate it                        | Menghitungnya
    3. Turn the question around            | Membalik pertanyaannya
    4. Learning step by step               | Belajar sedikit demi sedikit
    5. Try it instead                      | Coba saja
    6. How sure is a number?               | Seberapa pasti sebuah angka?
    7. Real or luck?                       | Nyata atau kebetulan?
    8. Enough data?                        | Cukupkah datanya?
    9. Three traps                         | Tiga jebakan
   10. Testing while earning               | Menguji sambil mendapat hasil
   11. Common mistakes                     | Kesalahan umum

Run this file:  python chance_basics.py
EN: Needs NumPy and pandas. You need Topic 14 (NumPy) and Topic 17 (statistics).
ID: Butuh NumPy dan pandas. Kamu butuh Topik 14 (NumPy) dan Topik 17 (statistika).
"""

import math

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# 1. Luck looks like skill
# EN: 200 students each guess 10 coin flips. The best one gets this many right. A talent? No: with 200 people,
#     somebody is always lucky. The same happens with models, apps and medicines. This topic gives you the
#     tools to tell luck from a real effect.
# ID: 200 mahasiswa masing-masing menebak 10 lemparan koin. Yang terbaik benar sebanyak ini. Berbakat? Tidak:
#     dari 200 orang, selalu ada yang beruntung. Hal yang sama terjadi pada model, aplikasi, dan obat. Topik
#     ini memberi alat untuk membedakan keberuntungan dari efek yang nyata.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(1)
print(rng.binomial(10, 0.5, 200).max(), "of 10")        # 10 of 10


# ---------------------------------------------------------------------------
# 2. Calculate it
# EN: Exactly 2 heads in 4 flips: math.comb(4, 2) says in how many ways the 2 heads can be placed (6). Every
#     way has the chance 0.5 ** 2 for the heads, and (1 - 0.5) ** 2 for the others. For "at least", add up all
#     cases that count. rng.binomial(n, p) plays the same game: it returns how many of n tries worked.
# ID: Tepat 2 gambar dalam 4 lemparan: math.comb(4, 2) memberi tahu ada berapa cara menempatkan 2 gambar itu
#     (6). Setiap cara punya peluang 0.5 ** 2 untuk gambarnya, dan (1 - 0.5) ** 2 untuk sisanya. Untuk
#     "minimal", jumlahkan semua kasus yang termasuk. rng.binomial(n, p) memainkan permainan yang sama: ia
#     mengembalikan berapa dari n percobaan yang berhasil.
# ---------------------------------------------------------------------------
print(math.comb(4, 2), math.comb(4, 2) * 0.5 ** 2 * (1 - 0.5) ** 2)  # 6 0.375
print([math.comb(4, heads) * 0.5 ** 4 for heads in range(5)])  # [0.0625, 0.25, 0.375, 0.25, 0.0625]


# ---------------------------------------------------------------------------
# 3. Turn the question around
# EN: A message contains the word "winner". 80% of all spam does, and only 2% of normal messages. But only 10%
#     of your messages are spam. How likely is spam now? Don't use a formula first, count 1000 messages:
#         100 spam        80 of them with "winner"
#         900 normal      18 of them with "winner"
#         so 98 messages with the word, and 80 of these are spam
#     "80% of spam has this word" and "82% of messages with this word are spam" are two different sentences!
#     With rarer things, the two numbers
#     are miles apart. This is the rule of Bayes.
# ID: Sebuah pesan berisi kata "winner". 80% dari semua spam memilikinya, dan hanya 2% dari pesan biasa. Tapi
#     hanya 10% pesanmu yang spam. Sekarang seberapa mungkin ini spam? Jangan mulai dari rumus, hitung 1000
#     pesan:
#         100 spam        80 di antaranya berisi "winner"
#         900 biasa       18 di antaranya berisi "winner"
#         jadi ada 98 pesan dengan kata itu, dan 80 di antaranya spam
#     "80% spam punya kata ini" dan "82% pesan dengan kata ini adalah spam" adalah dua kalimat yang berbeda!
#     Untuk hal yang lebih langka, kedua
#     angkanya sangat berjauhan. Inilah aturan Bayes.
# ---------------------------------------------------------------------------
spam, normal = 0.10 * 0.80, 0.90 * 0.02
print(round(spam, 3), round(normal, 3), round(spam / (spam + normal), 3))  # 0.08 0.018 0.816


# ---------------------------------------------------------------------------
# 4. Learning step by step
# EN: The same with several explanations. A friend has one of three dice in the bag: with 4, 6 or 20 sides.
#     You hear: "I threw a 5." The die with 4 sides can't do that. Multiply every belief by how likely the
#     news was, then divide by the total, so that it adds up to 1 again. With the next throw, the new beliefs
#     are the old ones.
# ID: Sama, dengan beberapa penjelasan. Seorang teman punya salah satu dari tiga dadu di tasnya: dengan 4, 6,
#     atau 20 sisi. Kamu mendengar: "Aku dapat 5." Dadu 4 sisi tidak bisa menghasilkannya. Kalikan setiap
#     keyakinan dengan seberapa mungkin kabar itu, lalu bagi dengan totalnya, supaya jumlahnya 1 lagi. Untuk
#     lemparan berikutnya, keyakinan yang baru menjadi yang lama.
# ---------------------------------------------------------------------------
belief = np.array([1 / 3, 1 / 3, 1 / 3])
for news in ([0, 1 / 6, 1 / 20], [1 / 4, 1 / 6, 1 / 20]):
    belief = belief * np.array(news)
    belief = belief / belief.sum()
    print(belief.round(3))
    # [0.    0.769 0.231]
    # [0.    0.917 0.083]


# ---------------------------------------------------------------------------
# 5. Try it instead
# EN: Many questions are hard to calculate, but easy to play. How often do 3 dice show three different
#     numbers? Play it many times and count. A set drops doubles, so its length tells you how many different
#     values there are. More tries, more exact: 4 times as many tries halve the usual error.
# ID: Banyak pertanyaan sulit dihitung, tapi mudah dimainkan. Seberapa sering 3 dadu menunjukkan tiga angka
#     berbeda? Mainkan berkali-kali, lalu hitung. Set membuang yang kembar, jadi panjangnya memberi tahu ada
#     berapa nilai berbeda. Makin banyak percobaan, makin tepat: percobaan 4 kali lebih banyak membuat error
#     biasanya menjadi separuh.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(2)
for tries in (100, 10000):
    different = 0
    for _ in range(tries):
        different += len(set(rng.integers(1, 7, 3).tolist())) == 3
    print(tries, different / tries, "truth / sebenarnya", round(6 * 5 * 4 / 6 ** 3, 3))
    # 100 0.51 truth / sebenarnya 0.556
    # 10000 0.5463 truth / sebenarnya 0.556


# ---------------------------------------------------------------------------
# 6. How sure is a number?
# EN: You asked 9 students how long they slept. The median is 6.5 hours. With 9 others it would be a little
#     different, but how much? You can't ask more people, so you use the ones you have: draw 9 values from
#     your list, with repetition, and take the median. Do that a few thousand times. The middle 95% show how
#     much the number wobbles. This is the bootstrap. It works for almost every number: average, median, or
#     the accuracy of a model.
# ID: Kamu bertanya kepada 9 mahasiswa berapa lama mereka tidur. Mediannya 6,5 jam. Dengan 9 orang lain
#     hasilnya akan sedikit berbeda, tapi seberapa? Kamu tidak bisa bertanya ke lebih banyak orang, jadi pakai
#     yang ada: ambil 9 nilai dari list-mu, dengan pengulangan, lalu hitung mediannya. Lakukan beberapa ribu
#     kali. 95% bagian tengahnya menunjukkan seberapa goyah angka itu. Inilah bootstrap. Ia berlaku untuk
#     hampir semua angka: rata-rata, median, atau akurasi sebuah model.
# ---------------------------------------------------------------------------
sleep = [5, 5.5, 6, 6, 6.5, 7, 7, 8, 8.5]
rng = np.random.default_rng(3)
print(rng.choice(sleep, 9))                             # [8.  5.  5.5 6.  5.5 8.  8.  7.  5. ]
medians = [np.median(rng.choice(sleep, 9)) for _ in range(3000)]
print(np.median(sleep), np.percentile(medians, [2.5, 97.5]))  # 6.5 [5.5 8. ]


# ---------------------------------------------------------------------------
# 7. Real or luck?
# EN: Group A learned with music, group B without. A is faster by 3.5 minutes. Suppose music does nothing.
#     Then the labels A and B are just stickers, and I may shuffle them. How often does shuffling alone give a
#     distance of 3.5 or more? If that is rare (usually: below 0.05), "only luck" is a bad explanation. This
#     share is the p-value.
#     It is NOT the chance that music works, and it does not tell you whether the effect is big enough to matter.
#     Here it is just above 0.05: with 4 people per group, even 3.5 minutes can still be luck.
# ID: Kelompok A belajar dengan musik, kelompok B tanpa musik. A lebih cepat 3,5 menit. Misalkan musik tidak
#     berpengaruh. Maka label A dan B hanyalah stiker, dan boleh kukocok. Seberapa sering mengocok saja
#     memberi jarak 3,5 atau lebih? Kalau jarang (biasanya: di bawah 0.05), "hanya kebetulan" adalah
#     penjelasan yang buruk. Proporsi ini disebut p-value.
#     Ini BUKAN peluang bahwa musik berpengaruh, dan tidak memberi tahu apakah pengaruhnya cukup besar untuk berarti.
#     Di sini nilainya sedikit di atas 0.05: dengan 4 orang per kelompok, 3,5 menit pun masih bisa kebetulan.
# ---------------------------------------------------------------------------
music, silence = np.array([18, 20, 17, 22]), np.array([23, 21, 24, 23])
rng = np.random.default_rng(4)
everyone = np.concatenate([music, silence])
print(silence.mean() - music.mean(), rng.permutation(everyone))  # 3.5 [20 17 18 23 23 21 22 24]
distances = []
for _ in range(3000):
    mixed = rng.permutation(everyone)
    distances.append(abs(mixed[:4].mean() - mixed[4:].mean()))
print(round(float(np.mean(np.array(distances) >= 3.5)), 2))  # 0.06


# ---------------------------------------------------------------------------
# 8. Enough data?
# EN: "No difference found" can mean: there is none. Or: you had too few people to see it. Find out before you
#     begin: invent a truth, play the experiment many times, and count how often your test notices the
#     difference. The rule in Exercise 7 is a fast version of section 7 for clicks: a difference is called
#     real if it is larger than 1.96 times its usual error. The usual error gets smaller with the square root
#     of n: half the error needs 4 times as many visitors.
# ID: "Tidak ada perbedaan" bisa berarti: memang tidak ada. Atau: orangnya terlalu sedikit untuk melihatnya.
#     Cari tahu sebelum mulai: karang sebuah kebenaran, mainkan eksperimennya berkali-kali, lalu hitung
#     seberapa sering ujimu menemukan perbedaannya. Aturan di Soal 7 adalah versi cepat dari bagian 7 untuk
#     klik: perbedaan disebut nyata kalau lebih besar dari 1.96 kali error biasanya. Error biasanya mengecil
#     dengan akar n: error separuh butuh pengunjung 4 kali lebih banyak.
# ---------------------------------------------------------------------------
for n in (100, 400, 1600):
    print(n, round(math.sqrt(0.1 * 0.9 * 2 / n), 4))
    # 100 0.0424
    # 400 0.0212
    # 1600 0.0106


# ---------------------------------------------------------------------------
# 9. Three traps
# EN: - Peeking: looking again and again, and stopping as soon as it looks good. Every look is a new chance to
#     be fooled. (Exercise 9)
#     - Many tests: 20 useless changes, each tested with the 5% rule. The chance that at least one "works" is
#       the first number below.
#     - Mixed groups: the second output. Poster A is better for new visitors AND for regulars, but in total B
#       looks better, because B was shown mostly to regulars, who click more anyway. This is Simpson's
#       paradox. Always ask: are the groups comparable? The best protection is to let chance decide who sees
#       what.
# ID: - Mengintip: memeriksa berulang-ulang, dan berhenti begitu hasilnya bagus. Setiap kali memeriksa adalah
#     kesempatan baru untuk tertipu. (Soal 9)
#     - Banyak uji: 20 perubahan yang tidak berguna, masing-masing diuji dengan aturan 5%. Peluang minimal
#       satu "berhasil" adalah angka pertama di bawah.
#     - Kelompok tercampur: output kedua. Poster A lebih baik untuk pengunjung baru DAN untuk pelanggan, tapi
#       secara total B tampak lebih baik, karena B lebih banyak ditampilkan ke pelanggan, yang memang lebih
#       sering mengeklik. Inilah paradoks Simpson. Selalu tanyakan: apakah kelompoknya sebanding? Perlindungan
#       terbaik adalah membiarkan undian menentukan siapa melihat apa.
# ---------------------------------------------------------------------------
print(round(1 - 0.95 ** 20, 2))                         # 0.64
seen = pd.DataFrame({"poster": ["A", "A", "B", "B"], "visitor": ["new", "regular", "new", "regular"], "shown": [800, 200, 200, 800], "clicks": [80, 80, 16, 280]})
seen["rate"] = seen["clicks"] / seen["shown"]
print(seen)
#   poster  visitor  shown  clicks  rate
# 0      A      new    800      80  0.10
# 1      A  regular    200      80  0.40
# 2      B      new    200      16  0.08
# 3      B  regular    800     280  0.35
total = seen.groupby("poster")[["shown", "clicks"]].sum()
print((total["clicks"] / total["shown"]).to_dict())     # {'A': 0.16, 'B': 0.296}


# ---------------------------------------------------------------------------
# 10. Testing while earning
# EN: A normal test shows the bad poster to half of the visitors until the end. Thompson sampling learns on
#     the way. For every poster it has a picture of what the click rate could be: rng.beta(1 + clicks, 1 + no
#     clicks) draws one possible rate from it. With little data the draws are far apart, so the poster still
#     gets its chances. With much data they are close to the real rate. Show the poster with the highest draw.
# ID: Uji biasa menampilkan poster yang buruk ke separuh pengunjung sampai akhir. Thompson sampling belajar di
#     jalan. Untuk setiap poster ia punya gambaran seperti apa click rate-nya: rng.beta(1 + klik, 1 + tanpa
#     klik) mengambil satu kemungkinan darinya. Dengan sedikit data, hasilnya berjauhan, jadi posternya masih
#     mendapat kesempatan. Dengan banyak data, hasilnya dekat dengan nilai sebenarnya. Tampilkan poster dengan
#     angka tertinggi.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(6)
print("1 of 4    ", rng.beta(1 + 1, 1 + 3, 5).round(2))  # 1 of 4     [0.85 0.08 0.39 0.46 0.13]
print("100 of 400", rng.beta(1 + 100, 1 + 300, 5).round(2))  # 100 of 400 [0.26 0.27 0.24 0.25 0.27]


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Mixing up "how often does the alarm ring for a virus" and "how often is it a virus when the alarm rings".
#     - Forgetting how rare something is. Even a good test for a rare thing gives mostly false alarms.
#     - Drawing the bootstrap sample WITHOUT repetition: then it is always the same list, only in another order.
#     - Reading "p = 0.03" as "97% sure that it works".
#     - Changing the plan after looking at the data. First write down: what do I test, with how many people,
#       when do I stop?
# ID: - Tertukar antara "seberapa sering alarm berbunyi untuk virus" dan "seberapa sering itu virus saat alarm
#     berbunyi".
#     - Lupa seberapa langka sesuatu. Uji yang bagus untuk hal yang langka pun kebanyakan memberi alarm palsu.
#     - Mengambil sampel bootstrap TANPA pengulangan: hasilnya selalu list yang sama, hanya urutannya berbeda.
#     - Membaca "p = 0.03" sebagai "97% yakin ini berhasil".
#     - Mengubah rencana setelah melihat data. Tulis dulu: apa yang kuuji, dengan berapa orang, kapan aku berhenti?
# ---------------------------------------------------------------------------
