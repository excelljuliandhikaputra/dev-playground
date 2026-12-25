"""
Topic 32 - From Words to Attention
Topik 32 - Dari Kata ke Attention
==================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Words become numbers: ids           | Kata menjadi angka: id
    2. Embeddings: a vector for every word | Embedding: satu vektor untuk setiap kata
    3. The average of a text               | Rata-rata sebuah teks
    4. How embeddings are learned          | Bagaimana embedding dipelajari
    5. RNN: reading word by word           | RNN: membaca kata demi kata
    6. A language model: guess the next    | Model bahasa: tebak kata berikutnya
    7. Attention: looking things up        | Attention: mencari informasi
    8. Self-attention and the mask         | Self-attention dan mask
    9. From here to a chatbot              | Dari sini ke chatbot
   10. Read a Keras text model             | Membaca model teks Keras
   11. Common mistakes                     | Kesalahan umum

Run this file:  python attention_basics.py
EN: Needs only NumPy. Read Topic 26 (text), 27 (neural network) and section 8 of Topic 30 (softmax) first.
ID: Hanya butuh NumPy. Baca dulu Topik 26 (teks), 27 (neural network), dan bagian 8 Topik 30 (softmax).
"""

try:
    import numpy as np
except ModuleNotFoundError:
    print("NumPy is not installed. Run: python -m pip install numpy")
    print("NumPy belum terinstal. Jalankan: python -m pip install numpy")
    raise SystemExit


# ---------------------------------------------------------------------------
# 1. Words become numbers: ids
# EN: In Topic 26 every word had its own column. Neural networks use something shorter: every word gets a
#     number, its ID. Two ids are special:
#         0 = <pad>   filler, because all rows of an array must be equally long
#         1 = <unk>   "unknown": a word that was not in the training texts
#     So "soto enak" becomes [2, 3, 0, 0] if every row has length 4.
# ID: Di Topik 26, setiap kata punya kolom sendiri. Neural network memakai yang lebih ringkas: setiap kata
#     mendapat nomor, yaitu ID. Dua id bersifat khusus:
#         0 = <pad>   pengisi, karena semua baris sebuah array harus sama panjang
#         1 = <unk>   "unknown": kata yang tidak ada di teks training
#     Jadi "soto enak" menjadi [2, 3, 0, 0] kalau setiap baris panjangnya 4.
# ---------------------------------------------------------------------------
ids = {"<pad>": 0, "<unk>": 1, "soto": 2, "enak": 3, "bakso": 4, "lezat": 5, "hambar": 6}
words = "soto pedas enak".split()
print([ids.get(word, 1) for word in words])             # [2, 1, 3]
row = [ids.get(word, 1) for word in words] + [0] * 5        # fill up / isi sampai penuh
print(row[:5])                                          # [2, 1, 3, 0, 0]


# ---------------------------------------------------------------------------
# 2. Embeddings: a vector for every word
# EN: An id says nothing about the meaning: 3 is not "more" than 2. So every id gets a short vector, its
#     EMBEDDING: one row in a table. Words with a similar meaning should get similar vectors. Below I
#     chose the numbers myself: column 0 = "is it food?", column 1 = "is it good?". In a real model the
#     table is learned, has 50 to some thousands of columns, and nobody knows what a column means.
# ID: Sebuah id tidak memberi tahu artinya: 3 tidak "lebih" dari 2. Jadi setiap id mendapat vektor pendek,
#     yaitu EMBEDDING: satu baris di sebuah tabel. Kata yang artinya mirip sebaiknya punya vektor yang
#     mirip. Di bawah, angkanya kupilih sendiri: kolom 0 = "apakah makanan?", kolom 1 = "apakah bagus?".
#     Di model sungguhan, tabelnya dipelajari, punya 50 sampai beberapa ribu kolom, dan tidak ada yang
#     tahu arti setiap kolomnya.
# ---------------------------------------------------------------------------
embedding = np.array([[0.0, 0.0],       # <pad>
                      [0.1, 0.1],       # <unk>
                      [0.9, 0.1],       # soto
                      [0.1, 0.9],       # enak
                      [1.0, 0.0],       # bakso
                      [0.0, 1.0],       # lezat
                      [0.1, -0.9]])     # hambar
print(embedding[ids["enak"]])                           # [0.1 0.9]
print(embedding[[2, 3]])
# [[0.9 0.1]
#  [0.1 0.9]]


def cosine(a, b):
    return (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))


for word in ("lezat", "hambar", "soto"):
    print("enak -", word, round(cosine(embedding[ids["enak"]], embedding[ids[word]]), 2))
    # enak - lezat 0.99
    # enak - hambar -0.98
    # enak - soto 0.22


