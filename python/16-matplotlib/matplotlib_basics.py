"""
Topic 16 - Matplotlib
Topik 16 - Matplotlib
=====================
EN: Topics covered in this lesson file.
ID: Topik yang dibahas di file ini.

    1. Figure and Axes                 | Figure dan Axes
    2. Line chart                      | Grafik garis
    3. Several lines and a legend      | Beberapa garis dan legenda
    4. Bar chart                       | Grafik batang
    5. Histogram                       | Histogram
    6. Scatter plot                    | Scatter plot
    7. Box plot                        | Box plot
    8. Several charts in one figure    | Beberapa grafik dalam satu figure
    9. Which chart do I need?          | Grafik mana yang kubutuhkan?
   10. Common mistakes                 | Kesalahan umum

Run this file:  python matplotlib_basics.py
EN: Matplotlib must be installed first:  python -m pip install matplotlib
    This file opens NO window. It saves pictures called output_*.png in this
    folder. Click them in VS Code to look at them. You can delete them any time.
ID: Matplotlib harus diinstal dulu:  python -m pip install matplotlib
    File ini TIDAK membuka jendela. Ia menyimpan gambar bernama output_*.png di
    folder ini. Klik gambarnya di VS Code untuk melihatnya. Boleh dihapus kapan saja.
"""

try:
    import matplotlib
except ModuleNotFoundError:
    print("Matplotlib is not installed. Run: python -m pip install matplotlib")
    print("Matplotlib belum terinstal. Jalankan: python -m pip install matplotlib")
    raise SystemExit

# EN: "Agg" = draw to a file, not to a window. Accept this line for now.
#     It must come BEFORE the import of pyplot.
# ID: "Agg" = menggambar ke file, bukan ke jendela. Terima saja dulu baris ini.
#     Letaknya harus SEBELUM import pyplot.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------
# 1. Figure and Axes
# EN: A FIGURE is the whole sheet of paper. An AXES is one chart on that paper
#     (with its own x axis and y axis). plt.subplots() gives you both.
#     The recipe never changes:
#         1. fig, ax = plt.subplots()      get paper + chart
#         2. ax.plot(...) / ax.bar(...)    draw the data
#         3. ax.set_title(...) etc.        explain the chart
#         4. fig.savefig(...)              save the picture
#         5. plt.close(fig)                throw the paper away (frees memory)
# ID: FIGURE adalah selembar kertasnya. AXES adalah satu grafik di kertas itu
#     (punya sumbu x dan sumbu y sendiri). plt.subplots() memberi keduanya.
#     Resepnya selalu sama: siapkan kertas, gambar data, beri keterangan,
#     simpan gambar, lalu tutup kertasnya (supaya memori tidak penuh).
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 4))          # width, height in inches / lebar, tinggi dalam inci
print(type(fig).__name__)                               # Figure
print(type(ax).__name__)                                # Axes
plt.close(fig)


# ---------------------------------------------------------------------------
# 2. Line chart
# EN: ax.plot(x, y) connects the points with a line. Use it when x has an
#     ORDER, usually time: weeks, months, epochs of a training.
#     marker="o" also draws a dot at every point.
# ID: ax.plot(x, y) menghubungkan titik-titik dengan garis. Pakai kalau x punya
#     URUTAN, biasanya waktu: minggu, bulan, epoch saat melatih model.
#     marker="o" juga menggambar bulatan di setiap titik.
# ---------------------------------------------------------------------------
weeks = [1, 2, 3, 4, 5]
quiz = [60, 68, 65, 78, 84]

fig, ax = plt.subplots()
ax.plot(weeks, quiz, marker="o")
ax.set_title("My quiz scores")
ax.set_xlabel("Week")
ax.set_ylabel("Score")
ax.grid(True)                                   # helper lines / garis bantu
fig.savefig(HERE / "output_line.png")
print(ax.get_title())                                   # My quiz scores
print(ax.get_xlabel(), "|", ax.get_ylabel())            # Week | Score
plt.close(fig)


# ---------------------------------------------------------------------------
# 3. Several lines and a legend
# EN: Call ax.plot() once per line and give every line a label.
#     ax.legend() then shows which line is which. Without label= the legend is
#     empty.
# ID: Panggil ax.plot() sekali untuk setiap garis dan beri label tiap garis.
#     Lalu ax.legend() menampilkan garis mana milik siapa. Tanpa label=,
#     legendanya kosong.
# ---------------------------------------------------------------------------
scores = {"Ani": [70, 75, 80, 82, 90], "Budi": [65, 60, 72, 70, 74]}

fig, ax = plt.subplots()
for name, values in scores.items():
    ax.plot(weeks, values, marker="o", label=name)
