"""
Topic 25 - Clustering & PCA (Unsupervised Learning)
Topik 25 - Clustering & PCA (Unsupervised Learning)
===================================================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Learning without answers            | Belajar tanpa jawaban
    2. Distance                            | Jarak
    3. K-means by hand                     | K-means manual
    4. KMeans in scikit-learn              | KMeans di scikit-learn
    5. Scaling decides what "close" means  | Skala menentukan arti "dekat"
    6. How many clusters?                  | Berapa banyak cluster?
    7. What do the clusters mean?          | Apa arti cluster-nya?
    8. PCA: fewer columns                  | PCA: kolom lebih sedikit
    9. A picture of the clusters           | Gambar cluster-nya
   10. Common mistakes                     | Kesalahan umum

Run this file:  python clustering_basics.py
EN: Needs scikit-learn, pandas and matplotlib. Creates output_clusters.png.
ID: Butuh scikit-learn, pandas, dan matplotlib. Membuat output_clusters.png.
"""

try:
    import matplotlib
    import sklearn
except ModuleNotFoundError as error:
    print(f"{error.name} is not installed. Run: python -m pip install scikit-learn pandas matplotlib")
    print(f"{error.name} belum terinstal. Jalankan: python -m pip install scikit-learn pandas matplotlib")
    raise SystemExit

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. Learning without answers
# EN: In Topic 20-22 every row had an answer y (supervised learning). Often there is none:
#     nobody told the canteen which "types" of customers it has. UNSUPERVISED learning looks for
#     structure by itself. Clustering puts similar rows into the same group.
# ID: Di Topik 20-22, setiap baris punya jawaban y (supervised learning). Sering kali jawaban
#     itu tidak ada: tidak ada yang memberi tahu kantin "tipe" pelanggan apa saja yang ia punya.
#     UNSUPERVISED learning mencari pola sendiri. Clustering menaruh baris yang mirip ke
#     kelompok yang sama.
# ---------------------------------------------------------------------------
customers = pd.read_csv(HERE / "canteen_customers.csv")        # 200 made-up customers / pelanggan rekaan
columns = ["visits_per_month", "average_spend", "minutes_per_visit", "snack_share"]
print(customers.head(3).to_string(index=False))
#  customer_id  visits_per_month  average_spend  minutes_per_visit  snack_share
#            1                20          25000                 14           18
#            2                 4          42500                 46           23
#            3                21           9000                 15           24


# ---------------------------------------------------------------------------
# 2. Distance
# EN: "Similar" = small distance. For two points it is Pythagoras: the root of the sum of the
#     squared differences. It works for any number of columns.
# ID: "Mirip" = jaraknya kecil. Untuk dua titik, itu Pythagoras: akar dari jumlah kuadrat
#     selisihnya. Berlaku untuk berapa pun jumlah kolomnya.
# ---------------------------------------------------------------------------
a = np.array([1.0, 2.0])
b = np.array([4.0, 6.0])
print(float(np.sqrt(((a - b) ** 2).sum())))             # 5.0


