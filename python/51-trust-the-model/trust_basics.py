"""
Topic 51 - Can You Trust This Model?
Topik 51 - Bisakah Model Ini Dipercaya?
=======================================
EN: Topics covered in this lesson file. Read it before trust_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum trust_exercises_unsolved.py.

    1. One number is not enough            | Satu angka tidak cukup
    2. Ranking: AUC                        | Urutan: AUC
    3. Honest chances                      | Peluang yang jujur
    4. Cutting numbers into parts          | Memotong angka menjadi bagian
    5. The price of a mistake              | Harga sebuah kesalahan
    6. What does the model look at?        | Apa yang dilihat model?
    7. Good for everybody?                 | Bagus untuk semua orang?
    8. The world changes                   | Dunia berubah
    9. "I don't know"                      | "Aku tidak tahu"
   10. "What can I do?"                    | "Apa yang bisa kulakukan?"
   11. Common mistakes                     | Kesalahan umum

Run this file:  python trust_basics.py
EN: You need Topic 21 (precision, recall, threshold). Topic 22 helps.
ID: Kamu butuh Topik 21 (precision, recall, threshold). Topik 22 membantu.
"""

import itertools

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# 1. One number is not enough
# EN: In Topic 22 you built a model and measured it. Before anybody uses it for real people, other questions
#     come: Is "80%" really 80%? What does it look at? Does it work for everybody? Will it still work next
#     year? You can answer all of them without opening the model: you only need the truth (labels) and what
#     the model said (chances).
# ID: Di Topik 22 kamu membuat model dan mengukurnya. Sebelum ada yang memakainya untuk orang sungguhan,
#     muncul pertanyaan lain: Apakah "80%" benar-benar 80%? Apa yang dilihatnya? Apakah ia bekerja untuk semua
#     orang? Apakah tahun depan masih bekerja? Semuanya bisa kamu jawab tanpa membuka modelnya: kamu hanya
#     butuh kenyataannya (labels) dan yang dikatakan model (chances).
# ---------------------------------------------------------------------------
labels = np.array([1, 0, 1, 0, 0])
chances = np.array([0.9, 0.7, 0.6, 0.2, 0.6])


# ---------------------------------------------------------------------------
# 2. Ranking: AUC
# EN: Take one student who failed and one who didn't. Does the model give the first one the higher chance? The
#     share of pairs where it does is the AUC: 1.0 is a perfect order, 0.5 is throwing dice. It doesn't need a
#     threshold, and it only judges the ORDER: if you halve all chances, it stays the same. To compare
#     everybody with everybody, make a column out of one array with [:, None]. NumPy then builds a table of
#     all pairs (broadcasting, Topic 14).
# ID: Ambil satu mahasiswa yang gagal dan satu yang tidak. Apakah model memberi yang pertama peluang lebih
#     tinggi? Proporsi pasangan yang benar adalah AUC: 1.0 berarti urutannya sempurna, 0.5 sama dengan
#     melempar dadu. AUC tidak butuh threshold, dan hanya menilai URUTAN: kalau semua peluang kamu bagi dua,
#     nilainya tetap. Untuk membandingkan semua dengan semua, ubah satu array menjadi kolom dengan [:, None].
#     NumPy lalu membuat tabel semua pasangan (broadcasting, Topik 14).
# ---------------------------------------------------------------------------
tall, small = np.array([180, 160]), np.array([150, 160, 170])
print((tall[:, None] - small).tolist())                 # [[30, 20, 10], [10, 0, -10]]
print((tall[:, None] > small).mean())                   # 0.6666666666666666