ax.legend()
fig.savefig(HERE / "output_two_lines.png")
print(len(ax.lines))                                    # 2
print([line.get_label() for line in ax.lines])          # ['Ani', 'Budi']
plt.close(fig)


# ---------------------------------------------------------------------------
# 4. Bar chart
# EN: ax.bar(names, values) compares CATEGORIES (students, courses, cities).
#     ax.barh() draws horizontal bars, which is nicer for long names.
#     The y axis of a bar chart should start at 0, otherwise a small
#     difference looks huge. color= takes one color or one color per bar.
#     ax.axhline(65) draws a horizontal line, e.g. the passing score.
# ID: ax.bar(nama, nilai) membandingkan KATEGORI (mahasiswa, mata kuliah, kota).
#     ax.barh() menggambar batang mendatar, lebih enak untuk nama yang panjang.
#     Sumbu y grafik batang sebaiknya mulai dari 0, karena kalau tidak, selisih
#     kecil terlihat besar. color= menerima satu warna atau satu warna per batang.
#     ax.axhline(65) menggambar garis mendatar, misalnya batas lulus.
# ---------------------------------------------------------------------------
names = ["Ani", "Budi", "Citra", "Dimas"]
averages = [88.8, 73.8, 82.8, 56.8]
colors = ["tab:green" if value >= 65 else "tab:red" for value in averages]

fig, ax = plt.subplots()
bars = ax.bar(names, averages, color=colors)
ax.bar_label(bars)                              # write the value on every bar / tulis nilai di tiap batang
ax.axhline(65, color="black", linestyle="--")
ax.set_ylim(0, 100)
fig.savefig(HERE / "output_bar.png")
print(colors)                                           # ['tab:green', 'tab:green', 'tab:green', 'tab:red']
print(len(ax.patches), "bars")                          # 4 bars
plt.close(fig)


# ---------------------------------------------------------------------------
# 5. Histogram
# EN: A histogram answers: "how are the numbers spread?" It cuts the range into
#     BINS and counts how many values fall in each bin. ax.hist() returns those
#     counts too. bins= can be a number of bins or a list with the edges.
#     [50, 60, 70] means: 50 up to (not including) 60, and 60 up to 70.
#     Only the LAST bin includes its right edge.
# ID: Histogram menjawab: "bagaimana sebaran angkanya?" Rentangnya dipotong
#     menjadi BIN, lalu dihitung berapa nilai yang masuk tiap bin. ax.hist()
#     juga mengembalikan hitungannya. bins= bisa berupa jumlah bin atau list
#     berisi batas-batasnya. [50, 60, 70] artinya: 50 sampai sebelum 60, lalu
#     60 sampai 70. Hanya bin TERAKHIR yang mengikutkan batas kanannya.
# ---------------------------------------------------------------------------
df = pd.read_csv(HERE / "study_habits.csv")     # 120 made-up students / 120 mahasiswa rekaan
print(df.shape)                                         # (120, 8)
print(df.columns.tolist())                              # ['student_id', 'program', 'study_hours', 'sleep_hours', 'attendance', 'assignments_done', 'commute_minutes', 'final_score']

fig, ax = plt.subplots()
counts, edges, bars = ax.hist(df["final_score"], bins=[30, 40, 50, 60, 70, 80, 90, 100], edgecolor="white")
ax.set_xlabel("Final score")
ax.set_ylabel("Number of students")
fig.savefig(HERE / "output_hist.png")
print(counts.tolist())                                  # [2.0, 4.0, 18.0, 38.0, 40.0, 13.0, 5.0]
print(counts.sum())                                     # 120.0
plt.close(fig)


# ---------------------------------------------------------------------------
# 6. Scatter plot
# EN: ax.scatter(x, y) draws one dot per row. Use it to see whether two NUMBERS
#     are related. Dots going up from left to right: more x, more y. This is
#     the first chart to make before you train a regression model (Topic 20).
#     alpha=0.6 makes the dots see-through, so overlapping dots stay visible.
# ID: ax.scatter(x, y) menggambar satu titik per baris. Pakai untuk melihat
#     apakah dua ANGKA berhubungan. Titik naik dari kiri ke kanan: x makin besar,
#     y makin besar. Ini grafik pertama yang dibuat sebelum melatih model
#     regresi (Topik 20). alpha=0.6 membuat titik agak tembus pandang, jadi
#     titik yang bertumpuk tetap terlihat.
# ---------------------------------------------------------------------------
fig, ax = plt.subplots()
ax.scatter(df["study_hours"], df["final_score"], alpha=0.6)
ax.set_xlabel("Study hours per week")
ax.set_ylabel("Final score")
fig.savefig(HERE / "output_scatter.png")
plt.close(fig)
print("Open output_scatter.png: the dots go up.")       # Open output_scatter.png: the dots go up.