# ---------------------------------------------------------------------------
# 3. The average of a text
# EN: The simplest way from words to ONE vector for the whole text: the average of its word vectors,
#     without the <pad> rows. Then a normal neuron with a sigmoid can judge it. Simple, fast, and often
#     surprisingly good. But an average forgets the ORDER.
# ID: Cara termudah dari kata-kata ke SATU vektor untuk seluruh teks: rata-rata vektor katanya, tanpa baris
#     <pad>. Setelah itu satu neuron biasa dengan sigmoid bisa menilainya. Sederhana, cepat, dan sering
#     mengejutkan bagusnya. Tapi rata-rata melupakan URUTAN.
# ---------------------------------------------------------------------------
row = np.array([2, 3, 0, 0])
real_words = row[row != 0]
print(embedding[real_words].mean(axis=0))               # [0.5 0.5]
print(embedding[[2, 3, 6]].mean(axis=0).round(2), embedding[[6, 3, 2]].mean(axis=0).round(2))  # [0.37 0.03] [0.37 0.03]
# EN: "expensive but tasty" and "tasty but expensive" get the same vector, but don't mean the same.
# ID: "mahal tapi enak" dan "enak tapi mahal" mendapat vektor yang sama, padahal artinya tidak sama.


# ---------------------------------------------------------------------------
# 4. How embeddings are learned
# EN: Exactly like weights: gradient descent. The model is: v = average of the word vectors, z = v @ w + b,
#     p = sigmoid(z). As in Topic 27, blame = (p - y) / number of texts. Then:
#         slope of w            = the sum of (blame of the text * v of the text)
#         slope of b            = the sum of all blames
#         slope of a word row   = for every text with this word: blame * w / number of words in that text
#     Only words that occur get a slope. Words in positive texts move towards w, words in negative texts
#     move away from it. So "enak" and "lezat" end up close together, without anybody saying so.
# ID: Persis seperti bobot: gradient descent. Modelnya: v = rata-rata vektor kata, z = v @ w + b,
#     p = sigmoid(z). Seperti di Topik 27, blame = (p - y) / jumlah teks. Rumus kemiringannya di atas:
#     untuk baris sebuah kata, jumlahkan dari setiap teks yang memuat kata itu: blame * w / jumlah kata di
#     teks itu. Hanya kata yang muncul yang mendapat kemiringan. Kata di teks positif bergerak mendekati
#     w, kata di teks negatif menjauhinya. Jadi "enak" dan "lezat" akhirnya berdekatan, tanpa ada yang
#     memberi tahu.
# ---------------------------------------------------------------------------
w, b, y = np.array([0.5, 1.0]), 0.0, 1                      # one text, positive / satu teks, positif
v = embedding[real_words].mean(axis=0)
p = 1 / (1 + np.exp(-(v @ w + b)))
blame = (p - y) / 1
print("chance:", p.round(3), " blame:", blame.round(3))  # chance: 0.679  blame: -0.321
print("slope for the row of 'enak':", (blame * w / len(real_words)).round(3))  # slope for the row of 'enak': [-0.08 -0.16]


# ---------------------------------------------------------------------------
# 5. RNN: reading word by word
# EN: A recurrent neural network reads one word at a time and keeps a memory, the STATE h. Every step
#     mixes the new word with the old state:
#         h = tanh(x @ Wx + h @ Wh + b)          tanh squeezes every number to between -1 and 1
#     The same weights are used at every step. Now the order matters. The weakness: after many steps
#     little is left of the first words. LSTM and GRU are RNNs with extra switches that decide what to keep
#     and what to forget, so they remember longer.
# ID: Recurrent neural network membaca satu kata setiap kali dan menyimpan ingatan, yaitu STATE h. Setiap
#     langkah mencampur kata baru dengan state lama (rumus di atas; tanh menekan setiap angka menjadi di
#     antara -1 dan 1). Bobot yang sama dipakai di setiap langkah. Sekarang urutannya berpengaruh.
#     Kelemahannya: setelah banyak langkah, hanya sedikit yang tersisa dari kata-kata pertama. LSTM dan GRU
#     adalah RNN dengan sakelar tambahan yang memutuskan apa yang disimpan dan apa yang dilupakan, jadi
#     ingatannya lebih panjang.
# ---------------------------------------------------------------------------
Wx = np.array([[1.0, 0.0], [0.0, 1.0]])
Wh = np.array([[0.5, 0.0], [0.0, 0.5]])
for text in (["enak", "hambar"], ["hambar", "enak"]):
    h = np.zeros(2)
    for word in text:
        h = np.tanh(embedding[ids[word]] @ Wx + h @ Wh)
    print(text, "->", h.round(2))
    # ['enak', 'hambar'] -> [ 0.15 -0.49]
    # ['hambar', 'enak'] -> [0.15 0.49]


