"""
Topic 26 - Text Classification
Topik 26 - Klasifikasi Teks
==============================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. A model can't read                  | Model tidak bisa membaca
    2. Cleaning and splitting: tokens      | Membersihkan dan memecah: token
    3. Bag of words by hand                | Bag of words manual
    4. CountVectorizer                     | CountVectorizer
    5. TF-IDF: rare words say more         | TF-IDF: kata langka lebih bermakna
    6. Naive Bayes                         | Naive Bayes
    7. A spam filter in one pipeline       | Filter spam dalam satu pipeline
    8. Read the mistakes                   | Baca kesalahannya
    9. Which words matter?                 | Kata mana yang berpengaruh?
   10. Pairs of words (n-grams)            | Pasangan kata (n-gram)
   11. Searching by similarity             | Mencari berdasarkan kemiripan
   12. Common mistakes                     | Kesalahan umum

Run this file:  python text_basics.py
EN: Needs scikit-learn and pandas.
ID: Butuh scikit-learn dan pandas.
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. A model can't read
# EN: Models only take numbers, so we must turn every text into a row of numbers. How we do that
#     decides what the model can learn. Our data: 400 made-up chat messages, spam or normal.
# ID: Model hanya menerima angka, jadi setiap teks harus kita ubah menjadi satu baris angka. Cara
#     mengubahnya menentukan apa yang bisa dipelajari model. Data kita: 400 pesan chat rekaan,
#     spam atau normal.
# ---------------------------------------------------------------------------
messages = pd.read_csv(HERE / "messages.csv")
print(messages["label"].value_counts().to_dict())       # {'normal': 260, 'spam': 140}
for text in messages["text"].head(3):
    print(text)
    # Kuota gratis untuk mahasiswa! Klaim dalam 24 jam link di bawah
    # Mau paket liburan? Isi data Anda nomor dan menangkan hadiahnya!
    # Rapat himpunan besok kantin


# ---------------------------------------------------------------------------
# 2. Cleaning and splitting: tokens
# EN: "GRATIS!", "gratis" and "Gratis," are the same word for us, but three different texts for
#     Python. So: lower case, replace punctuation by spaces, split. The pieces are called TOKENS.
#     character.isalnum() is True for a letter or a digit.
# ID: "GRATIS!", "gratis", dan "Gratis," adalah kata yang sama bagi kita, tapi tiga teks berbeda
#     bagi Python. Jadi: huruf kecil, ganti tanda baca dengan spasi, pecah. Potongannya disebut
#     TOKEN. character.isalnum() bernilai True untuk huruf atau angka.
# ---------------------------------------------------------------------------
text = "GRATIS! Klik sekarang, gratis..."
clean = "".join(character if character.isalnum() else " " for character in text.lower())
print(clean.split())                                    # ['gratis', 'klik', 'sekarang', 'gratis']


# ---------------------------------------------------------------------------
# 3. Bag of words by hand
# EN: 1. collect all words of all texts: the VOCABULARY
#     2. count for every text how often each word of the vocabulary occurs
#     The ORDER of the words is lost, like words thrown into a bag. Surprisingly often that is
#     good enough.
# ID: 1. kumpulkan semua kata dari semua teks: VOCABULARY
#     2. hitung untuk setiap teks, berapa kali setiap kata di vocabulary muncul
#     URUTAN katanya hilang, seperti kata-kata yang dimasukkan ke tas. Ternyata itu sering sudah
#     cukup.
# ---------------------------------------------------------------------------
texts = ["klik klik gratis", "tugas kalkulus", "klik tugas"]
vocabulary = sorted({word for line in texts for word in line.split()})
print(vocabulary)                                       # ['gratis', 'kalkulus', 'klik', 'tugas']
print([[line.split().count(word) for word in vocabulary] for line in texts])  # [[1, 0, 2, 0], [0, 1, 0, 1], [0, 0, 1, 1]]


# ---------------------------------------------------------------------------
# 4. CountVectorizer
# EN: scikit-learn does step 2 and 3 for you. fit() learns the vocabulary, transform() counts. The
#     result is a SPARSE matrix: it only stores the numbers that are not 0, because almost
#     everything is 0. .toarray() makes it a normal array (only for small data).
#     A word that was not in the training texts is ignored.
# ID: scikit-learn mengerjakan langkah 2 dan 3 untukmu. fit() mempelajari vocabulary, transform()
#     menghitung. Hasilnya matriks SPARSE: hanya menyimpan angka yang bukan 0, karena hampir
#     semuanya 0. .toarray() mengubahnya menjadi array biasa (hanya untuk data kecil).
#     Kata yang tidak ada di teks training diabaikan.
# ---------------------------------------------------------------------------
vectorizer = CountVectorizer()
table = vectorizer.fit_transform(texts)
print(vectorizer.get_feature_names_out().tolist())      # ['gratis', 'kalkulus', 'klik', 'tugas']
print(table.toarray().tolist())                         # [[1, 0, 2, 0], [0, 1, 0, 1], [0, 0, 1, 1]]
print(vectorizer.transform(["klik kuis kuis"]).toarray().tolist())  # [[0, 0, 1, 0]]


# ---------------------------------------------------------------------------
# 5. TF-IDF: rare words say more
# EN: "di" occurs in many messages and says little. "pinjaman" is rare and says a lot. TF-IDF
#     multiplies the count by a weight that is high for rare words. Then every row is scaled to
#     length 1, so a long message doesn't automatically get bigger numbers.
# ID: "di" muncul di banyak pesan dan tidak banyak bermakna. "pinjaman" langka dan sangat bermakna.
#     TF-IDF mengalikan jumlah kata dengan bobot yang tinggi untuk kata langka. Lalu setiap baris
#     diskalakan ke panjang 1, supaya pesan panjang tidak otomatis mendapat angka lebih besar.
# ---------------------------------------------------------------------------
tfidf = TfidfVectorizer()
weights = tfidf.fit_transform(["di kantin", "di lab", "pinjaman di kantin"]).toarray()
print(tfidf.get_feature_names_out().tolist())           # ['di', 'kantin', 'lab', 'pinjaman']
print(weights[2].round(2).tolist())                     # [0.43, 0.55, 0.0, 0.72]


# ---------------------------------------------------------------------------
# 6. Naive Bayes
# EN: The idea: count how often every word occurs in spam and in normal messages. For a new message,
#     multiply the chances of all its words, for both classes, and take the bigger one. "Naive"
#     because it pretends that words don't influence each other. Very fast, and a strong baseline
#     for text.
# ID: Idenya: hitung seberapa sering setiap kata muncul di spam dan di pesan normal. Untuk pesan
#     baru, kalikan peluang semua katanya untuk kedua kelas, lalu ambil yang lebih besar. Disebut
#     "naive" karena berpura-pura kata-kata tidak saling memengaruhi. Sangat cepat, dan menjadi
#     baseline yang kuat untuk teks.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 7. A spam filter in one pipeline
# EN: The vectorizer must learn its vocabulary from the TRAINING texts only, so it belongs in the
#     pipeline. The input is a Series of texts, not a table.
# ID: Vectorizer harus mempelajari vocabulary dari teks TRAINING saja, jadi tempatnya di dalam
#     pipeline. Input-nya Series berisi teks, bukan tabel.
# ---------------------------------------------------------------------------
y = (messages["label"] == "spam").astype(int)
X_train, X_test, y_train, y_test = train_test_split(messages["text"], y, test_size=0.25, random_state=3, stratify=y)
model = make_pipeline(TfidfVectorizer(), MultinomialNB())
model.fit(X_train, y_train)
prediction = model.predict(X_test)
print(confusion_matrix(y_test, prediction).tolist())    # [[65, 0], [3, 32]]
print(round(precision_score(y_test, prediction), 2), round(recall_score(y_test, prediction), 2))  # 1.0 0.91
print(model.predict(["Klaim hadiah gratis sekarang", "Besok kuis kalkulus"]).tolist())  # [1, 0]


# ---------------------------------------------------------------------------
# 8. Read the mistakes
# EN: Numbers tell you HOW OFTEN the model is wrong, reading tells you WHY. Always do both.
# ID: Angka memberi tahu SEBERAPA SERING model salah, membaca memberi tahu KENAPA. Selalu lakukan
#     keduanya.
# ---------------------------------------------------------------------------
wrong = X_test[prediction != y_test]
for text in wrong.head(3):
    print(text)
    # dimas, ini admin kampus. kode otp kamu jam supaya akun tidak hangus
    # Eka, ini admin kampus. OTP kamu sekarang supaya tidak
    # algoritma numpuk? serahkan ke kami, bayar setelah selesai


# ---------------------------------------------------------------------------
# 9. Which words matter?
# EN: feature_log_prob_ holds, per class, the logarithm of the chance of every word. The difference
#     between the two rows says how strongly a word points to spam.
# ID: feature_log_prob_ berisi, per kelas, logaritma dari peluang setiap kata. Selisih kedua
#     barisnya menunjukkan seberapa kuat sebuah kata mengarah ke spam.
# ---------------------------------------------------------------------------
words = model[0].get_feature_names_out()
difference = model[-1].feature_log_prob_[1] - model[-1].feature_log_prob_[0]
order = np.argsort(difference)
print("spam:  ", words[order[::-1][:5]].tolist())       # spam:   ['anda', 'juta', 'tanpa', 'biaya', 'sekarang']
print("normal:", words[order[:5]].tolist())             # normal: ['sudah', 'siang', 'pinjam', 'kelas', 'makan']


# ---------------------------------------------------------------------------
# 10. Pairs of words (n-grams)
# EN: "tidak bagus" is not "bagus". With ngram_range=(1, 2) the vectorizer also counts pairs of
#     neighbours, so a bit of the order comes back. More columns, not always a better score: compare.
# ID: "tidak bagus" bukan "bagus". Dengan ngram_range=(1, 2), vectorizer juga menghitung pasangan
#     kata yang bersebelahan, jadi sebagian urutannya kembali. Kolomnya lebih banyak, skornya belum
#     tentu lebih baik: bandingkan.
# ---------------------------------------------------------------------------
pairs = CountVectorizer(ngram_range=(1, 2)).fit(["tidak bagus"])
print(pairs.get_feature_names_out().tolist())           # ['bagus', 'tidak', 'tidak bagus']
for name, size in (("words", (1, 1)), ("words + pairs", (1, 2))):
    candidate = make_pipeline(TfidfVectorizer(ngram_range=size), MultinomialNB())
    print(name, round(cross_val_score(candidate, X_train, y_train, cv=5, scoring="f1").mean(), 3))
    # words 0.951
    # words + pairs 0.98


# ---------------------------------------------------------------------------
# 11. Searching by similarity
# EN: Two texts with the same words have rows that point in the same direction. The COSINE of the
#     angle measures that: 1 = same direction, 0 = no word in common.
#         cosine = (a @ b) / (length of a * length of b)
#     Search engines and AI assistants that "look things up" use this idea, with smarter numbers
#     (embeddings) than TF-IDF.
# ID: Dua teks dengan kata yang sama memiliki baris yang menunjuk ke arah yang sama. COSINUS dari
#     sudutnya mengukur itu: 1 = arah sama, 0 = tidak ada kata yang sama (rumus di atas).
#     Mesin pencari dan asisten AI yang "mencari informasi" memakai ide ini, dengan angka yang lebih
#     pintar (embedding) daripada TF-IDF.
# ---------------------------------------------------------------------------
notes = ["jadwal ujian kalkulus", "cara instal python", "ujian python minggu depan"]
finder = TfidfVectorizer()
note_table = finder.fit_transform(notes)
scores = cosine_similarity(finder.transform(["ujian python"]), note_table)[0]
print(scores.round(2).tolist())                         # [0.33, 0.33, 0.61]


# ---------------------------------------------------------------------------
# 12. Common mistakes / Kesalahan umum
#
# fit_transform() on the test texts       -> a new vocabulary, the columns don't match any more.
#                                            vocabulary baru, kolomnya tidak cocok lagi.
# model.predict("one text")               -> error: give a LIST of texts, ["one text"].
#                                            error: berikan LIST teks, ["satu teks"].
# table.toarray() on big data             -> your memory is full. / memori penuh.
# only looking at accuracy                -> most messages are normal, so look at precision, recall.
#                                            kebanyakan pesan normal, jadi lihat precision, recall.
# believing 99% on made-up data           -> real messages are messier; test on real ones.
#                                            pesan sungguhan lebih berantakan; uji dengan yang asli.
# ---------------------------------------------------------------------------