# ---------------------------------------------------------------------------
# 3. Honest chances
# EN: Two questions, two tools.
#         Brier score          average of (chance - label) squared. "90%" and wrong costs 0.81, "60%" and
#                              wrong only 0.36. Compare it with somebody who always says the average,
#                              otherwise the number tells you nothing.
#         calibration table    all rows with about 70%: how many of them really happened? If it is 40%, the
#                              model is too sure of itself.
#     A model can have a perfect order and still lie about its chances.
# ID: Dua pertanyaan, dua alat.
#         Brier score          rata-rata (peluang - label) kuadrat. "90%" dan salah berbiaya 0.81, "60%" dan
#                              salah hanya 0.36. Bandingkan dengan orang yang selalu menyebut rata-ratanya,
#                              kalau tidak, angkanya tidak berarti apa-apa.
#         tabel kalibrasi      semua baris dengan kira-kira 70%: berapa yang benar-benar terjadi? Kalau 40%,
#                              modelnya terlalu yakin.
#     Sebuah model bisa punya urutan sempurna dan tetap berbohong soal peluangnya.
# ---------------------------------------------------------------------------
print(((np.array([0.9, 0.6]) - np.array([0, 0])) ** 2).round(2).tolist())  # [0.81, 0.36]


# ---------------------------------------------------------------------------
# 4. Cutting numbers into parts
# EN: Parts of the same WIDTH: multiply and cut off the decimals. Only the largest value needs care: 1.0 * 4
#     is 4, but there are only the parts 0 to 3. Parts with the same NUMBER of values: use quantiles as
#     borders. np.searchsorted(borders, values, side="right") says how many borders are smaller or equal, and
#     this is the number of the part. np.bincount counts how often every number appears; minlength keeps empty
#     parts at the end.
# ID: Bagian dengan LEBAR yang sama: kalikan lalu buang desimalnya. Hanya nilai terbesar yang perlu perhatian:
#     1.0 * 4 adalah 4, padahal hanya ada bagian 0 sampai 3. Bagian dengan JUMLAH nilai yang sama: pakai
#     kuantil sebagai batas. np.searchsorted(borders, values, side="right") menyebut berapa batas yang lebih
#     kecil atau sama, dan itulah nomor bagiannya. np.bincount menghitung seberapa sering setiap angka muncul;
#     minlength mempertahankan bagian kosong di akhir.
# ---------------------------------------------------------------------------
print(np.minimum((np.array([0.1, 0.25, 0.8, 1.0]) * 4).astype(int), 3).tolist())  # [0, 1, 3, 3]
borders = np.quantile(np.array([1, 2, 3, 4, 50]), [0.5])
print(borders.tolist(), np.searchsorted(borders, [2, 3, 60], side="right").tolist())  # [3.0] [0, 1, 1]
print(np.bincount([0, 2, 2], minlength=5).tolist())     # [1, 0, 2, 0, 0]
grades = pd.DataFrame({"part": [0, 0, 1], "score": [50, 70, 90]})
print(grades.groupby("part").agg(average=("score", "mean"), count=("score", "size")).reset_index(drop=True).to_dict("list"))  # {'average': [60.0, 90.0], 'count': [2, 1]}


# ---------------------------------------------------------------------------
# 5. The price of a mistake
# EN: Why 0.5? A threshold is a decision about costs, not about mathematics. If a missed student costs five
#     times more than a talk that wasn't needed, the best threshold is far below 0.5. Write down the two
#     costs, try all thresholds, take the cheapest. ~flagged turns True and False around.
# ID: Kenapa 0.5? Threshold adalah keputusan soal biaya, bukan soal matematika. Kalau mahasiswa yang terlewat
#     berbiaya lima kali lipat dari obrolan yang tidak perlu, threshold terbaiknya jauh di bawah 0.5. Tulis
#     kedua biayanya, coba semua threshold, ambil yang termurah. ~flagged membalik True dan False.
# ---------------------------------------------------------------------------
for threshold in (0.5, 0.8):
    flagged = chances >= threshold
    print(threshold, "missed:", (labels[~flagged] == 1).sum(), "false alarms:", (labels[flagged] == 0).sum())
    # 0.5 missed: 0 false alarms: 2
    # 0.8 missed: 1 false alarms: 0