# ---------------------------------------------------------------------------
# 6. A language model: guess the next word
# EN: A LANGUAGE MODEL answers one question: which word comes next? The simplest one only counts which word
#     follows which. Give it a start, take the most frequent follower, and repeat: it writes text. It
#     looks back only ONE word, so its texts soon make no sense.
# ID: MODEL BAHASA menjawab satu pertanyaan: kata apa yang datang berikutnya? Yang paling sederhana hanya
#     menghitung kata apa mengikuti kata apa. Beri kata awal, ambil pengikut yang paling sering, lalu
#     ulangi: ia menulis teks. Ia hanya melihat SATU kata ke belakang, jadi teksnya cepat ngawur.
# ---------------------------------------------------------------------------
followers = {}
for text in ("soto enak sekali", "soto enak dan murah", "bakso enak sekali"):
    words = text.split()
    for first, second in zip(words, words[1:]):             # neighbours / kata yang bersebelahan
        followers.setdefault(first, {})                     # adds an empty dict if the key is new
        followers[first][second] = followers[first].get(second, 0) + 1
print(followers["enak"])                                # {'sekali': 2, 'dan': 1}
print(followers["soto"])                                # {'enak': 2}


# ---------------------------------------------------------------------------
# 7. Attention: looking things up
# EN: Attention lets a word look at ALL other words at once and take what it needs. Think of a library:
#         QUERY (Q) = what am I looking for?      KEY (K) = what is written on the back of each book?
#         VALUE (V) = what is inside the book?
#     1. scores = Q @ K.T         how well does each query fit each key? (dot products)
#     2. scores / sqrt(d)         d = number of columns of K; keeps the numbers small
#     3. weights = softmax of every ROW     each row adds up to 1
#     4. output = weights @ V     a mix of the values, mostly from the best fitting key
#     For a softmax per row: use axis=1, and keepdims=True, so that the result stays a column.
# ID: Attention membuat sebuah kata bisa melihat SEMUA kata lain sekaligus dan mengambil yang ia butuhkan.
#     Bayangkan perpustakaan: QUERY (Q) = apa yang kucari? KEY (K) = apa yang tertulis di punggung setiap
#     buku? VALUE (V) = apa isi bukunya? Empat langkahnya ada di atas: skor dari dot product, dibagi akar
#     d (jumlah kolom K) supaya angkanya kecil, softmax untuk setiap BARIS (jumlah tiap baris 1), lalu
#     campuran dari value, terutama dari key yang paling cocok.
#     Untuk softmax per baris: pakai axis=1, dan keepdims=True, supaya hasilnya tetap berupa kolom.
# ---------------------------------------------------------------------------
Q = np.array([[4.0, 0.0]])                                  # one question / satu pertanyaan
K = np.array([[1.0, 0.0], [0.0, 1.0], [0.9, 0.1]])          # three books / tiga buku
V = np.array([[10.0], [20.0], [30.0]])
scores = Q @ K.T / np.sqrt(2)
powers = np.exp(scores - scores.max(axis=1, keepdims=True))
weights = powers / powers.sum(axis=1, keepdims=True)
print(weights.round(2))                                 # [[0.55 0.03 0.42]]
print((weights @ V).round(1))                           # [[18.6]]
# EN: The question fits book 0 best, then book 2. The answer is mostly a mix of 10 and 30.
# ID: Pertanyaannya paling cocok dengan buku 0, lalu buku 2. Jawabannya terutama campuran 10 dan 30.


# ---------------------------------------------------------------------------
# 8. Self-attention and the mask
# EN: In SELF-attention the questions, keys and values all come from the same text X:
#         Q = X @ Wq        K = X @ Wk        V = X @ Wv        (three weight tables, learned)
#     A language model must guess the next word, so it may not peek: word 2 can look at word 0, 1 and 2,
#     but not at word 3. The MASK does that: set the forbidden scores to -infinity BEFORE the softmax;
#     e^-infinity is 0, so they get weight 0. np.triu(..., k=1) keeps only what is above the diagonal.
# ID: Dalam SELF-attention, pertanyaan, key, dan value semuanya berasal dari teks X yang sama (rumus di
#     atas, dengan tiga tabel bobot yang dipelajari). Model bahasa harus menebak kata berikutnya, jadi ia
#     tidak boleh mengintip: kata 2 boleh melihat kata 0, 1, dan 2, tapi tidak kata 3. MASK yang
#     mengurusnya: ubah skor terlarang menjadi -tak hingga SEBELUM softmax; e^-tak hingga adalah 0, jadi
#     bobotnya 0. np.triu(..., k=1) hanya menyimpan yang ada di atas diagonal.
# ---------------------------------------------------------------------------
forbidden = np.triu(np.ones((3, 3)), k=1) == 1
print(forbidden)
# [[False  True  True]
#  [False False  True]
#  [False False False]]
scores = np.array([[1.0, 2.0, 3.0], [1.0, 1.0, 9.0], [0.0, 0.0, 0.0]])
scores[forbidden] = -np.inf
powers = np.exp(scores - scores.max(axis=1, keepdims=True))
print((powers / powers.sum(axis=1, keepdims=True)).round(2))
# [[1.   0.   0.  ]
#  [0.5  0.5  0.  ]
#  [0.33 0.33 0.33]]


