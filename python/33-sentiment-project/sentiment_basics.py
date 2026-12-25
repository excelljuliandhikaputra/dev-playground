"""
Topic 33 - Final Project: Sentiment Reader (short lesson)
Topik 33 - Proyek Akhir: Pembaca Sentimen (materi pendek)
=========================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Where do the labels come from?      | Dari mana labelnya?
    2. Real language is messy              | Bahasa sungguhan itu berantakan
    3. Letters that repeat                 | Huruf yang berulang
    4. A slang dictionary                  | Kamus bahasa gaul
    5. The word "tidak" (not)              | Kata "tidak"
    6. Your own function in a pipeline     | Fungsimu sendiri di dalam pipeline
    7. Unequal classes and macro F1        | Kelas yang tidak seimbang dan macro F1
    8. What did the model learn?           | Apa yang dipelajari model?
    9. One score is not enough             | Satu skor tidak cukup
   10. "I'm not sure" is an answer         | "Aku tidak yakin" adalah jawaban
   11. Read somebody else's project        | Membaca proyek orang lain
   12. Common mistakes                     | Kesalahan umum

Run this file:  python sentiment_basics.py
EN: Needs scikit-learn and pandas. Finish Topic 26 (text) first.
ID: Butuh scikit-learn dan pandas. Selesaikan dulu Topik 26 (teks).
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.pipeline import make_pipeline


# ---------------------------------------------------------------------------
# 1. Where do the labels come from?
# EN: Sentiment analysis = is a text positive, neutral or negative? To train a model you need texts with
#     the right answer. Here the answer comes from the stars of a review: 1-2 = negative, 3 = neutral,
#     4-5 = positive. That is cheap, but not perfect: some people click on the wrong star. A model can
#     never be better than its labels, so always ask where they come from.
# ID: Analisis sentimen = apakah sebuah teks positif, netral, atau negatif? Untuk melatih model, kamu
#     butuh teks beserta jawaban benarnya. Di sini jawabannya berasal dari bintang ulasan: 1-2 = negatif,
#     3 = netral, 4-5 = positif. Itu murah, tapi tidak sempurna: ada orang yang salah klik bintang. Model
#     tidak pernah bisa lebih baik dari labelnya, jadi selalu tanyakan dari mana labelnya.
# ---------------------------------------------------------------------------
reviews = [("aplikasinya cepat, makasih", 5), ("gak bisa login!!!", 1), ("ya lumayan", 3)]
print([stars for text, stars in reviews])               # [5, 1, 3]


# ---------------------------------------------------------------------------
# 2. Real language is messy
# EN: For us these three reviews say the same. For a program they don't share a single word.
# ID: Bagi kita, tiga ulasan ini mengatakan hal yang sama. Bagi program, tidak ada satu kata pun yang sama.
# ---------------------------------------------------------------------------
same = ["Tidak BAGUS!!!", "gak bagussss", "nggak bagus."]
print(set(same[0].split()) & set(same[1].split()))      # set()
text = same[0].lower()
print("".join(c if c.isalnum() else " " for c in text).split())  # ['tidak', 'bagus']
# EN: Lower case and no punctuation (Topic 26) solves a part. The rest needs sections 3 and 4.
# ID: Huruf kecil dan tanpa tanda baca (Topik 26) menyelesaikan sebagian. Sisanya butuh bagian 3 dan 4.


# ---------------------------------------------------------------------------
# 3. Letters that repeat
# EN: "bagussss" is "bagus" with more feeling. A simple rule: three or more equal letters in a row become
#     one. Two stay two, because of words like "maaf" and "saat". To find a run of equal letters, start at
#     a position and move a second position to the right as long as the letter stays the same.
# ID: "bagussss" adalah "bagus" dengan lebih banyak perasaan. Aturan sederhana: tiga huruf sama atau lebih
#     yang berurutan menjadi satu. Dua tetap dua, karena ada kata seperti "maaf" dan "saat". Untuk
#     menemukan deretan huruf yang sama, mulai di satu posisi lalu geser posisi kedua ke kanan selama
#     hurufnya masih sama.
# ---------------------------------------------------------------------------
word = "maaaf"
start = 1
end = start
while end < len(word) and word[end] == word[start]:
    end += 1
print("from", start, "to", end, "->", end - start, "times", word[start])  # from 1 to 4 -> 3 times a


# ---------------------------------------------------------------------------
# 4. A slang dictionary
# EN: "gak", "ga" and "nggak" all mean "tidak". A dict translates them. dict.get(word, word) returns the
#     word itself if it isn't in the dict. Read your own data to find the words that belong in it.
# ID: "gak", "ga", dan "nggak" semuanya berarti "tidak". Sebuah dict menerjemahkannya. dict.get(word, word)
#     mengembalikan kata itu sendiri kalau tidak ada di dict. Baca datamu sendiri untuk menemukan kata yang
#     perlu dimasukkan.
# ---------------------------------------------------------------------------
slang = {"gak": "tidak", "nggak": "tidak", "bgt": "banget"}
print([slang.get(word, word) for word in "gak lancar bgt".split()])  # ['tidak', 'lancar', 'banget']


# ---------------------------------------------------------------------------
# 5. The word "tidak" (not)
# EN: A bag of words forgets the order, so "tidak lancar" adds one bit of "lancar", a positive word. The
#     classic trick: glue the negation to the next word. Now "tidak_lancar" is a word of its own, and the
#     model can learn that it is negative. (Topic 32 shows the modern solution: attention.)
# ID: Bag of words melupakan urutan, jadi "tidak lancar" ikut menambah sedikit "lancar", kata yang positif.
#     Trik klasiknya: tempelkan negasi ke kata berikutnya. Sekarang "tidak_lancar" adalah kata tersendiri,
#     dan model bisa belajar bahwa kata itu negatif. (Topik 32 menunjukkan solusi modernnya: attention.)
# ---------------------------------------------------------------------------
print("_".join(["tidak", "lancar"]))                    # tidak_lancar
glued = TfidfVectorizer().fit(["loginnya tidak_lancar"])
print(glued.get_feature_names_out().tolist())           # ['loginnya', 'tidak_lancar']
# EN: The vectorizer accepts _ as a part of a word, so nothing is cut apart again.
# ID: Vectorizer menerima _ sebagai bagian dari kata, jadi tidak ada yang dipotong lagi.


# ---------------------------------------------------------------------------
# 6. Your own function in a pipeline
# EN: TfidfVectorizer(preprocessor=my_function) calls my_function with every text before it cuts the text
#     into words. Pass the function itself, without brackets. It replaces the normal step that changes the
#     text to lower case, so your function (or your cleaning) must do that.
# ID: TfidfVectorizer(preprocessor=fungsiku) memanggil fungsiku untuk setiap teks sebelum teksnya dipotong
#     menjadi kata. Berikan fungsinya sendiri, tanpa kurung. Ia menggantikan langkah biasa yang mengubah
#     teks menjadi huruf kecil, jadi fungsimu (atau pembersihanmu) harus melakukannya.
# ---------------------------------------------------------------------------
def without_menu(text):
    return text.replace("menu", "")


print(TfidfVectorizer(preprocessor=without_menu).fit(["menu nilai", "menu jadwal"]).get_feature_names_out().tolist())  # ['jadwal', 'nilai']


# ---------------------------------------------------------------------------
# 7. Unequal classes and macro F1
# EN: If 8 of 10 reviews are positive, a "model" that always says positive gets 80% accuracy and is useless.
#     DummyClassifier(strategy="most_frequent") is exactly this model: your baseline. Macro F1 is the F1
#     score of every class (Topic 21), then the average, so a small class counts as much as a big one.
#     class_weight="balanced" makes mistakes in small classes more expensive during the training.
# ID: Kalau 8 dari 10 ulasan positif, "model" yang selalu menjawab positif mendapat akurasi 80% dan tidak
#     berguna. DummyClassifier(strategy="most_frequent") adalah model itu: baseline-mu. Macro F1 adalah skor
#     F1 setiap kelas (Topik 21), lalu dirata-rata, jadi kelas kecil dihitung sama dengan kelas besar.
#     class_weight="balanced" membuat kesalahan di kelas kecil lebih mahal saat training.
# ---------------------------------------------------------------------------
y = ["positive"] * 8 + ["negative"] * 2
lazy = DummyClassifier(strategy="most_frequent").fit([[0]] * 10, y).predict([[0]] * 10)
print("accuracy:", accuracy_score(y, lazy), " macro F1:", round(f1_score(y, lazy, average="macro"), 2))  # accuracy: 0.8  macro F1: 0.44


# ---------------------------------------------------------------------------
# 8. What did the model learn?
# EN: With three or more classes, LogisticRegression has one row of weights per class in coef_, in the order
#     of classes_ (A-Z). A high weight = this word points to this class. (With only two classes there is ONE
#     row, for the second class.)
# ID: Dengan tiga kelas atau lebih, LogisticRegression punya satu baris bobot per kelas di coef_, sesuai
#     urutan classes_ (A-Z). Bobot tinggi = kata ini mengarah ke kelas ini. (Kalau hanya dua kelas, hanya ada
#     SATU baris, untuk kelas kedua.)
# ---------------------------------------------------------------------------
texts = ["cepat dan bagus", "bagus sekali", "lambat sekali", "error dan lambat", "biasa saja", "ya biasa"]
labels = ["positive", "positive", "negative", "negative", "neutral", "neutral"]
model = make_pipeline(TfidfVectorizer(), LogisticRegression()).fit(texts, labels)
print(model.classes_.tolist(), model[-1].coef_.shape)   # ['negative', 'neutral', 'positive'] (3, 9)
words = model[0].get_feature_names_out()
for name, weights in zip(model.classes_, model[-1].coef_):
    print(name, "->", words[np.argmax(weights)])
    # negative -> lambat
    # neutral -> biasa
    # positive -> bagus


# ---------------------------------------------------------------------------
# 9. One score is not enough
# EN: 0.90 can mean "good everywhere" or "perfect on easy texts, hopeless on the rest". So split the test
#     reviews into kinds (with "tidak", with "tapi", simple) and calculate the accuracy per kind. Then read
#     the mistakes, starting with those where the model was very sure: they teach you the most.
# ID: 0.90 bisa berarti "bagus di mana-mana" atau "sempurna untuk teks mudah, payah untuk sisanya". Jadi
#     bagi ulasan test menurut jenisnya (dengan "tidak", dengan "tapi", sederhana) dan hitung akurasi per
#     jenis. Lalu baca kesalahannya, mulai dari yang modelnya sangat yakin: itu yang paling mengajarimu.
# ---------------------------------------------------------------------------
chances = model.predict_proba(["cepat tapi error"])[0]
print(dict(zip(model.classes_.tolist(), chances.round(2).tolist())))  # {'negative': 0.36, 'neutral': 0.28, 'positive': 0.36}


# ---------------------------------------------------------------------------
# 10. "I'm not sure" is an answer
# EN: As in Topic 28: if the highest chance is below a minimum, answer "unsure" and let a person read it.
#     A text without any known word is a special case: every column is 0, and the model only repeats how
#     frequent the classes were in the training.
# ID: Seperti di Topik 28: kalau peluang tertingginya di bawah batas minimum, jawab "unsure" dan biarkan
#     manusia yang membacanya. Teks tanpa satu pun kata yang dikenal adalah kasus khusus: semua kolomnya 0,
#     dan model hanya mengulang seberapa sering setiap kelas muncul saat training.
# ---------------------------------------------------------------------------
print(model.predict_proba(["xyz"]).round(2).tolist())   # [[0.33, 0.34, 0.33]]


# ---------------------------------------------------------------------------
# 11. Read somebody else's project
# EN: Now you can check any sentiment project, also an old one of your own. Ask these questions:
#     - Where do the labels come from? If a word list made them, the model only learns to copy that list, and
#       a high accuracy means "good at copying", not "good at sentiment".
#     - Were stop words removed? Many Indonesian lists contain "tidak". Then "tidak bagus" becomes "bagus".
#     - Was the vectorizer or the tokenizer fitted before the split? Then the test part is not secret.
#     - Are there duplicates? The same review in train and test makes the score too good.
#     - Is there a baseline? 85% is nothing special if 80% of the reviews are positive.
# ID: Sekarang kamu bisa memeriksa proyek sentimen apa pun, juga proyek lamamu sendiri. Tanyakan:
#     - Dari mana labelnya? Kalau dibuat oleh daftar kata, model hanya belajar meniru daftar itu, dan
#       akurasi tinggi berarti "pandai meniru", bukan "pandai membaca sentimen".
#     - Apakah stop word dibuang? Banyak daftar bahasa Indonesia memuat "tidak". Maka "tidak bagus" menjadi
#       "bagus".
#     - Apakah vectorizer atau tokenizer di-fit sebelum split? Kalau ya, bagian test sudah tidak rahasia.
#     - Apakah ada duplikat? Ulasan yang sama di train dan test membuat skornya terlalu bagus.
#     - Apakah ada baseline? 85% tidak istimewa kalau 80% ulasannya positif.
# ---------------------------------------------------------------------------
stop_words = ["dan", "yang", "tidak"]
print([word for word in "servernya tidak stabil".split() if word not in stop_words])  # ['servernya', 'stabil']


# ---------------------------------------------------------------------------
# 12. Common mistakes / Kesalahan umum
# EN: - Cleaning the training texts, but not the new review of a user. Use the same function for both.
#     - Removing duplicates before the cleaning: "Bagus!" and "bagus" are still different then.
#     - TfidfVectorizer(preprocessor=mark_negation()) with brackets: that calls the function right away.
#     - Improving the model again and again with the TEST score. Compare with cross-validation, test once.
# ID: - Membersihkan teks training, tapi tidak ulasan baru dari pengguna. Pakai fungsi yang sama.
#     - Menghapus duplikat sebelum pembersihan: "Bagus!" dan "bagus" saat itu masih berbeda.
#     - TfidfVectorizer(preprocessor=mark_negation()) dengan kurung: fungsinya langsung dipanggil.
#     - Terus memperbaiki model dengan skor TEST. Bandingkan dengan cross-validation, tes sekali saja.
# ---------------------------------------------------------------------------