# ---------------------------------------------------------------------------
# 6. What does the model look at?
# EN: Shuffle one column. Its values are still realistic, but they belong to the wrong students. If the model
#     gets much worse, it needed this column. If nothing changes, it never looked at it. This works for every
#     kind of model. Use data the model hasn't seen, and repeat it, because every shuffle is different.
#     Careful: if two columns say almost the same, the model can use the other one, and both look unimportant.
#     And "important for the model" isn't "the cause". A Series with another index is matched by index, not by
#     position. So shuffle the bare values: .to_numpy().
# ID: Acak satu kolom. Nilainya tetap masuk akal, tapi milik mahasiswa yang salah. Kalau modelnya jauh
#     memburuk, ia membutuhkan kolom ini. Kalau tidak ada yang berubah, ia tidak pernah melihatnya. Cara ini
#     bekerja untuk semua jenis model. Pakai data yang belum dilihat model, dan ulangi, karena setiap
#     pengacakan berbeda. Hati-hati: kalau dua kolom isinya hampir sama, model bisa memakai yang lain, dan
#     keduanya terlihat tidak penting. Dan "penting untuk model" bukan berarti "penyebabnya". Series dengan
#     index lain dicocokkan berdasarkan index, bukan posisi. Jadi acak nilainya saja: .to_numpy().
# ---------------------------------------------------------------------------
table = pd.DataFrame({"hours": [1, 2, 3], "shoe": [40, 41, 42]}, index=[7, 8, 9])
broken = table.copy()
broken["hours"] = np.random.default_rng(3).permutation(table["hours"].to_numpy())
print(sorted(broken["hours"]) == [1, 2, 3], broken["shoe"].equals(table["shoe"]))  # True True


# ---------------------------------------------------------------------------
# 7. Good for everybody?
# EN: 90% right can mean 95% for the large group and 50% for the small one. So calculate the same numbers for
#     every group. "found" (recall) says who gets help, "alarm" says who is suspected without a reason. If
#     they differ, look for the cause: too few examples? A missing column? Leaving out the group column
#     doesn't solve it, because other columns often give the group away. Small groups give shaky numbers, so
#     always show the count.
# ID: 90% benar bisa berarti 95% untuk kelompok besar dan 50% untuk kelompok kecil. Jadi hitung angka yang
#     sama untuk setiap kelompok. "found" (recall) menyebut siapa yang mendapat bantuan, "alarm" menyebut
#     siapa yang dicurigai tanpa alasan. Kalau berbeda, cari penyebabnya: contohnya terlalu sedikit? Ada kolom
#     yang kurang? Membuang kolom kelompoknya tidak menyelesaikan masalah, karena kolom lain sering
#     membocorkannya. Kelompok kecil memberi angka yang goyah, jadi selalu tampilkan jumlahnya.
# ---------------------------------------------------------------------------
group = np.array(["day", "night", "day", "night", "night"])
flagged = chances >= 0.65
for name in ("day", "night"):
    print(name, flagged[group == name].mean().round(2))
    # day 0.5
    # night 0.33
rows = {"day": {"count": 2, "found": 0.5}, "night": {"count": 3, "found": np.nan}}
print(pd.DataFrame.from_dict(rows, orient="index").index.tolist())  # ['day', 'night']


# ---------------------------------------------------------------------------
# 8. The world changes
# EN: A model learned from last year's students. If this year's are different (new exam, new rules), its
#     answers get worse, and no error message tells you. You often don't know the new labels yet, but you can
#     compare the inputs: which share of the old and of the new values is in every part? The PSI adds up the
#     differences. It is 0 for the same shares. Empty parts would give log(0), so very small shares are lifted
#     to 0.001.
# ID: Model belajar dari mahasiswa tahun lalu. Kalau tahun ini berbeda (ujian baru, aturan baru), jawabannya
#     memburuk, dan tidak ada pesan error yang memberitahumu. Label barunya sering belum ada, tapi kamu bisa
#     membandingkan input-nya: berapa proporsi nilai lama dan nilai baru di setiap bagian? PSI menjumlahkan
#     perbedaannya. Nilainya 0 kalau proporsinya sama. Bagian kosong akan menghasilkan log(0), jadi proporsi
#     yang sangat kecil dinaikkan menjadi 0.001.
# ---------------------------------------------------------------------------
old, new = np.array([0.5, 0.5]), np.array([0.8, 0.2])
print(((new - old) * np.log(new / old)).sum().round(3))  # 0.416