# ---------------------------------------------------------------------------
# 3. K-means by hand
# EN: Choose k centers. Then repeat:
#         1. every point joins its nearest center
#         2. every center moves to the average of its points
#     until nothing changes. That is the whole algorithm.
#     For the distances of ALL points to ALL centers at once we use broadcasting (Topic 14):
#     points[:, None, :] gets the shape (points, 1, columns), centers has (centers, columns), so
#     the difference has the shape (points, centers, columns).
# ID: Pilih k pusat. Lalu ulangi:
#         1. setiap titik bergabung ke pusat terdekat
#         2. setiap pusat pindah ke rata-rata titik-titiknya
#     sampai tidak ada yang berubah. Itulah seluruh algoritmanya.
#     Untuk jarak SEMUA titik ke SEMUA pusat sekaligus, kita pakai broadcasting (Topik 14):
#     points[:, None, :] berbentuk (titik, 1, kolom), centers berbentuk (pusat, kolom), jadi
#     selisihnya berbentuk (titik, pusat, kolom).
# ---------------------------------------------------------------------------
points = np.array([[1.0, 1], [2, 1], [1, 2], [8, 8], [9, 8], [8, 9]])
centers = np.array([[1.0, 1], [2, 1]])                          # a bad start, on purpose / awal yang buruk
for step in range(3):
    distances = np.sqrt(((points[:, None, :] - centers) ** 2).sum(axis=2))
    labels = distances.argmin(axis=1)                           # position of the nearest center
    centers = np.array([points[labels == number].mean(axis=0) for number in range(2)])
    print(labels.tolist(), centers.round(2).tolist())
    # [0, 1, 0, 1, 1, 1] [[1.0, 1.5], [6.75, 6.5]]
    # [0, 0, 0, 1, 1, 1] [[1.33, 1.33], [8.33, 8.33]]
    # [0, 0, 0, 1, 1, 1] [[1.33, 1.33], [8.33, 8.33]]


# ---------------------------------------------------------------------------
# 4. KMeans in scikit-learn
# EN: n_clusters = k. n_init=10 tries 10 random starts and keeps the best one. The result is in
#     .labels_ and .cluster_centers_. There is no y: fit(X) only.
#     The NUMBERS of the clusters mean nothing: cluster 0 is not "better" than cluster 1.
# ID: n_clusters = k. n_init=10 mencoba 10 awal acak dan menyimpan yang terbaik. Hasilnya ada di
#     .labels_ dan .cluster_centers_. Tidak ada y: hanya fit(X).
#     NOMOR cluster tidak punya arti: cluster 0 tidak "lebih baik" dari cluster 1.
# ---------------------------------------------------------------------------
model = KMeans(n_clusters=2, n_init=10, random_state=0)
model.fit(points)
print(model.labels_[:3].tolist() != model.labels_[3:].tolist())  # True
print(int(model.predict(np.array([[7.0, 7]]))[0]) == int(model.labels_[3]))  # True


# ---------------------------------------------------------------------------
# 5. Scaling decides what "close" means
# EN: average_spend is in the ten thousands, visits_per_month below 25. Without scaling, only the
#     money counts. So ALWAYS standardize first (Topic 17).
# ID: average_spend berada di puluhan ribu, visits_per_month di bawah 25. Tanpa skala, hanya uang
#     yang berpengaruh. Jadi SELALU standardisasi dulu (Topik 17).
# ---------------------------------------------------------------------------
print(customers[columns].std().round(1).to_dict())      # {'visits_per_month': 6.4, 'average_spend': 11751.5, 'minutes_per_visit': 18.2, 'snack_share': 19.4}
X = StandardScaler().fit_transform(customers[columns])
print(X.std(axis=0).round(2).tolist())                  # [1.0, 1.0, 1.0, 1.0]


# ---------------------------------------------------------------------------
# 6. How many clusters?
# EN: inertia = the sum of all squared distances to the own center. It ALWAYS gets smaller with
#     more clusters, so don't take the smallest: look for the ELBOW, where it stops falling fast.
#     The silhouette score (-1 to 1) compares "close to my own cluster" with "close to the next
#     one". Higher is better, so you can take the maximum.
# ID: inertia = jumlah semua jarak kuadrat ke pusatnya sendiri. Nilainya SELALU mengecil kalau
#     cluster bertambah, jadi jangan ambil yang terkecil: cari SIKU-nya, tempat ia berhenti turun
#     tajam. Silhouette score (-1 sampai 1) membandingkan "dekat dengan cluster sendiri" dengan
#     "dekat dengan cluster sebelah". Lebih tinggi lebih baik, jadi boleh ambil maksimumnya.
# ---------------------------------------------------------------------------
print("k  inertia  silhouette")
for k in (2, 3, 4, 5, 6):
    model = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    print(k, round(model.inertia_, 1), round(silhouette_score(X, model.labels_), 2))
    # 2 435.8 0.46
    # 3 252.1 0.57
    # 4 95.8 0.65
    # 5 88.2 0.55
    # 6 80.3 0.41