# ---------------------------------------------------------------------------
# 7. Box plot
# EN: A box plot compares the SPREAD of several groups. The line in the box is
#     the median (the middle value), the box holds the middle 50% of the values,
#     and loose dots are unusual values (outliers). Topic 17 explains the numbers.
#     Give ax.boxplot() a LIST with one group of values per box.
# ID: Box plot membandingkan SEBARAN beberapa kelompok. Garis di dalam kotak
#     adalah median (nilai tengah), kotaknya berisi 50% nilai yang di tengah, dan
#     titik yang terpisah adalah nilai tidak biasa (outlier). Angkanya dijelaskan
#     di Topik 17. Beri ax.boxplot() sebuah LIST: satu kelompok nilai per kotak.
# ---------------------------------------------------------------------------
programs = sorted(df["program"].unique())       # .unique() = every value once / setiap nilai sekali
groups = [df.loc[df["program"] == program, "final_score"] for program in programs]
print(programs)                                         # ['Data Science', 'Informatics', 'Information Systems']
print([len(group) for group in groups])                 # [36, 52, 32]

fig, ax = plt.subplots(figsize=(7, 4))
ax.boxplot(groups, tick_labels=programs)
ax.set_ylabel("Final score")
fig.savefig(HERE / "output_box.png")
plt.close(fig)


# ---------------------------------------------------------------------------
# 8. Several charts in one figure
# EN: plt.subplots(rows, columns) gives a grid of Axes: a NumPy array.
#     1 row, 2 columns -> axes[0], axes[1]
#     2 rows, 2 columns -> axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1]
#     fig.suptitle() is the title of the whole sheet and fig.tight_layout()
#     stops the texts from overlapping. Call tight_layout() last, before saving.
# ID: plt.subplots(baris, kolom) memberi kisi berisi Axes: sebuah array NumPy.
#     1 baris 2 kolom -> axes[0], axes[1]. 2 baris 2 kolom -> axes[0, 0], dst.
#     fig.suptitle() adalah judul seluruh kertas, dan fig.tight_layout()
#     mencegah teks saling menimpa. Panggil tight_layout() terakhir, sebelum
#     menyimpan.
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].hist(df["sleep_hours"], bins=8, edgecolor="white")
axes[0].set_title("Sleep hours")
axes[1].scatter(df["sleep_hours"], df["final_score"], alpha=0.6)
axes[1].set_title("Sleep and final score")
fig.suptitle("Study habits")
fig.tight_layout()
fig.savefig(HERE / "output_dashboard.png", dpi=150)     # dpi = sharpness / ketajaman gambar
print(axes.shape)                                       # (2,)
plt.close(fig)


# ---------------------------------------------------------------------------
# 9. Which chart do I need? / Grafik mana yang kubutuhkan?
#
#   Question / Pertanyaan                                     Chart
#   How does it change over time? / Bagaimana perubahannya?   ax.plot
#   Which category is bigger? / Kategori mana yang lebih besar? ax.bar, ax.barh
#   How are the numbers spread? / Bagaimana sebaran angkanya? ax.hist
#   Are two numbers related? / Apakah dua angka berhubungan?  ax.scatter
#   How do groups differ? / Apa beda antar kelompok?          ax.boxplot
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 10. Common mistakes / Kesalahan umum
#
# ax.title("Quiz")                -> TypeError. It is ax.set_title("Quiz").
#                                    (plt.title() exists, ax.title() does not work like that)
# ax.plot([1, 2, 3], [60, 70])    -> ValueError: x and y must have same first dimension
#                                    x dan y harus sama panjang
# ax.legend() without label=      -> an empty legend and a warning / legenda kosong
# fig, ax = plt.subplots(1, 2)
# ax.plot(...)                    -> AttributeError: ax is now an ARRAY of 2 charts. Use ax[0].
#                                    ax sekarang ARRAY berisi 2 grafik. Pakai ax[0].
# plt.show() before savefig()     -> in a normal script the saved picture can be empty.
#                                    Save first. / Simpan dulu, baru tampilkan.
#
# EN: Want a real window? Delete the matplotlib.use("Agg") line and call
#     plt.show() at the end. The program then waits until you close the window.
# ID: Mau jendela sungguhan? Hapus baris matplotlib.use("Agg") dan panggil
#     plt.show() di akhir. Program akan menunggu sampai jendelanya kamu tutup.
# ---------------------------------------------------------------------------