# ---------------------------------------------------------------------------
# 9. "I don't know"
# EN: Ask a model about a student who studies 90 hours a week, and it answers calmly. It has never seen
#     anything like this, but it doesn't tell you. So check first: is every value inside of what the history
#     knows? between() and isin() both say False for a missing value, which is exactly what we need here.
# ID: Tanya model tentang mahasiswa yang belajar 90 jam per minggu, dan ia menjawab dengan tenang. Ia belum
#     pernah melihat yang seperti ini, tapi tidak memberitahumu. Jadi periksa dulu: apakah setiap nilai ada di
#     dalam yang dikenal riwayatnya? between() dan isin() sama-sama memberi False untuk nilai kosong, persis
#     yang kita butuhkan di sini.
# ---------------------------------------------------------------------------
print(pd.Series([5, 90, np.nan]).between(0, 40).tolist())  # [True, False, False]
print(pd.Series(["Math", "Law", None]).isin(["Math", "Data"]).tolist())  # [True, False, False]
print(pd.api.types.is_numeric_dtype(pd.Series([1.5, 2])), pd.api.types.is_numeric_dtype(pd.Series(["a"])))  # True False


# ---------------------------------------------------------------------------
# 10. "What can I do?"
# EN: "Your risk is 80%" helps nobody. "With 8 hours instead of 5 it would be 30%" does. Try the possible
#     changes: first one column alone, then two together, and so on. The first size that works is the
#     smallest. combinations chooses the columns, product one value for each. Only offer what a person can
#     really change, and remember that the model describes what usually goes together. It doesn't promise that
#     the change will work.
# ID: "Risikomu 80%" tidak membantu siapa pun. "Dengan 8 jam, bukan 5, risikonya jadi 30%" membantu. Coba
#     perubahan yang mungkin: satu kolom dulu, lalu dua bersama, dan seterusnya. Ukuran pertama yang berhasil
#     adalah yang terkecil. combinations memilih kolomnya, product memilih satu nilai untuk masing-masing.
#     Tawarkan hanya yang benar-benar bisa diubah seseorang, dan ingat bahwa model menggambarkan apa yang
#     biasanya terjadi bersama. Ia tidak menjanjikan bahwa perubahannya akan berhasil.
# ---------------------------------------------------------------------------
print(list(itertools.combinations(["hours", "sleep", "tasks"], 2)))  # [('hours', 'sleep'), ('hours', 'tasks'), ('sleep', 'tasks')]
print(list(itertools.product([6, 8], [7])))             # [(6, 7), (8, 7)]
print({**{"hours": 5, "sleep": 6}, **{"hours": 8}})     # {'hours': 8, 'sleep': 6}


# ---------------------------------------------------------------------------
# 11. Common mistakes
# EN: - Measuring on rows the model learned from. Then every table here looks wonderful.
#     - Repairing chances with 30 rows. The parts are nearly empty, and it gets worse. Compare the Brier score
#       before and after, on new rows.
#     - Reading importance as "this causes that".
#     - Reporting a group with 4 people as "100% found".
#     - Choosing the threshold on the test data. Choose it on other rows, then test once.
# ID: - Mengukur dengan baris yang dipakai model untuk belajar. Semua tabel di sini akan terlihat indah.
#     - Memperbaiki peluang dengan 30 baris. Bagiannya hampir kosong, dan hasilnya memburuk. Bandingkan Brier
#       score sebelum dan sesudah, dengan baris baru.
#     - Membaca importance sebagai "ini menyebabkan itu".
#     - Melaporkan kelompok berisi 4 orang sebagai "100% ditemukan".
#     - Memilih threshold dengan data ujian. Pilih dengan baris lain, lalu uji satu kali.
# ---------------------------------------------------------------------------