# ---------------------------------------------------------------------------
# 9. From here to a chatbot
# EN: A TRANSFORMER is a stack of many layers: self-attention (several at the same time, called "heads"),
#     then a small network as in Topic 27, again and again. Attention itself doesn't know the order, so
#     information about the position is added to the word vectors. Large language models are transformers
#     with billions of weights, trained to guess the next token (a word or a piece of a word) in enormous
#     amounts of text. After that they are trained further to follow instructions and to be helpful. They
#     write one token at a time, exactly like the loop of section 6.
# ID: TRANSFORMER adalah tumpukan banyak layer: self-attention (beberapa sekaligus, disebut "head"), lalu
#     network kecil seperti di Topik 27, berulang kali. Attention sendiri tidak tahu urutan, jadi
#     informasi posisi ditambahkan ke vektor kata. Large language model adalah transformer dengan miliaran
#     bobot, yang dilatih menebak token berikutnya (kata atau potongan kata) dari teks yang sangat banyak.
#     Setelah itu ia dilatih lagi untuk mengikuti instruksi dan membantu. Ia menulis satu token setiap
#     kali, persis seperti loop di bagian 6.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 10. Read a Keras text model
# EN: You don't need Keras here, but you can read a sentiment model now:
#         pad_sequences(rows, maxlen=50)      fills up with 0. Careful: by default at the FRONT ("pre")
#         Embedding(10000, 16)                the table of section 2: 10000 words, 16 columns
#         GlobalAveragePooling1D()            the average of section 3
#         LSTM(64)                            an RNN with switches, state of 64 numbers (section 5)
#         Bidirectional(LSTM(64))             two of them: one reads forwards, one backwards
#         Dense(1, activation="sigmoid")      one neuron: the chance of "positive"
#     Number of weights: Embedding = words * columns. LSTM = 4 * (units * (units + inputs) + units), because
#     it contains four small networks.
# ID: Kamu tidak butuh Keras di sini, tapi sekarang kamu bisa membaca model sentimen (lihat di atas):
#     pad_sequences mengisi dengan 0, hati-hati, bawaannya di DEPAN ("pre"); Embedding adalah tabel di
#     bagian 2; GlobalAveragePooling1D adalah rata-rata di bagian 3; LSTM adalah RNN dengan sakelar;
#     Bidirectional berarti dua LSTM, satu membaca maju dan satu mundur; Dense(1) dengan sigmoid adalah
#     peluang "positif". Rumus jumlah bobotnya ada di atas; LSTM berisi empat network kecil.
# ---------------------------------------------------------------------------
print("Embedding(10000, 16):", 10000 * 16)              # Embedding(10000, 16): 160000
print("LSTM(64) on 16 columns:", 4 * (64 * (64 + 16) + 64))  # LSTM(64) on 16 columns: 20736


# ---------------------------------------------------------------------------
# 11. Common mistakes / Kesalahan umum
# EN: - Making new ids for the test texts. Use the ids of the training texts, unknown words become 1.
#     - Counting <pad> in the average: short texts then get vectors close to 0.
#     - Softmax over the wrong axis: every ROW of the attention weights must add up to 1.
#     - Masking after the softmax: then the rows don't add up to 1 any more.
#     - Believing high accuracy without reading the mistakes. Look at negation and "but".
# ID: - Membuat id baru untuk teks test. Pakai id dari teks training, kata asing menjadi 1.
#     - Menghitung <pad> dalam rata-rata: teks pendek jadi punya vektor mendekati 0.
#     - Softmax di axis yang salah: setiap BARIS bobot attention harus berjumlah 1.
#     - Memberi mask setelah softmax: jumlah barisnya jadi bukan 1 lagi.
#     - Percaya akurasi tinggi tanpa membaca kesalahannya. Perhatikan negasi dan "tapi".
# ---------------------------------------------------------------------------
print(embedding[row].mean(axis=0), "is not", embedding[real_words].mean(axis=0))  # [0.25 0.25] is not [0.5 0.5]
