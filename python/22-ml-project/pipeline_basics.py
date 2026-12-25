"""
Topic 22 - Lesson: A Pipeline for Real Tables
Topik 22 - Materi: Pipeline untuk Tabel Sungguhan
=================================================
EN: Read and run this short lesson BEFORE you start the project.
ID: Baca dan jalankan materi pendek ini SEBELUM memulai proyek.

    1. The problem: text and holes      | Masalahnya: teks dan lubang
    2. SimpleImputer                    | SimpleImputer
    3. OneHotEncoder                    | OneHotEncoder
    4. ColumnTransformer                | ColumnTransformer
    5. The full pipeline                | Pipeline lengkap
    6. RandomForestClassifier           | RandomForestClassifier
    7. Saving a model with joblib       | Menyimpan model dengan joblib
    8. Common mistakes                  | Kesalahan umum

Run this file:  python pipeline_basics.py
EN: Needs scikit-learn (Topic 20). Creates output_demo_model.joblib (can be deleted).
ID: Butuh scikit-learn (Topik 20). Membuat output_demo_model.joblib (boleh dihapus).
"""

try:
    import sklearn
except ModuleNotFoundError:
    print("scikit-learn is not installed. Run: python -m pip install scikit-learn pandas")
    print("scikit-learn belum terinstal. Jalankan: python -m pip install scikit-learn pandas")
    raise SystemExit

import joblib                                   # installed together with scikit-learn / ikut terinstal
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. The problem: text and holes
# EN: Models only eat numbers. This table has text ("city") and holes (NaN).
# ID: Model hanya bisa memakan angka. Tabel ini berisi teks ("city") dan lubang (NaN).
# ---------------------------------------------------------------------------
X = pd.DataFrame({
    "hours": [5.0, np.nan, 12.0, 8.0, 3.0, 15.0],
    "city": ["Malang", "Surabaya", "Malang", np.nan, "Gresik", "Malang"],
})
y = pd.Series([1, 0, 0, 0, 1, 0])
print(X.isna().sum().to_dict())                         # {'hours': 1, 'city': 1}


# ---------------------------------------------------------------------------
# 2. SimpleImputer
# EN: Fills the holes, like your fill_with_median() in Topic 18. The difference: fit() REMEMBERS
#     the median of the training data and uses that same number for new data.
#         strategy="median"          for numbers
#         strategy="most_frequent"   for text
# ID: Mengisi lubang, seperti fill_with_median() buatanmu di Topik 18. Bedanya: fit()
#     MENGINGAT median data latih dan memakai angka yang sama untuk data baru.
# ---------------------------------------------------------------------------
imputer = SimpleImputer(strategy="median")
print(imputer.fit_transform(X[["hours"]]).ravel().tolist())  # [5.0, 8.0, 12.0, 8.0, 3.0, 15.0]
# EN: fit_transform() = fit() and transform() in one step. transform() changes data;
#     predict() gives answers.
# ID: fit_transform() = fit() dan transform() dalam satu langkah. transform() mengubah
#     data; predict() memberi jawaban.


# ---------------------------------------------------------------------------
# 3. OneHotEncoder
# EN: Gresik = 1, Malang = 2, Surabaya = 3? No! Then Surabaya would be "3 times Gresik".
#     Instead, every city gets its own 0/1 column.
#     handle_unknown="ignore": a city that was not in the training data gets only zeros
#     instead of a crash. sparse_output=False returns a normal array you can print.
# ID: Gresik = 1, Malang = 2, Surabaya = 3? Jangan! Nanti Surabaya berarti "3 kali Gresik".
#     Sebagai gantinya, setiap kota mendapat kolom 0/1 sendiri.
#     handle_unknown="ignore": kota yang tidak ada di data latih mendapat nol semua, bukan
#     error. sparse_output=False mengembalikan array biasa yang bisa dicetak.
# ---------------------------------------------------------------------------
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
cities = pd.DataFrame({"city": ["Malang", "Surabaya", "Gresik"]})
encoder.fit(cities)
print(encoder.get_feature_names_out().tolist())         # ['city_Gresik', 'city_Malang', 'city_Surabaya']
print(encoder.transform(cities).tolist())               # [[0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0]]
print(encoder.transform(pd.DataFrame({"city": ["Jakarta"]})).tolist())  # [[0.0, 0.0, 0.0]]