# ---------------------------------------------------------------------------
# 7. What do the clusters mean?
# EN: The computer gives numbers, YOU give them meaning. Put the labels next to the ORIGINAL
#     columns (not the scaled ones) and compare the averages per cluster.
# ID: Komputer memberi nomor, KAMU yang memberi arti. Taruh label di samping kolom ASLI (bukan
#     yang sudah diskalakan) lalu bandingkan rata-rata per cluster.
# ---------------------------------------------------------------------------
model = KMeans(n_clusters=4, n_init=10, random_state=0).fit(X)
profile = customers[columns].groupby(model.labels_).mean().round(0).astype(int)
profile["customers"] = pd.Series(model.labels_).value_counts()
print(profile.sort_values("visits_per_month").to_string(index=False))
#  visits_per_month  average_spend  minutes_per_visit  snack_share  customers
#                 5          11838                 11           54         40
#                 6          37820                 45           26         50
#                16          31560                 50           60         50
#                18          13542                 15           20         60
# EN: Many visits, little money, short stay = "quick lunch". Try to name the others yourself.
# ID: Sering datang, belanja sedikit, sebentar = "makan siang cepat". Coba beri nama yang lain.


# ---------------------------------------------------------------------------
# 8. PCA: fewer columns
# EN: You can't draw 4 columns. PCA makes NEW columns (components) that are mixtures of the old
#     ones: the first holds as much of the spread as possible, the second as much as possible of the
#     rest. explained_variance_ratio_ says how much each one keeps. Scale first, here too.
# ID: Kamu tidak bisa menggambar 4 kolom. PCA membuat kolom BARU (komponen) yang merupakan
#     campuran kolom lama: yang pertama menyimpan sebaran sebanyak mungkin, yang kedua sebanyak
#     mungkin dari sisanya. explained_variance_ratio_ menunjukkan berapa yang disimpan
#     masing-masing. Di sini juga: skalakan dulu.
# ---------------------------------------------------------------------------
pca = PCA(n_components=2)
flat = pca.fit_transform(X)
print(X.shape, "->", flat.shape)                        # (200, 4) -> (200, 2)
print(pca.explained_variance_ratio_.round(2).tolist(), round(pca.explained_variance_ratio_.sum(), 2))  # [0.49, 0.26] 0.74


# ---------------------------------------------------------------------------
# 9. A picture of the clusters
# ---------------------------------------------------------------------------
fig, ax = plt.subplots()
for number in range(4):
    group = flat[model.labels_ == number]
    ax.scatter(group[:, 0], group[:, 1], label=f"Cluster {number}", alpha=0.7)
ax.set_title("Canteen customers")
ax.set_xlabel("Component 1")
ax.set_ylabel("Component 2")
ax.legend()
fig.savefig(HERE / "output_clusters.png")
plt.close(fig)
print("Saved output_clusters.png")                      # Saved output_clusters.png


# ---------------------------------------------------------------------------
# 10. Common mistakes / Kesalahan umum
#
# clustering without scaling              -> one column decides everything.
#                                            satu kolom menentukan semuanya.
# clustering the id column too            -> customer 1 and 2 look "similar".
#                                            pelanggan 1 dan 2 terlihat "mirip".
# choosing k by the smallest inertia      -> you end with one cluster per point.
#                                            berakhir dengan satu cluster per titik.
# "the clusters are the truth"            -> KMeans ALWAYS finds k clusters, even in noise. Check
#                                            whether they make sense.
#                                            KMeans SELALU menemukan k cluster, bahkan di noise.
# reading PCA components as real columns  -> they are mixtures, "component 1 = money" is a guess.
#                                            itu campuran; "komponen 1 = uang" hanya tebakan.
# ---------------------------------------------------------------------------