# ---------------------------------------------------------------------------
# 4. ColumnTransformer
# EN: Numbers need other steps than text. A ColumnTransformer sends each group of columns
#     through its own small pipeline: (name, steps, columns).
#     Columns you don't mention are dropped.
# ID: Angka butuh langkah yang berbeda dari teks. ColumnTransformer mengirim setiap kelompok
#     kolom melewati pipeline kecilnya sendiri: (nama, langkah, kolom).
#     Kolom yang tidak disebut akan dibuang.
# ---------------------------------------------------------------------------
number_steps = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
text_steps = make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore"))
prepare = ColumnTransformer([
    ("numbers", number_steps, ["hours"]),
    ("texts", text_steps, ["city"]),
])
print(prepare.fit_transform(X).shape)                   # (6, 4)
# EN: 4 columns: hours + Gresik + Malang + Surabaya. / ID: 4 kolom.


# ---------------------------------------------------------------------------
# 5. The full pipeline
# EN: Put the model behind it. From now on you give it the RAW table, holes and all.
# ID: Taruh modelnya di belakang. Mulai sekarang kamu memberinya tabel MENTAH, lengkap
#     dengan lubangnya.
# ---------------------------------------------------------------------------
model = make_pipeline(prepare, RandomForestClassifier(n_estimators=50, random_state=0))
model.fit(X, y)
new = pd.DataFrame({"hours": [2.0, np.nan], "city": ["Jakarta", "Malang"]})
print(model.predict(new).tolist())                      # [1, 0]


# ---------------------------------------------------------------------------
# 6. RandomForestClassifier
# EN: One decision tree overfits easily (Topic 20). A RANDOM FOREST trains many trees, each on a
#     random part of the data, and lets them vote. Strong on tables, no scaling needed, but
#     harder to explain than one tree. It is not automatically better: compare!
# ID: Satu decision tree mudah overfitting (Topik 20). RANDOM FOREST melatih banyak tree,
#     masing-masing dengan sebagian data acak, lalu mereka voting. Kuat untuk data tabel, tidak
#     butuh skala, tapi lebih sulit dijelaskan daripada satu tree. Belum tentu lebih bagus:
#     bandingkan!
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 7. Saving a model with joblib
# EN: Training can take hours; you don't want to repeat it every time the app starts. Save the
#     whole pipeline: the medians, the scaler, the encoder and the model in one file.
#     WARNING: loading a joblib file can run code. Only load files you made yourself.
# ID: Training bisa memakan waktu berjam-jam; kamu tidak mau mengulanginya setiap aplikasi
#     dibuka. Simpan seluruh pipeline: median, scaler, encoder, dan modelnya dalam satu file.
#     PERINGATAN: memuat file joblib bisa menjalankan kode. Muat hanya file buatanmu sendiri.
# ---------------------------------------------------------------------------
model_file = HERE / "output_demo_model.joblib"
joblib.dump(model, model_file)
again = joblib.load(model_file)
print(again.predict(new).tolist())                      # [1, 0]


# ---------------------------------------------------------------------------
# 8. Common mistakes / Kesalahan umum
#
# fillna() on the whole table before the split -> leakage: the test rows helped to calculate the
#                                                 median. Put the imputer in the pipeline.
#                                                 baris test ikut menghitung median.
# ColumnTransformer([("numbers", steps, "hours")])  -> use a LIST of columns: ["hours"].
#                                                 pakai LIST kolom.
# predicting with other column names           -> ValueError: columns are missing. The names must
#                                                 be the same as in training.
#                                                 nama kolom harus sama seperti saat training.
# ---------------------------------------------------------------------------
